import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/30.html'}
SE = 'https://standardebooks.org/ebooks/g-k-chesterton/the-everlasting-man'
PG = 'https://www.gutenberg.org/ebooks/65688'

AM = ('Niño Jesús, / sigue siendo Navidad. // Que no guardemos tu luz / junto con los adornos. // '
      'Ana, la anciana del templo, / te reconoció en brazos de tu madre / y habló de ti a todos los que esperaban. // '
      'Danos su alegría / y su paciencia: / ella esperó toda la vida / y no se cansó de rezar. // '
      'Quédate en nuestra casa, / en nuestras palabras / y en nuestras manos. / Y acompaña a los que pasan estas fiestas solos, / enfermos / o lejos de su tierra. // '
      'Que en el trabajo de hoy / se note que naciste entre nosotros: / en la paciencia, / en la palabra amable, / en el pan compartido. // '
      'Que todo el año / se parezca un poco a esta noche santa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Chesterton escribió / que en una cueva de Belén / lo más grande del universo cupo en lo más pequeño. // '
      'Dios no llegó con ruido: / llegó como un niño, / de noche, / en un lugar donde nadie lo buscaba. // '
      'Sigue siendo Navidad: / mira esta noche el pesebre / y da gracias por algo pequeño de este día. // '
      'Niño Jesús, / cuida nuestro sueño / y el de los que hoy no tienen techo. / Mañana te volvemos a buscar. // Amén.')
PR_EN = ('Child Jesus, it is still Christmas. May we not pack away your light with the decorations. Anna, the old woman of the temple, recognized you in your mother’s arms '
         'and spoke of you to all who were waiting. Give us her joy and her patience: she waited all her life and never tired of praying. Stay in our home, in our words and in our hands. And be with those who spend these days alone, sick or far from their homeland. '
         'May today’s work show that you were born among us: in patience, in a kind word, in shared bread. May the whole year be a little like this holy night. Amen.')

