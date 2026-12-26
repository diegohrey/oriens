import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 9 de febrero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-09'}
EUS = {'label': 'Eusebio de Cesarea · Historia eclesiástica, libro VI, capítulo 41: los mártires de Alejandría (New Advent, en inglés)', 'url': 'https://newadvent.org/fathers/250106.htm'}
EUSEN = {'label': 'Eusebius of Caesarea · Church History, Book VI, chapter 41: The Martyrs in Alexandria (New Advent)', 'url': EUS['url']}

AM = ('Santa Apolonia, / anciana virgen de Alejandría, / en Egipto, / viviste consagrada a Cristo / en una ciudad grande y agitada. // '
      'Cuando estalló un tumulto contra los cristianos, / una multitud te golpeó en la cara / y te rompió los dientes. // '
      'Encendieron una hoguera / y te amenazaron: / o renegabas de Cristo / o te echaban al fuego. / Tú pediste un momento, / y elegiste el fuego / antes que negar a tu Señor. // '
      'Por eso muchos te piden ayuda / cuando les duelen las muelas, / y los dentistas te tienen por patrona. // '
      'Hoy el Evangelio dice / que Dios quiere un corazón cercano, / no solo palabras con los labios. // '
      'Señor, / que nuestra boca diga lo que vive el corazón. / Cuida a los que sufren dolor / y a los que trabajan para aliviarlo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy pregunta: / ¿qué es el hombre para que te acuerdes de él? / Y responde que Dios lo hizo poco inferior a los ángeles / y lo coronó de gloria. // '
      'Esta noche, / antes de dormir, / dale gracias a Dios por tu cuerpo: / por tu boca, / tus ojos / y tus manos. // '
      'Reza por los que tienen dolor esta noche / y no pueden descansar. // '
      'Santa Apolonia, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Apollonia, aged virgin of Alexandria in Egypt, you lived consecrated to Christ in a large and restless city. When a riot broke out against the Christians, a crowd struck you in the face and broke your teeth. '
         'They lit a fire and threatened you: deny Christ or be thrown into the flames. You asked for a moment, and you chose the fire rather than deny your Lord. That is why many ask your help when their teeth ache, and dentists keep you as their patroness. '
         'Today the Gospel says that God wants a heart that is near, not only words on the lips. Lord, may our mouths say what our hearts live. Care for those who suffer pain and for those who work to relieve it. Amen.')

