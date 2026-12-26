import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 13 de abril de 2027: martes de la III semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-13'}
VN = {'label': 'Vatican News · Santos del 13 de abril: San Martín I, papa', 'url': 'https://www.vaticannews.va/es/santos/04/13.html'}
MX = {'label': 'Benedicto XVI · Audiencia general del 25 de junio de 2008: San Máximo el Confesor (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080625.html'}
MXEN = {'label': 'Benedict XVI · General Audience, June 25, 2008: Saint Maximus the Confessor (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2008/documents/hf_ben-xvi_aud_20080625.html'}

AM = ('Señor Jesús, / la gente te pidió una señal: / nuestros padres comieron el maná en el desierto. / Y tú les respondiste: / no fue Moisés quien os dio pan del cielo; / es mi Padre el que os da el verdadero pan del cielo. / El pan de Dios es el que baja del cielo / y da la vida al mundo. // '
      'Ellos te dijeron: / Señor, danos siempre de ese pan. / Y tú les dijiste: / yo soy el pan de vida. / El que viene a mí no pasará hambre, / y el que cree en mí nunca tendrá sed. // '
      'Señor, / danos hoy ese pan, / y que nuestra hambre más profunda / solo se sacie en ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / a tus manos, Señor, encomiendo mi espíritu. // '
      'Hoy Esteban, mientras lo apedreaban, / rezaba por los que le hacían daño: / Señor, no les tengas en cuenta este pecado. // '
      'Hoy recordamos también al papa San Martín, / que defendió la fe de la Iglesia / y sufrió por ella el destierro. // '
      'Esta noche, / antes de dormir, / pon tu espíritu en manos de Dios / y perdona de corazón. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, the people asked you for a sign: our ancestors ate manna in the desert. And you answered them: it was not Moses who gave you bread from heaven; it is my Father who gives you the true bread from heaven. The bread of God is the one who comes down from heaven and gives life to the world. They said to you: Lord, give us this bread always. '
         'And you told them: I am the bread of life. Whoever comes to me will never hunger, and whoever believes in me will never thirst. Lord, give us that bread today, and may our deepest hunger be satisfied only in you. Amen.')

