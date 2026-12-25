import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 6 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-06'}
B16 = {'label': 'Benedicto XVI · Homilía de canonización, 17 de octubre de 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2010/documents/hf_ben-xvi_hom_20101017_canonizations.html'}
B16EN = {'label': 'Benedict XVI · Canonization homily, October 17, 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/homilies/2010/documents/hf_ben-xvi_hom_20101017_canonizations.html'}
VN = {'label': 'Vatican News · St. André Bessette', 'url': 'https://www.vaticannews.va/en/saints/01/06/st--andre-bessette.print.html'}
DCB = {'label': 'Dictionary of Canadian Biography · Bessette, Alfred (Brother André)', 'url': 'https://www.biographi.ca/en/bio/bessette_alfred_16E.html'}
PC_ES = {'label': 'Francisco · Patris corde, carta apostólica sobre San José (vatican.va, PDF)', 'url': 'https://c.vatican.va/content/francesco/es/apost_letters/documents/papa-francesco-lettera-ap_20201208_patris-corde.pdf'}
PC_EN = {'label': 'Francis · Patris corde, apostolic letter on Saint Joseph (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/apost_letters/documents/papa-francesco-lettera-ap_20201208_patris-corde.html'}

AM = ('San André Bessette, / portero humilde, // durante casi cuarenta años / abriste la puerta a todos los que llegaban: / a los pobres, / a los enfermos, / a los que venían sin esperanza. // '
      'Y a cada uno le decías: / vamos a rezar juntos a San José. // '
      'Enséñanos a recibir bien a quien toca nuestra puerta, / aunque llegue en mal momento, / y a escucharlo sin mirar el reloj. // '
      'Ruega por los enfermos de nuestra familia / y por los que cuidan de ellos / de día y de noche. // '
      'Y que, como tú, / confiemos en San José / en el trabajo, / en la enfermedad / y en las preocupaciones de cada día. // '
      'San José, / custodio del Redentor, / cuida de nuestra casa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El hermano André decía con humor / que sus superiores le mostraron la puerta / y que allí se quedó cuarenta años. // '
      'También decía: / no intenten evitar las pruebas, / pidan la gracia de llevarlas. // '
      'Esta noche entrega a San José / lo que te preocupa. / Él cuidó a Jesús y a María, / y sabe cuidar de los tuyos. // '
      'San André, / ruega por nosotros, / por nuestros enfermos / y por los que no pueden dormir esta noche. // Amén.')
PR_EN = ('Saint André Bessette, humble doorkeeper, for almost forty years you opened the door to everyone who came: to the poor, to the sick, to those who came without hope. '
         'And to each one you said: let us pray together to Saint Joseph. Teach us to welcome whoever knocks at our door, even when they come at a bad time, and to listen without looking at the clock. Pray for the sick in our family '
         'and for those who care for them day and night. And may we, like you, trust in Saint Joseph at work, in illness and in the worries of each day. Saint Joseph, guardian of the Redeemer, look after our home. Amen.')

