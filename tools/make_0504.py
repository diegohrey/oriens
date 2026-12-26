import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 4 de mayo de 2027: martes de la VI semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-04'}
VN = {'label': 'Vatican News · Santos del 4 de mayo: Santa Antonina, mártir de Nicea', 'url': 'https://www.vaticannews.va/es/santos/05/04.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 1803-1845: las virtudes (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s1c1a7_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 1804-1811: the human virtues (vatican.va)', 'url': 'https://www.vatican.va/archive/ENG0015/__P65.HTM'}

AM = ('Señor Jesús, / hoy Pablo y Silas estaban en la cárcel de Filipos, / con los pies sujetos en el cepo. / A medianoche oraban / y cantaban himnos a Dios, / y los presos los escuchaban. // '
      'De pronto tembló la tierra, / se abrieron las puertas, / y el carcelero, temblando, les preguntó: / ¿qué tengo que hacer para salvarme? / Y ellos le dijeron: / cree en el Señor Jesús, / y te salvarás tú y tu casa. // '
      'Señor, / tú nos dices hoy: / os conviene que yo me vaya, / porque si no me voy, / no vendrá a vosotros el Defensor. // '
      'Que en mis noches más oscuras / también yo sepa cantarte. / Envíame tu Espíritu, / y dame tu fortaleza, / como a los mártires. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / tu derecha me salva, Señor. // '
      'Hoy recordamos a Santa Antonina, / una cristiana de Nicea / que pasó dos años en la cárcel / en tiempos del emperador Diocleciano / y no dejó de confesar a Cristo. // '
      'Esta noche, / antes de dormir, / reza por los cristianos que hoy sufren por su fe / y por los que están presos, / para que no les falte la esperanza. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today Paul and Silas were in the prison at Philippi, their feet secured to a stake. About midnight they were praying and singing hymns to God, and the prisoners were listening. Suddenly there was an earthquake, the doors flew open, and the jailer, trembling, asked them: what must I do to be saved? '
         'And they said: believe in the Lord Jesus and you and your household will be saved. Lord, you tell us today: it is better for you that I go, for if I do not go, the Advocate will not come to you. In my darkest nights may I also sing to you. Send me your Spirit, and give me your strength, as you gave it to the martyrs. Amen.')

