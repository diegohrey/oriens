import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 11 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-11'}
EW = {'label': 'EWTN · St. Theodosius the Cenobiarch (Butler’s Lives of the Saints)', 'url': 'https://www.ewtn.com/catholicism/library/st-theodosius-the-cenobiarch-5897'}
ANT = {'label': 'Athanasius · Life of Antony (New Advent)', 'url': 'https://www.newadvent.org/fathers/2811.htm'}

AM = ('San Teodosio, / dejaste tu tierra / para buscar a Dios en el desierto de Judá, / cerca de Belén. // '
      'Muchos llegaron a tu puerta / y los recibiste a todos: / a los monjes, / a los peregrinos, / a los enfermos, / a los ancianos / y a los que habían perdido la razón. // '
      'En tu casa había lugar / para gentes de muchas lenguas, / y todas rezaban al mismo Dios. / Enséñanos a recibir al que llega / sin preguntar de dónde viene. // '
      'Hoy empieza el tiempo ordinario. / Ayúdanos a vivir con fe / los días sencillos, / el trabajo, / la casa / y la oración de cada día. // '
      'Ruega por los que cuidan enfermos / y por los que trabajan en hospitales y hogares de ancianos. / Que no les falten fuerzas / ni ternura. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Teodosio vivió más de cien años. / Defendió la fe aunque eso le costó el destierro, / y siguió sirviendo con paz. // '
      'Esta noche piensa en un enfermo / o en un anciano que conozcas. / Mañana, / si puedes, / llámalo o visítalo. // '
      'Y pon en manos de Dios / todo lo que hoy hiciste, / lo que salió bien / y lo que quedó pendiente. // '
      'San Teodosio, / ruega por los enfermos / y cuida nuestro descanso. // Amén.')
PR_EN = ('Saint Theodosius, you left your homeland to seek God in the desert of Judea, near Bethlehem. Many came to your door and you welcomed them all: monks, pilgrims, the sick, the elderly and those who had lost their reason. '
         'In your house there was room for people of many languages, and all prayed to the same God. Teach us to welcome whoever comes without asking where they come from. Today Ordinary Time begins. Help us live with faith the simple days, work, home and daily prayer. '
         'Pray for those who care for the sick and for those who work in hospitals and homes for the elderly. May they never lack strength or tenderness. Amen.')

