import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 4 de junio de 2027: Sagrado Corazón de Jesús', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-04'}
DN = {'label': 'Papa Francisco · Dilexit nos, encíclica sobre el amor humano y divino del Corazón de Jesucristo, 2024 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/20241024-enciclica-dilexit-nos.html'}
DNEN = {'label': 'Pope Francis · Dilexit nos, encyclical on the human and divine love of the Heart of Jesus Christ, 2024 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/encyclicals/documents/20241024-enciclica-dilexit-nos.html'}

AM = ('Señor Jesús, / hoy contemplamos tu Corazón abierto en la cruz. / Como era el día de la Preparación, / los soldados fueron a quebrar las piernas de los crucificados. / Pero al llegar a ti no te las quebraron, / y uno de ellos te traspasó el costado con una lanza, / y al instante salió sangre y agua. / El que lo vio da testimonio, / para que también nosotros creamos. / Y se cumplió la Escritura: / mirarán al que traspasaron. // '
      'Corazón de Jesús, / fuente de vida y de misericordia, / hoy te miro y te doy gracias. / Tú me amaste primero. / Haz mi corazón semejante al tuyo, / manso y humilde, / para que aprenda a amar como tú amas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / sacaréis aguas con gozo / de las fuentes de la salvación. // '
      'Hoy celebramos el Sagrado Corazón de Jesús, / el corazón que tanto ha amado a los hombres. / Colombia está consagrada a él desde hace más de cien años, / y en muchas casas su imagen preside la sala. // '
      'Esta noche, / antes de dormir, / mira una imagen del Corazón de Jesús / y dile: en ti confío. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today we contemplate your Heart opened on the cross. Since it was the day of preparation, the soldiers went to break the legs of the crucified. But when they came to you they did not break your legs, and one of them thrust a lance into your side, and immediately blood and water flowed out. The one who saw it has testified, so that we also may believe. And the Scripture was fulfilled: they will look upon him whom they have pierced. '
         'Heart of Jesus, fountain of life and mercy, today I look at you and give you thanks. You loved me first. Make my heart like yours, meek and humble, so that I may learn to love as you love. Amen.')