D = {'date': '2027-04-13', 'slug': 'san-martin-i-papa', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Martín I, papa', 'title': 'El papa que defendió la fe desde el destierro', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la III semana de Pascua · Hch 7,51–8,1a; Sal 30; Jn 6,30-35',
  'virtue': 'Firmeza en la fe',
  'gesture': 'Hoy perdona de corazón a alguien que te hizo daño.',
  'life': ['Martín nació en Todi, en Italia, a fines del siglo VI, y fue elegido papa en el año 649. En su tiempo se discutía una pregunta importante: si Jesús, verdadero Dios y verdadero hombre, tenía también una voluntad humana verdadera.',
           'El emperador de Constantinopla había prohibido hablar del tema. Pero Martín reunió ese mismo año un concilio en la basílica de Letrán, en Roma, que enseñó con claridad que Cristo tiene dos voluntades, la divina y la humana, unidas sin confusión. San Máximo el Confesor lo ayudó con su teología.',
           'El emperador se enfadó. En 653 Martín fue detenido en Roma, llevado preso a Constantinopla y después desterrado a Quersoneso, en Crimea, lejos de su Iglesia.',
           'Allí partió a la casa del Padre en el año 655, fiel hasta el final. La Iglesia lo venera como mártir. En la primera lectura de hoy, Esteban, el primer mártir, perdona a quienes lo apedrean: San Martín siguió su mismo camino.'],
  'facts': ['San Martín I fue elegido papa en el año 649.', 'Reunió un concilio en Letrán que enseñó que Cristo tiene dos voluntades.', 'Fue desterrado a Crimea, donde partió a la casa del Padre en 655.'],
  'book': {'title': 'San Máximo el Confesor', 'author': 'Benedicto XVI, 2008', 'quote': 'Cambiando la voluntad humana por la voluntad divina nace el verdadero hombre.', 'cite': 'Audiencia general del 25 de junio de 2008', 'note': 'La catequesis de Benedicto XVI sobre San Máximo, el monje que ayudó a San Martín I a defender las dos voluntades de Cristo.'},
  'sources': [EV, VN, MX],
  'nameNote': 'Martín viene del latín Martinus, «consagrado a Marte», un nombre que los cristianos hicieron suyo por San Martín de Tours.'},
 'en': {'name': 'Saint Martin I, Pope', 'title': 'The pope who defended the faith from exile', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Third Week of Easter · Acts 7:51–8:1a; Ps 31; Jn 6:30-35',
  'virtue': 'Steadfast faith',
  'gesture': 'Today forgive from the heart someone who hurt you.',
  'life': ['Martin was born in Todi, Italy, at the end of the sixth century, and was elected pope in 649. In his time an important question was being debated: whether Jesus, true God and true man, also had a true human will.',
           'The emperor in Constantinople had forbidden discussion of the matter. But that same year Martin gathered a council in the Lateran basilica in Rome, which taught clearly that Christ has two wills, divine and human, united without confusion. Saint Maximus the Confessor helped him with his theology.',
           'The emperor was angered. In 653 Martin was arrested in Rome, taken as a prisoner to Constantinople and then exiled to Chersonesus, in Crimea, far from his Church.',
           'There he went home to the Father in 655, faithful to the end. The Church venerates him as a martyr. In today’s first reading, Stephen, the first martyr, forgives those who stone him: Saint Martin followed the same path.'],
  'facts': ['Saint Martin I was elected pope in 649.', 'He gathered a council at the Lateran that taught that Christ has two wills.', 'He was exiled to Crimea, where he went home to the Father in 655.'],
  'book': {'title': 'Saint Maximus the Confessor', 'author': 'Benedict XVI, 2008', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Maximus, the monk who helped Saint Martin I defend Christ’s two wills.'},
  'sources': [MXEN],
  'nameNote': 'Martin comes from the Latin Martinus, “devoted to Mars,” a name Christians made their own through Saint Martin of Tours.'},
 'short': {
  'it': ('San Martino I, papa', 'Il papa che difese la fede dall’esilio', 'Oggi perdona di cuore chi ti ha fatto del male.', 'Signore, dacci sempre questo pane. Amen.', 'Fu esiliato in Crimea.', 'Fermezza nella fede'),
  'pt': ('São Martinho I, papa', 'O papa que defendeu a fé no exílio', 'Hoje perdoa de coração a quem te magoou.', 'Senhor, dá-nos sempre deste pão. Amém.', 'Foi exilado na Crimeia.', 'Firmeza na fé'),
  'fr': ('Saint Martin Ier, pape', 'Le pape qui défendit la foi en exil', 'Aujourd’hui, pardonne de tout cœur à qui t’a blessé.', 'Seigneur, donne-nous toujours de ce pain. Amen.', 'Il fut exilé en Crimée.', 'Fermeté dans la foi'),
  'de': ('Heiliger Martin I., Papst', 'Der Papst, der den Glauben im Exil verteidigte', 'Vergib heute von Herzen jemandem, der dich verletzt hat.', 'Herr, gib uns immer dieses Brot. Amen.', 'Er wurde auf die Krim verbannt.', 'Festigkeit im Glauben'),
  'la': ('Sanctus Martinus I, papa', 'Papa qui fidem in exsilio defendit', 'Hodie ex corde ignosce.', 'Domine, semper da nobis panem hunc. Amen.', 'In Chersonesum relegatus est.', 'Firmitas fidei')},
 'bookShort': ('Sanctus Maximus Confessor', 'Benedictus XVI'),
 'names': {'la': 'Martinus', 'es': 'Martín', 'it': 'Martino', 'pt': 'Martinho', 'fr': 'Martin', 'en': 'Martin', 'de': 'Martin', 'pl': 'Marcin', 'tl': 'Martin', 'sw': 'Martino'},
 'feast': k('13 de abril', 'April 13', '13 aprile', '13 de abril', '13 avril', '13. April', 'Idibus Aprilibus'),
 'places': [
  {'lat': 41.8859, 'lon': 12.5057, 'year': '649', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, San Juan de Letrán', 'Concilio sobre las dos voluntades de Cristo.'), ('en', 'Rome, Saint John Lateran', 'Council on Christ’s two wills.'), ('it', 'Roma, Laterano', 'Concilio Lateranense.'), ('pt', 'Roma, Latrão', 'Concílio de Latrão.'), ('fr', 'Rome, Latran', 'Concile du Latran.'), ('de', 'Rom, Lateran', 'Laterankonzil.'), ('la', 'Roma, Lateranum', 'Concilium Lateranense.')]}},
  {'lat': 44.6115, 'lon': 33.4932, 'year': '655', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Quersoneso, Crimea', 'Lugar de su destierro.'), ('en', 'Chersonesus, Crimea', 'Place of his exile.'), ('it', 'Chersoneso, Crimea', 'Luogo dell’esilio.'), ('pt', 'Quersoneso, Crimeia', 'Lugar do exílio.'), ('fr', 'Chersonèse, Crimée', 'Lieu de l’exil.'), ('de', 'Chersones, Krim', 'Ort des Exils.'), ('la', 'Chersonesus', 'Locus exsilii.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Martín I', 'lead': '«I am the bread of life», «yo soy el pan de vida», el Evangelio de hoy en el canto de Suzanne Toolan; «In manus tuas», «a tus manos, Señor», el salmo del día en la polifonía de John Sheppard, y «Tu es pastor ovium», «tú eres el pastor de las ovejas», el motete de Palestrina para los papas.'},
                'en': {'title': 'Music for Saint Martin I', 'lead': '“I am the bread of life,” today’s Gospel in Suzanne Toolan’s hymn; “In manus tuas,” “into your hands, Lord,” the day’s psalm in John Sheppard’s polyphony; and “Tu es pastor ovium,” “you are the shepherd of the sheep,” Palestrina’s motet for the popes.'}},
 'hymns': [
  {'title': 'I am the bread of life · Toolan', 'lang': 'en', 'sub': k('Canto sobre Juan 6', 'Hymn on John 6', 'Canto su Giovanni 6', 'Canto sobre João 6', 'Chant sur Jean 6', 'Lied über Johannes 6', 'Cantus'),
   'note': k('«Yo soy el pan de vida; el que viene a mí no pasará hambre»: el Evangelio de hoy, cantado.', '“I am the bread of life; whoever comes to me shall not hunger”: today’s Gospel, sung.', '', '', '', '', ''),
   'listen': [listen('MusicMinistry', 'voice', 'https://www.youtube.com/watch?v=1RaGkqtDE80')]},
  {'title': 'In manus tuas · Sheppard', 'lang': 'la', 'sub': k('Responsorio de Completas, salmo 30', 'Compline responsory, Psalm 31', 'Responsorio di Compieta', 'Responsório de Completas', 'Répons des Complies', 'Komplet-Responsorium', 'Responsorium ad Completorium'),
   'note': k('«A tus manos, Señor, encomiendo mi espíritu»: el salmo de hoy y la oración de cada noche.', '“Into your hands, Lord, I commend my spirit”: today’s psalm and the prayer of every night.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=kkbF5jSi7ZA')]},
  {'title': 'Tu es pastor ovium · Palestrina', 'lang': 'la', 'sub': k('Motete para los papas', 'Motet for the popes', 'Mottetto per i papi', 'Moteto para os papas', 'Motet pour les papes', 'Motette für die Päpste', 'Motettum'),
   'note': k('«Tú eres el pastor de las ovejas, el príncipe de los apóstoles»: para un papa que no abandonó a su rebaño.', '“You are the shepherd of the sheep, prince of the apostles”: for a pope who did not abandon his flock.', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=uGByXr88Mqc')]}],
 'playlistLabel': k('San Martín I: escucha las tres piezas seguidas', 'Saint Martin I: play all three pieces', 'San Martino I: ascolta tutti i brani', 'São Martinho I: ouve todas as peças', 'Saint Martin Ier : écoute les trois pièces', 'Hl. Martin I.: alle Stücke anhören', 'S. Martinus I: omnia audi'),
 'bookDeep': {'links': [MX | {'lang': 'es'}, MXEN | {'lang': 'en'}],
  'es': {'title': 'San Máximo el Confesor', 'paras': [
   'El 25 de junio de 2008, Benedicto XVI dedicó su audiencia general a San Máximo el Confesor, monje y teólogo del siglo VII, el gran compañero de San Martín I en la defensa de la fe.',
   'Máximo nació en Palestina hacia el año 580 y se hizo monje. Fue llamado «el Confesor» porque defendió la fe con valentía, aunque eso le costó persecución y destierro.',
   'El Papa explica la cuestión que estaba en juego: algunos decían que Cristo solo tenía una voluntad, la divina. Máximo respondía que un hombre sin voluntad humana no es un hombre completo, y que Cristo asumió de verdad nuestra voluntad humana, sin pecado.',
   'Máximo participó en el concilio de Letrán de 649, convocado por San Martín I, que confirmó esa enseñanza. Por eso los dos fueron perseguidos y terminaron sus vidas en el destierro.',
   'El centro de la catequesis es el huerto de Getsemaní: allí Jesús dice «no se haga mi voluntad, sino la tuya». La voluntad humana de Cristo dice sí a la del Padre, y en ese sí está nuestra salvación.',
   'El Papa saca una consecuencia para nosotros: la libertad humana no se pierde al decir sí a Dios, sino que llega a su plenitud. Cambiando la voluntad humana por la voluntad divina nace el verdadero hombre.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Maximus the Confessor', 'paras': [
   'On June 25, 2008, Benedict XVI devoted his general audience to Saint Maximus the Confessor, a seventh-century monk and theologian, Saint Martin I’s great companion in defending the faith.',
   'Maximus was born in Palestine around 580 and became a monk. He was called “the Confessor” because he defended the faith bravely, though it cost him persecution and exile.',
   'The Pope explains the question at stake: some said Christ had only one will, the divine. Maximus answered that a man without a human will is not a complete man, and that Christ truly took on our human will, without sin.',
   'Maximus took part in the Lateran council of 649, called by Saint Martin I, which confirmed this teaching. That is why both were persecuted and ended their lives in exile.',
   'The heart of the catechesis is the garden of Gethsemane: there Jesus says “not my will, but yours be done.” Christ’s human will says yes to the Father’s, and in that yes is our salvation.',
   'The Pope draws a conclusion for us: human freedom is not lost by saying yes to God, but reaches its fullness. By exchanging the human will for the divine will, the true human being is born.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