D = {'date': '2027-01-11', 'slug': 'san-teodosio-cenobiarca', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Teodosio el Cenobiarca', 'title': 'Abad en Tierra Santa', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la I semana del tiempo ordinario · se recuerda a San Teodosio, abad',
  'virtue': 'La hospitalidad',
  'gesture': 'Hoy visita o llama a un enfermo o a un anciano que viva solo.',
  'life': ['Teodosio nació en el año 423 en Capadocia, en la actual Turquía. Joven aún, partió hacia Jerusalén. En el camino visitó a San Simeón, el monje que vivía sobre una columna, y en Jerusalén se puso bajo la guía de un santo anciano llamado Longino.',
           'Después vivió en una cueva cerca de Belén. Poco a poco se le unieron discípulos, y construyó un gran monasterio. Por eso lo llaman «cenobiarca»: el padre de los monjes que viven en comunidad.',
           'El monasterio tenía tres casas para los enfermos, los ancianos y los que habían perdido la razón, y cuatro iglesias: tres para los monjes de distintas lenguas y una para los que hacían penitencia. Todos rezaban juntos al mismo Dios.',
           'Cuando el emperador Anastasio quiso imponer una doctrina contraria a la fe, Teodosio se negó a firmarla y fue desterrado. El emperador siguiente lo dejó volver. Partió en el año 529, con ciento cinco años.'],
  'facts': ['Nació en Capadocia en el año 423 y partió en el año 529, con ciento cinco años, según las Vidas de los santos de Butler.', 'Su monasterio, cerca de Belén, tenía casas para enfermos, ancianos y personas que habían perdido la razón.', 'Había cuatro iglesias: tres para monjes de distintas lenguas y una para los que hacían penitencia.'],
  'book': {'title': 'Vida de San Antonio', 'author': 'San Atanasio de Alejandría, hacia 360', 'quote': '', 'cite': '', 'note': 'La biografía del primer gran monje del desierto, que inspiró a generaciones de monjes como Teodosio a dejarlo todo para buscar a Dios.'},
  'sources': [EW, EV],
  'nameNote': '«Teodosio» viene del griego Theodósios, «regalo de Dios».'},
 'en': {'name': 'Saint Theodosius the Cenobiarch', 'title': 'Abbot in the Holy Land', 'prayer': PR_EN,
  'liturgy': 'Monday of the First Week in Ordinary Time · Saint Theodosius, abbot, is remembered',
  'virtue': 'Hospitality',
  'gesture': 'Today visit or call a sick or elderly person who lives alone.',
  'life': ['Theodosius was born in 423 in Cappadocia, in present-day Turkey. Still young, he set out for Jerusalem. On the way he visited Saint Simeon, the monk who lived on a pillar, and in Jerusalem he placed himself under the guidance of a holy old man named Longinus.',
           'Then he lived in a cave near Bethlehem. Little by little disciples joined him, and he built a large monastery. That is why he is called the “Cenobiarch”: the father of monks who live in community.',
           'The monastery had three houses for the sick, the elderly and those who had lost their reason, and four churches: three for monks of different languages and one for those doing penance. All prayed together to the same God.',
           'When Emperor Anastasius tried to impose a doctrine contrary to the faith, Theodosius refused to sign it and was exiled. The next emperor let him return. He went home to God in 529, aged a hundred and five.'],
  'facts': ['He was born in Cappadocia in 423 and died in 529, aged 105, according to Butler’s Lives of the Saints.', 'His monastery near Bethlehem had houses for the sick, the elderly and people who had lost their reason.', 'There were four churches: three for monks of different languages and one for those doing penance.'],
  'book': {'title': 'Life of Antony', 'author': 'Saint Athanasius of Alexandria, around 360', 'quote': 'If you would be perfect, go and sell that you have and give to the poor.', 'cite': 'Life of Antony, 2 (Mt 19:21)', 'note': 'The biography of the first great desert monk, which inspired generations of monks like Theodosius to leave everything to seek God.'},
  'sources': [EW, ANT],
  'nameNote': '“Theodosius” comes from the Greek Theodósios, “gift of God.”'},
 'short': {
  'it': ('San Teodosio il Cenobiarca', 'Abate in Terra Santa', 'Oggi visita o chiama un malato o un anziano che vive solo.', 'San Teodosio, insegnaci ad accogliere tutti e prega per chi cura i malati. Amen.', 'Il suo monastero presso Betlemme accoglieva malati, anziani e pellegrini.', 'L’ospitalità'),
  'pt': ('São Teodósio, o Cenobiarca', 'Abade na Terra Santa', 'Hoje visita ou liga a um doente ou idoso que viva sozinho.', 'São Teodósio, ensina-nos a acolher todos e roga por quem cuida dos doentes. Amém.', 'O seu mosteiro perto de Belém acolhia doentes, idosos e peregrinos.', 'A hospitalidade'),
  'fr': ('Saint Théodose le Cénobiarque', 'Abbé en Terre sainte', 'Aujourd’hui, rends visite ou téléphone à un malade ou à une personne âgée seule.', 'Saint Théodose, apprends-nous à accueillir tous et prie pour ceux qui soignent les malades. Amen.', 'Son monastère près de Bethléem accueillait malades, vieillards et pèlerins.', 'L’hospitalité'),
  'de': ('Heiliger Theodosius der Koinobiarch', 'Abt im Heiligen Land', 'Besuche oder ruf heute einen Kranken oder einen alten Menschen an, der allein lebt.', 'Heiliger Theodosius, lehre uns, alle aufzunehmen, und bitte für alle, die Kranke pflegen. Amen.', 'Sein Kloster bei Betlehem nahm Kranke, Alte und Pilger auf.', 'Gastfreundschaft'),
  'la': ('Sanctus Theodosius Coenobiarcha', 'Abbas in Terra Sancta', 'Hodie aegrotum vel senem visita.', 'Sancte Theodosi, ora pro iis qui aegrotos curant. Amen.', 'Prope Bethlehem monasterium aedificavit.', 'Hospitalitas')},
 'bookShort': ('Vita Antonii', 'S. Athanasius'),
 'names': {'la': 'Theodosius', 'es': 'Teodosio', 'it': 'Teodosio', 'pt': 'Teodósio', 'fr': 'Théodose', 'en': 'Theodosius', 'de': 'Theodosius', 'pl': 'Teodozjusz', 'tl': 'Teodosio', 'sw': 'Teodosi'},
 'feast': k('11 de enero', 'January 11', '11 gennaio', '11 de janeiro', '11 janvier', '11. Januar', 'Die XI Ianuarii'),
 'places': [
  {'lat': 31.7683, 'lon': 35.2137, 'year': 's. V', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Aprende la vida monástica con el anciano Longino.'), ('en', 'Jerusalem', 'Learns monastic life from the elder Longinus.'), ('it', 'Gerusalemme', 'Impara la vita monastica.'), ('pt', 'Jerusalém', 'Aprende a vida monástica.'), ('fr', 'Jérusalem', 'Il apprend la vie monastique.'), ('de', 'Jerusalem', 'Lernt das Mönchsleben.'), ('la', 'Hierosolyma', 'Vitam monasticam discit.')]}},
  {'lat': 31.7110, 'lon': 35.2600, 'year': '529', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Desierto de Judá, cerca de Belén', 'Funda su monasterio con casas para enfermos y ancianos; parte en 529.'), ('en', 'Judean desert, near Bethlehem', 'Founds his monastery with houses for the sick and elderly; goes home to God in 529.'), ('it', 'Deserto di Giuda', 'Fonda il suo monastero.'), ('pt', 'Deserto da Judeia', 'Funda o seu mosteiro.'), ('fr', 'Désert de Judée', 'Il fonde son monastère.'), ('de', 'Wüste Juda', 'Gründet sein Kloster.'), ('la', 'Desertum Iudaeae', 'Monasterium condit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Teodosio', 'lead': 'El Trisagio griego que cantaban los monjes de Tierra Santa, un canto bizantino de Navidad y el saludo a la Virgen de las vísperas de Rajmáninov.'},
                'en': {'title': 'Music for Saint Theodosius', 'lead': 'The Greek Trisagion sung by monks in the Holy Land, a Byzantine Christmas chant and Rachmaninoff’s vespers greeting to the Virgin.'}},
 'hymns': [
  {'title': 'Agios o Theos', 'lang': 'grc', 'sub': k('Trisagio, canto bizantino', 'Trisagion, Byzantine chant', 'Trisagio, canto bizantino', 'Triságio, canto bizantino', 'Trisagion, chant byzantin', 'Trishagion, byzantinischer Gesang', 'Trisagion'),
   'note': k('«Santo Dios, santo fuerte, santo inmortal, ten piedad de nosotros»: el himno que se cantaba en Oriente en tiempos de Teodosio.', '“Holy God, holy mighty, holy immortal, have mercy on us”: the hymn sung in the East in Theodosius’s time.', '', '', '', '', ''),
   'listen': [listen('Celestial Focus', 'chant', 'https://www.youtube.com/watch?v=BaDSm2o-HZk')]},
  {'title': 'Christós gennátai', 'lang': 'grc', 'sub': k('Canon bizantino de Navidad', 'Byzantine Christmas canon', 'Canone bizantino di Natale', 'Cânon bizantino de Natal', 'Canon byzantin de Noël', 'Byzantinischer Weihnachtskanon', 'Canon Byzantinus'),
   'note': k('«Cristo nace, glorifíquenlo»: el canto de Navidad de las Iglesias de Oriente, en la tierra de Belén donde vivió Teodosio.', '“Christ is born, glorify him”: the Christmas chant of the Eastern Churches, in the land of Bethlehem where Theodosius lived.', '', '', '', '', ''),
   'listen': [listen('vagos2006', 'chant', 'https://www.youtube.com/watch?v=ZmPhpt_1o90')]},
  {'title': 'Bogoróditse Dévo · Rajmáninov', 'lang': 'cu', 'sub': k('De las Vísperas, op. 37, 1915', 'From the All-Night Vigil, Op. 37, 1915', 'Dai Vespri, op. 37', 'Das Vésperas, op. 37', 'Des Vêpres, op. 37', 'Aus der Vesper, op. 37', 'Ex Vesperis'),
   'note': k('«Alégrate, Virgen Madre de Dios»: el saludo del ángel en eslavo antiguo, cantado por el coro Tenebrae.', '“Rejoice, O Virgin Mother of God”: the angel’s greeting in Church Slavonic, sung by the Tenebrae choir.', '', '', '', '', ''),
   'listen': [listen('Tenebrae', 'choir', 'https://www.youtube.com/watch?v=Gi0V367U2QA')]}],
 'playlistLabel': k('San Teodosio: escucha las tres piezas seguidas', 'Saint Theodosius: play all three pieces', 'San Teodosio: ascolta tutti i brani', 'São Teodósio: ouve todas as peças', 'Saint Théodose : écoute les trois pièces', 'Heiliger Theodosius: alle Stücke anhören', 'S. Theodosius: omnia audi'),
 'bookDeep': {'links': [ANT | {'lang': 'en'}, EW | {'lang': 'en'}, EV | {'lang': 'es'}],
  'es': {'title': 'Vida de San Antonio, de San Atanasio', 'paras': [
   'San Atanasio, obispo de Alejandría, escribió la Vida de San Antonio hacia el año 360, poco después de la partida del santo. Fue uno de los libros más leídos de la Iglesia antigua y se tradujo muy pronto del griego al latín.',
   'Atanasio la escribió a pedido de monjes de otras tierras que querían conocer cómo había vivido Antonio. Quería ofrecerles un modelo de vida entregada a Dios en la oración, el trabajo y la lucha contra las tentaciones.',
   'La idea central es que Dios llama a cada uno a darlo todo: Antonio oyó en la iglesia el Evangelio «si quieres ser perfecto, vende lo que tienes y dalo a los pobres», y lo tomó al pie de la letra.',
   'El libro cuenta su juventud, sus años de soledad en el desierto de Egipto, las pruebas que sufrió, los discípulos que llegaron y los consejos que daba a quienes lo visitaban. Antonio aparece como un hombre de paz, sereno y lleno de alegría.',
   'Siguen sirviendo dos ideas: que la paz interior nace de confiar en Dios más que en uno mismo; y que la vida sencilla deja espacio para lo esencial.',
   'Encaja con el día de San Teodosio porque libros como este movieron a muchos jóvenes de Oriente a hacerse monjes. Para un cuarto de hora, lee los primeros capítulos, sobre la vocación de Antonio. El texto inglés está gratis en New Advent.']},
  'en': {'title': 'Life of Antony, by Saint Athanasius', 'paras': [
   'Saint Athanasius, bishop of Alexandria, wrote the Life of Antony around 360, shortly after the saint’s passing. It was one of the most widely read books of the early Church and was soon translated from Greek into Latin.',
   'Athanasius wrote it at the request of monks in other lands who wanted to know how Antony had lived. He wanted to offer them a model of a life given to God in prayer, work and the struggle against temptation.',
   'The central idea is that God calls each person to give everything: Antony heard the Gospel read in church, “If you would be perfect, go and sell that you have and give to the poor,” and took it literally.',
   'The book tells of his youth, his years of solitude in the Egyptian desert, the trials he suffered, the disciples who came and the advice he gave his visitors. Antony appears as a man of peace, serene and full of joy.',
   'Two ideas still help: that inner peace is born of trusting God more than oneself; and that a simple life leaves room for what matters.',
   'It fits Saint Theodosius’s day because books like this moved many young people in the East to become monks. For a quarter of an hour, read the first chapters, on Antony’s calling. The English text is free on New Advent.']}}}

if __name__ == '__main__':
    build(D)
