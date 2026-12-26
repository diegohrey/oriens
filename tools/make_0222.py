import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 22 de febrero de 2027: Cátedra de San Pedro, apóstol (fiesta)', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-22'}
LG = {'label': 'Concilio Vaticano II · Lumen gentium, constitución dogmática sobre la Iglesia, 21 de noviembre de 1964 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_sp.html'}
LGEN = {'label': 'Second Vatican Council · Lumen gentium, dogmatic constitution on the Church, November 21, 1964 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_en.html'}

AM = ('San Pedro, / pescador de Galilea, / Jesús te preguntó: / y ustedes, / ¿quién dicen que soy yo? / Y tú respondiste: / tú eres el Mesías, / el Hijo de Dios vivo. // '
      'Entonces Jesús te dijo: / tú eres Pedro, / y sobre esta piedra edificaré mi Iglesia. / Te dio las llaves del Reino / y te pidió que confirmaras en la fe a tus hermanos. // '
      'Hoy la Iglesia celebra tu cátedra, / la silla del maestro, / que habla de tu servicio de enseñar y de guiar / al pueblo de Dios. // '
      'En tu carta nos dices: / apacienten el rebaño de Dios / con gusto y con generosidad, / siendo ejemplo para todos. // '
      'Señor, / te pedimos por el Papa, / sucesor de Pedro. / Dale fuerza, / sabiduría / y un corazón de pastor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / el Señor es mi pastor, / nada me falta. / En verdes praderas me hace descansar, / aunque camine por cañadas oscuras, / nada temo, / porque tú vas conmigo. // '
      'Esta noche, / antes de dormir, / reza un padrenuestro y un avemaría por el Papa / y por los obispos, / para que cuiden al pueblo de Dios / con el corazón de Jesús. // '
      'San Pedro, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Peter, fisherman of Galilee, Jesus asked you: and you, who do you say that I am? And you answered: you are the Christ, the Son of the living God. Then Jesus said to you: you are Peter, and on this rock I will build my Church. He gave you the keys of the Kingdom and asked you to strengthen your brothers in the faith. '
         'Today the Church celebrates your chair, the teacher’s seat, which speaks of your service of teaching and guiding the people of God. In your letter you tell us: tend the flock of God willingly and generously, being an example to all. '
         'Lord, we pray for the Pope, the successor of Peter. Give him strength, wisdom and a shepherd’s heart. Amen.')

