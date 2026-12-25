import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'Vatican News · Evangelio del día', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2027/01/02.html'}
BAS = {'label': 'Benedicto XVI · Catequesis sobre San Basilio, 4 de julio de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070704.html'}
GRE = {'label': 'Benedicto XVI · Catequesis sobre San Gregorio Nacianceno, 8 de agosto de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070808.html'}
OR43 = {'label': 'Gregory Nazianzen · Oration 43, on Basil the Great (New Advent)', 'url': 'https://www.newadvent.org/fathers/310243.htm'}

AM = ('Santos Basilio y Gregorio, / amigos en Dios, // ustedes estudiaron juntos / y conocían dos caminos: / el que llevaba a la iglesia / y el que llevaba a los maestros. / Y eligieron primero el de Dios. // '
      'Gracias por su amistad, / tan fuerte que parecían una sola alma en dos cuerpos. // '
      'Bendigan hoy a nuestros amigos, / a los de siempre / y a los que están lejos. / Que nuestras amistades nos acerquen a Dios. // '
      'Rueguen por los que estudian / y por los que enseñan, / para que busquen la verdad / con humildad. // Que la fe que ustedes defendieron / la recemos hoy en el Credo con amor. // '
      'Y pidan para nosotros, / como Basilio, / manos abiertas para los pobres. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Basilio cuenta que los cristianos / saludaban la luz de la tarde / con un himno muy antiguo: / «Luz gozosa». // '
      'Esta noche, / al encender una lámpara en casa, / da gracias por la luz de Cristo / que no se apaga. // '
      'Y da gracias también / por un amigo / que te acercó a Dios. // '
      'Basilio y Gregorio, / rueguen por nosotros / y por nuestros amigos. // Que el Señor guarde nuestro descanso. / Duerme en paz. // Amén.')
PR_EN = ('Saints Basil and Gregory, friends in God, you studied together and knew two roads: the one that led to the church and the one that led to the teachers. '
         'And you chose God’s road first. Thank you for your friendship, so strong that you seemed to be one soul in two bodies. Bless our friends today, old friends '
         'and those far away. May our friendships bring us closer to God. Pray for those who study and those who teach, that they may seek the truth with humility. May we pray the faith you defended in the Creed today with love. '
         'And ask for us, like Basil, open hands for the poor. Amen.')

