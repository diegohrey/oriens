import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 18 de marzo de 2027: jueves de la V semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-18'}
CE = {'label': 'Catholic Encyclopedia · St. Cyril of Jerusalem (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/04595b.htm'}
BXVI = {'label': 'Benedicto XVI · Audiencia general del 27 de junio de 2007, sobre San Cirilo de Jerusalén (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070627.html'}
CAT = {'label': 'San Cirilo de Jerusalén · Catequesis, traducción inglesa (New Advent)', 'url': 'https://www.newadvent.org/fathers/3101.htm'}
CATEN = {'label': 'Saint Cyril of Jerusalem · Catechetical Lectures (New Advent)', 'url': CAT['url']}
BXVIEN = {'label': 'Benedict XVI · General audience of June 27, 2007, on Saint Cyril of Jerusalem (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070627.html'}

AM = ('San Cirilo de Jerusalén, / obispo de la ciudad santa, / tres veces te desterraron / en tiempos de mucha confusión, / y tres veces volviste a tu pueblo. / Al final de tu vida, / en el concilio de Constantinopla, / confesaste con toda la Iglesia la fe de Nicea. // '
      'En la basílica del Santo Sepulcro, / durante la Cuaresma, / preparabas a los catecúmenos para el bautismo, / y en la semana de Pascua / les explicabas los sacramentos que acababan de recibir. / Tus catequesis todavía nos enseñan / a creer, a vivir y a celebrar. // '
      'Hoy Jesús nos dice: / antes que Abrahán existiera, / yo soy. // '
      'Señor, / en estos últimos días de Cuaresma, / renueva en nosotros la alegría de nuestro bautismo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / el Señor se acuerda siempre de su alianza, / de la palabra dada por mil generaciones. // '
      'Esta noche, / antes de dormir, / haz la señal de la cruz despacio, / como la hiciste el día de tu bautismo, / aunque no lo recuerdes, / y reza el Credo / con palabras sencillas y con amor. // '
      'San Cirilo, / ruega por los que se preparan para el bautismo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Cyril of Jerusalem, bishop of the holy city, three times you were exiled in times of great confusion, and three times you returned to your people. At the end of your life, at the Council of Constantinople, you confessed the faith of Nicaea with the whole Church. In the basilica of the Holy Sepulchre, during Lent, you prepared catechumens for baptism, and in Easter week you explained to them the sacraments they had just received. Your catecheses still teach us to believe, to live and to celebrate. '
         'Today Jesus tells us: before Abraham was, I am. Lord, in these last days of Lent, renew in us the joy of our baptism. Amen.')

