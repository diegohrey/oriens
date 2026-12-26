import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 11 de marzo de 2027: jueves de la IV semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-11'}
VN = {'label': 'Vatican News · Santos del 11 de marzo: San Sofronio de Jerusalén', 'url': 'https://www.vaticannews.va/es/santos/03/11.html'}
NCE = {'label': 'New Catholic Encyclopedia · Sophronius, St. (encyclopedia.com, en inglés)', 'url': 'https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/sophronius-st'}
NCEEN = {'label': 'New Catholic Encyclopedia · Sophronius, St. (encyclopedia.com)', 'url': NCE['url']}
CIC = {'label': 'Catecismo de la Iglesia Católica · El Hijo de Dios se hizo hombre, números 456-483 (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p122a3p1_sp.html'}
CICEN = {'label': 'Catechism of the Catholic Church · The Son of God became man, 456-483 (vatican.va, in Spanish)', 'url': CIC['url']}

AM = ('San Sofronio, / naciste en Damasco, / fuiste monje en Egipto, junto al Jordán / y en los monasterios de Jerusalén, / y recorriste el mundo con tu amigo Juan Mosco, / recogiendo las historias de los monjes santos. // '
      'Defendiste con valor la fe de la Iglesia: / que Jesús es Dios verdadero y hombre verdadero, / con voluntad divina y voluntad humana. // '
      'Fuiste obispo de Jerusalén en años muy difíciles. / Cuando la ciudad cambió de manos, / cuidaste de tu pueblo / y pediste que los cristianos pudieran seguir rezando en libertad. // '
      'Hoy Moisés suplica por su pueblo, / y el Señor renuncia al castigo. // '
      'Señor, / que hoy sepamos rezar por los demás, / como Moisés y como Sofronio. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy Jesús nos dijo: / estudiáis las Escrituras / pensando encontrar en ellas la vida eterna, / y ellas hablan de mí. / Pero no queréis venir a mí / para tener vida. // '
      'Esta noche, / antes de dormir, / abre la Biblia en el evangelio de mañana, / lee unas líneas despacio, / y ve a Jesús, / que te espera en su palabra. // '
      'San Sofronio, / ruega por Jerusalén y por los cristianos de Tierra Santa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Sophronius, you were born in Damascus, were a monk in Egypt, by the Jordan and in the monasteries of Jerusalem, and travelled the world with your friend John Moschus, gathering the stories of holy monks. You bravely defended the faith of the Church: that Jesus is true God and true man, with a divine will and a human will. '
         'You were bishop of Jerusalem in very hard years. When the city changed hands, you cared for your people and asked that Christians might go on praying in freedom. Today Moses pleads for his people, and the Lord relents. Lord, may we know how to pray for others today, like Moses and like Sophronius. Amen.')

