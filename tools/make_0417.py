import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 17 de abril de 2027: sábado de la III semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-17'}
VN = {'label': 'Vatican News · Santos del 17 de abril: San Simeón y San Roberto, abad de Cîteaux', 'url': 'https://www.vaticannews.va/es/santos/04/17.html'}
SB = {'label': 'Benedicto XVI · Audiencia general del 9 de abril de 2008: San Benito de Nursia (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080409.html'}
SBEN = {'label': 'Benedict XVI · General Audience, April 9, 2008: Saint Benedict of Norcia (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2008/documents/hf_ben-xvi_aud_20080409.html'}

AM = ('Señor Jesús, / muchos de tus discípulos dijeron: / es duro este lenguaje, / ¿quién puede escucharlo? / Y desde entonces muchos se echaron atrás / y ya no andaban contigo. / Tú les habías dicho: / las palabras que os he hablado / son espíritu y son vida. // '
      'Entonces preguntaste a los Doce: / ¿también vosotros queréis marcharos? / Y Pedro te respondió: / Señor, ¿a quién iremos? / Tú tienes palabras de vida eterna; / nosotros creemos y sabemos / que tú eres el Santo de Dios. // '
      'Señor, / cuando tu palabra me cueste, / no me dejes marcharme. / Que hoy diga con Pedro: / ¿a quién iremos? / Solo tú tienes palabras de vida. // Y que tu Iglesia, como en los Hechos, / viva en paz / y crezca con el consuelo del Espíritu Santo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy pregunta: / ¿cómo pagaré al Señor / todo el bien que me ha hecho? // '
      'Hoy recordamos a San Roberto, / el abad que fundó el monasterio de Cîteaux / para vivir con sencillez la Regla de San Benito, / y que después volvió por obediencia / a su primer monasterio. // '
      'Esta noche, / antes de dormir, / da gracias a Dios / por tres cosas buenas de tu día. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, many of your disciples said: this saying is hard, who can accept it? And from then on many turned back and no longer walked with you. You had told them: the words I have spoken to you are spirit and life. Then you asked the Twelve: do you also want to leave? And Peter answered you: Lord, to whom shall we go? You have the words of eternal life; we have come to believe and know that you are the Holy One of God. '
         'Lord, when your word is hard for me, do not let me leave. May I say today with Peter: to whom shall we go? Only you have the words of life. And may your Church, as in the Acts, live in peace and grow with the comfort of the Holy Spirit. Amen.')

