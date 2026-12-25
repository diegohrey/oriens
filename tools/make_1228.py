import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día (1 Jn 1,5–2,2 · Mt 2,13-18)', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/28.html'}
CAL = {'label': 'EWTN Noticias · Calendario litúrgico de diciembre de 2026', 'url': 'https://www.ewtnnews.com/es/eventos/calendario-liturgico-diciembre-2026'}
EVI_ES = 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_25031995_evangelium-vitae.html'
EVI_EN = 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_25031995_evangelium-vitae.html'

AM = ('Señor, / hoy recordamos a los niños de Belén / que partieron sin saber por qué. // '
      'Eran pequeños, / no sabían hablar, / y ya dieron testimonio de Jesús. // '
      'Te encomendamos a todos los niños / que sufren la guerra, / el hambre, / el abandono. // '
      'Te encomendamos también a los niños de nuestra ciudad / que trabajan en la calle / o duermen sin abrigo. // '
      'Te encomendamos a los papás que lloran a un hijo. // '
      'Que ningún niño sea olvidado / y que todos encuentren brazos que los cuiden. // '
      'Danos ojos para ver al niño que tenemos cerca, / manos para cuidarlo / y voz para defender su vida. // '
      'Y a los que esperan un hijo, / dales alegría y valor. // '
      'Santos Inocentes, / rueguen por nosotros. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Juan Pablo Segundo escribió / que toda vida humana es sagrada, / sobre todo la más frágil. // '
      'Esta noche rezamos por los niños que no pueden dormir / por el miedo, / el hambre / o la guerra. // '
      'Y por los niños que esperan nacer, / y por sus mamás. // '
      'Te pedimos también por los papás / que hoy lloran a un hijo: / consuélalos como solo tú sabes. // '
      'Que ningún niño se duerma hoy / sin que alguien lo arrope. // '
      'Cuídalos, Señor. // Amén.')
PR_EN = ('Lord, today we remember the children of Bethlehem who went home to you without knowing why. They were little, they could not speak, '
         'and already they bore witness to Jesus. We entrust to you all children who suffer war, hunger and abandonment. We also entrust to you the children of our city who work in the street or sleep without shelter. We entrust to you the parents who mourn a child. '
         'May no child be forgotten, and may every child find arms to care for them. Give us eyes to see the child near us, hands to care for them and a voice to defend their life. '
         'And to those expecting a child, give joy and courage. Holy Innocents, pray for us. Amen.')

