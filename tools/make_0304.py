import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 4 de marzo de 2027: jueves de la III semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-04'}
VN = {'label': 'Vatican News · San Casimiro, 4 de marzo', 'url': 'https://www.vaticannews.va/es/santos/03/04.html'}
CE = {'label': 'Catholic Encyclopedia · St. Casimir (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/03402a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Casimir (New Advent)', 'url': CE['url']}
JP = {'label': 'Juan Pablo II · Ángelus del 26 de agosto de 1984, en el quinto centenario de San Casimiro (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/angelus/1984/documents/hf_jp-ii_ang_19840826.html'}
CV = {'label': 'Francisco · Christus vivit, exhortación a los jóvenes, 25 de marzo de 2019 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/apost_exhortations/documents/papa-francesco_esortazione-ap_20190325_christus-vivit.html'}
CVEN = {'label': 'Francis · Christus vivit, exhortation to young people, March 25, 2019 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/apost_exhortations/documents/papa-francesco_esortazione-ap_20190325_christus-vivit.html'}

AM = ('San Casimiro, / hijo del rey de Polonia, / creciste en un palacio, / pero tu corazón buscaba otro Reino. // '
      'A los trece años te ofrecieron la corona de Hungría, / y volviste a casa sin ella. / Gobernaste Polonia con justicia / mientras tu padre estaba lejos, / y no te dejaste llevar / por la seducción del poder y del lujo. // '
      'Amabas a la Virgen María, / rezabas de noche, / y ayudabas a los pobres. / Partiste al cielo a los veinticinco años, / y Lituania te llama su patrono. // '
      'Hoy el salmo nos dice: / ojalá escuchéis hoy su voz, / no endurezcáis el corazón. // '
      'Señor, / que hoy escuchemos tu voz, / y que ningún poder ni ningún lujo / nos aparte de ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy Jesús nos dijo: / el que no está conmigo, / está contra mí; / el que no recoge conmigo, / desparrama. // '
      'Esta noche, / antes de dormir, / piensa en una cosa que hoy te alejó de Jesús / y entrégasela. / Y saluda a la Virgen, / como hacía Casimiro cada día, / con un Avemaría sencillo. // '
      'San Casimiro, / ruega por nosotros, / y por los jóvenes que todavía buscan su camino en la vida. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Casimir, son of the king of Poland, you grew up in a palace, but your heart sought another Kingdom. At thirteen you were offered the crown of Hungary, and you came home without it. You governed Poland justly while your father was away, and you were not carried away by the lure of power and luxury. '
         'You loved the Virgin Mary, prayed at night and helped the poor. You went to heaven at twenty-five, and Lithuania calls you its patron. Today the psalm tells us: if today you hear his voice, harden not your hearts. Lord, may we hear your voice today, and may no power or luxury separate us from you. Amen.')

