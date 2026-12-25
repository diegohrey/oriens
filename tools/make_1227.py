import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día (Lc 2,22.39-40)', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/27.html'}
VN = {'label': 'Vatican News · Sagrada Familia de Nazaret', 'url': 'https://www.vaticannews.va/es/fiestas-liturgicas/sagrada-familia-de-nazaret.html'}
CAL = {'label': 'EWTN Noticias · Calendario litúrgico de diciembre de 2026', 'url': 'https://www.ewtnnews.com/es/eventos/calendario-liturgico-diciembre-2026'}
AL_ES = 'https://www.vatican.va/content/francesco/es/apost_exhortations/documents/papa-francesco_esortazione-ap_20160319_amoris-laetitia.html'
AL_EN = 'https://www.vatican.va/content/dam/francesco/pdf/apost_exhortations/documents/papa-francesco_esortazione-ap_20160319_amoris-laetitia_en.pdf'

AM = ('Jesús, María y José, / familia de Nazaret, // también ustedes conocieron el camino largo, / el exilio, / el trabajo de cada día / y la angustia de buscar al Hijo perdido. // '
      'Miren hoy a nuestras familias / tal como son: / las unidas y las heridas, / las grandes y las de una sola persona. // '
      'Enséñennos a perdonarnos pronto, / a escucharnos sin prisa / y a sentarnos juntos a la mesa. // '
      'José, / cuida a los papás que trabajan / y a los que buscan trabajo. // María, / acompaña a las mamás cansadas / y a los abuelos que esperan una visita. // '
      'Niño Jesús, / bendice a los niños de nuestra casa / y a los que hoy no tienen casa. // '
      'Que en cada casa / haya un poco de Nazaret. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El papa Francisco nos recordó / tres palabras para cada familia: / permiso, / gracias / y perdón. // '
      'Antes de dormir, / di alguna de las tres / a alguien de tu casa. / Si estás lejos de los tuyos, / dila en tu oración: / Dios la lleva. // '
      'San Juan, el discípulo amado, / nos enseña que Dios es amor. // '
      'Jesús, María y José, / bendigan esta noche a toda nuestra familia, / a los que están / y a los que ya partieron. // Amén.')
PR_EN = ('Jesus, Mary and Joseph, family of Nazareth, you too knew the long road, exile, daily work and the anguish of searching for the lost Son. '
         'Look today at our families just as they are: united and wounded, large and those of a single person. Teach us to forgive each other quickly, '
         'to listen without hurry and to sit down together at table. Joseph, look after parents who work and those looking for work. Mary, stay with tired mothers '
         'and with grandparents waiting for a visit. Child Jesus, bless the children of our home and those who have no home today. May every home have a little of Nazareth. Amen.')

