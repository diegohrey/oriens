import json
L7=['es','en','it','pt','fr','de','la']
def k(*v): return dict(zip(L7,v))
P='/home/claude/oriens/content/saints/'
nb=json.load(open(P+'2026-12-24-nochebuena.json'))
F=json.load(open('/home/claude/oriens/tools/ficha_1225.json'))
NOTE=nb['imageNote']
EV={"label":"Vatican News · Evangelio del día","url":"https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/25.html"}
EV2={"label":"ACI Prensa · Evangelio de la Misa del día (Jn 1,1-18)","url":"https://www.aciprensa.com/lectura2000/25dicl.htm"}
def B(name,title,lit,vir,ges,pr,life,facts,book,nn,src):
    return {'name':name,'title':title,'liturgy':lit,'virtue':vir,'gesture':ges,'prayer':pr,'life':life,'facts':facts,'book':book,'sources':src,'nameNote':nn}
PR_ES='Niño Jesús, hoy sale el sol y ya estás aquí. María te envuelve en pañales, José vela tu sueño, los pastores llegan corriendo. Dios se hizo pequeño para que no tuviéramos miedo de acercarnos. Te traemos lo que tenemos: nuestras alegrías, nuestros cansancios, los nombres de quienes amamos y de quienes ya no están en la mesa. Nace también en ellos, nace en nosotros. Gloria a Dios en el cielo, y en la tierra, paz. Amén.'
PR_EN='Child Jesus, today the sun rises and you are already here. Mary wraps you in swaddling clothes, Joseph watches over your sleep, the shepherds come running. God became small so that we would not be afraid to come near. We bring you what we have: our joys, our weariness, the names of those we love and of those no longer at our table. Be born in them too, be born in us. Glory to God in the highest, and on earth, peace. Amen.'
d={"date":"2026-12-25","slug":"navidad","kind":"feast","image":"img/2026-12-25-navidad.jpg","available":True,"art":False,"imageNote":NOTE,"era":"biblica"}
if 'places' in nb: d['places']=nb['places']
BK_ES={'title':'Sermones de Navidad','author':'San León Magno, siglo V','quote':'Reconoce, cristiano, tu dignidad.','cite':'Sermón 21, 3','note':'Las homilías que el papa León predicaba al pueblo de Roma cada Navidad; la Iglesia lee hoy el primero en el Oficio de lectura.'}
BK_EN={'title':'Christmas Sermons','author':'Saint Leo the Great, 5th century','quote':'Christian, acknowledge your dignity.','cite':'Sermon 21, 3','note':'The homilies Pope Leo preached to the people of Rome every Christmas; the Church reads the first today in the Office of Readings.'}
d['es']=B('Natividad del Señor','«Hoy nos ha nacido un Salvador» · Navidad','Solemnidad de la Natividad del Señor · primer día de la Octava de Navidad','La gratitud de quien se sabe hijo de Dios',
 'Hoy llama o visita a alguien que pasa esta Navidad solo, y dile su nombre con cariño.',PR_ES,
 ['Hoy, 25 de diciembre, la Iglesia celebra el nacimiento de Jesús en Belén. Es una de las dos grandes fiestas del año, con la Pascua, y abre una octava: ocho días que se celebran como un solo día de fiesta.',
  'Se celebran tres Misas: la de la noche, con el anuncio del ángel a los pastores (Lc 2,1-14); la de la aurora, la que coincide con nuestra hora, cuando los pastores llegan corriendo y encuentran a María, a José y al Niño (Lc 2,15-20); y la del día, con el prólogo de San Juan: «el Verbo se hizo carne y habitó entre nosotros» (Jn 1,1-18).',
  'En Colombia es el día de la familia reunida, del pesebre ya completo con el Niño en su lugar y de los regalos que trae el Niño Dios.',
  'Como predicaba San León Magno, la alegría de hoy es para todos: nadie queda fuera, porque Dios se hizo pequeño para que nadie tuviera miedo de acercarse.'],
 ['«Navidad» viene del latín nativitas, «nacimiento».','La fiesta del 25 de diciembre ya se celebraba en Roma en el año 336, según el calendario llamado Cronógrafo de 354.','San León Magno predicó sus sermones de Navidad en Roma hace dieciséis siglos, entre 440 y 461.'],
 BK_ES,'«Navidad» no es nombre de persona: es «nacimiento», el nacimiento de Jesús.',[EV,EV2])
d['en']=B('The Nativity of the Lord','“Today a Savior is born for us” · Christmas','Solemnity of the Nativity of the Lord · first day of the Christmas Octave','The gratitude of one who knows they are a child of God',
 'Today call or visit someone spending this Christmas alone, and say their name with love.',PR_EN,
 ['Today, December 25, the Church celebrates the birth of Jesus in Bethlehem. With Easter it is one of the two great feasts of the year, and it opens an octave: eight days celebrated as a single feast day.',
  'Three Masses are celebrated: the Mass during the Night, with the angel’s announcement to the shepherds (Lk 2:1-14); the Mass at Dawn, at our hour, when the shepherds come running and find Mary, Joseph and the Child (Lk 2:15-20); and the Mass during the Day, with the prologue of Saint John: “the Word became flesh and dwelt among us” (Jn 1:1-18).',
  'In Colombia it is the day of the family gathered, of the nativity scene complete with the Child in his place, and of the gifts brought by the Child Jesus.',
  'As Saint Leo the Great preached, today’s joy is for everyone: no one is left out, because God became small so that no one would be afraid to come near.'],
 ['“Christmas” is “Christ’s Mass”; the Spanish “Navidad” comes from Latin nativitas, “birth.”','The feast of December 25 was already kept in Rome in 336, according to the calendar known as the Chronograph of 354.','Saint Leo the Great preached his Christmas sermons in Rome sixteen centuries ago, between 440 and 461.'],
 BK_EN,'“Navidad” is not a person’s name: it means “birth,” the birth of Jesus.',[EV])
