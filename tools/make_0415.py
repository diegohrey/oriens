import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 15 de abril de 2027: jueves de la III semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-15'}
VN = {'label': 'Vatican News · Santos del 15 de abril: San Abundio, clérigo vaticano', 'url': 'https://www.vaticannews.va/es/santos/04/15.html'}
EE = {'label': 'San Juan Pablo II · Ecclesia de Eucharistia, 2003 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_20030417_eccl-de-euch.html'}
EEEN = {'label': 'Saint John Paul II · Ecclesia de Eucharistia, 2003 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_20030417_eccl-de-euch.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / nadie puede venir a mí / si no lo atrae el Padre que me ha enviado. / Yo soy el pan vivo que ha bajado del cielo; / el que coma de este pan vivirá para siempre. // '
      'Hoy los Hechos cuentan / que Felipe se encontró en el camino / con un hombre de Etiopía / que leía al profeta Isaías y no lo entendía. / Felipe subió a su carro, / le anunció a Jesús, / y aquel hombre pidió el bautismo / y siguió su camino lleno de alegría. // '
      'Señor, / atráeme hoy hacia ti, / ponme en el camino de alguien que te busca, / y dame hoy tu pan para el viaje. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / venid a escuchar, / os contaré lo que el Señor ha hecho conmigo. // '
      'Hoy recordamos a San Abundio, / un servidor humilde de la basílica de San Pedro en Roma. / San Gregorio Magno contaba / que cumplía su servicio con gran dignidad. // '
      'Esta noche, / antes de dormir, / da gracias por los trabajos sencillos de tu día, / porque también ahí estaba Dios. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: no one can come to me unless the Father who sent me draws him. I am the living bread that came down from heaven; whoever eats this bread will live forever. Today the Acts tell us that Philip met on the road a man from Ethiopia who was reading the prophet Isaiah and did not understand it. '
         'Philip climbed into his chariot, proclaimed Jesus to him, and that man asked for baptism and went on his way rejoicing. Lord, draw me to you today, put me on the path of someone who is seeking you, and give me your bread for the journey. Amen.')

