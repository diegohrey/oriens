import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 1 de marzo de 2027: lunes de la III semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-01'}
CE = {'label': 'Catholic Encyclopedia · St. David (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/04640b.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. David (New Advent)', 'url': CE['url']}
CADW = {'label': 'Cadw, patrimonio histórico de Gales · Saint David (en inglés)', 'url': 'https://cadw.gov.wales/sites/default/files/2019-05/Saint_David_EN.pdf'}
CADWEN = {'label': 'Cadw, Welsh historic environment service · Saint David', 'url': CADW['url']}
GE = {'label': 'Francisco · Gaudete et exsultate, exhortación apostólica sobre la llamada a la santidad, 19 de marzo de 2018 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/apost_exhortations/documents/papa-francesco_esortazione-ap_20180319_gaudete-et-exsultate.html'}
GEEN = {'label': 'Pope Francis · Gaudete et exsultate, apostolic exhortation on the call to holiness, March 19, 2018 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/apost_exhortations/documents/papa-francesco_esortazione-ap_20180319_gaudete-et-exsultate.html'}

AM = ('San David, / obispo y monje de Gales, / viviste con tus hermanos una vida sencilla y dura: / bebían agua, / comían pan y verduras, / y tiraban ellos mismos del arado, / sin ayuda de animales. // '
      'Según la tradición, / tus últimas palabras fueron: / hagan las cosas pequeñas, / las que me han visto hacer. // '
      'Hoy la primera lectura cuenta / que Naamán, un general extranjero enfermo de lepra, / se lavó siete veces en el río Jordán, / como le dijo el profeta Eliseo, / y quedó curado. / Y Jesús lo recuerda en el Evangelio: / la misericordia de Dios no tiene fronteras. // '
      'Señor, / enséñanos a confiar en lo sencillo, / y a servirte en las cosas pequeñas de cada día, / con alegría y con fe. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / como busca la cierva corrientes de agua, / así mi alma te busca a ti, Dios mío. / Mi alma tiene sed de Dios, / del Dios vivo. // '
      'Esta noche, / antes de dormir, / recuerda una cosa pequeña que hiciste hoy por amor: / un saludo, / una ayuda, / una sonrisa, / una palabra amable. / Y ofrécesela a Dios, / que ve lo escondido. // '
      'San David, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint David, bishop and monk of Wales, you lived with your brothers a simple, hard life: they drank water, ate bread and vegetables, and pulled the plough themselves, without the help of animals. According to tradition, your last words were: do the little things, the ones you have seen me do. '
         'Today the first reading tells how Naaman, a foreign general sick with leprosy, washed seven times in the river Jordan, as the prophet Elisha told him, and was healed. And Jesus recalls it in the Gospel: God’s mercy has no borders. '
         'Lord, teach us to trust in what is simple, and to serve you in the little things of each day, with joy and faith. Amen.')

