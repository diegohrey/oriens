import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 12 de marzo de 2027: viernes de la IV semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-12'}
VN = {'label': 'Vatican News · Santos del 12 de marzo: San Inocencio I, papa', 'url': 'https://www.vaticannews.va/es/santos/03/12.html'}
CE = {'label': 'Catholic Encyclopedia · Pope Innocent I (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/08011a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · Pope Innocent I (New Advent)', 'url': CE['url']}
CIC = {'label': 'Catecismo de la Iglesia Católica · Gracia y justificación, números 1987-2029 (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s1c3a2_sp.html'}
CICEN = {'label': 'Catechism of the Catholic Church · Grace and justification, 1987-2029 (vatican.va, in Spanish)', 'url': CIC['url']}

AM = ('San Inocencio, / naciste en Albano, cerca de Roma, / y fuiste elegido papa / en años muy difíciles. // '
      'Cuando los ejércitos rodearon Roma, / fuiste a Rávena a pedir la paz al emperador. / Defendiste a San Juan Crisóstomo, / que había sido desterrado injustamente, / y respondiste a San Agustín y a los obispos de África / confirmando la fe de la Iglesia: / sin la gracia de Dios no podemos salvarnos. / Y en tus cartas a los obispos / cuidaste la liturgia de la Iglesia. // '
      'Hoy el libro de la Sabiduría / habla del justo que es perseguido, / y Jesús sube a Jerusalén, / aunque lo buscan, / porque todavía no había llegado su hora. // '
      'Señor, / que hoy confiemos en tu gracia / más que en nuestras fuerzas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / el Señor está cerca de los que tienen el corazón roto, / y salva a los abatidos. / Muchas son las pruebas del justo, / pero de todas lo libra el Señor. // '
      'Esta noche, / antes de dormir, / dale a Dios lo que hoy te pesa. / No tienes que cargarlo solo: / su gracia te basta. // '
      'San Inocencio, / ruega por el Papa y por la Iglesia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Innocent, you were born in Albano, near Rome, and were elected pope in very hard years. When armies surrounded Rome, you went to Ravenna to ask the emperor for peace. You defended Saint John Chrysostom, unjustly exiled, and answered Saint Augustine and the bishops of Africa by confirming the faith of the Church: without God’s grace we cannot be saved. And in your letters to bishops you cared for the liturgy of the Church. '
         'Today the Book of Wisdom speaks of the just man who is persecuted, and Jesus goes up to Jerusalem, though they seek him, because his hour had not yet come. Lord, may we trust your grace today more than our own strength. Amen.')

