import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 5 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-05'}
P6 = {'label': 'Paul VI · Homily for the canonization of John Neumann, June 19, 1977 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/en/homilies/1977/documents/hf_p-vi_hom_19770619.html'}
P6B = {'label': 'Pablo VI · Discurso en la beatificación de Juan Neumann, 13 de octubre de 1963 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/es/speeches/1963/documents/hf_p-vi_spe_19631013_neumann.html'}
CEC_ES = {'label': 'Catecismo de la Iglesia Católica · texto completo (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/index_sp.html'}
CEC_EN = {'label': 'Catechism of the Catholic Church · full text (vatican.va)', 'url': 'https://www.vatican.va/archive/ENG0015/_INDEX.HTM'}

AM = ('San Juan Neumann, / tú dejaste tu tierra / y cruzaste el mar solo y pobre / para servir a Dios donde hacía falta. // '
      'Ruega por los que hoy viven lejos de su país, / por los que llegan a una ciudad nueva / y no conocen a nadie. / Que encuentren una parroquia que los reciba. // '
      'Tú abriste escuelas para los niños pobres. / Bendice a los maestros / y a los niños que vuelven pronto a clase. // '
      'Tú aprendiste muchas lenguas / para escuchar a cada uno en la confesión. / Enséñanos a trabajar sin buscar aplausos, / a caminar mucho / para llevar a Dios a los demás. // '
      'Y danos tu amor por la Eucaristía, / el pan que nos hace un solo pueblo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El papa Pablo Sexto dijo de Juan Neumann / que fue amigo de los pecadores. // '
      'Trabajó hasta el último día / y partió de repente en una calle de Filadelfia, / camino a su servicio. // '
      'Esta noche entrega a Dios / el cansancio de tu jornada. / Lo que hiciste hoy con amor, / aunque nadie lo haya visto, / no se pierde. // '
      'San Juan Neumann, / ruega por los migrantes / y por todos los que duermen lejos de casa. // Amén.')
PR_EN = ('Saint John Neumann, you left your homeland and crossed the sea alone and poor to serve God where you were needed. Pray for those who live far from their country today, '
         'for those who arrive in a new city and know no one. May they find a parish that welcomes them. You opened schools for poor children. Bless teachers and the children going back to school soon. '
         'You learned many languages to hear each person in confession. Teach us to work without seeking applause, to walk a long way to bring God to others. And give us your love for the Eucharist, the bread that makes us one people. Amen.')

