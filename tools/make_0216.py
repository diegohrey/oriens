import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 16 de febrero de 2027: martes de la I semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-16'}
VN = {'label': 'Vatican News · Santos del 16 de febrero: Santa Juliana, virgen y mártir de Nicomedia', 'url': 'https://www.vaticannews.va/es/santos/02/16.html'}
CEC = {'label': 'Catecismo de la Iglesia Católica, cuarta parte: «Padre nuestro que estás en el cielo», números 2777 a 2802 (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p4s2a2_sp.html'}
CEC2 = {'label': 'Catecismo de la Iglesia Católica, cuarta parte: las siete peticiones, números 2803 a 2854 (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p4s2a3_sp.html'}
CECEN = {'label': 'Catechism of the Catholic Church, Part Four: “Our Father who art in heaven,” nos. 2777–2802 (vatican.va, in Spanish)', 'url': CEC['url']}

AM = ('Santa Juliana, / joven cristiana de Nicomedia, / en Asia Menor. / Tu padre quiso casarte / con un alto funcionario del imperio / que no conocía a Cristo. // '
      'Tú respondiste con libertad: / me casaré contigo / si te haces cristiano. / Por tu fe te denunciaron, / te hicieron sufrir / y diste la vida por Cristo / en tiempos del emperador Maximiano. // '
      'Hoy Jesús nos enseña a rezar: / Padre nuestro, / que estás en el cielo, / santificado sea tu nombre. / Y nos pide perdonar, / como el Padre nos perdona. // '
      'Señor, / que no multipliquemos palabras, / sino que recemos con el corazón, / como hijos que confían en su Padre. / Danos la libertad de Juliana / para no dejar nunca a Cristo, / pase lo que pase. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Antes de dormir, / reza despacio el Padrenuestro, / palabra por palabra. // '
      'Detente en esta frase: / perdona nuestras ofensas, / como también nosotros perdonamos / a los que nos ofenden. / Piensa en alguien a quien te cuesta perdonar / y ponlo en las manos del Padre. // '
      'El salmo de hoy promete: / el Señor está cerca de los que sufren / y salva a los que tienen el corazón herido. // '
      'Santa Juliana, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Juliana, young Christian of Nicomedia in Asia Minor, your father wanted to marry you to a high official of the empire who did not know Christ. You answered freely: I will marry you if you become a Christian. For your faith you were denounced, made to suffer, and you gave your life for Christ in the time of the emperor Maximian. '
         'Today Jesus teaches us to pray: Our Father, who art in heaven, hallowed be thy name. And he asks us to forgive, as the Father forgives us. '
         'Lord, may we not multiply words, but pray with the heart, as children who trust their Father. Give us Juliana’s freedom, never to leave Christ, whatever happens. Amen.')