D = {'date': '2027-03-01', 'slug': 'san-david-de-gales', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San David de Gales', 'title': 'Obispo y monje, patrono de Gales', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la III semana de Cuaresma · Martirologio: San David, obispo · 2 Re 5,1-15; Sal 42-43; Lc 4,24-30',
  'virtue': 'La fidelidad en lo pequeño',
  'gesture': 'Hoy haz con amor una cosa pequeña que nadie note.',
  'life': ['David, en galés Dewi, vivió en el siglo VI en el sudoeste de Gales. Las noticias sobre su vida llegan sobre todo de una biografía escrita cinco siglos después, que mezcla historia y leyenda, y que conviene leer con cuidado.',
           'Fue monje y fundó monasterios. Con sus hermanos llevaba una vida muy austera: según la tradición, bebían solo agua, comían pan y hierbas, y tiraban ellos mismos del arado, sin ayuda de animales. Fue obispo de Menevia, el lugar que hoy se llama St Davids, en Pembrokeshire, y tomó parte en el sínodo de Brefi.',
           'Partió al cielo a finales del siglo VI, probablemente un 1 de marzo. Según la tradición, antes de partir dijo a sus monjes: «Hagan las cosas pequeñas, las que me han visto hacer». En galés esa frase es muy conocida.',
           'El papa Calixto II lo canonizó en 1120. La catedral de St Davids, construida en su honor, fue uno de los grandes santuarios de la Edad Media. Es el patrono de Gales, y el 1 de marzo los galeses llevan en la solapa un puerro o un narciso.'],
  'facts': ['Sus monjes tiraban del arado sin ayuda de animales, según la tradición.', 'El papa Calixto II lo canonizó en 1120.', 'El 1 de marzo los galeses llevan un puerro o un narciso en su honor.'],
  'book': {'title': 'Gaudete et exsultate', 'author': 'Francisco, 2018', 'quote': 'Esta santidad a la que el Señor te llama irá creciendo con pequeños gestos.', 'cite': 'Gaudete et exsultate, 16', 'note': 'La exhortación del papa Francisco sobre la santidad en la vida diaria, la de los «santos de la puerta de al lado».'},
  'sources': [EV, CE, CADW],
  'nameNote': '«David» viene del hebreo y significa «el amado». En galés se dice Dewi.'},
 'en': {'name': 'Saint David of Wales', 'title': 'Bishop and monk, patron of Wales', 'prayer': PR_EN,
  'liturgy': 'Monday of the Third Week of Lent · Roman Martyrology: Saint David, bishop · 2 Kgs 5:1-15; Ps 42-43; Lk 4:24-30',
  'virtue': 'Faithfulness in little things',
  'gesture': 'Today do one small thing with love that no one will notice.',
  'life': ['David, in Welsh Dewi, lived in the sixth century in south-west Wales. What we know of his life comes mostly from a biography written five centuries later, which mixes history and legend and should be read with care.',
           'He was a monk and founded monasteries. With his brothers he led a very austere life: according to tradition, they drank only water, ate bread and herbs, and pulled the plough themselves, without the help of animals. He was bishop of Menevia, the place now called St Davids, in Pembrokeshire, and took part in the synod of Brefi.',
           'He went to heaven at the end of the sixth century, probably on a 1 March. According to tradition, before he went he told his monks: “Do the little things, the ones you have seen me do.” In Welsh this saying is very well known.',
           'Pope Callistus II canonized him in 1120. St Davids Cathedral, built in his honor, was one of the great shrines of the Middle Ages. He is the patron of Wales, and on 1 March the Welsh wear a leek or a daffodil on their lapel.'],
  'facts': ['His monks pulled the plough without the help of animals, according to tradition.', 'Pope Callistus II canonized him in 1120.', 'On 1 March the Welsh wear a leek or a daffodil in his honor.'],
  'book': {'title': 'Gaudete et exsultate', 'author': 'Pope Francis, 2018', 'quote': '', 'cite': '', 'note': 'Pope Francis’s exhortation on holiness in daily life, the holiness of “the saints next door.”'},
  'sources': [CEEN, CADWEN, GEEN],
  'nameNote': '“David” comes from Hebrew and means “beloved.” In Welsh it is Dewi.'},
 'short': {
  'it': ('San Davide del Galles', 'Vescovo e monaco, patrono del Galles', 'Oggi fai con amore una piccola cosa che nessuno noterà.', 'San Davide, prega per noi. Amen.', 'Fate le piccole cose.', 'La fedeltà nelle piccole cose'),
  'pt': ('São David de Gales', 'Bispo e monge, padroeiro do País de Gales', 'Hoje faz com amor uma coisa pequena que ninguém note.', 'São David, rogai por nós. Amém.', 'Fazei as coisas pequenas.', 'A fidelidade nas coisas pequenas'),
  'fr': ('Saint David du pays de Galles', 'Évêque et moine, patron du pays de Galles', 'Aujourd’hui, fais avec amour une petite chose que personne ne verra.', 'Saint David, prie pour nous. Amen.', 'Faites les petites choses.', 'La fidélité dans les petites choses'),
  'de': ('Heiliger David von Wales', 'Bischof und Mönch, Patron von Wales', 'Tu heute mit Liebe eine kleine Sache, die niemand bemerkt.', 'Heiliger David, bitte für uns. Amen.', 'Tut die kleinen Dinge.', 'Treue im Kleinen'),
  'la': ('Sanctus David Menevensis', 'Episcopus et monachus, patronus Cambriae', 'Hodie rem parvam cum amore fac.', 'Sancte David, ora pro nobis. Amen.', 'Facite res parvas.', 'Fidelitas in minimis')},
 'bookShort': ('Gaudete et exsultate', 'Franciscus'),
 'names': {'la': 'David', 'es': 'David', 'it': 'Davide', 'pt': 'David', 'fr': 'David', 'en': 'David', 'de': 'David', 'pl': 'Dawid', 'tl': 'David', 'sw': 'Daudi'},
 'feast': k('1 de marzo', 'March 1', '1 marzo', '1 de março', '1er mars', '1. März', 'Kalendis Martiis'),
 'places': [
  {'lat': 51.8818, 'lon': -5.2694, 'year': '589', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'St Davids, Gales', 'Su sede y su catedral.'), ('en', 'St Davids, Wales', 'His see and cathedral.'), ('it', 'St Davids', 'Cattedrale.'), ('pt', 'St Davids', 'Catedral.'), ('fr', 'St Davids', 'Cathédrale.'), ('de', 'St Davids', 'Kathedrale.'), ('la', 'Menevia', 'Cathedralis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San David', 'lead': 'El himno galés «Calon Lân», «Un corazón puro», cantado por un coro de hombres de Gales, el salmo 42 del día, «Como busca la cierva», en la música de Palestrina, y el «Asperges me», que recuerda el baño de Naamán en el Jordán.'},
                'en': {'title': 'Music for Saint David', 'lead': 'The Welsh hymn “Calon Lân,” “A pure heart,” sung by a Welsh male voice choir, the day’s Psalm 42, “As the deer longs,” set by Palestrina, and the “Asperges me,” which recalls Naaman’s washing in the Jordan.'}},
 'hymns': [
  {'title': 'Calon Lân', 'lang': 'cy', 'sub': k('Himno galés', 'Welsh hymn', 'Inno gallese', 'Hino galês', 'Hymne gallois', 'Walisische Hymne', 'Hymnus Cambricus'),
   'note': k('«No pido una vida de lujos, sino un corazón puro»: uno de los himnos más queridos de Gales.', '“I don’t ask for a life of luxury, but a pure heart”: one of the best-loved hymns of Wales.', '', '', '', '', ''),
   'listen': [listen('Dowlais Male Choir', 'choir', 'https://www.youtube.com/watch?v=ZfWiDA9_ch0')]},
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Salmo 42', 'Psalm 42', 'Salmo 42', 'Salmo 42', 'Psaume 42', 'Psalm 42', 'Psalmus XLI'),
   'note': k('«Como busca la cierva corrientes de agua, así mi alma te busca a ti, Dios mío»: el salmo de hoy, en la polifonía de Palestrina.', '“As the deer longs for running streams, so my soul longs for you, O God”: today’s psalm, in Palestrina’s polyphony.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=P7j1JEXWP3g')]},
  {'title': 'Asperges me', 'lang': 'la', 'sub': k('Antífona gregoriana', 'Gregorian antiphon', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('«Rocíame, Señor, y quedaré limpio»: el canto del agua que purifica, como el Jordán que curó a Naamán.', '“Sprinkle me, Lord, and I shall be clean”: the song of the water that purifies, like the Jordan that healed Naaman.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=pTElhpQOnG0')]}],
 'playlistLabel': k('San David: escucha las tres piezas seguidas', 'Saint David: play all three pieces', 'San Davide: ascolta tutti i brani', 'São David: ouve todas as peças', 'Saint David : écoute les trois pièces', 'Heiliger David: alle Stücke anhören', 'Sanctus David: omnia audi'),
 'bookDeep': {'links': [GE | {'lang': 'es'}, GEEN | {'lang': 'en'}],
  'es': {'title': 'Gaudete et exsultate', 'paras': [
   'El 19 de marzo de 2018, fiesta de San José, el papa Francisco publicó esta exhortación sobre la llamada a la santidad en el mundo actual. Su título, «Alégrense y regocíjense», viene de las bienaventuranzas.',
   'Su idea central es que la santidad no es solo para unos pocos, sino para todos, en la vida de cada día. El Papa habla de los «santos de la puerta de al lado»: padres que crían a sus hijos con amor, personas que trabajan para llevar el pan a casa, enfermos, religiosas ancianas que siguen sonriendo.',
   'En el número dieciséis dice que la santidad crece con pequeños gestos, y pone un ejemplo: una señora va al mercado, se encuentra con una vecina, empiezan a hablar y vienen las críticas; pero ella dice en su interior: no, no hablaré mal de nadie. Eso es un paso en la santidad.',
   'El segundo capítulo advierte contra dos enemigos sutiles de la santidad: creer que basta con saber, y creer que basta con el propio esfuerzo, sin la gracia.',
   'El tercer capítulo recorre las bienaventuranzas y el capítulo veinticinco de San Mateo, sobre las obras de misericordia. El cuarto describe notas de la santidad hoy, como la alegría, el humor, la audacia y la vida en comunidad. El quinto habla del combate espiritual y del discernimiento.',
   'La frase de San David, «hagan las cosas pequeñas», es casi un resumen de esta exhortación.',
   'El texto está gratis en la página del Vaticano. El primer capítulo se lee en veinte minutos.']},
  'en': {'title': 'Gaudete et exsultate', 'paras': [
   'On March 19, 2018, the feast of Saint Joseph, Pope Francis published this exhortation on the call to holiness in today’s world. Its title, “Rejoice and be glad,” comes from the Beatitudes.',
   'Its central idea is that holiness is not only for a few, but for everyone, in daily life. The Pope speaks of “the saints next door”: parents who raise their children with love, people who work to bring bread home, the sick, elderly religious sisters who keep smiling.',
   'In number sixteen he says that holiness grows through small gestures, and gives an example: a woman goes to the market, meets a neighbor, they begin to talk and the gossip starts; but she says inwardly: no, I will not speak badly of anyone. That is a step forward in holiness.',
   'The second chapter warns against two subtle enemies of holiness: thinking that knowledge is enough, and thinking that one’s own effort is enough, without grace.',
   'The third chapter goes through the Beatitudes and chapter twenty-five of Saint Matthew, on the works of mercy. The fourth describes signs of holiness today, such as joy, a sense of humor, boldness and life in community. The fifth speaks of spiritual combat and discernment.',
   'Saint David’s words, “do the little things,” are almost a summary of this exhortation.',
   'The text is free on the Vatican website, in English and Spanish. The first chapter can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