D = {'date': '2026-12-28', 'slug': 'santos-inocentes', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Santos Inocentes', 'title': 'Mártires de Belén', 'am': AM, 'pm': PM,
  'liturgy': 'Fiesta de los Santos Inocentes, mártires · cuarto día de la Octava de Navidad',
  'virtue': 'El cuidado de los más pequeños',
  'gesture': 'Hoy haz algo concreto por un niño: llama a un ahijado, ayuda a una mamá cansada o apoya una obra que cuide a niños.',
  'life': ['El Evangelio de hoy (Mt 2,13-18) cuenta que un ángel avisó en sueños a José y que la Sagrada Familia huyó a Egipto. El rey Herodes, al ver que los magos no volvían, mandó acabar con los niños de Belén y sus alrededores, de dos años para abajo.',
           'San Mateo recuerda entonces las palabras del profeta Jeremías: «En Ramá se oyó una voz, llanto y gran lamento: es Raquel, que llora a sus hijos» (Mt 2,18). Es el dolor de todas las madres que pierden a un hijo.',
           'La Iglesia celebra a estos niños como mártires desde los primeros siglos. La oración de la Misa de hoy dice que dieron testimonio de Cristo no con palabras, sino con su vida entregada: partieron en lugar de Jesús, antes de poder conocerlo.',
           'En medio de la alegría de la Navidad, esta fiesta nos pide mirar a los niños que hoy sufren por la violencia, el hambre o el abandono, y a los que esperan nacer. Cuidarlos es una manera de recibir al Niño de Belén.'],
  'facts': ['Según San Mateo, Herodes ordenó matar a los niños de Belén y de sus alrededores de dos años para abajo (Mt 2,16).', 'La liturgia de hoy usa el color rojo, el de los mártires.', 'En muchos países de habla hispana, como Colombia, el 28 de diciembre se llama popularmente «Día de los Inocentes» y se acostumbra hacer bromas, las «inocentadas».'],
  'book': {'title': 'Evangelium vitae', 'author': 'Juan Pablo II, 1995', 'quote': '', 'cite': '', 'note': 'La encíclica de Juan Pablo II sobre el valor de toda vida humana, desde que empieza hasta que termina, y sobre la tarea de cuidarla.'},
  'sources': [EV, CAL],
  'nameNote': '«Inocentes» no es el nombre de una persona: son los niños de Belén, sin culpa, que la Iglesia honra como mártires.'},
 'en': {'name': 'The Holy Innocents', 'title': 'Martyrs of Bethlehem', 'prayer': PR_EN,
  'liturgy': 'Feast of the Holy Innocents, martyrs · fourth day of the Christmas Octave',
  'virtue': 'Care for the littlest ones',
  'gesture': 'Today do something concrete for a child: call a godchild, help a tired mother or support a work that cares for children.',
  'life': ['Today’s Gospel (Mt 2:13-18) tells that an angel warned Joseph in a dream and the Holy Family fled into Egypt. King Herod, seeing that the magi did not return, ordered the killing of the boys of Bethlehem and its surroundings two years old and under.',
           'Saint Matthew then recalls the words of the prophet Jeremiah: “A voice was heard in Ramah, sobbing and loud lamentation; Rachel weeping for her children” (Mt 2:18). It is the grief of every mother who loses a child.',
           'The Church has honored these children as martyrs since the early centuries. Today’s prayer at Mass says they bore witness to Christ not by speaking but by the life they gave: they went home to God in Jesus’s place, before they could know him.',
           'In the middle of Christmas joy, this feast asks us to look at the children who suffer today from violence, hunger or abandonment, and at those waiting to be born. Caring for them is a way of welcoming the Child of Bethlehem.'],
  'facts': ['According to Saint Matthew, Herod ordered the killing of the boys of Bethlehem and its surroundings two years old and under (Mt 2:16).', 'Today’s liturgy uses red, the color of martyrs.', 'In many Spanish-speaking countries, such as Colombia, December 28 is popularly called “Day of the Innocents,” with practical jokes known as “inocentadas.”'],
  'book': {'title': 'Evangelium vitae', 'author': 'Saint John Paul II, 1995', 'quote': 'Man is called to a fullness of life which far exceeds the dimensions of his earthly existence', 'cite': 'Evangelium vitae, 2', 'note': 'Saint John Paul II’s encyclical on the value of every human life, from its beginning to its end, and on the task of caring for it.'},
  'sources': [CAL],
  'nameNote': '“Innocents” is not a person’s name: they are the blameless children of Bethlehem, honored by the Church as martyrs.'},
 'short': {
  'it': ('Santi Innocenti', 'Martiri di Betlemme', 'Oggi fai qualcosa di concreto per un bambino.', 'Signore, ti affidiamo tutti i bambini che soffrono la guerra, la fame e l’abbandono. Che nessun bambino sia dimenticato. Amen.', 'I bambini di Betlemme che Erode volle eliminare (Mt 2,16): la Chiesa li onora come martiri.', 'La cura dei più piccoli'),
  'pt': ('Santos Inocentes', 'Mártires de Belém', 'Hoje faz algo concreto por uma criança.', 'Senhor, confiamos-te todas as crianças que sofrem a guerra, a fome e o abandono. Que nenhuma criança seja esquecida. Amém.', 'As crianças de Belém que Herodes quis eliminar (Mt 2,16): a Igreja honra-as como mártires.', 'O cuidado dos mais pequenos'),
  'fr': ('Saints Innocents', 'Martyrs de Bethléem', 'Aujourd’hui, fais quelque chose de concret pour un enfant.', 'Seigneur, nous te confions tous les enfants qui souffrent de la guerre, de la faim et de l’abandon. Qu’aucun enfant ne soit oublié. Amen.', 'Les enfants de Bethléem qu’Hérode voulut éliminer (Mt 2,16) : l’Église les honore comme martyrs.', 'Le soin des plus petits'),
  'de': ('Unschuldige Kinder', 'Märtyrer von Betlehem', 'Tu heute etwas Konkretes für ein Kind.', 'Herr, wir vertrauen dir alle Kinder an, die unter Krieg, Hunger und Verlassenheit leiden. Kein Kind soll vergessen werden. Amen.', 'Die Kinder von Betlehem, die Herodes beseitigen ließ (Mt 2,16): die Kirche ehrt sie als Märtyrer.', 'Die Sorge um die Kleinsten'),
  'la': ('Sancti Innocentes', 'Martyres Bethlehemitici', 'Hodie aliquid pro puero fac.', 'Domine, tibi commendamus omnes pueros qui bellum, famem et derelictionem patiuntur. Nullus puer obliviscatur. Amen.', '«Vox in Rama audita est, ploratus et ululatus multus» (Mt 2,18).', 'Cura minimorum')},
 'bookShort': ('Evangelium vitae', 'S. Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «Santos Inocentes»', 'la': 'Quid significet «Sancti Innocentes»', 'en': 'What “Holy Innocents” means', 'it': 'Che cosa significa «Santi Innocenti»', 'pt': 'O que significa «Santos Inocentes»', 'fr': 'Ce que signifie « Saints Innocents »', 'de': 'Was „Unschuldige Kinder“ bedeutet', 'pl': 'Co znaczy „Święci Młodziankowie”', 'tl': 'Ano ang kahulugan ng «Mga Banal na Inosente»', 'sw': 'Maana ya «Watoto Watakatifu Wasio na Hatia»'},
 'names': {'la': 'Sancti Innocentes', 'es': 'Santos Inocentes', 'it': 'Santi Innocenti', 'pt': 'Santos Inocentes', 'fr': 'Saints Innocents', 'en': 'Holy Innocents', 'de': 'Unschuldige Kinder', 'pl': 'Święci Młodziankowie', 'tl': 'Mga Banal na Inosente', 'sw': 'Watoto Watakatifu Wasio na Hatia'},
 'feast': k('28 de diciembre', 'December 28', '28 dicembre', '28 de dezembro', '28 décembre', '28. Dezember', 'Die XXVIII Decembris'),
 'places': [{'lat': 31.7054, 'lon': 35.2024, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Belén', 'Los niños de Belén y sus alrededores parten en lugar del Niño Jesús (Mt 2,16).'), ('en', 'Bethlehem', 'The children of Bethlehem and its surroundings go home to God in place of the Child Jesus (Mt 2:16).'),
    ('it', 'Betlemme', 'I bambini di Betlemme.'), ('pt', 'Belém', 'As crianças de Belém.'), ('fr', 'Bethléem', 'Les enfants de Bethléem.'), ('de', 'Betlehem', 'Die Kinder von Betlehem.'), ('la', 'Bethlehem', 'Pueri Bethlehem.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los Santos Inocentes', 'lead': 'La nana de las madres de Belén, el canto gregoriano de la Misa de hoy y el llanto de Raquel puesto en polifonía.'},
                'en': {'title': 'Music for the Holy Innocents', 'lead': 'The lullaby of the mothers of Bethlehem, the Gregorian chant of today’s Mass and Rachel’s weeping set in polyphony.'}},
 'hymns': [M['2026-12-28'][0],
  {'title': 'Anima nostra sicut passer', 'lang': 'la', 'sub': k('Ofertorio de la Misa de los Santos Inocentes', 'Offertory of the Mass of the Holy Innocents', 'Offertorio della Messa dei Santi Innocenti', 'Ofertório da Missa dos Santos Inocentes', 'Offertoire de la messe des saints Innocents', 'Offertorium der Messe der Unschuldigen Kinder', 'Offertorium Missae Ss. Innocentium'),
   'note': k('«Nuestra alma escapó como un pájaro de la red del cazador»: el Salmo 123 que la Iglesia canta hoy pensando en los niños de Belén, ya libres en Dios.', '“Our soul escaped like a bird from the snare of the fowler”: Psalm 124, which the Church sings today thinking of the children of Bethlehem, now free in God.', '', '', '', '', ''),
   'latin': ['Anima nostra sicut passer\nerepta est de laqueo venantium:\nlaqueus contritus est,\net nos liberati sumus.'],
   'tr': k(['Nuestra alma escapó como un pájaro\nde la red del cazador:\nla red se rompió\ny quedamos libres.'], ['Our soul has escaped like a sparrow\nfrom the snare of the fowlers:\nthe snare is broken,\nand we are set free.'], ['La nostra anima è stata liberata\ncome un passero dal laccio.'], ['A nossa alma escapou\ncomo um pássaro do laço.'], ['Notre âme, comme un oiseau,\na échappé au filet.'], ['Unsere Seele ist wie ein Vogel\ndem Netz entronnen.'], ['']),
   'listen': [listen('Choir of St Peter’s Eastern Hill', 'chant', 'https://www.youtube.com/watch?v=2ONf_ZRV-_A')]},
  {'title': 'Vox in Rama · Giaches de Wert', 'lang': 'la', 'sub': k('Motete a cinco voces, siglo XVI', 'Five-voice motet, 16th century', 'Mottetto a cinque voci, XVI secolo', 'Moteto a cinco vozes, século XVI', 'Motet à cinq voix, XVIᵉ siècle', 'Fünfstimmige Motette, 16. Jahrhundert', 'Motetus quinque vocum, saeculo XVI'),
   'note': k('El compositor flamenco Giaches de Wert puso en música el versículo del Evangelio de hoy: el llanto de Raquel por sus hijos.', 'The Flemish composer Giaches de Wert set to music the verse from today’s Gospel: Rachel weeping for her children.', '', '', '', '', ''),
   'latin': ['Vox in Rama audita est,\nploratus et ululatus:\nRachel plorans filios suos,\net noluit consolari,\nquia non sunt.'],
   'tr': k(['En Ramá se oyó una voz,\nllanto y gran lamento:\nes Raquel, que llora a sus hijos\ny no quiere consuelo,\nporque ya no están.'], ['A voice was heard in Ramah,\nweeping and loud lamentation:\nRachel weeping for her children,\nand she would not be consoled,\nbecause they are no more.'], ['Una voce si è udita in Rama,\npianto e lamento grande.'], ['Ouviu-se uma voz em Ramá,\npranto e grande lamento.'], ['Une voix s’est fait entendre à Rama,\npleurs et longue plainte.'], ['Ein Geschrei war in Rama zu hören,\nlautes Weinen und Klagen.'], ['']),
   'listen': [listen('Cappella Amsterdam · Daniel Reuss', 'polyphony', 'https://www.youtube.com/watch?v=jidMV8OnPCw')]}],
 'playlistLabel': k('Santos Inocentes: escucha las tres piezas seguidas', 'Holy Innocents: play all three pieces', 'Santi Innocenti: ascolta tutti i brani', 'Santos Inocentes: ouve todas as peças', 'Saints Innocents : écoute les trois pièces', 'Unschuldige Kinder: alle Stücke anhören', 'Ss. Innocentes: omnia audi'),
 'bookDeep': {'links': [
   {'label': 'Evangelium vitae · texto completo en español (vatican.va)', 'lang': 'es', 'url': EVI_ES},
   {'label': 'Evangelium vitae · full text in English (vatican.va)', 'lang': 'en', 'url': EVI_EN}],
  'es': {'title': 'Evangelium vitae, de San Juan Pablo II', 'paras': [
   'Evangelium vitae, «El Evangelio de la vida», es la encíclica de San Juan Pablo II sobre el valor y el carácter inviolable de la vida humana. Lleva fecha del 25 de marzo de 1995, fiesta de la Anunciación, el día en que la Iglesia celebra que el Hijo de Dios empezó a vivir en el seno de María.',
   'Nació de una consulta: en 1991 los cardenales pidieron al papa que hablara con claridad sobre las amenazas a la vida, y él escribió a todos los obispos del mundo antes de redactarla. Es fruto de un trabajo de varios años, hecho en comunión con toda la Iglesia.',
   'Su idea central es que cada vida humana es un don de Dios y tiene un valor que nadie puede quitar, sobre todo cuando es más pequeña, más pobre o más frágil. El papa enseña que el hombre está llamado a una plenitud de vida que va más allá de esta tierra: compartir la vida misma de Dios.',
   'Está hecha en cuatro capítulos. El primero mira las amenazas actuales contra la vida a la luz de la historia de Caín y Abel. El segundo anuncia el mensaje cristiano sobre la vida. El tercero explica el mandamiento «no matarás». El cuarto invita a construir una cultura de la vida, en las familias y en la sociedad.',
   'Dos o tres ideas siguen sirviendo: que defender la vida es también acompañar a las madres que esperan un hijo en medio de dificultades; que cada persona necesita ser acogida, cuidada y amada; y que la cultura de la vida se construye con gestos concretos de servicio.',
   'Encaja con la fiesta de los Santos Inocentes porque, como recuerda el papa citando a San Mateo (n. 33), ya en Belén el poder quiso apagar una vida pequeña. La Navidad nos muestra que Dios mismo quiso ser un niño indefenso, confiado a los brazos de una madre.',
   'Para un cuarto de hora: lee la introducción, los números del 1 al 6, donde el papa explica por qué escribe y qué quiere anunciar. Son páginas breves, claras y llenas de esperanza.']},
  'en': {'title': 'Evangelium vitae, by Saint John Paul II', 'paras': [
   'Evangelium vitae, “The Gospel of Life,” is Saint John Paul II’s encyclical on the value and inviolability of human life. It is dated March 25, 1995, the feast of the Annunciation, the day the Church celebrates that the Son of God began to live in Mary’s womb.',
   'It grew out of a consultation: in 1991 the cardinals asked the pope to speak clearly about the threats to life, and he wrote to all the bishops of the world before drafting it. It is the fruit of several years of work done in communion with the whole Church.',
   'Its central idea is that every human life is a gift from God and has a value no one can take away, above all when it is smallest, poorest or most fragile. The pope teaches that man is called to a fullness of life which far exceeds the dimensions of his earthly existence: a sharing in the very life of God.',
   'It has four chapters. The first looks at today’s threats to life in the light of the story of Cain and Abel. The second proclaims the Christian message about life. The third explains the commandment “you shall not kill.” The fourth invites us to build a culture of life, in families and in society.',
   'Two or three ideas still help: that defending life also means accompanying mothers who are expecting a child in difficult circumstances; that every person needs to be welcomed, cared for and loved; and that a culture of life is built with concrete gestures of service.',
   'It fits the feast of the Holy Innocents because already in Bethlehem power tried to snuff out a small life. Christmas shows us that God himself chose to be a defenseless child, entrusted to a mother’s arms.',
   'For a quarter of an hour: read the introduction, numbers 1 to 6, where the pope explains why he writes and what he wants to proclaim. They are short, clear pages full of hope.']}}}

if __name__ == '__main__':
    build(D)