D = {'date': '2027-03-11', 'slug': 'san-sofronio-de-jerusalen', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Sofronio de Jerusalén', 'title': 'Monje y patriarca de Jerusalén', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la IV semana de Cuaresma · Martirologio: San Sofronio, obispo de Jerusalén · Éx 32,7-14; Sal 106; Jn 5,31-47',
  'virtue': 'La fidelidad a la verdad',
  'gesture': 'Hoy reza por los cristianos de Tierra Santa.',
  'life': ['Sofronio nació en Damasco, en Siria, hacia el año 560. Muy probablemente es el mismo Sofronio llamado «el Sofista», un hombre de gran cultura. Hacia 580 se hizo monje en Egipto, y vivió después junto al río Jordán.',
           'Fue compañero de viaje de Juan Mosco, con quien recorrió los monasterios de Oriente y llegó hasta Roma. Mosco le dedicó su libro «El prado espiritual», una colección de historias de monjes santos. Desde 619 vivió en el monasterio de San Teodosio, cerca de Jerusalén.',
           'En 633 viajó a Alejandría y a Constantinopla para defender la fe frente a quienes enseñaban que Cristo tenía una sola voluntad. En 634 fue elegido patriarca de Jerusalén y envió a los demás patriarcas una carta sobre las dos naturalezas de Cristo, Dios verdadero y hombre verdadero. En su sermón de Navidad de ese año cuenta con tristeza que no pudo ir a Belén, que ya estaba en manos de los ejércitos árabes.',
           'En 637 Jerusalén pasó a manos del califa Omar. Sofronio negoció con él y consiguió que los cristianos conservaran la libertad de culto. Partió al cielo el 11 de marzo de 638. Escribió también veintitrés odas sobre las fiestas cristianas.'],
  'facts': ['Juan Mosco le dedicó «El prado espiritual».', 'Fue patriarca de Jerusalén entre 634 y 638.', 'Escribió veintitrés odas sobre las fiestas cristianas.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: el Hijo de Dios se hizo hombre', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Jesús, durante su vida, su agonía y su pasión nos ha conocido y amado a todos y a cada uno de nosotros.', 'cite': 'Catecismo, 478', 'note': 'Los números del Catecismo que explican que Jesús es Dios y hombre, con voluntad humana y corazón humano, la fe que defendió Sofronio.'},
  'sources': [EV, VN, NCE, CIC],
  'nameNote': '«Sofronio» viene del griego sóphron, «prudente, sensato, de mente sana».'},
 'en': {'name': 'Saint Sophronius of Jerusalem', 'title': 'Monk and patriarch of Jerusalem', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Fourth Week of Lent · Roman Martyrology: Saint Sophronius, bishop of Jerusalem · Ex 32:7-14; Ps 106; Jn 5:31-47',
  'virtue': 'Faithfulness to the truth',
  'gesture': 'Today pray for the Christians of the Holy Land.',
  'life': ['Sophronius was born in Damascus, in Syria, around the year 560. He is most probably the same Sophronius called “the Sophist,” a man of great learning. Around 580 he became a monk in Egypt, and later lived by the river Jordan.',
           'He was the travelling companion of John Moschus, with whom he visited the monasteries of the East and went as far as Rome. Moschus dedicated to him his book “The Spiritual Meadow,” a collection of stories of holy monks. From 619 he lived in the monastery of Saint Theodosius, near Jerusalem.',
           'In 633 he travelled to Alexandria and Constantinople to defend the faith against those who taught that Christ had only one will. In 634 he was elected patriarch of Jerusalem and sent the other patriarchs a letter on the two natures of Christ, true God and true man. In his Christmas sermon that year he tells with sadness that he could not go to Bethlehem, already held by the Arab armies.',
           'In 637 Jerusalem passed to the Caliph Omar. Sophronius negotiated with him and obtained freedom of worship for Christians. He went to heaven on March 11, 638. He also wrote twenty-three odes on the Christian feasts.'],
  'facts': ['John Moschus dedicated “The Spiritual Meadow” to him.', 'He was patriarch of Jerusalem from 634 to 638.', 'He wrote twenty-three odes on the Christian feasts.'],
  'book': {'title': 'Catechism of the Catholic Church: the Son of God became man', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s numbers explaining that Jesus is God and man, with a human will and a human heart, the faith Sophronius defended.'},
  'sources': [NCEEN, CICEN],
  'nameNote': '“Sophronius” comes from the Greek sophron, “prudent, sensible, of sound mind.”'},
 'short': {
  'it': ('San Sofronio di Gerusalemme', 'Monaco e patriarca di Gerusalemme', 'Oggi prega per i cristiani della Terra Santa.', 'San Sofronio, prega per noi. Amen.', 'Difese le due volontà di Cristo.', 'La fedeltà alla verità'),
  'pt': ('São Sofrónio de Jerusalém', 'Monge e patriarca de Jerusalém', 'Hoje reza pelos cristãos da Terra Santa.', 'São Sofrónio, rogai por nós. Amém.', 'Defendeu as duas vontades de Cristo.', 'A fidelidade à verdade'),
  'fr': ('Saint Sophrone de Jérusalem', 'Moine et patriarche de Jérusalem', 'Aujourd’hui, prie pour les chrétiens de Terre sainte.', 'Saint Sophrone, prie pour nous. Amen.', 'Il défendit les deux volontés du Christ.', 'La fidélité à la vérité'),
  'de': ('Heiliger Sophronius von Jerusalem', 'Mönch und Patriarch von Jerusalem', 'Bete heute für die Christen im Heiligen Land.', 'Heiliger Sophronius, bitte für uns. Amen.', 'Er verteidigte die zwei Willen Christi.', 'Treue zur Wahrheit'),
  'la': ('Sanctus Sophronius Hierosolymitanus', 'Monachus et patriarcha Hierosolymitanus', 'Hodie pro Christianis Terrae Sanctae ora.', 'Sancte Sophroni, ora pro nobis. Amen.', 'Duas Christi voluntates defendit.', 'Fidelitas veritati')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'Ecclesia'),
 'names': {'la': 'Sophronius', 'es': 'Sofronio', 'it': 'Sofronio', 'pt': 'Sofrónio', 'fr': 'Sophrone', 'en': 'Sophronius', 'de': 'Sophronius', 'pl': 'Sofroniusz', 'tl': 'Sofronio', 'sw': 'Sofronio'},
 'feast': k('11 de marzo', 'March 11', '11 marzo', '11 de março', '11 mars', '11. März', 'V Idus Martias'),
 'places': [
  {'lat': 33.5138, 'lon': 36.2765, 'year': '560', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Damasco', 'Allí nació.'), ('en', 'Damascus', 'He was born here.'), ('it', 'Damasco', 'Nascita.'), ('pt', 'Damasco', 'Nascimento.'), ('fr', 'Damas', 'Naissance.'), ('de', 'Damaskus', 'Geburtsort.'), ('la', 'Damascus', 'Natus.')]}},
  {'lat': 31.7781, 'lon': 35.2299, 'year': '634', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Fue su patriarca.'), ('en', 'Jerusalem', 'He was its patriarch.'), ('it', 'Gerusalemme', 'Patriarca.'), ('pt', 'Jerusalém', 'Patriarca.'), ('fr', 'Jérusalem', 'Patriarche.'), ('de', 'Jerusalem', 'Patriarch.'), ('la', 'Hierosolyma', 'Patriarcha.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Sofronio', 'lead': 'El ofertorio gregoriano «Precatus est Moyses», sobre la súplica de Moisés de la primera lectura de hoy, y dos cantos antiguos de las Iglesias de Oriente, como los que se rezaban en la Jerusalén de Sofronio: el himno «Luz gozosa» y el Trisagio.'},
                'en': {'title': 'Music for Saint Sophronius', 'lead': 'The Gregorian offertory “Precatus est Moyses,” on Moses’ plea from today’s first reading, and two ancient chants of the Eastern Churches, like those prayed in Sophronius’s Jerusalem: the hymn “Gladsome Light” and the Trisagion.'}},
 'hymns': [
  {'title': 'Precatus est Moyses', 'lang': 'la', 'sub': k('Ofertorio gregoriano, Éxodo 32', 'Gregorian offertory, Exodus 32', 'Offertorio gregoriano', 'Ofertório gregoriano', 'Offertoire grégorien', 'Gregorianisches Offertorium', 'Offertorium'),
   'note': k('«Moisés oró ante el Señor su Dios»: la súplica de Moisés por su pueblo, que hoy escuchamos en la primera lectura.', '“Moses prayed before the Lord his God”: Moses’ plea for his people, which we hear today in the first reading.', '', '', '', '', ''),
   'listen': [listen('Mediae Aetatis Sodalicium · Nino Albarosa', 'chant', 'https://www.youtube.com/watch?v=TpPXA6_yYWo')]},
  {'title': 'Phôs hilarón · Luz gozosa', 'lang': 'grc', 'sub': k('Himno griego de la tarde, de los primeros siglos', 'Greek evening hymn of the first centuries', 'Inno greco della sera', 'Hino grego da tarde', 'Hymne grec du soir', 'Griechischer Abendhymnus', 'Hymnus vespertinus Graecus'),
   'note': k('«Luz gozosa de la santa gloria del Padre»: uno de los himnos cristianos más antiguos, cantado al encender las lámparas de la tarde.', '“O gladsome light of the holy glory of the Father”: one of the oldest Christian hymns, sung as the evening lamps are lit.', '', '', '', '', ''),
   'listen': [listen('Miraculum Rosarum', 'eastern', 'https://www.youtube.com/watch?v=vLUEDtsshY0')]},
  {'title': 'Agios o Theos · Trisagio', 'lang': 'grc', 'sub': k('Himno griego de las liturgias de Oriente', 'Greek hymn of the Eastern liturgies', 'Inno greco', 'Hino grego', 'Hymne grec', 'Griechischer Hymnus', 'Hymnus Graecus'),
   'note': k('«Santo Dios, santo fuerte, santo inmortal, ten piedad de nosotros»: la oración que Sofronio cantaba con su pueblo.', '“Holy God, Holy Mighty, Holy Immortal, have mercy on us”: the prayer Sophronius sang with his people.', '', '', '', '', ''),
   'listen': [listen('Schola Albertinum', 'eastern', 'https://www.youtube.com/watch?v=rlOhYSbuly0')]}],
 'playlistLabel': k('San Sofronio: escucha las tres piezas seguidas', 'Saint Sophronius: play all three pieces', 'San Sofronio: ascolta tutti i brani', 'São Sofrónio: ouve todas as peças', 'Saint Sophrone : écoute les trois pièces', 'Heiliger Sophronius: alle Stücke anhören', 'Sanctus Sophronius: omnia audi'),
 'bookDeep': {'links': [CIC | {'lang': 'es'}],
  'es': {'title': 'El Hijo de Dios se hizo hombre, en el Catecismo', 'paras': [
   'El Catecismo de la Iglesia Católica dedica los números 456 a 483 a explicar qué significa que el Hijo de Dios se hizo hombre. Es la parte que mejor ayuda a entender por qué luchó San Sofronio.',
   'Empieza preguntando por qué el Verbo se hizo carne: para salvarnos, para que conociéramos el amor de Dios, para ser nuestro modelo de santidad y para hacernos partícipes de la naturaleza divina.',
   'Después recorre los primeros concilios, que fueron aclarando la fe: Jesús es una sola persona, el Hijo de Dios, con dos naturalezas, la divina y la humana, sin confusión ni separación.',
   'El número 475 recuerda el tercer concilio de Constantinopla, del año 681, que confesó que Cristo tiene dos voluntades, la divina y la humana, y que su voluntad humana sigue siempre a la divina. Es la fe que Sofronio había defendido medio siglo antes.',
   'El número 478 termina con una frase hermosa: Jesús, durante su vida, su agonía y su pasión nos ha conocido y amado a todos y a cada uno de nosotros, y se ha entregado por cada uno.',
   'Puede parecer teología difícil, pero dice algo muy cercano: Jesús tiene un corazón humano que ama de verdad, y una voluntad humana que dijo sí al Padre.',
   'El texto está gratis en la página del Vaticano. Estos números se leen en veinte minutos.']},
  'en': {'title': 'The Son of God became man, in the Catechism', 'paras': [
   'The Catechism of the Catholic Church devotes numbers 456 to 483 to explaining what it means that the Son of God became man. It is the part that best helps us understand what Saint Sophronius fought for.',
   'It begins by asking why the Word became flesh: to save us, so that we might know God’s love, to be our model of holiness and to make us sharers in the divine nature.',
   'Then it goes through the first councils, which gradually clarified the faith: Jesus is one person, the Son of God, with two natures, divine and human, without confusion or separation.',
   'Number 475 recalls the Third Council of Constantinople, in 681, which confessed that Christ has two wills, divine and human, and that his human will always follows the divine. It is the faith Sophronius had defended half a century earlier.',
   'Number 478 ends with a beautiful sentence: Jesus, during his life, his agony and his Passion, has known and loved each and all of us, and has given himself up for each one.',
   'It may seem difficult theology, but it says something very close to us: Jesus has a human heart that truly loves, and a human will that said yes to the Father.',
   'The text is free on the Vatican website, in Spanish. These numbers can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
