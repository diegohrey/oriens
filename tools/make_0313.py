import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 13 de marzo de 2027: sábado de la IV semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-13'}
VN = {'label': 'Vatican News · Santos del 13 de marzo: San Leandro de Sevilla', 'url': 'https://www.vaticannews.va/es/santos/03/13.html'}
CE = {'label': 'Catholic Encyclopedia · St. Leander of Seville (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/09102a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Leander of Seville (New Advent)', 'url': CE['url']}
LF = {'label': 'Francisco · Lumen fidei, encíclica sobre la fe, 29 de junio de 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20130629_enciclica-lumen-fidei.html'}
LFEN = {'label': 'Francis · Lumen fidei, encyclical on faith, June 29, 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/encyclicals/documents/papa-francesco_20130629_enciclica-lumen-fidei.html'}

AM = ('San Leandro de Sevilla, / hermano de Isidoro, Fulgencio y Florentina, / una familia entera de santos, / fuiste monje y luego obispo de Sevilla. // '
      'Ayudaste al príncipe Hermenegildo a abrazar la fe católica, / sufriste el destierro, / y en Constantinopla / te hiciste amigo de San Gregorio Magno. // '
      'Con paciencia acompañaste al rey Recaredo, / y en el tercer concilio de Toledo / toda la España visigoda / profesó la misma fe de la Iglesia. / Tú predicaste aquel día / la homilía de la alegría, / por un pueblo que volvía a la unidad. // '
      'Hoy los guardias del templo dicen de Jesús: / nadie ha hablado nunca como este hombre. // '
      'Señor, / danos la paciencia de Leandro / para acompañar a los que buscan la fe. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / Señor, Dios mío, / a ti me acojo. / Dios es un escudo para mí, / él salva a los rectos de corazón. // '
      'Esta noche, / antes de dormir, / reza por tus hermanos, / por los de sangre y por los de fe, / y da gracias a Dios / por quienes te enseñaron a creer. // '
      'San Leandro, / ruega por la unidad de los cristianos. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Leander of Seville, brother of Isidore, Fulgentius and Florentina, a whole family of saints, you were a monk and then bishop of Seville. You helped Prince Hermenegild embrace the Catholic faith, suffered exile, and in Constantinople became a friend of Saint Gregory the Great. '
         'Patiently you accompanied King Recared, and at the Third Council of Toledo all of Visigothic Spain professed the same faith of the Church. That day you preached the homily of joy, for a people returning to unity. Today the temple guards say of Jesus: no one has ever spoken like this man. Lord, give us Leander’s patience to accompany those who seek the faith. Amen.')

