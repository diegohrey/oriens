import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 13 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-13'}
CAL = {'label': 'GCatholic · Calendario litúrgico de Colombia 2027', 'url': 'https://gcatholic.org/calendar/2027/CO-es'}
B16 = {'label': 'Benedicto XVI · Catequesis sobre San Hilario de Poitiers, 10 de octubre de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20071010.html'}
B16EN = {'label': 'Benedict XVI · General Audience on Saint Hilary of Poitiers, October 10, 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20071010.html'}
TRI = {'label': 'Hilary of Poitiers · On the Trinity (New Advent)', 'url': 'https://www.newadvent.org/fathers/3302.htm'}

AM = ('San Hilario, / tú buscaste la verdad durante años, / hasta encontrar al Dios vivo / que se hizo hombre por nosotros. // '
      'Fuiste obispo de tu ciudad / y defendiste la fe en la Santísima Trinidad, / aunque eso te costó el destierro / lejos de tu casa y de tu gente. // '
      'Y en el destierro no te quejaste: / escribiste, / rezaste / y seguiste sirviendo a la Iglesia. // '
      'Ruega por los que buscan a Dios / y todavía no lo encuentran. / Que encuentren en nosotros / un testimonio alegre. // '
      'Danos firmeza en la fe / y bondad con los que piensan distinto. / Que nunca usemos la verdad para herir, / sino para sanar. // '
      'Gloria al Padre, / al Hijo / y al Espíritu Santo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Hilario escribió / que Dios solo sabe ser amor / y solo sabe ser Padre. // '
      'Esta noche descansa en ese amor. / No tienes que ganártelo: / ya te lo da. // '
      'Antes de dormir, / reza despacio el Gloria / y piensa en cada palabra: / el Padre que te creó, / el Hijo que te salvó, / el Espíritu que vive en ti. // '
      'San Hilario, / ruega por nosotros / y por todos los que buscan la verdad. // Amén.')
PR_EN = ('Saint Hilary, you sought the truth for years, until you found the living God who became man for us. You were bishop of your city and defended the faith in the Holy Trinity, even though it cost you exile. '
         'And in exile you did not complain: you wrote, you prayed and you went on serving the Church. Pray for those who seek God and have not yet found him. May they find in us a joyful witness. '
         'Give us firmness in faith and kindness toward those who think differently. May we never use the truth to wound, but to heal. Glory to the Father, and to the Son, and to the Holy Spirit. Amen.')