D = {'date': '2027-02-22', 'slug': 'catedra-de-san-pedro', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Cátedra de San Pedro', 'title': 'Fiesta del apóstol Pedro', 'am': AM, 'pm': PM,
  'liturgy': 'Cátedra de San Pedro, apóstol · Fiesta · 1 Pe 5,1-4; Sal 23; Mt 16,13-19',
  'virtue': 'La unidad en la fe',
  'gesture': 'Hoy reza un padrenuestro y un avemaría por el Papa.',
  'life': ['La palabra «cátedra» significa silla, y en concreto la silla desde la que enseña el maestro o el obispo. La fiesta de hoy no celebra un mueble, sino la misión que Jesús confió a Pedro: enseñar, guiar y mantener unidos en la fe a sus hermanos.',
           'El Evangelio de hoy lo cuenta. En Cesarea de Filipo, Jesús pregunta a los discípulos quién dicen que es él. Pedro responde: «Tú eres el Mesías, el Hijo de Dios vivo». Y Jesús le dice: «Tú eres Pedro, y sobre esta piedra edificaré mi Iglesia», y le promete las llaves del Reino de los cielos.',
           'En Roma esta fiesta se celebra desde hace muchos siglos. En la basílica de San Pedro, al fondo, Gian Lorenzo Bernini levantó entre 1657 y 1666 un gran altar de bronce que guarda una antigua silla de madera, venerada como cátedra de Pedro, sostenida por cuatro Padres de la Iglesia.',
           'El Concilio Vaticano II enseña que el Papa, como sucesor de Pedro, es el principio y fundamento perpetuo y visible de la unidad de la fe y de la comunión. Por eso hoy la Iglesia de todo el mundo reza por el Papa.'],
  'facts': ['«Cátedra» viene del griego kathédra, «asiento».', 'La palabra «catedral» nace de ahí: es la iglesia donde está la cátedra del obispo.', 'El altar de Bernini sostiene la cátedra con cuatro Padres de la Iglesia: Ambrosio, Agustín, Atanasio y Juan Crisóstomo.'],
  'book': {'title': 'Lumen gentium', 'author': 'Concilio Vaticano II, 1964', 'quote': 'El Romano Pontífice, como sucesor de Pedro, es el principio y fundamento perpetuo y visible de unidad.', 'cite': 'Lumen gentium, 23', 'note': 'La constitución del Concilio Vaticano II sobre la Iglesia, que explica quién es el pueblo de Dios y cuál es la misión de Pedro y de los obispos.'},
  'sources': [EV, LG],
  'nameNote': '«Pedro» viene del griego Pétros, «piedra», traducción del arameo Kefas, el nombre que Jesús le dio a Simón.'},
 'en': {'name': 'Chair of Saint Peter', 'title': 'Feast of the apostle Peter', 'prayer': PR_EN,
  'liturgy': 'Chair of Saint Peter, Apostle · Feast · 1 Pt 5:1-4; Ps 23; Mt 16:13-19',
  'virtue': 'Unity in faith',
  'gesture': 'Today pray an Our Father and a Hail Mary for the Pope.',
  'life': ['The word “chair,” cathedra, means a seat, and in particular the seat from which a teacher or a bishop teaches. Today’s feast does not celebrate a piece of furniture, but the mission Jesus entrusted to Peter: to teach, to guide and to keep his brothers united in the faith.',
           'Today’s Gospel tells it. At Caesarea Philippi, Jesus asks the disciples who they say he is. Peter answers: “You are the Christ, the Son of the living God.” And Jesus tells him: “You are Peter, and on this rock I will build my Church,” and promises him the keys of the Kingdom of heaven.',
           'In Rome this feast has been kept for many centuries. At the far end of Saint Peter’s Basilica, Gian Lorenzo Bernini raised between 1657 and 1666 a great bronze altar that holds an ancient wooden chair, venerated as the chair of Peter, held up by four Fathers of the Church.',
           'The Second Vatican Council teaches that the Pope, as successor of Peter, is the perpetual and visible principle and foundation of unity of faith and communion. That is why today the Church throughout the world prays for the Pope.'],
  'facts': ['“Cathedra” comes from the Greek kathedra, “seat.”', 'The word “cathedral” comes from it: the church where the bishop’s chair stands.', 'Bernini’s altar holds up the chair with four Fathers of the Church: Ambrose, Augustine, Athanasius and John Chrysostom.'],
  'book': {'title': 'Lumen gentium', 'author': 'Second Vatican Council, 1964', 'quote': '', 'cite': '', 'note': 'The Second Vatican Council’s constitution on the Church, which explains who the people of God are and what the mission of Peter and the bishops is.'},
  'sources': [LGEN],
  'nameNote': '“Peter” comes from the Greek Petros, “rock,” translating the Aramaic Kephas, the name Jesus gave to Simon.'},
 'namesTitle': {'es': 'Qué significa «cátedra»', 'la': 'Quid significet «cathedra»', 'en': 'What “chair” means', 'it': 'Che cosa significa «cattedra»', 'pt': 'O que significa «cátedra»', 'fr': 'Ce que signifie « chaire »', 'de': 'Was „Kathedra“ bedeutet', 'pl': 'Co znaczy „katedra”', 'tl': 'Ano ang kahulugan ng «luklukan»', 'sw': 'Maana ya «kiti»'},
 'short': {
  'it': ('Cattedra di San Pietro', 'Festa dell’apostolo Pietro', 'Oggi prega un Padre nostro e un’Ave Maria per il Papa.', 'San Pietro, prega per noi. Amen.', 'Tu sei Pietro, e su questa pietra edificherò la mia Chiesa.', 'L’unità nella fede'),
  'pt': ('Cátedra de São Pedro', 'Festa do apóstolo Pedro', 'Hoje reza um Pai-nosso e uma Ave-Maria pelo Papa.', 'São Pedro, rogai por nós. Amém.', 'Tu és Pedro, e sobre esta pedra edificarei a minha Igreja.', 'A unidade na fé'),
  'fr': ('Chaire de saint Pierre', 'Fête de l’apôtre Pierre', 'Aujourd’hui, prie un Notre Père et un Je vous salue Marie pour le pape.', 'Saint Pierre, prie pour nous. Amen.', 'Tu es Pierre, et sur cette pierre je bâtirai mon Église.', 'L’unité dans la foi'),
  'de': ('Kathedra Petri', 'Fest des Apostels Petrus', 'Bete heute ein Vaterunser und ein Ave Maria für den Papst.', 'Heiliger Petrus, bitte für uns. Amen.', 'Du bist Petrus, und auf diesen Felsen werde ich meine Kirche bauen.', 'Einheit im Glauben'),
  'la': ('Cathedra Sancti Petri', 'Festum Petri apostoli', 'Hodie Pater noster et Ave Maria pro Papa ora.', 'Sancte Petre, ora pro nobis. Amen.', 'Tu es Petrus, et super hanc petram aedificabo Ecclesiam meam.', 'Unitas in fide')},
 'bookShort': ('Lumen gentium', 'Concilium Vaticanum II'),
 'names': {'la': 'Cathedra', 'es': 'Cátedra', 'it': 'Cattedra', 'pt': 'Cátedra', 'fr': 'Chaire', 'en': 'Chair', 'de': 'Kathedra', 'pl': 'Katedra', 'tl': 'Luklukan', 'sw': 'Kiti'},
 'feast': k('22 de febrero', 'February 22', '22 febbraio', '22 de fevereiro', '22 février', '22. Februar', 'VIII Kalendas Martias'),
 'places': [
  {'lat': 41.9022, 'lon': 12.4539, 'year': '1666', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Basílica de San Pedro, Roma', 'El altar de la Cátedra, de Bernini.'), ('en', 'Saint Peter’s Basilica, Rome', 'Bernini’s Altar of the Chair.'), ('it', 'Basilica di San Pietro', 'Cattedra del Bernini.'), ('pt', 'Basílica de São Pedro', 'Cátedra de Bernini.'), ('fr', 'Basilique Saint-Pierre', 'Chaire du Bernin.'), ('de', 'Petersdom', 'Kathedra Berninis.'), ('la', 'Basilica Sancti Petri', 'Cathedra Bernini.')]}},
  {'lat': 33.2486, 'lon': 35.6942, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cesarea de Filipo', 'Allí Pedro confesó: tú eres el Mesías.'), ('en', 'Caesarea Philippi', 'Here Peter confessed: you are the Christ.'), ('it', 'Cesarea di Filippo', 'Confessione di Pietro.'), ('pt', 'Cesareia de Filipe', 'Confissão de Pedro.'), ('fr', 'Césarée de Philippe', 'Confession de Pierre.'), ('de', 'Caesarea Philippi', 'Bekenntnis des Petrus.'), ('la', 'Caesarea Philippi', 'Confessio Petri.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Cátedra de San Pedro', 'lead': '«Tu es Petrus», las palabras de Jesús a Pedro, en canto gregoriano y en la polifonía de Palestrina cantada por el coro de la Capilla Sixtina, y el salmo 23 del día, «El Señor es mi pastor», en la música de John Rutter.'},
                'en': {'title': 'Music for the Chair of Saint Peter', 'lead': '“Tu es Petrus,” Jesus’ words to Peter, in Gregorian chant and in Palestrina’s polyphony sung by the Sistine Chapel Choir, and the day’s Psalm 23, “The Lord is my shepherd,” set by John Rutter.'}},
 'hymns': [
  {'title': 'Tu es Petrus', 'lang': 'la', 'sub': k('Antífona gregoriana de comunión', 'Gregorian communion antiphon', 'Antifona gregoriana di comunione', 'Antífona gregoriana de comunhão', 'Antienne grégorienne de communion', 'Gregorianische Communio', 'Communio'),
   'note': k('«Tú eres Pedro, y sobre esta piedra edificaré mi Iglesia»: las palabras del Evangelio de hoy, cantadas en la comunión.', '“You are Peter, and on this rock I will build my Church”: the words of today’s Gospel, sung at communion.', '', '', '', '', ''),
   'listen': [listen('F Benedictus', 'chant', 'https://www.youtube.com/watch?v=pYLOuBQThRo')]},
  {'title': 'Tu es Petrus · G. P. da Palestrina', 'lang': 'la', 'sub': k('Motete a seis voces', 'Motet for six voices', 'Mottetto a sei voci', 'Motete a seis vozes', 'Motet à six voix', 'Motette für sechs Stimmen', 'Motettum'),
   'note': k('Las mismas palabras en la polifonía de Palestrina, el gran maestro de la música de Roma, cantadas por el coro del Papa.', 'The same words in the polyphony of Palestrina, the great master of Roman music, sung by the Pope’s own choir.', '', '', '', '', ''),
   'listen': [listen('Cappella Musicale Pontificia Sistina', 'polyphony', 'https://www.youtube.com/watch?v=dPsMQwkDUdo')]},
  {'title': 'The Lord is my shepherd · Rutter', 'lang': 'en', 'sub': k('Salmo 23', 'Psalm 23', 'Salmo 23', 'Salmo 23', 'Psaume 23', 'Psalm 23', 'Psalmus XXII'),
   'note': k('El salmo responsorial de hoy, «El Señor es mi pastor, nada me falta», con oboe y coro, en la música del inglés John Rutter.', 'Today’s responsorial psalm, “The Lord is my shepherd, there is nothing I shall want,” with oboe and choir, set by the Englishman John Rutter.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=wqGJ_Gh6Fnk')]}],
 'playlistLabel': k('Cátedra de San Pedro: escucha las tres piezas seguidas', 'Chair of Saint Peter: play all three pieces', 'Cattedra di San Pietro: ascolta tutti i brani', 'Cátedra de São Pedro: ouve todas as peças', 'Chaire de saint Pierre : écoute les trois pièces', 'Kathedra Petri: alle Stücke anhören', 'Cathedra Petri: omnia audi'),
 'bookDeep': {'links': [LG | {'lang': 'es'}, LGEN | {'lang': 'en'}],
  'es': {'title': 'Lumen gentium', 'paras': [
   'El 21 de noviembre de 1964 el Concilio Vaticano II aprobó y el papa San Pablo VI promulgó esta constitución dogmática sobre la Iglesia. Su nombre, «Luz de los pueblos», viene de sus primeras palabras: la luz de los pueblos es Cristo, y esa luz se refleja en el rostro de la Iglesia.',
   'Tiene ocho capítulos. Los dos primeros explican el misterio de la Iglesia y la presentan como pueblo de Dios, formado por todos los bautizados.',
   'El capítulo tercero trata de la constitución jerárquica de la Iglesia. Enseña que Jesús eligió a los Doce y puso al frente de ellos a Pedro, y que en él instituyó el principio y fundamento, perpetuo y visible, de la unidad de fe y de comunión. Los obispos son sucesores de los apóstoles, y el Papa, sucesor de Pedro.',
   'Los capítulos siguientes hablan de los laicos, de la llamada universal a la santidad, de los religiosos y de la Iglesia peregrina unida a la Iglesia del cielo.',
   'El último capítulo está dedicado a la Virgen María, Madre de Dios, en el misterio de Cristo y de la Iglesia. El mismo día en que promulgó la constitución, Pablo VI proclamó a María Madre de la Iglesia.',
   'En la fiesta de la Cátedra de San Pedro conviene leer al menos los números dieciocho al veintitrés del capítulo tercero: ayudan a entender por qué rezamos por el Papa y qué significa la unidad de la Iglesia.',
   'El texto completo está gratis en la página del Vaticano. El capítulo tercero se lee en media hora.']},
  'en': {'title': 'Lumen gentium', 'paras': [
   'On November 21, 1964, the Second Vatican Council approved and Pope Saint Paul VI promulgated this dogmatic constitution on the Church. Its name, “Light of the nations,” comes from its first words: Christ is the light of the nations, and that light shines on the face of the Church.',
   'It has eight chapters. The first two explain the mystery of the Church and present it as the people of God, made up of all the baptized.',
   'The third chapter deals with the hierarchical constitution of the Church. It teaches that Jesus chose the Twelve and placed Peter at their head, and in him established the lasting and visible source and foundation of unity of faith and communion. The bishops are successors of the apostles, and the Pope, successor of Peter.',
   'The following chapters speak of the laity, of the universal call to holiness, of religious, and of the pilgrim Church united with the Church in heaven.',
   'The last chapter is devoted to the Virgin Mary, Mother of God, in the mystery of Christ and of the Church. On the very day he promulgated the constitution, Paul VI proclaimed Mary Mother of the Church.',
   'On the feast of the Chair of Saint Peter it is worth reading at least numbers eighteen to twenty-three of the third chapter: they help us understand why we pray for the Pope and what the unity of the Church means.',
   'The full text is free on the Vatican website, in English and Spanish. The third chapter can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