D = {'date': '2027-03-13', 'slug': 'san-leandro-de-sevilla', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Leandro de Sevilla', 'title': 'Obispo de Sevilla', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la IV semana de Cuaresma · Martirologio: San Leandro, obispo de Sevilla · Jer 11,18-20; Sal 7; Jn 7,40-53',
  'virtue': 'La paciencia que une',
  'gesture': 'Hoy da gracias a alguien que te enseñó la fe.',
  'life': ['Leandro nació hacia el año 534, en Cartagena según la tradición recogida por Vatican News. Era hijo de Severiano y hermano mayor de Isidoro, Fulgencio y Florentina: los cuatro son venerados como santos. Fue primero monje, y en 579 fue elegido obispo de Sevilla.',
           'En aquella época los reyes visigodos de Hispania seguían el arrianismo, que negaba que el Hijo fuera Dios igual que el Padre. Leandro, junto con la princesa Ingunda, ayudó al príncipe Hermenegildo a abrazar la fe católica, y por eso el rey Leovigildo lo desterró.',
           'Durante el destierro estuvo en Constantinopla, donde conoció a Gregorio, entonces legado del Papa, y los dos se hicieron grandes amigos. Gregorio, ya papa, le dedicó su gran comentario al libro de Job. De vuelta en Hispania, Leandro acompañó durante años al nuevo rey, Recaredo, en su camino hacia la fe católica.',
           'En el tercer concilio de Toledo, en 589, el reino visigodo dejó el arrianismo, y Leandro predicó la homilía de clausura sobre el triunfo de la Iglesia. Escribió también una regla para las monjas, dedicada a su hermana Florentina. Partió al cielo en Sevilla un 13 de marzo, hacia el año 600.'],
  'facts': ['Sus hermanos Isidoro, Fulgencio y Florentina también son santos.', 'Fue amigo de San Gregorio Magno.', 'Predicó en el tercer concilio de Toledo, en 589.'],
  'book': {'title': 'Lumen fidei', 'author': 'Francisco, 2013', 'quote': 'La luz de la fe: la tradición de la Iglesia ha indicado con esta expresión el gran don traído por Jesucristo…', 'cite': 'Lumen fidei, 1', 'note': 'La encíclica sobre la fe que empezó Benedicto XVI y terminó Francisco, sobre la luz que Leandro quiso para su pueblo.'},
  'sources': [EV, VN, CE, LF],
  'nameNote': '«Leandro» viene del griego y suele explicarse como «hombre león», es decir, valiente.'},
 'en': {'name': 'Saint Leander of Seville', 'title': 'Bishop of Seville', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Fourth Week of Lent · Roman Martyrology: Saint Leander, bishop of Seville · Jer 11:18-20; Ps 7; Jn 7:40-53',
  'virtue': 'The patience that unites',
  'gesture': 'Today thank someone who taught you the faith.',
  'life': ['Leander was born around 534, in Cartagena according to the tradition Vatican News follows. He was the son of Severian and the elder brother of Isidore, Fulgentius and Florentina: all four are venerated as saints. He was first a monk, and in 579 he was elected bishop of Seville.',
           'At that time the Visigothic kings of Hispania followed Arianism, which denied that the Son is God equal to the Father. Leander, together with Princess Ingund, helped Prince Hermenegild embrace the Catholic faith, and for this King Leovigild sent him into exile.',
           'During his exile he was in Constantinople, where he met Gregory, then the Pope’s legate, and the two became great friends. Gregory, once pope, dedicated to him his great commentary on the Book of Job. Back in Hispania, Leander accompanied for years the new king, Recared, on his way to the Catholic faith.',
           'At the Third Council of Toledo, in 589, the Visigothic kingdom left Arianism, and Leander preached the closing homily on the triumph of the Church. He also wrote a rule for nuns, dedicated to his sister Florentina. He went to heaven in Seville on a March 13, around the year 600.'],
  'facts': ['His siblings Isidore, Fulgentius and Florentina are also saints.', 'He was a friend of Saint Gregory the Great.', 'He preached at the Third Council of Toledo, in 589.'],
  'book': {'title': 'Lumen fidei', 'author': 'Francis, 2013', 'quote': '', 'cite': '', 'note': 'The encyclical on faith begun by Benedict XVI and completed by Francis, on the light Leander wanted for his people.'},
  'sources': [CEEN, LFEN],
  'nameNote': '“Leander” comes from Greek and is usually explained as “lion-man,” that is, brave.'},
 'short': {
  'it': ('San Leandro di Siviglia', 'Vescovo di Siviglia', 'Oggi ringrazia chi ti ha insegnato la fede.', 'San Leandro, prega per l’unità dei cristiani. Amen.', 'Guidò i Visigoti alla fede cattolica.', 'La pazienza che unisce'),
  'pt': ('São Leandro de Sevilha', 'Bispo de Sevilha', 'Hoje agradece a quem te ensinou a fé.', 'São Leandro, rogai pela unidade dos cristãos. Amém.', 'Levou os visigodos à fé católica.', 'A paciência que une'),
  'fr': ('Saint Léandre de Séville', 'Évêque de Séville', 'Aujourd’hui, remercie qui t’a transmis la foi.', 'Saint Léandre, prie pour l’unité des chrétiens. Amen.', 'Il conduisit les Wisigoths à la foi catholique.', 'La patience qui unit'),
  'de': ('Heiliger Leander von Sevilla', 'Bischof von Sevilla', 'Danke heute jemandem, der dir den Glauben gezeigt hat.', 'Heiliger Leander, bitte für die Einheit der Christen. Amen.', 'Er führte die Westgoten zum katholischen Glauben.', 'Geduld, die eint'),
  'la': ('Sanctus Leander Hispalensis', 'Episcopus Hispalensis', 'Hodie gratias age ei qui te fidem docuit.', 'Sancte Leander, ora pro unitate. Amen.', 'Visigothos ad fidem catholicam duxit.', 'Patientia quae unit')},
 'bookShort': ('Lumen fidei', 'Franciscus'),
 'names': {'la': 'Leander', 'es': 'Leandro', 'it': 'Leandro', 'pt': 'Leandro', 'fr': 'Léandre', 'en': 'Leander', 'de': 'Leander', 'pl': 'Leander', 'tl': 'Leandro', 'sw': 'Leandro'},
 'feast': k('13 de marzo', 'March 13', '13 marzo', '13 de março', '13 mars', '13. März', 'III Idus Martias'),
 'places': [
  {'lat': 37.3891, 'lon': -5.9845, 'year': '579', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sevilla', 'Fue su obispo.'), ('en', 'Seville', 'He was its bishop.'), ('it', 'Siviglia', 'Vescovo.'), ('pt', 'Sevilha', 'Bispo.'), ('fr', 'Séville', 'Évêque.'), ('de', 'Sevilla', 'Bischof.'), ('la', 'Hispalis', 'Episcopus.')]}},
  {'lat': 39.8628, 'lon': -4.0273, 'year': '589', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Toledo', 'El tercer concilio de Toledo.'), ('en', 'Toledo', 'The Third Council of Toledo.'), ('it', 'Toledo', 'III Concilio di Toledo.'), ('pt', 'Toledo', 'III Concílio de Toledo.'), ('fr', 'Tolède', 'IIIe concile de Tolède.'), ('de', 'Toledo', 'Drittes Konzil von Toledo.'), ('la', 'Toletum', 'Concilium Toletanum III.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Leandro', 'lead': 'Un canto de la antigua liturgia hispana, la que Leandro e Isidoro rezaban en Sevilla, el Credo, que el tercer concilio de Toledo mandó cantar en la misa, y el «Agnus Dei», por el cordero manso de la primera lectura de hoy.'},
                'en': {'title': 'Music for Saint Leander', 'lead': 'A chant of the ancient Hispanic liturgy, the one Leander and Isidore prayed in Seville, the Creed, which the Third Council of Toledo ordered to be sung at Mass, and the “Agnus Dei,” for the gentle lamb of today’s first reading.'}},
 'hymns': [
  {'title': 'Gratias Dei Patris', 'lang': 'la', 'sub': k('Canto mozárabe, liturgia hispana', 'Mozarabic chant, Hispanic liturgy', 'Canto mozarabico', 'Canto moçárabe', 'Chant mozarabe', 'Mozarabischer Gesang', 'Cantus Mozarabicus'),
   'note': k('Un canto de la liturgia hispana antigua, la de los visigodos católicos de Leandro e Isidoro.', 'A chant of the ancient Hispanic liturgy, that of the Catholic Visigoths of Leander and Isidore.', '', '', '', '', ''),
   'listen': [listen('Canto mozárabe', 'chant', 'https://www.youtube.com/watch?v=1L1rMHXvrpE')]},
  {'title': 'Credo III', 'lang': 'la', 'sub': k('Credo gregoriano', 'Gregorian Creed', 'Credo gregoriano', 'Credo gregoriano', 'Credo grégorien', 'Gregorianisches Credo', 'Credo'),
   'note': k('«Creo en un solo Dios»: la fe de Nicea, que la España visigoda profesó en Toledo en 589.', '“I believe in one God”: the faith of Nicaea, which Visigothic Spain professed at Toledo in 589.', '', '', '', '', ''),
   'listen': [listen('Schola Cantorum Sancti Blasii', 'chant', 'https://www.youtube.com/watch?v=Sz85AGGUfm8')]},
  {'title': 'Agnus Dei · Missa de Angelis', 'lang': 'la', 'sub': k('Canto gregoriano de la misa', 'Gregorian chant of the Mass', 'Canto gregoriano', 'Canto gregoriano', 'Chant grégorien', 'Gregorianischer Gesang', 'Cantus Gregorianus'),
   'note': k('«Cordero de Dios»: Jeremías se compara hoy con un cordero manso llevado al matadero, figura de Jesús.', '“Lamb of God”: today Jeremiah compares himself to a gentle lamb led to the slaughter, a figure of Jesus.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=Gv77Jtes9nY')]}],
 'playlistLabel': k('San Leandro: escucha las tres piezas seguidas', 'Saint Leander: play all three pieces', 'San Leandro: ascolta tutti i brani', 'São Leandro: ouve todas as peças', 'Saint Léandre : écoute les trois pièces', 'Heiliger Leander: alle Stücke anhören', 'Sanctus Leander: omnia audi'),
 'bookDeep': {'links': [LF | {'lang': 'es'}, LFEN | {'lang': 'en'}],
  'es': {'title': 'Lumen fidei', 'paras': [
   'El 29 de junio de 2013 el papa Francisco publicó Lumen fidei, su primera encíclica. Él mismo cuenta que Benedicto XVI había escrito ya casi un primer borrador, y que él lo asumió y añadió sus propias aportaciones.',
   'Empieza hablando de la fe como una luz: la tradición de la Iglesia ha llamado así al gran don traído por Jesucristo, que dice de sí mismo: yo he venido al mundo como luz.',
   'El primer capítulo, «Hemos creído en el amor», recorre la fe de Abraham, de Israel y de los discípulos. El segundo, «Si no creéis, no comprenderéis», muestra que la fe y la verdad van juntas.',
   'El tercero, «Transmito lo que he recibido», habla de cómo la fe pasa de una generación a otra en la Iglesia, por los sacramentos, el Credo, el Padre nuestro y los mandamientos.',
   'El cuarto, «Dios prepara una ciudad para ellos», muestra cómo la fe ilumina la familia, la sociedad y también el sufrimiento.',
   'San Leandro dedicó su vida a transmitir esa luz: a un príncipe, a un rey y a todo un pueblo, con la paciencia de quien sabe que la fe no se impone.',
   'El texto está gratis en la página del Vaticano. El tercer capítulo se lee en veinte minutos.']},
  'en': {'title': 'Lumen fidei', 'paras': [
   'On June 29, 2013, Pope Francis published Lumen fidei, his first encyclical. He himself tells that Benedict XVI had already almost completed a first draft, and that he took it up and added his own contributions.',
   'It begins by speaking of faith as a light: the Church’s tradition has given this name to the great gift brought by Jesus Christ, who says of himself: I have come into the world as light.',
   'The first chapter, “We have believed in love,” goes through the faith of Abraham, of Israel and of the disciples. The second, “Unless you believe, you will not understand,” shows that faith and truth go together.',
   'The third, “I delivered to you what I also received,” speaks of how faith passes from one generation to the next in the Church, through the sacraments, the Creed, the Our Father and the commandments.',
   'The fourth, “God prepares a city for them,” shows how faith illumines the family, society and also suffering.',
   'Saint Leander devoted his life to handing on that light: to a prince, to a king and to a whole people, with the patience of one who knows faith cannot be imposed.',
   'The text is free on the Vatican website, in English and Spanish. The third chapter can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
