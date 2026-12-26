import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 20 de abril de 2027: martes de la IV semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-20'}
VN = {'label': 'Vatican News · Santos del 20 de abril: San Aniceto, papa', 'url': 'https://www.vaticannews.va/es/santos/04/20.html'}
IR = {'label': 'Benedicto XVI · Audiencia general del 28 de marzo de 2007: San Ireneo de Lyon (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070328.html'}
IREN = {'label': 'Benedict XVI · General Audience, March 28, 2007: Saint Irenaeus of Lyon (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070328.html'}

AM = ('Señor Jesús, / era invierno en Jerusalén, / y tú paseabas en el templo / por el pórtico de Salomón. / Y nos dices hoy: / mis ovejas escuchan mi voz, / yo las conozco / y ellas me siguen. / Yo les doy vida eterna; / no se perderán jamás, / y nadie las arrebatará de mi mano. / Mi Padre, que me las ha dado, / es más grande que todos, / y nadie puede arrebatarlas de la mano de mi Padre. / Yo y el Padre somos uno. // '
      'Hoy los Hechos cuentan / que en Antioquía muchos creyeron, / y que allí, por primera vez, / los discípulos fueron llamados cristianos. // '
      'Señor, / guárdame hoy en tu mano, / y que mi vida haga honor / al nombre de cristiano. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / en los montes santos están sus cimientos. // '
      'Hoy recordamos al papa San Aniceto. / San Policarpo vino desde Esmirna a hablar con él / sobre la fecha de la Pascua. / No se pusieron de acuerdo, / pero se despidieron en paz, / unidos en la misma fe. // '
      'Esta noche, / antes de dormir, / reza con cariño por alguien / con quien no piensas igual. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, it was winter in Jerusalem, and you were walking in the temple, in the portico of Solomon. And you tell us today: my sheep hear my voice, I know them and they follow me. I give them eternal life; they shall never perish, and no one will snatch them out of my hand. My Father, who has given them to me, is greater than all, and no one can snatch them out of the Father’s hand. The Father and I are one. '
         'Today the Acts tell us that in Antioch many believed, and that there, for the first time, the disciples were called Christians. Lord, keep me today in your hand, and may my life honor the name of Christian. Amen.')

