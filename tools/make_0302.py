import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 2 de marzo de 2027: martes de la III semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-02'}
VN = {'label': 'Vatican News · Santos del 2 de marzo: Santa Ángela de la Cruz, virgen', 'url': 'https://www.vaticannews.va/es/santos/03/02.html'}
BIO = {'label': 'Santa Sede · Biografía de Ángela de la Cruz Guerrero González (vatican.va, en inglés)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_20030504_guerrero-gonzalez_en.html'}
BIOEN = {'label': 'Holy See · Biography of Angela of the Cross Guerrero González (vatican.va)', 'url': BIO['url']}
JP = {'label': 'Juan Pablo II · Homilía de canonización en Madrid, 4 de mayo de 2003 (vatican.va, en inglés)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/homilies/2003/documents/hf_jp-ii_hom_20030504_canonization-spain.html'}
JPEN = {'label': 'John Paul II · Canonization homily in Madrid, May 4, 2003 (vatican.va)', 'url': JP['url']}
DT = {'label': 'León XIV · Dilexi te, exhortación apostólica sobre el amor hacia los pobres, 4 de octubre de 2025 (vatican.va)', 'url': 'https://www.vatican.va/content/leo-xiv/es/apost_exhortations/documents/20251004-dilexi-te.html'}
DTEN = {'label': 'Leo XIV · Dilexi te, apostolic exhortation on love for the poor, October 4, 2025 (vatican.va, in Spanish)', 'url': DT['url']}

AM = ('Santa Ángela de la Cruz, / hija de un cocinero de Sevilla, / desde niña trabajaste en un taller de zapatos. / Quisiste ser religiosa, / y las puertas se cerraron, / pero tú seguiste buscando lo que Dios quería. // '
      'Un día, rezando, / viste junto a la cruz de Jesús / otra cruz vacía, / y entendiste que era la tuya: / hacerte pobre con los pobres / para llevarlos a Cristo. // '
      'Con tres compañeras / empezaste a vivir en una habitación alquilada, / y así nació la Compañía de la Cruz, / para cuidar a los enfermos en sus casas. // '
      'Hoy Jesús nos pide perdonar / setenta veces siete. // '
      'Señor, / danos un corazón humilde y servicial, / como el de Ángela, / que veía tu rostro en cada enfermo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / Señor, enséñame tus caminos, / recuerda que tu ternura y tu misericordia son eternas. / No te acuerdes de mis pecados, / acuérdate de mí con tu amor. // '
      'Esta noche, / antes de dormir, / piensa en una persona a la que te cuesta perdonar, / y repite en silencio: / Señor, / la perdono por tu amor. // '
      'Santa Ángela de la Cruz, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Angela of the Cross, daughter of a cook in Seville, as a girl you worked in a shoemaker’s shop. You wanted to be a religious sister, and the doors closed, but you kept looking for what God wanted. One day, in prayer, you saw beside the cross of Jesus another, empty cross, and understood that it was yours: to become poor with the poor to bring them to Christ. '
         'With three companions you began to live in a rented room, and so the Company of the Cross was born, to care for the sick in their homes. Today Jesus asks us to forgive seventy times seven. Lord, give us a humble and serving heart, like Angela’s, who saw your face in every sick person. Amen.')