D = {'date': '2027-04-15', 'slug': 'san-abundio', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Abundio', 'title': 'El servidor humilde de la basílica de San Pedro', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la III semana de Pascua · Hch 8,26-40; Sal 65; Jn 6,44-51',
  'virtue': 'Humildad en el servicio',
  'gesture': 'Hoy haz con cuidado un trabajo sencillo que nadie va a ver.',
  'life': ['De San Abundio sabemos poco. Vivió en Roma en el siglo VI y fue clérigo de la basílica de San Pedro, donde se ocupaba del cuidado del templo y de su servicio diario.',
           'Lo conocemos gracias a San Gregorio Magno, que habló de él en sus Diálogos. Gregorio lo recuerda como un hombre humilde que cumplía su servicio con gran dignidad.',
           'San Gregorio cuenta también que, por la oración de Abundio, una persona enferma recobró la salud. Así lo transmite la tradición de la Iglesia.',
           'Abundio partió a la casa del Padre en el año 564. Su vida recuerda que la santidad también se vive en los trabajos sencillos: abrir la puerta, preparar el altar, cuidar la casa de Dios.'],
  'facts': ['San Abundio fue clérigo de la basílica de San Pedro en el siglo VI.', 'San Gregorio Magno habla de él en sus Diálogos.', 'Partió a la casa del Padre en el año 564.'],
  'book': {'title': 'Ecclesia de Eucharistia', 'author': 'San Juan Pablo II, 2003', 'quote': 'La Iglesia vive de la Eucaristía.', 'cite': 'Ecclesia de Eucharistia, 1', 'note': 'La última encíclica de San Juan Pablo II, firmada un Jueves Santo, sobre la Eucaristía, el pan vivo bajado del cielo del Evangelio de hoy.'},
  'sources': [EV, VN, EE],
  'nameNote': 'Abundio viene del latín «abundans», el que tiene en abundancia.'},
 'en': {'name': 'Saint Abundius', 'title': 'The humble servant of Saint Peter’s Basilica', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Third Week of Easter · Acts 8:26-40; Ps 66; Jn 6:44-51',
  'virtue': 'Humility in service',
  'gesture': 'Today do carefully a simple task no one will see.',
  'life': ['We know little of Saint Abundius. He lived in Rome in the sixth century and was a cleric of Saint Peter’s Basilica, where he looked after the church and its daily service.',
           'We know him thanks to Saint Gregory the Great, who spoke of him in his Dialogues. Gregory remembers him as a humble man who carried out his service with great dignity.',
           'Saint Gregory also tells that through Abundius’s prayer a sick person recovered. So the Church’s tradition hands it down.',
           'Abundius went home to the Father in 564. His life reminds us that holiness is also lived in simple tasks: opening the door, preparing the altar, caring for God’s house.'],
  'facts': ['Saint Abundius was a cleric of Saint Peter’s Basilica in the sixth century.', 'Saint Gregory the Great speaks of him in his Dialogues.', 'He went home to the Father in 564.'],
  'book': {'title': 'Ecclesia de Eucharistia', 'author': 'Saint John Paul II, 2003', 'quote': 'The Church draws her life from the Eucharist.', 'cite': 'Ecclesia de Eucharistia, 1', 'note': 'Saint John Paul II’s last encyclical, signed on a Holy Thursday, on the Eucharist, the living bread from heaven of today’s Gospel.'},
  'sources': [EEEN],
  'nameNote': 'Abundius comes from the Latin “abundans,” one who has in abundance.'},
 'short': {
  'it': ('Sant’Abbondio', 'L’umile servitore della basilica di San Pietro', 'Oggi fai con cura un lavoro semplice che nessuno vedrà.', 'Signore, attirami a te e dammi il tuo pane. Amen.', 'Ne parla san Gregorio Magno.', 'Umiltà nel servizio'),
  'pt': ('Santo Abúndio', 'O humilde servidor da basílica de São Pedro', 'Hoje faz com cuidado um trabalho simples que ninguém vai ver.', 'Senhor, atrai-me a ti e dá-me o teu pão. Amém.', 'São Gregório Magno fala dele.', 'Humildade no serviço'),
  'fr': ('Saint Abonde', 'L’humble serviteur de la basilique Saint-Pierre', 'Aujourd’hui, fais avec soin un travail simple que personne ne verra.', 'Seigneur, attire-moi à toi et donne-moi ton pain. Amen.', 'Saint Grégoire le Grand parle de lui.', 'Humilité dans le service'),
  'de': ('Heiliger Abundius', 'Der demütige Diener von Sankt Peter', 'Tu heute sorgfältig eine einfache Arbeit, die niemand sieht.', 'Herr, zieh mich zu dir und gib mir dein Brot. Amen.', 'Gregor der Große berichtet von ihm.', 'Demut im Dienst'),
  'la': ('Sanctus Abundius', 'Humilis minister basilicae Sancti Petri', 'Hodie opus humile diligenter fac.', 'Domine, trahe me ad te. Amen.', 'De eo Gregorius Magnus narrat.', 'Humilitas in ministerio')},
 'bookShort': ('Ecclesia de Eucharistia', 'Ioannes Paulus II'),
 'names': {'la': 'Abundius', 'es': 'Abundio', 'it': 'Abbondio', 'pt': 'Abúndio', 'fr': 'Abonde', 'en': 'Abundius', 'de': 'Abundius', 'pl': 'Abundiusz', 'tl': 'Abundio', 'sw': 'Abundio'},
 'feast': k('15 de abril', 'April 15', '15 aprile', '15 de abril', '15 avril', '15. April', 'XVII Kalendas Maias'),
 'places': [
  {'lat': 41.9022, 'lon': 12.4539, 'year': '564', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, basílica de San Pedro', 'Lugar de su servicio.'), ('en', 'Rome, Saint Peter’s Basilica', 'Place of his service.'), ('it', 'Roma, basilica di San Pietro', 'Luogo del suo servizio.'), ('pt', 'Roma, basílica de São Pedro', 'Lugar do seu serviço.'), ('fr', 'Rome, basilique Saint-Pierre', 'Lieu de son service.'), ('de', 'Rom, Petersdom', 'Ort seines Dienstes.'), ('la', 'Roma, basilica Sancti Petri', 'Locus ministerii.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Abundio', 'lead': '«Ego sum panis vivus», «yo soy el pan vivo», el Evangelio de hoy en la polifonía de William Byrd; «Adoro te devote», el himno eucarístico de Santo Tomás de Aquino, y «Sicut cervus», «como busca la cierva corrientes de agua», de Palestrina, para el etíope que buscaba a Dios en el camino.'},
                'en': {'title': 'Music for Saint Abundius', 'lead': '“Ego sum panis vivus,” “I am the living bread,” today’s Gospel in William Byrd’s polyphony; “Adoro te devote,” Saint Thomas Aquinas’s Eucharistic hymn; and “Sicut cervus,” “as the deer longs for running streams,” by Palestrina, for the Ethiopian who sought God on the road.'}},
 'hymns': [
  {'title': 'Ego sum panis vivus · Byrd', 'lang': 'la', 'sub': k('Motete sobre Juan 6', 'Motet on John 6', 'Mottetto su Giovanni 6', 'Moteto sobre João 6', 'Motet sur Jean 6', 'Motette über Johannes 6', 'Motettum'),
   'note': k('«Yo soy el pan vivo bajado del cielo»: las palabras exactas del Evangelio de hoy.', '“I am the living bread come down from heaven”: the very words of today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('OldPost661', 'polyphony', 'https://www.youtube.com/watch?v=18_Syc3FZDY')]},
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno de Santo Tomás de Aquino', 'Hymn of Saint Thomas Aquinas', 'Inno di san Tommaso', 'Hino de São Tomás', 'Hymne de saint Thomas', 'Hymnus des hl. Thomas', 'Hymnus'),
   'note': k('Para el que cuidaba el altar de San Pedro: adorar al Señor escondido en el pan.', 'For the one who cared for the altar of Saint Peter’s: adoring the Lord hidden in the bread.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]},
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Motete sobre el salmo 41', 'Motet on Psalm 42', 'Mottetto sul salmo 42', 'Moteto sobre o salmo 42', 'Motet sur le psaume 42', 'Motette über Psalm 42', 'Motettum'),
   'note': k('«Mi alma tiene sed de Dios»: como el etíope que leía a Isaías en el camino.', '“My soul thirsts for God”: like the Ethiopian reading Isaiah on the road.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=P7j1JEXWP3g')]}],
 'playlistLabel': k('San Abundio: escucha las tres piezas seguidas', 'Saint Abundius: play all three pieces', 'Sant’Abbondio: ascolta tutti i brani', 'Santo Abúndio: ouve todas as peças', 'Saint Abonde : écoute les trois pièces', 'Hl. Abundius: alle Stücke anhören', 'S. Abundius: omnia audi'),
 'bookDeep': {'links': [EE | {'lang': 'es'}, EEEN | {'lang': 'en'}],
  'es': {'title': 'Ecclesia de Eucharistia', 'paras': [
   'San Juan Pablo II firmó esta encíclica el Jueves Santo de 2003, en el año veinticinco de su pontificado. Fue la última de sus encíclicas.',
   'Empieza con una frase que lo resume todo: la Iglesia vive de la Eucaristía. En el pan y el vino consagrados, Cristo mismo está presente y sigue entregándose a los suyos.',
   'El primer capítulo se llama «Misterio de la fe». El Papa explica que la Misa hace presente el único sacrificio de la cruz, y que en ella recibimos al Señor resucitado.',
   'Los capítulos siguientes muestran que la Eucaristía edifica la Iglesia, que está unida a los apóstoles y a sus sucesores, y que pide vivir en comunión con toda la Iglesia.',
   'Un capítulo entero habla del decoro de la celebración: cuidar el templo, el altar y los cantos es una manera de decir con las cosas cuánto vale lo que se celebra. San Abundio lo hacía cada día en San Pedro.',
   'El último capítulo mira a María, «mujer eucarística», que llevó en su seno al mismo Jesús que recibimos en la comunión.',
   'El texto está gratis en la página del Vaticano. Se puede leer por capítulos, uno cada día.']},
  'en': {'title': 'Ecclesia de Eucharistia', 'paras': [
   'Saint John Paul II signed this encyclical on Holy Thursday 2003, in the twenty-fifth year of his pontificate. It was the last of his encyclicals.',
   'It begins with a sentence that sums it all up: the Church draws her life from the Eucharist. In the consecrated bread and wine, Christ himself is present and keeps giving himself to his own.',
   'The first chapter is called “The Mystery of Faith.” The Pope explains that the Mass makes present the one sacrifice of the cross, and that in it we receive the risen Lord.',
   'The following chapters show that the Eucharist builds the Church, that it is bound to the apostles and their successors, and that it calls for living in communion with the whole Church.',
   'A whole chapter speaks of the dignity of the celebration: caring for the church, the altar and the music is a way of saying with things how much what is celebrated is worth. Saint Abundius did it each day at Saint Peter’s.',
   'The last chapter looks to Mary, “woman of the Eucharist,” who carried in her womb the same Jesus we receive in communion.',
   'The text is free on the Vatican website. It can be read chapter by chapter, one each day.']}}}

if __name__ == '__main__':
    build(D)
