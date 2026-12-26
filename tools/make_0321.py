import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 21 de marzo de 2027: Domingo de Ramos de la Pasión del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-21'}
HF = {'label': 'Papa Francisco · Homilía del Domingo de Ramos, 24 de marzo de 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/homilies/2013/documents/papa-francesco_20130324_palme.html'}
HFEN = {'label': 'Pope Francis · Palm Sunday homily, March 24, 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/homilies/2013/documents/papa-francesco_20130324_palme.html'}

AM = ('Señor Jesús, / hoy entras en Jerusalén / montado en un borrico, / y la gente extiende sus mantos en el camino / y agita ramos cortados en el campo. / Hosanna, / bendito el que viene en nombre del Señor. // '
      'Eres un rey humilde. / No vienes con ejércitos, / sino con mansedumbre. / Tu trono será la cruz, / y tu corona, / una corona de espinas. // '
      'Hoy escuchamos tu pasión: / la cena con tus amigos, / la oración en el huerto, / la traición, / el juicio y la cruz. / Y un centurión, al verte, dice: / verdaderamente este hombre era Hijo de Dios. // '
      'Señor, / que esta Semana Santa / caminemos contigo / sin miedo y sin cansarnos, / hasta la mañana de la Pascua. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Pablo nos dice hoy / que Jesús se rebajó / y se hizo obediente hasta la cruz, / y por eso Dios lo exaltó / y le dio el nombre sobre todo nombre. // '
      'Esta noche, / pon tu ramo bendito junto a una cruz, / o en la puerta de tu casa, / y entrégale a Jesús esta semana. // '
      'Señor, / no nos dejes solos / en las horas más difíciles. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you enter Jerusalem riding on a colt, and the people spread their cloaks on the road and wave branches cut from the fields. Hosanna, blessed is he who comes in the name of the Lord. You are a humble king. You do not come with armies, but with meekness. Your throne will be the cross, and your crown a crown of thorns. '
         'Today we hear your passion: the supper with your friends, the prayer in the garden, the betrayal, the trial and the cross. And a centurion, seeing you, says: truly this man was the Son of God. Lord, this Holy Week, may we walk with you, without fear and without tiring, until Easter morning. Amen.')

