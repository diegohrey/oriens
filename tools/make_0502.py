import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 2 de mayo de 2027: VI Domingo de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-02'}
VN = {'label': 'Vatican News · Santos del 2 de mayo: San Atanasio', 'url': 'https://www.vaticannews.va/es/santos/05/02.html'}
AT = {'label': 'Benedicto XVI · Audiencia general del 20 de junio de 2007: San Atanasio de Alejandría (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070620.html'}
ATEN = {'label': 'Benedict XVI · General Audience, June 20, 2007: Saint Athanasius of Alexandria (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070620.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / como el Padre me ha amado, / así os he amado yo; / permaneced en mi amor. / Si guardáis mis mandamientos, / permaneceréis en mi amor. / Os he hablado de esto / para que mi alegría esté en vosotros, / y vuestra alegría llegue a plenitud. // '
      'Y San Juan nos dice: / queridos, amémonos unos a otros, / porque el amor es de Dios. / Quien no ama no ha conocido a Dios, / porque Dios es amor. / En esto consiste el amor: / no en que nosotros hayamos amado a Dios, / sino en que él nos amó primero. // '
      'Señor, / que hoy permanezca en tu amor, / y que tu alegría sea la mía. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy Pedro dice en casa de Cornelio: / ahora comprendo que Dios no hace distinción de personas. / Y el Espíritu Santo bajó sobre todos los que escuchaban. // '
      'Hoy recordamos también a San Atanasio, / el obispo que defendió con valentía / que Jesús es Dios verdadero, / nacido del Padre antes de todos los siglos. // '
      'Esta noche, / antes de dormir, / dile a Dios: / gracias porque me amaste primero. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: as the Father loves me, so I also love you; remain in my love. If you keep my commandments, you will remain in my love. I have told you this so that my joy may be in you and your joy may be complete. And Saint John tells us: beloved, let us love one another, because love is of God. '
         'Whoever is without love does not know God, for God is love. In this is love: not that we have loved God, but that he loved us first. Lord, may I remain in your love today, and may your joy be mine. Amen.')