D = {'date': '2026-12-30', 'slug': 'octava-de-navidad', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Octava de Navidad', 'title': 'Sexto día de la Navidad', 'am': AM, 'pm': PM,
  'liturgy': 'Sexto día de la Octava de Navidad',
  'virtue': 'La paciencia de quien espera a Dios',
  'gesture': 'Hoy deja el pesebre puesto y reza un momento frente a él con alguien de tu casa.',
  'life': ['La Navidad no cabe en un solo día. La Iglesia la celebra durante ocho días seguidos, del 25 de diciembre al 1 de enero, como si fueran una sola fiesta: es la Octava de Navidad. Hoy es el sexto día.',
           'El Evangelio de hoy (Lc 2,36-40) presenta a Ana, una profetisa muy anciana que vivía en el templo de Jerusalén, sirviendo a Dios con ayunos y oraciones. Cuando María y José llevaron al Niño, ella dio gracias a Dios y habló de él a todos los que esperaban la salvación.',
           'Ana es la imagen de quien espera sin cansarse. No se quedó con la noticia: la contó. Y San Lucas termina diciendo que el niño crecía y se fortalecía, lleno de sabiduría, y la gracia de Dios estaba con él.',
           'Estos días entre Navidad y Año Nuevo son una invitación a no guardar demasiado pronto la luz del pesebre. Como escribió Chesterton, en una cueva de Belén lo más grande cupo en lo más pequeño, y eso sigue cambiando el mundo.'],
  'facts': ['La Octava de Navidad va del 25 de diciembre al 1 de enero: ocho días que la liturgia celebra como una sola fiesta.', 'El Evangelio de hoy presenta a Ana, hija de Fanuel, de la tribu de Aser, que reconoció a Jesús en el templo (Lc 2,36-38).', 'G. K. Chesterton publicó El hombre eterno en 1925; una de sus partes se titula «El Dios en la cueva».'],
  'book': {'title': 'El hombre eterno', 'author': 'G. K. Chesterton, 1925', 'quote': '', 'cite': '', 'note': 'Chesterton cuenta la historia de la humanidad y muestra que el nacimiento de Cristo en una cueva de Belén es el centro de todo.'},
  'sources': [EV],
  'nameNote': '«Octava» viene del latín octavus, «octavo»: los ocho días en que la Navidad se celebra como un solo día.'},
 'en': {'name': 'Octave of Christmas', 'title': 'Sixth day of Christmas', 'prayer': PR_EN,
  'liturgy': 'Sixth day within the Octave of Christmas',
  'virtue': 'The patience of one who waits for God',
  'gesture': 'Today leave the nativity scene up and pray a moment before it with someone at home.',
  'life': ['Christmas does not fit into a single day. The Church celebrates it for eight days in a row, from December 25 to January 1, as if they were one feast: the Octave of Christmas. Today is the sixth day.',
           'Today’s Gospel (Lk 2:36-40) presents Anna, a very old prophetess who lived in the temple in Jerusalem, serving God with fasting and prayer. When Mary and Joseph brought the Child, she gave thanks to God and spoke about him to all who were awaiting redemption.',
           'Anna is the image of someone who waits without tiring. She did not keep the news to herself: she told it. And Saint Luke ends by saying that the child grew and became strong, filled with wisdom, and the favor of God was upon him.',
           'These days between Christmas and New Year invite us not to put away the light of the manger too soon. As Chesterton wrote, in a cave in Bethlehem the greatest fit into the smallest, and that still changes the world.'],
  'facts': ['The Christmas Octave runs from December 25 to January 1: eight days the liturgy celebrates as a single feast.', 'Today’s Gospel presents Anna, daughter of Phanuel, of the tribe of Asher, who recognized Jesus in the temple (Lk 2:36-38).', 'G. K. Chesterton published The Everlasting Man in 1925; one of its parts is titled “The God in the Cave.”'],
  'book': {'title': 'The Everlasting Man', 'author': 'G. K. Chesterton, 1925', 'quote': '', 'cite': '', 'note': 'Chesterton tells the story of humanity and shows that Christ’s birth in a cave in Bethlehem is the center of it all.'},
  'sources': [EV],
  'nameNote': '“Octave” comes from the Latin octavus, “eighth”: the eight days in which Christmas is celebrated as one day.'},
 'short': {
  'it': ('Ottava di Natale', 'Sesto giorno di Natale', 'Oggi prega un momento davanti al presepe con qualcuno di casa.', 'Gesù Bambino, è ancora Natale. Resta nella nostra casa, nelle nostre parole e nelle nostre mani. Amen.', 'Otto giorni celebrati come una sola festa; oggi la profetessa Anna riconosce Gesù (Lc 2,36-40).', 'La pazienza di chi aspetta Dio'),
  'pt': ('Oitava de Natal', 'Sexto dia do Natal', 'Hoje reza um momento diante do presépio com alguém de casa.', 'Menino Jesus, ainda é Natal. Fica na nossa casa, nas nossas palavras e nas nossas mãos. Amém.', 'Oito dias celebrados como uma só festa; hoje a profetisa Ana reconhece Jesus (Lc 2,36-40).', 'A paciência de quem espera Deus'),
  'fr': ('Octave de Noël', 'Sixième jour de Noël', 'Aujourd’hui, prie un moment devant la crèche avec quelqu’un de la maison.', 'Enfant Jésus, c’est encore Noël. Reste dans notre maison, dans nos paroles et dans nos mains. Amen.', 'Huit jours célébrés comme une seule fête ; aujourd’hui la prophétesse Anne reconnaît Jésus (Lc 2,36-40).', 'La patience de celui qui attend Dieu'),
  'de': ('Weihnachtsoktav', 'Sechster Weihnachtstag', 'Bete heute mit jemandem aus deinem Haus einen Moment vor der Krippe.', 'Jesuskind, es ist noch Weihnachten. Bleib in unserem Haus, in unseren Worten und in unseren Händen. Amen.', 'Acht Tage, gefeiert wie ein einziges Fest; heute erkennt die Prophetin Hanna Jesus (Lk 2,36-40).', 'Die Geduld dessen, der auf Gott wartet'),
  'la': ('Octava Nativitatis', 'Dies sextus Nativitatis', 'Hodie paulisper ante praesepe ora.', 'Iesu Puer, adhuc Nativitas est. Mane in domo nostra, in verbis et in manibus nostris. Amen.', '«Puer autem crescebat et confortabatur plenus sapientia» (Lc 2,40).', 'Patientia exspectantis Deum')},
 'bookShort': ('The Everlasting Man', 'G. K. Chesterton'),
 'namesTitle': {'es': 'Qué significa «Octava de Navidad»', 'la': 'Quid significet «Octava Nativitatis»', 'en': 'What “Octave of Christmas” means', 'it': 'Che cosa significa «Ottava di Natale»', 'pt': 'O que significa «Oitava de Natal»', 'fr': 'Ce que signifie « Octave de Noël »', 'de': 'Was „Weihnachtsoktav“ bedeutet', 'pl': 'Co znaczy „Oktawa Bożego Narodzenia”', 'tl': 'Ano ang kahulugan ng «Oktaba ng Pasko»', 'sw': 'Maana ya «Oktava ya Noeli»'},
 'names': {'la': 'Octava Nativitatis Domini', 'es': 'Octava de Navidad', 'it': 'Ottava di Natale', 'pt': 'Oitava de Natal', 'fr': 'Octave de Noël', 'en': 'Octave of Christmas', 'de': 'Weihnachtsoktav', 'pl': 'Oktawa Bożego Narodzenia', 'tl': 'Oktaba ng Pasko', 'sw': 'Oktava ya Noeli'},
 'feast': k('30 de diciembre', 'December 30', '30 dicembre', '30 de dezembro', '30 décembre', '30. Dezember', 'Die XXX Decembris'),
 'hymnsIntro': {'es': {'title': 'La música de la Octava', 'lead': 'Un villancico alemán de la época de Lutero y Praetorius, un motete del Siglo de Oro holandés y un villancico de casa en español.'},
                'en': {'title': 'Music for the Octave', 'lead': 'A German carol set by Praetorius, a Dutch Golden Age motet and a Spanish carol sung at home.'}},
 'hymns': [M['2026-12-30'][0],
  {'title': 'Hodie Christus natus est · Sweelinck', 'lang': 'la', 'sub': k('Motete de Jan Pieterszoon Sweelinck, 1619', 'Motet by Jan Pieterszoon Sweelinck, 1619', 'Mottetto di Sweelinck, 1619', 'Moteto de Sweelinck, 1619', 'Motet de Sweelinck, 1619', 'Motette von Sweelinck, 1619', 'Motetus Sweelinckii, MDCXIX'),
   'note': k('«Hoy ha nacido Cristo»: la antífona de las vísperas de Navidad, que el organista de Ámsterdam llenó de aleluyas y alegría.', '“Today Christ is born”: the antiphon of Christmas vespers, which the Amsterdam organist filled with alleluias and joy.', '', '', '', '', ''),
   'latin': ['Hodie Christus natus est,\nhodie Salvator apparuit:\nhodie in terra canunt angeli,\nlaetantur archangeli.'],
   'tr': k(['Hoy ha nacido Cristo,\nhoy ha aparecido el Salvador;\nhoy en la tierra cantan los ángeles\ny se alegran los arcángeles.'], ['Today Christ is born,\ntoday the Savior has appeared;\ntoday the angels sing on earth\nand the archangels rejoice.'], ['Oggi Cristo è nato.'], ['Hoje nasceu Cristo.'], ['Aujourd’hui le Christ est né.'], ['Heute ist Christus geboren.'], ['']),
   'listen': [listen('Choir of the Basilica of the National Shrine', 'choir', 'https://www.youtube.com/watch?v=02LA8MFGfQk')]},
  {'title': 'Los peces en el río', 'lang': 'es', 'sub': k('Villancico popular español', 'Spanish folk carol', 'Canto natalizio spagnolo', 'Cântico popular espanhol', 'Chant de Noël espagnol', 'Spanisches Volksweihnachtslied', 'Cantio popularis Hispanica'),
   'note': k('La Virgen lava pañales y los peces salen a ver a Dios nacido: uno de los villancicos que se cantan en las novenas y en las casas de Colombia.', 'The Virgin washes swaddling clothes and the fish come out to see God newly born: one of the carols sung at novenas and in homes across Colombia.', '', '', '', '', ''),
   'listen': [listen('Coro Voces para la Paz', 'choir', 'https://www.youtube.com/watch?v=tS3iNevA7a4')]}],
 'playlistLabel': k('Octava de Navidad: escucha las tres piezas seguidas', 'Christmas Octave: play all three pieces', 'Ottava di Natale: ascolta tutti i brani', 'Oitava de Natal: ouve todas as peças', 'Octave de Noël : écoute les trois pièces', 'Weihnachtsoktav: alle Stücke anhören', 'Octava: omnia audi'),
 'bookDeep': {'links': [
   {'label': 'The Everlasting Man · Standard Ebooks (libro electrónico gratis, en inglés)', 'lang': 'en', 'url': SE},
   {'label': 'The Everlasting Man · Project Gutenberg', 'lang': 'en', 'url': PG}],
  'es': {'title': 'El hombre eterno, de G. K. Chesterton', 'paras': [
   'El hombre eterno es un ensayo del escritor inglés G. K. Chesterton, publicado en 1925, tres años después de que entrara en la Iglesia católica. Es uno de sus libros más leídos y uno de los que más conversiones ha inspirado.',
   'Nació como respuesta a quienes contaban la historia humana como si Cristo fuera un personaje más, un maestro entre otros. Chesterton quiso mostrar lo contrario: que el hombre es distinto de todo lo demás, y que Cristo es distinto de todos los hombres.',
   'La idea central es que, si se mira la historia con ojos nuevos, se ve que algo único pasó en Belén. Dios no apareció como un rey en un palacio, sino como un niño en una cueva, escondido en lo más pequeño, y desde allí cambió el mundo.',
   'El libro tiene dos partes: la primera habla del ser humano, de las religiones y las culturas antiguas; la segunda habla de Cristo y de la Iglesia. La segunda parte empieza con un capítulo titulado «El Dios en la cueva», uno de los textos más bellos que se han escrito sobre la Navidad.',
   'Siguen sirviendo dos ideas: que la fe cristiana no es aburrida ni vieja, sino una sorpresa que siempre vuelve a empezar; y que la grandeza de Dios se muestra justamente en hacerse pequeño y cercano.',
   'Encaja con estos días de la Octava porque nos ayuda a mirar el pesebre como si fuera la primera vez. Chesterton dice, con humor y asombro, que en esa cueva cabía lo más grande. El libro está libre de derechos en Estados Unidos y se puede leer gratis en inglés.']},
  'en': {'title': 'The Everlasting Man, by G. K. Chesterton', 'paras': [
   'The Everlasting Man is an essay by the English writer G. K. Chesterton, published in 1925, three years after he entered the Catholic Church. It is one of his most widely read books and one that has inspired many conversions.',
   'It was born as a reply to those who told human history as if Christ were just another figure, one teacher among others. Chesterton set out to show the opposite: that man is different from everything else, and that Christ is different from all men.',
   'The central idea is that if we look at history with fresh eyes, we see that something unique happened in Bethlehem. God did not appear as a king in a palace but as a child in a cave, hidden in the smallest of things, and from there he changed the world.',
   'The book has two parts: the first speaks of the human being, of the religions and cultures of antiquity; the second speaks of Christ and the Church. The second part opens with a chapter titled “The God in the Cave,” one of the most beautiful texts ever written about Christmas.',
   'Two ideas still help: that the Christian faith is not dull or old but a surprise that always begins again; and that God’s greatness shows precisely in his becoming small and near.',
   'It fits these days of the Octave because it helps us look at the manger as if for the first time. Chesterton says, with humor and wonder, that the greatest thing fit inside that cave. The book is in the public domain in the United States and can be read free in English: for a quarter of an hour, start with “The God in the Cave.”']}}}

if __name__ == '__main__':
    build(D)
