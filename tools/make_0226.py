import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 26 de febrero de 2027: viernes de la II semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-26'}
BIO = {'label': 'Santa Sede · Biografía de Paula Montal Fornés de San José de Calasanz, canonizada el 25 de noviembre de 2001 (vatican.va)', 'url': 'https://www.vatican.va/news_services/liturgy/documents/ns_lit_doc_20011125_montal-fornes-de-calasanz_sp.html'}
BIOEN = {'label': 'Holy See · Biography of Paula Montal Fornés de San José de Calasanz (vatican.va)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_20011125_montal-fornes-de-calasanz_en.html'}
JP = {'label': 'Juan Pablo II · Homilía de canonización, 25 de noviembre de 2001 (vatican.va, en inglés)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/homilies/2001/documents/hf_jp-ii_hom_20011125_canonization.html'}
GE = {'label': 'Concilio Vaticano II · Gravissimum educationis, declaración sobre la educación cristiana, 28 de octubre de 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651028_gravissimum-educationis_sp.html'}
GEEN = {'label': 'Second Vatican Council · Gravissimum educationis, declaration on Christian education, October 28, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651028_gravissimum-educationis_en.html'}

AM = ('Santa Paula Montal, / hija de una madre viuda de Arenys de Mar, / desde los diez años trabajaste / para ayudar a tu familia. / Allí viste que las niñas / no tenían escuelas ni maestras. // '
      'Le pediste a Dios qué hacer, / y abriste tu primera escuela para niñas. / Siguiendo a San José de Calasanz, / fundaste las Escolapias, / para educar a las niñas / y por medio de ellas a las familias. // '
      'Hoy el Evangelio recuerda: / la piedra que desecharon los constructores / es ahora la piedra angular. // '
      'Señor, / bendice a los maestros y a las maestras, / y a todos los niños que hoy van a la escuela. / Que aprendan a conocerte y a amarte. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'La primera lectura cuenta que José fue vendido por sus hermanos, / pero Dios estaba con él / y lo convirtió en salvación para su pueblo. / Dios saca bien hasta de lo que nos duele. // '
      'Esta noche, / antes de dormir, / reza por un maestro o una maestra que te enseñó a leer, / y por los niños de tu familia. // '
      'Santa Paula Montal, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Paula Montal, daughter of a widowed mother in Arenys de Mar, from the age of ten you worked to help your family. There you saw that girls had no schools and no teachers. You asked God what to do, and opened your first school for girls. '
         'Following Saint Joseph Calasanz, you founded the Escolapias, to educate girls and through them their families. Today the Gospel recalls: the stone the builders rejected has become the cornerstone. '
         'Lord, bless teachers, and all the children going to school today. May they learn to know you and love you. Amen.')

