import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 6 de abril de 2027: martes de la II semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-06'}
VN = {'label': 'Vatican News · Santos del 6 de abril: Santa Gala, viuda romana', 'url': 'https://www.vaticannews.va/es/santos/04/06.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 31 de enero de 2007: Bernabé, Silas y Apolo (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070131.html'}
BXEN = {'label': 'Benedict XVI · General Audience, January 31, 2007: Barnabas, Silas and Apollos (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070131.html'}

AM = ('Señor Jesús, / Nicodemo vino a verte de noche, / y tú le dijiste: / tenéis que nacer de nuevo. / El viento sopla donde quiere: / oyes su ruido, / pero no sabes de dónde viene ni a dónde va. / Así es todo el que ha nacido del Espíritu. // '
      'Y le dijiste también: / lo mismo que Moisés levantó la serpiente en el desierto, / así tiene que ser levantado el Hijo del hombre, / para que todo el que cree en él / tenga vida eterna. // '
      'Hoy los Hechos nos cuentan / que los creyentes tenían un solo corazón y una sola alma, / y que Bernabé vendió un campo / y puso el dinero a los pies de los apóstoles. // '
      'Señor, / haznos nacer de nuevo cada mañana, / y danos un corazón generoso. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / el Señor reina, / vestido de majestad. // '
      'Hoy recordamos a Santa Gala, / una viuda de Roma / que entregó su vida a Dios y a los pobres, / y vivió muchos años en oración / junto a la basílica de San Pedro. // '
      'Esta noche, / antes de dormir, / pide al Espíritu Santo / que sople en tu vida como el viento, / y que mañana te despierte con un corazón nuevo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, Nicodemus came to you by night, and you told him: you must be born again. The wind blows where it wills: you hear its sound, but you do not know where it comes from or where it goes. So it is with everyone born of the Spirit. And you told him too: just as Moses lifted up the serpent in the desert, so must the Son of Man be lifted up, so that everyone who believes in him may have eternal life. '
         'Today the Acts tell us that the believers were of one heart and one soul, and that Barnabas sold a field and laid the money at the apostles’ feet. Lord, make us be born again every morning, and give us a generous heart. Amen.')

