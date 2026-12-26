import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 9 de abril de 2027: viernes de la II semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-09'}
VN = {'label': 'Vatican News · Santos del 9 de abril: San Liborio, obispo de Le Mans', 'url': 'https://www.vaticannews.va/es/santos/04/09.html'}
SC = {'label': 'Benedicto XVI · Sacramentum caritatis, sobre la Eucaristía, 22 de febrero de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/apost_exhortations/documents/hf_ben-xvi_exh_20070222_sacramentum-caritatis.html'}
SCEN = {'label': 'Benedict XVI · Sacramentum caritatis, on the Eucharist, February 22, 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/apost_exhortations/documents/hf_ben-xvi_exh_20070222_sacramentum-caritatis.html'}

AM = ('Señor Jesús, / mucha gente te seguía, / y tú, al levantar los ojos, / le preguntaste a Felipe: / ¿de dónde sacaremos pan para que coman estos? / Andrés te dijo: / aquí hay un muchacho que tiene cinco panes de cebada y dos peces, / pero ¿qué es eso para tantos? // '
      'Tú mandaste que la gente se sentara en la hierba, / tomaste los panes, / diste gracias / y los repartiste / a los que estaban sentados, / y lo mismo los peces, / todo lo que quisieron. / Y con lo que sobró llenaron doce canastas. // '
      'Señor, / hoy te ofrezco lo poco que tengo, / mis cinco panes y mis dos peces, / para que tú lo multipliques / y alcance para otros. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / una cosa pido al Señor, / eso buscaré: / habitar en la casa del Señor / todos los días de mi vida. // '
      'Hoy recordamos a San Liborio, / obispo de Le Mans, en Francia, / que durante casi cincuenta años / cuidó de su pueblo y de los más pobres. // '
      'Esta noche, / antes de dormir, / da gracias a Dios por el pan de este día / y por quienes lo pusieron en tu mesa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, a great crowd was following you, and raising your eyes you asked Philip: where can we get bread for these people to eat? Andrew told you: there is a boy here who has five barley loaves and two fish, but what is that among so many? You had the people sit down on the grass, took the loaves, gave thanks and distributed them to those who were seated, and likewise the fish, as much as they wanted. '
         'And with what was left over they filled twelve baskets. Lord, today I offer you the little I have, my five loaves and my two fish, so that you may multiply it and it may be enough for others. Amen.')