D = {'date': '2027-01-06', 'slug': 'san-andre-bessette', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'San André Bessette', 'title': 'Religioso de la Santa Cruz, portero', 'am': AM, 'pm': PM,
  'liturgy': 'Feria del tiempo de Navidad · se recuerda a San André Bessette, religioso',
  'virtue': 'La humildad que acoge',
  'gesture': 'Hoy recibe con una sonrisa a quien llegue a tu puerta, a tu escritorio o a tu teléfono, aunque llegue en mal momento.',
  'life': ['Alfred Bessette nació el 9 de agosto de 1845 en Saint-Grégoire, en Quebec, Canadá. Su padre era carpintero. Quedó huérfano de padre a los nueve años y de madre a los doce. De salud frágil y casi sin estudios, trabajó en el campo y, durante unos cuatro años, en fábricas de Nueva Inglaterra.',
           'En 1870 pidió entrar en la Congregación de la Santa Cruz, en Montreal. Al principio dudaron de recibirlo por su salud, pero lo aceptaron, y tomó el nombre de hermano André. Le confiaron la portería del colegio de Nuestra Señora, donde sirvió casi cuarenta años.',
           'Desde la puerta recibía a todos y los invitaba a rezar a San José. Muchos enfermos venían a pedir su oración. En 1904 consiguió levantar una pequeña capilla a San José en el monte Royal, que con los años se convertiría en el gran Oratorio de San José de Montreal.',
           'Partió el 6 de enero de 1937. En una semana, cerca de un millón de personas pasaron a despedirlo, en pleno invierno. Benedicto XVI lo canonizó el 17 de octubre de 2010.'],
  'facts': ['Nació el 9 de agosto de 1845 en Saint-Grégoire, Quebec, y quedó huérfano a los doce años.', 'Fue portero del colegio de Nuestra Señora de Montreal durante unos treinta y nueve años, de 1870 a 1909.', 'Cerca de un millón de personas pasaron ante su féretro en la semana después de su partida, según Vatican News.'],
  'book': {'title': 'Patris corde. Con corazón de padre', 'author': 'Francisco, 2020', 'quote': '', 'cite': '', 'note': 'La carta del papa Francisco sobre San José, el santo a quien el hermano André confiaba a cada persona que llegaba a su puerta.'},
  'sources': [B16, VN, DCB],
  'nameNote': '«André», Andrés, viene del griego andreios, «varonil, valiente».'},
 'en': {'name': 'Saint André Bessette', 'title': 'Holy Cross religious, doorkeeper', 'prayer': PR_EN,
  'liturgy': 'Christmas weekday · Saint André Bessette, religious, is remembered',
  'virtue': 'The humility that welcomes',
  'gesture': 'Today welcome with a smile whoever comes to your door, your desk or your phone, even at a bad time.',
  'life': ['Alfred Bessette was born on August 9, 1845, in Saint-Grégoire, Quebec, Canada. His father was a carpenter. He lost his father at nine and his mother at twelve. Frail in health and barely schooled, he worked on farms and, for about four years, in New England mills.',
           'In 1870 he asked to join the Congregation of Holy Cross in Montreal. At first they hesitated because of his health, but they accepted him, and he took the name Brother André. He was given the door of Notre-Dame College, where he served almost forty years.',
           'From the door he welcomed everyone and invited them to pray to Saint Joseph. Many sick people came to ask for his prayer. In 1904 he managed to build a small chapel to Saint Joseph on Mount Royal, which over the years would become the great Saint Joseph’s Oratory of Montreal.',
           'He went home to God on January 6, 1937. Within a week, about a million people came to say goodbye, in the depths of winter. Benedict XVI canonized him on October 17, 2010.'],
  'facts': ['He was born on August 9, 1845, in Saint-Grégoire, Quebec, and was an orphan by twelve.', 'He was doorkeeper of Notre-Dame College in Montreal for about thirty-nine years, from 1870 to 1909.', 'About a million people filed past his coffin in the week after his death, according to Vatican News.'],
  'book': {'title': 'Patris corde. With a Father’s Heart', 'author': 'Pope Francis, 2020', 'quote': 'The carpenter of Nazareth, who was able to turn a problem into a possibility.', 'cite': 'Patris corde, 5', 'note': 'Pope Francis’s letter on Saint Joseph, the saint to whom Brother André entrusted everyone who came to his door.'},
  'sources': [B16EN, VN, DCB],
  'nameNote': '“André,” Andrew, comes from the Greek andreios, “manly, brave.”'},
 'short': {
  'it': ('Sant’André Bessette', 'Religioso della Santa Croce, portinaio', 'Oggi accogli con un sorriso chi arriva alla tua porta.', 'Sant’André, insegnaci ad accogliere chi bussa e a confidare in San Giuseppe. Amen.', 'Portinaio per quasi quarant’anni, iniziò l’Oratorio di San Giuseppe a Montréal.', 'L’umiltà che accoglie'),
  'pt': ('Santo André Bessette', 'Religioso da Santa Cruz, porteiro', 'Hoje acolhe com um sorriso quem chegar à tua porta.', 'Santo André, ensina-nos a acolher quem bate à porta e a confiar em São José. Amém.', 'Porteiro durante quase quarenta anos, começou o Oratório de São José em Montreal.', 'A humildade que acolhe'),
  'fr': ('Saint André Bessette', 'Religieux de Sainte-Croix, portier', 'Aujourd’hui, accueille avec un sourire celui qui frappe à ta porte.', 'Saint frère André, apprends-nous à accueillir celui qui frappe et à faire confiance à saint Joseph. Amen.', 'Portier pendant près de quarante ans, il commença l’Oratoire Saint-Joseph à Montréal.', 'L’humilité qui accueille'),
  'de': ('Heiliger André Bessette', 'Ordensbruder vom Heiligen Kreuz, Pförtner', 'Empfang heute mit einem Lächeln, wer an deine Tür kommt.', 'Heiliger André, lehre uns, jeden aufzunehmen, der anklopft, und dem heiligen Josef zu vertrauen. Amen.', 'Fast vierzig Jahre Pförtner, begann er das Oratorium des heiligen Josef in Montreal.', 'Demut, die aufnimmt'),
  'la': ('Sanctus Andreas Bessette', 'Religiosus Sanctae Crucis, ostiarius', 'Hodie hospitem cum risu excipe.', 'Sancte Andrea, doce nos hospites excipere et Sancto Ioseph confidere. Amen.', 'Fere quadraginta annos ostiarius fuit Marianopoli.', 'Humilitas quae excipit')},
 'bookShort': ('Patris corde', 'Franciscus'),
 'names': {'la': 'Andreas', 'es': 'Andrés', 'it': 'Andrea', 'pt': 'André', 'fr': 'André', 'en': 'Andrew', 'de': 'Andreas', 'pl': 'Andrzej', 'tl': 'Andres', 'sw': 'Andrea'},
 'feast': k('6 de enero', 'January 6', '6 gennaio', '6 de janeiro', '6 janvier', '6. Januar', 'Die VI Ianuarii'),
 'places': [
  {'lat': 45.3540, 'lon': -73.1600, 'year': '1845', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Saint-Grégoire, Quebec', 'Nace en una familia humilde.'), ('en', 'Saint-Grégoire, Quebec', 'Born into a humble family.'), ('it', 'Saint-Grégoire, Québec', 'Nasce in una famiglia umile.'), ('pt', 'Saint-Grégoire, Quebec', 'Nasce numa família humilde.'), ('fr', 'Saint-Grégoire, Québec', 'Il naît dans une famille modeste.'), ('de', 'Saint-Grégoire, Québec', 'Geboren in einfacher Familie.'), ('la', 'Sanctus Gregorius, Quebecum', 'Nascitur.')]}},
  {'lat': 45.4920, 'lon': -73.6178, 'year': '1904', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Montreal, monte Royal', 'Portero del colegio y fundador del Oratorio de San José; parte en 1937.'), ('en', 'Montreal, Mount Royal', 'College doorkeeper and founder of Saint Joseph’s Oratory; goes home to God in 1937.'), ('it', 'Montréal', 'Portinaio e fondatore dell’Oratorio.'), ('pt', 'Montreal', 'Porteiro e fundador do Oratório.'), ('fr', 'Montréal, mont Royal', 'Portier et fondateur de l’Oratoire.'), ('de', 'Montreal', 'Pförtner und Gründer des Oratoriums.'), ('la', 'Marianopolis', 'Ostiarius et conditor Oratorii.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San André Bessette', 'lead': 'El himno gregoriano a San José, el santo de su vida, y un canto de Navidad de Quebec cantado por un coro quebequense, en este tiempo de Navidad.'},
                'en': {'title': 'Music for Saint André Bessette', 'lead': 'The Gregorian hymn to Saint Joseph, the saint of his life, and a Quebec Christmas song sung by a Quebec choir, in this Christmas season.'}},
 'hymns': [
  {'title': 'Te Ioseph celebrent', 'lang': 'la', 'sub': k('Himno gregoriano de San José', 'Gregorian hymn of Saint Joseph', 'Inno gregoriano di San Giuseppe', 'Hino gregoriano de São José', 'Hymne grégorienne de saint Joseph', 'Gregorianischer Hymnus zum heiligen Josef', 'Hymnus de S. Ioseph'),
   'note': k('«Que los ejércitos del cielo te celebren, José»: el himno de la liturgia de San José, el santo al que André confiaba a todos.', '“Let the hosts of heaven celebrate you, Joseph”: the hymn of Saint Joseph’s liturgy, the saint to whom André entrusted everyone.', '', '', '', '', ''),
   'listen': [listen('Meditation and Hymns', 'chant', 'https://www.youtube.com/watch?v=5owi6_6TbwI')]},
  {'title': 'Minuit, chrétiens', 'lang': 'fr', 'sub': k('Adolphe Adam, 1847', 'Adolphe Adam, 1847', 'Adolphe Adam, 1847', 'Adolphe Adam, 1847', 'Adolphe Adam, 1847', 'Adolphe Adam, 1847', 'Adolphe Adam'),
   'note': k('«Medianoche, cristianos»: el canto de Navidad más querido en Quebec, aquí por el Coro de cámara de Rimouski.', '“Midnight, Christians” (O Holy Night): the best-loved Christmas song in Quebec, here by the Rimouski Chamber Choir.', '', '', '', '', ''),
   'listen': [listen('Le Chœur de chambre de Rimouski', 'choir', 'https://www.youtube.com/watch?v=HiWerxQvdSk')]},
  {'title': 'Il est né, le divin Enfant', 'lang': 'fr', 'sub': k('Villancico francés tradicional', 'Traditional French carol', 'Canto natalizio francese', 'Cântico de Natal francês', 'Noël traditionnel français', 'Traditionelles französisches Weihnachtslied', 'Cantio Gallica'),
   'note': k('«Ha nacido el Niño divino»: un villancico francés que también se canta en las parroquias de Quebec durante todo el tiempo de Navidad.', '“He is born, the divine Child”: a French carol also sung in Quebec parishes throughout the Christmas season.', '', '', '', '', ''),
   'listen': [listen('Chorège', 'choir', 'https://www.youtube.com/watch?v=U-AFEadYrb4')]}],
 'playlistLabel': k('San André: escucha las tres piezas seguidas', 'Saint André: play all three pieces', 'Sant’André: ascolta tutti i brani', 'Santo André: ouve todas as peças', 'Saint frère André : écoute les trois pièces', 'Heiliger André: alle Stücke anhören', 'S. Andreas: omnia audi'),
 'bookDeep': {'links': [PC_ES | {'lang': 'es'}, PC_EN | {'lang': 'en'}, B16 | {'lang': 'es'}],
  'es': {'title': 'Patris corde, del papa Francisco', 'paras': [
   'Patris corde, «Con corazón de padre», es la carta apostólica del papa Francisco sobre San José. Lleva fecha del 8 de diciembre de 2020, a los ciento cincuenta años de la proclamación de San José como patrono de la Iglesia universal, y abrió un año dedicado a él.',
   'El papa la escribió en plena pandemia, pensando en tantas personas que sostuvieron a otros sin hacer ruido: médicos, enfermeras, transportadores, abuelos, maestros. San José es el santo de esa santidad escondida.',
   'La idea central es que José fue padre de Jesús de verdad, aunque no según la carne: lo amó, lo cuidó, lo educó y lo protegió, con obediencia a Dios y con una valentía llena de recursos.',
   'Está hecha en siete partes, cada una con un rostro de José: padre amado, padre en la ternura, padre en la obediencia, padre en la acogida, padre de la valentía creativa, padre trabajador y padre en la sombra. Termina con una oración a San José.',
   'Siguen sirviendo dos ideas: que se puede convertir un problema en una oportunidad confiando en Dios, como José convirtió un establo en hogar; y que el trabajo humilde de cada día tiene dignidad ante Dios.',
   'Encaja con el día del hermano André, que pasó la vida abriendo una puerta y confiando a todos a San José. Para un cuarto de hora, lee la parte llamada «Padre en la acogida» y la oración final.']},
  'en': {'title': 'Patris corde, by Pope Francis', 'paras': [
   'Patris corde, “With a Father’s Heart,” is Pope Francis’s apostolic letter on Saint Joseph. It is dated December 8, 2020, the 150th anniversary of Saint Joseph’s proclamation as patron of the universal Church, and it opened a year dedicated to him.',
   'The pope wrote it during the pandemic, thinking of so many people who held others up without fuss: doctors, nurses, drivers, grandparents, teachers. Saint Joseph is the saint of that hidden holiness.',
   'The central idea is that Joseph was truly Jesus’ father, though not according to the flesh: he loved him, cared for him, raised him and protected him, obeying God with a courage full of resourcefulness.',
   'It has seven parts, each a face of Joseph: beloved father, tender father, obedient father, accepting father, creatively courageous father, working father and father in the shadows. It ends with a prayer to Saint Joseph.',
   'Two ideas still help: that a problem can be turned into a possibility by trusting God, as Joseph turned a stable into a home; and that humble daily work has dignity before God.',
   'It fits Brother André’s day, since he spent his life opening a door and entrusting everyone to Saint Joseph. For a quarter of an hour, read the part called “An accepting father” and the closing prayer.']}}}

if __name__ == '__main__':
    build(D)
