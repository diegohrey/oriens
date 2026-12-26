import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 6 de marzo de 2027: sábado de la III semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-06'}
VN = {'label': 'Vatican News · Santos del 6 de marzo: Santa Coleta', 'url': 'https://www.vaticannews.va/es/santos/03/06.html'}
CE = {'label': 'Catholic Encyclopedia · St. Colette (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/04099b.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Colette (New Advent)', 'url': CE['url']}
VC = {'label': 'Juan Pablo II · Vita consecrata, exhortación sobre la vida consagrada, 25 de marzo de 1996 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_exhortations/documents/hf_jp-ii_exh_25031996_vita-consecrata.html'}
VCEN = {'label': 'John Paul II · Vita consecrata, exhortation on the consecrated life, March 25, 1996 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_exhortations/documents/hf_jp-ii_exh_25031996_vita-consecrata.html'}

AM = ('Santa Coleta, / hija del carpintero de una abadía, / buscaste a Dios por muchos caminos, / hasta que encontraste el de Santa Clara. // '
      'Viviste un tiempo encerrada en oración, / y luego saliste a renovar / la vida de las clarisas, / con pobreza, sencillez / y oración de la Iglesia. / Fundaste diecisiete monasterios, / y te llamaron la segunda madre de las clarisas. // '
      'Hoy el profeta Oseas nos dice: / misericordia quiero, / y no sacrificios. / Y Jesús nos cuenta / la oración del publicano, / que no se atrevía a levantar los ojos al cielo, / y volvió a su casa en paz con Dios. // '
      'Señor, / que hoy nos acerquemos a ti con humildad, / y que nuestra oración / sea sencilla y verdadera. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche, / antes de dormir, / reza como el publicano del evangelio, / con pocas palabras: / Oh Dios, / ten compasión de mí, / que soy un pecador. // '
      'Y deja en las manos de Dios / lo que hoy no salió bien, / sin compararte con nadie. / Mañana es domingo, / el día del Señor, / un día para empezar de nuevo / con un corazón limpio y agradecido. // '
      'Santa Coleta, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Colette, daughter of an abbey’s carpenter, you sought God along many paths, until you found that of Saint Clare. You lived for a time enclosed in prayer, and then went out to renew the life of the Poor Clares, with poverty, simplicity and the prayer of the Church. You founded seventeen monasteries, and they called you the second mother of the Poor Clares. '
         'Today the prophet Hosea tells us: I desire mercy, not sacrifice. And Jesus tells us of the tax collector’s prayer, who would not even raise his eyes to heaven, and went home at peace with God. Lord, may we come to you today with humility, and may our prayer be simple and true. Amen.')