D = {'date': '2027-02-09', 'slug': 'santa-apolonia', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Apolonia', 'title': 'Virgen y mártir de Alejandría', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la V semana del tiempo ordinario · Martirologio: Santa Apolonia, virgen y mártir · Gn 1,20–2,4a; Sal 8; Mc 7,1-13',
  'virtue': 'La coherencia entre lo que se cree y lo que se vive',
  'gesture': 'Hoy da gracias por tu cuerpo y reza por alguien que tenga dolor.',
  'life': ['Lo que sabemos de Apolonia viene de una carta de San Dionisio, obispo de Alejandría, a Fabio, obispo de Antioquía. El historiador Eusebio de Cesarea la copió en su Historia eclesiástica. Dionisio la llama «la admirabilísima virgen Apolonia, ya anciana».',
           'Hacia el año 249, un año antes del edicto del emperador Decio, estalló en Alejandría un tumulto contra los cristianos. La multitud entraba en las casas, robaba lo que encontraba y arrastraba a los creyentes por las calles. Antes que ella sufrieron el anciano Metras y una mujer llamada Quinta.',
           'A Apolonia la golpearon en la cara hasta romperle todos los dientes. Encendieron una hoguera fuera de la ciudad y la amenazaron con quemarla viva si no repetía las blasfemias de la multitud. Ella pidió que la soltaran un momento y, según cuenta Dionisio, se adelantó ella misma al fuego. La Iglesia la venera como mártir, porque prefirió el fuego antes que negar a Cristo.',
           'Su culto se extendió por Oriente y Occidente. En el arte se la pinta con unas tenazas que sostienen un diente, y desde hace siglos se la invoca contra el dolor de muelas. Es la patrona de los dentistas. El Martirologio Romano la recuerda el 9 de febrero.'],
  'facts': ['Su historia la cuenta una carta del obispo Dionisio de Alejandría, copiada por Eusebio.', 'En el arte aparece con unas tenazas que sostienen un diente.', 'Es la patrona de los dentistas.'],
  'book': {'title': 'Historia eclesiástica', 'author': 'Eusebio de Cesarea, siglo IV', 'quote': '', 'cite': '', 'note': 'La primera historia de la Iglesia, escrita por el obispo Eusebio de Cesarea. En el libro sexto copia la carta que cuenta el martirio de Apolonia.'},
  'sources': [EV, EUS],
  'nameNote': '«Apolonia» viene del griego y es la forma femenina de Apolonio. En francés se dice Apolline.'},
 'en': {'name': 'Saint Apollonia', 'title': 'Virgin and martyr of Alexandria', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Fifth Week in Ordinary Time · Roman Martyrology: Saint Apollonia, virgin and martyr · Gn 1:20–2:4a; Ps 8; Mk 7:1-13',
  'virtue': 'Living what we believe',
  'gesture': 'Today give thanks for your body and pray for someone who is in pain.',
  'life': ['What we know of Apollonia comes from a letter of Saint Dionysius, bishop of Alexandria, to Fabius, bishop of Antioch. The historian Eusebius of Caesarea copied it into his Church History. Dionysius calls her “that most admirable virgin, Apollonia, an old woman.”',
           'Around the year 249, a year before the emperor Decius issued his edict, a riot against the Christians broke out in Alexandria. The crowd broke into houses, stole what it found and dragged believers through the streets. Before her, the old man Metras and a woman named Quinta suffered.',
           'They struck Apollonia in the face until all her teeth were broken. They lit a fire outside the city and threatened to burn her alive if she would not repeat the crowd’s blasphemies. She asked to be released for a moment and, as Dionysius tells it, went forward into the fire herself. The Church honors her as a martyr, because she chose the fire rather than deny Christ.',
           'Her cult spread through East and West. In art she is shown with pincers holding a tooth, and for centuries she has been invoked against toothache. She is the patroness of dentists. The Roman Martyrology remembers her on February 9.'],
  'facts': ['Her story comes from a letter of Bishop Dionysius of Alexandria, copied by Eusebius.', 'In art she appears with pincers holding a tooth.', 'She is the patroness of dentists.'],
  'book': {'title': 'Church History', 'author': 'Eusebius of Caesarea, 4th century', 'quote': '', 'cite': '', 'note': 'The first history of the Church, written by Bishop Eusebius of Caesarea. In Book Six he copies the letter that tells of Apollonia’s martyrdom.'},
  'sources': [EUSEN],
  'nameNote': '“Apollonia” comes from Greek and is the feminine form of Apollonius.'},
 'short': {
  'it': ('Sant’Apollonia', 'Vergine e martire', 'Oggi prega per chi soffre dolore.', 'Sant’Apollonia, prega per noi. Amen.', 'Martire ad Alessandria verso il 249, patrona dei dentisti.', 'Coerenza di vita'),
  'pt': ('Santa Apolónia', 'Virgem e mártir', 'Hoje reza por quem sofre dor.', 'Santa Apolónia, roga por nós. Amém.', 'Mártir em Alexandria por volta de 249, padroeira dos dentistas.', 'Coerência de vida'),
  'fr': ('Sainte Apolline', 'Vierge et martyre', 'Aujourd’hui, prie pour ceux qui souffrent.', 'Sainte Apolline, prie pour nous. Amen.', 'Martyre à Alexandrie vers 249, patronne des dentistes.', 'La cohérence de vie'),
  'de': ('Heilige Apollonia', 'Jungfrau und Märtyrin', 'Bete heute für Menschen mit Schmerzen.', 'Heilige Apollonia, bitte für uns. Amen.', 'Märtyrin in Alexandria um 249, Patronin der Zahnärzte.', 'Glaube und Leben im Einklang'),
  'la': ('Sancta Apollonia', 'Virgo et martyr', 'Hodie ora pro dolentibus.', 'Sancta Apollonia, ora pro nobis. Amen.', 'Martyr Alexandrina, medicorum dentium patrona.', 'Constantia fidei')},
 'bookShort': ('Historia ecclesiastica', 'Eusebius Caesariensis'),
 'names': {'la': 'Apollonia', 'es': 'Apolonia', 'it': 'Apollonia', 'pt': 'Apolónia', 'fr': 'Apolline', 'en': 'Apollonia', 'de': 'Apollonia', 'pl': 'Apolonia', 'tl': 'Apolonia', 'sw': 'Apolonia'},
 'feast': k('9 de febrero', 'February 9', '9 febbraio', '9 de fevereiro', '9 février', '9. Februar', 'V Idus Februarias'),
 'places': [
  {'lat': 31.2001, 'lon': 29.9187, 'year': '249', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Alejandría', 'Virgen y mártir.'), ('en', 'Alexandria', 'Virgin and martyr.'), ('it', 'Alessandria', 'Vergine e martire.'), ('pt', 'Alexandria', 'Virgem e mártir.'), ('fr', 'Alexandrie', 'Vierge et martyre.'), ('de', 'Alexandria', 'Jungfrau und Märtyrin.'), ('la', 'Alexandria', 'Virgo et martyr.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Apolonia', 'lead': 'El salmo 8 del día en la música de Heinrich Schütz, un himno copto de Egipto sobre los tres jóvenes que alabaron a Dios en el horno de fuego, y el Te Deum, que canta al «blanco ejército de los mártires».'},
                'en': {'title': 'Music for Saint Apollonia', 'lead': 'The day’s Psalm 8 set by Heinrich Schütz, a Coptic hymn from Egypt about the three young men who praised God in the fiery furnace, and the Te Deum, which sings of “the white-robed army of martyrs.”'}},
 'hymns': [
  {'title': 'Herr, unser Herrscher · Schütz', 'lang': 'de', 'sub': k('Salmo 8', 'Psalm 8', 'Salmo 8', 'Salmo 8', 'Psaume 8', 'Psalm 8', 'Psalmus VIII'),
   'note': k('El salmo responsorial de hoy, «Señor, dueño nuestro, qué admirable es tu nombre en toda la tierra», en la música de Heinrich Schütz.', 'Today’s responsorial psalm, “O Lord, our Lord, how majestic is your name in all the earth,” set by Heinrich Schütz.', '', '', '', '', ''),
   'listen': [listen('Hamburger Bläserkreis für alte Musik', 'polyphony', 'https://www.youtube.com/watch?v=WJH5MzZC9F4')]},
  {'title': 'Tenen', 'lang': 'cop', 'sub': k('Himno copto de los tres jóvenes', 'Coptic hymn of the three young men', 'Inno copto dei tre giovani', 'Hino copta dos três jovens', 'Hymne copte des trois jeunes gens', 'Koptischer Hymnus der drei Jünglinge', 'Hymnus Copticus'),
   'note': k('La Iglesia copta de Egipto, heredera de la Alejandría de Apolonia, canta a los tres jóvenes que alababan a Dios en medio del horno encendido.', 'The Coptic Church of Egypt, heir to Apollonia’s Alexandria, sings of the three young men who praised God in the burning furnace.', '', '', '', '', ''),
   'listen': [listen('TheCopticdeacon', 'eastern', 'https://www.youtube.com/watch?v=DTU_B0H5H4Q')]},
  {'title': 'Te Deum', 'lang': 'la', 'sub': k('Himno gregoriano, tono solemne', 'Gregorian hymn, solemn tone', 'Inno gregoriano, tono solenne', 'Hino gregoriano, tom solene', 'Hymne grégorienne, ton solennel', 'Gregorianischer Hymnus, feierlicher Ton', 'Hymnus'),
   'note': k('El antiguo himno de acción de gracias, que canta: «a ti te alaba el blanco ejército de los mártires».', 'The ancient hymn of thanksgiving, which sings: “the white-robed army of martyrs praises you.”', '', '', '', '', ''),
   'listen': [listen('Cantus Planus Gregorian', 'chant', 'https://www.youtube.com/watch?v=N88eBGitrxA')]}],
 'playlistLabel': k('Santa Apolonia: escucha las tres piezas seguidas', 'Saint Apollonia: play all three pieces', 'Sant’Apollonia: ascolta tutti i brani', 'Santa Apolónia: ouve todas as peças', 'Sainte Apolline : écoute les trois pièces', 'Heilige Apollonia: alle Stücke anhören', 'Sancta Apollonia: omnia audi'),
 'bookDeep': {'links': [EUSEN | {'lang': 'en'}],
  'es': {'title': 'Historia eclesiástica', 'paras': [
   'Eusebio fue obispo de Cesarea, en la costa de Palestina, a comienzos del siglo cuarto. Vivió las últimas persecuciones del Imperio romano y vio después la paz de la Iglesia con el emperador Constantino.',
   'Su Historia eclesiástica es la primera historia de la Iglesia que conservamos. En diez libros cuenta lo que pasó desde los apóstoles hasta su tiempo: los obispos de las grandes ciudades, los escritores cristianos, las herejías y los mártires.',
   'Lo más valioso es que Eusebio copia muchas cartas y documentos que de otro modo se habrían perdido. Por eso, aunque no estuvo en Alejandría, podemos leer lo que escribió un testigo.',
   'El libro sexto se ocupa sobre todo del siglo tercero: la vida del gran maestro Orígenes, la escuela de Alejandría y las persecuciones de los emperadores Septimio Severo y Decio.',
   'En el capítulo cuarenta y uno copia la carta de Dionisio, obispo de Alejandría, a Fabio de Antioquía. Dionisio cuenta, uno a uno, a los que sufrieron en su ciudad: el anciano Metras, la fiel Quinta, la anciana virgen Apolonia, Serapión y muchos otros, hombres y mujeres, jóvenes y mayores.',
   'Es un texto duro, pero no está escrito para asustar, sino para dar gracias: Dionisio quiere que su hermano obispo sepa que, en medio de la violencia, muchos cristianos de Alejandría se mantuvieron fieles.',
   'El libro está gratis en inglés en New Advent. El capítulo cuarenta y uno se lee en un cuarto de hora.']},
  'en': {'title': 'Church History', 'paras': [
   'Eusebius was bishop of Caesarea, on the coast of Palestine, at the start of the fourth century. He lived through the last persecutions of the Roman Empire and then saw the peace of the Church under the emperor Constantine.',
   'His Church History is the oldest history of the Church that has come down to us. In ten books it tells what happened from the apostles to his own time: the bishops of the great cities, the Christian writers, the heresies and the martyrs.',
   'Its greatest value is that Eusebius copies many letters and documents that would otherwise have been lost. So, although he was not in Alexandria, we can read what a witness wrote.',
   'Book Six deals mostly with the third century: the life of the great teacher Origen, the school of Alexandria, and the persecutions of the emperors Septimius Severus and Decius.',
   'In chapter forty-one he copies the letter of Dionysius, bishop of Alexandria, to Fabius of Antioch. Dionysius names, one by one, those who suffered in his city: the old man Metras, the faithful Quinta, the aged virgin Apollonia, Serapion and many others, men and women, young and old.',
   'It is a hard text, but it was not written to frighten; it was written in thanksgiving. Dionysius wants his brother bishop to know that, in the midst of violence, many Christians of Alexandria stayed faithful.',
   'The book is free in English on New Advent. Chapter forty-one takes about a quarter of an hour to read.']}}}

if __name__ == '__main__':
    build(D)