D = {'date': '2027-06-04', 'slug': 'sagrado-corazon-de-jesus', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Sagrado Corazón de Jesús', 'title': 'El corazón que tanto ha amado', 'am': AM, 'pm': PM,
  'liturgy': 'Sagrado Corazón de Jesús · Os 11,1.3-4.8c-9; Is 12; Ef 3,8-12.14-19; Jn 19,31-37',
  'virtue': 'Confianza',
  'gesture': 'Hoy di varias veces: Sagrado Corazón de Jesús, en ti confío.',
  'life': ['El viernes que sigue al segundo domingo después de Pentecostés, la Iglesia celebra la solemnidad del Sagrado Corazón de Jesús. Contempla el amor de Cristo, divino y humano, que tiene su signo en el corazón abierto en la cruz.',
           'En el Evangelio, un soldado abre con la lanza el costado de Jesús, y salen sangre y agua. Los Padres de la Iglesia vieron en ellas los sacramentos del bautismo y de la eucaristía, que nacen del corazón de Cristo.',
           'En el siglo XVII, Jesús se manifestó a Santa Margarita María Alacoque, en Paray-le-Monial, Francia, mostrándole su corazón que tanto ha amado a los hombres. San Claudio de la Colombière la acompañó, y la devoción se extendió por toda la Iglesia. En 1856 el papa Pío IX extendió la fiesta a toda la Iglesia.',
           'Colombia fue consagrada al Sagrado Corazón en 1902, y la consagración se renueva cada año. En 2024 el papa Francisco escribió la encíclica Dilexit nos, «nos amó», sobre el amor del Corazón de Jesús.'],
  'facts': ['Se celebra el viernes que sigue al domingo del Corpus Christi.', 'Jesús mostró su corazón a Santa Margarita María Alacoque en Paray-le-Monial.', 'Colombia está consagrada al Sagrado Corazón desde 1902.'],
  'book': {'title': 'Dilexit nos', 'author': 'Papa Francisco, 2024', 'quote': 'Nos considera algo propio, algo que él guarda con cuidado, con cariño.', 'cite': 'Dilexit nos, 34', 'note': 'La encíclica del papa Francisco sobre el amor humano y divino del Corazón de Jesucristo.'},
  'sources': [EV, DN],
  'nameNote': 'Corazón viene del latín «cor»: en la Biblia es el centro de la persona, donde se ama y se decide.'},
 'en': {'name': 'Most Sacred Heart of Jesus', 'title': 'The heart that has loved so much', 'prayer': PR_EN,
  'liturgy': 'Most Sacred Heart of Jesus · Hos 11:1, 3-4, 8c-9; Is 12; Eph 3:8-12, 14-19; Jn 19:31-37',
  'virtue': 'Trust',
  'gesture': 'Today say several times: Sacred Heart of Jesus, I trust in you.',
  'life': ['On the Friday after the second Sunday after Pentecost, the Church celebrates the solemnity of the Most Sacred Heart of Jesus. It contemplates the love of Christ, divine and human, whose sign is the heart opened on the cross.',
           'In the Gospel, a soldier opens Jesus’ side with a lance, and blood and water flow out. The Fathers of the Church saw in them the sacraments of baptism and the Eucharist, born from the heart of Christ.',
           'In the seventeenth century, Jesus appeared to Saint Margaret Mary Alacoque at Paray-le-Monial, France, showing her his heart that has loved people so much. Saint Claude de la Colombière accompanied her, and the devotion spread throughout the Church. In 1856 Pope Pius IX extended the feast to the whole Church.',
           'Colombia was consecrated to the Sacred Heart in 1902, and the consecration is renewed every year. In 2024 Pope Francis wrote the encyclical Dilexit nos, “he loved us,” on the love of the Heart of Jesus.'],
  'facts': ['It is celebrated on the Friday after Corpus Christi Sunday.', 'Jesus showed his heart to Saint Margaret Mary Alacoque at Paray-le-Monial.', 'Colombia has been consecrated to the Sacred Heart since 1902.'],
  'book': {'title': 'Dilexit nos', 'author': 'Pope Francis, 2024', 'quote': '', 'cite': '', 'note': 'Pope Francis’s encyclical on the human and divine love of the Heart of Jesus Christ.'},
  'sources': [DNEN],
  'nameNote': 'Heart, “cor” in Latin: in the Bible it is the center of the person, where one loves and decides.'},
 'short': {
  'it': ('Sacratissimo Cuore di Gesù', 'Il cuore che ha tanto amato', 'Oggi ripeti: Sacro Cuore di Gesù, confido in te.', 'Cuore di Gesù, rendi il mio cuore simile al tuo. Amen.', 'Rivelato a Santa Margherita Maria.', 'Fiducia'),
  'pt': ('Sagrado Coração de Jesus', 'O coração que tanto amou', 'Hoje repete: Sagrado Coração de Jesus, em vós confio.', 'Coração de Jesus, faz o meu coração semelhante ao teu. Amém.', 'Revelado a Santa Margarida Maria.', 'Confiança'),
  'fr': ('Sacré-Cœur de Jésus', 'Le cœur qui a tant aimé', 'Aujourd’hui, répète : Sacré-Cœur de Jésus, j’ai confiance en toi.', 'Cœur de Jésus, rends mon cœur semblable au tien. Amen.', 'Révélé à sainte Marguerite-Marie.', 'Confiance'),
  'de': ('Heiligstes Herz Jesu', 'Das Herz, das so sehr geliebt hat', 'Sprich heute öfter: Heiligstes Herz Jesu, ich vertraue auf dich.', 'Herz Jesu, bilde mein Herz nach deinem Herzen. Amen.', 'Offenbart der hl. Margareta Maria.', 'Vertrauen'),
  'la': ('Sacratissimum Cor Iesu', 'Cor quod tantopere dilexit', 'Hodie dic: Cor Iesu, in te confido.', 'Cor Iesu, fac cor meum secundum cor tuum. Amen.', 'Sanctae Margaritae Mariae revelatum.', 'Fiducia')},
 'bookShort': ('Dilexit nos', 'Franciscus'),
 'namesTitle': {'es': 'Qué significa «corazón»', 'la': 'Quid significet «cor»', 'en': 'What “heart” means', 'it': 'Che cosa significa «cuore»', 'pt': 'O que significa «coração»', 'fr': 'Ce que signifie « cœur »', 'de': 'Was „Herz“ bedeutet', 'pl': 'Co znaczy „serce”', 'tl': 'Ano ang kahulugan ng «puso»', 'sw': 'Maana ya «moyo»'},
 'names': {'la': 'Cor', 'es': 'Corazón', 'it': 'Cuore', 'pt': 'Coração', 'fr': 'Cœur', 'en': 'Heart', 'de': 'Herz', 'pl': 'Serce', 'tl': 'Puso', 'sw': 'Moyo'},
 'feast': k('Viernes después del II domingo después de Pentecostés, 4 de junio de 2027', 'Friday after the Second Sunday after Pentecost, June 4, 2027', 'Venerdì dopo la II domenica dopo Pentecoste, 4 giugno 2027', 'Sexta-feira depois do II domingo depois de Pentecostes, 4 de junho de 2027', 'Vendredi après le IIe dimanche après la Pentecôte, 4 juin 2027', 'Freitag nach dem 2. Sonntag nach Pfingsten, 4. Juni 2027', 'Feria VI post Dominicam II post Pentecosten'),
 'places': [
  {'lat': 46.4500, 'lon': 4.1192, 'year': '1675', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Paray-le-Monial, Francia', 'Donde Jesús mostró su corazón a Santa Margarita María.'), ('en', 'Paray-le-Monial, France', 'Where Jesus showed his heart to Saint Margaret Mary.'), ('it', 'Paray-le-Monial, Francia', 'Le apparizioni a Santa Margherita Maria.'), ('pt', 'Paray-le-Monial, França', 'As aparições a Santa Margarida Maria.'), ('fr', 'Paray-le-Monial, France', 'Les apparitions à sainte Marguerite-Marie.'), ('de', 'Paray-le-Monial, Frankreich', 'Die Erscheinungen.'), ('la', 'Paray-le-Monial', 'Apparitiones.')]}},
  {'lat': 4.5981, 'lon': -74.0760, 'year': '1902', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Bogotá, Colombia', 'Colombia consagrada al Sagrado Corazón.'), ('en', 'Bogotá, Colombia', 'Colombia consecrated to the Sacred Heart.'), ('it', 'Bogotá, Colombia', 'Consacrazione della Colombia.'), ('pt', 'Bogotá, Colômbia', 'Consagração da Colômbia.'), ('fr', 'Bogotá, Colombie', 'Consécration de la Colombie.'), ('de', 'Bogotá, Kolumbien', 'Weihe Kolumbiens.'), ('la', 'Bogota', 'Consecratio Columbiae.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Sagrado Corazón', 'lead': '«Cor arca legem continens», el himno antiguo de esta fiesta, «Corazón, arca que guarda la ley»; «Ubi caritas» de Duruflé, «donde hay caridad y amor, allí está Dios», y «Adoro te devote», porque el corazón de Jesús late en la eucaristía.'},
                'en': {'title': 'Music for the Sacred Heart', 'lead': '“Cor arca legem continens,” the ancient hymn of this feast, “Heart, ark that holds the law”; Duruflé’s “Ubi caritas,” “where charity and love are, God is there”; and “Adoro te devote,” because the heart of Jesus beats in the Eucharist.'}},
 'hymns': [
  {'title': 'Cor arca legem continens', 'lang': 'la', 'sub': k('Himno del Sagrado Corazón', 'Hymn of the Sacred Heart', 'Inno del Sacro Cuore', 'Hino do Sagrado Coração', 'Hymne du Sacré-Cœur', 'Herz-Jesu-Hymnus', 'Hymnus'),
   'note': k('«Corazón, arca que guarda la ley»: el himno de Vísperas del Sagrado Corazón.', '“Heart, ark that holds the law”: the Vespers hymn of the Sacred Heart.', '', '', '', '', ''),
   'listen': [listen('Isabella Costelloe', 'chant', 'https://www.youtube.com/watch?v=HBoUSBwAOuY')]},
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: el amor de Cristo nos ha reunido.', '“Where charity and love are, God is there”: the love of Christ has gathered us.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]},
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('«Te adoro con devoción»: el himno de Santo Tomás de Aquino ante el amor escondido en la eucaristía.', '“I adore you devoutly”: Saint Thomas Aquinas’s hymn before the love hidden in the Eucharist.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]}],
 'playlistLabel': k('Sagrado Corazón: escucha las tres piezas seguidas', 'Sacred Heart: play all three pieces', 'Sacro Cuore: ascolta tutti i brani', 'Sagrado Coração: ouve todas as peças', 'Sacré-Cœur : écoute les trois pièces', 'Herz Jesu: alle Stücke anhören', 'Cor Iesu: omnia audi'),
 'bookDeep': {'links': [DN | {'lang': 'es'}, DNEN | {'lang': 'en'}],
  'es': {'title': 'Dilexit nos', 'paras': [
   'Dilexit nos, «nos amó», es la cuarta encíclica del papa Francisco, publicada el 24 de octubre de 2024, a los 350 años de las manifestaciones de Jesús a Santa Margarita María Alacoque.',
   'El primer capítulo habla de la importancia del corazón en un mundo que corre y consume: el corazón es el centro de la persona, donde se unen el pensamiento, el afecto y las decisiones.',
   'El segundo recorre los gestos y las palabras de amor de Jesús en el Evangelio: mira, toca, escucha, se conmueve y llora. Nos trata como algo propio, que guarda con cariño.',
   'El tercero explica qué adoramos cuando adoramos el Corazón de Jesús: la persona entera de Cristo, su amor humano y divino, que se hace sacramento del amor infinito de Dios.',
   'El cuarto, «Amor que da de beber», recorre la historia de la devoción, desde los Padres de la Iglesia, pasando por Santa Margarita María y San Claudio de la Colombière, hasta Santa Teresa del Niño Jesús.',
   'El último capítulo invita a responder a ese amor con amor: reparar el mal, servir a los hermanos y llevar a Cristo a un mundo que necesita corazón.',
   'El texto está gratis en la página del Vaticano. Es largo, pero se puede leer un capítulo por día.']},
  'en': {'title': 'Dilexit nos', 'paras': [
   'Dilexit nos, “he loved us,” is Pope Francis’s fourth encyclical, published on October 24, 2024, 350 years after Jesus’ manifestations to Saint Margaret Mary Alacoque.',
   'The first chapter speaks of the importance of the heart in a world that runs and consumes: the heart is the center of the person, where thought, affection and decisions come together.',
   'The second goes through the gestures and words of love of Jesus in the Gospel: he looks, touches, listens, is moved and weeps. He treats us as his own, whom he keeps with tenderness.',
   'The third explains what we adore when we adore the Heart of Jesus: the whole person of Christ, his human and divine love, which becomes a sacrament of God’s infinite love.',
   'The fourth, “Love that gives drink,” traces the history of the devotion, from the Fathers of the Church, through Saint Margaret Mary and Saint Claude de la Colombière, up to Saint Thérèse of the Child Jesus.',
   'The last chapter invites us to answer that love with love: to make reparation for evil, to serve our brothers and sisters, and to bring Christ to a world that needs heart.',
   'The text is free on the Vatican website. It is long, but it can be read one chapter a day.']}}}

if __name__ == '__main__':
    build(D)
