import json, os, sys, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día (1 Jn 2,3-11 · Lc 2,22-35)', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/29.html'}
EWTN = {'label': 'EWTN · Santo Tomás Becket', 'url': 'https://www.ewtn.com/es/catolicismo/santos/tomas-becket-15096'}
NA = {'label': 'Catholic Encyclopedia · St. Thomas Becket (New Advent)', 'url': 'https://www.newadvent.org/cathen/14676a.htm'}
GRIM = {'label': 'Edward Grim · The Murder of Thomas Becket (Fordham, Medieval Sourcebook)', 'url': 'https://sourcebooks.web.fordham.edu/source/Grim-becket.asp'}

AM = ('Santo Tomás Becket, / tú elegiste a Dios / antes que la comodidad del poder. // '
      'Fuiste amigo del rey / y lo tenías todo. / Pero cuando te hicieron pastor, / aprendiste a orar, / a ayunar / y a servir a los pobres. // '
      'Y en tu catedral, / al caer la tarde, / entregaste la vida por la Iglesia. // '
      'Ruega por los que gobiernan / y por los que tienen que decir la verdad / aunque les cueste. / Ruega también por nuestros obispos y sacerdotes, / para que sean buenos pastores. // '
      'Danos un corazón firme / y una conciencia limpia. // '
      'Que hoy no cambiemos la verdad / por un aplauso, / ni la fe / por un poco de comodidad. // '
      'Seguimos en Navidad: / que el Niño de Belén / nos haga valientes. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El poeta Eliot escribió un drama sobre Tomás Becket: / un hombre que eligió a Dios / aunque le costó la vida. // '
      'A la hora de vísperas, / en su catedral, / Tomás no quiso que cerraran las puertas: / la casa de Dios / no es una fortaleza. // '
      'Pide esta noche / una conciencia en paz / y la valentía de hacer lo correcto. // '
      'Señor, / que nuestra casa también tenga la puerta abierta / para el que llega cansado. // Amén.')
PR_EN = ('Saint Thomas Becket, you chose God over the comfort of power. You were the king’s friend and had everything. But when you were made a shepherd, '
         'you learned to pray, to fast and to serve the poor. And in your cathedral, as evening fell, you gave your life for the Church. Pray for those who govern '
         'and for those who must tell the truth even when it costs them. Pray also for our bishops and priests, that they may be good shepherds. Give us a firm heart and a clean conscience. May we not trade the truth for applause today, '
         'nor our faith for a little comfort. It is still Christmas: may the Child of Bethlehem make us brave. Amen.')

h0 = copy.deepcopy(M['2026-12-29'][0])
h0['lang'] = 'la'
h0['note']['es'] = 'Dos voces cantan a la vez dos textos: una alaba a Tomás Becket, «joya de Canterbury», que entregó la vida en su catedral; la otra, a otro Tomás, un monje de Dover.'
h0['note']['en'] = 'Two voices sing two texts at once: one praises Thomas Becket, “jewel of Canterbury,” who gave his life in his cathedral; the other, another Thomas, a monk of Dover.'

