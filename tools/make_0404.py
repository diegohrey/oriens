import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 4 de abril de 2027: II Domingo de Pascua o de la Divina Misericordia', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-04'}
DM = {'label': 'Juan Pablo II · Dives in misericordia, sobre la misericordia divina, 30 de noviembre de 1980 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_30111980_dives-in-misericordia.html'}
DMEN = {'label': 'John Paul II · Dives in misericordia, on the mercy of God, November 30, 1980 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_30111980_dives-in-misericordia.html'}

AM = ('Señor Jesús resucitado, / al anochecer del primer día de la semana, / los discípulos estaban con las puertas cerradas, / por miedo. / Y tú entraste, / te pusiste en medio / y les dijiste: / paz a vosotros. / Les mostraste las manos y el costado, / soplaste sobre ellos / y les diste el Espíritu Santo / para perdonar los pecados. // '
      'Tomás no estaba, / y dijo: / si no meto mi mano en su costado, / no lo creeré. / A los ocho días volviste / y le dijiste: / trae tu mano, / y no seas incrédulo, sino creyente. / Y Tomás respondió: / ¡Señor mío y Dios mío! // '
      'Señor, / tú conoces nuestras dudas y nuestras puertas cerradas. / Entra hoy en nuestra vida con tu misericordia. / Jesús, en ti confío. / Dichosos los que creen sin haber visto. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / dad gracias al Señor porque es bueno, / porque es eterna su misericordia. // '
      'Hoy es el Domingo de la Divina Misericordia. / Esta noche, / antes de dormir, / mira la imagen de Jesús misericordioso, / con los rayos que salen de su corazón, / y dile con Santa Faustina: / Jesús, en ti confío. // '
      'Y si algo te pesa, / entrégaselo: / su misericordia es más grande. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, on the evening of the first day of the week, the disciples were behind locked doors, for fear. And you came in, stood among them and said: peace be with you. You showed them your hands and your side, breathed on them and gave them the Holy Spirit to forgive sins. Thomas was not there, and said: unless I put my hand into his side, I will not believe. '
         'Eight days later you came again and said to him: bring your hand, and do not be unbelieving, but believe. And Thomas answered: my Lord and my God! Lord, you know our doubts and our locked doors. Come into our life today with your mercy. Jesus, I trust in you. Blessed are those who have not seen and have believed. Amen.')