D = {'date': '2027-03-06', 'slug': 'santa-coleta', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santa Coleta', 'title': 'Reformadora de las clarisas', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la III semana de Cuaresma · Martirologio: Santa Coleta, virgen · Os 6,1-6; Sal 51; Lc 18,9-14',
  'virtue': 'La humildad en la oración',
  'gesture': 'Hoy reza despacio: «Oh Dios, ten compasión de mí».',
  'life': ['Coleta Boylet nació en Corbie, en la Picardía francesa, el 13 de enero de 1381. Su padre, Robert Boellet, era el carpintero de la abadía benedictina del pueblo, y su madre se llamaba Marguerite Moyon. Su nombre es un diminutivo de Nicoleta.',
           'Buscó a Dios por varios caminos: vivió con las beguinas, luego con las benedictinas y con las clarisas, y pasó un tiempo como reclusa, encerrada en una celda junto a una iglesia, dedicada a la oración.',
           'Eran los años del Cisma de Occidente, y Francia reconocía como papa a Benedicto XIII, de Aviñón. De él recibió permiso para entrar en las clarisas y para fundar y reformar monasterios según el espíritu de Santa Clara, con austeridad, pobreza y la oración litúrgica. En vida fundó diecisiete monasterios, y la llamaron la segunda madre de las clarisas.',
           'Partió al cielo en Gante el 6 de marzo de 1447. Fue beatificada en 1740, y el papa Pío VII la canonizó el 24 de mayo de 1807. Sus monasterios, las clarisas coletinas, siguen vivos hoy.'],
  'facts': ['Su padre era el carpintero de la abadía de Corbie.', 'Fundó diecisiete monasterios de clarisas.', 'La canonizó Pío VII en 1807.'],
  'book': {'title': 'Vita consecrata', 'author': 'Juan Pablo II, 1996', 'quote': 'La vida consagrada, enraizada profundamente en los ejemplos y enseñanzas de Cristo el Señor…', 'cite': 'Vita consecrata, 1', 'note': 'La gran carta de Juan Pablo II sobre la vida consagrada, desde las monjas de clausura hasta los misioneros.'},
  'sources': [EV, VN, CE, VC],
  'nameNote': '«Coleta» es un diminutivo de Nicoleta, la forma femenina de Nicolás, que viene del griego y significa «victoria del pueblo».'},
 'en': {'name': 'Saint Colette', 'title': 'Reformer of the Poor Clares', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Third Week of Lent · Roman Martyrology: Saint Colette, virgin · Hos 6:1-6; Ps 51; Lk 18:9-14',
  'virtue': 'Humility in prayer',
  'gesture': 'Today pray slowly: “O God, be merciful to me.”',
  'life': ['Colette Boylet was born at Corbie, in French Picardy, on January 13, 1381. Her father, Robert Boellet, was the carpenter of the town’s Benedictine abbey, and her mother was Marguerite Moyon. Her name is a diminutive of Nicolette.',
           'She sought God along several paths: she lived with the Beguines, then with the Benedictines and the Poor Clares, and spent a time as a recluse, enclosed in a cell beside a church, devoted to prayer.',
           'These were the years of the Western Schism, and France recognized as pope Benedict XIII, of Avignon. From him she received permission to enter the Poor Clares and to found and reform monasteries in the spirit of Saint Clare, with austerity, poverty and liturgical prayer. In her lifetime she founded seventeen monasteries, and she was called the second mother of the Poor Clares.',
           'She went to heaven in Ghent on March 6, 1447. She was beatified in 1740, and Pope Pius VII canonized her on May 24, 1807. Her monasteries, the Colettine Poor Clares, are still alive today.'],
  'facts': ['Her father was the carpenter of the abbey of Corbie.', 'She founded seventeen monasteries of Poor Clares.', 'Pius VII canonized her in 1807.'],
  'book': {'title': 'Vita consecrata', 'author': 'John Paul II, 1996', 'quote': '', 'cite': '', 'note': 'John Paul II’s great letter on the consecrated life, from cloistered nuns to missionaries.'},
  'sources': [CEEN, VCEN],
  'nameNote': '“Colette” is a diminutive of Nicolette, the feminine form of Nicholas, from the Greek for “victory of the people.”'},
 'short': {
  'it': ('Santa Coletta', 'Riformatrice delle Clarisse', 'Oggi prega piano: «O Dio, abbi pietà di me».', 'Santa Coletta, prega per noi. Amen.', 'Fondò diciassette monasteri di Clarisse.', 'L’umiltà nella preghiera'),
  'pt': ('Santa Coleta', 'Reformadora das Clarissas', 'Hoje reza devagar: «Ó Deus, tem piedade de mim».', 'Santa Coleta, rogai por nós. Amém.', 'Fundou dezassete mosteiros de Clarissas.', 'A humildade na oração'),
  'fr': ('Sainte Colette', 'Réformatrice des Clarisses', 'Aujourd’hui, prie lentement : « Mon Dieu, prends pitié de moi ».', 'Sainte Colette, prie pour nous. Amen.', 'Elle fonda dix-sept monastères de Clarisses.', 'L’humilité dans la prière'),
  'de': ('Heilige Coletta', 'Reformerin der Klarissen', 'Bete heute langsam: „Gott, sei mir gnädig.“', 'Heilige Coletta, bitte für uns. Amen.', 'Sie gründete siebzehn Klarissenklöster.', 'Demut im Gebet'),
  'la': ('Sancta Coleta', 'Reformatrix Clarissarum', 'Hodie lente ora: «Deus, propitius esto mihi».', 'Sancta Coleta, ora pro nobis. Amen.', 'Septemdecim monasteria condidit.', 'Humilitas in oratione')},
 'bookShort': ('Vita consecrata', 'Ioannes Paulus II'),
 'names': {'la': 'Coleta', 'es': 'Coleta', 'it': 'Coletta', 'pt': 'Coleta', 'fr': 'Colette', 'en': 'Colette', 'de': 'Coletta', 'pl': 'Koleta', 'tl': 'Coleta', 'sw': 'Koleta'},
 'feast': k('6 de marzo', 'March 6', '6 marzo', '6 de março', '6 mars', '6. März', 'Pridie Nonas Martias'),
 'places': [
  {'lat': 49.9079, 'lon': 2.5079, 'year': '1381', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Corbie', 'Allí nació, junto a la abadía.'), ('en', 'Corbie', 'She was born here, by the abbey.'), ('it', 'Corbie', 'Nascita.'), ('pt', 'Corbie', 'Nascimento.'), ('fr', 'Corbie', 'Naissance.'), ('de', 'Corbie', 'Geburtsort.'), ('la', 'Corbeia', 'Nata.')]}},
  {'lat': 51.0543, 'lon': 3.7174, 'year': '1447', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Gante', 'Allí partió al cielo.'), ('en', 'Ghent', 'She went to heaven here.'), ('it', 'Gand', 'Ritorno al cielo.'), ('pt', 'Gante', 'Partida para o céu.'), ('fr', 'Gand', 'Retour au ciel.'), ('de', 'Gent', 'Heimgang.'), ('la', 'Gandavum', 'Ad caelum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Coleta', 'lead': 'El salmo 51 del día, «Miserere», en la versión de Gregorio Allegri, el canto de Cuaresma «Parce Domine», y una lauda mariana del siglo de Santa Clara, cuya regla Coleta quiso vivir con fidelidad.'},
                'en': {'title': 'Music for Saint Colette', 'lead': 'The day’s Psalm 51, “Miserere,” in Gregorio Allegri’s setting, the Lenten chant “Parce Domine,” and a Marian lauda from the century of Saint Clare, whose rule Colette wanted to live faithfully.'}},
 'hymns': [
  {'title': 'Miserere · Allegri', 'lang': 'la', 'sub': k('Salmo 51', 'Psalm 51', 'Salmo 51', 'Salmo 51', 'Psaume 51', 'Psalm 51', 'Psalmus L'),
   'note': k('«Misericordia, Dios mío, por tu bondad»: el salmo responsorial de hoy, la oración del corazón arrepentido.', '“Have mercy on me, O God, in your kindness”: today’s responsorial psalm, the prayer of the contrite heart.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=Hm2x22I_CPE')]},
  {'title': 'Parce Domine', 'lang': 'la', 'sub': k('Antífona de Cuaresma', 'Lenten antiphon', 'Antifona di Quaresima', 'Antífona da Quaresma', 'Antienne de Carême', 'Fastenantiphon', 'Antiphona'),
   'note': k('«Perdona, Señor, a tu pueblo»: la súplica humilde del publicano, cantada por toda la Iglesia.', '“Spare, Lord, your people”: the humble plea of the tax collector, sung by the whole Church.', '', '', '', '', ''),
   'listen': [listen('Tu Es Petrus', 'chant', 'https://www.youtube.com/watch?v=XzMTjjMNt9c')]},
  {'title': 'Altissima luce col grande splendore', 'lang': 'it', 'sub': k('Lauda del Laudario de Cortona', 'Lauda from the Cortona Laudario', 'Lauda dal Laudario di Cortona', 'Lauda do Laudário de Cortona', 'Laude du Laudario de Cortone', 'Lauda aus dem Laudario von Cortona', 'Lauda'),
   'note': k('«Altísima luz de gran esplendor»: una alabanza a la Virgen en italiano antiguo, del siglo de Santa Clara.', '“Highest light of great splendor”: a praise of the Virgin in old Italian, from the century of Saint Clare.', '', '', '', '', ''),
   'listen': [listen('Lorenzo D’Erasmo', 'voice', 'https://www.youtube.com/watch?v=l3gOcOAne8c')]}],
 'playlistLabel': k('Santa Coleta: escucha las tres piezas seguidas', 'Saint Colette: play all three pieces', 'Santa Coletta: ascolta tutti i brani', 'Santa Coleta: ouve todas as peças', 'Sainte Colette : écoute les trois pièces', 'Heilige Coletta: alle Stücke anhören', 'Sancta Coleta: omnia audi'),
 'bookDeep': {'links': [VC | {'lang': 'es'}, VCEN | {'lang': 'en'}],
  'es': {'title': 'Vita consecrata', 'paras': [
   'El 25 de marzo de 1996, fiesta de la Anunciación, San Juan Pablo II publicó Vita consecrata, después del Sínodo de los obispos dedicado a la vida consagrada.',
   'Empieza diciendo que la vida consagrada está enraizada profundamente en los ejemplos y enseñanzas de Cristo el Señor, y que es un don de Dios a su Iglesia.',
   'El primer capítulo, «Confessio Trinitatis», mira la vida consagrada desde su fuente: el Padre, el Hijo y el Espíritu Santo, y los consejos de pobreza, castidad y obediencia.',
   'El segundo, «Signum fraternitatis», la presenta como signo de comunión en la Iglesia, y habla de la vida fraterna y de la relación con los obispos y con los laicos.',
   'El tercero, «Servitium caritatis», la muestra como servicio de amor en el mundo: la misión, la atención a los pobres, la educación y la cultura.',
   'Santa Coleta ayuda a leer este texto: vivió como reclusa, renovó la vida de clausura y fundó monasterios que todavía rezan por el mundo.',
   'El texto está gratis en la página del Vaticano. La introducción se lee en un cuarto de hora.']},
  'en': {'title': 'Vita consecrata', 'paras': [
   'On March 25, 1996, the feast of the Annunciation, Saint John Paul II published Vita consecrata, after the Synod of Bishops devoted to the consecrated life.',
   'It begins by saying that the consecrated life is deeply rooted in the example and teaching of Christ the Lord, and that it is a gift of God to his Church.',
   'The first chapter, “Confessio Trinitatis,” looks at the consecrated life from its source: the Father, the Son and the Holy Spirit, and the counsels of poverty, chastity and obedience.',
   'The second, “Signum fraternitatis,” presents it as a sign of communion in the Church, and speaks of fraternal life and of the relationship with bishops and laity.',
   'The third, “Servitium caritatis,” shows it as a service of love in the world: mission, care for the poor, education and culture.',
   'Saint Colette helps us read this text: she lived as a recluse, renewed cloistered life and founded monasteries that still pray for the world.',
   'The text is free on the Vatican website, in English and Spanish. The introduction can be read in a quarter of an hour.']}}}

if __name__ == '__main__':
    build(D)