D = {'date': '2027-03-12', 'slug': 'san-inocencio-i', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Inocencio I', 'title': 'Papa', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la IV semana de Cuaresma · Martirologio: San Inocencio I, papa · Sab 2,1a.12-22; Sal 34; Jn 7,1-2.10.25-30',
  'virtue': 'Confiar en la gracia de Dios',
  'gesture': 'Hoy reza un momento por el Papa.',
  'life': ['Inocencio nació en Albano, cerca de Roma, y era hijo de un hombre llamado también Inocencio. Cuando el papa Anastasio partió al cielo, en diciembre de 401, fue elegido por unanimidad obispo de Roma.',
           'Le tocó un tiempo muy duro. Los godos de Alarico sitiaron Roma, y Inocencio fue con una embajada a Rávena para pedir al emperador Honorio que buscara la paz. Las negociaciones fracasaron, el Papa no pudo volver a tiempo, y en el año 410 Roma fue saqueada.',
           'Defendió a San Juan Crisóstomo, el obispo de Constantinopla desterrado injustamente, y no aceptó la sentencia contra él. Cuando los obispos de África, entre ellos San Agustín, le escribieron sobre las ideas de Pelagio, que no daba su lugar a la gracia de Dios, Inocencio confirmó su condena y la fe de la Iglesia.',
           'Partió al cielo el 12 de marzo de 417 y fue sepultado en una basílica sobre la catacumba de Ponciano, en Roma, donde lo veneraron como santo. Sus cartas a los obispos ayudaron a ordenar la disciplina y la liturgia de la Iglesia.'],
  'facts': ['Fue a Rávena a pedir la paz durante el asedio de Roma.', 'Defendió a San Juan Crisóstomo.', 'Confirmó la fe de la Iglesia en la gracia frente a Pelagio.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: gracia y justificación', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Nuestra justificación es obra de la gracia de Dios.', 'cite': 'Catecismo, 1996', 'note': 'Los números del Catecismo sobre la gracia, la fe que Inocencio defendió con San Agustín.'},
  'sources': [EV, VN, CE, CIC],
  'nameNote': '«Inocencio» viene del latín innocens, «el que no hace daño», el inocente.'},
 'en': {'name': 'Saint Innocent I', 'title': 'Pope', 'prayer': PR_EN,
  'liturgy': 'Friday of the Fourth Week of Lent · Roman Martyrology: Saint Innocent I, pope · Wis 2:1a, 12-22; Ps 34; Jn 7:1-2, 10, 25-30',
  'virtue': 'Trusting in God’s grace',
  'gesture': 'Today pray for a moment for the Pope.',
  'life': ['Innocent was born in Albano, near Rome, the son of a man also named Innocent. When Pope Anastasius went to heaven, in December 401, he was unanimously elected bishop of Rome.',
           'His was a very hard time. Alaric’s Goths besieged Rome, and Innocent went with an embassy to Ravenna to ask Emperor Honorius to seek peace. The talks failed, the Pope could not return in time, and in 410 Rome was sacked.',
           'He defended Saint John Chrysostom, the bishop of Constantinople unjustly exiled, and refused to accept the sentence against him. When the bishops of Africa, Saint Augustine among them, wrote to him about the ideas of Pelagius, who did not give God’s grace its place, Innocent confirmed their condemnation and the faith of the Church.',
           'He went to heaven on March 12, 417, and was buried in a basilica above the catacomb of Pontianus, in Rome, where he was venerated as a saint. His letters to bishops helped order the discipline and liturgy of the Church.'],
  'facts': ['He went to Ravenna to seek peace during the siege of Rome.', 'He defended Saint John Chrysostom.', 'He confirmed the Church’s faith in grace against Pelagius.'],
  'book': {'title': 'Catechism of the Catholic Church: grace and justification', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s numbers on grace, the faith Innocent defended with Saint Augustine.'},
  'sources': [CEEN, CICEN],
  'nameNote': '“Innocent” comes from the Latin innocens, “one who does no harm.”'},
 'short': {
  'it': ('Sant’Innocenzo I', 'Papa', 'Oggi prega un momento per il Papa.', 'Sant’Innocenzo, prega per la Chiesa. Amen.', 'Difese la grazia di Dio con sant’Agostino.', 'Confidare nella grazia'),
  'pt': ('Santo Inocêncio I', 'Papa', 'Hoje reza um momento pelo Papa.', 'Santo Inocêncio, rogai pela Igreja. Amém.', 'Defendeu a graça de Deus com Santo Agostinho.', 'Confiar na graça'),
  'fr': ('Saint Innocent Ier', 'Pape', 'Aujourd’hui, prie un instant pour le Pape.', 'Saint Innocent, prie pour l’Église. Amen.', 'Il défendit la grâce de Dieu avec saint Augustin.', 'Se fier à la grâce'),
  'de': ('Heiliger Innozenz I.', 'Papst', 'Bete heute einen Moment für den Papst.', 'Heiliger Innozenz, bitte für die Kirche. Amen.', 'Er verteidigte mit Augustinus die Gnade Gottes.', 'Auf die Gnade vertrauen'),
  'la': ('Sanctus Innocentius I', 'Papa', 'Hodie pro Papa paulisper ora.', 'Sancte Innocenti, ora pro Ecclesia. Amen.', 'Gratiam Dei cum Augustino defendit.', 'Gratiae confidere')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'Ecclesia'),
 'names': {'la': 'Innocentius', 'es': 'Inocencio', 'it': 'Innocenzo', 'pt': 'Inocêncio', 'fr': 'Innocent', 'en': 'Innocent', 'de': 'Innozenz', 'pl': 'Innocenty', 'tl': 'Inocencio', 'sw': 'Inosenti'},
 'feast': k('12 de marzo', 'March 12', '12 marzo', '12 de março', '12 mars', '12. März', 'IV Idus Martias'),
 'places': [
  {'lat': 41.7317, 'lon': 12.6589, 'year': '401', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Albano', 'Allí nació.'), ('en', 'Albano', 'He was born here.'), ('it', 'Albano Laziale', 'Nascita.'), ('pt', 'Albano', 'Nascimento.'), ('fr', 'Albano', 'Naissance.'), ('de', 'Albano', 'Geburtsort.'), ('la', 'Albanum', 'Natus.')]}},
  {'lat': 44.4184, 'lon': 12.2035, 'year': '409', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Rávena', 'Fue a pedir la paz al emperador.'), ('en', 'Ravenna', 'He went to ask the emperor for peace.'), ('it', 'Ravenna', 'Ambasceria di pace.'), ('pt', 'Ravena', 'Embaixada de paz.'), ('fr', 'Ravenne', 'Ambassade de paix.'), ('de', 'Ravenna', 'Friedensgesandtschaft.'), ('la', 'Ravenna', 'Legatio pacis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Inocencio I', 'lead': 'El salmo 34 del día, «Gustad y ved qué bueno es el Señor», en la música de Ralph Vaughan Williams, el «Te Deum», que la tradición atribuyó a San Ambrosio y San Agustín, y el «Christus factus est» de Bruckner, sobre la hora de Jesús.'},
                'en': {'title': 'Music for Saint Innocent I', 'lead': 'The day’s Psalm 34, “O taste and see how gracious the Lord is,” set by Ralph Vaughan Williams, the “Te Deum,” which tradition attributed to Saints Ambrose and Augustine, and Bruckner’s “Christus factus est,” on the hour of Jesus.'}},
 'hymns': [
  {'title': 'O taste and see · Vaughan Williams', 'lang': 'en', 'sub': k('Motete sobre el salmo 34', 'Motet on Psalm 34', 'Mottetto sul Salmo 34', 'Motete sobre o Salmo 34', 'Motet sur le psaume 34', 'Motette über Psalm 34', 'Motectum'),
   'note': k('«Gustad y ved qué bueno es el Señor»: el salmo responsorial de hoy, sobre el Dios que está cerca de los atribulados.', '“O taste and see how gracious the Lord is”: today’s responsorial psalm, on the God who is near the brokenhearted.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=3bpggDDg2ro')]},
  {'title': 'Te Deum', 'lang': 'la', 'sub': k('Himno de acción de gracias', 'Hymn of thanksgiving', 'Inno di ringraziamento', 'Hino de ação de graças', 'Hymne d’action de grâce', 'Dankhymnus', 'Hymnus'),
   'note': k('«A ti, oh Dios, te alabamos»: el himno de la Iglesia de Roma en tiempos de Inocencio y Agustín.', '“We praise you, O God”: the hymn of the Church of Rome in the time of Innocent and Augustine.', '', '', '', '', ''),
   'listen': [listen('Cantus Planus Gregorian', 'chant', 'https://www.youtube.com/watch?v=N88eBGitrxA')]},
  {'title': 'Christus factus est · Bruckner', 'lang': 'la', 'sub': k('Gradual de la Semana Santa', 'Holy Week gradual', 'Graduale della Settimana Santa', 'Gradual da Semana Santa', 'Graduel de la Semaine sainte', 'Graduale der Karwoche', 'Graduale'),
   'note': k('«Cristo se hizo obediente hasta la cruz»: la hora de Jesús, que en el evangelio de hoy todavía no ha llegado.', '“Christ became obedient unto the cross”: the hour of Jesus, which in today’s Gospel has not yet come.', '', '', '', '', ''),
   'listen': [listen('S:t Jacobs Vokalensemble', 'choir', 'https://www.youtube.com/watch?v=_mVwruFeog0')]}],
 'playlistLabel': k('San Inocencio I: escucha las tres piezas seguidas', 'Saint Innocent I: play all three pieces', 'Sant’Innocenzo I: ascolta tutti i brani', 'Santo Inocêncio I: ouve todas as peças', 'Saint Innocent Ier : écoute les trois pièces', 'Heiliger Innozenz I.: alle Stücke anhören', 'Sanctus Innocentius: omnia audi'),
 'bookDeep': {'links': [CIC | {'lang': 'es'}],
  'es': {'title': 'Gracia y justificación, en el Catecismo', 'paras': [
   'El Catecismo de la Iglesia Católica dedica los números 1987 a 2029 a la gracia y a la justificación. Es la enseñanza que San Inocencio defendió junto con San Agustín frente a las ideas de Pelagio.',
   'Empieza explicando qué es la justificación: la gracia del Espíritu Santo nos purifica de nuestros pecados y nos comunica la justicia de Dios por la fe en Jesucristo y por el bautismo.',
   'El número 1996 lo dice en una frase breve: nuestra justificación es obra de la gracia de Dios. La gracia es el favor, el auxilio gratuito que Dios nos da para responder a su llamada.',
   'El número 2001 añade algo consolador: la preparación del hombre para acoger la gracia es ya una obra de la gracia. Dios empieza en nosotros lo que él mismo lleva a término.',
   'La última parte habla del mérito y de la santidad cristiana: todos estamos llamados a la plenitud de la vida cristiana, y el camino pasa por la cruz y por la alegría.',
   'Pelagio pensaba que el hombre podía salvarse casi solo con su esfuerzo. La Iglesia, con Inocencio y Agustín, enseñó que todo empieza con el regalo de Dios.',
   'El texto está gratis en la página del Vaticano. Estos números se leen en veinte minutos.']},
  'en': {'title': 'Grace and justification, in the Catechism', 'paras': [
   'The Catechism of the Catholic Church devotes numbers 1987 to 2029 to grace and justification. It is the teaching that Saint Innocent defended together with Saint Augustine against the ideas of Pelagius.',
   'It begins by explaining what justification is: the grace of the Holy Spirit cleanses us from our sins and communicates to us the righteousness of God through faith in Jesus Christ and through baptism.',
   'Number 1996 says it in one short sentence: our justification comes from the grace of God. Grace is the favor, the free help God gives us to respond to his call.',
   'Number 2001 adds something consoling: the preparation of man for the reception of grace is already a work of grace. God begins in us what he himself brings to completion.',
   'The last part speaks of merit and Christian holiness: all are called to the fullness of Christian life, and the way passes through the cross and through joy.',
   'Pelagius thought man could be saved almost by his own effort alone. The Church, with Innocent and Augustine, taught that everything begins with God’s gift.',
   'The text is free on the Vatican website, in Spanish. These numbers can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