D = {'date': '2027-04-04', 'slug': 'domingo-de-la-divina-misericordia', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Domingo de la Divina Misericordia', 'title': 'Señor mío y Dios mío', 'am': AM, 'pm': PM,
  'liturgy': 'II Domingo de Pascua o de la Divina Misericordia · Hch 4,32-35; Sal 117; 1 Jn 5,1-6; Jn 20,19-31',
  'virtue': 'Confianza',
  'gesture': 'Hoy perdona a alguien, o pide perdón, sin esperar a mañana.',
  'life': ['El segundo domingo de Pascua cierra la octava. El Evangelio cuenta que, al anochecer del día de la Resurrección, los discípulos estaban encerrados por miedo. Jesús entró, se puso en medio y les dijo: paz a vosotros. Les mostró las manos y el costado, sopló sobre ellos y les dio el Espíritu Santo para perdonar los pecados.',
           'Tomás no estaba, y no quiso creer: si no meto mi mano en su costado, no lo creeré. A los ocho días Jesús volvió, lo invitó a tocar sus llagas, y Tomás hizo la confesión de fe más alta del Evangelio: Señor mío y Dios mío. Jesús le dijo: dichosos los que crean sin haber visto. La primera lectura cuenta que los creyentes tenían un solo corazón y una sola alma, y nadie pasaba necesidad.',
           'Desde el año 2000 este domingo se llama también de la Divina Misericordia. San Juan Pablo II lo estableció el día en que canonizó a Santa Faustina Kowalska, una religiosa polaca que escribió en su Diario lo que Jesús le pidió: dar a conocer su misericordia, con la imagen de Jesús misericordioso y las palabras «Jesús, en ti confío».',
           'Hoy el Martirologio recuerda también a San Isidoro de Sevilla, obispo y doctor de la Iglesia. Sucedió a su hermano San Leandro como arzobispo de Sevilla hacia el año 600, presidió concilios y escribió las Etimologías, una enciclopedia en veinte libros con el saber de su tiempo, que se copió en toda Europa durante siglos. Partió a la casa del Padre en el año 636.'],
  'facts': ['Tomás confesó: «Señor mío y Dios mío».', 'San Juan Pablo II estableció en el año 2000 el Domingo de la Divina Misericordia, al canonizar a Santa Faustina.', 'San Isidoro de Sevilla escribió las Etimologías, una enciclopedia en veinte libros.'],
  'book': {'title': 'Dives in misericordia', 'author': 'Juan Pablo II, 1980', 'quote': 'La Iglesia vive una vida auténtica, cuando profesa y proclama la misericordia.', 'cite': 'Dives in misericordia, 13', 'note': 'La encíclica de San Juan Pablo II sobre Dios, rico en misericordia, escrita veinte años antes de que instituyera este domingo.'},
  'sources': [EV, DM],
  'nameNote': 'Misericordia viene del latín: un corazón, «cor», que se conmueve ante la miseria del otro.'},
 'en': {'name': 'Divine Mercy Sunday', 'title': 'My Lord and my God', 'prayer': PR_EN,
  'liturgy': 'Second Sunday of Easter, or of Divine Mercy · Acts 4:32-35; Ps 118; 1 Jn 5:1-6; Jn 20:19-31',
  'virtue': 'Trust',
  'gesture': 'Today forgive someone, or ask forgiveness, without waiting for tomorrow.',
  'life': ['The Second Sunday of Easter closes the octave. The Gospel tells how, on the evening of the day of the Resurrection, the disciples were locked in for fear. Jesus came in, stood among them and said: peace be with you. He showed them his hands and his side, breathed on them and gave them the Holy Spirit to forgive sins.',
           'Thomas was not there, and would not believe: unless I put my hand into his side, I will not believe. Eight days later Jesus came again, invited him to touch his wounds, and Thomas made the highest confession of faith in the Gospel: my Lord and my God. Jesus said to him: blessed are those who have not seen and have believed. The first reading tells that the believers were of one heart and one soul, and no one among them was in need.',
           'Since the year 2000 this Sunday is also called Divine Mercy Sunday. Saint John Paul II established it on the day he canonized Saint Faustina Kowalska, a Polish sister who wrote in her Diary what Jesus asked of her: to make his mercy known, with the image of the merciful Jesus and the words “Jesus, I trust in you.”',
           'Today the Martyrology also remembers Saint Isidore of Seville, bishop and doctor of the Church. He succeeded his brother Saint Leander as archbishop of Seville around the year 600, presided over councils and wrote the Etymologies, an encyclopedia in twenty books with the learning of his time, copied throughout Europe for centuries. He went home to the Father in 636.'],
  'facts': ['Thomas confessed: “My Lord and my God.”', 'Saint John Paul II established Divine Mercy Sunday in 2000, when he canonized Saint Faustina.', 'Saint Isidore of Seville wrote the Etymologies, an encyclopedia in twenty books.'],
  'book': {'title': 'Dives in misericordia', 'author': 'John Paul II, 1980', 'quote': 'The Church lives an authentic life when she professes and proclaims mercy.', 'cite': 'Dives in misericordia, 13', 'note': 'Saint John Paul II’s encyclical on God, rich in mercy, written twenty years before he instituted this Sunday.'},
  'sources': [DMEN],
  'nameNote': 'Mercy, “misericordia” in Latin, is a heart, “cor,” moved by another’s misery.'},
 'short': {
  'it': ('Domenica della Divina Misericordia', 'Mio Signore e mio Dio', 'Oggi perdona qualcuno, o chiedi perdono, senza aspettare domani.', 'Gesù, confido in te. Amen.', 'Tommaso disse: Mio Signore e mio Dio.', 'Fiducia'),
  'pt': ('Domingo da Divina Misericórdia', 'Meu Senhor e meu Deus', 'Hoje perdoa alguém, ou pede perdão, sem esperar por amanhã.', 'Jesus, eu confio em vós. Amém.', 'Tomé disse: Meu Senhor e meu Deus.', 'Confiança'),
  'fr': ('Dimanche de la Divine Miséricorde', 'Mon Seigneur et mon Dieu', 'Aujourd’hui, pardonne à quelqu’un, ou demande pardon, sans attendre demain.', 'Jésus, j’ai confiance en toi. Amen.', 'Thomas dit : Mon Seigneur et mon Dieu.', 'Confiance'),
  'de': ('Sonntag der Barmherzigkeit', 'Mein Herr und mein Gott', 'Vergib heute jemandem oder bitte um Vergebung, ohne bis morgen zu warten.', 'Jesus, ich vertraue auf dich. Amen.', 'Thomas sagte: Mein Herr und mein Gott.', 'Vertrauen'),
  'la': ('Dominica II Paschae seu de divina Misericordia', 'Dominus meus et Deus meus', 'Hodie ignosce.', 'Iesu, in te confido. Amen.', 'Thomas dixit: Dominus meus et Deus meus.', 'Fiducia')},
 'bookShort': ('Dives in misericordia', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «misericordia»', 'la': 'Quid significet «misericordia»', 'en': 'What “mercy” means', 'it': 'Che cosa significa «misericordia»', 'pt': 'O que significa «misericórdia»', 'fr': 'Ce que signifie « miséricorde »', 'de': 'Was „Barmherzigkeit“ bedeutet', 'pl': 'Co znaczy „miłosierdzie”', 'tl': 'Ano ang kahulugan ng «awa»', 'sw': 'Maana ya «huruma»'},
 'names': {'la': 'Misericordia', 'es': 'Misericordia', 'it': 'Misericordia', 'pt': 'Misericórdia', 'fr': 'Miséricorde', 'en': 'Mercy', 'de': 'Barmherzigkeit', 'pl': 'Miłosierdzie', 'tl': 'Awa', 'sw': 'Huruma'},
 'feast': k('II Domingo de Pascua o de la Divina Misericordia, 4 de abril de 2027', 'Second Sunday of Easter, or of Divine Mercy, April 4, 2027', 'II Domenica di Pasqua o della Divina Misericordia, 4 aprile 2027', 'II Domingo da Páscoa ou da Divina Misericórdia, 4 de abril de 2027', 'IIe dimanche de Pâques ou de la Divine Miséricorde, 4 avril 2027', 'Zweiter Sonntag der Osterzeit, Sonntag der Barmherzigkeit, 4. April 2027', 'Dominica II Paschae'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2290, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Cenáculo', 'Jesús se aparece a los discípulos y a Tomás.'), ('en', 'Jerusalem, the Upper Room', 'Jesus appears to the disciples and to Thomas.'), ('it', 'Gerusalemme, Cenacolo', 'Gesù appare a Tommaso.'), ('pt', 'Jerusalém, Cenáculo', 'Jesus aparece a Tomé.'), ('fr', 'Jérusalem, le Cénacle', 'Jésus apparaît à Thomas.'), ('de', 'Jerusalem, Abendmahlssaal', 'Jesus erscheint Thomas.'), ('la', 'Hierosolyma, Cenaculum', 'Iesus Thomae apparet.')]}},
  {'lat': 50.0197, 'lon': 19.9339, 'year': '2000', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cracovia-Łagiewniki, Polonia', 'Santuario de la Divina Misericordia, donde vivió Santa Faustina.'), ('en', 'Kraków-Łagiewniki, Poland', 'Shrine of Divine Mercy, where Saint Faustina lived.'), ('it', 'Cracovia-Łagiewniki', 'Santuario della Divina Misericordia.'), ('pt', 'Cracóvia-Łagiewniki', 'Santuário da Divina Misericórdia.'), ('fr', 'Cracovie-Łagiewniki', 'Sanctuaire de la Divine Miséricorde.'), ('de', 'Krakau-Łagiewniki', 'Heiligtum der Barmherzigkeit.'), ('la', 'Cracovia', 'Sanctuarium divinae Misericordiae.')]}},
  {'lat': 37.3891, 'lon': -5.9845, 'year': '636', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sevilla, España', 'San Isidoro, arzobispo y doctor de la Iglesia.'), ('en', 'Seville, Spain', 'Saint Isidore, archbishop and doctor of the Church.'), ('it', 'Siviglia', 'Sant’Isidoro.'), ('pt', 'Sevilha', 'Santo Isidoro.'), ('fr', 'Séville', 'Saint Isidore.'), ('de', 'Sevilla', 'Hl. Isidor.'), ('la', 'Hispalis', 'Isidorus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Domingo de la Misericordia', 'lead': '«Jezu, ufam Tobie», «Jesús, en ti confío», el canto polaco de Paweł Bębenek con las palabras de la imagen de Santa Faustina; «Confitemini Domino», el salmo de hoy cantado en Taizé, y «O filii et filiae», el canto pascual que narra la duda y la fe de Tomás.'},
                'en': {'title': 'Music for Divine Mercy Sunday', 'lead': '“Jezu, ufam Tobie,” “Jesus, I trust in you,” Paweł Bębenek’s Polish hymn on the words of Saint Faustina’s image; “Confitemini Domino,” today’s psalm as sung at Taizé; and “O filii et filiae,” the Easter carol that tells of Thomas’s doubt and faith.'}},
 'hymns': [
  {'title': 'Jezu, ufam Tobie · Bębenek', 'lang': 'pl', 'sub': k('Canto polaco a la Divina Misericordia', 'Polish hymn to Divine Mercy', 'Canto polacco alla Divina Misericordia', 'Canto polaco à Divina Misericórdia', 'Chant polonais à la Divine Miséricorde', 'Polnisches Lied zur Barmherzigkeit', 'Cantus Polonicus'),
   'note': k('«Jesús, en ti confío»: las palabras que Santa Faustina pidió escribir al pie de la imagen.', '“Jesus, I trust in you”: the words Saint Faustina asked to be written under the image.', '', '', '', '', ''),
   'listen': [listen('Zespół Miłosierni', 'voice', 'https://www.youtube.com/watch?v=Le3zrf9YxP0')]},
  {'title': 'Confitemini Domino · Taizé', 'lang': 'la', 'sub': k('Salmo 117', 'Psalm 118', 'Salmo 118', 'Salmo 118', 'Psaume 118', 'Psalm 118', 'Psalmus CXVII'),
   'note': k('«Dad gracias al Señor porque es bueno»: el salmo de hoy, repetido como una oración del corazón.', '“Give thanks to the Lord, for he is good”: today’s psalm, repeated as a prayer of the heart.', '', '', '', '', ''),
   'listen': [listen('Catholique de France', 'choir', 'https://www.youtube.com/watch?v=Roww5--J-58')]},
  {'title': 'O filii et filiae', 'lang': 'la', 'sub': k('Canto pascual francés del siglo XV', 'Fifteenth-century French Easter carol', 'Canto pasquale', 'Canto pascal', 'Chant pascal', 'Osterlied', 'Canticum paschale'),
   'note': k('Sus estrofas cuentan la aparición a Tomás: «mira mis manos, mira mis pies».', 'Its verses tell of the appearance to Thomas: “see my hands, see my feet.”', '', '', '', '', ''),
   'listen': [listen('Schola St. Leonhard', 'chant', 'https://www.youtube.com/watch?v=N3s1Q-wQ8GE')]}],
 'playlistLabel': k('Domingo de la Misericordia: escucha las tres piezas seguidas', 'Divine Mercy Sunday: play all three pieces', 'Domenica della Misericordia: ascolta tutti i brani', 'Domingo da Misericórdia: ouve todas as peças', 'Dimanche de la Miséricorde : écoute les trois pièces', 'Sonntag der Barmherzigkeit: alle Stücke anhören', 'Dominica Misericordiae: omnia audi'),
 'bookDeep': {'links': [DM | {'lang': 'es'}, DMEN | {'lang': 'en'}],
  'es': {'title': 'Dives in misericordia', 'paras': [
   'El 30 de noviembre de 1980, San Juan Pablo II publicó Dives in misericordia, su segunda encíclica. El título viene de San Pablo: Dios, rico en misericordia.',
   'El primer capítulo parte de las palabras de Jesús a Felipe, «quien me ve a mí, ve al Padre»: en Cristo se hace visible el Padre misericordioso. El segundo muestra que la misericordia está en el corazón del mensaje de Jesús.',
   'El tercero recorre el Antiguo Testamento, donde Dios se revela una y otra vez como el que perdona y vuelve a empezar con su pueblo.',
   'El cuarto es una meditación sobre la parábola del hijo pródigo. El Papa se fija en el padre, que es fiel a su paternidad y al amor que siempre tuvo por su hijo, y que al abrazarlo le devuelve su dignidad.',
   'El quinto contempla el misterio pascual: en la cruz y en la Resurrección se revela hasta dónde llega la misericordia. El Resucitado, que muestra sus llagas, como a Tomás en el Evangelio de hoy, es el signo de un amor más fuerte que el pecado.',
   'Los últimos capítulos hablan de la Iglesia: vive una vida auténtica cuando profesa y proclama la misericordia, cuando acerca a las personas a sus fuentes, sobre todo al sacramento de la reconciliación, y cuando reza pidiendo misericordia para el mundo.',
   'San Juan Pablo II partió a la casa del Padre el 2 de abril de 2005, la víspera del Domingo de la Misericordia. La encíclica está gratis en la página del Vaticano y es una buena lectura para hoy.']},
  'en': {'title': 'Dives in misericordia', 'paras': [
   'On November 30, 1980, Saint John Paul II published Dives in misericordia, his second encyclical. The title comes from Saint Paul: God, rich in mercy.',
   'The first chapter starts from Jesus’ words to Philip, “whoever has seen me has seen the Father”: in Christ the merciful Father becomes visible. The second shows that mercy is at the heart of Jesus’ message.',
   'The third goes through the Old Testament, where God reveals himself again and again as the one who forgives and starts over with his people.',
   'The fourth is a meditation on the parable of the prodigal son. The Pope looks at the father, faithful to his fatherhood and to the love he always had for his son, who in embracing him gives him back his dignity.',
   'The fifth contemplates the paschal mystery: in the cross and the Resurrection we see how far mercy goes. The Risen One, who shows his wounds, as to Thomas in today’s Gospel, is the sign of a love stronger than sin.',
   'The last chapters speak of the Church: she lives an authentic life when she professes and proclaims mercy, when she brings people to its sources, above all the sacrament of reconciliation, and when she prays for mercy upon the world.',
   'Saint John Paul II went home to the Father on April 2, 2005, the eve of Divine Mercy Sunday. The encyclical is free on the Vatican website and is good reading for today.']}}}

if __name__ == '__main__':
    build(D)