D = {'date': '2026-12-27', 'slug': 'sagrada-familia', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Sagrada Familia de Jesús, María y José', 'title': 'Domingo de la Sagrada Familia', 'am': AM, 'pm': PM,
  'liturgy': 'Fiesta de la Sagrada Familia · domingo de la Octava de Navidad (este año no se celebra San Juan Evangelista)',
  'virtue': 'La paciencia que hace hogar',
  'gesture': 'Hoy di en casa «permiso», «gracias» y «perdón», y siéntate a la mesa sin el celular.',
  'life': ['El domingo que sigue a la Navidad, la Iglesia mira a Jesús, María y José juntos. El Hijo de Dios no llegó al mundo solo: nació en una familia, aprendió a hablar con María y a trabajar con José, y creció en un pueblo pequeño de Galilea llamado Nazaret.',
           'El Evangelio de hoy (Lc 2,22.39-40) cuenta que, cumplido lo que mandaba la ley, volvieron a Nazaret, y que el niño «crecía y se fortalecía, lleno de sabiduría». La primera lectura recuerda a Abraham y Sara, que recibieron un hijo cuando ya no lo esperaban.',
           'Fue una familia que conoció el camino y la prueba: el viaje a Belén, el nacimiento lejos de casa, la huida a Egipto, el trabajo de cada día y la angustia de buscar al hijo perdido en Jerusalén. No fue una familia sin dificultades, sino una familia unida en Dios.',
           'Por eso hoy se reza por todas las familias tal como son. El papa Francisco recordó en Amoris laetitia que el amor de la familia se cuida con gestos pequeños, como pedir permiso, dar las gracias y pedir perdón.'],
  'facts': ['La fiesta nació en Canadá en el siglo XIX y se extendió a toda la Iglesia desde 1920, según Vatican News.', 'Se celebra el domingo que sigue a la Navidad; cuando entre el 25 de diciembre y el 1 de enero no hay domingo, pasa al 30 de diciembre.', 'Este año coincide con el 27 de diciembre, día de San Juan Evangelista, que por eso no se celebra.'],
  'book': {'title': 'Amoris laetitia', 'author': 'Francisco, 2016', 'quote': '', 'cite': '', 'note': 'La exhortación del papa Francisco sobre el amor en la familia, nacida de dos sínodos de obispos: nueve capítulos que hablan de la familia real, no de una familia ideal.'},
  'sources': [EV, VN, CAL],
  'nameNote': '«Sagrada Familia» no es nombre de una persona: son Jesús, María y José, juntos.'},
 'en': {'name': 'The Holy Family of Jesus, Mary and Joseph', 'title': 'Holy Family Sunday', 'prayer': PR_EN,
  'liturgy': 'Feast of the Holy Family · Sunday within the Christmas Octave (Saint John the Evangelist is not celebrated this year)',
  'virtue': 'The patience that makes a home',
  'gesture': 'Today say “please,” “thank you” and “sorry” at home, and sit down at table without your phone.',
  'life': ['On the Sunday after Christmas the Church looks at Jesus, Mary and Joseph together. The Son of God did not come into the world alone: he was born into a family, learned to speak with Mary and to work with Joseph, and grew up in a small village in Galilee called Nazareth.',
           'Today’s Gospel (Lk 2:22, 39-40) tells that, after doing what the law required, they returned to Nazareth, and that the child “grew and became strong, filled with wisdom.” The first reading recalls Abraham and Sarah, who received a son when they no longer expected one.',
           'It was a family that knew the road and the trial: the journey to Bethlehem, the birth far from home, the flight into Egypt, daily work and the anguish of searching for the lost son in Jerusalem. It was not a family without difficulties, but a family united in God.',
           'That is why today we pray for all families just as they are. Pope Francis recalled in Amoris laetitia that love in the family is cared for with small gestures, like asking permission, saying thank you and saying sorry.'],
  'facts': ['The feast began in Canada in the 19th century and spread to the whole Church from 1920, according to Vatican News.', 'It is kept on the Sunday after Christmas; when there is no Sunday between December 25 and January 1, it moves to December 30.', 'This year it falls on December 27, the day of Saint John the Evangelist, who is therefore not celebrated.'],
  'book': {'title': 'Amoris laetitia', 'author': 'Pope Francis, 2016', 'quote': '', 'cite': '', 'note': 'Pope Francis’s exhortation on love in the family, born of two synods of bishops: nine chapters about real families, not an ideal one.'},
  'sources': [VN, CAL],
  'nameNote': '“Holy Family” is not a person’s name: it is Jesus, Mary and Joseph together.'},
 'short': {
  'it': ('Santa Famiglia di Gesù, Maria e Giuseppe', 'Domenica della Santa Famiglia', 'Oggi in casa di’ «permesso», «grazie» e «scusa».', 'Gesù, Maria e Giuseppe, guardate le nostre famiglie così come sono. Insegnateci a perdonarci presto e a sederci insieme a tavola. Amen.', 'Il Figlio di Dio è cresciuto in una famiglia, a Nazaret, «pieno di sapienza» (Lc 2,40).', 'La pazienza che fa casa'),
  'pt': ('Sagrada Família de Jesus, Maria e José', 'Domingo da Sagrada Família', 'Hoje diz em casa «com licença», «obrigado» e «desculpa».', 'Jesus, Maria e José, olhai para as nossas famílias tal como são. Ensinai-nos a perdoar depressa e a sentar-nos juntos à mesa. Amém.', 'O Filho de Deus cresceu numa família, em Nazaré, «cheio de sabedoria» (Lc 2,40).', 'A paciência que faz lar'),
  'fr': ('Sainte Famille de Jésus, Marie et Joseph', 'Dimanche de la Sainte Famille', 'Aujourd’hui, dis à la maison « s’il te plaît », « merci » et « pardon ».', 'Jésus, Marie et Joseph, regardez nos familles telles qu’elles sont. Apprenez-nous à nous pardonner vite et à nous asseoir ensemble à table. Amen.', 'Le Fils de Dieu a grandi dans une famille, à Nazareth, « rempli de sagesse » (Lc 2,40).', 'La patience qui fait un foyer'),
  'de': ('Heilige Familie Jesus, Maria und Josef', 'Sonntag der Heiligen Familie', 'Sag heute zu Hause „bitte“, „danke“ und „Entschuldigung“.', 'Jesus, Maria und Josef, schaut auf unsere Familien, wie sie sind. Lehrt uns, einander schnell zu vergeben und gemeinsam am Tisch zu sitzen. Amen.', 'Der Sohn Gottes wuchs in einer Familie in Nazaret auf, „erfüllt mit Weisheit“ (Lk 2,40).', 'Die Geduld, die ein Zuhause schafft'),
  'la': ('Sacra Familia Iesu, Mariae et Ioseph', 'Dominica Sacrae Familiae', 'Hodie domi dic «quaeso», «gratias» et «ignosce».', 'Iesu, Maria et Ioseph, respicite familias nostras sicut sunt. Docete nos cito ignoscere et simul ad mensam sedere. Amen.', '«Puer autem crescebat et confortabatur plenus sapientia» (Lc 2,40).', 'Patientia quae domum facit')},
 'bookShort': ('Amoris laetitia', 'Franciscus'),
 'namesTitle': {'es': 'Qué significa «Sagrada Familia»', 'la': 'Quid significet «Sacra Familia»', 'en': 'What “Holy Family” means', 'it': 'Che cosa significa «Santa Famiglia»', 'pt': 'O que significa «Sagrada Família»', 'fr': 'Ce que signifie « Sainte Famille »', 'de': 'Was „Heilige Familie“ bedeutet', 'pl': 'Co znaczy „Święta Rodzina”', 'tl': 'Ano ang kahulugan ng «Banal na Mag-anak»', 'sw': 'Maana ya «Familia Takatifu»'},
 'names': {'la': 'Sacra Familia', 'es': 'Sagrada Familia', 'it': 'Santa Famiglia', 'pt': 'Sagrada Família', 'fr': 'Sainte Famille', 'en': 'Holy Family', 'de': 'Heilige Familie', 'pl': 'Święta Rodzina', 'tl': 'Banal na Mag-anak', 'sw': 'Familia Takatifu'},
 'feast': k('Domingo después de Navidad · 27 de diciembre de 2026', 'Sunday after Christmas · December 27, 2026', 'Domenica dopo Natale · 27 dicembre 2026', 'Domingo depois do Natal · 27 de dezembro de 2026', 'Dimanche après Noël · 27 décembre 2026', 'Sonntag nach Weihnachten · 27. Dezember 2026', 'Dominica post Nativitatem · die XXVII Decembris'),
 'places': [
  {'lat': 31.7054, 'lon': 35.2024, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Belén', 'Nace Jesús, lejos de casa, y María y José lo reciben en un pesebre.'), ('en', 'Bethlehem', 'Jesus is born far from home, and Mary and Joseph lay him in a manger.'),
    ('it', 'Betlemme', 'Nasce Gesù, lontano da casa.'), ('pt', 'Belém', 'Nasce Jesus, longe de casa.'), ('fr', 'Bethléem', 'Jésus naît loin de la maison.'), ('de', 'Betlehem', 'Jesus wird fern von zu Hause geboren.'), ('la', 'Bethlehem', 'Iesus procul a domo nascitur.')]}},
  {'lat': 30.0444, 'lon': 31.2357, 'year': '', 'short': True, **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Egipto', 'La familia huye de Herodes y vive un tiempo como extranjera (Mt 2,13-15).'), ('en', 'Egypt', 'The family flees Herod and lives for a time as foreigners (Mt 2:13-15).'),
    ('it', 'Egitto', 'La famiglia fugge da Erode.'), ('pt', 'Egito', 'A família foge de Herodes.'), ('fr', 'Égypte', 'La famille fuit Hérode.'), ('de', 'Ägypten', 'Die Familie flieht vor Herodes.'), ('la', 'Aegyptus', 'Familia Herodem fugit.')]}},
  {'lat': 32.7019, 'lon': 35.2971, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nazaret', 'Jesús crece en casa, junto al taller de José, «lleno de sabiduría» (Lc 2,40).'), ('en', 'Nazareth', 'Jesus grows up at home, beside Joseph’s workshop, “filled with wisdom” (Lk 2:40).'),
    ('it', 'Nazaret', 'Gesù cresce in casa, accanto alla bottega di Giuseppe.'), ('pt', 'Nazaré', 'Jesus cresce em casa, junto da oficina de José.'), ('fr', 'Nazareth', 'Jésus grandit à la maison, près de l’atelier de Joseph.'), ('de', 'Nazaret', 'Jesus wächst zu Hause neben Josefs Werkstatt auf.'), ('la', 'Nazareth', 'Iesus domi crescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Sagrada Familia', 'lead': 'Los pastores se despiden de la familia que parte a Egipto, María canta una nana con José, y un villancico de cuna en español.'},
                'en': {'title': 'Music for the Holy Family', 'lead': 'The shepherds say goodbye to the family leaving for Egypt, Mary sings a lullaby with Joseph, and a Spanish cradle carol.'}},
 'hymns': [M['2026-12-27'][0],
  {'title': 'Joseph, lieber Joseph mein', 'lang': 'de', 'sub': k('Canción de cuna alemana, siglo XIV', 'German cradle song, 14th century', 'Ninna nanna tedesca, XIV secolo', 'Canção de embalar alemã, século XIV', 'Berceuse allemande, XIVᵉ siècle', 'Deutsches Wiegenlied, 14. Jahrhundert', 'Cantilena Germanica, saeculo XIV'),
   'note': k('María le pide a José que la ayude a mecer al Niño, y José responde que lo hará con gusto. Una nana de la Edad Media que muestra a la Sagrada Familia en casa.', 'Mary asks Joseph to help her rock the Child, and Joseph answers that he gladly will. A medieval lullaby showing the Holy Family at home.', '', '', '', '', ''),
   'listen': [listen('Leonard Bernstein (grabación)', 'choir', 'https://www.youtube.com/watch?v=C6Et9g9FCYk')]},
  {'title': 'A la nanita nana', 'lang': 'es', 'sub': k('Villancico de cuna en español', 'Spanish cradle carol', 'Canto natalizio spagnolo', 'Cântico de embalar espanhol', 'Chant de Noël espagnol', 'Spanisches Wiegenlied', 'Cantio Hispanica'),
   'note': k('La nana que se canta en tantas casas de España y América junto al pesebre: «duérmete, niño mío». Hoy, para cantarla en familia.', 'The lullaby sung in so many homes of Spain and the Americas beside the crib: “sleep, my child.” Today, to sing as a family.', '', '', '', '', ''),
   'listen': [listen('Coro de La Presentación de Guadix', 'choir', 'https://www.youtube.com/watch?v=uNHEbyzh9Hc')]}],
 'playlistLabel': k('Sagrada Familia: escucha las tres piezas seguidas', 'Holy Family: play all three pieces', 'Santa Famiglia: ascolta tutti i brani', 'Sagrada Família: ouve todas as peças', 'Sainte Famille : écoute les trois pièces', 'Heilige Familie: alle Stücke anhören', 'Sacra Familia: omnia audi'),
 'bookDeep': {'links': [
   {'label': 'Amoris laetitia · texto completo en español (vatican.va)', 'lang': 'es', 'url': AL_ES},
   {'label': 'Amoris laetitia · full text in English, PDF (vatican.va)', 'lang': 'en', 'url': AL_EN},
   VN | {'lang': 'es'}],
  'es': {'title': 'Amoris laetitia, del papa Francisco', 'paras': [
   'Amoris laetitia, «La alegría del amor», es la exhortación apostólica del papa Francisco sobre el amor en la familia. Lleva fecha del 19 de marzo de 2016, fiesta de San José, y recoge lo que trabajaron los obispos del mundo en dos sínodos sobre la familia, en 2014 y 2015.',
   'Nació de una pregunta pastoral: cómo acompañar a las familias de hoy, con sus alegrías y sus heridas, sin rebajar el Evangelio y sin dejar a nadie fuera. Por eso el papa empieza mirando la realidad tal como es, y no una familia ideal que no existe.',
   'Su idea central es que el amor de la familia es un camino que se recorre cada día. No basta con casarse o tener hijos: el amor se cuida, se educa y crece con el tiempo, con paciencia, con perdón y con muchos gestos pequeños.',
   'Está hecha en nueve capítulos. Empieza con la Palabra de Dios, sigue con la situación actual y la enseñanza de la Iglesia, y llega a su corazón en el capítulo cuarto, un comentario frase por frase del himno al amor de San Pablo (1 Co 13). Luego habla de los hijos, de la educación y de cómo acompañar a quienes viven situaciones difíciles.',
   'Dos o tres ideas siguen sirviendo: que en casa hacen falta tres palabras, permiso, gracias y perdón; que no hay que terminar el día enojados; y que la familia es una escuela de ternura donde se aprende a mirar al otro con los ojos de Dios.',
   'Encaja con el domingo de la Sagrada Familia porque la familia de Nazaret tampoco fue perfecta a los ojos del mundo: conoció la pobreza, el exilio y la incertidumbre. Lo que la hizo santa fue vivir unida en Dios, y eso está al alcance de cualquier casa.',
   'Para un cuarto de hora: lee el capítulo cuarto, desde el número 89, donde el papa comenta «el amor es paciente, es servicial». Es un texto para leer despacio y, si se puede, en voz alta con la familia.']},
  'en': {'title': 'Amoris laetitia, by Pope Francis', 'paras': [
   'Amoris laetitia, “The Joy of Love,” is Pope Francis’s apostolic exhortation on love in the family. It is dated March 19, 2016, the feast of Saint Joseph, and gathers the work of the world’s bishops in two synods on the family, in 2014 and 2015.',
   'It was born of a pastoral question: how to accompany families today, with their joys and their wounds, without watering down the Gospel and without leaving anyone out. So the pope begins by looking at reality as it is, not at an ideal family that does not exist.',
   'Its central idea is that love in the family is a path walked every day. Marrying or having children is not enough: love is cared for, educated and grows over time, with patience, forgiveness and many small gestures.',
   'It has nine chapters. It begins with the Word of God, moves to today’s situation and the teaching of the Church, and reaches its heart in chapter four, a phrase-by-phrase commentary on Saint Paul’s hymn to love (1 Cor 13). Then it speaks of children, education and how to accompany those in difficult situations.',
   'Two or three ideas still help: that a home needs three words, please, thank you and sorry; that the day should not end in anger; and that the family is a school of tenderness where we learn to see one another with God’s eyes.',
   'It fits Holy Family Sunday because the family of Nazareth was not perfect in the eyes of the world either: it knew poverty, exile and uncertainty. What made it holy was living united in God, and that is within reach of any home.',
   'For a quarter of an hour: read chapter four, from number 89, where the pope comments on “love is patient, love is kind.” It is a text to read slowly and, if possible, aloud with the family.']}}}

if __name__ == '__main__':
    build(D)