D = {'date': '2027-05-02', 'slug': 'sexto-domingo-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'VI Domingo de Pascua', 'title': 'Permaneced en mi amor', 'am': AM, 'pm': PM,
  'liturgy': 'VI Domingo de Pascua · Hch 10,25-26.34-35.44-48; Sal 97; 1 Jn 4,7-10; Jn 15,9-17',
  'virtue': 'Caridad',
  'gesture': 'Hoy da el primer paso para reconciliarte con alguien.',
  'life': ['En el sexto domingo de Pascua, Jesús sigue hablando a sus discípulos en la Última Cena: como el Padre me ha amado, así os he amado yo; permaneced en mi amor. Y les da su mandamiento: que os améis unos a otros como yo os he amado.',
           'Jesús ya no nos llama siervos, sino amigos. No somos nosotros los que lo elegimos a él, sino él quien nos eligió, para que demos fruto y nuestro fruto permanezca.',
           'En la primera lectura, Pedro entra en casa de Cornelio, un pagano, y comprende que Dios no hace distinción de personas: el Espíritu Santo baja también sobre los paganos. En la segunda, San Juan escribe la frase más breve y más grande: Dios es amor.',
           'El 2 de mayo se celebra a San Atanasio, obispo de Alejandría en el siglo IV y doctor de la Iglesia, que este año cede ante el domingo. Defendió la fe del Concilio de Nicea, que Jesús es verdadero Dios, y por eso fue desterrado cinco veces.'],
  'facts': ['San Juan escribe: Dios es amor.', 'Pedro comprende en casa de Cornelio que Dios no hace distinción de personas.', 'San Atanasio fue desterrado cinco veces por defender la fe de Nicea.'],
  'book': {'title': 'San Atanasio de Alejandría', 'author': 'Benedicto XVI, 2007', 'quote': 'La idea fundamental de toda la lucha teológica de san Atanasio era precisamente la de que Dios es accesible.', 'cite': 'Audiencia general del 20 de junio de 2007', 'note': 'La catequesis de Benedicto XVI sobre San Atanasio, el gran defensor de la divinidad de Cristo.'},
  'sources': [EV, VN, AT],
  'nameNote': 'En griego del Nuevo Testamento, el amor de Dios se dice «agápe»: el amor que se da sin esperar nada.'},
 'en': {'name': 'Sixth Sunday of Easter', 'title': 'Remain in my love', 'prayer': PR_EN,
  'liturgy': 'Sixth Sunday of Easter · Acts 10:25-26, 34-35, 44-48; Ps 98; 1 Jn 4:7-10; Jn 15:9-17',
  'virtue': 'Charity',
  'gesture': 'Today take the first step to make peace with someone.',
  'life': ['On the Sixth Sunday of Easter, Jesus goes on speaking to his disciples at the Last Supper: as the Father loves me, so I also love you; remain in my love. And he gives them his commandment: love one another as I love you.',
           'Jesus no longer calls us slaves, but friends. It was not we who chose him, but he who chose us, so that we might bear fruit that will remain.',
           'In the first reading, Peter enters the house of Cornelius, a Gentile, and understands that God shows no partiality: the Holy Spirit comes down on the Gentiles too. In the second, Saint John writes the shortest and greatest sentence: God is love.',
           'May 2 is the feast of Saint Athanasius, bishop of Alexandria in the fourth century and doctor of the Church, which this year gives way to the Sunday. He defended the faith of the Council of Nicaea, that Jesus is true God, and for that was exiled five times.'],
  'facts': ['Saint John writes: God is love.', 'At Cornelius’s house Peter understands that God shows no partiality.', 'Saint Athanasius was exiled five times for defending the faith of Nicaea.'],
  'book': {'title': 'Saint Athanasius of Alexandria', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Athanasius, the great defender of Christ’s divinity.'},
  'sources': [ATEN],
  'nameNote': 'In the Greek of the New Testament, God’s love is called “agape”: love that gives without expecting anything.'},
 'short': {
  'it': ('VI Domenica di Pasqua', 'Rimanete nel mio amore', 'Oggi fai il primo passo per riconciliarti con qualcuno.', 'Signore, che io rimanga nel tuo amore. Amen.', 'Dio è amore.', 'Carità'),
  'pt': ('VI Domingo da Páscoa', 'Permanecei no meu amor', 'Hoje dá o primeiro passo para te reconciliares com alguém.', 'Senhor, que eu permaneça no teu amor. Amém.', 'Deus é amor.', 'Caridade'),
  'fr': ('VIe dimanche de Pâques', 'Demeurez dans mon amour', 'Aujourd’hui, fais le premier pas pour te réconcilier avec quelqu’un.', 'Seigneur, que je demeure dans ton amour. Amen.', 'Dieu est amour.', 'Charité'),
  'de': ('Sechster Sonntag der Osterzeit', 'Bleibt in meiner Liebe', 'Mach heute den ersten Schritt zur Versöhnung mit jemandem.', 'Herr, lass mich in deiner Liebe bleiben. Amen.', 'Gott ist die Liebe.', 'Nächstenliebe'),
  'la': ('Dominica VI Paschae', 'Manete in dilectione mea', 'Hodie primum gradum ad pacem fac.', 'Domine, fac ut maneam in dilectione tua. Amen.', 'Deus caritas est.', 'Caritas')},
 'bookShort': ('Sanctus Athanasius', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «amor»', 'la': 'Quid significet «caritas»', 'en': 'What “love” means', 'it': 'Che cosa significa «amore»', 'pt': 'O que significa «amor»', 'fr': 'Ce que signifie « amour »', 'de': 'Was „Liebe“ bedeutet', 'pl': 'Co znaczy „miłość”', 'tl': 'Ano ang kahulugan ng «pag-ibig»', 'sw': 'Maana ya «upendo»'},
 'names': {'la': 'caritas', 'es': 'amor', 'it': 'amore', 'pt': 'amor', 'fr': 'amour', 'en': 'love', 'de': 'Liebe', 'pl': 'miłość', 'tl': 'pag-ibig', 'sw': 'upendo'},
 'feast': k('VI Domingo de Pascua, 2 de mayo de 2027', 'Sixth Sunday of Easter, May 2, 2027', 'VI Domenica di Pasqua, 2 maggio 2027', 'VI Domingo da Páscoa, 2 de maio de 2027', 'VIe dimanche de Pâques, 2 mai 2027', 'Sechster Sonntag der Osterzeit, 2. Mai 2027', 'Dominica VI Paschae'),
 'places': [
  {'lat': 32.5000, 'lon': 34.8917, 'year': '40', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cesarea Marítima', 'Pedro en casa de Cornelio.'), ('en', 'Caesarea Maritima', 'Peter at the house of Cornelius.'), ('it', 'Cesarea Marittima', 'Pietro da Cornelio.'), ('pt', 'Cesareia Marítima', 'Pedro em casa de Cornélio.'), ('fr', 'Césarée maritime', 'Pierre chez Corneille.'), ('de', 'Caesarea Maritima', 'Petrus bei Kornelius.'), ('la', 'Caesarea', 'Petrus apud Cornelium.')]}},
  {'lat': 31.2001, 'lon': 29.9187, 'year': '373', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Alejandría', 'Sede de San Atanasio.'), ('en', 'Alexandria', 'See of Saint Athanasius.'), ('it', 'Alessandria', 'Sede di sant’Atanasio.'), ('pt', 'Alexandria', 'Sede de Santo Atanásio.'), ('fr', 'Alexandrie', 'Siège de saint Athanase.'), ('de', 'Alexandria', 'Bischofssitz des Athanasius.'), ('la', 'Alexandria', 'Sedes Athanasii.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del amor', 'lead': '«Ubi caritas», «donde hay caridad y amor, allí está Dios», en la música de Ola Gjeilo, porque Dios es amor; el «Credo III», la fe de Nicea que San Atanasio defendió, y «Regina caeli», la antífona de la Virgen en Pascua.'},
                'en': {'title': 'Music of love', 'lead': '“Ubi caritas,” “where charity and love are, God is there,” in Ola Gjeilo’s music, for God is love; “Credo III,” the faith of Nicaea that Saint Athanasius defended; and “Regina caeli,” Our Lady’s Easter antiphon.'}},
 'hymns': [
  {'title': 'Ubi caritas · Gjeilo', 'lang': 'la', 'sub': k('Motete contemporáneo', 'Contemporary motet', 'Mottetto contemporaneo', 'Moteto contemporâneo', 'Motet contemporain', 'Zeitgenössische Motette', 'Motettum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: Dios es amor.', '“Where charity and love are, God is there”: God is love.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'choir', 'https://www.youtube.com/watch?v=NLn1aUqXW50')]},
  {'title': 'Credo III', 'lang': 'la', 'sub': k('Símbolo de Nicea, en gregoriano', 'Nicene Creed, in Gregorian chant', 'Credo gregoriano', 'Credo gregoriano', 'Credo grégorien', 'Gregorianisches Credo', 'Symbolum'),
   'note': k('«Dios de Dios, luz de luz»: la fe que San Atanasio defendió toda su vida.', '“God from God, light from light”: the faith Saint Athanasius defended all his life.', '', '', '', '', ''),
   'listen': [listen('Schola Cantorum Sancti Blasii', 'chant', 'https://www.youtube.com/watch?v=Sz85AGGUfm8')]},
  {'title': 'Regina caeli', 'lang': 'la', 'sub': k('Antífona mariana de Pascua', 'Marian antiphon of Easter', 'Antifona mariana di Pasqua', 'Antífona mariana da Páscoa', 'Antienne mariale de Pâques', 'Marianische Osterantiphon', 'Antiphona Mariana'),
   'note': k('«Reina del cielo, alégrate, aleluya»: comienza mayo, el mes de la Virgen.', '“Queen of heaven, rejoice, alleluia”: May begins, the month of Our Lady.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'chant', 'https://www.youtube.com/watch?v=fkghcNdfpxs')]}],
 'playlistLabel': k('El amor: escucha las tres piezas seguidas', 'Love: play all three pieces', 'L’amore: ascolta tutti i brani', 'O amor: ouve todas as peças', 'L’amour : écoute les trois pièces', 'Die Liebe: alle Stücke anhören', 'Caritas: omnia audi'),
 'bookDeep': {'links': [AT | {'lang': 'es'}, ATEN | {'lang': 'en'}],
  'es': {'title': 'San Atanasio de Alejandría', 'paras': [
   'El 20 de junio de 2007, Benedicto XVI dedicó su audiencia general a San Atanasio, obispo de Alejandría, en Egipto, en el siglo IV.',
   'Siendo diácono y secretario del obispo Alejandro, participó en el Concilio de Nicea del año 325, que respondió a Arrio, quien negaba que Jesús fuera verdadero Dios.',
   'En 328 sucedió a Alejandro como obispo. No quiso ceder ante los arrianos, y por eso fue desterrado cinco veces entre 336 y 366. En sus destierros difundió en Occidente la fe de Nicea y el ideal de los monjes.',
   'Su obra más conocida es La Encarnación del Verbo. El Papa resume su gran idea: Dios es accesible. En Cristo, Dios se ha hecho cercano, y podemos vivir en comunión con él.',
   'Atanasio escribió también sobre la divinidad del Espíritu Santo, cartas de Pascua a las Iglesias de Egipto y comentarios a los salmos.',
   'Su Vida de San Antonio, el padre de los monjes, se leyó en todo el mundo cristiano. El Papa presenta a Atanasio como un ejemplo de quien se acerca a Dios y, por eso, se acerca a los hombres.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Athanasius of Alexandria', 'paras': [
   'On June 20, 2007, Benedict XVI devoted his general audience to Saint Athanasius, bishop of Alexandria, in Egypt, in the fourth century.',
   'As deacon and secretary to Bishop Alexander, he took part in the Council of Nicaea in 325, which answered Arius, who denied that Jesus was true God.',
   'In 328 he succeeded Alexander as bishop. He would not yield to the Arians, and for that was exiled five times between 336 and 366. In his exiles he spread the faith of Nicaea and the monastic ideal in the West.',
   'His best-known work is On the Incarnation of the Word. The Pope sums up his great idea: God is accessible. In Christ, God has come close, and we can live in communion with him.',
   'Athanasius also wrote on the divinity of the Holy Spirit, Easter letters to the Churches of Egypt and commentaries on the psalms.',
   'His Life of Saint Anthony, the father of monks, was read throughout the Christian world. The Pope presents Athanasius as an example of one who draws near to God and, for that very reason, draws near to people.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
