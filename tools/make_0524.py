import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

US = {'label': 'USCCB · Lecturas del lunes de la VIII semana del tiempo ordinario, año impar (Sir 17; Sal 31; Mc 10)', 'url': 'https://bible.usccb.org/es/bible/lecturas/052515.cfm'}
VN = {'label': 'Vatican News · Santos del 24 de mayo: San Vicente de Lérins', 'url': 'https://www.vaticannews.va/es/santos/05/24.html'}
DV = {'label': 'Concilio Vaticano II · Dei Verbum, constitución sobre la divina revelación, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_sp.html'}
DVEN = {'label': 'Second Vatican Council · Dei Verbum, constitution on divine revelation, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_en.html'}

AM = ('Señor Jesús, / hoy un hombre vino corriendo, / se arrodilló ante ti y te preguntó: / Maestro bueno, / ¿qué haré para heredar la vida eterna? / Tú lo miraste con cariño y le dijiste: / una cosa te falta: / vende lo que tienes, / dáselo a los pobres, / y luego ven y sígueme. / Pero él se fue triste, / porque tenía muchos bienes. / Y tú dijiste: / para los hombres es imposible, / pero no para Dios. / Dios lo puede todo. // '
      'Señor, / mírame hoy con ese mismo cariño, / y dime qué me falta. / Dame un corazón libre, / que no se aferre a las cosas, / y guárdame fiel a la fe que recibí de tu Iglesia, / la fe de los apóstoles y de los santos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / perdona, Señor, nuestros pecados. // '
      'Hoy recordamos a San Vicente de Lérins, / un monje de una isla del sur de Francia. / Escribió que debemos creer / lo que la Iglesia ha creído en todas partes, / siempre y por todos, / y que la fe crece como un niño que se hace adulto, / sin dejar de ser ella misma. // '
      'Esta noche, / antes de dormir, / reza despacio el Credo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today a man ran up, knelt down before you and asked you: Good teacher, what must I do to inherit eternal life? You looked at him with love and said: you are lacking in one thing. Go, sell what you have, give to the poor, and then come, follow me. But he went away sad, for he had many possessions. And you said: for human beings it is impossible, but not for God. All things are possible for God. '
         'Lord, look at me today with that same love, and tell me what I lack. Give me a free heart that does not cling to things, and keep me faithful to the faith I received from your Church, the faith of the apostles and the saints. Amen.')

