import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','CrimsonText-')
f=lambda s,n: ImageFont.truetype(F+s+'.ttf',n)
def grad(stops,img,top):
    d=ImageDraw.Draw(img)
    for y in range(top):
        t=y/top
        for i in range(len(stops)-1):
            a,ca=stops[i]; b,cb=stops[i+1]
            if a<=t<=b: u=(t-a)/(b-a); c=tuple(int(ca[k]+(cb[k]-ca[k])*u) for k in range(3)); break
        d.line([(0,y),(W,y)],fill=c)
def frame(kind, date_line, name, title, prayer, out):
    if kind=='am':
        img=Image.new('RGB',(W,H),(249,245,238))
        grad([(0,(46,55,102)),(0.45,(150,110,160)),(0.75,(230,170,150)),(1,(249,245,238))],img,1000)
        head,Y0,txt,txtc='Sale el sol en Bucaramanga',300,(55,55,65),None
    else:
        img=Image.new('RGB',(W,H))
        grad([(0,(24,32,72)),(0.45,(60,50,110)),(0.75,(120,70,120)),(1,(220,130,80))],img,H)
        head,Y0,txt='Se pone el sol en Bucaramanga',360,(245,240,235)
    d=ImageDraw.Draw(img)
    def ct(y,s,font,fill):
        w=d.textlength(s,font=font); d.text(((W-w)/2,y),s,font=font,fill=fill)
    ct(Y0-170 if kind=='am' else 180,head,f('Regular',58),(255,255,255))
    ct(Y0-90,date_line,f('Italic',36),(245,238,240))
    X0,S=210,660
    d.rectangle([X0-14,Y0-14,X0+S+14,Y0+S+14],fill=(255,255,255))
    y=Y0+S+50
    if kind=='am':
        d.line([(140,y),(W-140,y)],fill=(214,190,140),width=2)
        ct(y+30,name,f('Regular',70),(40,45,80)); ct(y+115,title,f('Italic',36),(176,132,60)); y+=200; fp=f('Italic',38)
    else:
        ct(y+10,'Te acompañamos en tus sueños',f('Italic',48),(250,245,235)); y+=100; fp=f('Regular',38)
    lines=[];cur=''
    for w_ in prayer.split():
        t=(cur+' '+w_).strip()
        if d.textlength(t,font=fp)>880: lines.append(cur); cur=w_
        else: cur=t
    lines.append(cur)
    lh=50 if len(lines)>9 else 52
    for L in lines: ct(y,L,fp,txt); y+=lh
    ct(1790 if kind=='am' else 1700,'O R I E N S . T O D A Y',f('Regular',34),(80,80,95) if kind=='am' else (250,240,230))
    img.save(out+'.png'); return Y0, y
def video(kind,png,Y0,image,audio,out):
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio]))
    T=round(D+2,2); N=int(T*30)
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',png,'-loop','1','-framerate','30','-i',image,'-i',audio,'-filter_complex',
      f"[1]scale=2400:2400,zoompan=z='1+0.06*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=660x660:fps=30[p];[0][p]overlay=210:{Y0},format=yuv420p,fade=t=in:st=0:d=0.8,fade=t=out:st={T-1}:d=1[v];[2]adelay=700|700,apad[a]",
      '-map','[v]','-map','[a]','-t',str(T),'-c:v','libx264','-preset','veryfast','-crf','21','-r','30','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
if __name__=='__main__':
    a=json.load(open(sys.argv[1]))
    Y0,end=frame(a['kind'],a['date'],a.get('name',''),a.get('title',''),a['prayer'],a['out'])
    print('texto termina en',end)
    video(a['kind'],a['out']+'.png',Y0,a['image'],a['audio'],a['out']+'.mp4')