D = {'date': '2027-03-21', 'slug': 'domingo-de-ramos', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Domingo de Ramos', 'title': 'De la Pasión del Señor', 'am': AM, 'pm': PM,
  'liturgy': 'Domingo de Ramos de la Pasión del Señor · Procesión: Mc 11,1-10 o Jn 12,12-16 · Is 50,4-7; Sal 22; Flp 2,6-11; Mc 14,1–15,47',
  'virtue': 'Acompañar a Jesús',
  'gesture': 'Hoy lleva un ramo a misa y guárdalo junto a una cruz en tu casa.',
  'life': ['El Domingo de Ramos abre la Semana Santa. La Iglesia recuerda la entrada de Jesús en Jerusalén, pocos días antes de la Pascua judía. El evangelio de Marcos cuenta que mandó a dos discípulos a buscar un borrico atado, que nadie había montado todavía, y que entró en la ciudad sentado en él.',
           'La gente extendía sus mantos en el camino, otros cortaban ramas en el campo, y todos gritaban: Hosanna, bendito el que viene en nombre del Señor, bendito el reino que llega, el de nuestro padre David. Por eso la misa de hoy empieza con la bendición de los ramos y una procesión.',
           'Después, la Iglesia lee la pasión. Este año, ciclo B, es la del evangelio de Marcos: la unción en Betania, la última cena, la oración en Getsemaní, el arresto, la negación de Pedro, el juicio ante Pilato y la crucifixión. Al final, el centurión que estaba frente a la cruz dice: verdaderamente este hombre era Hijo de Dios.',
           'La segunda lectura, el himno de la carta a los Filipenses, resume toda la semana: Cristo se rebajó, se hizo obediente hasta la cruz, y por eso Dios lo exaltó y le dio el nombre sobre todo nombre. Los ramos benditos se llevan a casa como signo de que Jesús es el rey de nuestra vida.'],
  'facts': ['Jesús entró en Jerusalén montado en un borrico.', 'Este año se lee la pasión según San Marcos.', 'La misa empieza con la bendición de los ramos.'],
  'book': {'title': 'Homilía del Domingo de Ramos de 2013', 'author': 'Papa Francisco', 'quote': 'No seáis nunca hombres y mujeres tristes…', 'cite': 'Homilía del 24 de marzo de 2013', 'note': 'La primera homilía de Domingo de Ramos del papa Francisco, en torno a tres palabras: alegría, cruz y jóvenes.'},
  'sources': [EV, HF],
  'nameNote': '«Hosanna» viene del hebreo hoshí‘a-na, «sálvanos, te rogamos»; con el tiempo se volvió un grito de alabanza.'},
 'en': {'name': 'Palm Sunday', 'title': 'Of the Passion of the Lord', 'prayer': PR_EN,
  'liturgy': 'Palm Sunday of the Passion of the Lord · Procession: Mk 11:1-10 or Jn 12:12-16 · Is 50:4-7; Ps 22; Phil 2:6-11; Mk 14:1–15:47',
  'virtue': 'Walking with Jesus',
  'gesture': 'Today bring a palm to Mass and keep it by a cross at home.',
  'life': ['Palm Sunday opens Holy Week. The Church remembers Jesus’ entry into Jerusalem, a few days before the Jewish Passover. Mark’s Gospel tells that he sent two disciples to fetch a tethered colt that no one had yet ridden, and entered the city seated on it.',
           'People spread their cloaks on the road, others cut branches in the fields, and all cried out: Hosanna, blessed is he who comes in the name of the Lord, blessed is the coming kingdom of our father David. That is why today’s Mass begins with the blessing of palms and a procession.',
           'Then the Church reads the passion. This year, cycle B, it is Mark’s: the anointing at Bethany, the Last Supper, the prayer in Gethsemane, the arrest, Peter’s denial, the trial before Pilate and the crucifixion. At the end, the centurion standing facing the cross says: truly this man was the Son of God.',
           'The second reading, the hymn of the letter to the Philippians, sums up the whole week: Christ humbled himself, became obedient to the cross, and therefore God exalted him and gave him the name above every name. Blessed palms are taken home as a sign that Jesus is the king of our life.'],
  'facts': ['Jesus entered Jerusalem riding on a colt.', 'This year the passion according to Saint Mark is read.', 'Mass begins with the blessing of palms.'],
  'book': {'title': 'Palm Sunday homily of 2013', 'author': 'Pope Francis', 'quote': '', 'cite': '', 'note': 'Pope Francis’s first Palm Sunday homily, built around three words: joy, cross and young people.'},
  'sources': [HFEN],
  'nameNote': '“Hosanna” comes from the Hebrew hoshi‘a-na, “save us, we pray”; in time it became a cry of praise.'},
 'short': {
  'it': ('Domenica delle Palme', 'Della Passione del Signore', 'Oggi porta un ramo a messa e conservalo vicino a una croce.', 'Osanna, benedetto colui che viene nel nome del Signore. Amen.', 'Gesù entra a Gerusalemme su un puledro.', 'Accompagnare Gesù'),
  'pt': ('Domingo de Ramos', 'Da Paixão do Senhor', 'Hoje leva um ramo à missa e guarda-o junto a uma cruz.', 'Hosana, bendito o que vem em nome do Senhor. Amém.', 'Jesus entra em Jerusalém num jumentinho.', 'Acompanhar Jesus'),
  'fr': ('Dimanche des Rameaux', 'De la Passion du Seigneur', 'Aujourd’hui, apporte un rameau à la messe et garde-le près d’une croix.', 'Hosanna, béni soit celui qui vient au nom du Seigneur. Amen.', 'Jésus entre à Jérusalem sur un ânon.', 'Accompagner Jésus'),
  'de': ('Palmsonntag', 'Vom Leiden des Herrn', 'Bring heute einen Palmzweig zur Messe und stell ihn zu einem Kreuz.', 'Hosanna, gesegnet sei, der kommt im Namen des Herrn. Amen.', 'Jesus zieht auf einem Esel in Jerusalem ein.', 'Jesus begleiten'),
  'la': ('Dominica in Palmis', 'De Passione Domini', 'Hodie ramum ad Missam fer.', 'Hosanna, benedictus qui venit in nomine Domini. Amen.', 'Iesus Hierosolymam ingreditur.', 'Iesum comitari')},
 'bookShort': ('Homilia Dominicae in Palmis', 'Franciscus'),
 'namesTitle': {'es': 'Qué significa «hosanna»', 'la': 'Quid significet «hosanna»', 'en': 'What “hosanna” means', 'it': 'Che cosa significa «osanna»', 'pt': 'O que significa «hosana»', 'fr': 'Ce que signifie « hosanna »', 'de': 'Was „Hosanna“ bedeutet', 'pl': 'Co znaczy „hosanna”', 'tl': 'Ano ang kahulugan ng «hosana»', 'sw': 'Maana ya «hosana»'},
 'names': {'la': 'Hosanna', 'es': 'Hosanna', 'it': 'Osanna', 'pt': 'Hosana', 'fr': 'Hosanna', 'en': 'Hosanna', 'de': 'Hosanna', 'pl': 'Hosanna', 'tl': 'Hosana', 'sw': 'Hosana'},
 'feast': k('Domingo de Ramos, 21 de marzo de 2027', 'Palm Sunday, March 21, 2027', 'Domenica delle Palme, 21 marzo 2027', 'Domingo de Ramos, 21 de março de 2027', 'Dimanche des Rameaux, 21 mars 2027', 'Palmsonntag, 21. März 2027', 'Dominica in Palmis de Passione Domini'),
 'places': [
  {'lat': 31.7790, 'lon': 35.2440, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Monte de los Olivos, Betfagé', 'Desde aquí bajó Jesús hacia Jerusalén.'), ('en', 'Mount of Olives, Bethphage', 'From here Jesus went down toward Jerusalem.'), ('it', 'Monte degli Ulivi, Betfage', 'La discesa verso Gerusalemme.'), ('pt', 'Monte das Oliveiras, Betfagé', 'A descida para Jerusalém.'), ('fr', 'Mont des Oliviers, Bethphagé', 'La descente vers Jérusalem.'), ('de', 'Ölberg, Betfage', 'Der Weg hinab nach Jerusalem.'), ('la', 'Mons Oliveti, Bethphage', 'Descensus Hierosolymam.')]}},
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el templo', 'La ciudad que lo recibió con ramos.'), ('en', 'Jerusalem, the temple', 'The city that welcomed him with branches.'), ('it', 'Gerusalemme', 'La città che lo accolse.'), ('pt', 'Jerusalém', 'A cidade que o acolheu.'), ('fr', 'Jérusalem', 'La ville qui l’accueillit.'), ('de', 'Jerusalem', 'Die Stadt, die ihn empfing.'), ('la', 'Hierosolyma', 'Urbs quae eum excepit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Domingo de Ramos', 'lead': 'El himno de la procesión de los ramos, «Gloria, laus et honor», cantado por los monjes de Solesmes; «Pueri Hebraeorum», los niños hebreos que salían al encuentro de Jesús, en la música de Tomás Luis de Victoria, y el himno de la carta a los Filipenses, «Christus factus est», en la música de Bruckner.'},
                'en': {'title': 'Music for Palm Sunday', 'lead': 'The hymn of the palm procession, “Gloria, laus et honor,” sung by the monks of Solesmes; “Pueri Hebraeorum,” the Hebrew children who went out to meet Jesus, set by Tomás Luis de Victoria; and the hymn of the letter to the Philippians, “Christus factus est,” set by Bruckner.'}},
 'hymns': [
  {'title': 'Gloria, laus et honor', 'lang': 'la', 'sub': k('Himno de la procesión de los ramos', 'Hymn of the palm procession', 'Inno della processione delle palme', 'Hino da procissão dos ramos', 'Hymne de la procession des rameaux', 'Hymnus zur Palmprozession', 'Hymnus processionis'),
   'note': k('«Gloria, alabanza y honor a ti, Cristo, Rey Redentor»: el himno que se canta desde hace más de mil años en la procesión de hoy.', '“All glory, laud and honour to you, Redeemer, King”: the hymn sung for over a thousand years in today’s procession.', '', '', '', '', ''),
   'listen': [listen('Monjes de Solesmes', 'chant', 'https://www.youtube.com/watch?v=42fJshdfYJs')]},
  {'title': 'Pueri Hebraeorum · Victoria', 'lang': 'la', 'sub': k('Antífona de la procesión', 'Procession antiphon', 'Antifona della processione', 'Antífona da procissão', 'Antienne de la procession', 'Prozessionsantiphon', 'Antiphona'),
   'note': k('«Los niños hebreos, llevando ramos de olivo, salieron al encuentro del Señor».', '“The Hebrew children, bearing olive branches, went forth to meet the Lord.”', '', '', '', '', ''),
   'listen': [listen('Plus Ultra', 'polyphony', 'https://www.youtube.com/watch?v=yI3XaWmhfAk')]},
  {'title': 'Christus factus est · Bruckner', 'lang': 'la', 'sub': k('Gradual, Filipenses 2', 'Gradual, Philippians 2', 'Graduale, Filippesi 2', 'Gradual, Filipenses 2', 'Graduel, Philippiens 2', 'Graduale, Philipper 2', 'Graduale'),
   'note': k('«Cristo se hizo obediente por nosotros hasta la cruz; por eso Dios lo exaltó»: la segunda lectura de hoy.', '“Christ became obedient for us even to the cross; therefore God exalted him”: today’s second reading.', '', '', '', '', ''),
   'listen': [listen('S:t Jacobs Vokalensemble', 'choir', 'https://www.youtube.com/watch?v=_mVwruFeog0')]}],
 'playlistLabel': k('Domingo de Ramos: escucha las tres piezas seguidas', 'Palm Sunday: play all three pieces', 'Domenica delle Palme: ascolta tutti i brani', 'Domingo de Ramos: ouve todas as peças', 'Rameaux : écoute les trois pièces', 'Palmsonntag: alle Stücke anhören', 'Dominica in Palmis: omnia audi'),
 'bookDeep': {'links': [HF | {'lang': 'es'}, HFEN | {'lang': 'en'}],
  'es': {'title': 'Alegría, cruz y jóvenes: la homilía de Ramos de 2013', 'paras': [
   'El 24 de marzo de 2013, pocos días después de su elección, el papa Francisco celebró su primer Domingo de Ramos en la plaza de San Pedro, que ese año era también la Jornada Mundial de la Juventud en las diócesis.',
   'Organizó su homilía en torno a tres palabras: alegría, cruz y jóvenes.',
   'La primera es la alegría de la gente que acompaña a Jesús. Francisco explica que esa alegría no nace de tener muchas cosas, sino de haber encontrado a una persona, Jesús, que está con nosotros incluso en los momentos difíciles. Y pide: no seáis nunca hombres y mujeres tristes.',
   'La segunda es la cruz. Jesús entra en Jerusalén como un rey humilde, no para recibir honores, sino para ser crucificado. Su trono regio es el madero de la cruz, donde carga el mal del mundo y lo vence con el amor de Dios.',
   'La tercera son los jóvenes. Francisco les agradece que lleven la cruz de la Jornada por todos los continentes, y les dice que con Cristo el corazón nunca envejece. Los invitó a la Jornada de Río de Janeiro, en julio de ese año.',
   'Termina pidiendo a la Virgen María que nos enseñe la alegría del encuentro con Cristo, también al pie de la cruz.',
   'La homilía está gratis en la página del Vaticano y se lee en diez minutos, buena compañía para empezar la Semana Santa.']},
  'en': {'title': 'Joy, cross and young people: the Palm Sunday homily of 2013', 'paras': [
   'On March 24, 2013, a few days after his election, Pope Francis celebrated his first Palm Sunday in Saint Peter’s Square, which that year was also diocesan World Youth Day.',
   'He built his homily around three words: joy, cross and young people.',
   'The first is the joy of the people who accompany Jesus. Francis explains that this joy does not come from having many things, but from having met a person, Jesus, who is with us even in hard times. And he asks: never be sad men and women.',
   'The second is the cross. Jesus enters Jerusalem as a humble king, not to receive honours but to be crucified. His royal throne is the wood of the cross, where he takes on the evil of the world and overcomes it with God’s love.',
   'The third is young people. Francis thanks them for carrying the World Youth Day cross across the continents, and tells them that with Christ the heart never grows old. He invited them to the World Youth Day in Rio de Janeiro that July.',
   'He ends by asking the Virgin Mary to teach us the joy of meeting Christ, even at the foot of the cross.',
   'The homily is free on the Vatican website and takes ten minutes to read, good company to begin Holy Week.']}}}

if __name__ == '__main__':
    build(D)