D = {'date': '2026-12-29', 'slug': 'santo-tomas-becket', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santo Tomás Becket', 'title': 'Arzobispo de Canterbury y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Quinto día de la Octava de Navidad · memoria libre de Santo Tomás Becket, obispo y mártir',
  'virtue': 'La fortaleza de una conciencia recta',
  'gesture': 'Hoy di la verdad con amabilidad en algo donde te sería más cómodo callar.',
  'life': ['Tomás nació en Londres hacia 1118, hijo de una familia de comerciantes. Trabajó al servicio del arzobispo de Canterbury y llegó a ser canciller del rey Enrique II de Inglaterra, su gran amigo: un hombre brillante, rico y poderoso.',
           'En 1162 el rey quiso que fuera arzobispo de Canterbury, pensando que así tendría a la Iglesia de su lado. Tomás fue ordenado sacerdote y consagrado obispo, y cambió de vida: rezaba, ayunaba, servía a los pobres y defendía la libertad de la Iglesia frente al poder del rey.',
           'La amistad se rompió. Tomás pasó seis años en el exilio, en Francia. A comienzos de diciembre de 1170 volvió a Canterbury, y el 29 de diciembre, a la hora de vísperas, cuatro caballeros del rey le quitaron la vida dentro de su catedral. Según el relato de Edward Grim, que estaba a su lado, dijo que estaba dispuesto a dar la vida por el nombre de Jesús y por la defensa de la Iglesia.',
           'El papa Alejandro III lo declaró santo en 1173, apenas tres años después. Su tumba se volvió uno de los grandes lugares de peregrinación de Europa, y el mismo rey Enrique hizo penitencia pública. Su fiesta cae en la Octava de Navidad, junto a los otros testigos del Niño de Belén.'],
  'facts': ['Fue consagrado obispo el 3 de junio de 1162, un día después de ser ordenado sacerdote.', 'El papa Alejandro III lo canonizó en 1173, tres años después de su martirio.', 'Su santuario de Canterbury fue destruido en 1538, por orden del rey Enrique VIII.'],
  'book': {'title': 'Asesinato en la catedral', 'author': 'T. S. Eliot, 1935', 'quote': '', 'cite': '', 'note': 'El drama en verso que el poeta T. S. Eliot escribió para el festival de la catedral de Canterbury: los últimos días de Tomás y sus tentaciones.'},
  'sources': [EV, EWTN, GRIM],
  'nameNote': '«Tomás» viene del arameo Te’oma, «gemelo», como el apóstol Tomás, llamado Dídimo (Jn 11,16).'},
 'en': {'name': 'Saint Thomas Becket', 'title': 'Archbishop of Canterbury and martyr', 'prayer': PR_EN,
  'liturgy': 'Fifth day of the Christmas Octave · optional memorial of Saint Thomas Becket, bishop and martyr',
  'virtue': 'The fortitude of an upright conscience',
  'gesture': 'Today tell the truth kindly in something where it would be easier to stay silent.',
  'life': ['Thomas was born in London around 1118 into a merchant family. He served the Archbishop of Canterbury and became chancellor to King Henry II of England, his close friend: a brilliant, wealthy and powerful man.',
           'In 1162 the king wanted him to be Archbishop of Canterbury, thinking that this would keep the Church on his side. Thomas was ordained priest and consecrated bishop, and his life changed: he prayed, fasted, served the poor and defended the freedom of the Church against the king’s power.',
           'The friendship broke. Thomas spent six years in exile in France. In early December 1170 he returned to Canterbury, and on December 29, at the hour of vespers, four of the king’s knights took his life inside his cathedral. According to Edward Grim, who stood beside him, he said: “For the name of Jesus and the protection of the church I am ready to embrace death.”',
           'Pope Alexander III declared him a saint in 1173, only three years later. His tomb became one of the great pilgrimage places of Europe, and King Henry himself did public penance. His feast falls in the Christmas Octave, beside the other witnesses of the Child of Bethlehem.'],
  'facts': ['He was consecrated bishop on June 3, 1162, the day after his ordination to the priesthood.', 'Pope Alexander III canonized him in 1173, three years after his martyrdom.', 'His shrine at Canterbury was destroyed in 1538 on the orders of King Henry VIII.'],
  'book': {'title': 'Murder in the Cathedral', 'author': 'T. S. Eliot, 1935', 'quote': '', 'cite': '', 'note': 'The verse drama T. S. Eliot wrote for the Canterbury Cathedral festival: Thomas’s last days and his temptations.'},
  'sources': [NA, GRIM],
  'nameNote': '“Thomas” comes from the Aramaic Te’oma, “twin,” like the apostle Thomas, called Didymus (Jn 11:16).'},
 'short': {
  'it': ('San Tommaso Becket', 'Arcivescovo di Canterbury e martire', 'Oggi di’ la verità con gentilezza, anche se sarebbe più comodo tacere.', 'San Tommaso Becket, tu hai scelto Dio prima della comodità del potere. Donaci un cuore saldo e una coscienza pulita. Amen.', 'Cancelliere e amico del re, poi arcivescovo: diede la vita nella sua cattedrale il 29 dicembre 1170.', 'La fortezza di una coscienza retta'),
  'pt': ('São Tomás Becket', 'Arcebispo de Cantuária e mártir', 'Hoje diz a verdade com amabilidade, mesmo quando seria mais cómodo calar.', 'São Tomás Becket, tu escolheste Deus antes do conforto do poder. Dá-nos um coração firme e uma consciência limpa. Amém.', 'Chanceler e amigo do rei, depois arcebispo: deu a vida na sua catedral a 29 de dezembro de 1170.', 'A fortaleza de uma consciência reta'),
  'fr': ('Saint Thomas Becket', 'Archevêque de Cantorbéry et martyr', 'Aujourd’hui, dis la vérité avec douceur, là où il serait plus confortable de te taire.', 'Saint Thomas Becket, tu as choisi Dieu plutôt que le confort du pouvoir. Donne-nous un cœur ferme et une conscience pure. Amen.', 'Chancelier et ami du roi, puis archevêque : il donna sa vie dans sa cathédrale le 29 décembre 1170.', 'La force d’une conscience droite'),
  'de': ('Heiliger Thomas Becket', 'Erzbischof von Canterbury und Märtyrer', 'Sag heute freundlich die Wahrheit, wo Schweigen bequemer wäre.', 'Heiliger Thomas Becket, du hast Gott der Bequemlichkeit der Macht vorgezogen. Schenke uns ein festes Herz und ein reines Gewissen. Amen.', 'Kanzler und Freund des Königs, dann Erzbischof: er gab am 29. Dezember 1170 in seiner Kathedrale sein Leben.', 'Die Stärke eines aufrechten Gewissens'),
  'la': ('Sanctus Thomas Becket', 'Archiepiscopus Cantuariensis et martyr', 'Hodie veritatem benigne dic, ubi tacere commodius esset.', 'Sancte Thoma, Deum praetulisti commodis potestatis. Da nobis cor firmum et conscientiam puram. Amen.', 'Die XXIX Decembris MCLXX in ecclesia sua cathedrali vitam pro Ecclesia dedit.', 'Fortitudo rectae conscientiae')},
 'bookShort': ('Murder in the Cathedral', 'T. S. Eliot'),
 'names': {'la': 'Thomas Cantuariensis', 'es': 'Tomás Becket · Tomás de Canterbury', 'it': 'Tommaso Becket', 'pt': 'Tomás Becket', 'fr': 'Thomas Becket', 'en': 'Thomas Becket · Thomas of Canterbury', 'de': 'Thomas Becket', 'pl': 'Tomasz Becket', 'tl': 'Tomas Becket', 'sw': 'Thomas Becket'},
 'feast': k('29 de diciembre', 'December 29', '29 dicembre', '29 de dezembro', '29 décembre', '29. Dezember', 'Die XXIX Decembris'),
 'places': [
  {'lat': 51.5074, 'lon': -0.1278, 'year': 'c. 1118', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Londres', 'Nace en una familia de comerciantes.'), ('en', 'London', 'Born into a merchant family.'), ('it', 'Londra', 'Nasce in una famiglia di mercanti.'), ('pt', 'Londres', 'Nasce numa família de comerciantes.'), ('fr', 'Londres', 'Naît dans une famille de marchands.'), ('de', 'London', 'Geboren in einer Kaufmannsfamilie.'), ('la', 'Londinium', 'Nascitur.')]}},
  {'lat': 47.9097, 'lon': 3.7128, 'year': '1164', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Pontigny', 'Vive en el exilio en esta abadía cisterciense de Francia.'), ('en', 'Pontigny', 'Lives in exile at this Cistercian abbey in France.'), ('it', 'Pontigny', 'In esilio in questa abbazia cistercense.'), ('pt', 'Pontigny', 'No exílio nesta abadia cisterciense.'), ('fr', 'Pontigny', 'En exil dans cette abbaye cistercienne.'), ('de', 'Pontigny', 'Im Exil in dieser Zisterzienserabtei.'), ('la', 'Pontiniacum', 'In exsilio.')]}},
  {'lat': 51.2798, 'lon': 1.0828, 'year': '1170', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Canterbury', 'Arzobispo desde 1162; entrega la vida en su catedral el 29 de diciembre de 1170.'), ('en', 'Canterbury', 'Archbishop from 1162; gives his life in his cathedral on December 29, 1170.'), ('it', 'Canterbury', 'Dà la vita nella sua cattedrale.'), ('pt', 'Cantuária', 'Dá a vida na sua catedral.'), ('fr', 'Cantorbéry', 'Donne sa vie dans sa cathédrale.'), ('de', 'Canterbury', 'Gibt sein Leben in seiner Kathedrale.'), ('la', 'Cantuaria', 'Vitam in ecclesia cathedrali dat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santo Tomás Becket', 'lead': 'Un motete inglés del siglo XIV escrito en su honor, el canto del Buen Pastor que da la vida y un villancico para seguir en Navidad.'},
                'en': {'title': 'Music for Saint Thomas Becket', 'lead': 'A fourteenth-century English motet in his honor, the chant of the Good Shepherd who lays down his life, and a carol to stay in Christmas.'}},
 'hymns': [h0,
  {'title': 'Ego sum pastor bonus', 'lang': 'la', 'sub': k('Antífona de comunión en canto gregoriano', 'Gregorian communion antiphon', 'Antifona di comunione, canto gregoriano', 'Antífona de comunhão, canto gregoriano', 'Antienne de communion, chant grégorien', 'Communio, Gregorianischer Choral', 'Antiphona ad communionem'),
   'note': k('«Yo soy el buen pastor»: las palabras de Jesús (Jn 10) que Tomás vivió hasta el final, como pastor que da la vida por sus ovejas.', '“I am the good shepherd”: the words of Jesus (Jn 10) that Thomas lived to the end, as a shepherd who lays down his life for his sheep.', '', '', '', '', ''),
   'latin': ['Ego sum pastor bonus, alleluia:\net cognosco oves meas,\net cognoscunt me meae, alleluia.'],
   'tr': k(['Yo soy el buen pastor, aleluya:\nconozco a mis ovejas\ny las mías me conocen, aleluya.'], ['I am the good shepherd, alleluia:\nI know my sheep,\nand mine know me, alleluia.'], ['Io sono il buon pastore, alleluia.'], ['Eu sou o bom pastor, aleluia.'], ['Je suis le bon pasteur, alléluia.'], ['Ich bin der gute Hirte, Halleluja.'], ['']),
   'listen': [listen('Monjes benedictinos de Kansas (KansasMonks)', 'chant', 'https://www.youtube.com/watch?v=eM7G9XKmpYM')]},
  {'title': 'In dulci jubilo', 'lang': 'la', 'sub': k('Villancico alemán y latino, siglo XIV', 'German-Latin carol, 14th century', 'Canto natalizio tedesco e latino, XIV secolo', 'Cântico alemão e latino, século XIV', 'Chant de Noël allemand et latin, XIVᵉ siècle', 'Deutsch-lateinisches Weihnachtslied, 14. Jahrhundert', 'Cantio natalicia saeculi XIV'),
   'note': k('Seguimos en la Octava de Navidad: un villancico de la misma época que el motete de Becket, que mezcla alemán y latín para cantar la alegría del Niño.', 'We are still in the Christmas Octave: a carol from the same age as the Becket motet, mixing German and Latin to sing the joy of the Child.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=LoRaL3m2xt8')]}],
 'playlistLabel': k('Santo Tomás Becket: escucha las tres piezas seguidas', 'Saint Thomas Becket: play all three pieces', 'San Tommaso Becket: ascolta tutti i brani', 'São Tomás Becket: ouve todas as peças', 'Saint Thomas Becket : écoute les trois pièces', 'Hl. Thomas Becket: alle Stücke anhören', 'S. Thomas Becket: omnia audi'),
 'bookDeep': {'links': [
   EWTN | {'lang': 'es'}, GRIM | {'lang': 'en'}, NA | {'lang': 'en'}],
  'es': {'title': 'Asesinato en la catedral, de T. S. Eliot', 'paras': [
   'Asesinato en la catedral es un drama en verso del poeta T. S. Eliot, estrenado en 1935 en la sala capitular de la catedral de Canterbury, a pocos pasos del lugar donde Tomás entregó la vida. Eliot, poeta nacido en Estados Unidos y bautizado en la Iglesia de Inglaterra, lo escribió por encargo del festival de la catedral.',
   'La obra no cuenta toda la vida de Tomás: empieza cuando vuelve del exilio, en diciembre de 1170, y termina con su martirio. Todo pasa en pocos días y en un solo lugar, como en las tragedias antiguas.',
   'La idea central es una pregunta: por qué se hace el bien. A Tomás lo visitan cuatro tentadores. Los primeros le ofrecen placer, poder y alianzas políticas; el último, el más peligroso, le propone ser mártir para ganar gloria. Tomás descubre que la peor traición es hacer lo correcto por una razón equivocada, y se entrega solo a la voluntad de Dios.',
   'Está hecha en dos partes, separadas por un interludio que es un sermón de Navidad: Tomás predica en su catedral la mañana del 25 de diciembre y habla de la paz de Cristo y de los mártires. Un coro de mujeres pobres de Canterbury acompaña toda la obra con su miedo y su fe.',
   'Dos o tres ideas siguen sirviendo: que las tentaciones más finas se disfrazan de cosas buenas; que la santidad es dejar que Dios decida; y que la Iglesia no debe convertirse en una fortaleza cerrada, sino quedar con las puertas abiertas.',
   'Encaja con el día de hoy porque la Iglesia celebra a Tomás en la Octava de Navidad, y el mismo Eliot puso en el centro de la obra un sermón de Navidad: el Niño de Belén y el mártir de Canterbury hablan de la misma paz, que no es la del mundo.',
   'El drama todavía tiene derechos de autor y no se puede leer gratis en línea; se consigue en bibliotecas y librerías. Para un cuarto de hora gratis: lee el relato de Edward Grim, que estaba al lado de Tomás aquella tarde (en inglés), o la vida del santo en EWTN.']},
  'en': {'title': 'Murder in the Cathedral, by T. S. Eliot', 'paras': [
   'Murder in the Cathedral is a verse drama by the poet T. S. Eliot, first performed in 1935 in the chapter house of Canterbury Cathedral, a few steps from where Thomas gave his life. Eliot, an American-born poet baptized in the Church of England, wrote it for the cathedral festival.',
   'The play does not tell Thomas’s whole life: it begins when he returns from exile in December 1170 and ends with his martyrdom. Everything happens in a few days and in one place, as in the ancient tragedies.',
   'The central idea is a question: why do we do good? Thomas is visited by four tempters. The first offer pleasure, power and political alliances; the last, the most dangerous, suggests he become a martyr for glory. Thomas discovers that the worst betrayal is to do the right thing for the wrong reason, and gives himself only to the will of God.',
   'It is built in two parts, separated by an interlude that is a Christmas sermon: Thomas preaches in his cathedral on the morning of December 25 about the peace of Christ and the martyrs. A chorus of poor women of Canterbury accompanies the whole play with their fear and their faith.',
   'Two or three ideas still help: that the subtlest temptations come dressed as good things; that holiness is letting God decide; and that the Church must not become a closed fortress but keep its doors open.',
   'It fits today because the Church keeps Thomas’s feast in the Christmas Octave, and Eliot himself placed a Christmas sermon at the center of the play: the Child of Bethlehem and the martyr of Canterbury speak of the same peace, which is not the world’s.',
   'The play is still under copyright and cannot be read free online; it can be found in libraries and bookshops. For a free quarter of an hour: read Edward Grim’s account (he stood beside Thomas that evening) or the Catholic Encyclopedia’s life of the saint.']}}}

if __name__ == '__main__':
    build(D)