D = {'date': '2027-04-09', 'slug': 'san-liborio', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Liborio', 'title': 'Pastor de Le Mans durante medio siglo', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la II semana de Pascua · Hch 5,34-42; Sal 26; Jn 6,1-15',
  'virtue': 'Fidelidad',
  'gesture': 'Hoy comparte tu comida o tu tiempo con alguien.',
  'life': ['Liborio fue el cuarto obispo de Le Mans, en Francia. Fue elegido en el año 348 y guió su diócesis durante cuarenta y nueve años, en el tiempo en que el Evangelio se extendía por la Galia.',
           'Según la tradición, ordenó a doscientos diecisiete sacerdotes y a ciento ochenta y seis diáconos. Se dedicó sobre todo a las obras de caridad con los más pobres.',
           'La tradición cuenta también que fue amigo de San Martín de Tours, el gran obispo de su tiempo en la Galia.',
           'En el año 836 sus reliquias fueron llevadas a Paderborn, en Alemania, y desde entonces las dos ciudades celebran juntas su amistad. Es patrono de Paderborn, donde cada verano se celebra en su honor una gran fiesta popular.'],
  'facts': ['San Liborio fue obispo de Le Mans durante cuarenta y nueve años.', 'Según la tradición, ordenó a doscientos diecisiete sacerdotes.', 'Sus reliquias fueron llevadas a Paderborn, en Alemania, en el año 836.'],
  'book': {'title': 'Sacramentum caritatis', 'author': 'Benedicto XVI, 2007', 'quote': 'Sacramento de la caridad, la Santísima Eucaristía es el don que Jesucristo hace de sí mismo.', 'cite': 'Sacramentum caritatis, 1', 'note': 'La exhortación de Benedicto XVI sobre la Eucaristía, el pan que Jesús multiplica para todos.'},
  'sources': [EV, VN, SC],
  'nameNote': 'Liborio es un nombre latino de origen incierto; quizá se relaciona con «liber», libre.'},
 'en': {'name': 'Saint Liborius', 'title': 'Shepherd of Le Mans for half a century', 'prayer': PR_EN,
  'liturgy': 'Friday of the Second Week of Easter · Acts 5:34-42; Ps 27; Jn 6:1-15',
  'virtue': 'Faithfulness',
  'gesture': 'Today share your food or your time with someone.',
  'life': ['Liborius was the fourth bishop of Le Mans, in France. He was elected in 348 and led his diocese for forty-nine years, at the time the Gospel was spreading through Gaul.',
           'According to tradition, he ordained two hundred and seventeen priests and one hundred and eighty-six deacons. He devoted himself above all to works of charity for the poorest.',
           'Tradition also says he was a friend of Saint Martin of Tours, the great bishop of his time in Gaul.',
           'In 836 his relics were taken to Paderborn, in Germany, and ever since the two cities have celebrated their friendship together. He is patron of Paderborn, where a great popular festival is held in his honor every summer.'],
  'facts': ['Saint Liborius was bishop of Le Mans for forty-nine years.', 'According to tradition, he ordained two hundred and seventeen priests.', 'His relics were taken to Paderborn, Germany, in 836.'],
  'book': {'title': 'Sacramentum caritatis', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s exhortation on the Eucharist, the bread Jesus multiplies for all.'},
  'sources': [SCEN],
  'nameNote': 'Liborius is a Latin name of uncertain origin; it may be related to “liber,” free.'},
 'short': {
  'it': ('San Liborio', 'Pastore di Le Mans per mezzo secolo', 'Oggi condividi il tuo cibo o il tuo tempo con qualcuno.', 'Signore, ti offro il poco che ho: moltiplicalo per gli altri. Amen.', 'Fu vescovo di Le Mans per quarantanove anni.', 'Fedeltà'),
  'pt': ('São Libório', 'Pastor de Le Mans durante meio século', 'Hoje partilha a tua comida ou o teu tempo com alguém.', 'Senhor, ofereço-te o pouco que tenho: multiplica-o para os outros. Amém.', 'Foi bispo de Le Mans durante quarenta e nove anos.', 'Fidelidade'),
  'fr': ('Saint Liboire', 'Pasteur du Mans pendant un demi-siècle', 'Aujourd’hui, partage ton repas ou ton temps avec quelqu’un.', 'Seigneur, je t’offre le peu que j’ai : multiplie-le pour les autres. Amen.', 'Il fut évêque du Mans pendant quarante-neuf ans.', 'Fidélité'),
  'de': ('Heiliger Liborius', 'Hirte von Le Mans ein halbes Jahrhundert lang', 'Teile heute dein Essen oder deine Zeit mit jemandem.', 'Herr, ich bringe dir das Wenige, das ich habe: vermehre es für andere. Amen.', 'Er war neunundvierzig Jahre Bischof von Le Mans.', 'Treue'),
  'la': ('Sanctus Liborius', 'Pastor Cenomannensis', 'Hodie cibum aut tempus tuum communica.', 'Domine, multiplica parva mea. Amen.', 'Episcopus Cenomannensis per XLIX annos.', 'Fidelitas')},
 'bookShort': ('Sacramentum caritatis', 'Benedictus XVI'),
 'names': {'la': 'Liborius', 'es': 'Liborio', 'it': 'Liborio', 'pt': 'Libório', 'fr': 'Liboire', 'en': 'Liborius', 'de': 'Liborius', 'pl': 'Liboriusz', 'tl': 'Liborio', 'sw': 'Liborio'},
 'feast': k('9 de abril', 'April 9', '9 aprile', '9 de abril', '9 avril', '9. April', 'V Idus Apriles'),
 'places': [
  {'lat': 48.0061, 'lon': 0.1996, 'year': '348', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Le Mans, Francia', 'Liborio es obispo durante cuarenta y nueve años.'), ('en', 'Le Mans, France', 'Liborius is bishop for forty-nine years.'), ('it', 'Le Mans, Francia', 'Liborio vescovo.'), ('pt', 'Le Mans, França', 'Libório, bispo.'), ('fr', 'Le Mans', 'Liboire, évêque.'), ('de', 'Le Mans, Frankreich', 'Liborius, Bischof.'), ('la', 'Cenomanum', 'Liborius episcopus.')]}},
  {'lat': 51.7189, 'lon': 8.7575, 'year': '836', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Paderborn, Alemania', 'Llegan sus reliquias; es patrono de la ciudad.'), ('en', 'Paderborn, Germany', 'His relics arrive; he is the city’s patron.'), ('it', 'Paderborn, Germania', 'Arrivano le reliquie.'), ('pt', 'Paderborn, Alemanha', 'Chegam as relíquias.'), ('fr', 'Paderborn, Allemagne', 'Arrivée des reliques.'), ('de', 'Paderborn', 'Ankunft der Reliquien.'), ('la', 'Paderborna', 'Reliquiae advehuntur.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Liborio', 'lead': '«O sacrum convivium», «oh sagrado banquete», de Thomas Tallis, para el pan que Jesús multiplica; «The Lord is my light», el salmo 26 del día en la música de John Rutter, y «Ecce sacerdos magnus», «he aquí el gran sacerdote», el canto con que se recibe a un obispo, en la versión de Anton Bruckner.'},
                'en': {'title': 'Music for Saint Liborius', 'lead': '“O sacrum convivium,” “O sacred banquet,” by Thomas Tallis, for the bread Jesus multiplies; “The Lord is my light,” the day’s Psalm 27 set by John Rutter; and “Ecce sacerdos magnus,” “behold the great priest,” the chant that welcomes a bishop, in Anton Bruckner’s setting.'}},
 'hymns': [
  {'title': 'O sacrum convivium · Tallis', 'lang': 'la', 'sub': k('Antífona de Santo Tomás de Aquino', 'Antiphon by Saint Thomas Aquinas', 'Antifona di san Tommaso', 'Antífona de São Tomás', 'Antienne de saint Thomas', 'Antiphon des hl. Thomas', 'Antiphona'),
   'note': k('«Oh sagrado banquete, en que Cristo es nuestra comida»: el pan multiplicado se hace Eucaristía.', '“O sacred banquet, in which Christ is received”: the multiplied bread becomes the Eucharist.', '', '', '', '', ''),
   'listen': [listen('Choir of the Basilica of the National Shrine', 'polyphony', 'https://www.youtube.com/watch?v=1Lwc_dvODxA')]},
  {'title': 'The Lord is my light · Rutter', 'lang': 'en', 'sub': k('Salmo 26', 'Psalm 27', 'Salmo 27', 'Salmo 27', 'Psaume 27', 'Psalm 27', 'Psalmus XXVI'),
   'note': k('«El Señor es mi luz y mi salvación»: el salmo de hoy, que pide habitar en la casa del Señor.', '“The Lord is my light and my salvation”: today’s psalm, which asks to dwell in the house of the Lord.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=1KXsmd4a2Bs')]},
  {'title': 'Ecce sacerdos magnus · Bruckner', 'lang': 'la', 'sub': k('Para la llegada de un obispo', 'For the arrival of a bishop', 'Per l’arrivo di un vescovo', 'Para a chegada de um bispo', 'Pour l’arrivée d’un évêque', 'Zum Empfang eines Bischofs', 'In adventu episcopi'),
   'note': k('El canto solemne con que las iglesias reciben a su pastor, para un obispo de medio siglo.', 'The solemn chant with which churches welcome their shepherd, for a bishop of half a century.', '', '', '', '', ''),
   'listen': [listen('John Eliot Gardiner', 'choir', 'https://www.youtube.com/watch?v=3cnO7FdWicc')]}],
 'playlistLabel': k('San Liborio: escucha las tres piezas seguidas', 'Saint Liborius: play all three pieces', 'San Liborio: ascolta tutti i brani', 'São Libório: ouve todas as peças', 'Saint Liboire : écoute les trois pièces', 'Hl. Liborius: alle Stücke anhören', 'S. Liborius: omnia audi'),
 'bookDeep': {'links': [SC | {'lang': 'es'}, SCEN | {'lang': 'en'}],
  'es': {'title': 'Sacramentum caritatis', 'paras': [
   'El 22 de febrero de 2007, Benedicto XVI publicó la exhortación apostólica Sacramentum caritatis, después del Sínodo de los Obispos de 2005 dedicado a la Eucaristía.',
   'Empieza con una frase que lo resume todo: la Eucaristía es el sacramento de la caridad, el don que Jesucristo hace de sí mismo, revelándonos el amor infinito de Dios por cada persona.',
   'La primera parte presenta la Eucaristía como misterio que se ha de creer: el don de la Trinidad, la Última Cena, el Espíritu Santo que transforma el pan y el vino, y su relación con la Iglesia y con los demás sacramentos.',
   'La segunda la presenta como misterio que se ha de celebrar: la belleza de la liturgia, la Palabra de Dios, la participación de los fieles, la adoración y el domingo como día del Señor.',
   'La tercera habla del misterio que se ha de vivir: quien recibe a Cristo aprende a vivir como él, y la Eucaristía se convierte en servicio, en compromiso con los pobres y en cuidado de la creación.',
   'El Evangelio de hoy, el de los cinco panes y los dos peces, ilumina esa última parte: Jesús no solo da de comer, sino que enseña a compartir lo poco que tenemos para que alcance para todos.',
   'El texto está gratis en la página del Vaticano. Su introducción y su conclusión se leen en diez minutos.']},
  'en': {'title': 'Sacramentum caritatis', 'paras': [
   'On February 22, 2007, Benedict XVI published the apostolic exhortation Sacramentum caritatis, after the 2005 Synod of Bishops devoted to the Eucharist.',
   'It begins with a sentence that sums everything up: the Eucharist is the sacrament of charity, the gift Jesus Christ makes of himself, revealing to us God’s infinite love for every person.',
   'The first part presents the Eucharist as a mystery to be believed: the gift of the Trinity, the Last Supper, the Holy Spirit who transforms the bread and wine, and its relation to the Church and the other sacraments.',
   'The second presents it as a mystery to be celebrated: the beauty of the liturgy, the Word of God, the participation of the faithful, adoration and Sunday as the Lord’s day.',
   'The third speaks of the mystery to be lived: whoever receives Christ learns to live like him, and the Eucharist becomes service, commitment to the poor and care for creation.',
   'Today’s Gospel, of the five loaves and two fish, sheds light on that last part: Jesus not only feeds people, but teaches us to share the little we have so that it is enough for all.',
   'The text is free on the Vatican website. Its introduction and conclusion take ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