D = {'date': '2027-05-04', 'slug': 'santa-antonina', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Antonina, mártir', 'title': 'La mártir de Nicea', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la VI semana de Pascua · Hch 16,22-34; Sal 137; Jn 16,5-11',
  'virtue': 'Fortaleza',
  'gesture': 'Hoy reza por los cristianos que sufren por su fe.',
  'life': ['Santa Antonina fue una cristiana de los primeros siglos, probablemente de Nicea, en Bitinia, en la actual Turquía. Es la ciudad donde años después se reuniría el gran concilio que nos dio el Credo.',
           'Vivió en tiempos de la persecución del emperador Diocleciano, a comienzos del siglo IV, la más dura que sufrieron los cristianos del Imperio romano.',
           'Según el Martirologio, pasó dos años en la cárcel. Soportó con firmeza los tormentos y no renegó de Cristo. Al final dio la vida por su fe en su propia ciudad.',
           'Sabemos muy poco de ella, pero la Iglesia ha guardado su nombre durante diecisiete siglos. Su memoria nos recuerda a los cristianos que hoy son perseguidos y a todos los que sufren en la cárcel.'],
  'facts': ['Santa Antonina era probablemente de Nicea, en Bitinia.', 'Vivió en la persecución de Diocleciano.', 'Según el Martirologio, pasó dos años en la cárcel.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: las virtudes', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'La fortaleza es la virtud moral que asegura en las dificultades la firmeza y la constancia en la búsqueda del bien.', 'cite': 'Catecismo de la Iglesia Católica, 1808', 'note': 'El artículo del Catecismo sobre las virtudes, para el día de una mártir que vivió la fortaleza.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Antonina es el femenino de Antonino, de la familia romana Antonia.'},
 'en': {'name': 'Saint Antonina, Martyr', 'title': 'The martyr of Nicaea', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Sixth Week of Easter · Acts 16:22-34; Ps 138; Jn 16:5-11',
  'virtue': 'Fortitude',
  'gesture': 'Today pray for Christians who suffer for their faith.',
  'life': ['Saint Antonina was a Christian of the early centuries, probably from Nicaea in Bithynia, in present-day Turkey. It is the city where, years later, the great council would meet that gave us the Creed.',
           'She lived in the time of the persecution of the emperor Diocletian, at the beginning of the fourth century, the harshest the Christians of the Roman Empire endured.',
           'According to the Martyrology, she spent two years in prison. She bore the torments firmly and did not deny Christ. In the end she gave her life for her faith in her own city.',
           'We know very little of her, but the Church has kept her name for seventeen centuries. Her memory reminds us of the Christians who are persecuted today and of all who suffer in prison.'],
  'facts': ['Saint Antonina was probably from Nicaea, in Bithynia.', 'She lived in the persecution of Diocletian.', 'According to the Martyrology, she spent two years in prison.'],
  'book': {'title': 'Catechism of the Catholic Church: the virtues', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s article on the virtues, for the day of a martyr who lived fortitude.'},
  'sources': [CCEN],
  'nameNote': 'Antonina is the feminine of Antoninus, from the Roman family Antonia.'},
 'short': {
  'it': ('Santa Antonina, martire', 'La martire di Nicea', 'Oggi prega per i cristiani che soffrono per la fede.', 'Signore, dammi la tua fortezza. Amen.', 'Passò due anni in carcere.', 'Fortezza'),
  'pt': ('Santa Antonina, mártir', 'A mártir de Niceia', 'Hoje reza pelos cristãos que sofrem pela fé.', 'Senhor, dá-me a tua fortaleza. Amém.', 'Passou dois anos na prisão.', 'Fortaleza'),
  'fr': ('Sainte Antonine, martyre', 'La martyre de Nicée', 'Aujourd’hui, prie pour les chrétiens qui souffrent pour leur foi.', 'Seigneur, donne-moi ta force. Amen.', 'Elle passa deux ans en prison.', 'Force'),
  'de': ('Heilige Antonina, Märtyrin', 'Die Märtyrin von Nizäa', 'Bete heute für die Christen, die für ihren Glauben leiden.', 'Herr, gib mir deine Stärke. Amen.', 'Sie war zwei Jahre im Gefängnis.', 'Tapferkeit'),
  'la': ('Sancta Antonina, martyr', 'Martyr Nicaena', 'Hodie pro christianis persecutis ora.', 'Domine, da mihi fortitudinem. Amen.', 'Biennium in carcere.', 'Fortitudo')},
 'bookShort': ('Catechismus: de virtutibus', 'Catechismus Catholicae Ecclesiae'),
 'names': {'la': 'Antonina', 'es': 'Antonina', 'it': 'Antonina', 'pt': 'Antonina', 'fr': 'Antonine', 'en': 'Antonina', 'de': 'Antonina', 'pl': 'Antonina', 'tl': 'Antonina', 'sw': 'Antonina'},
 'feast': k('4 de mayo', 'May 4', '4 maggio', '4 de maio', '4 mai', '4. Mai', 'IV Nonas Maias'),
 'places': [
  {'lat': 40.4292, 'lon': 29.7211, 'year': '304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nicea (İznik)', 'Su ciudad.'), ('en', 'Nicaea (İznik)', 'Her city.'), ('it', 'Nicea (İznik)', 'La sua città.'), ('pt', 'Niceia (İznik)', 'Sua cidade.'), ('fr', 'Nicée (İznik)', 'Sa ville.'), ('de', 'Nizäa (İznik)', 'Ihre Stadt.'), ('la', 'Nicaea', 'Patria.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Antonina', 'lead': '«Iesu, corona virginum», el himno de las santas vírgenes; «Deus tuorum militum», el himno de los mártires, y «Laudate Dominum», de Taizé, porque Pablo y Silas cantaban a Dios en la cárcel.'},
                'en': {'title': 'Music for Saint Antonina', 'lead': '“Iesu, corona virginum,” the hymn of holy virgins; “Deus tuorum militum,” the hymn of martyrs; and Taizé’s “Laudate Dominum,” because Paul and Silas sang to God in prison.'}},
 'hymns': [
  {'title': 'Iesu, corona virginum', 'lang': 'la', 'sub': k('Himno de las santas vírgenes', 'Hymn of holy virgins', 'Inno delle vergini', 'Hino das virgens', 'Hymne des vierges', 'Hymnus der Jungfrauen', 'Hymnus'),
   'note': k('«Jesús, corona de las vírgenes»: un himno antiguo, atribuido a San Ambrosio.', '“Jesus, crown of virgins”: an ancient hymn attributed to Saint Ambrose.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=7st3Qthm3HI')]},
  {'title': 'Deus tuorum militum', 'lang': 'la', 'sub': k('Himno de los mártires', 'Hymn of martyrs', 'Inno dei martiri', 'Hino dos mártires', 'Hymne des martyrs', 'Märtyrerhymnus', 'Hymnus'),
   'note': k('«Oh Dios, corona de tus soldados»: el himno de los que dieron testimonio de Cristo.', '“O God, crown of your soldiers”: the hymn of those who bore witness to Christ.', '', '', '', '', ''),
   'listen': [listen('Quodlibet', 'chant', 'https://www.youtube.com/watch?v=YaKOJmpIGaw')]},
  {'title': 'Laudate Dominum · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Cantus'),
   'note': k('«Alabad al Señor, pueblos todos»: como Pablo y Silas, que cantaban en la cárcel a medianoche.', '“Praise the Lord, all peoples”: like Paul and Silas, singing in prison at midnight.', '', '', '', '', ''),
   'listen': [listen('OneWingedSeraphim', 'choir', 'https://www.youtube.com/watch?v=mwRMT2_pi9c')]}],
 'playlistLabel': k('Santa Antonina: escucha las tres piezas seguidas', 'Saint Antonina: play all three pieces', 'Santa Antonina: ascolta tutti i brani', 'Santa Antonina: ouve todas as peças', 'Sainte Antonine : écoute les trois pièces', 'Hl. Antonina: alle Stücke anhören', 'S. Antonina: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: las virtudes', 'paras': [
   'El Catecismo dedica los números 1803 a 1845 a las virtudes: las disposiciones firmes del corazón que nos ayudan a hacer el bien con facilidad y con alegría.',
   'Distingue las virtudes humanas, que se adquieren con el esfuerzo y la gracia, de las virtudes teologales, la fe, la esperanza y la caridad, que vienen directamente de Dios.',
   'Entre las virtudes humanas hay cuatro principales, llamadas cardinales: la prudencia, la justicia, la fortaleza y la templanza.',
   'El número 1808 define la fortaleza como la virtud moral que asegura en las dificultades la firmeza y la constancia en la búsqueda del bien.',
   'Explica que la fortaleza ayuda a resistir las tentaciones, a vencer los obstáculos y el miedo, y a soportar las pruebas y las persecuciones. Puede llevar incluso a dar la vida por una causa justa, como hicieron los mártires.',
   'Cita las palabras de Jesús: en el mundo tendréis tribulación, pero ¡ánimo!, yo he vencido al mundo. La fortaleza no es dureza: es confianza en el Señor que nos sostiene.',
   'El texto está gratis en la página del Vaticano. Esta parte se lee en veinte minutos.']},
  'en': {'title': 'Catechism of the Catholic Church: the virtues', 'paras': [
   'The Catechism devotes numbers 1803 to 1845 to the virtues: firm dispositions of the heart that help us do good easily and joyfully.',
   'It distinguishes the human virtues, acquired by effort and grace, from the theological virtues, faith, hope and charity, which come directly from God.',
   'Among the human virtues there are four principal ones, called cardinal: prudence, justice, fortitude and temperance.',
   'Number 1808 defines fortitude as the moral virtue that ensures firmness in difficulties and constancy in the pursuit of the good.',
   'It explains that fortitude helps us resist temptations, overcome obstacles and fear, and endure trials and persecutions. It can even lead us to give our lives for a just cause, as the martyrs did.',
   'It quotes Jesus’ words: in the world you will have trouble, but take courage, I have conquered the world. Fortitude is not hardness: it is trust in the Lord who sustains us.',
   'The text is free on the Vatican website. This part takes twenty minutes to read.']}}}

if __name__ == '__main__':
    build(D)
