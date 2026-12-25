import sys, json, subprocess, re
import os
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,D)
from make import frame, f, W, H
from PIL import Image, ImageDraw

from PIL import ImageFont as _IF
def _cjk(txt, fn, size):
    if any(0x0900<=ord(c)<=0x0DFF for c in txt):
        return _IF.truetype(os.path.join(D,'fonts','FreeSerif.ttf'), size, layout_engine=_IF.Layout.RAQM)
    if any(ord(c)>0x2FFF for c in txt):
        return _IF.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc', size, index=1)
    return fn
a=json.load(open(sys.argv[1])); out=a['out']
# base frame without prayer text
Y0,_=frame(a['kind'],a['date'],a['name'],a['title'],'',out+'_base')
# Saludo del día en otra lengua (static/saludos.json), arriba del encabezado.
if a.get('greet'):
    g=a['greet']; b=Image.open(out+'_base.png').convert('RGB'); dd=ImageDraw.Draw(b)
    word=g['am'] if a['kind']=='am' else g['pm']
    y=22 if a['kind']=='am' else 58
    for txt,fn,fill,dy in [(word,f('Italic',50),(255,236,190),0),(g['lang']+' · '+g['where'],f('Regular',28),(240,232,225),60)]:
        fn=_cjk(txt,fn,fn.size); w=dd.textlength(txt,font=fn); dd.text(((W-w)/2,y+dy),txt,font=fn,fill=fill)
    b.save(out+'_base.png')
stanzas=[s.strip() for s in a['prayer'].split('//') if s.strip()]
if a.get('skip'): stanzas=stanzas[a['skip']:]
top,bot=(1180,1760) if a['kind']=='am' else (1120,1670)
col=(55,55,65) if a['kind']=='am' else (250,245,235)
fp=f('Italic' if a['kind']=='am' else 'Regular',46)
t=a.get('lead',2.0); items=[]
for i,s in enumerate(stanzas):
    parts=[p.strip() for p in s.split('/') if p.strip()]
    img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    lines=[]
    for p in parts:
        cur=''
        for w_ in p.split():
            tt=(cur+' '+w_).strip()
            if d.textlength(tt,font=fp)>900: lines.append(cur); cur=w_
            else: cur=tt
        lines.append(cur)
    lh=60; y=top+((bot-top)-lh*len(lines))//2
    for L in lines:
        w=d.textlength(L,font=fp); d.text(((W-w)/2,y),L,font=fp,fill=col); y+=lh
    p=f'{out}_s{i}.png'; img.save(p)
    words=len(s.replace('/',' ').split())
    dur=max(2.6, words/2.1 + 0.45*(len(parts)-1) + 1.0)
    items.append((p,t,t+dur)); t+=dur+0.35
# Con voz grabada: 'audio' (wav limpio) y 'times' [[inicio,fin],...] de cada estrofa en el audio.
AUD=a.get('audio'); lead=a.get('lead',2.0)
if AUD:
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',AUD]))
    items=[(p,lead+t0,lead+t1) for (p,_,_),(t0,t1) in zip(items,a['times'])]
    t=lead+D
T=round(t+1.5,2); N=int(T*30)
cmd=['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',out+'_base.png','-loop','1','-framerate','30','-i',a['image']]
for p,_,_ in items: cmd+=['-loop','1','-framerate','30','-t',str(T),'-i',p]
if AUD: cmd+=['-i',AUD]
else: cmd+=['-f','lavfi','-t',str(T),'-i','anullsrc=r=48000:cl=stereo']
fc=f"[1]scale=2400:2400,zoompan=z='1+0.06*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=660x660:fps=30[p];[0][p]overlay=210:{Y0}[v0]"
for k,(p,s0,s1) in enumerate(items):
    fc+=f";[{k+2}]format=rgba,fade=t=in:st={s0:.2f}:d=0.5:alpha=1,fade=t=out:st={s1-0.5:.2f}:d=0.5:alpha=1[s{k}];[v{k}][s{k}]overlay=0:0[v{k+1}]"
n=len(items)
fc+=f";[v{n}]format=yuv420p,fade=t=in:st=0:d=0.8,fade=t=out:st={T-1}:d=1[v]"
if AUD: fc+=f";[{n+2}:a]adelay={int(lead*1000)}|{int(lead*1000)},apad[a]"
cmd+=['-filter_complex',fc,'-map','[v]','-map','[a]' if AUD else f'{n+2}:a','-t',str(T),'-c:v','libx264','-preset','veryfast','-crf','21','-r','30','-c:a','aac','-b:a','96k','-movflags','+faststart',out+'.mp4']
subprocess.run(cmd,check=True); print(out, T, [(round(b,1),round(c,1)) for _,b,c in items])
