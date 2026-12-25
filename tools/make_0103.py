import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas de la Epifanía del Señor, 3 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-03'}
CAL = {'label': 'GCatholic · Calendario litúrgico de Colombia 2027', 'url': 'https://gcatholic.org/calendar/2027/CO-es'}
LEO_ES = {'label': 'San León Magno · Sermón de la Epifanía (ACI Prensa)', 'url': 'https://www.aciprensa.com/recursos/dios-ha-manifestado-su-salvacion-en-todo-el-mundo-san-leon-magno-papa-y-doctor-de-la-iglesia-440-461-5036/'}
LEO_EN = {'label': 'Leo the Great · Sermon 33, on the Feast of the Epiphany III (New Advent)', 'url': 'https://www.newadvent.org/fathers/360333.htm'}

AM = ('Señor Jesús, / hoy los Magos llegan a tu casa. // Vinieron de lejos, / siguiendo una estrella, / con preguntas / y con regalos. // '
      'Y te encontraron pequeño, / en brazos de tu madre. / Se arrodillaron / y te adoraron. // '
      'Hoy también nosotros nos ponemos en camino. / Danos ojos para ver tus estrellas: / una palabra, / una persona, / un silencio que nos lleva a ti. // '
      'Te ofrecemos lo que tenemos: / el oro de nuestro trabajo, / el incienso de nuestra oración / y la mirra de nuestros cansancios. // '
      'Acoge a todos los pueblos que te buscan, / a los que vienen de lejos / y a los que aún no te conocen. // '
      'Y que, como los Magos, / volvamos a casa por otro camino, / con el corazón cambiado. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San León Magno decía / que con el oro los Magos honraron al Rey, / con el incienso a Dios / y con la mirra al hombre. // '
      'Esta noche mira el cielo un momento. / La misma estrella que guió a los Magos / sigue diciendo que Dios está cerca. // '
      'Da gracias por quien te mostró el camino hacia Jesús. // '
      'Señor, / que los Magos de todos los pueblos / te encuentren. / Y guarda nuestro sueño. // Amén.')
PR_EN = ('Lord Jesus, today the Magi arrive at your house. They came from far away, following a star, with questions and with gifts. And they found you small, in your mother’s arms. '
         'They knelt down and worshipped you. Today we too set out. Give us eyes to see your stars: a word, a person, a silence that leads us to you. We offer you what we have: '
         'the gold of our work, the incense of our prayer and the myrrh of our weariness. Welcome all the peoples who seek you, those who come from far away and those who do not yet know you. '
         'And may we, like the Magi, return home by another road, with changed hearts. Amen.')