D = {'date': '2027-03-04', 'slug': 'san-casimiro', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Casimiro', 'title': 'Príncipe de Polonia y patrono de Lituania', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la III semana de Cuaresma · Conmemoración de San Casimiro · Jer 7,23-28; Sal 95; Lc 11,14-23',
  'virtue': 'Un corazón libre ante el poder',
  'gesture': 'Hoy reza un Avemaría por un joven que conozcas.',
  'life': ['Casimiro nació en el palacio real de Cracovia el 3 de octubre de 1458. Era el segundo hijo del rey Casimiro IV de Polonia y de la reina Isabel, una princesa austriaca. Creció en la corte, entre maestros y libros, y desde joven se distinguió por su piedad.',
           'A los trece años, un grupo de nobles húngaros descontentos con su rey le ofreció la corona de Hungría. Casimiro aceptó y fue a recibirla, pero la empresa fracasó y tuvo que volver a Polonia. Desde entonces se dedicó a la oración y al servicio.',
           'Cuando su padre se fue a Lituania, Casimiro quedó a cargo del reino, y entre 1481 y 1483 administró Polonia con justicia. Rechazó casarse con la hija del emperador Federico III y no se dejó llevar por la seducción del poder y del lujo. Tenía una gran devoción a la Virgen María y un amor especial por los pobres.',
           'Debilitado por los ayunos, enfermó de los pulmones durante un viaje a Lituania y partió al cielo en Grodno el 4 de marzo de 1484, a los veinticinco años. Fue sepultado en la catedral de Vilna. El papa Adriano VI lo canonizó en 1522, y es patrono de Lituania y de Polonia.'],
  'facts': ['Rechazó la corona de Hungría y un matrimonio con la casa del emperador.', 'Gobernó Polonia entre 1481 y 1483.', 'Su sepulcro está en la catedral de Vilna, en Lituania.'],
  'book': {'title': 'Christus vivit', 'author': 'Francisco, 2019', 'quote': 'Vive Cristo, esperanza nuestra, y Él es la más hermosa juventud de este mundo.', 'cite': 'Christus vivit, 1', 'note': 'La carta del papa Francisco a los jóvenes, con una galería de santos jóvenes como Casimiro.'},
  'sources': [EV, VN, CE, JP, CV],
  'nameNote': '«Casimiro» viene del polaco Kazimierz, un nombre formado con la palabra mir, «paz».'},
 'en': {'name': 'Saint Casimir', 'title': 'Prince of Poland and patron of Lithuania', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Third Week of Lent · Commemoration of Saint Casimir · Jer 7:23-28; Ps 95; Lk 11:14-23',
  'virtue': 'A heart free before power',
  'gesture': 'Today pray a Hail Mary for a young person you know.',
  'life': ['Casimir was born in the royal palace of Kraków on October 3, 1458. He was the second son of King Casimir IV of Poland and Queen Elizabeth, an Austrian princess. He grew up at court, among teachers and books, and from youth he stood out for his piety.',
           'At thirteen, a group of Hungarian nobles unhappy with their king offered him the crown of Hungary. Casimir accepted and went to receive it, but the venture failed and he had to return to Poland. From then on he gave himself to prayer and service.',
           'When his father went to Lithuania, Casimir was left in charge of the kingdom, and from 1481 to 1483 he governed Poland justly. He refused to marry the daughter of Emperor Frederick III and was not carried away by the lure of power and luxury. He had a great devotion to the Virgin Mary and a special love for the poor.',
           'Weakened by fasting, he fell ill with a lung disease on a journey to Lithuania and went to heaven at Grodno on March 4, 1484, at twenty-five. He was buried in the cathedral of Vilnius. Pope Adrian VI canonized him in 1522, and he is patron of Lithuania and Poland.'],
  'facts': ['He refused the crown of Hungary and a marriage into the emperor’s house.', 'He governed Poland from 1481 to 1483.', 'His tomb is in the cathedral of Vilnius, in Lithuania.'],
  'book': {'title': 'Christus vivit', 'author': 'Francis, 2019', 'quote': '', 'cite': '', 'note': 'Pope Francis’s letter to young people, with a gallery of young saints like Casimir.'},
  'sources': [CEEN, CVEN],
  'nameNote': '“Casimir” comes from the Polish Kazimierz, a name built on the word mir, “peace.”'},
 'short': {
  'it': ('San Casimiro', 'Principe di Polonia, patrono della Lituania', 'Oggi prega un’Ave Maria per un giovane.', 'San Casimiro, prega per noi. Amen.', 'Rifiutò il potere per amore di Dio.', 'Un cuore libero'),
  'pt': ('São Casimiro', 'Príncipe da Polónia, padroeiro da Lituânia', 'Hoje reza uma Ave-Maria por um jovem.', 'São Casimiro, rogai por nós. Amém.', 'Recusou o poder por amor a Deus.', 'Um coração livre'),
  'fr': ('Saint Casimir', 'Prince de Pologne, patron de la Lituanie', 'Aujourd’hui, prie un Je vous salue Marie pour un jeune.', 'Saint Casimir, prie pour nous. Amen.', 'Il refusa le pouvoir par amour de Dieu.', 'Un cœur libre'),
  'de': ('Heiliger Kasimir', 'Prinz von Polen, Patron Litauens', 'Bete heute ein Ave Maria für einen jungen Menschen.', 'Heiliger Kasimir, bitte für uns. Amen.', 'Er verzichtete auf Macht aus Liebe zu Gott.', 'Ein freies Herz'),
  'la': ('Sanctus Casimirus', 'Princeps Poloniae, patronus Lituaniae', 'Hodie pro iuvene Ave Maria ora.', 'Sancte Casimire, ora pro nobis. Amen.', 'Potentiam propter Deum reliquit.', 'Cor liberum')},
 'bookShort': ('Christus vivit', 'Franciscus'),
 'names': {'la': 'Casimirus', 'es': 'Casimiro', 'it': 'Casimiro', 'pt': 'Casimiro', 'fr': 'Casimir', 'en': 'Casimir', 'de': 'Kasimir', 'pl': 'Kazimierz', 'tl': 'Casimiro', 'sw': 'Kasimiri'},
 'feast': k('4 de marzo', 'March 4', '4 marzo', '4 de março', '4 mars', '4. März', 'IV Nonas Martias'),
 'places': [
  {'lat': 50.0540, 'lon': 19.9354, 'year': '1458', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cracovia', 'Allí nació, en el palacio real.'), ('en', 'Kraków', 'He was born here, in the royal palace.'), ('it', 'Cracovia', 'Nascita.'), ('pt', 'Cracóvia', 'Nascimento.'), ('fr', 'Cracovie', 'Naissance.'), ('de', 'Krakau', 'Geburtsort.'), ('la', 'Cracovia', 'Natus.')]}},
  {'lat': 54.6858, 'lon': 25.2877, 'year': '1484', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Vilna', 'Su sepulcro, en la catedral.'), ('en', 'Vilnius', 'His tomb, in the cathedral.'), ('it', 'Vilnius', 'Sepolcro.'), ('pt', 'Vilnius', 'Sepulcro.'), ('fr', 'Vilnius', 'Tombeau.'), ('de', 'Vilnius', 'Grab.'), ('la', 'Vilna', 'Sepulcrum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Casimiro', 'lead': 'Un himno mariano que la tradición unió a San Casimiro, «Omni die dic Mariae», en la música del polaco Gorczycki, y el salmo 95 del día, «Venite exsultemus», en canto gregoriano y en la polifonía de William Byrd.'},
                'en': {'title': 'Music for Saint Casimir', 'lead': 'A Marian hymn that tradition linked to Saint Casimir, “Omni die dic Mariae,” set by the Polish composer Gorczycki, and the day’s Psalm 95, “Venite exsultemus,” in Gregorian chant and in William Byrd’s polyphony.'}},
 'hymns': [
  {'title': 'Omni die dic Mariae · Gorczycki', 'lang': 'la', 'sub': k('Himno mariano, música polaca del siglo XVIII', 'Marian hymn, Polish music of the 18th century', 'Inno mariano', 'Hino mariano', 'Hymne marial', 'Marienhymnus', 'Hymnus Marianus'),
   'note': k('«Cada día, alma mía, canta a María». Según la tradición, una copia de este himno se halló junto a Casimiro al abrir su sepulcro; su autor fue un monje medieval.', '“Daily, daily, sing to Mary.” According to tradition, a copy of this hymn was found with Casimir when his tomb was opened; its author was a medieval monk.', '', '', '', '', ''),
   'listen': [listen('Cantus Floridus', 'polyphony', 'https://www.youtube.com/watch?v=I7cXgeF-1Xg')]},
  {'title': 'Venite, exsultemus Domino', 'lang': 'la', 'sub': k('Salmo 95, invitatorio gregoriano', 'Psalm 95, Gregorian invitatory', 'Salmo 95, invitatorio', 'Salmo 95, invitatório', 'Psaume 95, invitatoire', 'Psalm 95, Invitatorium', 'Psalmus XCIV'),
   'note': k('«Venid, aclamemos al Señor»: el salmo responsorial de hoy, que la Iglesia canta cada mañana al empezar la oración.', '“Come, let us sing to the Lord”: today’s responsorial psalm, which the Church sings each morning to begin prayer.', '', '', '', '', ''),
   'listen': [listen('Schola liturgiczna WSD Paulinów', 'chant', 'https://www.youtube.com/watch?v=v8j2jfunun4')]},
  {'title': 'Venite exultemus Domino · Byrd', 'lang': 'la', 'sub': k('Motete sobre el salmo 95', 'Motet on Psalm 95', 'Mottetto sul Salmo 95', 'Motete sobre o Salmo 95', 'Motet sur le psaume 95', 'Motette über Psalm 95', 'Motectum'),
   'note': k('El mismo salmo en la polifonía alegre de William Byrd: una invitación a no endurecer el corazón.', 'The same psalm in William Byrd’s joyful polyphony: an invitation not to harden our hearts.', '', '', '', '', ''),
   'listen': [listen('QuireCleveland', 'choir', 'https://www.youtube.com/watch?v=4V0ryMdQFIQ')]}],
 'playlistLabel': k('San Casimiro: escucha las tres piezas seguidas', 'Saint Casimir: play all three pieces', 'San Casimiro: ascolta tutti i brani', 'São Casimiro: ouve todas as peças', 'Saint Casimir : écoute les trois pièces', 'Heiliger Kasimir: alle Stücke anhören', 'Sanctus Casimirus: omnia audi'),
 'bookDeep': {'links': [CV | {'lang': 'es'}, CVEN | {'lang': 'en'}],
  'es': {'title': 'Christus vivit', 'paras': [
   'El 25 de marzo de 2019 el papa Francisco publicó Christus vivit, una exhortación dirigida a los jóvenes y a todo el Pueblo de Dios, después del Sínodo de los obispos sobre los jóvenes, la fe y el discernimiento vocacional.',
   'Empieza con una frase llena de esperanza: «Vive Cristo, esperanza nuestra, y Él es la más hermosa juventud de este mundo». El Papa escribe como quien habla con un amigo, sin rodeos.',
   'El primer capítulo recorre lo que dice la Biblia sobre los jóvenes, y el segundo presenta a Jesús siempre joven. En ese capítulo hay una galería de santos jóvenes, de San Francisco de Asís a Santa Teresa del Niño Jesús.',
   'El tercer capítulo se titula «Ustedes son el ahora de Dios», y el cuarto anuncia lo esencial: Dios te ama, Cristo te salva, y está vivo.',
   'Los últimos capítulos hablan de los caminos de la juventud, de la pastoral con los jóvenes, de la vocación y del discernimiento.',
   'San Casimiro no aparece en la lista, pero podría estar en ella: un joven príncipe que, a los veinticinco años, ya había elegido a Dios por encima del poder.',
   'El texto está gratis en la página del Vaticano. Los párrafos sobre los santos jóvenes se leen en un cuarto de hora.']},
  'en': {'title': 'Christus vivit', 'paras': [
   'On March 25, 2019, Pope Francis published Christus vivit, an exhortation addressed to young people and to the whole People of God, after the Synod of Bishops on young people, the faith and vocational discernment.',
   'It begins with a sentence full of hope: Christ is alive, he is our hope, and he is the youngest and most beautiful of this world. The Pope writes as one who talks with a friend, plainly.',
   'The first chapter goes through what the Bible says about young people, and the second presents Jesus, ever young. That chapter holds a gallery of young saints, from Saint Francis of Assisi to Saint Thérèse of the Child Jesus.',
   'The third chapter is titled “You are the now of God,” and the fourth announces the essentials: God loves you, Christ saves you, and he is alive.',
   'The last chapters speak of the paths of youth, of ministry with young people, of vocation and discernment.',
   'Saint Casimir is not on the list, but he could be: a young prince who, at twenty-five, had already chosen God above power.',
   'The text is free on the Vatican website, in English and Spanish. The paragraphs on the young saints can be read in a quarter of an hour.']}}}

if __name__ == '__main__':
    build(D)