S={'it':('Natale del Signore','«Oggi è nato per noi il Salvatore»','Chiama o visita qualcuno che passa il Natale da solo.','Gesù Bambino, oggi sorge il sole e tu sei già qui. Dio si è fatto piccolo perché non avessimo paura di avvicinarci. Nasci anche in noi. Gloria a Dio nell’alto dei cieli e pace in terra. Amen.','Oggi la Chiesa celebra la nascita di Gesù a Betlemme: «il Verbo si fece carne» (Gv 1,14).','San Leone Magno'),
 'pt':('Natal do Senhor','«Hoje nasceu para nós o Salvador»','Liga ou visita alguém que passa o Natal sozinho.','Menino Jesus, hoje nasce o sol e já estás aqui. Deus fez-se pequeno para não termos medo de nos aproximar. Nasce também em nós. Glória a Deus nas alturas e paz na terra. Amém.','Hoje a Igreja celebra o nascimento de Jesus em Belém: «o Verbo fez-se carne» (Jo 1,14).','São Leão Magno'),
 'fr':('Nativité du Seigneur','« Aujourd’hui nous est né un Sauveur »','Appelle ou visite quelqu’un qui passe Noël seul.','Enfant Jésus, aujourd’hui le soleil se lève et tu es déjà là. Dieu s’est fait petit pour que nous n’ayons pas peur d’approcher. Nais aussi en nous. Gloire à Dieu au plus haut des cieux et paix sur la terre. Amen.','Aujourd’hui l’Église célèbre la naissance de Jésus à Bethléem : « le Verbe s’est fait chair » (Jn 1,14).','Saint Léon le Grand'),
 'de':('Geburt des Herrn','„Heute ist uns der Retter geboren“','Ruf jemanden an oder besuche jemanden, der Weihnachten allein verbringt.','Jesuskind, heute geht die Sonne auf und du bist schon da. Gott ist klein geworden, damit wir keine Angst haben, uns zu nähern. Werde auch in uns geboren. Ehre sei Gott in der Höhe und Friede auf Erden. Amen.','Heute feiert die Kirche die Geburt Jesu in Betlehem: „Das Wort ist Fleisch geworden“ (Joh 1,14).','Leo der Große'),
 'la':('Nativitas Domini','«Hodie natus est nobis Salvator»','Visita aliquem qui Nativitatem solus agit.','Iesu Puer, hodie oritur sol et iam ades. Deus parvus factus est ne timeremus accedere. Nascere et in nobis. Gloria in excelsis Deo et in terra pax. Amen.','«Et Verbum caro factum est, et habitavit in nobis» (Io 1,14).','S. Leo Magnus')}
VI={'it':'La gratitudine dei figli di Dio','pt':'A gratidão dos filhos de Deus','fr':'La gratitude des enfants de Dieu','de':'Die Dankbarkeit der Kinder Gottes','la':'Gratia filiorum Dei'}
for L,(n,t,g,p,l,a) in S.items():
    d[L]=B(n,t,'',VI[L],g,p,[l],[],{'title':'Sermones de Nativitate','author':a,'quote':'','cite':'','note':''},'',[EV])
d['namesTitle']=F['namesTitle']; d['names']=F['names']
d['feast']=k('25 de diciembre','December 25','25 dicembre','25 de dezembro','25 décembre','25. Dezember','Die XXV Decembris')
d['hymnsIntro']={L:{'title':F['hymnsIntro'].get(L,F['hymnsIntro']['en'])['title'] if L in('es','en') else 'Musica','lead':F['hymnsIntro'][L]['lead'] if L in ('es','en') else ''} for L in L7}
byt={h['title']:h for h in nb['hymns']}
ad=byt['Adeste fideles']; sn=byt['Stille Nacht · Noche de paz']; vil=byt['Villancicos para la Nochebuena']
vil=json.loads(json.dumps(vil)); vil['title']='Villancicos de Navidad'
vil['note']=k('Para seguir cantando hoy en familia junto al pesebre: de «Dulce Jesús mío» y «Tutaina» a «Noche de paz».','To keep singing today as a family by the crib: from “Dulce Jesús mío” and “Tutaina” to “Silent Night.”','','','','','')
d['hymns']=[F['puer'],ad,sn,vil]
d['playlist']=nb['playlist']
d['extraPlaylists']=[{'url':nb['extraPlaylists'][0]['url'],'label':k('Villancicos de Navidad: escúchalos todos seguidos','Christmas carols: play them all','Canti di Natale: ascoltali tutti','Cânticos de Natal: ouve todos','Chants de Noël : écoute-les tous','Weihnachtslieder: alle anhören','Cantus natalicii: omnes audi')}]
d['bookDeep']=F['bookDeep']
json.dump(d,open(P+'2026-12-25-navidad.json','w'),ensure_ascii=False,indent=1)
print('ok')
