import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 1 de abril de 2027: jueves de la octava de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-01'}
CC = {'label': 'Catecismo de la Iglesia Católica, 638-658: «Al tercer día resucitó» (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p122a5p2_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 638-658: “On the third day he rose from the dead” (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_two/article_5/paragraph_2_on_the_third_day_he_rose_from_the_dead.html'}

AM = ('Señor Jesús resucitado, / los discípulos de Emaús contaban a los once / cómo te habían reconocido al partir el pan, / y mientras hablaban, / tú te presentaste en medio de ellos / y les dijiste: / paz a vosotros. // '
      'Ellos, asustados, / creían ver un fantasma. / Pero tú les dijiste: / ¿por qué os alarmáis? / Mirad mis manos y mis pies: / soy yo en persona. / Tocadme y ved. / Y como no acababan de creer por la alegría, / les pediste algo de comer, / y comiste delante de ellos un trozo de pez asado. // '
      'Entonces les abriste el entendimiento / para comprender las Escrituras, / y les dijiste: / vosotros sois testigos de esto. // '
      'Señor, / ponte hoy en medio de nosotros, / danos tu paz / y haznos testigos de tu alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / Señor, dueño nuestro, / qué admirable es tu nombre en toda la tierra. // '
      'Hoy recordamos a San Hugo, obispo de Grenoble, / que recibió a San Bruno y a sus compañeros / y los llevó a las montañas de la Cartuja, / para que vivieran en silencio y oración. // '
      'Esta noche, / antes de dormir, / haz un momento de silencio / y escucha a Jesús que te dice: / paz a ti. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, the Emmaus disciples were telling the Eleven how they had recognized you in the breaking of the bread, and while they were speaking you stood among them and said: peace be with you. Frightened, they thought they were seeing a ghost. But you said to them: why are you troubled? Look at my hands and my feet: it is I myself. Touch me and see. '
         'And since they still could not believe for joy, you asked for something to eat, and ate a piece of baked fish in front of them. Then you opened their minds to understand the Scriptures and said: you are witnesses of these things. Lord, stand among us today, give us your peace and make us witnesses of your joy. Amen.')

