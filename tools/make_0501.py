import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 1 de mayo de 2027: San José Obrero', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-01'}
VN = {'label': 'Vatican News · Santos del 1 de mayo: San José Obrero', 'url': 'https://www.vaticannews.va/es/santos/05/01.html'}
FR = {'label': 'Francisco · Audiencia general del 12 de enero de 2022: San José, el carpintero (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/audiences/2022/documents/20220112-udienza-generale.html'}
FREN = {'label': 'Pope Francis · General Audience, January 12, 2022: Saint Joseph the carpenter (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/audiences/2022/documents/20220112-udienza-generale.html'}

AM = ('Señor Jesús, / hoy fuiste a tu pueblo, / enseñabas en la sinagoga, / y la gente decía asombrada: / ¿de dónde saca este esa sabiduría y esos milagros? / ¿No es el hijo del carpintero? / ¿No se llama su madre María? // '
      'Señor, / tú quisiste aprender a trabajar / en el taller de José, / con sus manos y su paciencia. / San Pablo nos dice hoy: / todo lo que hagáis, / hacedlo de corazón, / como para el Señor / y no para los hombres. // '
      'Haz prósperas, Señor, / las obras de nuestras manos. / Bendice hoy mi trabajo / y el de todos los que trabajan, / y da trabajo digno / a quien no lo tiene, / por la intercesión de San José. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / Señor, tú has sido nuestro refugio / de generación en generación. // '
      'Hoy celebramos a San José Obrero, / el carpintero de Nazaret, / que ganó con sus manos el pan de cada día / para Jesús y para María, / su familia. // '
      'Esta noche, / antes de dormir, / pon en manos de San José tu trabajo / y el de los que no tienen trabajo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you went to your native place and taught in the synagogue, and the people were astonished and said: where did this man get such wisdom and mighty deeds? Is he not the carpenter’s son? Is not his mother named Mary? Lord, you chose to learn to work in Joseph’s workshop, with his hands and his patience. '
         'Saint Paul tells us today: whatever you do, do from the heart, as for the Lord and not for others. Prosper, Lord, the work of our hands. Bless my work today and that of all who work, and give decent work to those who have none, through the intercession of Saint Joseph. Amen.')

