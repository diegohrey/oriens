import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 31 de marzo de 2027: miércoles de la octava de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-31'}
MN = {'label': 'Juan Pablo II · Mane nobiscum Domine, para el Año de la Eucaristía, 7 de octubre de 2004 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/2004/documents/hf_jp-ii_apl_20041008_mane-nobiscum-domine.html'}
MNEN = {'label': 'John Paul II · Mane nobiscum Domine, for the Year of the Eucharist, October 7, 2004 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/2004/documents/hf_jp-ii_apl_20041008_mane-nobiscum-domine.html'}

AM = ('Señor Jesús resucitado, / dos discípulos iban de camino a Emaús, / tristes, / hablando de todo lo que había pasado. / Tú te acercaste y caminaste con ellos, / pero sus ojos no podían reconocerte. // '
      'Les explicaste las Escrituras, / empezando por Moisés y los profetas, / y su corazón ardía mientras les hablabas por el camino. // '
      'Al llegar, te rogaron: / quédate con nosotros, / porque atardece y el día va de caída. / Entraste, / tomaste el pan, / pronunciaste la bendición, / lo partiste y se lo diste. / Entonces se les abrieron los ojos / y te reconocieron. // '
      'Señor, / quédate con nosotros, / cuando atardece en nuestra vida, / cuando estamos tristes / o hemos perdido la esperanza. / Haz arder nuestro corazón / y ábrenos los ojos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Como los discípulos de Emaús, / di esta noche a Jesús: / quédate con nosotros, Señor, / porque atardece. // '
      'Pedro dijo hoy al hombre que pedía limosna en la puerta del templo: / no tengo plata ni oro, / pero lo que tengo te doy: / en nombre de Jesucristo, levántate y camina. // '
      'Señor, / levántanos también a nosotros / de todo lo que nos paraliza, / y haz que caminemos contigo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, two disciples were on the road to Emmaus, sad, talking about all that had happened. You came near and walked with them, but their eyes could not recognize you. You explained the Scriptures to them, beginning with Moses and the prophets, and their hearts burned as you spoke to them on the road. '
         'When they arrived, they urged you: stay with us, for it is evening and the day is now far spent. You went in, took the bread, said the blessing, broke it and gave it to them. Then their eyes were opened and they recognized you. Lord, stay with us when evening falls in our life, when we are sad or have lost hope. Set our hearts on fire and open our eyes. Amen.')