D = {'date': '2027-04-20', 'slug': 'san-aniceto', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Aniceto, papa', 'title': 'El papa que recibió a San Policarpo en paz', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la IV semana de Pascua · Hch 11,19-26; Sal 86; Jn 10,22-30',
  'virtue': 'Paz en la diferencia',
  'gesture': 'Hoy escucha con calma a alguien que no piensa como tú.',
  'life': ['Aniceto nació en Siria y fue obispo de Roma desde hacia el año 155, en tiempos del emperador Marco Aurelio. Era una Iglesia todavía joven, que vivía entre persecuciones y debates.',
           'Una de las preguntas de su tiempo era cuándo celebrar la Pascua. Las Iglesias de Asia la celebraban el día catorce del mes judío de Nisán, cayera en el día que cayera; Roma la celebraba siempre en domingo.',
           'San Policarpo, obispo de Esmirna y discípulo del apóstol San Juan, viajó ya anciano a Roma para hablar con Aniceto. San Ireneo cuenta que no lograron ponerse de acuerdo, pero que no rompieron la comunión: Aniceto le dejó celebrar la Eucaristía en Roma, y se despidieron en paz.',
           'Aniceto partió a la casa del Padre hacia el año 166, y la tradición lo venera como mártir. Su encuentro con Policarpo sigue siendo un ejemplo de cómo dos santos pueden pensar distinto en lo que no es esencial y seguir unidos en la fe.'],
  'facts': ['San Aniceto fue papa desde hacia el año 155.', 'San Policarpo de Esmirna viajó a Roma para hablar con él sobre la fecha de la Pascua.', 'Aunque no se pusieron de acuerdo, se despidieron en comunión y en paz.'],
  'book': {'title': 'San Ireneo de Lyon', 'author': 'Benedicto XVI, 2007', 'quote': 'Donde está la Iglesia, allí está también el Espíritu de Dios.', 'cite': 'San Ireneo, citado en la audiencia general del 28 de marzo de 2007', 'note': 'La catequesis de Benedicto XVI sobre San Ireneo, discípulo de San Policarpo y quien nos contó el encuentro de Policarpo con San Aniceto.'},
  'sources': [EV, VN, IR],
  'nameNote': 'Aniceto viene del griego «aníketos»: invencible.'},
 'en': {'name': 'Saint Anicetus, Pope', 'title': 'The pope who received Saint Polycarp in peace', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Fourth Week of Easter · Acts 11:19-26; Ps 87; Jn 10:22-30',
  'virtue': 'Peace amid differences',
  'gesture': 'Today listen calmly to someone who thinks differently from you.',
  'life': ['Anicetus was born in Syria and was bishop of Rome from around 155, in the time of the emperor Marcus Aurelius. It was a still young Church, living amid persecutions and debates.',
           'One of the questions of his time was when to celebrate Easter. The Churches of Asia celebrated it on the fourteenth day of the Jewish month of Nisan, whatever day it fell on; Rome always celebrated it on a Sunday.',
           'Saint Polycarp, bishop of Smyrna and disciple of the apostle Saint John, traveled to Rome in his old age to speak with Anicetus. Saint Irenaeus tells that they could not agree, but did not break communion: Anicetus let him celebrate the Eucharist in Rome, and they parted in peace.',
           'Anicetus went home to the Father around 166, and tradition venerates him as a martyr. His meeting with Polycarp is still an example of how two saints can think differently about what is not essential and remain united in the faith.'],
  'facts': ['Saint Anicetus was pope from around 155.', 'Saint Polycarp of Smyrna traveled to Rome to speak with him about the date of Easter.', 'Though they did not agree, they parted in communion and in peace.'],
  'book': {'title': 'Saint Irenaeus of Lyon', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Irenaeus, disciple of Saint Polycarp and the one who told us of Polycarp’s meeting with Saint Anicetus.'},
  'sources': [IREN],
  'nameNote': 'Anicetus comes from the Greek “aniketos”: unconquerable.'},
 'short': {
  'it': ('Sant’Aniceto, papa', 'Il papa che accolse san Policarpo in pace', 'Oggi ascolta con calma chi non la pensa come te.', 'Signore, custodiscimi oggi nella tua mano. Amen.', 'San Policarpo andò a Roma a parlare con lui.', 'Pace nella diversità'),
  'pt': ('Santo Aniceto, papa', 'O papa que recebeu São Policarpo em paz', 'Hoje escuta com calma alguém que não pensa como tu.', 'Senhor, guarda-me hoje na tua mão. Amém.', 'São Policarpo foi a Roma falar com ele.', 'Paz na diferença'),
  'fr': ('Saint Anicet, pape', 'Le pape qui reçut saint Polycarpe en paix', 'Aujourd’hui, écoute calmement quelqu’un qui ne pense pas comme toi.', 'Seigneur, garde-moi aujourd’hui dans ta main. Amen.', 'Saint Polycarpe vint à Rome lui parler.', 'Paix dans la différence'),
  'de': ('Heiliger Anicet, Papst', 'Der Papst, der den hl. Polykarp in Frieden empfing', 'Hör heute in Ruhe jemandem zu, der anders denkt als du.', 'Herr, bewahre mich heute in deiner Hand. Amen.', 'Polykarp reiste nach Rom, um mit ihm zu sprechen.', 'Frieden trotz Verschiedenheit'),
  'la': ('Sanctus Anicetus, papa', 'Papa qui Polycarpum in pace suscepit', 'Hodie alium patienter audi.', 'Domine, custodi me in manu tua. Amen.', 'Polycarpus Romam venit.', 'Pax in diversitate')},
 'bookShort': ('Sanctus Irenaeus Lugdunensis', 'Benedictus XVI'),
 'names': {'la': 'Anicetus', 'es': 'Aniceto', 'it': 'Aniceto', 'pt': 'Aniceto', 'fr': 'Anicet', 'en': 'Anicetus', 'de': 'Anicet', 'pl': 'Anicet', 'tl': 'Aniceto', 'sw': 'Aniseto'},
 'feast': k('20 de abril', 'April 20', '20 aprile', '20 de abril', '20 avril', '20. April', 'XII Kalendas Maias'),
 'places': [
  {'lat': 41.9022, 'lon': 12.4539, 'year': '155', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Recibe a San Policarpo.'), ('en', 'Rome', 'He receives Saint Polycarp.'), ('it', 'Roma', 'Accoglie san Policarpo.'), ('pt', 'Roma', 'Recebe São Policarpo.'), ('fr', 'Rome', 'Il reçoit saint Polycarpe.'), ('de', 'Rom', 'Er empfängt Polykarp.'), ('la', 'Roma', 'Polycarpum suscipit.')]}},
  {'lat': 38.4237, 'lon': 27.1428, 'year': '155', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Esmirna (hoy Izmir)', 'Sede de San Policarpo.'), ('en', 'Smyrna (today Izmir)', 'See of Saint Polycarp.'), ('it', 'Smirne', 'Sede di san Policarpo.'), ('pt', 'Esmirna', 'Sede de São Policarpo.'), ('fr', 'Smyrne', 'Siège de saint Polycarpe.'), ('de', 'Smyrna', 'Bischofssitz Polykarps.'), ('la', 'Smyrna', 'Sedes Polycarpi.')]}},
  {'lat': 36.2021, 'lon': 36.1606, 'year': '40', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Antioquía', 'Allí los discípulos fueron llamados cristianos por primera vez.'), ('en', 'Antioch', 'There the disciples were first called Christians.'), ('it', 'Antiochia', 'Qui per la prima volta «cristiani».'), ('pt', 'Antioquia', 'Ali, pela primeira vez, «cristãos».'), ('fr', 'Antioche', 'Là, pour la première fois, « chrétiens ».'), ('de', 'Antiochia', 'Hier zuerst „Christen“ genannt.'), ('la', 'Antiochia', 'Primum christiani appellati.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Aniceto', 'lead': '«Victimae paschali laudes», la secuencia de Pascua, en el canto de Solesmes; «Christos anesti», «Cristo ha resucitado», el canto pascual de Oriente, la tradición de San Policarpo, y «Surrexit Christus» de Taizé, para celebrar la misma Pascua con una sola voz.'},
                'en': {'title': 'Music for Saint Anicetus', 'lead': '“Victimae paschali laudes,” the Easter sequence, sung at Solesmes; “Christos anesti,” “Christ is risen,” the Easter hymn of the East, Saint Polycarp’s tradition; and Taizé’s “Surrexit Christus,” to celebrate the same Easter with one voice.'}},
 'hymns': [
  {'title': 'Victimae paschali laudes', 'lang': 'la', 'sub': k('Secuencia de Pascua', 'Easter sequence', 'Sequenza di Pasqua', 'Sequência da Páscoa', 'Séquence de Pâques', 'Ostersequenz', 'Sequentia'),
   'note': k('La secuencia de Occidente para la Pascua, que Roma celebraba siempre en domingo.', 'The West’s Easter sequence, for the Easter that Rome always kept on Sunday.', '', '', '', '', ''),
   'listen': [listen('Monjes de Solesmes, dom Joseph Gajard', 'chant', 'https://www.youtube.com/watch?v=16dWntSFtyw')]},
  {'title': 'Christos anesti', 'lang': 'grc', 'sub': k('Tropario pascual bizantino', 'Byzantine Easter troparion', 'Tropario pasquale', 'Tropário pascal', 'Tropaire pascal', 'Ostertroparion', 'Troparium'),
   'note': k('El canto pascual de las Iglesias de Oriente, herederas de Esmirna y de San Policarpo.', 'The Easter hymn of the Eastern Churches, heirs of Smyrna and Saint Polycarp.', '', '', '', '', ''),
   'listen': [listen('Ars Gratia Populi', 'eastern', 'https://www.youtube.com/watch?v=k3ruT8wwY5U')]},
  {'title': 'Surrexit Christus · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Taizé-Gesang', 'Cantus Taizé'),
   'note': k('Una comunidad que reúne a cristianos de muchas Iglesias canta la misma Pascua.', 'A community that gathers Christians of many Churches sings the same Easter.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=ZywXuMyYnkw')]}],
 'playlistLabel': k('San Aniceto: escucha las tres piezas seguidas', 'Saint Anicetus: play all three pieces', 'Sant’Aniceto: ascolta tutti i brani', 'Santo Aniceto: ouve todas as peças', 'Saint Anicet : écoute les trois pièces', 'Hl. Anicet: alle Stücke anhören', 'S. Anicetus: omnia audi'),
 'bookDeep': {'links': [IR | {'lang': 'es'}, IREN | {'lang': 'en'}],
  'es': {'title': 'San Ireneo de Lyon', 'paras': [
   'El 28 de marzo de 2007, Benedicto XVI dedicó su audiencia general a San Ireneo, obispo de Lyon en el siglo II. Ireneo es un puente entre Oriente y Occidente.',
   'Nació en Esmirna hacia los años 135 o 140, y de joven escuchó a San Policarpo, el obispo que había conocido al apóstol San Juan. Por eso Ireneo es testigo de la fe de los apóstoles.',
   'En 177 era sacerdote en Lyon, en la Galia, y fue enviado a Roma con una carta de su comunidad. Al volver, la Iglesia de Lyon había sufrido la persecución, y lo eligieron obispo.',
   'Sus grandes obras son los cinco libros contra las herejías y una breve exposición de la predicación apostólica, que el Papa llama un primer catecismo.',
   'El Papa explica la gran idea de Ireneo: la verdadera tradición no es secreta ni de unos pocos elegidos, sino pública, la misma en todas partes, transmitida por los obispos sucesores de los apóstoles y guiada por el Espíritu Santo.',
   'Para Ireneo, la Iglesia de Roma es una garantía especial de esa tradición. Fue también él quien nos contó el encuentro de su maestro Policarpo con el papa Aniceto. Y resume: donde está la Iglesia, allí está también el Espíritu de Dios.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Irenaeus of Lyon', 'paras': [
   'On March 28, 2007, Benedict XVI devoted his general audience to Saint Irenaeus, bishop of Lyon in the second century. Irenaeus is a bridge between East and West.',
   'He was born in Smyrna around 135 or 140, and as a young man listened to Saint Polycarp, the bishop who had known the apostle Saint John. That is why Irenaeus is a witness to the faith of the apostles.',
   'In 177 he was a priest in Lyon, in Gaul, and was sent to Rome with a letter from his community. When he returned, the Church of Lyon had suffered persecution, and he was chosen bishop.',
   'His great works are the five books against heresies and a short exposition of the apostolic preaching, which the Pope calls a first catechism.',
   'The Pope explains Irenaeus’s great idea: true tradition is not secret or for a chosen few, but public, the same everywhere, handed on by the bishops who succeed the apostles and guided by the Holy Spirit.',
   'For Irenaeus, the Church of Rome is a special guarantee of that tradition. It was also he who told us of his teacher Polycarp’s meeting with Pope Anicetus. And he sums it up: where the Church is, there is the Spirit of God.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