D = {'date': '2027-04-06', 'slug': 'santa-gala', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Gala', 'title': 'Viuda de Roma, amiga de los pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la II semana de Pascua · Hch 4,32-37; Sal 92; Jn 3,7b-15',
  'virtue': 'Generosidad',
  'gesture': 'Hoy comparte algo tuyo con quien lo necesita.',
  'life': ['Gala nació en Roma en el siglo VI, en una de las familias más importantes de la ciudad: era hija del cónsul Símaco.',
           'Se casó muy joven, pero quedó viuda antes de cumplir un año de matrimonio. Su familia quería que volviera a casarse, y ella decidió no hacerlo y consagrar su vida a Dios.',
           'Se retiró a vivir junto a la basílica de San Pedro, en una comunidad de mujeres dedicadas a la oración. Allí pasó muchos años, con una vida sencilla, ayunando y sirviendo a los pobres.',
           'San Gregorio Magno, que fue Papa unas décadas después, cuenta su historia en sus Diálogos, y según ese relato Gala partió a la casa del Padre hacia el año 550, en paz y llena de confianza en Dios.'],
  'facts': ['Santa Gala era hija del cónsul romano Símaco.', 'Quedó viuda antes de cumplir un año de matrimonio y consagró su vida a Dios.', 'San Gregorio Magno cuenta su historia en sus Diálogos.'],
  'book': {'title': 'Bernabé, Silas y Apolo', 'author': 'Benedicto XVI, 2007', 'quote': 'La santidad no consiste en no equivocarse o no pecar nunca.', 'cite': 'Audiencia general del 31 de enero de 2007', 'note': 'La catequesis de Benedicto XVI sobre Bernabé, el hombre generoso de la primera lectura de hoy, y otros dos compañeros de San Pablo.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Gala es un nombre latino, Galla, que quiere decir «la de la Galia».'},
 'en': {'name': 'Saint Galla', 'title': 'Widow of Rome, friend of the poor', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Second Week of Easter · Acts 4:32-37; Ps 93; Jn 3:7b-15',
  'virtue': 'Generosity',
  'gesture': 'Today share something of yours with someone who needs it.',
  'life': ['Galla was born in Rome in the sixth century, in one of the city’s most important families: she was the daughter of the consul Symmachus.',
           'She married very young, but was widowed before a year of marriage had passed. Her family wanted her to marry again, and she chose not to and to consecrate her life to God.',
           'She withdrew to live near the basilica of Saint Peter, in a community of women devoted to prayer. There she spent many years, living simply, fasting and serving the poor.',
           'Saint Gregory the Great, who became Pope a few decades later, tells her story in his Dialogues, and according to that account Galla went home to the Father around the year 550, in peace and full of trust in God.'],
  'facts': ['Saint Galla was the daughter of the Roman consul Symmachus.', 'She was widowed before a year of marriage and consecrated her life to God.', 'Saint Gregory the Great tells her story in his Dialogues.'],
  'book': {'title': 'Barnabas, Silas and Apollos', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Barnabas, the generous man of today’s first reading, and two other companions of Saint Paul.'},
  'sources': [BXEN],
  'nameNote': 'Galla is a Latin name meaning “the woman from Gaul.”'},
 'short': {
  'it': ('Santa Galla', 'Vedova di Roma, amica dei poveri', 'Oggi condividi qualcosa di tuo con chi ne ha bisogno.', 'Signore, facci rinascere ogni mattina e donaci un cuore generoso. Amen.', 'Era figlia del console Simmaco.', 'Generosità'),
  'pt': ('Santa Gala', 'Viúva de Roma, amiga dos pobres', 'Hoje partilha algo teu com quem precisa.', 'Senhor, faz-nos renascer cada manhã e dá-nos um coração generoso. Amém.', 'Era filha do cônsul Símaco.', 'Generosidade'),
  'fr': ('Sainte Galla', 'Veuve de Rome, amie des pauvres', 'Aujourd’hui, partage quelque chose avec qui en a besoin.', 'Seigneur, fais-nous renaître chaque matin et donne-nous un cœur généreux. Amen.', 'Elle était fille du consul Symmaque.', 'Générosité'),
  'de': ('Heilige Galla', 'Witwe in Rom, Freundin der Armen', 'Teile heute etwas mit jemandem, der es braucht.', 'Herr, lass uns jeden Morgen neu geboren werden und schenke uns ein großzügiges Herz. Amen.', 'Sie war Tochter des Konsuls Symmachus.', 'Großzügigkeit'),
  'la': ('Sancta Galla', 'Vidua Romana, pauperum amica', 'Hodie aliquid cum egenis communica.', 'Domine, da nobis cor generosum. Amen.', 'Filia Symmachi consulis.', 'Liberalitas')},
 'bookShort': ('Barnabas, Silas et Apollo', 'Benedictus XVI'),
 'names': {'la': 'Galla', 'es': 'Gala', 'it': 'Galla', 'pt': 'Gala', 'fr': 'Galla', 'en': 'Galla', 'de': 'Galla', 'pl': 'Galla', 'tl': 'Gala', 'sw': 'Gala'},
 'feast': k('6 de abril', 'April 6', '6 aprile', '6 de abril', '6 avril', '6. April', 'VIII Idus Apriles'),
 'places': [
  {'lat': 41.9022, 'lon': 12.4539, 'year': '550', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, junto a San Pedro', 'Gala vive en oración y sirve a los pobres.'), ('en', 'Rome, near Saint Peter’s', 'Galla lives in prayer and serves the poor.'), ('it', 'Roma, presso San Pietro', 'Galla vive in preghiera.'), ('pt', 'Roma, junto a São Pedro', 'Gala vive em oração.'), ('fr', 'Rome, près de Saint-Pierre', 'Galla vit dans la prière.'), ('de', 'Rom, bei Sankt Peter', 'Galla lebt im Gebet.'), ('la', 'Roma, apud Sanctum Petrum', 'Galla in oratione vivit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Gala', 'lead': 'El «Vidi aquam», la antífona del agua bautismal en el tiempo de Pascua, para el nacer de nuevo del Evangelio; el «Ecce quam bonum», el salmo de los hermanos que viven unidos, como la primera comunidad de Jerusalén, y la secuencia «Veni Sancte Spiritus», al Espíritu que sopla como el viento.'},
                'en': {'title': 'Music for Saint Galla', 'lead': 'The “Vidi aquam,” the Eastertide antiphon of baptismal water, for the Gospel’s being born again; the “Ecce quam bonum,” the psalm of brothers dwelling in unity, like the first community in Jerusalem; and the sequence “Veni Sancte Spiritus,” to the Spirit who blows like the wind.'}},
 'hymns': [
  {'title': 'Vidi aquam', 'lang': 'la', 'sub': k('Antífona del tiempo de Pascua', 'Eastertide antiphon', 'Antifona del tempo pasquale', 'Antífona do tempo pascal', 'Antienne du temps pascal', 'Antiphon der Osterzeit', 'Antiphona'),
   'note': k('«Vi el agua que manaba del lado derecho del templo»: el agua del bautismo que nos hace nacer de nuevo.', '“I saw water flowing from the right side of the temple”: the water of baptism that makes us born again.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=s2wYUuzqPqk')]},
  {'title': 'Ecce quam bonum', 'lang': 'la', 'sub': k('Salmo 132', 'Psalm 133', 'Salmo 133', 'Salmo 133', 'Psaume 133', 'Psalm 133', 'Psalmus CXXXII'),
   'note': k('«Qué bueno y qué agradable es que los hermanos vivan unidos»: un solo corazón y una sola alma.', '“How good and pleasant it is when brothers dwell in unity”: one heart and one soul.', '', '', '', '', ''),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=jdp3LnXEoy0')]},
  {'title': 'Veni Sancte Spiritus', 'lang': 'la', 'sub': k('Secuencia de Pentecostés', 'Pentecost sequence', 'Sequenza di Pentecoste', 'Sequência de Pentecostes', 'Séquence de Pentecôte', 'Pfingstsequenz', 'Sequentia'),
   'note': k('«Ven, Espíritu Santo»: el viento que sopla donde quiere, como dice Jesús a Nicodemo.', '“Come, Holy Spirit”: the wind that blows where it wills, as Jesus tells Nicodemus.', '', '', '', '', ''),
   'listen': [listen('Introibo', 'chant', 'https://www.youtube.com/watch?v=5V1q8-Cc3Eo')]}],
 'playlistLabel': k('Santa Gala: escucha las tres piezas seguidas', 'Saint Galla: play all three pieces', 'Santa Galla: ascolta tutti i brani', 'Santa Gala: ouve todas as peças', 'Sainte Galla : écoute les trois pièces', 'Heilige Galla: alle Stücke anhören', 'Sancta Galla: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Bernabé, Silas y Apolo', 'paras': [
   'El 31 de enero de 2007, dentro de sus catequesis sobre los primeros testigos de Cristo, Benedicto XVI habló de tres colaboradores de San Pablo: Bernabé, Silas y Apolo.',
   'Bernabé era un levita de Chipre, y su nombre quiere decir «hijo de la consolación». Fue de los primeros en creer en Jerusalén, y vendió un campo para entregar el dinero a los apóstoles, como cuenta la primera lectura de hoy.',
   'Cuando la comunidad todavía desconfiaba de Saulo, el antiguo perseguidor, Bernabé salió fiador por él. Después fue a buscarlo a Tarso y lo llevó a Antioquía, donde trabajaron juntos un año entero.',
   'Juntos hicieron el primer viaje misionero y participaron en el concilio de Jerusalén. Pero luego se separaron, porque no se pusieron de acuerdo sobre llevar con ellos a Juan Marcos.',
   'El Papa saca de ahí una enseñanza: también entre los santos hay desacuerdos. La santidad no consiste en no equivocarse nunca, sino en la capacidad de convertirse, de volver a empezar, de reconciliarse y de perdonar.',
   'Después presenta a Silas, que acompañó a Pablo en su segundo viaje y aparece en las cartas a los Tesalonicenses, y a Apolo, el predicador de Alejandría, de quien Pablo dice: yo planté, Apolo regó, pero fue Dios quien hizo crecer.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Barnabas, Silas and Apollos', 'paras': [
   'On January 31, 2007, within his catecheses on the first witnesses of Christ, Benedict XVI spoke of three collaborators of Saint Paul: Barnabas, Silas and Apollos.',
   'Barnabas was a Levite from Cyprus, and his name means “son of encouragement.” He was among the first to believe in Jerusalem, and he sold a field to give the money to the apostles, as today’s first reading tells.',
   'When the community still distrusted Saul, the former persecutor, Barnabas vouched for him. Later he went to find him in Tarsus and brought him to Antioch, where they worked together for a whole year.',
   'Together they made the first missionary journey and took part in the Council of Jerusalem. But afterward they parted, because they could not agree about taking John Mark with them.',
   'The Pope draws a lesson from this: even among saints there are disagreements. Holiness does not consist in never making mistakes, but in the capacity to convert, to begin again, to be reconciled and to forgive.',
   'Then he presents Silas, who accompanied Paul on his second journey and appears in the letters to the Thessalonians, and Apollos, the preacher from Alexandria, of whom Paul says: I planted, Apollos watered, but God gave the growth.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