D = {'date': '2027-03-02', 'slug': 'santa-angela-de-la-cruz', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'Santa Ángela de la Cruz', 'title': 'Fundadora de la Compañía de la Cruz', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la III semana de Cuaresma · Martirologio: Santa Ángela de la Cruz Guerrero González, virgen · Dan 3,25.34-43; Sal 25; Mt 18,21-35',
  'virtue': 'Hacerse pobre con los pobres',
  'gesture': 'Hoy visita o llama a un enfermo que está solo.',
  'life': ['María de los Ángeles Guerrero González nació en Sevilla el 30 de enero de 1846. Su padre era cocinero en el convento de los Padres Trinitarios y su madre lavaba la ropa allí. Tuvieron catorce hijos, de los que seis llegaron a adultos. Desde niña trabajó en un taller de zapatería, donde su maestra, Antonia Maldonado, le enseñó el oficio.',
           'A los diecinueve años pidió entrar en las carmelitas descalzas, pero no la admitieron por su poca salud. En 1868 entró en las Hijas de la Caridad de Sevilla, pero tuvo que dejar el noviciado. El 1 de noviembre de 1871 hizo voto privado de vivir los consejos evangélicos.',
           'En 1873, rezando, vio junto a la cruz de Jesús otra cruz vacía, y entendió que Dios le pedía ser pobre con los pobres para llevarlos a Cristo. El 2 de agosto de 1875 empezó a vivir en comunidad con tres compañeras en una habitación alquilada de Sevilla: así nació la Compañía de la Cruz, que cuida a los enfermos pobres en sus propias casas.',
           'Partió al cielo en Sevilla el 2 de marzo de 1932. San Juan Pablo II la beatificó en Sevilla el 5 de noviembre de 1982 y la canonizó en Madrid el 4 de mayo de 2003. En la homilía destacó su naturalidad y su sencillez.'],
  'facts': ['Antes de fundar, trabajó como zapatera en Sevilla.', 'Sus hermanas cuidan a los enfermos pobres en sus casas.', 'Fue canonizada en Madrid en 2003, en el último viaje de Juan Pablo II a España.'],
  'book': {'title': 'Dilexi te', 'author': 'León XIV, 2025', 'quote': '«Te he amado», dice el Señor a una comunidad cristiana.', 'cite': 'Dilexi te, 1 (Ap 3,9)', 'note': 'La primera exhortación de León XIV, sobre el amor hacia los pobres, que había empezado a preparar el papa Francisco.'},
  'sources': [EV, VN, BIO, JP],
  'nameNote': '«Ángela» viene del griego ángelos, «mensajera». Ella tomó el nombre «de la Cruz» por la cruz vacía que vio junto a la de Jesús.'},
 'en': {'name': 'Saint Angela of the Cross', 'title': 'Foundress of the Company of the Cross', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Third Week of Lent · Roman Martyrology: Saint Angela of the Cross Guerrero González, virgin · Dn 3:25, 34-43; Ps 25; Mt 18:21-35',
  'virtue': 'Becoming poor with the poor',
  'gesture': 'Today visit or call a sick person who is alone.',
  'life': ['María de los Ángeles Guerrero González was born in Seville on January 30, 1846. Her father was a cook at the convent of the Trinitarian Fathers and her mother did its laundry. They had fourteen children, six of whom reached adulthood. As a girl she worked in a shoemaker’s shop, where her mistress, Antonia Maldonado, taught her the trade.',
           'At nineteen she asked to enter the Discalced Carmelites, but was not admitted because of her poor health. In 1868 she entered the Daughters of Charity of Seville, but had to leave the novitiate. On November 1, 1871, she made a private vow to live the evangelical counsels.',
           'In 1873, in prayer, she saw beside the cross of Jesus another, empty cross, and understood that God was asking her to be poor with the poor in order to bring them to Christ. On August 2, 1875, she began to live in community with three companions in a rented room in Seville: so the Company of the Cross was born, which cares for the sick poor in their own homes.',
           'She went to heaven in Seville on March 2, 1932. Saint John Paul II beatified her in Seville on November 5, 1982, and canonized her in Madrid on May 4, 2003. In the homily he highlighted her naturalness and simplicity.'],
  'facts': ['Before founding, she worked as a shoemaker in Seville.', 'Her sisters care for the sick poor in their homes.', 'She was canonized in Madrid in 2003, on John Paul II’s last journey to Spain.'],
  'book': {'title': 'Dilexi te', 'author': 'Leo XIV, 2025', 'quote': '', 'cite': '', 'note': 'Leo XIV’s first exhortation, on love for the poor, which Pope Francis had begun to prepare.'},
  'sources': [BIOEN, JPEN, DTEN],
  'nameNote': '“Angela” comes from the Greek angelos, “messenger.” She took the name “of the Cross” from the empty cross she saw beside that of Jesus.'},
 'short': {
  'it': ('Santa Angela della Croce', 'Fondatrice della Compagnia della Croce', 'Oggi visita o chiama un malato che è solo.', 'Santa Angela della Croce, prega per noi. Amen.', 'Povera con i poveri, a Siviglia.', 'Farsi povera con i poveri'),
  'pt': ('Santa Ângela da Cruz', 'Fundadora da Companhia da Cruz', 'Hoje visita ou liga a um doente que está só.', 'Santa Ângela da Cruz, rogai por nós. Amém.', 'Pobre com os pobres, em Sevilha.', 'Fazer-se pobre com os pobres'),
  'fr': ('Sainte Angèle de la Croix', 'Fondatrice de la Compagnie de la Croix', 'Aujourd’hui, visite ou appelle un malade seul.', 'Sainte Angèle de la Croix, prie pour nous. Amen.', 'Pauvre avec les pauvres, à Séville.', 'Se faire pauvre avec les pauvres'),
  'de': ('Heilige Angela vom Kreuz', 'Gründerin der Gesellschaft vom Kreuz', 'Besuche oder rufe heute einen einsamen Kranken an.', 'Heilige Angela vom Kreuz, bitte für uns. Amen.', 'Arm mit den Armen, in Sevilla.', 'Arm werden mit den Armen'),
  'la': ('Sancta Angela a Cruce', 'Fundatrix Societatis Crucis', 'Hodie aegrotum solum visita.', 'Sancta Angela, ora pro nobis. Amen.', 'Pauper cum pauperibus, Hispali.', 'Pauper fieri cum pauperibus')},
 'bookShort': ('Dilexi te', 'Leo XIV'),
 'names': {'la': 'Angela', 'es': 'Ángela', 'it': 'Angela', 'pt': 'Ângela', 'fr': 'Angèle', 'en': 'Angela', 'de': 'Angela', 'pl': 'Aniela', 'tl': 'Angela', 'sw': 'Anjela'},
 'feast': k('2 de marzo', 'March 2', '2 marzo', '2 de março', '2 mars', '2. März', 'VI Nonas Martias'),
 'places': [
  {'lat': 37.3891, 'lon': -5.9845, 'year': '1875', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sevilla', 'Allí nació, fundó la Compañía de la Cruz y partió al cielo.'), ('en', 'Seville', 'She was born, founded the Company of the Cross and went to heaven here.'), ('it', 'Siviglia', 'Compagnia della Croce.'), ('pt', 'Sevilha', 'Companhia da Cruz.'), ('fr', 'Séville', 'Compagnie de la Croix.'), ('de', 'Sevilla', 'Gesellschaft vom Kreuz.'), ('la', 'Hispalis', 'Societas Crucis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Ángela de la Cruz', 'lead': '«Ave virgo sanctissima» del sevillano Francisco Guerrero, «O vos omnes» de Tomás Luis de Victoria, sobre el dolor de Cristo en la cruz, y el salmo 25 del día, «Ad te levavi», en canto gregoriano.'},
                'en': {'title': 'Music for Saint Angela of the Cross', 'lead': '“Ave virgo sanctissima” by the Sevillian Francisco Guerrero, “O vos omnes” by Tomás Luis de Victoria, on the sorrow of Christ on the cross, and the day’s Psalm 25, “Ad te levavi,” in Gregorian chant.'}},
 'hymns': [
  {'title': 'Ave virgo sanctissima · Guerrero', 'lang': 'la', 'sub': k('Motete del sevillano Francisco Guerrero', 'Motet by the Sevillian Francisco Guerrero', 'Mottetto di Guerrero', 'Motete de Guerrero', 'Motet de Guerrero', 'Motette von Guerrero', 'Motettum'),
   'note': k('Francisco Guerrero, maestro de capilla de la catedral de Sevilla, escribió este motete a la Virgen, «estrella del mar, perla preciosa».', 'Francisco Guerrero, chapel master of Seville cathedral, wrote this motet to the Virgin, “star of the sea, precious pearl.”', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=c4gVwWWq7Ok')]},
  {'title': 'O vos omnes · Victoria', 'lang': 'la', 'sub': k('Responsorio de Tinieblas', 'Tenebrae responsory', 'Responsorio delle Tenebre', 'Responsório de Trevas', 'Répons des Ténèbres', 'Tenebrae-Responsorium', 'Responsorium'),
   'note': k('«Ustedes que pasan por el camino, miren y vean si hay dolor como mi dolor»: el canto de la cruz, que Ángela quiso compartir.', '“All you who pass by, look and see if there is any sorrow like my sorrow”: the song of the cross, which Angela wished to share.', '', '', '', '', ''),
   'listen': [listen('Coro de la Catedral de Westminster', 'polyphony', 'https://www.youtube.com/watch?v=NwAuamlVAYs')]},
  {'title': 'Ad te levavi', 'lang': 'la', 'sub': k('Canto gregoriano sobre el salmo 25', 'Gregorian chant on Psalm 25', 'Canto gregoriano sul salmo 25', 'Canto gregoriano sobre o salmo 25', 'Chant grégorien sur le psaume 25', 'Gregorianischer Gesang zu Psalm 25', 'Psalmus XXIV'),
   'note': k('«A ti, Señor, levanto mi alma»: el salmo de hoy, que pide al Señor que nos enseñe sus caminos.', '“To you, O Lord, I lift up my soul”: today’s psalm, which asks the Lord to teach us his ways.', '', '', '', '', ''),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=eWzkHG2MiVk')]}],
 'playlistLabel': k('Santa Ángela de la Cruz: escucha las tres piezas seguidas', 'Saint Angela of the Cross: play all three pieces', 'Santa Angela della Croce: ascolta tutti i brani', 'Santa Ângela da Cruz: ouve todas as peças', 'Sainte Angèle de la Croix : écoute les trois pièces', 'Heilige Angela vom Kreuz: alle Stücke anhören', 'Sancta Angela a Cruce: omnia audi'),
 'bookDeep': {'links': [DT | {'lang': 'es'}],
  'es': {'title': 'Dilexi te', 'paras': [
   'El 4 de octubre de 2025, fiesta de San Francisco de Asís, el papa León XIV publicó su primera exhortación apostólica, dedicada al amor hacia los pobres. Su título, «Te he amado», viene del Apocalipsis: es lo que el Señor dice a una comunidad cristiana pequeña y sin poder.',
   'El Papa cuenta que el papa Francisco estaba preparando este documento en los últimos meses de su vida, y que él lo recibió como herencia y lo hizo suyo.',
   'El primer capítulo explica por qué hay que hablar de los pobres: porque en ellos Cristo sigue diciendo «te he amado».',
   'El segundo, «Dios opta por los pobres», recorre la Sagrada Escritura, desde los profetas hasta Jesús, que se hizo pobre por nosotros.',
   'El tercero y el cuarto, «Una Iglesia para los pobres» y «Una historia que continúa», recuerdan a los santos que sirvieron a los pobres a lo largo de los siglos, como San Juan de Dios con sus hospitales, y piden que esa historia siga hoy.',
   'Santa Ángela de la Cruz, que quiso hacerse pobre con los pobres, es un ejemplo vivo de lo que enseña esta exhortación.',
   'El texto está gratis en la página del Vaticano. El primer capítulo se lee en quince minutos.']},
  'en': {'title': 'Dilexi te', 'paras': [
   'On October 4, 2025, the feast of Saint Francis of Assisi, Pope Leo XIV published his first apostolic exhortation, devoted to love for the poor. Its title, “I have loved you,” comes from the Book of Revelation: it is what the Lord says to a small Christian community with no power.',
   'The Pope tells that Pope Francis was preparing this document in the last months of his life, and that he received it as an inheritance and made it his own.',
   'The first chapter explains why we must speak of the poor: because in them Christ keeps saying “I have loved you.”',
   'The second, “God chooses the poor,” goes through Sacred Scripture, from the prophets to Jesus, who became poor for our sake.',
   'The third and fourth, “A Church for the poor” and “A history that continues,” recall the saints who served the poor through the centuries, like Saint John of God with his hospitals, and ask that this history go on today.',
   'Saint Angela of the Cross, who wished to become poor with the poor, is a living example of what this exhortation teaches.',
   'The text is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