D = {'date': '2027-05-24', 'slug': 'san-vicente-de-lerins', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Vicente de Lérins, presbítero', 'title': 'El guardián de la fe de siempre', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la VIII semana del tiempo ordinario · Eclo 17,20-28; Sal 31; Mc 10,17-27',
  'virtue': 'Fidelidad',
  'gesture': 'Hoy reza despacio el Credo y piensa en cada frase.',
  'life': ['Vicente nació en la Galia, la actual Francia, en el siglo V. Según los antiguos, llevó primero una vida en el mundo, y luego se retiró como monje al monasterio de Lérins, en una isla frente a la costa de Cannes, un gran centro de oración y de estudio de la época.',
           'Allí fue ordenado sacerdote. En el año 434, tres años después del Concilio de Éfeso, escribió con el nombre de Peregrino un libro breve, el «Conmonitorio», un recordatorio para distinguir la verdadera fe de las herejías.',
           'Su regla más famosa dice que hay que creer lo que se ha creído en todas partes, siempre y por todos. Explicó también que la doctrina de la Iglesia crece con los años, como el cuerpo de un niño que se hace adulto, pero sin cambiar su naturaleza.',
           'Partió a la casa del Padre hacia el año 450. Su enseñanza sobre la fe que crece sin cambiar ha sido citada por el Concilio Vaticano I y por los papas hasta hoy.'],
  'facts': ['Fue monje en la isla de Lérins, frente a Cannes.', 'Escribió el «Conmonitorio» en el año 434.', 'Enseñó que la fe crece como un niño que se hace adulto.'],
  'book': {'title': 'Dei Verbum', 'author': 'Concilio Vaticano II, 1965', 'quote': 'La Sagrada Tradición, pues, y la Sagrada Escritura constituyen un solo depósito sagrado de la palabra de Dios, confiado a la Iglesia.', 'cite': 'Dei Verbum, 10', 'note': 'La constitución del Concilio sobre cómo Dios se revela y cómo la Iglesia transmite fielmente su palabra, el tema de San Vicente de Lérins.'},
  'sources': [US, VN, DV],
  'nameNote': 'Vicente viene del latín «vincens»: el que vence.'},
 'en': {'name': 'Saint Vincent of Lérins, Priest', 'title': 'The guardian of the faith of all times', 'prayer': PR_EN,
  'liturgy': 'Monday of the Eighth Week in Ordinary Time · Sir 17:20-24; Ps 32; Mk 10:17-27',
  'virtue': 'Faithfulness',
  'gesture': 'Today pray the Creed slowly and think about each phrase.',
  'life': ['Vincent was born in Gaul, today’s France, in the fifth century. According to ancient writers, he first lived a life in the world, and then withdrew as a monk to the monastery of Lérins, on an island off the coast of Cannes, a great center of prayer and study at the time.',
           'There he was ordained a priest. In 434, three years after the Council of Ephesus, he wrote under the name Peregrinus a short book, the “Commonitorium,” a reminder for telling the true faith from heresies.',
           'His most famous rule says that we must hold what has been believed everywhere, always and by all. He also explained that the Church’s doctrine grows over the years, like the body of a child becoming an adult, but without changing its nature.',
           'He went home to the Father around the year 450. His teaching on the faith that grows without changing has been cited by the First Vatican Council and by the popes to this day.'],
  'facts': ['He was a monk on the island of Lérins, off Cannes.', 'He wrote the “Commonitorium” in 434.', 'He taught that the faith grows like a child becoming an adult.'],
  'book': {'title': 'Dei Verbum', 'author': 'Second Vatican Council, 1965', 'quote': '', 'cite': '', 'note': 'The Council’s constitution on how God reveals himself and how the Church faithfully hands on his word, the theme of Saint Vincent of Lérins.'},
  'sources': [DVEN],
  'nameNote': 'Vincent comes from the Latin “vincens”: the one who conquers.'},
 'short': {
  'it': ('San Vincenzo di Lérins, presbitero', 'Il custode della fede di sempre', 'Oggi prega lentamente il Credo.', 'Signore, custodiscimi fedele alla fede della Chiesa. Amen.', 'Scrisse il Commonitorio nel 434.', 'Fedeltà'),
  'pt': ('São Vicente de Lérins, presbítero', 'O guardião da fé de sempre', 'Hoje reza devagar o Credo.', 'Senhor, guarda-me fiel à fé da Igreja. Amém.', 'Escreveu o Commonitório em 434.', 'Fidelidade'),
  'fr': ('Saint Vincent de Lérins, prêtre', 'Le gardien de la foi de toujours', 'Aujourd’hui, prie lentement le Credo.', 'Seigneur, garde-moi fidèle à la foi de l’Église. Amen.', 'Il écrivit le Commonitorium en 434.', 'Fidélité'),
  'de': ('Heiliger Vinzenz von Lérins, Priester', 'Der Hüter des Glaubens aller Zeiten', 'Bete heute langsam das Credo.', 'Herr, bewahre mich treu im Glauben der Kirche. Amen.', 'Er schrieb 434 das Commonitorium.', 'Treue'),
  'la': ('Sanctus Vincentius Lirinensis, presbyter', 'Custos fidei perennis', 'Hodie Credo lente ora.', 'Domine, serva me fidelem. Amen.', 'Commonitorium scripsit anno 434.', 'Fidelitas')},
 'bookShort': ('Dei Verbum', 'Concilium Vaticanum II'),
 'names': {'la': 'Vincentius', 'es': 'Vicente', 'it': 'Vincenzo', 'pt': 'Vicente', 'fr': 'Vincent', 'en': 'Vincent', 'de': 'Vinzenz', 'pl': 'Wincenty', 'tl': 'Vicente', 'sw': 'Vinsenti'},
 'feast': k('24 de mayo', 'May 24', '24 maggio', '24 de maio', '24 mai', '24. Mai', 'IX Kalendas Iunias'),
 'places': [
  {'lat': 43.5081, 'lon': 7.0467, 'year': '434', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Isla de Lérins, frente a Cannes', 'Su monasterio, donde escribió el «Conmonitorio».'), ('en', 'Lérins island, off Cannes', 'His monastery, where he wrote the “Commonitorium.”'), ('it', 'Isola di Lérins', 'Il suo monastero.'), ('pt', 'Ilha de Lérins', 'O seu mosteiro.'), ('fr', 'Île de Lérins', 'Son monastère.'), ('de', 'Insel Lérins', 'Sein Kloster.'), ('la', 'Lirinum', 'Monasterium eius.')]}},
  {'lat': 37.9407, 'lon': 27.3419, 'year': '431', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Éfeso', 'El concilio de tres años antes, que él defendió.'), ('en', 'Ephesus', 'The council of three years earlier, which he defended.'), ('it', 'Efeso', 'Il concilio del 431.'), ('pt', 'Éfeso', 'O concílio de 431.'), ('fr', 'Éphèse', 'Le concile de 431.'), ('de', 'Ephesus', 'Das Konzil von 431.'), ('la', 'Ephesus', 'Concilium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Vicente de Lérins', 'lead': 'El «Credo III» gregoriano, la fe de la Iglesia cantada de siempre; «Os iusti», «la boca del justo habla sabiduría», y «Diliges Dominum», de Byrd, «amarás al Señor», el primer mandamiento que Jesús recuerda hoy.'},
                'en': {'title': 'Music for Saint Vincent of Lérins', 'lead': 'The Gregorian “Credo III,” the faith of the Church sung through the ages; “Os iusti,” “the mouth of the just speaks wisdom”; and Byrd’s “Diliges Dominum,” “you shall love the Lord,” the first commandment Jesus recalls today.'}},
 'hymns': [
  {'title': 'Credo III', 'lang': 'la', 'sub': k('Credo gregoriano', 'Gregorian Creed', 'Credo gregoriano', 'Credo gregoriano', 'Credo grégorien', 'Gregorianisches Credo', 'Symbolum'),
   'note': k('«Creo en un solo Dios»: lo que se ha creído en todas partes, siempre y por todos.', '“I believe in one God”: what has been believed everywhere, always and by all.', '', '', '', '', ''),
   'listen': [listen('Schola Cantorum Sancti Blasii', 'chant', 'https://www.youtube.com/watch?v=Sz85AGGUfm8')]},
  {'title': 'Os iusti', 'lang': 'la', 'sub': k('Gradual de los doctores', 'Gradual of doctors', 'Graduale dei dottori', 'Gradual dos doutores', 'Graduel des docteurs', 'Graduale der Kirchenlehrer', 'Graduale'),
   'note': k('«La boca del justo habla sabiduría»: para el monje que escribió sobre la fe verdadera.', '“The mouth of the just speaks wisdom”: for the monk who wrote on the true faith.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=rm1f0bxPAnA')]},
  {'title': 'Diliges Dominum · Byrd', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Amarás al Señor tu Dios y a tu prójimo como a ti mismo»: lo que Jesús recuerda al joven rico.', '“You shall love the Lord your God and your neighbor as yourself”: what Jesus recalls to the rich young man.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=LMnRccu31Xw')]}],
 'playlistLabel': k('San Vicente de Lérins: escucha las tres piezas seguidas', 'Saint Vincent of Lérins: play all three pieces', 'San Vincenzo di Lérins: ascolta tutti i brani', 'São Vicente de Lérins: ouve todas as peças', 'Saint Vincent de Lérins : écoute les trois pièces', 'Hl. Vinzenz von Lérins: alle Stücke anhören', 'S. Vincentius Lirinensis: omnia audi'),
 'bookDeep': {'links': [DV | {'lang': 'es'}, DVEN | {'lang': 'en'}],
  'es': {'title': 'Dei Verbum', 'paras': [
   'Dei Verbum, «la Palabra de Dios», es la constitución del Concilio Vaticano II sobre la divina revelación, aprobada en 1965. Explica cómo Dios se da a conocer y cómo la Iglesia guarda y transmite su palabra.',
   'El primer capítulo enseña que Dios se revela como a amigos, con hechos y palabras que se explican entre sí, y que la revelación llega a su plenitud en Cristo.',
   'El segundo capítulo, el más cercano a San Vicente de Lérins, explica que los apóstoles transmitieron el Evangelio y dejaron a los obispos como sucesores. Esa Tradición progresa en la Iglesia con la ayuda del Espíritu Santo.',
   'El número 10 dice que la Tradición y la Escritura forman un solo depósito de la palabra de Dios, confiado a la Iglesia, y que el Magisterio lo sirve y lo interpreta.',
   'Los capítulos siguientes hablan de la inspiración de la Biblia, del Antiguo y del Nuevo Testamento, y de los Evangelios.',
   'El último capítulo anima a todos los fieles a leer la Escritura con frecuencia, unida a la oración, porque ignorar la Escritura es ignorar a Cristo.',
   'El texto está gratis en la página del Vaticano y se lee en cuarenta minutos.']},
  'en': {'title': 'Dei Verbum', 'paras': [
   'Dei Verbum, “the Word of God,” is the Second Vatican Council’s constitution on divine revelation, approved in 1965. It explains how God makes himself known and how the Church keeps and hands on his word.',
   'The first chapter teaches that God reveals himself as to friends, through deeds and words that explain each other, and that revelation reaches its fullness in Christ.',
   'The second chapter, closest to Saint Vincent of Lérins, explains that the apostles handed on the Gospel and left the bishops as their successors. This Tradition progresses in the Church with the help of the Holy Spirit.',
   'Number 10 says that Tradition and Scripture form one single deposit of the word of God, entrusted to the Church, and that the Magisterium serves and interprets it.',
   'The following chapters speak of the inspiration of the Bible, of the Old and New Testaments, and of the Gospels.',
   'The last chapter encourages all the faithful to read Scripture often, together with prayer, because ignorance of Scripture is ignorance of Christ.',
   'The text is free on the Vatican website and takes forty minutes to read.']}}}

if __name__ == '__main__':
    build(D)