D = {'date': '2027-03-31', 'slug': 'miercoles-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Miércoles de Pascua', 'title': 'Quédate con nosotros', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la octava de Pascua · Hch 3,1-10; Sal 105; Lc 24,13-35',
  'virtue': 'Caminar con Jesús',
  'gesture': 'Hoy acompaña a alguien que va triste y escúchalo sin prisa.',
  'life': ['El miércoles de la octava de Pascua la Iglesia lee el camino de Emaús. Ese mismo domingo, dos discípulos iban a una aldea llamada Emaús, a unos once kilómetros de Jerusalén, conversando con tristeza sobre lo que había pasado. Jesús se acercó y caminó con ellos, pero no lo reconocieron.',
           'Le contaron lo de Jesús de Nazaret y su esperanza perdida. Jesús, empezando por Moisés y los profetas, les explicó lo que las Escrituras decían de él. Al llegar a la aldea, le insistieron: quédate con nosotros, porque atardece y el día va de caída. Y entró para quedarse con ellos.',
           'Sentado a la mesa, tomó el pan, pronunció la bendición, lo partió y se lo dio. Entonces se les abrieron los ojos y lo reconocieron, pero él desapareció de su vista. Se dijeron: ¿no ardía nuestro corazón mientras nos hablaba por el camino? Y en ese mismo momento volvieron a Jerusalén a contar que lo habían reconocido al partir el pan.',
           'La primera lectura cuenta el primer milagro de los apóstoles: Pedro y Juan suben al templo para la oración de la tarde, y un hombre paralítico de nacimiento les pide limosna en la puerta llamada Hermosa. Pedro le dice: no tengo plata ni oro, pero lo que tengo te doy: en nombre de Jesucristo Nazareno, levántate y anda.'],
  'facts': ['Los discípulos reconocieron a Jesús al partir el pan.', 'Emaús estaba a unos once kilómetros de Jerusalén.', 'Pedro curó a un paralítico en la puerta Hermosa del templo.'],
  'book': {'title': 'Mane nobiscum Domine', 'author': 'Juan Pablo II, 2004', 'quote': 'Quédate con nosotros, Señor, porque atardece y el día va de caída.', 'cite': 'Mane nobiscum Domine, 1, citando Lc 24,29', 'note': 'La carta con la que Juan Pablo II abrió el Año de la Eucaristía, tomando como imagen el camino de Emaús.'},
  'sources': [EV, MN],
  'nameNote': 'El lugar exacto de Emaús todavía se discute: la tradición propone varias aldeas cerca de Jerusalén.'},
 'en': {'name': 'Easter Wednesday', 'title': 'Stay with us', 'prayer': PR_EN,
  'liturgy': 'Wednesday within the Octave of Easter · Acts 3:1-10; Ps 105; Lk 24:13-35',
  'virtue': 'Walking with Jesus',
  'gesture': 'Today walk with someone who is sad and listen without hurry.',
  'life': ['On Wednesday of the Easter octave the Church reads the road to Emmaus. That same Sunday, two disciples were going to a village called Emmaus, about seven miles from Jerusalem, talking sadly about what had happened. Jesus came near and walked with them, but they did not recognize him.',
           'They told him about Jesus of Nazareth and their lost hope. Jesus, beginning with Moses and the prophets, explained to them what the Scriptures said about him. When they reached the village, they urged him: stay with us, for it is evening and the day is now far spent. And he went in to stay with them.',
           'At table, he took the bread, said the blessing, broke it and gave it to them. Then their eyes were opened and they recognized him, but he vanished from their sight. They said to each other: were not our hearts burning within us while he talked to us on the road? And at that very hour they returned to Jerusalem to tell how they had recognized him in the breaking of the bread.',
           'The first reading tells of the apostles’ first miracle: Peter and John go up to the temple for afternoon prayer, and a man lame from birth asks them for alms at the gate called Beautiful. Peter tells him: I have no silver or gold, but what I have I give you: in the name of Jesus Christ of Nazareth, rise and walk.'],
  'facts': ['The disciples recognized Jesus in the breaking of the bread.', 'Emmaus was about seven miles from Jerusalem.', 'Peter healed a lame man at the Beautiful Gate of the temple.'],
  'book': {'title': 'Mane nobiscum Domine', 'author': 'John Paul II, 2004', 'quote': '', 'cite': '', 'note': 'The letter with which John Paul II opened the Year of the Eucharist, taking the road to Emmaus as its image.'},
  'sources': [MNEN],
  'nameNote': 'The exact site of Emmaus is still debated: tradition proposes several villages near Jerusalem.'},
 'short': {
  'it': ('Mercoledì di Pasqua', 'Resta con noi', 'Oggi accompagna qualcuno che è triste e ascoltalo senza fretta.', 'Resta con noi, Signore, perché si fa sera. Amen.', 'Lo riconobbero allo spezzare del pane.', 'Camminare con Gesù'),
  'pt': ('Quarta-feira de Páscoa', 'Fica conosco', 'Hoje acompanha alguém que está triste e escuta-o sem pressa.', 'Fica conosco, Senhor, porque já é tarde. Amém.', 'Reconheceram-no ao partir o pão.', 'Caminhar com Jesus'),
  'fr': ('Mercredi de Pâques', 'Reste avec nous', 'Aujourd’hui, accompagne quelqu’un de triste et écoute-le sans hâte.', 'Reste avec nous, Seigneur, car le soir tombe. Amen.', 'Ils le reconnurent à la fraction du pain.', 'Marcher avec Jésus'),
  'de': ('Mittwoch der Osteroktav', 'Bleib bei uns', 'Begleite heute jemanden, der traurig ist, und hör ihm in Ruhe zu.', 'Bleib bei uns, Herr, denn es will Abend werden. Amen.', 'Sie erkannten ihn am Brechen des Brotes.', 'Mit Jesus gehen'),
  'la': ('Feria IV infra octavam Paschae', 'Mane nobiscum', 'Hodie tristem comitare.', 'Mane nobiscum, Domine, quoniam advesperascit. Amen.', 'Cognoverunt eum in fractione panis.', 'Cum Iesu ambulare')},
 'bookShort': ('Mane nobiscum Domine', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «Emaús»', 'la': 'Quid significet «Emmaus»', 'en': 'What “Emmaus” means', 'it': 'Che cosa significa «Emmaus»', 'pt': 'O que significa «Emaús»', 'fr': 'Ce que signifie « Emmaüs »', 'de': 'Was „Emmaus“ bedeutet', 'pl': 'Co znaczy „Emaus”', 'tl': 'Ano ang kahulugan ng «Emaus»', 'sw': 'Maana ya «Emau»'},
 'names': {'la': 'Emmaus', 'es': 'Emaús', 'it': 'Emmaus', 'pt': 'Emaús', 'fr': 'Emmaüs', 'en': 'Emmaus', 'de': 'Emmaus', 'pl': 'Emaus', 'tl': 'Emaus', 'sw': 'Emau'},
 'feast': k('Miércoles de la octava de Pascua, 31 de marzo de 2027', 'Wednesday of the Easter octave, March 31, 2027', 'Mercoledì di Pasqua, 31 marzo 2027', 'Quarta-feira de Páscoa, 31 de março de 2027', 'Mercredi de Pâques, 31 mars 2027', 'Mittwoch der Osteroktav, 31. März 2027', 'Feria IV infra octavam Paschae'),
 'places': [
  {'lat': 31.8389, 'lon': 34.9894, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Emaús', 'Uno de los lugares que la tradición identifica con la aldea de los dos discípulos.'), ('en', 'Emmaus', 'One of the sites tradition identifies with the two disciples’ village.'), ('it', 'Emmaus', 'Uno dei luoghi della tradizione.'), ('pt', 'Emaús', 'Um dos lugares da tradição.'), ('fr', 'Emmaüs', 'Un des lieux de la tradition.'), ('de', 'Emmaus', 'Einer der überlieferten Orte.'), ('la', 'Emmaus', 'Locus traditionis.')]}},
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, la puerta Hermosa del templo', 'Pedro cura al paralítico.'), ('en', 'Jerusalem, the Beautiful Gate of the temple', 'Peter heals the lame man.'), ('it', 'Gerusalemme, Porta Bella', 'Pietro guarisce lo storpio.'), ('pt', 'Jerusalém, Porta Formosa', 'Pedro cura o coxo.'), ('fr', 'Jérusalem, la Belle Porte', 'Pierre guérit le boiteux.'), ('de', 'Jerusalem, die Schöne Pforte', 'Petrus heilt den Gelähmten.'), ('la', 'Hierosolyma, Porta Speciosa', 'Petrus claudum sanat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del miércoles de Pascua', 'lead': '«Bleib bei uns», «quédate con nosotros», las palabras de los discípulos de Emaús en el Abendlied de Josef Rheinberger y en el coro inicial de la cantata BWV 6 de Bach, y el himno de las Vísperas de Pascua, «Ad cenam Agni providi».'},
                'en': {'title': 'Music for Easter Wednesday', 'lead': '“Bleib bei uns,” “stay with us,” the words of the Emmaus disciples, in Josef Rheinberger’s Abendlied and in the opening chorus of Bach’s cantata BWV 6, and the Easter Vespers hymn “Ad cenam Agni providi.”'}},
 'hymns': [
  {'title': 'Abendlied · Rheinberger', 'lang': 'de', 'sub': k('Lucas 24,29, op. 69 n.º 3', 'Luke 24:29, Op. 69 No. 3', 'Luca 24,29', 'Lucas 24,29', 'Luc 24,29', 'Lukas 24,29', 'Lucas XXIV, 29'),
   'note': k('«Quédate con nosotros, porque atardece»: seis voces que piden a Jesús que no se vaya.', '“Stay with us, for it is toward evening”: six voices asking Jesus not to leave.', '', '', '', '', ''),
   'listen': [listen('Klaus Breuninger', 'choir', 'https://www.youtube.com/watch?v=bM7y3AlEAIQ')]},
  {'title': 'Bleib bei uns, BWV 6 · Bach', 'lang': 'de', 'sub': k('Cantata para el lunes de Pascua', 'Cantata for Easter Monday', 'Cantata per il lunedì di Pasqua', 'Cantata para segunda-feira de Páscoa', 'Cantate pour le lundi de Pâques', 'Kantate zum Ostermontag', 'Cantata'),
   'note': k('El coro con el que Bach abre su cantata sobre Emaús, como un atardecer que se hace oración.', 'The chorus with which Bach opens his Emmaus cantata, like an evening becoming prayer.', '', '', '', '', ''),
   'listen': [listen('Collegium Vocale Gent', 'orchestra', 'https://www.youtube.com/watch?v=enpOZJAbgLg')]},
  {'title': 'Ad cenam Agni providi', 'lang': 'la', 'sub': k('Himno de las Vísperas de Pascua', 'Easter Vespers hymn', 'Inno dei Vespri di Pasqua', 'Hino das Vésperas da Páscoa', 'Hymne des Vêpres de Pâques', 'Hymnus der Ostervesper', 'Hymnus ad Vesperas'),
   'note': k('«Llamados a la cena del Cordero»: el himno de la tarde pascual, cuando Jesús parte el pan.', '“At the Lamb’s high feast we sing”: the hymn of Easter evening, when Jesus breaks the bread.', '', '', '', '', ''),
   'listen': [listen('Cantori Gregoriani', 'chant', 'https://www.youtube.com/watch?v=g6VnvMlNfbM')]}],
 'playlistLabel': k('Miércoles de Pascua: escucha las tres piezas seguidas', 'Easter Wednesday: play all three pieces', 'Mercoledì di Pasqua: ascolta tutti i brani', 'Quarta-feira de Páscoa: ouve todas as peças', 'Mercredi de Pâques : écoute les trois pièces', 'Mittwoch der Osteroktav: alle Stücke anhören', 'Feria IV Paschae: omnia audi'),
 'bookDeep': {'links': [MN | {'lang': 'es'}, MNEN | {'lang': 'en'}],
  'es': {'title': 'Mane nobiscum Domine', 'paras': [
   'El 7 de octubre de 2004, San Juan Pablo II publicó la carta apostólica Mane nobiscum Domine, «quédate con nosotros, Señor», para abrir el Año de la Eucaristía, de octubre de 2004 a octubre de 2005.',
   'El año empezaba con el Congreso Eucarístico Internacional de Guadalajara, en México, y terminaba con el Sínodo de los Obispos sobre la Eucaristía.',
   'La carta empieza con la escena de Emaús: los discípulos piden a Jesús que se quede porque atardece, y se les abren los ojos cuando parte el pan. Juan Pablo II ve en esa escena todo el misterio de la Eucaristía: la Palabra que hace arder el corazón y el Pan que abre los ojos.',
   'El segundo capítulo presenta la Eucaristía como misterio de luz: la mesa de la Palabra y la del Pan, el banquete y el sacrificio, la presencia real de Cristo, la celebración y la adoración.',
   'El tercero la presenta como fuente de comunión, y pide redescubrir la misa del domingo. El cuarto, como principio de misión: quien ha reconocido a Jesús al partir el pan sale, como los de Emaús, a contarlo, y aprende a servir a los pobres.',
   'Termina con un llamado a obispos, sacerdotes, religiosos, laicos y jóvenes, y con la mirada puesta en María, modelo de vida eucarística.',
   'La carta está gratis en la página del Vaticano y se lee en media hora; su introducción, en cinco minutos, es perfecta para hoy.']},
  'en': {'title': 'Mane nobiscum Domine', 'paras': [
   'On October 7, 2004, Saint John Paul II published the apostolic letter Mane nobiscum Domine, “stay with us, Lord,” to open the Year of the Eucharist, from October 2004 to October 2005.',
   'The year began with the International Eucharistic Congress in Guadalajara, Mexico, and ended with the Synod of Bishops on the Eucharist.',
   'The letter begins with the scene at Emmaus: the disciples ask Jesus to stay because it is evening, and their eyes are opened when he breaks the bread. John Paul II sees in that scene the whole mystery of the Eucharist: the Word that sets the heart on fire and the Bread that opens the eyes.',
   'The second chapter presents the Eucharist as a mystery of light: the table of the Word and of the Bread, banquet and sacrifice, Christ’s real presence, celebration and adoration.',
   'The third presents it as the source of communion and asks us to rediscover Sunday Mass. The fourth, as the principle of mission: whoever has recognized Jesus in the breaking of the bread goes out, like the Emmaus disciples, to tell of it, and learns to serve the poor.',
   'It ends with an appeal to bishops, priests, religious, laity and young people, with eyes fixed on Mary, model of Eucharistic life.',
   'The letter is free on the Vatican website and takes half an hour to read; its introduction, five minutes, is perfect for today.']}}}

if __name__ == '__main__':
    build(D)