D = {'date': '2027-01-13', 'slug': 'san-hilario-de-poitiers', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Hilario de Poitiers', 'title': 'Obispo y doctor de la Iglesia', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria libre de San Hilario, obispo y doctor de la Iglesia · miércoles de la I semana del tiempo ordinario',
  'virtue': 'La firmeza en la fe',
  'gesture': 'Hoy reza despacio el Gloria y el Credo, pensando en cada palabra.',
  'life': ['Hilario nació hacia el año 310 en Poitiers, en la Galia, hoy Francia. No creció en un ambiente cristiano: buscó durante años el sentido de la vida, hasta que, leyendo la Biblia, encontró al Dios creador que se hizo hombre. Fue bautizado hacia el año 345.',
           'Hacia los años 353 a 354 fue elegido obispo de su ciudad. En ese tiempo, muchos seguían a Arrio, que negaba que Jesús fuera Dios igual al Padre. Hilario defendió con valentía la fe del Concilio de Nicea.',
           'En el año 356 el emperador lo desterró a Frigia, en la actual Turquía. Allí escribió su obra principal, «Sobre la Trinidad», y conoció la teología de Oriente. Volvió a Poitiers hacia el año 360 y trabajó por la unidad de la Iglesia con paciencia y bondad.',
           'Partió en el año 367. San Jerónimo le atribuye un libro de himnos: fue el primer gran autor de himnos cristianos en latín. El beato Pío IX lo proclamó doctor de la Iglesia en 1851. San Martín de Tours fue su discípulo.'],
  'facts': ['Hilario fue bautizado ya adulto, hacia el año 345, después de una larga búsqueda de la verdad, según Benedicto XVI.', 'Escribió su obra «Sobre la Trinidad» durante su destierro en Frigia, desde el año 356.', 'El beato Pío IX lo proclamó doctor de la Iglesia en 1851.'],
  'book': {'title': 'Sobre la Trinidad', 'author': 'San Hilario de Poitiers, hacia 356-360', 'quote': 'Dios sólo sabe ser amor, y sólo sabe ser Padre.', 'cite': 'citado por Benedicto XVI, 10 de octubre de 2007', 'note': 'La gran obra que Hilario escribió en el destierro para defender que el Hijo es Dios igual al Padre. Termina con una oración hermosa para conservar la fe del bautismo.'},
  'sources': [B16, CAL, {'label': 'R. E. Messenger · The Medieval Latin Hymn (Project Gutenberg)', 'url': 'https://www.gutenberg.org/ebooks/54150'}],
  'nameNote': '«Hilario» viene del latín hilaris, «alegre».'},
 'en': {'name': 'Saint Hilary of Poitiers', 'title': 'Bishop and Doctor of the Church', 'prayer': PR_EN,
  'liturgy': 'Optional memorial of Saint Hilary, bishop and Doctor of the Church · Wednesday of the First Week in Ordinary Time',
  'virtue': 'Steadfast faith',
  'gesture': 'Today pray the Glory Be and the Creed slowly, thinking about each word.',
  'life': ['Hilary was born around 310 in Poitiers, in Gaul, today France. He did not grow up in a Christian setting: for years he sought the meaning of life, until, reading the Bible, he found the Creator God who became man. He was baptized around 345.',
           'Around 353 to 354 he was elected bishop of his city. At that time many followed Arius, who denied that Jesus was God equal to the Father. Hilary bravely defended the faith of the Council of Nicaea.',
           'In 356 the emperor exiled him to Phrygia, in present-day Turkey. There he wrote his main work, On the Trinity, and came to know Eastern theology. He returned to Poitiers around 360 and worked for the unity of the Church with patience and kindness.',
           'He went home to God in 367. Saint Jerome credits him with a book of hymns: he was the first prominent writer of Christian hymns in Latin. Blessed Pius IX proclaimed him a Doctor of the Church in 1851. Saint Martin of Tours was his disciple.'],
  'facts': ['Hilary was baptized as an adult, around 345, after a long search for truth, according to Benedict XVI.', 'He wrote On the Trinity during his exile in Phrygia, from 356.', 'Blessed Pius IX proclaimed him a Doctor of the Church in 1851.'],
  'book': {'title': 'On the Trinity', 'author': 'Saint Hilary of Poitiers, around 356-360', 'quote': 'God knows not how to be anything other than love, he knows not how to be anyone other than the Father.', 'cite': 'On the Trinity 9, 61, quoted by Benedict XVI', 'note': 'The great work Hilary wrote in exile to defend that the Son is God equal to the Father. It ends with a beautiful prayer to keep the faith of baptism.'},
  'sources': [B16EN, TRI],
  'nameNote': '“Hilary” comes from the Latin hilaris, “cheerful.”'},
 'short': {
  'it': ('Sant’Ilario di Poitiers', 'Vescovo e dottore della Chiesa', 'Oggi prega lentamente il Gloria e il Credo.', 'Sant’Ilario, donaci fermezza nella fede e bontà verso chi pensa diversamente. Amen.', 'In esilio scrisse «La Trinità»; Pio IX lo proclamò dottore della Chiesa.', 'La fermezza nella fede'),
  'pt': ('Santo Hilário de Poitiers', 'Bispo e doutor da Igreja', 'Hoje reza devagar o Glória e o Credo.', 'Santo Hilário, dá-nos firmeza na fé e bondade com quem pensa diferente. Amém.', 'No exílio escreveu «A Trindade»; Pio IX proclamou-o doutor da Igreja.', 'A firmeza na fé'),
  'fr': ('Saint Hilaire de Poitiers', 'Évêque et docteur de l’Église', 'Aujourd’hui, prie lentement le Gloire au Père et le Credo.', 'Saint Hilaire, donne-nous la fermeté dans la foi et la bonté envers ceux qui pensent autrement. Amen.', 'En exil, il écrivit « La Trinité » ; Pie IX le proclama docteur de l’Église.', 'La fermeté dans la foi'),
  'de': ('Heiliger Hilarius von Poitiers', 'Bischof und Kirchenlehrer', 'Bete heute langsam das Ehre sei dem Vater und das Credo.', 'Heiliger Hilarius, schenk uns Festigkeit im Glauben und Güte gegenüber Andersdenkenden. Amen.', 'Im Exil schrieb er „Über die Dreifaltigkeit“; Pius IX. erhob ihn zum Kirchenlehrer.', 'Festigkeit im Glauben'),
  'la': ('Sanctus Hilarius Pictaviensis', 'Episcopus et Ecclesiae doctor', 'Hodie lente ora Gloria Patri et Credo.', 'Sancte Hilari, da nobis firmitatem in fide. Amen.', 'In exsilio libros De Trinitate scripsit.', 'Firmitas in fide')},
 'bookShort': ('De Trinitate', 'S. Hilarius Pictaviensis'),
 'names': {'la': 'Hilarius', 'es': 'Hilario', 'it': 'Ilario', 'pt': 'Hilário', 'fr': 'Hilaire', 'en': 'Hilary', 'de': 'Hilarius', 'pl': 'Hilary', 'tl': 'Hilario', 'sw': 'Hilari'},
 'feast': k('13 de enero', 'January 13', '13 gennaio', '13 de janeiro', '13 janvier', '13. Januar', 'Die XIII Ianuarii'),
 'places': [
  {'lat': 46.5802, 'lon': 0.3404, 'year': '367', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Poitiers', 'Nace, es bautizado, es obispo y parte en 367.'), ('en', 'Poitiers', 'Born, baptized, made bishop and goes home to God in 367.'), ('it', 'Poitiers', 'Nasce ed è vescovo.'), ('pt', 'Poitiers', 'Nasce e é bispo.'), ('fr', 'Poitiers', 'Il naît et devient évêque.'), ('de', 'Poitiers', 'Geboren und Bischof.'), ('la', 'Pictavium', 'Nascitur et episcopus fit.')]}},
  {'lat': 38.7500, 'lon': 30.5500, 'year': '356', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Frigia', 'Desterrado, escribe «Sobre la Trinidad».'), ('en', 'Phrygia', 'In exile, writes On the Trinity.'), ('it', 'Frigia', 'In esilio scrive «La Trinità».'), ('pt', 'Frígia', 'No exílio escreve «A Trindade».'), ('fr', 'Phrygie', 'En exil, il écrit « La Trinité ».'), ('de', 'Phrygien', 'Im Exil schreibt er „Über die Dreifaltigkeit“.'), ('la', 'Phrygia', 'In exsilio De Trinitate scribit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Hilario', 'lead': 'Un himno latino de vísperas como los que Hilario empezó a escribir, el gran himno de Venancio Fortunato, que luego vivió en Poitiers, y el Credo que Hilario defendió.'},
                'en': {'title': 'Music for Saint Hilary', 'lead': 'A Latin vespers hymn like those Hilary began to write, the great hymn of Venantius Fortunatus, who later lived in Poitiers, and the Creed Hilary defended.'}},
 'hymns': [
  {'title': 'Lucis creator optime', 'lang': 'la', 'sub': k('Himno gregoriano de vísperas', 'Gregorian vespers hymn', 'Inno gregoriano dei vespri', 'Hino gregoriano de vésperas', 'Hymne grégorienne des vêpres', 'Gregorianischer Vesperhymnus', 'Hymnus ad Vesperas'),
   'note': k('«Oh Creador de la luz»: un himno latino de la tarde, de la tradición que Hilario inauguró en Occidente.', '“O blest Creator of the light”: a Latin evening hymn, from the tradition Hilary began in the West.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=iK3blebcjPo')]},
  {'title': 'Pange lingua gloriosi proelium certaminis', 'lang': 'la', 'sub': k('Venancio Fortunato, siglo VI', 'Venantius Fortunatus, 6th century', 'Venanzio Fortunato, VI secolo', 'Venâncio Fortunato, século VI', 'Venance Fortunat, VIᵉ siècle', 'Venantius Fortunatus, 6. Jh.', 'Venantius Fortunatus'),
   'note': k('El himno de la cruz de Venancio Fortunato, el poeta que vivió en Poitiers y escribió sobre los milagros de Hilario.', 'The hymn of the cross by Venantius Fortunatus, the poet who lived in Poitiers and wrote about Hilary’s miracles.', '', '', '', '', ''),
   'listen': [listen('Heber Almeida', 'chant', 'https://www.youtube.com/watch?v=_Us5sPg2SOM')]},
  {'title': 'Credo III', 'lang': 'la', 'sub': k('Credo gregoriano', 'Gregorian Creed', 'Credo gregoriano', 'Credo gregoriano', 'Credo grégorien', 'Gregorianisches Credo', 'Symbolum'),
   'note': k('«Dios de Dios, luz de luz»: el Credo de Nicea, la fe en el Hijo igual al Padre que Hilario defendió hasta el destierro.', '“God from God, light from light”: the Nicene Creed, the faith in the Son equal to the Father that Hilary defended even into exile.', '', '', '', '', ''),
   'listen': [listen('Schola Cantorum Sancti Blasii', 'chant', 'https://www.youtube.com/watch?v=Sz85AGGUfm8')]}],
 'playlistLabel': k('San Hilario: escucha las tres piezas seguidas', 'Saint Hilary: play all three pieces', 'Sant’Ilario: ascolta tutti i brani', 'Santo Hilário: ouve todas as peças', 'Saint Hilaire : écoute les trois pièces', 'Heiliger Hilarius: alle Stücke anhören', 'S. Hilarius: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, TRI | {'lang': 'en'}, B16EN | {'lang': 'en'}],
  'es': {'title': 'Sobre la Trinidad, de San Hilario de Poitiers', 'paras': [
   'Sobre la Trinidad es la obra principal de San Hilario. La escribió durante su destierro en Frigia, a partir del año 356, y la completó a lo largo de varios años. Son doce libros.',
   'Hilario escribió en medio de la crisis arriana, cuando muchos obispos, presionados por el emperador, aceptaban fórmulas que negaban que el Hijo fuera Dios igual al Padre. Quiso mostrar con la Escritura que la fe de Nicea era la fe de los apóstoles.',
   'La idea central es que Dios es Padre desde siempre, porque siempre tiene un Hijo, y que en Jesús se nos revela ese amor eterno. Benedicto XVI destacó su frase: Dios solo sabe ser amor, y solo sabe ser Padre.',
   'El primer libro cuenta su propia búsqueda de la verdad hasta encontrar a Dios en la Biblia. Los siguientes explican, paso a paso, quién es el Hijo, y responden a las objeciones de los arrianos. El último termina con una oración para conservar siempre la fe del bautismo.',
   'Siguen sirviendo dos ideas: que buscar la verdad con honestidad lleva a Dios; y que se puede defender la fe con firmeza sin perder la bondad con quien piensa distinto, como hizo Hilario al volver del destierro.',
   'Para un cuarto de hora, lee la catequesis de Benedicto XVI sobre Hilario, que resume su vida y su obra. Si lees inglés, el libro primero está gratis en New Advent.']},
  'en': {'title': 'On the Trinity, by Saint Hilary of Poitiers', 'paras': [
   'On the Trinity is Saint Hilary’s main work. He wrote it during his exile in Phrygia, from 356, and completed it over several years. It has twelve books.',
   'Hilary wrote in the midst of the Arian crisis, when many bishops, pressured by the emperor, accepted formulas denying that the Son was God equal to the Father. He wanted to show from Scripture that the faith of Nicaea was the faith of the apostles.',
   'The central idea is that God is Father from all eternity, because he always has a Son, and that this eternal love is revealed to us in Jesus. Benedict XVI highlighted his words: “God knows not how to be anything other than love.”',
   'The first book tells of his own search for truth until he found God in the Bible. The following books explain step by step who the Son is and answer the Arians’ objections. The last ends with a prayer that he may “ever hold fast that which I professed in the creed of my regeneration.”',
   'Two ideas still help: that seeking the truth honestly leads to God; and that one can defend the faith firmly without losing kindness toward those who think differently, as Hilary did on returning from exile.',
   'For a quarter of an hour, read Benedict XVI’s catechesis on Hilary, which sums up his life and work. Book one is free on New Advent.']}}}

if __name__ == '__main__':
    build(D)