D = {'date': '2027-04-01', 'slug': 'jueves-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Jueves de Pascua', 'title': 'Paz a vosotros', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la octava de Pascua · Hch 3,11-26; Sal 8; Lc 24,35-48',
  'virtue': 'Ser testigo',
  'gesture': 'Hoy saluda a alguien deseándole la paz de corazón.',
  'life': ['El jueves de la octava de Pascua la Iglesia lee lo que pasó al volver los discípulos de Emaús a Jerusalén. Mientras contaban a los once cómo habían reconocido a Jesús al partir el pan, Jesús se presentó en medio de ellos y les dijo: paz a vosotros. Ellos, asustados, creían ver un fantasma.',
           'Jesús les mostró las manos y los pies, les pidió que lo tocaran, y como seguían sin creer por la alegría, pidió algo de comer y comió delante de ellos un trozo de pez asado. Luego les abrió el entendimiento para comprender las Escrituras y les dijo: vosotros sois testigos de esto. El Catecismo explica que el Resucitado no es un fantasma: es el mismo Jesús, con su cuerpo verdadero, ahora glorioso.',
           'En la primera lectura, Pedro habla al pueblo en el pórtico de Salomón, después de curar al paralítico de la puerta Hermosa. Les dice que no fue por su propio poder, sino por el nombre de Jesús, a quien Dios resucitó, y los invita a convertirse para que se borren sus pecados.',
           'Hoy el Martirologio recuerda a San Hugo, obispo de Grenoble, en Francia, durante más de cincuenta años. En 1084 recibió a San Bruno y a seis compañeros que buscaban un lugar de soledad, y los llevó al macizo de la Chartreuse, en los Alpes. Allí nació la Orden de los Cartujos, que todavía vive en silencio y oración. Hugo partió a la casa del Padre en 1132.'],
  'facts': ['Jesús comió un trozo de pez asado delante de los discípulos.', 'San Hugo fue obispo de Grenoble durante más de cincuenta años.', 'En 1084 San Hugo llevó a San Bruno al macizo de la Chartreuse, donde nacieron los cartujos.'],
  'book': {'title': 'Catecismo de la Iglesia Católica, 638-658', 'author': 'Juan Pablo II, 1992', 'quote': 'Jesús resucitado establece con sus discípulos relaciones directas mediante el tacto y el compartir la comida.', 'cite': 'Catecismo de la Iglesia Católica, 645', 'note': 'Las páginas del Catecismo que explican qué pasó en la Resurrección y qué significa para nosotros.'},
  'sources': [EV, CC],
  'nameNote': 'En hebreo, el saludo de Jesús es «shalom»: no es solo ausencia de guerra, sino plenitud, que todo esté bien.'},
 'en': {'name': 'Easter Thursday', 'title': 'Peace be with you', 'prayer': PR_EN,
  'liturgy': 'Thursday within the Octave of Easter · Acts 3:11-26; Ps 8; Lk 24:35-48',
  'virtue': 'Being a witness',
  'gesture': 'Today greet someone wishing them peace from the heart.',
  'life': ['On Thursday of the Easter octave the Church reads what happened when the Emmaus disciples returned to Jerusalem. While they were telling the Eleven how they had recognized Jesus in the breaking of the bread, Jesus stood among them and said: peace be with you. Frightened, they thought they were seeing a ghost.',
           'Jesus showed them his hands and feet, asked them to touch him, and since they still could not believe for joy, he asked for something to eat and ate a piece of baked fish in front of them. Then he opened their minds to understand the Scriptures and said: you are witnesses of these things. The Catechism explains that the Risen One is no ghost: he is the same Jesus, with his true body, now glorious.',
           'In the first reading, Peter speaks to the people in Solomon’s portico, after healing the lame man at the Beautiful Gate. He tells them it was not by his own power but by the name of Jesus, whom God raised, and invites them to repent so that their sins may be wiped away.',
           'Today the Martyrology remembers Saint Hugh, bishop of Grenoble, in France, for more than fifty years. In 1084 he welcomed Saint Bruno and six companions who were looking for a place of solitude, and led them to the Chartreuse mountains in the Alps. There the Carthusian Order was born, which still lives in silence and prayer. Hugh went home to the Father in 1132.'],
  'facts': ['Jesus ate a piece of baked fish in front of the disciples.', 'Saint Hugh was bishop of Grenoble for more than fifty years.', 'In 1084 Saint Hugh led Saint Bruno to the Chartreuse mountains, where the Carthusians began.'],
  'book': {'title': 'Catechism of the Catholic Church, 638-658', 'author': 'John Paul II, 1992', 'quote': '', 'cite': '', 'note': 'The pages of the Catechism that explain what happened at the Resurrection and what it means for us.'},
  'sources': [CCEN],
  'nameNote': 'In Hebrew, Jesus’ greeting is “shalom”: not only the absence of war, but fullness, everything being well.'},
 'short': {
  'it': ('Giovedì di Pasqua', 'Pace a voi', 'Oggi saluta qualcuno augurandogli la pace del cuore.', 'Signore risorto, mettiti in mezzo a noi e donaci la tua pace. Amen.', 'Gesù mangiò un pezzo di pesce arrostito.', 'Essere testimoni'),
  'pt': ('Quinta-feira de Páscoa', 'A paz esteja convosco', 'Hoje cumprimenta alguém desejando-lhe a paz do coração.', 'Senhor ressuscitado, põe-te no meio de nós e dá-nos a tua paz. Amém.', 'Jesus comeu um pedaço de peixe assado.', 'Ser testemunha'),
  'fr': ('Jeudi de Pâques', 'La paix soit avec vous', 'Aujourd’hui, salue quelqu’un en lui souhaitant la paix du cœur.', 'Seigneur ressuscité, tiens-toi au milieu de nous et donne-nous ta paix. Amen.', 'Jésus mangea un morceau de poisson grillé.', 'Être témoin'),
  'de': ('Donnerstag der Osteroktav', 'Friede sei mit euch', 'Grüße heute jemanden und wünsche ihm Frieden von Herzen.', 'Auferstandener Herr, tritt in unsere Mitte und schenke uns deinen Frieden. Amen.', 'Jesus aß ein Stück gebratenen Fisch.', 'Zeuge sein'),
  'la': ('Feria V infra octavam Paschae', 'Pax vobis', 'Hodie alicui pacem opta.', 'Domine, sta in medio nostrum et da nobis pacem. Amen.', 'Partem piscis assi manducavit.', 'Testem esse')},
 'bookShort': ('Catechismus Catholicae Ecclesiae, 638-658', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «paz»', 'la': 'Quid significet «pax»', 'en': 'What “peace” means', 'it': 'Che cosa significa «pace»', 'pt': 'O que significa «paz»', 'fr': 'Ce que signifie « paix »', 'de': 'Was „Friede“ bedeutet', 'pl': 'Co znaczy „pokój”', 'tl': 'Ano ang kahulugan ng «kapayapaan»', 'sw': 'Maana ya «amani»'},
 'names': {'la': 'Pax', 'es': 'Paz', 'it': 'Pace', 'pt': 'Paz', 'fr': 'Paix', 'en': 'Peace', 'de': 'Friede', 'pl': 'Pokój', 'tl': 'Kapayapaan', 'sw': 'Amani'},
 'feast': k('Jueves de la octava de Pascua, 1 de abril de 2027', 'Thursday of the Easter octave, April 1, 2027', 'Giovedì di Pasqua, 1 aprile 2027', 'Quinta-feira de Páscoa, 1 de abril de 2027', 'Jeudi de Pâques, 1er avril 2027', 'Donnerstag der Osteroktav, 1. April 2027', 'Feria V infra octavam Paschae'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2290, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Jesús se presenta en medio de los discípulos.'), ('en', 'Jerusalem', 'Jesus stands among the disciples.'), ('it', 'Gerusalemme', 'Gesù in mezzo ai discepoli.'), ('pt', 'Jerusalém', 'Jesus no meio dos discípulos.'), ('fr', 'Jérusalem', 'Jésus au milieu des disciples.'), ('de', 'Jerusalem', 'Jesus in der Mitte der Jünger.'), ('la', 'Hierosolyma', 'Iesus in medio discipulorum.')]}},
  {'lat': 45.3647, 'lon': 5.7930, 'year': '1084', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'La Grande Chartreuse, Francia', 'San Hugo lleva allí a San Bruno y a sus compañeros.'), ('en', 'La Grande Chartreuse, France', 'Saint Hugh leads Saint Bruno and his companions there.'), ('it', 'Grande Certosa, Francia', 'San Ugo vi conduce San Bruno.'), ('pt', 'Grande Cartuxa, França', 'São Hugo leva para lá São Bruno.'), ('fr', 'La Grande Chartreuse', 'Saint Hugues y conduit saint Bruno.'), ('de', 'Grande Chartreuse, Frankreich', 'Der hl. Hugo führt den hl. Bruno dorthin.'), ('la', 'Magna Cartusia', 'Hugo Brunonem ducit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del jueves de Pascua', 'lead': '«Surrexit pastor bonus», «resucitó el buen pastor», en la polifonía de Orlando di Lasso; el canto pascual alemán más antiguo, «Christ ist erstanden», en la versión de Hans Leo Hassler, y la Salve de los monjes de la Gran Cartuja, la casa que San Hugo dio a San Bruno.'},
                'en': {'title': 'Music for Easter Thursday', 'lead': '“Surrexit pastor bonus,” “the good shepherd is risen,” in Orlande de Lassus’s polyphony; the oldest German Easter hymn, “Christ ist erstanden,” in Hans Leo Hassler’s setting; and the Salve Regina of the monks of the Grande Chartreuse, the house Saint Hugh gave Saint Bruno.'}},
 'hymns': [
  {'title': 'Surrexit pastor bonus · Lasso', 'lang': 'la', 'sub': k('Motete pascual', 'Easter motet', 'Mottetto pasquale', 'Moteto pascal', 'Motet pascal', 'Ostermotette', 'Motettum paschale'),
   'note': k('«Resucitó el buen pastor, que dio la vida por sus ovejas»: la alegría de la Pascua en voces entrelazadas.', '“The good shepherd is risen, who laid down his life for his sheep”: Easter joy in interwoven voices.', '', '', '', '', ''),
   'listen': [listen('Music from St Andrews', 'polyphony', 'https://www.youtube.com/watch?v=50h2svTxeK0')]},
  {'title': 'Christ ist erstanden · Hassler', 'lang': 'de', 'sub': k('Canto pascual alemán del siglo XII', 'Twelfth-century German Easter hymn', 'Canto pasquale tedesco', 'Canto pascal alemão', 'Chant pascal allemand', 'Osterleis', 'Canticum paschale'),
   'note': k('«Cristo ha resucitado»: el canto con que el pueblo alemán celebra la Pascua desde la Edad Media.', '“Christ is risen”: the hymn with which German-speaking people have celebrated Easter since the Middle Ages.', '', '', '', '', ''),
   'listen': [listen('Psalm51V15', 'choir', 'https://www.youtube.com/watch?v=kmWqL9pHx5M')]},
  {'title': 'Salve Regina · Gran Cartuja', 'lang': 'la', 'sub': k('Canto de los monjes cartujos', 'Sung by the Carthusian monks', 'Canto dei monaci certosini', 'Canto dos monges cartuxos', 'Chant des moines chartreux', 'Gesang der Kartäusermönche', 'Cantus Cartusianorum'),
   'note': k('Los hijos de San Bruno cantan a la Virgen en la casa que San Hugo les ayudó a fundar.', 'The sons of Saint Bruno sing to the Virgin in the house Saint Hugh helped them found.', '', '', '', '', ''),
   'listen': [listen('Sancta Crux', 'chant', 'https://www.youtube.com/watch?v=kW0Tcl3Du1A')]}],
 'playlistLabel': k('Jueves de Pascua: escucha las tres piezas seguidas', 'Easter Thursday: play all three pieces', 'Giovedì di Pasqua: ascolta tutti i brani', 'Quinta-feira de Páscoa: ouve todas as peças', 'Jeudi de Pâques : écoute les trois pièces', 'Donnerstag der Osteroktav: alle Stücke anhören', 'Feria V Paschae: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Al tercer día resucitó', 'paras': [
   'El Catecismo de la Iglesia Católica se publicó en 1992, con la constitución apostólica Fidei depositum de San Juan Pablo II. Los números 638 a 658 explican la frase del Credo «al tercer día resucitó».',
   'Empieza con el anuncio de San Pablo en Antioquía: la promesa hecha a los padres, Dios la ha cumplido resucitando a Jesús. La Resurrección es la verdad culminante de nuestra fe en Cristo.',
   'La primera parte presenta la Resurrección como un acontecimiento histórico y a la vez trascendente. Habla del sepulcro vacío, de las mujeres que fueron las primeras mensajeras, de Pedro, y de los apóstoles, que no esperaban nada y al principio no creyeron.',
   'Precisamente esa incredulidad, dice el Catecismo, hace imposible pensar que se inventaron la Resurrección. Tomás conocerá la misma prueba de la duda. Y Jesús les muestra que es real: se deja tocar y come con ellos, como en el Evangelio de hoy.',
   'Pero su cuerpo ya no es como antes: es un cuerpo glorioso, lleno del poder del Espíritu Santo, que no está sujeto al espacio ni al tiempo. Nadie vio el momento mismo de la Resurrección: es un misterio que supera la historia.',
   'La segunda parte enseña que la Resurrección es obra de la Santísima Trinidad, y la tercera explica lo que significa para nosotros: confirma todo lo que Jesús hizo y enseñó, cumple las promesas, nos abre una vida nueva y es la fuente de nuestra propia resurrección.',
   'El texto está gratis en la página del Vaticano y se lee en veinte minutos. Es una buena lectura para esta octava, cuando la Iglesia repite cada día que hoy es el día de la Resurrección.']},
  'en': {'title': 'On the third day he rose', 'paras': [
   'The Catechism of the Catholic Church was published in 1992 with Saint John Paul II’s apostolic constitution Fidei depositum. Paragraphs 638 to 658 explain the Creed’s phrase “on the third day he rose from the dead.”',
   'It begins with Saint Paul’s proclamation in Antioch: what God promised to the fathers, he has fulfilled by raising Jesus. The Resurrection is the crowning truth of our faith in Christ.',
   'The first part presents the Resurrection as an event both historical and transcendent. It speaks of the empty tomb, of the women who were the first messengers, of Peter, and of the apostles, who expected nothing and at first did not believe.',
   'That very disbelief, the Catechism says, makes it impossible to think they invented the Resurrection. Thomas will know the same test of doubt. And Jesus shows them he is real: he lets himself be touched and eats with them, as in today’s Gospel.',
   'Yet his body is no longer as before: it is a glorious body, filled with the power of the Holy Spirit, not bound by space and time. No one saw the moment of the Resurrection itself: it is a mystery that goes beyond history.',
   'The second part teaches that the Resurrection is the work of the Holy Trinity, and the third explains what it means for us: it confirms all that Jesus did and taught, fulfills the promises, opens a new life to us and is the source of our own resurrection.',
   'The text is free on the Vatican website and takes twenty minutes to read. It is good reading for this octave, when the Church repeats every day that today is the day of the Resurrection.']}}}

if __name__ == '__main__':
    build(D)