D = {'date': '2027-03-18', 'slug': 'san-cirilo-de-jerusalen', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Cirilo de Jerusalén', 'title': 'Obispo y doctor de la Iglesia', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la V semana de Cuaresma · Conmemoración de San Cirilo de Jerusalén, obispo y doctor de la Iglesia · Gn 17,3-9; Sal 105; Jn 8,51-59',
  'virtue': 'Enseñar la fe con paciencia',
  'gesture': 'Hoy reza el Credo despacio, frase por frase.',
  'life': ['Cirilo nació hacia el año 315, cerca de Jerusalén. Fue ordenado sacerdote por San Máximo, obispo de la ciudad, y hacia el año 348 lo sucedió como obispo de Jerusalén.',
           'Hacia esos años predicó sus famosas catequesis en la basílica que el emperador Constantino había levantado sobre el Santo Sepulcro. Son un discurso de introducción, dieciocho instrucciones de Cuaresma para los catecúmenos que se preparaban al bautismo, y cinco catequesis «mistagógicas», en la semana de Pascua, para los recién bautizados.',
           'Fueron años de grandes discusiones sobre la fe, y Cirilo fue desterrado tres veces: en 357, en 360 y en 367, esta última vez hasta 378. En 381 participó en el concilio de Constantinopla, que confirmó la fe de Nicea.',
           'Partió al cielo hacia el año 386, probablemente un 18 de marzo. Es doctor de la Iglesia. Benedicto XVI dijo de sus catequesis que son una catequesis integral, que implica el cuerpo, el alma y el espíritu.'],
  'facts': ['Predicó sus catequesis en la basílica del Santo Sepulcro.', 'Fue desterrado tres veces.', 'Participó en el concilio de Constantinopla de 381.'],
  'book': {'title': 'Catequesis', 'author': 'San Cirilo de Jerusalén, hacia 348', 'quote': 'Una catequesis integral que, al implicar el cuerpo, el alma y el espíritu…', 'cite': 'Benedicto XVI, audiencia del 27 de junio de 2007', 'note': 'Las instrucciones que Cirilo daba a los que iban a ser bautizados en Jerusalén, y a los recién bautizados en la Pascua.'},
  'sources': [EV, CE, BXVI],
  'nameNote': '«Cirilo» viene del griego kýrios, «señor».'},
 'en': {'name': 'Saint Cyril of Jerusalem', 'title': 'Bishop and Doctor of the Church', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Fifth Week of Lent · Commemoration of Saint Cyril of Jerusalem, bishop and Doctor of the Church · Gn 17:3-9; Ps 105; Jn 8:51-59',
  'virtue': 'Teaching the faith patiently',
  'gesture': 'Today pray the Creed slowly, line by line.',
  'life': ['Cyril was born around 315, near Jerusalem. He was ordained a priest by Saint Maximus, bishop of the city, and around 348 succeeded him as bishop of Jerusalem.',
           'Around those years he preached his famous catecheses in the basilica Emperor Constantine had built over the Holy Sepulchre. They are an introductory address, eighteen Lenten instructions for catechumens preparing for baptism, and five “mystagogical” catecheses, in Easter week, for the newly baptized.',
           'These were years of great disputes about the faith, and Cyril was exiled three times: in 357, in 360 and in 367, the last time until 378. In 381 he took part in the Council of Constantinople, which confirmed the faith of Nicaea.',
           'He went to heaven around 386, probably on a March 18. He is a Doctor of the Church. Benedict XVI said of his catecheses that they are an integral catechesis, involving body, soul and spirit.'],
  'facts': ['He preached his catecheses in the basilica of the Holy Sepulchre.', 'He was exiled three times.', 'He took part in the Council of Constantinople of 381.'],
  'book': {'title': 'Catechetical Lectures', 'author': 'Saint Cyril of Jerusalem, around 348', 'quote': '', 'cite': '', 'note': 'The instructions Cyril gave to those about to be baptized in Jerusalem, and to the newly baptized at Easter.'},
  'sources': [CATEN, BXVIEN],
  'nameNote': '“Cyril” comes from the Greek kyrios, “lord.”'},
 'short': {
  'it': ('San Cirillo di Gerusalemme', 'Vescovo e dottore della Chiesa', 'Oggi prega il Credo piano, frase per frase.', 'San Cirillo, prega per noi. Amen.', 'Preparava i catecumeni al battesimo.', 'Insegnare la fede con pazienza'),
  'pt': ('São Cirilo de Jerusalém', 'Bispo e doutor da Igreja', 'Hoje reza o Credo devagar, frase a frase.', 'São Cirilo, rogai por nós. Amém.', 'Preparava os catecúmenos para o batismo.', 'Ensinar a fé com paciência'),
  'fr': ('Saint Cyrille de Jérusalem', 'Évêque et docteur de l’Église', 'Aujourd’hui, prie le Credo lentement, phrase par phrase.', 'Saint Cyrille, prie pour nous. Amen.', 'Il préparait les catéchumènes au baptême.', 'Enseigner la foi avec patience'),
  'de': ('Heiliger Kyrill von Jerusalem', 'Bischof und Kirchenlehrer', 'Bete heute langsam das Credo, Satz für Satz.', 'Heiliger Kyrill, bitte für uns. Amen.', 'Er bereitete die Taufbewerber vor.', 'Den Glauben geduldig lehren'),
  'la': ('Sanctus Cyrillus Hierosolymitanus', 'Episcopus et Ecclesiae doctor', 'Hodie lente Credo ora.', 'Sancte Cyrille, ora pro nobis. Amen.', 'Catechumenos ad baptismum praeparabat.', 'Fidem patienter docere')},
 'bookShort': ('Catecheses', 'Cyrillus Hierosolymitanus'),
 'names': {'la': 'Cyrillus', 'es': 'Cirilo', 'it': 'Cirillo', 'pt': 'Cirilo', 'fr': 'Cyrille', 'en': 'Cyril', 'de': 'Kyrill', 'pl': 'Cyryl', 'tl': 'Cirilo', 'sw': 'Sirili'},
 'feast': k('18 de marzo', 'March 18', '18 marzo', '18 de março', '18 mars', '18. März', 'XV Kalendas Apriles'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2296, 'year': '348', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, Santo Sepulcro', 'Allí predicaba sus catequesis.'), ('en', 'Jerusalem, Holy Sepulchre', 'He preached his catecheses here.'), ('it', 'Gerusalemme, Santo Sepolcro', 'Le catechesi.'), ('pt', 'Jerusalém, Santo Sepulcro', 'As catequeses.'), ('fr', 'Jérusalem, Saint-Sépulcre', 'Les catéchèses.'), ('de', 'Jerusalem, Grabeskirche', 'Katechesen.'), ('la', 'Hierosolyma, Sanctum Sepulcrum', 'Catecheses.')]}},
  {'lat': 41.0082, 'lon': 28.9784, 'year': '381', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Constantinopla', 'El concilio de 381.'), ('en', 'Constantinople', 'The Council of 381.'), ('it', 'Costantinopoli', 'Concilio del 381.'), ('pt', 'Constantinopla', 'Concílio de 381.'), ('fr', 'Constantinople', 'Concile de 381.'), ('de', 'Konstantinopel', 'Konzil von 381.'), ('la', 'Constantinopolis', 'Concilium anni 381.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Cirilo de Jerusalén', 'lead': 'El salmo 42, «Como busca la cierva corrientes de agua», que la Iglesia canta en la noche de Pascua camino de la fuente bautismal, en la música de Palestrina, y dos cantos al misterio de la Eucaristía, que Cirilo explicaba a los recién bautizados: «O sacrum convivium» y «Adoro te devote».'},
                'en': {'title': 'Music for Saint Cyril of Jerusalem', 'lead': 'Psalm 42, “As the deer longs for running streams,” which the Church sings on Easter night on the way to the baptismal font, set by Palestrina, and two songs to the mystery of the Eucharist, which Cyril explained to the newly baptized: “O sacrum convivium” and “Adoro te devote.”'}},
 'hymns': [
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Salmo 42', 'Psalm 42', 'Salmo 42', 'Salmo 42', 'Psaume 42', 'Psalm 42', 'Psalmus XLI'),
   'note': k('«Como busca la cierva corrientes de agua, así mi alma te busca a ti, Dios mío»: el salmo de los que van a ser bautizados.', '“As the deer longs for running streams, so my soul longs for you, O God”: the psalm of those about to be baptized.', '', '', '', '', ''),
   'listen': [listen('James Kennerley', 'polyphony', 'https://www.youtube.com/watch?v=WUE2bAQHyns')]},
  {'title': 'O sacrum convivium · Messiaen', 'lang': 'la', 'sub': k('Antífona eucarística', 'Eucharistic antiphon', 'Antifona eucaristica', 'Antífona eucarística', 'Antienne eucharistique', 'Eucharistische Antiphon', 'Antiphona'),
   'note': k('«Oh sagrado banquete, en que Cristo es nuestra comida»: el misterio que Cirilo explicaba en la semana de Pascua.', '“O sacred banquet, in which Christ is received”: the mystery Cyril explained in Easter week.', '', '', '', '', ''),
   'listen': [listen('Choir of Clare College, Cambridge; Graham Ross', 'choir', 'https://www.youtube.com/watch?v=atc_0ERYlWs')]},
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno eucarístico de Santo Tomás de Aquino', 'Eucharistic hymn of Saint Thomas Aquinas', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus eucharisticus'),
   'note': k('«Te adoro con devoción, Dios escondido»: la fe en la presencia de Cristo que Cirilo enseñaba a los recién bautizados.', '“Godhead here in hiding, whom I do adore”: the faith in Christ’s presence Cyril taught the newly baptized.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]}],
 'playlistLabel': k('San Cirilo de Jerusalén: escucha las tres piezas seguidas', 'Saint Cyril of Jerusalem: play all three pieces', 'San Cirillo di Gerusalemme: ascolta tutti i brani', 'São Cirilo de Jerusalém: ouve todas as peças', 'Saint Cyrille de Jérusalem : écoute les trois pièces', 'Heiliger Kyrill von Jerusalem: alle Stücke anhören', 'Sanctus Cyrillus: omnia audi'),
 'bookDeep': {'links': [BXVI | {'lang': 'es'}, CAT | {'lang': 'en'}],
  'es': {'title': 'Las catequesis de San Cirilo de Jerusalén', 'paras': [
   'Las catequesis de San Cirilo son veinticuatro instrucciones que el obispo de Jerusalén predicó, hacia el año 348, en la basílica del Santo Sepulcro, a pocos pasos del lugar de la cruz y de la tumba vacía de Jesús.',
   'Empiezan con un discurso de introducción, que invita a los catecúmenos a entrar con un corazón sincero, porque Dios mira el corazón y no solo la apariencia.',
   'Siguen dieciocho catequesis de Cuaresma, que explican el Credo frase por frase, con muchas citas de la Biblia: Dios Padre, Jesucristo, el Espíritu Santo, la Iglesia y la resurrección.',
   'Las cinco últimas, llamadas «mistagógicas», se predicaban en la semana de Pascua a los recién bautizados, y explican lo que habían vivido en la noche santa: el bautismo, la confirmación y la Eucaristía.',
   'Benedicto XVI, en su audiencia del 27 de junio de 2007, dijo que la enseñanza de Cirilo tiene tres dimensiones: doctrinal, moral y mistagógica, y que es una catequesis integral, que implica el cuerpo, el alma y el espíritu.',
   'Leerlas en estos últimos días de Cuaresma es una manera hermosa de prepararse para la Pascua, como lo hacían los cristianos de Jerusalén hace dieciséis siglos.',
   'La audiencia de Benedicto XVI está gratis en español en la página del Vaticano, y las catequesis, en inglés, en New Advent.']},
  'en': {'title': 'The catecheses of Saint Cyril of Jerusalem', 'paras': [
   'The catecheses of Saint Cyril are twenty-four instructions the bishop of Jerusalem preached, around 348, in the basilica of the Holy Sepulchre, a few steps from the place of the cross and the empty tomb of Jesus.',
   'They begin with an introductory address, inviting catechumens to enter with a sincere heart, because God looks at the heart and not only at appearances.',
   'Then come eighteen Lenten catecheses, which explain the Creed line by line, with many quotations from the Bible: God the Father, Jesus Christ, the Holy Spirit, the Church and the resurrection.',
   'The last five, called “mystagogical,” were preached in Easter week to the newly baptized, and explain what they had lived on the holy night: baptism, confirmation and the Eucharist.',
   'Benedict XVI, in his audience of June 27, 2007, said that Cyril’s teaching has three dimensions, doctrinal, moral and mystagogical, and that it is an integral catechesis involving body, soul and spirit.',
   'Reading them in these last days of Lent is a beautiful way to prepare for Easter, as the Christians of Jerusalem did sixteen centuries ago.',
   'Benedict XVI’s audience is free on the Vatican website, and the catecheses are free in English on New Advent.']}}}

if __name__ == '__main__':
    build(D)