D = {'date': '2027-01-03', 'slug': 'epifania-del-senor', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Epifanía del Señor', 'title': 'Solemnidad · los Magos adoran al Niño', 'am': AM, 'pm': PM,
  'liturgy': 'Solemnidad de la Epifanía del Señor · en Colombia se celebra este domingo',
  'virtue': 'Buscar a Dios con constancia',
  'gesture': 'Hoy regálale a alguien tu tiempo: una visita, una llamada larga o una comida juntos, como los Magos que viajaron para encontrar a Jesús.',
  'life': ['«Epifanía» quiere decir manifestación. Hoy la Iglesia celebra que Jesús, nacido en Belén, se da a conocer a todos los pueblos. Los Magos que llegan de Oriente representan a la humanidad entera que busca a Dios.',
           'El Evangelio de hoy (Mt 2,1-12) cuenta que unos Magos vieron salir una estrella y vinieron a Jerusalén preguntando por el rey de los judíos. La estrella los guió hasta Belén, donde encontraron al niño con María, su madre, se postraron y le ofrecieron oro, incienso y mirra.',
           'El profeta Isaías había anunciado: «Levántate, brilla, Jerusalén, que llega tu luz» (Is 60,1), y que los pueblos caminarían a su luz. San Pablo dice en la segunda lectura que también los paganos son coherederos de la promesa en Cristo (Ef 3,6).',
           'Los Magos no tenían todas las respuestas, pero se pusieron en camino, preguntaron, perseveraron y adoraron. Y después de encontrar a Jesús, regresaron a su tierra por otro camino. Por eso la Epifanía es la fiesta de todos los que buscan.'],
  'facts': ['En Colombia la Epifanía se celebra el domingo entre el 2 y el 8 de enero; este año cae el 3 de enero.', 'El Evangelio no dice que los Magos fueran tres ni que fueran reyes: habla de sus tres regalos, oro, incienso y mirra (Mt 2,11).', 'San León Magno explicó en un sermón de Epifanía que el oro honra al Rey, el incienso a Dios y la mirra al hombre.'],
  'book': {'title': 'Sermón de la Epifanía', 'author': 'San León Magno, siglo V', 'quote': '', 'cite': '', 'note': 'Uno de los sermones que el papa León predicó en Roma en la fiesta de la Epifanía. La Iglesia lo lee en el Oficio de lectura de este día.'},
  'sources': [EV, CAL, LEO_ES],
  'nameNote': '«Epifanía» viene del griego epipháneia, «manifestación, aparición».'},
 'en': {'name': 'The Epiphany of the Lord', 'title': 'Solemnity · the Magi worship the Child', 'prayer': PR_EN,
  'liturgy': 'Solemnity of the Epiphany of the Lord · celebrated this Sunday in Colombia',
  'virtue': 'Seeking God steadily',
  'gesture': 'Today give someone your time: a visit, a long call or a meal together, like the Magi who travelled to find Jesus.',
  'life': ['“Epiphany” means manifestation. Today the Church celebrates that Jesus, born in Bethlehem, makes himself known to all peoples. The Magi who come from the East stand for the whole of humanity seeking God.',
           'Today’s Gospel (Mt 2:1-12) tells how Magi saw a star rise and came to Jerusalem asking about the king of the Jews. The star led them to Bethlehem, where they found the child with Mary his mother, bowed down and offered him gold, frankincense and myrrh.',
           'The prophet Isaiah had announced: “Arise, shine, for your light has come” (Is 60:1), and that the nations would walk by its light. Saint Paul says in the second reading that the Gentiles too are coheirs of the promise in Christ (Eph 3:6).',
           'The Magi did not have all the answers, but they set out, asked, persevered and worshipped. And after finding Jesus they went back to their country by another road. That is why the Epiphany is the feast of all who seek.'],
  'facts': ['In Colombia the Epiphany is kept on the Sunday between January 2 and 8; this year it falls on January 3.', 'The Gospel does not say there were three Magi or that they were kings: it speaks of their three gifts, gold, frankincense and myrrh (Mt 2:11).', 'Saint Leo the Great explained that “with gold they honour the Person of a King, with myrrh that of Man, with incense that of God” (Sermon 33).'],
  'book': {'title': 'Sermon on the Epiphany', 'author': 'Saint Leo the Great, 5th century', 'quote': 'With gold they honour the Person of a King, with myrrh that of Man, with incense that of God.', 'cite': 'Sermon 33', 'note': 'One of the sermons Pope Leo preached in Rome on the feast of the Epiphany. The Church reads it in the Office of Readings today.'},
  'sources': [LEO_EN, CAL],
  'nameNote': '“Epiphany” comes from the Greek epipháneia, “manifestation, appearing.”'},
 'short': {
  'it': ('Epifania del Signore', 'Solennità · i Magi adorano il Bambino', 'Oggi regala a qualcuno il tuo tempo: una visita o un pasto insieme.', 'Signore Gesù, come i Magi ci mettiamo in cammino: donaci occhi per vedere le tue stelle e torniamo a casa con il cuore cambiato. Amen.', 'I Magi seguirono la stella e offrirono oro, incenso e mirra (Mt 2,11).', 'Cercare Dio con costanza'),
  'pt': ('Epifania do Senhor', 'Solenidade · os Magos adoram o Menino', 'Hoje oferece a alguém o teu tempo: uma visita ou uma refeição juntos.', 'Senhor Jesus, como os Magos pomo-nos a caminho: dá-nos olhos para ver as tuas estrelas e que voltemos para casa com o coração mudado. Amém.', 'Os Magos seguiram a estrela e ofereceram ouro, incenso e mirra (Mt 2,11).', 'Procurar Deus com constância'),
  'fr': ('Épiphanie du Seigneur', 'Solennité · les Mages adorent l’Enfant', 'Aujourd’hui, offre ton temps à quelqu’un : une visite ou un repas ensemble.', 'Seigneur Jésus, comme les Mages nous nous mettons en route : donne-nous des yeux pour voir tes étoiles et que nous rentrions chez nous le cœur changé. Amen.', 'Les Mages suivirent l’étoile et offrirent l’or, l’encens et la myrrhe (Mt 2,11).', 'Chercher Dieu avec constance'),
  'de': ('Erscheinung des Herrn', 'Hochfest · die Weisen beten das Kind an', 'Schenk heute jemandem deine Zeit: einen Besuch oder ein gemeinsames Essen.', 'Herr Jesus, wie die Weisen machen wir uns auf den Weg: Gib uns Augen für deine Sterne, und lass uns mit verwandeltem Herzen heimkehren. Amen.', 'Die Weisen folgten dem Stern und schenkten Gold, Weihrauch und Myrrhe (Mt 2,11).', 'Gott beharrlich suchen'),
  'la': ('Epiphania Domini', 'Sollemnitas · Magi Puerum adorant', 'Hodie alicui tempus tuum dona.', 'Domine Iesu, sicut Magi iter facimus: da nobis oculos ad stellas tuas videndas. Amen.', '«Obtulerunt ei munera, aurum et tus et myrrham» (Mt 2,11).', 'Deum constanter quaerere')},
 'bookShort': ('Sermo XXXIII', 'S. Leo Magnus'),
 'namesTitle': {'es': 'Qué significa «Epifanía»', 'la': 'Quid significet «Epiphania»', 'en': 'What “Epiphany” means', 'it': 'Che cosa significa «Epifania»', 'pt': 'O que significa «Epifania»', 'fr': 'Ce que signifie « Épiphanie »', 'de': 'Was „Epiphanie“ bedeutet', 'pl': 'Co znaczy „Objawienie Pańskie”', 'tl': 'Ano ang kahulugan ng «Epipanya»', 'sw': 'Maana ya «Epifania»'},
 'names': {'la': 'Epiphania', 'es': 'Epifanía', 'it': 'Epifania', 'pt': 'Epifania', 'fr': 'Épiphanie', 'en': 'Epiphany', 'de': 'Erscheinung des Herrn', 'pl': 'Objawienie Pańskie', 'tl': 'Epipanya', 'sw': 'Epifania'},
 'feast': k('Domingo 3 de enero de 2027 (en Colombia)', 'Sunday, January 3, 2027 (in Colombia)', 'Domenica 3 gennaio 2027 (in Colombia)', 'Domingo, 3 de janeiro de 2027 (na Colômbia)', 'Dimanche 3 janvier 2027 (en Colombie)', 'Sonntag, 3. Januar 2027 (in Kolumbien)', 'Dominica, die III Ianuarii MMXXVII'),
 'places': [
  {'lat': 31.7683, 'lon': 35.2137, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Los Magos preguntan dónde ha nacido el rey de los judíos.'), ('en', 'Jerusalem', 'The Magi ask where the king of the Jews has been born.'), ('it', 'Gerusalemme', 'I Magi chiedono del re dei Giudei.'), ('pt', 'Jerusalém', 'Os Magos perguntam pelo rei dos judeus.'), ('fr', 'Jérusalem', 'Les Mages demandent où est né le roi des Juifs.'), ('de', 'Jerusalem', 'Die Weisen fragen nach dem König der Juden.'), ('la', 'Hierosolyma', 'Magi de rege Iudaeorum quaerunt.')]}},
  {'lat': 31.7054, 'lon': 35.2024, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Belén', 'Encuentran al niño con María y le ofrecen oro, incienso y mirra.'), ('en', 'Bethlehem', 'They find the child with Mary and offer gold, frankincense and myrrh.'), ('it', 'Betlemme', 'Trovano il bambino con Maria.'), ('pt', 'Belém', 'Encontram o menino com Maria.'), ('fr', 'Bethléem', 'Ils trouvent l’enfant avec Marie.'), ('de', 'Betlehem', 'Sie finden das Kind mit Maria.'), ('la', 'Bethlehem', 'Puerum cum Maria inveniunt.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Epifanía', 'lead': 'El canto gregoriano de los reyes que traen regalos, la misma antífona en la polifonía de Palestrina y los Reyes Magos en ritmo de taquirari argentino.'},
                'en': {'title': 'Music for the Epiphany', 'lead': 'The Gregorian chant of the kings bringing gifts, the same text in Palestrina’s polyphony, and the Magi to an Argentine taquirari rhythm.'}},
 'hymns': [
  {'title': 'Reges Tharsis', 'lang': 'la', 'sub': k('Ofertorio gregoriano de la Epifanía', 'Gregorian offertory for the Epiphany', 'Offertorio gregoriano dell’Epifania', 'Ofertório gregoriano da Epifania', 'Offertoire grégorien de l’Épiphanie', 'Gregorianisches Offertorium zu Epiphanie', 'Offertorium in Epiphania'),
   'note': k('Tomado del salmo 72, el mismo de la misa de hoy: los reyes de Tarsis y de las islas traen regalos al Señor.', 'Taken from Psalm 72, today’s psalm: the kings of Tarshish and the islands bring gifts to the Lord.', '', '', '', '', ''),
   'latin': ['Reges Tharsis et insulae munera offerent:\nreges Arabum et Saba dona adducent;\net adorabunt eum omnes reges terrae,\nomnes gentes servient ei.'],
   'tr': k(['Los reyes de Tarsis y de las islas le traerán regalos,\nlos reyes de Arabia y de Sabá le ofrecerán dones;\nse postrarán ante él todos los reyes de la tierra\ny todos los pueblos le servirán.'], ['The kings of Tarshish and the islands shall offer gifts,\nthe kings of Arabia and Saba shall bring presents;\nall the kings of the earth shall bow down to him,\nall nations shall serve him.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Stephan George', 'chant', 'https://www.youtube.com/watch?v=aCJU7dtkho4')]},
  {'title': 'Reges Tharsis · Palestrina', 'lang': 'la', 'sub': k('Polifonía del Renacimiento, Roma, siglo XVI', 'Renaissance polyphony, Rome, 16th century', 'Polifonia rinascimentale', 'Polifonia renascentista', 'Polyphonie de la Renaissance', 'Renaissance-Polyphonie', 'Polyphonia saeculi XVI'),
   'note': k('El mismo texto, a varias voces, por el maestro de capilla de San Pedro en el Vaticano.', 'The same text for several voices, by the choirmaster of Saint Peter’s in the Vatican.', '', '', '', '', ''),
   'listen': [listen('PapalMusic', 'polyphony', 'https://www.youtube.com/watch?v=0f7aeJ-xfAg')]},
  {'title': 'Los Reyes Magos', 'lang': 'es', 'sub': k('Ariel Ramírez y Félix Luna, Navidad nuestra, 1964', 'Ariel Ramírez and Félix Luna, Navidad nuestra, 1964', 'Ariel Ramírez, Navidad nuestra', 'Ariel Ramírez, Navidad nuestra', 'Ariel Ramírez, Navidad nuestra', 'Ariel Ramírez, Navidad nuestra', 'Ariel Ramírez'),
   'note': k('La Navidad contada con ritmos de Argentina: los Magos llegan en taquirari, con alegría de fiesta de pueblo.', 'Christmas told in Argentine rhythms: the Magi arrive to a taquirari, with the joy of a village feast.', '', '', '', '', ''),
   'listen': [listen('Ariel Ramírez y Los Fronterizos', 'choir', 'https://www.youtube.com/watch?v=S9l3gkdPYSY')]}],
 'playlistLabel': k('Epifanía: escucha las tres piezas seguidas', 'Epiphany: play all three pieces', 'Epifania: ascolta tutti i brani', 'Epifania: ouve todas as peças', 'Épiphanie : écoute les trois pièces', 'Epiphanie: alle Stücke anhören', 'Epiphania: omnia audi'),
 'bookDeep': {'links': [LEO_ES | {'lang': 'es'}, LEO_EN | {'lang': 'en'}, EV | {'lang': 'es'}],
  'es': {'title': 'Sermón de la Epifanía, de San León Magno', 'paras': [
   'San León Magno fue papa entre los años 440 y 461. Cada año, en la fiesta de la Epifanía, predicaba en Roma un sermón sobre los Magos. Se conservan varios, y uno de ellos es el que la Iglesia lee hoy en el Oficio de lectura.',
   'León predicaba a una ciudad que había sido el centro de un imperio pagano. Por eso le importaba tanto la Epifanía: en los Magos veía a todos los pueblos que, sin ser de Israel, son llamados a conocer a Cristo.',
   'La idea central es que Dios, por misericordia, decidió salvar a todos los pueblos, y que la estrella que guió a los Magos es el comienzo de esa promesa hecha a Abraham: una descendencia tan numerosa como las estrellas del cielo.',
   'El sermón explica los regalos: con el oro se honra al Rey, con el incienso a Dios y con la mirra al hombre que entregaría su vida por nosotros. Así los Magos confiesan, sin saberlo del todo, quién es Jesús.',
   'Termina con una exhortación muy práctica: así como los Magos fueron guiados por una estrella, los cristianos deben ser luz unos para otros y ayudarse a llegar a Cristo con su manera de vivir.',
   'Encaja con el día de hoy porque es una lectura breve, que se puede leer en voz alta en familia después de la misa. Para un cuarto de hora, léelo completo despacio y quédate con una frase.']},
  'en': {'title': 'Sermon on the Epiphany, by Saint Leo the Great', 'paras': [
   'Saint Leo the Great was pope from 440 to 461. Every year, on the feast of the Epiphany, he preached a sermon on the Magi in Rome. Several survive, and one of them is read by the Church today in the Office of Readings.',
   'Leo preached to a city that had been the center of a pagan empire. That is why the Epiphany mattered so much to him: in the Magi he saw all the peoples who, without being of Israel, are called to know Christ.',
   'The central idea is that God, in his mercy, decided to save all peoples, and that the star which guided the Magi is the beginning of the promise made to Abraham: descendants as many as the stars of the sky.',
   'The sermon explains the gifts: “with gold they honour the Person of a King, with myrrh that of Man, with incense that of God.” So the Magi confess, without fully knowing it, who Jesus is.',
   'It ends with a very practical exhortation: just as the Magi were led by a star, Christians must be lights for one another and help each other reach Christ by the way they live.',
   'It fits today because it is short and can be read aloud as a family after Mass. For a quarter of an hour, read it all slowly and keep one sentence.']}}}

if __name__ == '__main__':
    build(D)