D = {'date': '2027-02-26', 'slug': 'santa-paula-montal', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Paula Montal', 'title': 'Fundadora de las Escolapias', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la II semana de Cuaresma · Martirologio: Santa Paula Montal Fornés de San José de Calasanz, virgen · Gn 37,3-4.12-13.17-28; Sal 105; Mt 21,33-43.45-46',
  'virtue': 'La educación como obra de amor',
  'gesture': 'Hoy ayuda a un niño o a una niña con sus tareas.',
  'life': ['Paula Montal Fornés nació el 11 de octubre de 1799 en Arenys de Mar, cerca de Barcelona. Era la mayor de cinco hermanos y su madre quedó viuda. Desde los diez años trabajó para sostener a la familia, y así descubrió las pocas oportunidades de estudio que tenían las niñas y las mujeres.',
           'En 1829, con su amiga Inés Busquets, abrió en Figueres su primera escuela para niñas, con un programa más amplio que el que la ley pedía para los niños. Más tarde se sintió llamada a vivir el carisma de San José de Calasanz, el fundador de las Escuelas Pías, y el 2 de febrero de 1847 profesó con sus primeras compañeras como Hija de María Escolapia.',
           'Fundó personalmente siete escuelas, la última en Olesa de Montserrat en 1859, un pueblo pobre cerca del monasterio de Montserrat, donde se quedó el resto de su vida. Formó a las primeras ciento treinta escolapias. Partió al cielo en Olesa el 26 de febrero de 1889, con ochenta y nueve años, cuando su congregación tenía diecinueve escuelas.',
           'San Juan Pablo II la beatificó el 18 de abril de 1993 y la canonizó el 25 de noviembre de 2001. El milagro reconocido para su canonización ocurrió en Colombia: en septiembre de 1993, en el barrio Blanquizal de Medellín, se curó una niña de ocho años.'],
  'facts': ['Trabajó desde los diez años para ayudar a su madre viuda.', 'Fundó personalmente siete escuelas para niñas en Cataluña.', 'El milagro de su canonización ocurrió en Medellín, Colombia.'],
  'book': {'title': 'Gravissimum educationis', 'author': 'Concilio Vaticano II, 1965', 'quote': 'Recuerden los maestros que de ellos depende, sobre todo, el que la escuela católica pueda llevar a efecto sus propósitos.', 'cite': 'Gravissimum educationis, 8', 'note': 'La declaración del Concilio Vaticano II sobre la educación cristiana, que afirma el derecho de todos a la educación.'},
  'sources': [EV, BIO, JP],
  'nameNote': '«Paula» viene del latín paulus, «pequeña».'},
 'en': {'name': 'Saint Paula Montal', 'title': 'Foundress of the Escolapias', 'prayer': PR_EN,
  'liturgy': 'Friday of the Second Week of Lent · Roman Martyrology: Saint Paula Montal Fornés of Saint Joseph Calasanz, virgin · Gn 37:3-4, 12-13, 17-28; Ps 105; Mt 21:33-43, 45-46',
  'virtue': 'Education as a work of love',
  'gesture': 'Today help a child with their homework.',
  'life': ['Paula Montal Fornés was born on October 11, 1799, in Arenys de Mar, near Barcelona. She was the eldest of five children and her mother was widowed. From the age of ten she worked to support the family, and so she discovered how few opportunities for study girls and women had.',
           'In 1829, with her friend Inés Busquets, she opened her first school for girls in Figueres, with a program broader than the law required for boys. Later she felt called to live the charism of Saint Joseph Calasanz, founder of the Pious Schools, and on February 2, 1847, she made her profession with her first companions as a Daughter of Mary of the Pious Schools.',
           'She personally founded seven schools, the last in Olesa de Montserrat in 1859, a poor town near the monastery of Montserrat, where she stayed for the rest of her life. She trained the first one hundred thirty sisters. She went to heaven in Olesa on February 26, 1889, at eighty-nine, when her congregation had nineteen schools.',
           'Saint John Paul II beatified her on April 18, 1993, and canonized her on November 25, 2001. The miracle recognized for her canonization took place in Colombia: in September 1993, in the Blanquizal neighborhood of Medellín, an eight-year-old girl was healed.'],
  'facts': ['She worked from the age of ten to help her widowed mother.', 'She personally founded seven schools for girls in Catalonia.', 'The miracle of her canonization took place in Medellín, Colombia.'],
  'book': {'title': 'Gravissimum educationis', 'author': 'Second Vatican Council, 1965', 'quote': '', 'cite': '', 'note': 'The Second Vatican Council’s declaration on Christian education, which affirms everyone’s right to education.'},
  'sources': [BIOEN, JP, GEEN],
  'nameNote': '“Paula” comes from the Latin paulus, “small.”'},
 'short': {
  'it': ('Santa Paola Montal', 'Fondatrice delle Scolopie', 'Oggi aiuta un bambino o una bambina con i compiti.', 'Santa Paola Montal, prega per noi. Amen.', 'Educatrice delle bambine in Catalogna.', 'L’educazione come opera d’amore'),
  'pt': ('Santa Paula Montal', 'Fundadora das Escolápias', 'Hoje ajuda uma criança com os deveres.', 'Santa Paula Montal, rogai por nós. Amém.', 'Educadora das meninas na Catalunha.', 'A educação como obra de amor'),
  'fr': ('Sainte Paule Montal', 'Fondatrice des Écolopiennes', 'Aujourd’hui, aide un enfant à faire ses devoirs.', 'Sainte Paule Montal, prie pour nous. Amen.', 'Éducatrice des filles en Catalogne.', 'L’éducation, œuvre d’amour'),
  'de': ('Heilige Paula Montal', 'Gründerin der Piaristinnen', 'Hilf heute einem Kind bei den Hausaufgaben.', 'Heilige Paula Montal, bitte für uns. Amen.', 'Erzieherin der Mädchen in Katalonien.', 'Erziehung als Werk der Liebe'),
  'la': ('Sancta Paula Montal', 'Fundatrix Scholarum Piarum sororum', 'Hodie puerum vel puellam in studiis adiuva.', 'Sancta Paula, ora pro nobis. Amen.', 'Puellarum educatrix in Catalaunia.', 'Educatio ut opus amoris')},
 'bookShort': ('Gravissimum educationis', 'Concilium Vaticanum II'),
 'names': {'la': 'Paula', 'es': 'Paula', 'it': 'Paola', 'pt': 'Paula', 'fr': 'Paule', 'en': 'Paula', 'de': 'Paula', 'pl': 'Paula', 'tl': 'Paula', 'sw': 'Paula'},
 'feast': k('26 de febrero', 'February 26', '26 febbraio', '26 de fevereiro', '26 février', '26. Februar', 'IV Kalendas Martias'),
 'places': [
  {'lat': 41.5806, 'lon': 2.5497, 'year': '1799', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Arenys de Mar', 'Allí nació.'), ('en', 'Arenys de Mar', 'She was born here.'), ('it', 'Arenys de Mar', 'Nascita.'), ('pt', 'Arenys de Mar', 'Nascimento.'), ('fr', 'Arenys de Mar', 'Naissance.'), ('de', 'Arenys de Mar', 'Geburtsort.'), ('la', 'Arenys de Mar', 'Nata.')]}},
  {'lat': 41.5450, 'lon': 1.8936, 'year': '1889', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Olesa de Montserrat', 'Su última escuela; allí partió al cielo.'), ('en', 'Olesa de Montserrat', 'Her last school; she went to heaven here.'), ('it', 'Olesa de Montserrat', 'Ultima scuola.'), ('pt', 'Olesa de Montserrat', 'Última escola.'), ('fr', 'Olesa de Montserrat', 'Dernière école.'), ('de', 'Olesa de Montserrat', 'Letzte Schule.'), ('la', 'Olesa de Montserrat', 'Ultima schola.')]}},
  {'lat': 6.2442, 'lon': -75.5812, 'year': '1993', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Medellín, Colombia', 'El milagro de su canonización.'), ('en', 'Medellín, Colombia', 'The miracle of her canonization.'), ('it', 'Medellín', 'Miracolo.'), ('pt', 'Medellín', 'Milagre.'), ('fr', 'Medellín', 'Miracle.'), ('de', 'Medellín', 'Wunder.'), ('la', 'Medellín', 'Miraculum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Paula Montal', 'lead': 'El «Virolai» a la Virgen de Montserrat, cantado por la Escolanía, «O Virgo splendens» del Llibre Vermell de Montserrat, cantado por los peregrinos del siglo XIV, y el «Sub tuum praesidium», la oración a María de las Hijas de María Escolapias.'},
                'en': {'title': 'Music for Saint Paula Montal', 'lead': 'The “Virolai” to Our Lady of Montserrat, sung by the Escolania choir, “O Virgo splendens” from the Llibre Vermell of Montserrat, sung by fourteenth-century pilgrims, and the “Sub tuum praesidium,” the prayer to Mary of the Daughters of Mary of the Pious Schools.'}},
 'hymns': [
  {'title': 'Virolai (Rosa d’abril)', 'lang': 'ca', 'sub': k('Himno a la Virgen de Montserrat', 'Hymn to Our Lady of Montserrat', 'Inno alla Madonna di Montserrat', 'Hino à Virgem de Montserrat', 'Hymne à Notre-Dame de Montserrat', 'Hymnus an die Madonna von Montserrat', 'Hymnus'),
   'note': k('«Rosa de abril, morena de la sierra»: el himno a la Virgen de Montserrat, cuyo monasterio está a pocos kilómetros de Olesa, donde vivió Paula.', '“April rose, dark lady of the mountains”: the hymn to Our Lady of Montserrat, whose monastery stands a few kilometers from Olesa, where Paula lived.', '', '', '', '', ''),
   'listen': [listen('Escolanía de Montserrat', 'choir', 'https://www.youtube.com/watch?v=PV2fMPADIjw')]},
  {'title': 'O Virgo splendens', 'lang': 'la', 'sub': k('Llibre Vermell de Montserrat, siglo XIV', 'Llibre Vermell of Montserrat, 14th century', 'Llibre Vermell, XIV secolo', 'Llibre Vermell, século XIV', 'Llibre Vermell, XIVe siècle', 'Llibre Vermell, 14. Jh.', 'Liber Ruber'),
   'note': k('«Oh Virgen resplandeciente, aquí en el alto monte»: uno de los cantos que cantaban los peregrinos de Montserrat hace siete siglos.', '“O shining Virgin, here on the high mountain”: one of the songs pilgrims sang at Montserrat seven centuries ago.', '', '', '', '', ''),
   'listen': [listen('Hespèrion XXI · Jordi Savall', 'voice', 'https://www.youtube.com/watch?v=s1nbCOE4Z_8')]},
  {'title': 'Sub tuum praesidium', 'lang': 'la', 'sub': k('La oración mariana más antigua', 'The oldest Marian prayer', 'La più antica preghiera mariana', 'A mais antiga oração mariana', 'La plus ancienne prière mariale', 'Das älteste Mariengebet', 'Antiphona'),
   'note': k('«Bajo tu amparo nos acogemos, santa Madre de Dios»: la oración de los hijos que se confían a María, como las Hijas de María Escolapias.', '“We fly to your protection, O holy Mother of God”: the prayer of children who entrust themselves to Mary, like the Daughters of Mary of the Pious Schools.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=n6bmfW9NZWk')]}],
 'playlistLabel': k('Santa Paula Montal: escucha las tres piezas seguidas', 'Saint Paula Montal: play all three pieces', 'Santa Paola Montal: ascolta tutti i brani', 'Santa Paula Montal: ouve todas as peças', 'Sainte Paule Montal : écoute les trois pièces', 'Heilige Paula Montal: alle Stücke anhören', 'Sancta Paula: omnia audi'),
 'bookDeep': {'links': [GE | {'lang': 'es'}, GEEN | {'lang': 'en'}],
  'es': {'title': 'Gravissimum educationis', 'paras': [
   'El 28 de octubre de 1965 el Concilio Vaticano II aprobó esta breve declaración sobre la educación cristiana. Su nombre, «De suma importancia», viene de sus primeras palabras: la educación tiene una importancia enorme en la vida de las personas y de la sociedad.',
   'El primer número afirma que todos los seres humanos, de cualquier raza, condición y edad, por su dignidad de personas, tienen el derecho inalienable a una educación. Es lo que Paula Montal vio que faltaba a las niñas de su tiempo.',
   'Después explica que la educación cristiana busca que el bautizado conozca cada vez mejor el misterio de la salvación, aprenda a adorar a Dios y a vivir como hombre nuevo.',
   'Insiste en que los padres son los primeros y principales educadores de sus hijos, y en que la familia, la sociedad y la Iglesia deben ayudarles.',
   'El número octavo habla de las escuelas católicas: deben crear un ambiente de comunidad animado por el espíritu del Evangelio, y recuerda a los maestros que de ellos depende, sobre todo, que la escuela pueda cumplir su misión.',
   'Leída en el día de Santa Paula Montal, la declaración ayuda a valorar a los maestros y a ver la educación como una obra de amor, que forma a las personas y a las familias.',
   'El texto está gratis en la página del Vaticano. Se lee en veinte minutos.']},
  'en': {'title': 'Gravissimum educationis', 'paras': [
   'On October 28, 1965, the Second Vatican Council approved this short declaration on Christian education. Its name, “Of the greatest importance,” comes from its first words: education is enormously important in the life of persons and of society.',
   'The first number states that all human beings, of every race, condition and age, by their dignity as persons, have an inalienable right to education. That is what Paula Montal saw was missing for the girls of her time.',
   'Then it explains that Christian education aims to help the baptized know the mystery of salvation ever better, learn to worship God and live as a new person.',
   'It insists that parents are the first and principal educators of their children, and that the family, society and the Church must help them.',
   'Number eight speaks of Catholic schools: they should create a community atmosphere animated by the spirit of the Gospel, and it reminds teachers that it depends chiefly on them whether the school achieves its purpose.',
   'Read on the day of Saint Paula Montal, the declaration helps us value teachers and see education as a work of love that forms persons and families.',
   'The text is free on the Vatican website, in English and Spanish. It can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