D = {'date': '2027-01-02', 'slug': 'san-basilio-y-san-gregorio', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santos Basilio Magno y Gregorio Nacianceno', 'title': 'Obispos y doctores de la Iglesia', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de los santos Basilio Magno y Gregorio Nacianceno, obispos y doctores de la Iglesia · tiempo de Navidad',
  'virtue': 'La amistad que lleva a Dios',
  'gesture': 'Hoy escríbele a un amigo que te ha acercado a Dios y dale las gracias.',
  'life': ['Basilio y Gregorio nacieron hacia el año 330 en Capadocia, en la actual Turquía. Se conocieron de jóvenes y se reencontraron como estudiantes en Atenas, la gran ciudad del saber de su tiempo. Allí nació una amistad que duró toda la vida.',
           'Gregorio contó más tarde que conocían solo dos caminos en la ciudad: el que llevaba a la iglesia y el que llevaba a los maestros. Eran tan unidos que, según sus palabras, parecían tener una sola alma en dos cuerpos.',
           'Basilio fue obispo de Cesarea. Escribió reglas para los monjes que todavía inspiran la vida religiosa, organizó obras para los pobres y los enfermos y defendió que el Espíritu Santo es Dios, digno de la misma gloria que el Padre y el Hijo. Partió en el año 379.',
           'Gregorio, más contemplativo, fue obispo y un gran predicador. Por sus cinco discursos sobre la Trinidad la Iglesia de Oriente lo llama «el Teólogo». Partió en el año 390. Ambos son doctores de la Iglesia, y la liturgia los celebra juntos, como vivieron.'],
  'facts': ['Gregorio describió su amistad con Basilio diciendo que parecían «una sola alma en dos cuerpos» (Discurso 43).', 'San Basilio partió en el año 379, antes de cumplir cincuenta años, según Benedicto XVI.', 'La Iglesia de Oriente llama a San Gregorio Nacianceno «el Teólogo», por sus discursos sobre la Santísima Trinidad.'],
  'book': {'title': 'Discurso 43, en honor de San Basilio', 'author': 'San Gregorio Nacianceno, hacia 381', 'quote': '', 'cite': '', 'note': 'La oración fúnebre que Gregorio pronunció por su amigo Basilio: una de las páginas más hermosas sobre la amistad cristiana. La Iglesia lee un fragmento hoy en el Oficio de lectura.'},
  'sources': [EV, BAS, GRE],
  'nameNote': '«Basilio» viene del griego basileus, «rey»; «Gregorio», del griego gregorein, «velar, estar despierto».'},
 'en': {'name': 'Saints Basil the Great and Gregory Nazianzen', 'title': 'Bishops and Doctors of the Church', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saints Basil the Great and Gregory Nazianzen, bishops and Doctors of the Church · Christmas season',
  'virtue': 'Friendship that leads to God',
  'gesture': 'Today write to a friend who has brought you closer to God and thank them.',
  'life': ['Basil and Gregory were born around 330 in Cappadocia, in present-day Turkey. They met as young men and met again as students in Athens, the great city of learning of their time. There a friendship was born that lasted all their lives.',
           'Gregory later recalled that they knew only two roads in the city: the one to the church and the one to the teachers. They were so close that, in his words, “we seemed to have one soul, inhabiting two bodies.”',
           'Basil became bishop of Caesarea. He wrote rules for monks that still inspire religious life, organized works for the poor and the sick, and defended the divinity of the Holy Spirit, worthy of the same glory as the Father and the Son. He went home to God in 379.',
           'Gregory, more contemplative, became a bishop and a great preacher. For his five orations on the Trinity the Eastern Church calls him “the Theologian.” He went home to God in 390. Both are Doctors of the Church, and the liturgy celebrates them together, as they lived.'],
  'facts': ['Gregory described his friendship with Basil: “We seemed to have one soul, inhabiting two bodies” (Oration 43, 20).', 'Saint Basil died in 379, before he turned fifty, according to Benedict XVI.', 'The Eastern Church calls Saint Gregory Nazianzen “the Theologian,” for his orations on the Holy Trinity.'],
  'book': {'title': 'Oration 43, in honor of Saint Basil', 'author': 'Saint Gregory Nazianzen, around 381', 'quote': 'We seemed to have one soul, inhabiting two bodies.', 'cite': 'Oration 43, 20', 'note': 'The funeral oration Gregory gave for his friend Basil: one of the most beautiful pages on Christian friendship. The Church reads part of it today in the Office of Readings.'},
  'sources': [OR43, BAS],
  'nameNote': '“Basil” comes from the Greek basileus, “king”; “Gregory” from the Greek gregorein, “to keep watch.”'},
 'short': {
  'it': ('Santi Basilio Magno e Gregorio Nazianzeno', 'Vescovi e dottori della Chiesa', 'Oggi scrivi a un amico che ti ha avvicinato a Dio e ringrazialo.', 'Santi Basilio e Gregorio, amici in Dio, benedite i nostri amici e fate che le nostre amicizie ci avvicinino al Signore. Amen.', 'Amici dagli anni di studio ad Atene: «un’anima sola in due corpi».', 'L’amicizia che porta a Dio'),
  'pt': ('Santos Basílio Magno e Gregório Nazianzeno', 'Bispos e doutores da Igreja', 'Hoje escreve a um amigo que te aproximou de Deus e agradece-lhe.', 'Santos Basílio e Gregório, amigos em Deus, abençoai os nossos amigos e que as nossas amizades nos aproximem do Senhor. Amém.', 'Amigos desde os estudos em Atenas: «uma só alma em dois corpos».', 'A amizade que leva a Deus'),
  'fr': ('Saints Basile le Grand et Grégoire de Nazianze', 'Évêques et docteurs de l’Église', 'Aujourd’hui, écris à un ami qui t’a rapproché de Dieu et remercie-le.', 'Saints Basile et Grégoire, amis en Dieu, bénissez nos amis et que nos amitiés nous rapprochent du Seigneur. Amen.', 'Amis depuis leurs études à Athènes : « une seule âme en deux corps ».', 'L’amitié qui mène à Dieu'),
  'de': ('Heilige Basilius der Große und Gregor von Nazianz', 'Bischöfe und Kirchenlehrer', 'Schreib heute einem Freund, der dich näher zu Gott gebracht hat, und danke ihm.', 'Heilige Basilius und Gregor, Freunde in Gott, segnet unsere Freunde und lasst unsere Freundschaften uns näher zum Herrn führen. Amen.', 'Freunde seit dem Studium in Athen: „eine Seele in zwei Leibern“.', 'Freundschaft, die zu Gott führt'),
  'la': ('Sancti Basilius Magnus et Gregorius Nazianzenus', 'Episcopi et Ecclesiae doctores', 'Hodie amico scribe qui te ad Deum propius duxit.', 'Sancti Basili et Gregori, amici in Deo, benedicite amicis nostris. Amen.', 'Amici ab studiis Athenis: «una anima in duobus corporibus».', 'Amicitia quae ad Deum ducit')},
 'bookShort': ('Oratio XLIII', 'S. Gregorius Nazianzenus'),
 'names': {'la': 'Basilius et Gregorius', 'es': 'Basilio y Gregorio', 'it': 'Basilio e Gregorio', 'pt': 'Basílio e Gregório', 'fr': 'Basile et Grégoire', 'en': 'Basil and Gregory', 'de': 'Basilius und Gregor', 'pl': 'Bazyli i Grzegorz', 'tl': 'Basilio at Gregorio', 'sw': 'Basili na Gregori'},
 'feast': k('2 de enero', 'January 2', '2 gennaio', '2 de janeiro', '2 janvier', '2. Januar', 'Die II Ianuarii'),
 'places': [
  {'lat': 37.9838, 'lon': 23.7275, 'year': 'c. 350', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Atenas', 'Estudian juntos y nace su amistad.'), ('en', 'Athens', 'They study together and their friendship is born.'), ('it', 'Atene', 'Studiano insieme.'), ('pt', 'Atenas', 'Estudam juntos.'), ('fr', 'Athènes', 'Ils étudient ensemble.'), ('de', 'Athen', 'Sie studieren zusammen.'), ('la', 'Athenae', 'Simul student.')]}},
  {'lat': 38.7205, 'lon': 35.4826, 'year': '379', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cesarea de Capadocia', 'Basilio es obispo y sirve a los pobres; parte en 379.'), ('en', 'Caesarea in Cappadocia', 'Basil is bishop and serves the poor; goes home to God in 379.'), ('it', 'Cesarea di Cappadocia', 'Basilio vescovo.'), ('pt', 'Cesareia da Capadócia', 'Basílio bispo.'), ('fr', 'Césarée de Cappadoce', 'Basile évêque.'), ('de', 'Caesarea in Kappadokien', 'Basilius ist Bischof.'), ('la', 'Caesarea Cappadociae', 'Basilius episcopus.')]}},
  {'lat': 41.0082, 'lon': 28.9784, 'year': '381', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Constantinopla', 'Gregorio predica sus discursos sobre la Trinidad.'), ('en', 'Constantinople', 'Gregory preaches his orations on the Trinity.'), ('it', 'Costantinopoli', 'Gregorio predica sulla Trinità.'), ('pt', 'Constantinopla', 'Gregório prega sobre a Trindade.'), ('fr', 'Constantinople', 'Grégoire prêche sur la Trinité.'), ('de', 'Konstantinopel', 'Gregor predigt über die Dreifaltigkeit.'), ('la', 'Constantinopolis', 'Gregorius de Trinitate praedicat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Basilio y San Gregorio', 'lead': 'El himno de la luz de la tarde que Basilio ya llamaba antiguo, el mismo canto en la versión rusa de Rajmáninov y la antífona gregoriana de los obispos.'},
                'en': {'title': 'Music for Saints Basil and Gregory', 'lead': 'The evening-light hymn Basil already called ancient, the same text in Rachmaninoff’s Russian setting, and the Gregorian antiphon for bishops.'}},
 'hymns': [
  {'title': 'Phôs hilarón · Luz gozosa', 'lang': 'grc', 'sub': k('Himno cristiano griego de los primeros siglos', 'Early Christian Greek hymn', 'Inno cristiano greco dei primi secoli', 'Hino cristão grego dos primeiros séculos', 'Hymne chrétienne grecque des premiers siècles', 'Frühchristlicher griechischer Hymnus', 'Hymnus Graecus antiquus'),
   'note': k('San Basilio, en su tratado sobre el Espíritu Santo, menciona este himno de la luz de la tarde como una costumbre ya antigua de los cristianos.', 'Saint Basil, in his treatise on the Holy Spirit, mentions this evening-light hymn as an already ancient Christian custom.', '', '', '', '', ''),
   'listen': [listen('Miraculum Rosarum', 'chant', 'https://www.youtube.com/watch?v=vLUEDtsshY0')]},
  {'title': 'Svete tikhiy · Rajmáninov', 'lang': 'ru', 'sub': k('De las Vísperas, op. 37, 1915', 'From the All-Night Vigil, Op. 37, 1915', 'Dai Vespri, op. 37, 1915', 'Das Vésperas, op. 37, 1915', 'Des Vêpres, op. 37, 1915', 'Aus der Vesper, op. 37, 1915', 'Ex Vesperis, op. 37'),
   'note': k('El mismo himno de la luz, en eslavo antiguo, en la obra coral del compositor ruso Serguéi Rajmáninov.', 'The same hymn of light, in Church Slavonic, in the choral masterpiece of the Russian composer Sergei Rachmaninoff.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=Hf8cIF2Ly-8')]},
  {'title': 'Ecce sacerdos magnus', 'lang': 'la', 'sub': k('Antífona gregoriana para los obispos', 'Gregorian antiphon for bishops', 'Antifona gregoriana per i vescovi', 'Antífona gregoriana para os bispos', 'Antienne grégorienne pour les évêques', 'Gregorianische Antiphon für Bischöfe', 'Antiphona pro episcopis'),
   'note': k('«He aquí el gran sacerdote, que en sus días agradó a Dios»: la antífona con que se recibe a un obispo y se celebra a los santos pastores.', '“Behold the great priest, who in his days pleased God”: the antiphon used to welcome a bishop and to honor holy pastors.', '', '', '', '', ''),
   'latin': ['Ecce sacerdos magnus,\nqui in diebus suis placuit Deo.'],
   'tr': k(['He aquí el gran sacerdote,\nque en sus días agradó a Dios.'], ['Behold the great priest,\nwho in his days pleased God.'], ['Ecco il grande sacerdote,\nche nei suoi giorni piacque a Dio.'], ['Eis o grande sacerdote,\nque em seus dias agradou a Deus.'], ['Voici le grand prêtre,\nqui en ses jours plut à Dieu.'], ['Siehe, der Hohepriester,\nder in seinen Tagen Gott gefiel.'], ['']),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=0jXrDZvgTLM')]}],
 'playlistLabel': k('Basilio y Gregorio: escucha las tres piezas seguidas', 'Basil and Gregory: play all three pieces', 'Basilio e Gregorio: ascolta tutti i brani', 'Basílio e Gregório: ouve todas as peças', 'Basile et Grégoire : écoute les trois pièces', 'Basilius und Gregor: alle Stücke anhören', 'Basilius et Gregorius: omnia audi'),
 'bookDeep': {'links': [OR43 | {'lang': 'en'}, GRE | {'lang': 'es'}, BAS | {'lang': 'es'}],
  'es': {'title': 'Discurso 43, de San Gregorio Nacianceno', 'paras': [
   'El Discurso 43 es la oración fúnebre que San Gregorio Nacianceno pronunció en honor de su amigo San Basilio, unos dos años después de su partida, hacia el año 381. Es uno de los textos más largos y cuidados de la literatura cristiana antigua.',
   'Gregorio no lo escribió solo como un elogio oficial. Lo escribió como amigo: había compartido con Basilio los estudios, la vocación, las luchas por la fe y también algunos desacuerdos. Por eso el texto tiene la verdad de quien conoció de cerca al santo.',
   'La idea central es que la amistad verdadera nace de buscar juntos a Dios. Gregorio cuenta que en Atenas solo conocían dos caminos, el de la iglesia y el de los maestros, y que el primero valía más. Por eso su amistad no se apagó con los años.',
   'El discurso recorre la vida de Basilio: su familia de santos, sus estudios, su vida de monje, su servicio como obispo de Cesarea, su cuidado de los pobres y los enfermos, y su valentía ante el poder del emperador cuando defendió la fe.',
   'Siguen sirviendo dos ideas: que los buenos amigos se ayudan a ser mejores, no solo a pasarla bien; y que la caridad concreta, como la de Basilio con los enfermos, es parte inseparable de la fe.',
   'Encaja con el día de hoy porque la Iglesia lee un fragmento de este discurso en el Oficio de lectura del 2 de enero. Para un cuarto de hora, lee los números 19 a 22, donde Gregorio cuenta la vida de los dos amigos en Atenas. Está gratis en inglés; en español, Benedicto XVI lo resume en sus catequesis.']},
  'en': {'title': 'Oration 43, by Saint Gregory Nazianzen', 'paras': [
   'Oration 43 is the funeral oration Saint Gregory Nazianzen delivered in honor of his friend Saint Basil, some two years after Basil’s passing, around 381. It is one of the longest and most carefully written texts of ancient Christian literature.',
   'Gregory did not write it only as an official eulogy. He wrote it as a friend: he had shared with Basil his studies, his vocation, the struggles for the faith and some disagreements too. That is why the text has the truth of someone who knew the saint closely.',
   'The central idea is that true friendship is born of seeking God together. Gregory recalls that in Athens they knew only two ways, the way to the church and the way to the teachers, and that the first was of greater value. That is why their friendship did not fade with the years.',
   'The oration traces Basil’s life: his family of saints, his studies, his life as a monk, his service as bishop of Caesarea, his care for the poor and the sick, and his courage before the emperor’s power when he defended the faith.',
   'Two ideas still help: that good friends help each other become better, not only have a good time; and that concrete charity, like Basil’s with the sick, is an inseparable part of faith.',
   'It fits today because the Church reads part of this oration in the Office of Readings on January 2. For a quarter of an hour, read sections 19 to 22, where Gregory tells of the two friends’ life in Athens. It is free online in English.']}}}

if __name__ == '__main__':
    build(D)