D = {'date': '2027-04-17', 'slug': 'san-roberto-de-molesmes', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Roberto de Molesmes', 'title': 'El abad que buscó a Dios en la sencillez', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la III semana de Pascua · Hch 9,31-42; Sal 115; Jn 6,60-69',
  'virtue': 'Obediencia',
  'gesture': 'Hoy haz con buen ánimo algo que te pidan aunque no te guste.',
  'life': ['Roberto nació en la región de Champaña, en Francia, hacia el año 1028. Muy joven se hizo monje benedictino, y por su vida de oración lo eligieron abad de varias comunidades.',
           'En 1075 fundó con un grupo de ermitaños el monasterio de Molesmes. Con los años la comunidad creció y se volvió rica, y Roberto sintió el deseo de volver a vivir la Regla de San Benito con más pobreza y sencillez.',
           'En 1098, con algunos monjes, entre ellos San Alberico y San Esteban Harding, fundó un nuevo monasterio en un lugar pantanoso llamado Cîteaux, cerca de Dijon. De allí nacieron los cistercienses, que con San Bernardo se extendieron por toda Europa.',
           'Al año siguiente, a petición de los monjes de Molesmes y por obediencia al papa, Roberto volvió a su primer monasterio, donde fue abad hasta que partió a la casa del Padre en 1111. Supo fundar y supo también dejar lo fundado en otras manos.'],
  'facts': ['San Roberto fundó el monasterio de Cîteaux en 1098.', 'De Cîteaux nació la orden de los cistercienses.', 'Por obediencia volvió a su monasterio de Molesmes, donde partió en 1111.'],
  'book': {'title': 'San Benito de Nursia', 'author': 'Benedicto XVI, 2008', 'quote': 'El Señor espera que respondamos diariamente con obras a sus santos consejos.', 'cite': 'Regla de San Benito, citada en la audiencia general del 9 de abril de 2008', 'note': 'La catequesis de Benedicto XVI sobre San Benito y su Regla, la que San Roberto quiso vivir con toda sencillez en Cîteaux.'},
  'sources': [EV, VN, SB],
  'nameNote': 'Roberto viene del germánico «hrod» y «berht»: brillante por su fama.'},
 'en': {'name': 'Saint Robert of Molesme', 'title': 'The abbot who sought God in simplicity', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Third Week of Easter · Acts 9:31-42; Ps 116; Jn 6:60-69',
  'virtue': 'Obedience',
  'gesture': 'Today do cheerfully something you are asked, even if you don’t like it.',
  'life': ['Robert was born in the region of Champagne, in France, around 1028. Very young he became a Benedictine monk, and because of his life of prayer he was chosen abbot of several communities.',
           'In 1075 he founded the monastery of Molesme with a group of hermits. Over the years the community grew and became rich, and Robert felt the desire to live the Rule of Saint Benedict again with more poverty and simplicity.',
           'In 1098, with some monks, among them Saint Alberic and Saint Stephen Harding, he founded a new monastery in a marshy place called Cîteaux, near Dijon. From there came the Cistercians, who with Saint Bernard spread across Europe.',
           'The next year, at the request of the monks of Molesme and in obedience to the pope, Robert returned to his first monastery, where he was abbot until he went home to the Father in 1111. He knew how to found, and also how to leave what he founded in other hands.'],
  'facts': ['Saint Robert founded the monastery of Cîteaux in 1098.', 'From Cîteaux came the Cistercian order.', 'In obedience he returned to his monastery of Molesme, where he went home to the Father in 1111.'],
  'book': {'title': 'Saint Benedict of Norcia', 'author': 'Benedict XVI, 2008', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Benedict and his Rule, the one Saint Robert wanted to live in all simplicity at Cîteaux.'},
  'sources': [SBEN],
  'nameNote': 'Robert comes from the Germanic “hrod” and “berht”: bright with fame.'},
 'short': {
  'it': ('San Roberto di Molesme', 'L’abate che cercò Dio nella semplicità', 'Oggi fai volentieri qualcosa che ti chiedono, anche se non ti piace.', 'Signore, da chi andremo? Tu hai parole di vita eterna. Amen.', 'Fondò Cîteaux nel 1098.', 'Obbedienza'),
  'pt': ('São Roberto de Molesme', 'O abade que buscou Deus na simplicidade', 'Hoje faz de bom grado algo que te pedirem, mesmo que não gostes.', 'Senhor, para quem iremos? Tu tens palavras de vida eterna. Amém.', 'Fundou Cîteaux em 1098.', 'Obediência'),
  'fr': ('Saint Robert de Molesme', 'L’abbé qui chercha Dieu dans la simplicité', 'Aujourd’hui, fais de bon cœur ce qu’on te demande, même sans plaisir.', 'Seigneur, à qui irions-nous ? Tu as les paroles de la vie éternelle. Amen.', 'Il fonda Cîteaux en 1098.', 'Obéissance'),
  'de': ('Heiliger Robert von Molesme', 'Der Abt, der Gott in der Einfachheit suchte', 'Tu heute gern etwas, worum man dich bittet, auch wenn es dir nicht gefällt.', 'Herr, zu wem sollen wir gehen? Du hast Worte des ewigen Lebens. Amen.', 'Er gründete 1098 Cîteaux.', 'Gehorsam'),
  'la': ('Sanctus Robertus Molismensis', 'Abbas qui Deum in simplicitate quaesivit', 'Hodie libenter oboedi.', 'Domine, ad quem ibimus? Amen.', 'Cistercium condidit.', 'Oboedientia')},
 'bookShort': ('Sanctus Benedictus de Nursia', 'Benedictus XVI'),
 'names': {'la': 'Robertus', 'es': 'Roberto', 'it': 'Roberto', 'pt': 'Roberto', 'fr': 'Robert', 'en': 'Robert', 'de': 'Robert', 'pl': 'Robert', 'tl': 'Roberto', 'sw': 'Roberto'},
 'feast': k('17 de abril', 'April 17', '17 aprile', '17 de abril', '17 avril', '17. April', 'XV Kalendas Maias'),
 'places': [
  {'lat': 47.1306, 'lon': 5.0989, 'year': '1098', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cîteaux, cerca de Dijon', 'Fundación del monasterio cisterciense.'), ('en', 'Cîteaux, near Dijon', 'Founding of the Cistercian monastery.'), ('it', 'Cîteaux', 'Fondazione di Cîteaux.'), ('pt', 'Cîteaux', 'Fundação de Cîteaux.'), ('fr', 'Cîteaux', 'Fondation de Cîteaux.'), ('de', 'Cîteaux', 'Gründung von Cîteaux.'), ('la', 'Cistercium', 'Coenobium conditum.')]}},
  {'lat': 47.9636, 'lon': 4.2369, 'year': '1111', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Molesmes', 'Su primer monasterio, adonde volvió.'), ('en', 'Molesme', 'His first monastery, to which he returned.'), ('it', 'Molesme', 'Il suo primo monastero.'), ('pt', 'Molesme', 'O seu primeiro mosteiro.'), ('fr', 'Molesme', 'Son premier monastère.'), ('de', 'Molesme', 'Sein erstes Kloster.'), ('la', 'Molismum', 'Primum coenobium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Roberto', 'lead': 'El «Benedictus», el cántico de Zacarías que los monjes cantan cada amanecer, en la voz de los cistercienses de Heiligenkreuz; «Regina caeli», la antífona de la Virgen en Pascua, y «O sacrum convivium» de Thomas Tallis, para el pan de vida del Evangelio de hoy.'},
                'en': {'title': 'Music for Saint Robert', 'lead': 'The “Benedictus,” the canticle of Zechariah monks sing at every dawn, in the voices of the Cistercians of Heiligenkreuz; “Regina caeli,” Our Lady’s Easter antiphon; and Thomas Tallis’s “O sacrum convivium,” for the bread of life in today’s Gospel.'}},
 'hymns': [
  {'title': 'Benedictus', 'lang': 'la', 'sub': k('Cántico de Zacarías, en Laudes', 'Canticle of Zechariah, at Lauds', 'Cantico di Zaccaria', 'Cântico de Zacarias', 'Cantique de Zacharie', 'Lobgesang des Zacharias', 'Canticum Zachariae'),
   'note': k('Lo cantan los monjes cada mañana desde hace siglos, también los hijos de Cîteaux.', 'Monks have sung it each morning for centuries, the sons of Cîteaux too.', '', '', '', '', ''),
   'listen': [listen('Monjes cistercienses de Stift Heiligenkreuz', 'chant', 'https://www.youtube.com/watch?v=n6pEF07fb2g')]},
  {'title': 'Regina caeli', 'lang': 'la', 'sub': k('Antífona mariana de Pascua', 'Marian antiphon of Easter', 'Antifona mariana di Pasqua', 'Antífona mariana da Páscoa', 'Antienne mariale de Pâques', 'Marianische Osterantiphon', 'Antiphona Mariana'),
   'note': k('«Reina del cielo, alégrate, aleluya»: los cistercienses dedicaron todos sus monasterios a la Virgen.', '“Queen of heaven, rejoice, alleluia”: the Cistercians dedicated all their monasteries to Our Lady.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'chant', 'https://www.youtube.com/watch?v=fkghcNdfpxs')]},
  {'title': 'O sacrum convivium · Tallis', 'lang': 'la', 'sub': k('Antífona eucarística', 'Eucharistic antiphon', 'Antifona eucaristica', 'Antífona eucarística', 'Antienne eucharistique', 'Eucharistische Antiphon', 'Antiphona'),
   'note': k('«Oh sagrado banquete, en que Cristo es nuestra comida»: para el pan de vida.', '“O sacred banquet, in which Christ is received”: for the bread of life.', '', '', '', '', ''),
   'listen': [listen('Choir of the Basilica of the National Shrine', 'polyphony', 'https://www.youtube.com/watch?v=1Lwc_dvODxA')]}],
 'playlistLabel': k('San Roberto: escucha las tres piezas seguidas', 'Saint Robert: play all three pieces', 'San Roberto: ascolta tutti i brani', 'São Roberto: ouve todas as peças', 'Saint Robert : écoute les trois pièces', 'Hl. Robert: alle Stücke anhören', 'S. Robertus: omnia audi'),
 'bookDeep': {'links': [SB | {'lang': 'es'}, SBEN | {'lang': 'en'}],
  'es': {'title': 'San Benito de Nursia', 'paras': [
   'El 9 de abril de 2008, Benedicto XVI habló en su audiencia general de San Benito, el santo cuyo nombre había elegido al ser elegido papa y el padre de los monjes de Occidente.',
   'Benito vivió tres años como ermitaño en Subiaco. Allí, dice el Papa, venció las tentaciones del orgullo, de la sensualidad y de la ira, y solo después empezó a guiar a otros.',
   'Hacia el año 529 se trasladó a Montecassino. El Papa explica que un monasterio en lo alto de un monte es un signo: la vida con Dios no se esconde, sino que ilumina a la sociedad.',
   'La Regla de San Benito une la oración y el trabajo. La oración es ante todo escuchar a Dios, y esa escucha se convierte en obras concretas de servicio a los hermanos.',
   'El abad, dice el Papa, debe ser un padre tierno y firme a la vez, que escucha a todos y sirve más que manda. Es lo que San Roberto quiso ser en Molesmes y en Cîteaux.',
   'Pablo VI nombró a San Benito patrono de Europa en 1964. Benedicto XVI dice que su Regla sigue siendo una luz para quien busca a Dios en medio de la vida ordinaria.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Benedict of Norcia', 'paras': [
   'On April 9, 2008, Benedict XVI spoke in his general audience about Saint Benedict, the saint whose name he had taken on becoming pope and the father of the monks of the West.',
   'Benedict lived three years as a hermit at Subiaco. There, the Pope says, he overcame the temptations of pride, sensuality and anger, and only afterwards began to guide others.',
   'Around 529 he moved to Montecassino. The Pope explains that a monastery on a mountain top is a sign: life with God is not hidden, but gives light to society.',
   'The Rule of Saint Benedict joins prayer and work. Prayer is above all listening to God, and that listening becomes concrete works of service to the brothers.',
   'The abbot, the Pope says, must be a father at once tender and firm, who listens to everyone and serves rather than commands. That is what Saint Robert wanted to be at Molesme and Cîteaux.',
   'Paul VI named Saint Benedict patron of Europe in 1964. Benedict XVI says his Rule is still a light for anyone who seeks God in the midst of ordinary life.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