D = {'date': '2027-02-16', 'slug': 'santa-juliana-de-nicomedia', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Juliana de Nicomedia', 'title': 'Virgen y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la I semana de Cuaresma · Martirologio: Santa Juliana, virgen y mártir · Is 55,10-11; Sal 34; Mt 6,7-15',
  'virtue': 'La libertad de la fe',
  'gesture': 'Hoy reza el Padrenuestro despacio y perdona a alguien.',
  'life': ['Nicomedia, la actual Izmit, en Turquía, fue a finales del siglo tercero una de las capitales del Imperio romano. Allí residía el emperador Diocleciano, y allí empezó la última gran persecución contra los cristianos, que continuó su compañero de gobierno, Maximiano.',
           'Juliana era una joven cristiana de esa ciudad. Su padre, que era pagano, la prometió en matrimonio a Eleusio, un prefecto también pagano. Ella aceptó con una condición: que Eleusio se convirtiera a Cristo.',
           'Por eso la denunciaron como cristiana. La arrestaron, la torturaron y, hacia el año 305, le cortaron la cabeza. La tradición añadió muchos relatos sobre su tiempo en la cárcel; cuentan, por ejemplo, que venció al demonio con la oración, y por eso el arte la pinta a veces con el diablo encadenado.',
           'Su culto se extendió muy pronto, y desde antiguo se la venera también en Campania, en Italia. El Martirologio Romano la recuerda el 16 de febrero. Este año su fiesta cae en Cuaresma, el mismo día en que el Evangelio nos enseña el Padrenuestro.'],
  'facts': ['Nicomedia, su ciudad, es la actual Izmit, en Turquía.', 'Puso como condición para casarse que su prometido se hiciera cristiano.', 'El arte la pinta a veces con el demonio encadenado.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: el Padre nuestro', 'author': 'Santa Sede, 1992', 'quote': 'No designa un lugar, sino la majestad de Dios.', 'cite': 'Catecismo, 2802, sobre «que estás en el cielo»', 'note': 'La última parte del Catecismo explica, frase por frase, la oración que Jesús enseña en el Evangelio de hoy.'},
  'sources': [EV, VN, CEC],
  'nameNote': '«Juliana» viene del latín Iuliana, de la familia romana de los Julios.'},
 'en': {'name': 'Saint Juliana of Nicomedia', 'title': 'Virgin and martyr', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the First Week of Lent · Roman Martyrology: Saint Juliana, virgin and martyr · Is 55:10-11; Ps 34; Mt 6:7-15',
  'virtue': 'The freedom of faith',
  'gesture': 'Today pray the Our Father slowly and forgive someone.',
  'life': ['Nicomedia, today’s Izmit in Turkey, was at the end of the third century one of the capitals of the Roman Empire. The emperor Diocletian lived there, and there the last great persecution of Christians began, carried on by his co-ruler Maximian.',
           'Juliana was a young Christian of that city. Her father, a pagan, promised her in marriage to Eleusius, a prefect who was also pagan. She accepted on one condition: that Eleusius convert to Christ.',
           'For that she was denounced as a Christian. She was arrested, tortured and, around the year 305, beheaded. Tradition added many stories about her time in prison; it is said, for example, that she overcame the devil by prayer, and so art sometimes shows her with the devil in chains.',
           'Her cult spread very early, and since ancient times she has also been honored in Campania, in Italy. The Roman Martyrology remembers her on February 16. This year her day falls in Lent, on the day the Gospel teaches us the Our Father.'],
  'facts': ['Nicomedia, her city, is today’s Izmit in Turkey.', 'She made her betrothed’s conversion the condition for marriage.', 'Art sometimes shows her with the devil in chains.'],
  'book': {'title': 'Catechism of the Catholic Church: the Our Father', 'author': 'Holy See, 1992', 'quote': '', 'cite': '', 'note': 'The last part of the Catechism explains, phrase by phrase, the prayer Jesus teaches in today’s Gospel.'},
  'sources': [CECEN, VN],
  'nameNote': '“Juliana” comes from the Latin Iuliana, from the Roman family of the Julii.'},
 'short': {
  'it': ('Santa Giuliana di Nicomedia', 'Vergine e martire', 'Oggi prega il Padre nostro lentamente.', 'Santa Giuliana, prega per noi. Amen.', 'Martire a Nicomedia verso il 305.', 'La libertà della fede'),
  'pt': ('Santa Juliana de Nicomédia', 'Virgem e mártir', 'Hoje reza o Pai-nosso devagar.', 'Santa Juliana, roga por nós. Amém.', 'Mártir em Nicomédia por volta de 305.', 'A liberdade da fé'),
  'fr': ('Sainte Julienne de Nicomédie', 'Vierge et martyre', 'Aujourd’hui, prie lentement le Notre Père.', 'Sainte Julienne, prie pour nous. Amen.', 'Martyre à Nicomédie vers 305.', 'La liberté de la foi'),
  'de': ('Heilige Juliana von Nikomedien', 'Jungfrau und Märtyrin', 'Bete heute langsam das Vaterunser.', 'Heilige Juliana, bitte für uns. Amen.', 'Märtyrin in Nikomedien um 305.', 'Freiheit des Glaubens'),
  'la': ('Sancta Iuliana Nicomediensis', 'Virgo et martyr', 'Hodie Pater noster lente ora.', 'Sancta Iuliana, ora pro nobis. Amen.', 'Martyr Nicomediae circa annum 305.', 'Libertas fidei')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'Sancta Sedes'),
 'names': {'la': 'Iuliana', 'es': 'Juliana', 'it': 'Giuliana', 'pt': 'Juliana', 'fr': 'Julienne', 'en': 'Juliana', 'de': 'Juliana', 'pl': 'Julianna', 'tl': 'Juliana', 'sw': 'Juliana'},
 'feast': k('16 de febrero', 'February 16', '16 febbraio', '16 de fevereiro', '16 février', '16. Februar', 'XIV Kalendas Martias'),
 'places': [
  {'lat': 40.7654, 'lon': 29.9408, 'year': '305', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nicomedia, hoy Izmit', 'Virgen y mártir.'), ('en', 'Nicomedia, today Izmit', 'Virgin and martyr.'), ('it', 'Nicomedia', 'Vergine e martire.'), ('pt', 'Nicomédia', 'Virgem e mártir.'), ('fr', 'Nicomédie', 'Vierge et martyre.'), ('de', 'Nikomedien', 'Jungfrau und Märtyrin.'), ('la', 'Nicomedia', 'Virgo et martyr.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Juliana', 'lead': 'El Padrenuestro del Evangelio de hoy, en gregoriano y en la versión eslava de Rimski-Kórsakov, de las Iglesias de Oriente, y el salmo 34 del día, «Gusten y vean qué bueno es el Señor», en la música de Vaughan Williams.'},
                'en': {'title': 'Music for Saint Juliana', 'lead': 'The Our Father of today’s Gospel, in Gregorian chant and in Rimsky-Korsakov’s Slavonic setting from the Eastern Churches, and the day’s Psalm 34, “O taste and see how gracious the Lord is,” set by Vaughan Williams.'}},
 'hymns': [
  {'title': 'Pater noster', 'lang': 'la', 'sub': k('Padrenuestro gregoriano', 'Gregorian Our Father', 'Padre nostro gregoriano', 'Pai-nosso gregoriano', 'Notre Père grégorien', 'Gregorianisches Vaterunser', 'Oratio dominica'),
   'note': k('La oración que Jesús enseña en el Evangelio de hoy, en la melodía con que se canta en la Misa.', 'The prayer Jesus teaches in today’s Gospel, in the melody sung at Mass.', '', '', '', '', ''),
   'listen': [listen('EcclesiaeTube', 'chant', 'https://www.youtube.com/watch?v=7KGFwZAiFCw')]},
  {'title': 'Otche nash · Rimski-Kórsakov', 'lang': 'cu', 'sub': k('Padrenuestro eslavo', 'Slavonic Our Father', 'Padre nostro slavo', 'Pai-nosso eslavo', 'Notre Père slave', 'Slawisches Vaterunser', 'Oratio dominica'),
   'note': k('El Padrenuestro en eslavo eclesiástico, como lo cantan las Iglesias de Oriente, hermanas de la antigua Nicomedia de Juliana.', 'The Our Father in Church Slavonic, as the Eastern Churches sing it, sisters of Juliana’s ancient Nicomedia.', '', '', '', '', ''),
   'listen': [listen('St. Petersburg Chamber Choir', 'eastern', 'https://www.youtube.com/watch?v=KgFyokgV1Ls')]},
  {'title': 'O taste and see · Vaughan Williams', 'lang': 'en', 'sub': k('Salmo 34', 'Psalm 34', 'Salmo 34', 'Salmo 34', 'Psaume 34', 'Psalm 34', 'Psalmus XXXIII'),
   'note': k('Del salmo responsorial de hoy: «Gusten y vean qué bueno es el Señor; dichoso el que se acoge a él».', 'From today’s responsorial psalm: “O taste and see how gracious the Lord is; blessed is the one who trusts in him.”', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=3bpggDDg2ro')]}],
 'playlistLabel': k('Santa Juliana: escucha las tres piezas seguidas', 'Saint Juliana: play all three pieces', 'Santa Giuliana: ascolta tutti i brani', 'Santa Juliana: ouve todas as peças', 'Sainte Julienne : écoute les trois pièces', 'Heilige Juliana: alle Stücke anhören', 'Sancta Iuliana: omnia audi'),
 'bookDeep': {'links': [CEC | {'lang': 'es'}, CEC2 | {'lang': 'es'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: el Padre nuestro', 'paras': [
   'El Catecismo de la Iglesia Católica, publicado por San Juan Pablo II en 1992, tiene cuatro partes: lo que creemos, cómo lo celebramos, cómo vivimos y cómo rezamos. La cuarta parte termina con una explicación del Padrenuestro, la oración que Jesús enseña en el Evangelio de hoy.',
   'Empieza hablando de la confianza: nos acercamos a Dios con la audacia de hijos, porque Cristo nos abrió el camino y el Espíritu nos hace gritar «Abbá, Padre».',
   'Luego explica la palabra «Padre». Para decirla bien hace falta humildad, y purificar las imágenes que traemos de nuestra propia historia. Podemos llamar a Dios Padre porque el Hijo nos lo ha revelado y porque el bautismo nos hace hijos.',
   'La palabra «nuestro», dice el Catecismo, no expresa una posesión, sino una relación totalmente nueva con Dios. Nos une a la Iglesia, a todos los cristianos y a todos los hombres.',
   'Y «que estás en el cielo» no designa un lugar, sino la majestad de Dios y su presencia en el corazón de los justos. El cielo es también la patria hacia la que caminamos.',
   'El artículo siguiente explica las siete peticiones, una por una, del nombre de Dios al «líbranos del mal». La del perdón se detiene en lo que el Evangelio de hoy subraya: la misericordia de Dios no puede entrar en un corazón que no perdona a los que lo ofenden.',
   'Las dos secciones están gratis en la página del Vaticano y se leen en media hora. Son una buena compañía para rezar despacio el Padrenuestro en Cuaresma.']},
  'en': {'title': 'Catechism of the Catholic Church: the Our Father', 'paras': [
   'The Catechism of the Catholic Church, published by Saint John Paul II in 1992, has four parts: what we believe, how we celebrate it, how we live and how we pray. The fourth part ends with an explanation of the Our Father, the prayer Jesus teaches in today’s Gospel.',
   'It begins with trust: we approach God with the boldness of children, because Christ has opened the way and the Spirit makes us cry “Abba, Father.”',
   'Then it explains the word “Father.” To say it well we need humility, and to purify the images we bring from our own history. We can call God Father because the Son has revealed him and because baptism makes us his children.',
   'The word “our,” says the Catechism, expresses not possession but an entirely new relationship with God. It unites us with the Church, with all Christians and with all humanity.',
   'And “who art in heaven” does not mean a place but God’s majesty and his presence in the hearts of the just. Heaven is also the homeland toward which we walk.',
   'The next article explains the seven petitions one by one, from God’s name to “deliver us from evil.” The petition on forgiveness dwells on what today’s Gospel stresses: God’s mercy cannot enter a heart that does not forgive those who have wronged it.',
   'Both sections are free on the Vatican website, in Spanish and other languages, and take about half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