D = {'date': '2027-01-05', 'slug': 'san-juan-neumann', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Juan Nepomuceno Neumann', 'title': 'Obispo de Filadelfia, redentorista', 'am': AM, 'pm': PM,
  'liturgy': 'Feria del tiempo de Navidad · se recuerda a San Juan Neumann, obispo',
  'virtue': 'El servicio incansable',
  'gesture': 'Hoy saluda y ayuda en algo concreto a alguien que acaba de llegar a tu barrio, tu trabajo o tu parroquia.',
  'life': ['Juan Neumann nació el 28 de marzo de 1811 en Prachatitz, en Bohemia, hoy Prachatice, en la República Checa. Estudió en el seminario de České Budějovice y terminó la teología en Praga. Pero su ordenación se demoró porque había muchos candidatos.',
           'Entonces decidió ir a América. Viajó por Estrasburgo, París y El Havre, y cruzó el mar solo y pobre hasta Nueva York. Allí lo ordenó sacerdote el obispo Dubois el 25 de junio de 1836, y empezó a servir a los inmigrantes en lugares muy apartados.',
           'Entró en la congregación de los redentoristas, fundada por San Alfonso María de Ligorio, e hizo sus votos en Baltimore. Fue párroco en Pittsburgh y en Baltimore. En 1852 fue nombrado obispo de Filadelfia.',
           'Como obispo fundó cerca de cien escuelas católicas, abrió la primera parroquia italiana de Filadelfia y comenzó la catedral. Partió de repente en una calle de la ciudad el 5 de enero de 1860, sin cumplir aún cuarenta y nueve años. Pablo VI lo canonizó en 1977.'],
  'facts': ['Fue ordenado sacerdote en Nueva York el 25 de junio de 1836, después de cruzar el mar desde Europa, según Pablo VI.', 'Como obispo de Filadelfia fundó cerca de cien escuelas católicas.', 'Pablo VI lo beatificó en 1963 y lo canonizó el 19 de junio de 1977.'],
  'book': {'title': 'Catecismo de la Iglesia Católica', 'author': 'Juan Pablo II, 1992', 'quote': '', 'cite': '', 'note': 'Juan Neumann escribió catecismos para enseñar la fe a los niños. Hoy, el Catecismo de la Iglesia Católica reúne lo que la Iglesia cree, celebra, vive y reza.'},
  'sources': [P6, P6B, {'label': 'Villanova University · Katholischer Katechismus, el catecismo que escribió San Juan Neumann', 'url': 'https://blog.library.villanova.edu/2016/02/08/katholischer-katechismus/'}],
  'nameNote': '«Juan» viene del hebreo Yohanán, «Dios es misericordioso»; «Nepomuceno» recuerda a San Juan de Nepomuk, santo de Bohemia.'},
 'en': {'name': 'Saint John Nepomucene Neumann', 'title': 'Bishop of Philadelphia, Redemptorist', 'prayer': PR_EN,
  'liturgy': 'Christmas weekday · Saint John Neumann, bishop, is remembered',
  'virtue': 'Tireless service',
  'gesture': 'Today greet and help in something concrete someone who has just arrived in your neighborhood, workplace or parish.',
  'life': ['John Neumann was born on March 28, 1811, in Prachatitz, Bohemia, today Prachatice in the Czech Republic. He studied at the seminary in České Budějovice and finished theology in Prague. But his ordination was delayed because there were too many candidates.',
           'So he decided to go to America. He travelled through Strasbourg, Paris and Le Havre, and crossed the sea alone and poor to New York. There Bishop Dubois ordained him a priest on June 25, 1836, and he began serving immigrants in very remote places.',
           'He joined the Redemptorists, founded by Saint Alphonsus Liguori, and made his vows in Baltimore. He was a pastor in Pittsburgh and in Baltimore. In 1852 he was named bishop of Philadelphia.',
           'As bishop he founded about a hundred Catholic schools, opened Philadelphia’s first Italian parish and began the cathedral. He died suddenly on a city street on January 5, 1860, not yet forty-nine. Paul VI canonized him in 1977.'],
  'facts': ['He was ordained a priest in New York on June 25, 1836, after crossing the sea from Europe, according to Paul VI.', 'As bishop of Philadelphia he founded about a hundred Catholic schools.', 'Paul VI beatified him in 1963 and canonized him on June 19, 1977.'],
  'book': {'title': 'Catechism of the Catholic Church', 'author': 'John Paul II, 1992', 'quote': '', 'cite': '', 'note': 'John Neumann wrote catechisms to teach the faith to children. Today the Catechism of the Catholic Church gathers what the Church believes, celebrates, lives and prays.'},
  'sources': [P6, {'label': 'Vatican News · St. John N. Neumann', 'url': 'https://www.vaticannews.va/en/saints/01/05/st--john-n--neumann--bishop-of-philadelphia--united-states.html'}],
  'nameNote': '“John” comes from the Hebrew Yohanan, “God is gracious”; “Nepomucene” recalls Saint John of Nepomuk, a saint of Bohemia.'},
 'short': {
  'it': ('San Giovanni Nepomuceno Neumann', 'Vescovo di Filadelfia, redentorista', 'Oggi aiuta qualcuno appena arrivato nel tuo quartiere o nella tua parrocchia.', 'San Giovanni Neumann, prega per chi vive lontano dalla sua terra e benedici i maestri e i bambini. Amen.', 'Attraversò il mare da solo e povero e fu ordinato a New York nel 1836.', 'Il servizio instancabile'),
  'pt': ('São João Nepomuceno Neumann', 'Bispo de Filadélfia, redentorista', 'Hoje ajuda alguém que acabou de chegar ao teu bairro ou à tua paróquia.', 'São João Neumann, roga pelos que vivem longe da sua terra e abençoa os professores e as crianças. Amém.', 'Atravessou o mar sozinho e pobre e foi ordenado em Nova Iorque em 1836.', 'O serviço incansável'),
  'fr': ('Saint Jean Népomucène Neumann', 'Évêque de Philadelphie, rédemptoriste', 'Aujourd’hui, aide quelqu’un qui vient d’arriver dans ton quartier ou ta paroisse.', 'Saint Jean Neumann, prie pour ceux qui vivent loin de leur pays et bénis les maîtres et les enfants. Amen.', 'Il traversa la mer seul et pauvre et fut ordonné à New York en 1836.', 'Le service infatigable'),
  'de': ('Heiliger Johannes Nepomuk Neumann', 'Bischof von Philadelphia, Redemptorist', 'Hilf heute jemandem, der gerade in deine Nachbarschaft oder Pfarrei gekommen ist.', 'Heiliger Johannes Neumann, bitte für alle, die fern der Heimat leben, und segne Lehrer und Kinder. Amen.', 'Er überquerte allein und arm das Meer und wurde 1836 in New York geweiht.', 'Unermüdlicher Dienst'),
  'la': ('Sanctus Ioannes Nepomucenus Neumann', 'Episcopus Philadelphiensis', 'Hodie advenam adiuva.', 'Sancte Ioannes, ora pro advenis et pueris. Amen.', 'Neo-Eboraci anno 1836 sacerdos ordinatus est.', 'Servitium indefessum')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'Ioannes Paulus II'),
 'names': {'la': 'Ioannes', 'es': 'Juan', 'it': 'Giovanni', 'pt': 'João', 'fr': 'Jean', 'en': 'John', 'de': 'Johannes', 'pl': 'Jan', 'tl': 'Juan', 'sw': 'Yohane'},
 'feast': k('5 de enero', 'January 5', '5 gennaio', '5 de janeiro', '5 janvier', '5. Januar', 'Die V Ianuarii'),
 'places': [
  {'lat': 49.0127, 'lon': 13.9975, 'year': '1811', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Prachatice', 'Nace en Bohemia, hoy República Checa.'), ('en', 'Prachatice', 'Born in Bohemia, today the Czech Republic.'), ('it', 'Prachatice', 'Nasce in Boemia.'), ('pt', 'Prachatice', 'Nasce na Boémia.'), ('fr', 'Prachatice', 'Il naît en Bohême.'), ('de', 'Prachatitz', 'Geboren in Böhmen.'), ('la', 'Prachaticium', 'In Bohemia nascitur.')]}},
  {'lat': 40.7128, 'lon': -74.0060, 'year': '1836', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nueva York', 'Llega solo y pobre, y es ordenado sacerdote.'), ('en', 'New York', 'Arrives alone and poor, and is ordained a priest.'), ('it', 'New York', 'Ordinato sacerdote.'), ('pt', 'Nova Iorque', 'Ordenado sacerdote.'), ('fr', 'New York', 'Ordonné prêtre.'), ('de', 'New York', 'Zum Priester geweiht.'), ('la', 'Novum Eboracum', 'Sacerdos ordinatur.')]}},
  {'lat': 39.9526, 'lon': -75.1652, 'year': '1860', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Filadelfia', 'Obispo desde 1852; funda escuelas y parte en 1860.'), ('en', 'Philadelphia', 'Bishop from 1852; founds schools and goes home to God in 1860.'), ('it', 'Filadelfia', 'Vescovo dal 1852.'), ('pt', 'Filadélfia', 'Bispo desde 1852.'), ('fr', 'Philadelphie', 'Évêque depuis 1852.'), ('de', 'Philadelphia', 'Bischof ab 1852.'), ('la', 'Philadelphia', 'Episcopus ab anno 1852.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan Neumann', 'lead': 'Un villancico checo de su tierra natal, el villancico que escribió San Alfonso, fundador de los redentoristas, y el himno alemán que cantaban los inmigrantes en América.'},
                'en': {'title': 'Music for Saint John Neumann', 'lead': 'A Czech carol from his homeland, the carol written by Saint Alphonsus, founder of the Redemptorists, and the German hymn immigrants sang in America.'}},
 'hymns': [
  {'title': 'Narodil se Kristus Pán', 'lang': 'cs', 'sub': k('Villancico checo tradicional', 'Traditional Czech carol', 'Canto natalizio ceco', 'Cântico de Natal checo', 'Noël tchèque traditionnel', 'Traditionelles tschechisches Weihnachtslied', 'Cantio Bohemica'),
   'note': k('«Ha nacido Cristo el Señor, alegrémonos»: el villancico más conocido de Bohemia, la tierra de Juan Neumann.', '“Christ the Lord is born, let us rejoice”: the best-known carol of Bohemia, John Neumann’s homeland.', '', '', '', '', ''),
   'listen': [listen('Conventus Musicorum', 'choir', 'https://www.youtube.com/watch?v=TUoAJTbwSNk')]},
  {'title': 'Tu scendi dalle stelle', 'lang': 'it', 'sub': k('San Alfonso María de Ligorio, 1754', 'Saint Alphonsus Liguori, 1754', 'Sant’Alfonso Maria de’ Liguori, 1754', 'Santo Afonso de Ligório, 1754', 'Saint Alphonse de Liguori, 1754', 'Alfons von Liguori, 1754', 'S. Alphonsus de Liguori'),
   'note': k('«Tú bajas de las estrellas»: el villancico que escribió el fundador de los redentoristas, la congregación de Juan Neumann.', '“You come down from the stars”: the carol written by the founder of the Redemptorists, John Neumann’s congregation.', '', '', '', '', ''),
   'listen': [listen('Concentus Chant', 'chant', 'https://www.youtube.com/watch?v=sUCG-7cTBYs')]},
  {'title': 'Großer Gott, wir loben dich', 'lang': 'de', 'sub': k('Himno alemán, siglo XVIII', 'German hymn, 18th century', 'Inno tedesco, XVIII secolo', 'Hino alemão, século XVIII', 'Hymne allemand, XVIIIᵉ siècle', 'Deutsches Kirchenlied, 18. Jahrhundert', 'Hymnus Germanicus'),
   'note': k('La versión alemana del Te Deum, que los inmigrantes de lengua alemana llevaron a sus parroquias en Estados Unidos, donde sirvió Juan Neumann.', 'The German version of the Te Deum, which German-speaking immigrants brought to their parishes in the United States, where John Neumann served.', '', '', '', '', ''),
   'listen': [listen('Chris Bartle, órgano', 'organ', 'https://www.youtube.com/watch?v=Z4O3Ia_QlUY')]}],
 'playlistLabel': k('San Juan Neumann: escucha las tres piezas seguidas', 'Saint John Neumann: play all three pieces', 'San Giovanni Neumann: ascolta tutti i brani', 'São João Neumann: ouve todas as peças', 'Saint Jean Neumann : écoute les trois pièces', 'Heiliger Johannes Neumann: alle Stücke anhören', 'S. Ioannes Neumann: omnia audi'),
 'bookDeep': {'links': [CEC_ES | {'lang': 'es'}, CEC_EN | {'lang': 'en'}, P6 | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica', 'paras': [
   'El Catecismo de la Iglesia Católica fue publicado por San Juan Pablo II en 1992, treinta años después de la apertura del Concilio Vaticano II. Es una exposición completa y ordenada de la fe católica, pensada como punto de referencia para los catecismos de todo el mundo.',
   'Juan Neumann fue, ante todo, un catequista. Enseñó la fe a los niños de los inmigrantes, escribió catecismos y fundó escuelas para que ninguno creciera sin conocer a Dios. Por eso este libro encaja con su día.',
   'La idea central del Catecismo es que la fe no es un conjunto de ideas sueltas, sino una sola verdad viva: Dios que se revela, nos salva en Cristo y nos llama a vivir en su amor.',
   'Está hecho en cuatro partes: lo que creemos, explicado a partir del Credo; lo que celebramos, en la liturgia y los sacramentos; cómo vivimos, a partir de los mandamientos; y cómo rezamos, a partir del Padrenuestro.',
   'Siguen sirviendo dos ideas: que cualquier pregunta sobre la fe tiene un lugar donde buscar una respuesta clara; y que la fe se transmite mejor cuando se vive en familia, como en las parroquias de Neumann.',
   'Para un cuarto de hora, abre la cuarta parte y lee la explicación de una sola petición del Padrenuestro. Está gratis en la página del Vaticano.']},
  'en': {'title': 'Catechism of the Catholic Church', 'paras': [
   'The Catechism of the Catholic Church was published by Saint John Paul II in 1992, thirty years after the opening of the Second Vatican Council. It is a complete and orderly presentation of the Catholic faith, meant as a reference point for catechisms around the world.',
   'John Neumann was, above all, a catechist. He taught the faith to immigrants’ children, wrote catechisms and founded schools so that no child would grow up without knowing God. That is why this book fits his day.',
   'The central idea of the Catechism is that faith is not a set of loose ideas, but one living truth: God who reveals himself, saves us in Christ and calls us to live in his love.',
   'It has four parts: what we believe, explained through the Creed; what we celebrate, in the liturgy and the sacraments; how we live, through the commandments; and how we pray, through the Our Father.',
   'Two ideas still help: that any question about the faith has a place to look for a clear answer; and that faith is passed on best when it is lived as a family, as in Neumann’s parishes.',
   'For a quarter of an hour, open part four and read the explanation of a single petition of the Our Father. It is free on the Vatican website.']}}}

if __name__ == '__main__':
    build(D)