D = {'date': '2027-05-01', 'slug': 'san-jose-obrero', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San José Obrero', 'title': 'El carpintero de Nazaret', 'am': AM, 'pm': PM,
  'liturgy': 'San José Obrero · Gn 1,26–2,3 o Col 3,14-15.17.23-24; Sal 89; Mt 13,54-58',
  'virtue': 'Laboriosidad',
  'gesture': 'Hoy haz tu trabajo con cuidado, ofreciéndoselo a Dios.',
  'life': ['El 1 de mayo, día en que muchos países celebran a los trabajadores, la Iglesia recuerda a San José Obrero. El papa Pío XII instituyó esta fiesta en 1955, para que los trabajadores tuvieran un modelo y un protector.',
           'Los Evangelios llaman a Jesús «el hijo del carpintero». La palabra griega que usan, téktōn, se refiere a quien trabaja la madera o la construcción: un oficio duro y no muy bien pagado. Jesús aprendió ese oficio de José.',
           'En Nazaret, José ganó con sus manos el pan de la Sagrada Familia. Durante años, el Hijo de Dios trabajó junto a él en un taller de pueblo, y así dio dignidad a todo trabajo honrado.',
           'Hoy rezamos por todos los que trabajan, por los que buscan empleo, por quienes trabajan en condiciones injustas y por los que ya no pueden trabajar. San José es su patrono y su intercesor.'],
  'facts': ['Pío XII instituyó la fiesta de San José Obrero en 1955.', 'Los Evangelios llaman a Jesús «el hijo del carpintero».', 'Jesús aprendió el oficio de José en Nazaret.'],
  'book': {'title': 'San José, el carpintero', 'author': 'Francisco, 2022', 'quote': 'El trabajo es una unción de dignidad y esto es importante.', 'cite': 'Audiencia general del 12 de enero de 2022', 'note': 'Una de las catequesis del papa Francisco sobre San José, dedicada a su trabajo de carpintero y a la dignidad del trabajo.'},
  'sources': [EV, VN, FR],
  'nameNote': 'José viene del hebreo «Yosef»: Dios añadirá.'},
 'en': {'name': 'Saint Joseph the Worker', 'title': 'The carpenter of Nazareth', 'prayer': PR_EN,
  'liturgy': 'Saint Joseph the Worker · Gn 1:26–2:3 or Col 3:14-15, 17, 23-24; Ps 90; Mt 13:54-58',
  'virtue': 'Diligence',
  'gesture': 'Today do your work carefully, offering it to God.',
  'life': ['On May 1, a day when many countries celebrate workers, the Church remembers Saint Joseph the Worker. Pope Pius XII instituted this feast in 1955, so that workers would have a model and a protector.',
           'The Gospels call Jesus “the carpenter’s son.” The Greek word they use, tekton, refers to someone who works in wood or building: a hard trade and not well paid. Jesus learned that trade from Joseph.',
           'In Nazareth, Joseph earned the Holy Family’s bread with his hands. For years the Son of God worked beside him in a village workshop, and so gave dignity to all honest work.',
           'Today we pray for all who work, for those looking for work, for those who work in unjust conditions and for those who can no longer work. Saint Joseph is their patron and intercessor.'],
  'facts': ['Pius XII instituted the feast of Saint Joseph the Worker in 1955.', 'The Gospels call Jesus “the carpenter’s son.”', 'Jesus learned Joseph’s trade in Nazareth.'],
  'book': {'title': 'Saint Joseph the carpenter', 'author': 'Pope Francis, 2022', 'quote': '', 'cite': '', 'note': 'One of Pope Francis’s catecheses on Saint Joseph, devoted to his work as a carpenter and to the dignity of work.'},
  'sources': [FREN],
  'nameNote': 'Joseph comes from the Hebrew “Yosef”: God will add.'},
 'short': {
  'it': ('San Giuseppe Lavoratore', 'Il falegname di Nazaret', 'Oggi fai con cura il tuo lavoro, offrendolo a Dio.', 'Signore, rendi salda l’opera delle nostre mani. Amen.', 'Pio XII istituì la festa nel 1955.', 'Laboriosità'),
  'pt': ('São José Operário', 'O carpinteiro de Nazaré', 'Hoje faz o teu trabalho com cuidado, oferecendo-o a Deus.', 'Senhor, faz prosperar a obra das nossas mãos. Amém.', 'Pio XII instituiu a festa em 1955.', 'Laboriosidade'),
  'fr': ('Saint Joseph travailleur', 'Le charpentier de Nazareth', 'Aujourd’hui, fais ton travail avec soin, en l’offrant à Dieu.', 'Seigneur, consolide l’ouvrage de nos mains. Amen.', 'Pie XII institua la fête en 1955.', 'Ardeur au travail'),
  'de': ('Heiliger Josef der Arbeiter', 'Der Zimmermann von Nazaret', 'Tu heute deine Arbeit sorgfältig und schenke sie Gott.', 'Herr, lass gedeihen das Werk unserer Hände. Amen.', 'Pius XII. führte das Fest 1955 ein.', 'Fleiß'),
  'la': ('Sanctus Ioseph Opifex', 'Faber Nazarenus', 'Hodie opus tuum Deo offer.', 'Opus manuum nostrarum dirige, Domine. Amen.', 'Festum anno MCMLV institutum.', 'Industria')},
 'bookShort': ('Sanctus Ioseph faber', 'Franciscus'),
 'names': {'la': 'Ioseph', 'es': 'José', 'it': 'Giuseppe', 'pt': 'José', 'fr': 'Joseph', 'en': 'Joseph', 'de': 'Josef', 'pl': 'Józef', 'tl': 'Jose', 'sw': 'Yosefu'},
 'feast': k('1 de mayo', 'May 1', '1 maggio', '1 de maio', '1er mai', '1. Mai', 'Kalendis Maiis'),
 'places': [
  {'lat': 32.7022, 'lon': 35.2978, 'year': '10', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nazaret', 'El taller de José, donde trabajó Jesús.'), ('en', 'Nazareth', 'Joseph’s workshop, where Jesus worked.'), ('it', 'Nazaret', 'La bottega di Giuseppe.'), ('pt', 'Nazaré', 'A oficina de José.'), ('fr', 'Nazareth', 'L’atelier de Joseph.'), ('de', 'Nazaret', 'Die Werkstatt Josefs.'), ('la', 'Nazareth', 'Officina Ioseph.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San José Obrero', 'lead': '«Te Ioseph celebrent», «que te celebren, José, los ejércitos del cielo», el himno de su fiesta; «The heavens are telling», «los cielos cuentan la gloria de Dios», de La Creación de Haydn, para la primera lectura sobre la obra de Dios, y «Iste confessor», el himno de los santos confesores.'},
                'en': {'title': 'Music for Saint Joseph the Worker', 'lead': '“Te Ioseph celebrent,” “let the hosts of heaven celebrate you, Joseph,” the hymn of his feast; “The heavens are telling” from Haydn’s Creation, for the first reading on God’s work; and “Iste confessor,” the hymn of holy confessors.'}},
 'hymns': [
  {'title': 'Te Ioseph celebrent', 'lang': 'la', 'sub': k('Himno de San José', 'Hymn of Saint Joseph', 'Inno di san Giuseppe', 'Hino de São José', 'Hymne de saint Joseph', 'Hymnus zum hl. Josef', 'Hymnus'),
   'note': k('El himno de las vísperas de San José, el esposo de María y el carpintero de Nazaret.', 'The hymn of Vespers of Saint Joseph, husband of Mary and carpenter of Nazareth.', '', '', '', '', ''),
   'listen': [listen('Meditation and Hymns', 'chant', 'https://www.youtube.com/watch?v=5owi6_6TbwI')]},
  {'title': 'The heavens are telling · Haydn', 'lang': 'en', 'sub': k('Coro de «La Creación»', 'Chorus from The Creation', 'Coro da La Creazione', 'Coro de A Criação', 'Chœur de La Création', 'Chor aus der Schöpfung', 'Chorus'),
   'note': k('La primera lectura de hoy cuenta la obra de Dios en la creación: el hombre trabaja continuando esa obra.', 'Today’s first reading tells of God’s work in creation: we work by continuing that work.', '', '', '', '', ''),
   'listen': [listen('Bel Canto Company, Greensboro', 'choir', 'https://www.youtube.com/watch?v=fGTl5jFZNUk')]},
  {'title': 'Iste confessor', 'lang': 'la', 'sub': k('Himno de los santos confesores', 'Hymn of holy confessors', 'Inno dei confessori', 'Hino dos confessores', 'Hymne des confesseurs', 'Hymnus der Bekenner', 'Hymnus'),
   'note': k('Para un santo que confesó su fe sin grandes palabras, con una vida fiel y trabajadora.', 'For a saint who confessed his faith without great words, by a faithful, hard-working life.', '', '', '', '', ''),
   'listen': [listen('Pieter Stevens', 'chant', 'https://www.youtube.com/watch?v=bfMy8JDl6Hg')]}],
 'playlistLabel': k('San José Obrero: escucha las tres piezas seguidas', 'Saint Joseph the Worker: play all three pieces', 'San Giuseppe Lavoratore: ascolta tutti i brani', 'São José Operário: ouve todas as peças', 'Saint Joseph travailleur : écoute les trois pièces', 'Hl. Josef der Arbeiter: alle Stücke anhören', 'S. Ioseph Opifex: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'San José, el carpintero', 'paras': [
   'El 12 de enero de 2022, el papa Francisco continuó su serie de catequesis sobre San José y la dedicó a su trabajo de carpintero.',
   'Explica que la palabra griega téktōn que usan los Evangelios abarcaba varios oficios de la madera y la construcción. Era un trabajo duro y mal pagado en la Palestina del siglo I.',
   'Jesús aprendió el oficio de su padre. Por eso la gente de Nazaret se escandalizaba: ¿cómo podía el hijo del carpintero tener tanta sabiduría y hacer milagros? Es el Evangelio de hoy.',
   'El Papa recuerda a los trabajadores de hoy que sufren: la explotación, el trabajo en negro, el trabajo infantil, los accidentes laborales y el desempleo, que tantos sufrieron durante la pandemia.',
   'Dice que el trabajo es parte de la dignidad de la persona: con él nos expresamos, servimos a los demás y nos santificamos. El trabajo es una unción de dignidad, y la Iglesia debe ayudar a devolverle su valor, más allá de la ganancia.',
   'Termina rezando una oración que San Pablo VI dirigió a San José en 1969, pidiendo su protección para los trabajadores y la paz del mundo.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Joseph the carpenter', 'paras': [
   'On January 12, 2022, Pope Francis continued his series of catecheses on Saint Joseph and devoted it to his work as a carpenter.',
   'He explains that the Greek word tekton the Gospels use covered several trades in wood and building. It was hard, poorly paid work in first-century Palestine.',
   'Jesus learned his father’s trade. That is why the people of Nazareth were scandalized: how could the carpenter’s son have such wisdom and work miracles? It is today’s Gospel.',
   'The Pope remembers today’s workers who suffer: exploitation, undeclared work, child labor, workplace accidents and unemployment, which so many suffered during the pandemic.',
   'He says work is part of a person’s dignity: through it we express ourselves, serve others and become holy. Work is an anointing of dignity, and the Church must help restore its value beyond profit.',
   'He closes by praying a prayer Saint Paul VI addressed to Saint Joseph in 1969, asking his protection for workers and for peace in the world.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
