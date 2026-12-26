import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 5 de mayo de 2027: miércoles de la VI semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-05'}
VN = {'label': 'Vatican News · Santos del 5 de mayo: San Nuncio Sulprizio, joven obrero de Nápoles', 'url': 'https://www.vaticannews.va/es/santos/05/05.html'}
HO = {'label': 'Francisco · Homilía de la misa de canonización, 14 de octubre de 2018 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/homilies/2018/documents/papa-francesco_20181014_omelia-canonizzazione.html'}
HOEN = {'label': 'Pope Francis · Homily at the canonization Mass, October 14, 2018 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/homilies/2018/documents/papa-francesco_20181014_omelia-canonizzazione.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / muchas cosas me quedan por deciros, / pero no podéis cargar con ellas por ahora. / Cuando venga él, / el Espíritu de la verdad, / os guiará hasta la verdad plena. / Él me glorificará, / porque recibirá de lo mío / y os lo anunciará. // '
      'Y Pablo dijo hoy en Atenas: / Dios creó el mundo y todo lo que contiene. / Él da a todos la vida, el aliento y todas las cosas. / Dios no está lejos de ninguno de nosotros, / porque en él vivimos, / nos movemos y existimos. // '
      'Señor, / envíame hoy tu Espíritu. / Guíame hasta la verdad, / y enséñame a descubrirte cerca, / en mi trabajo, / en mi cansancio / y en las personas que encuentre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / llenos están el cielo y la tierra de tu gloria. // '
      'Hoy recordamos a San Nuncio Sulprizio, / un muchacho italiano / que trabajó desde niño en una herrería, / sufrió mucho / y le ofreció a Dios su dolor con alegría. / Vivió solo diecinueve años. // '
      'Esta noche, / antes de dormir, / reza por los jóvenes que trabajan / y por los que están enfermos. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: I have much more to tell you, but you cannot bear it now. But when he comes, the Spirit of truth, he will guide you to all truth. He will glorify me, because he will take from what is mine and declare it to you. And Paul said today in Athens: God made the world and everything in it. He gives to everyone life and breath and everything. God is not far from any one of us, for in him we live and move and have our being. '
         'Lord, send me your Spirit today. Guide me to the truth, and teach me to find you close by, in my work, in my weariness and in the people I meet. Amen.')

D = {'date': '2027-05-05', 'slug': 'san-nuncio-sulprizio', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Nuncio Sulprizio', 'title': 'El joven obrero que ofreció su dolor', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la VI semana de Pascua · Hch 17,15.22–18,1; Sal 148; Jn 16,12-15',
  'virtue': 'Paciencia',
  'gesture': 'Hoy visita o llama a un enfermo.',
  'life': ['Nuncio Sulprizio nació en 1817 en Pescosansonesco, un pueblo de los Abruzos, en Italia. Quedó huérfano de padre y madre siendo niño, y lo crió su abuela.',
           'Después lo recibió un tío herrero, que lo puso a trabajar en su taller desde muy pequeño, con jornadas largas y duras. Una herida en el pie se infectó y le causó una enfermedad grave en la pierna.',
           'En Nápoles lo atendieron en el hospital de los incurables, y un militar de buen corazón lo acogió como a un hijo. Nuncio rezaba, consolaba a los otros enfermos y ofrecía a Dios su sufrimiento con paciencia y alegría.',
           'Partió a la casa del Padre en Nápoles el 5 de mayo de 1836, con diecinueve años. San Pablo VI lo beatificó durante el Concilio Vaticano II, y el papa Francisco lo canonizó el 14 de octubre de 2018, en el Sínodo de los jóvenes. Es patrono de los trabajadores jóvenes y de las víctimas de accidentes laborales.'],
  'facts': ['Trabajó desde niño en la herrería de un tío.', 'Partió a la casa del Padre en Nápoles en 1836, con diecinueve años.', 'Francisco lo canonizó en 2018, durante el Sínodo de los jóvenes.'],
  'book': {'title': 'Homilía de la misa de canonización, 2018', 'author': 'Francisco, 2018', 'quote': 'La tristeza es la prueba del amor inacabado.', 'cite': 'Homilía del 14 de octubre de 2018', 'note': 'La homilía de la misa en que Francisco canonizó a Pablo VI, a Óscar Romero, a Nuncio Sulprizio y a otros cuatro santos.'},
  'sources': [EV, VN, HO],
  'nameNote': 'Nuncio viene del latín «nuntius»: mensajero, el que trae una noticia.'},
 'en': {'name': 'Saint Nunzio Sulprizio', 'title': 'The young worker who offered his pain', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Sixth Week of Easter · Acts 17:15, 22–18:1; Ps 148; Jn 16:12-15',
  'virtue': 'Patience',
  'gesture': 'Today visit or call someone who is sick.',
  'life': ['Nunzio Sulprizio was born in 1817 at Pescosansonesco, a village in the Abruzzi, in Italy. He lost both his father and his mother as a child, and his grandmother raised him.',
           'Later an uncle who was a blacksmith took him in and put him to work in his shop from a very young age, with long, hard days. A wound in his foot became infected and caused a serious illness in his leg.',
           'In Naples he was cared for at the hospital of the incurables, and a kind-hearted army officer welcomed him like a son. Nunzio prayed, comforted the other sick people and offered his suffering to God with patience and joy.',
           'He went home to the Father in Naples on May 5, 1836, at nineteen. Saint Paul VI beatified him during the Second Vatican Council, and Pope Francis canonized him on October 14, 2018, during the Synod on young people. He is patron of young workers and of victims of workplace accidents.'],
  'facts': ['He worked from childhood in an uncle’s blacksmith shop.', 'He went home to the Father in Naples in 1836, at nineteen.', 'Francis canonized him in 2018, during the Synod on young people.'],
  'book': {'title': 'Homily at the canonization Mass, 2018', 'author': 'Pope Francis, 2018', 'quote': '', 'cite': '', 'note': 'The homily of the Mass in which Francis canonized Paul VI, Óscar Romero, Nunzio Sulprizio and four other saints.'},
  'sources': [HOEN],
  'nameNote': 'Nunzio comes from the Latin “nuntius”: messenger, one who brings news.'},
 'short': {
  'it': ('San Nunzio Sulprizio', 'Il giovane operaio che offrì il suo dolore', 'Oggi visita o chiama un malato.', 'Signore, guidami alla verità. Amen.', 'Lavorò da bambino in una ferriera.', 'Pazienza'),
  'pt': ('São Núncio Sulprizio', 'O jovem operário que ofereceu a sua dor', 'Hoje visita ou liga a um doente.', 'Senhor, guia-me para a verdade. Amém.', 'Trabalhou desde criança numa ferraria.', 'Paciência'),
  'fr': ('Saint Nunzio Sulprizio', 'Le jeune ouvrier qui offrit sa douleur', 'Aujourd’hui, visite ou appelle un malade.', 'Seigneur, conduis-moi vers la vérité. Amen.', 'Il travailla enfant dans une forge.', 'Patience'),
  'de': ('Heiliger Nunzio Sulprizio', 'Der junge Arbeiter, der sein Leiden schenkte', 'Besuch oder ruf heute einen Kranken an.', 'Herr, führe mich zur Wahrheit. Amen.', 'Als Kind arbeitete er in einer Schmiede.', 'Geduld'),
  'la': ('Sanctus Nuntius Sulprizio', 'Iuvenis opifex', 'Hodie aegrotum visita.', 'Domine, duc me in veritatem. Amen.', 'Puer in officina ferraria laboravit.', 'Patientia')},
 'bookShort': ('Homilia canonizationis', 'Franciscus'),
 'names': {'la': 'Nuntius', 'es': 'Nuncio', 'it': 'Nunzio', 'pt': 'Núncio', 'fr': 'Nonce', 'en': 'Nunzio', 'de': 'Nunzio', 'pl': 'Nuncjusz', 'tl': 'Nuncio', 'sw': 'Nunzio'},
 'feast': k('5 de mayo', 'May 5', '5 maggio', '5 de maio', '5 mai', '5. Mai', 'III Nonas Maias'),
 'places': [
  {'lat': 42.2550, 'lon': 13.8850, 'year': '1817', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Pescosansonesco', 'Su pueblo natal.'), ('en', 'Pescosansonesco', 'His birthplace.'), ('it', 'Pescosansonesco', 'Paese natale.'), ('pt', 'Pescosansonesco', 'Terra natal.'), ('fr', 'Pescosansonesco', 'Village natal.'), ('de', 'Pescosansonesco', 'Geburtsort.'), ('la', 'Pescosansonescum', 'Patria.')]}},
  {'lat': 40.8518, 'lon': 14.2681, 'year': '1836', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nápoles', 'Donde lo cuidaron y partió al Padre.'), ('en', 'Naples', 'Where he was cared for and went home to God.'), ('it', 'Napoli', 'Vi fu curato.'), ('pt', 'Nápoles', 'Ali foi cuidado.'), ('fr', 'Naples', 'Il y fut soigné.'), ('de', 'Neapel', 'Hier wurde er gepflegt.'), ('la', 'Neapolis', 'Hic curatus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Nuncio Sulprizio', 'lead': '«Veni Sancte Spiritus», porque Jesús promete hoy el Espíritu de la verdad; «There is a balm in Gilead», un espiritual que habla de un bálsamo que cura las heridas, y «O quam gloriosum», de Victoria, sobre la gloria de los santos.'},
                'en': {'title': 'Music for Saint Nunzio Sulprizio', 'lead': '“Veni Sancte Spiritus,” because today Jesus promises the Spirit of truth; “There is a balm in Gilead,” a spiritual about a balm that heals wounds; and Victoria’s “O quam gloriosum,” on the glory of the saints.'}},
 'hymns': [
  {'title': 'Veni Sancte Spiritus', 'lang': 'la', 'sub': k('Secuencia de Pentecostés', 'Pentecost sequence', 'Sequenza di Pentecoste', 'Sequência de Pentecostes', 'Séquence de Pentecôte', 'Pfingstsequenz', 'Sequentia'),
   'note': k('«Ven, Espíritu Santo», que nos guía hasta la verdad plena: el Evangelio de hoy.', '“Come, Holy Spirit,” who guides us to all truth: today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('Introibo', 'chant', 'https://www.youtube.com/watch?v=5V1q8-Cc3Eo')]},
  {'title': 'There is a balm in Gilead', 'lang': 'en', 'sub': k('Espiritual afroamericano', 'African American spiritual', 'Spiritual afroamericano', 'Spiritual afro-americano', 'Spiritual afro-américain', 'Afroamerikanisches Spiritual', 'Cantus'),
   'note': k('«Hay un bálsamo que sana al herido»: para un joven que sufrió y consoló a otros.', '“There is a balm to make the wounded whole”: for a young man who suffered and comforted others.', '', '', '', '', ''),
   'listen': [listen('Houston Chamber Choir', 'choir', 'https://www.youtube.com/watch?v=P-43jV8mmLY')]},
  {'title': 'O quam gloriosum est regnum · Victoria', 'lang': 'la', 'sub': k('Motete de Todos los Santos', 'All Saints motet', 'Mottetto di Ognissanti', 'Moteto de Todos os Santos', 'Motet de la Toussaint', 'Allerheiligenmotette', 'Motettum'),
   'note': k('«Qué glorioso es el reino donde los santos se alegran con Cristo».', '“How glorious is the kingdom where the saints rejoice with Christ.”', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=c8YctlsYBXg')]}],
 'playlistLabel': k('San Nuncio Sulprizio: escucha las tres piezas seguidas', 'Saint Nunzio Sulprizio: play all three pieces', 'San Nunzio Sulprizio: ascolta tutti i brani', 'São Núncio Sulprizio: ouve todas as peças', 'Saint Nunzio Sulprizio : écoute les trois pièces', 'Hl. Nunzio Sulprizio: alle Stücke anhören', 'S. Nuntius: omnia audi'),
 'bookDeep': {'links': [HO | {'lang': 'es'}, HOEN | {'lang': 'en'}],
  'es': {'title': 'Homilía de la misa de canonización, 2018', 'paras': [
   'El 14 de octubre de 2018, en la plaza de San Pedro, el papa Francisco canonizó a siete santos: Pablo VI, Óscar Romero, Francisco Spinelli, Vicente Romano, María Catalina Kasper, Nazaria Ignacia de Santa Teresa de Jesús y Nuncio Sulprizio.',
   'La homilía comenta el Evangelio del joven rico, que preguntó a Jesús qué tenía que hacer para heredar la vida eterna y se fue triste porque tenía muchos bienes.',
   'El Papa explica que Jesús lleva a aquel hombre de cumplir normas a una relación de amor, en la que uno se da entero. Los bienes pueden ocupar el lugar de Dios y de los demás en el corazón.',
   'Jesús no pide una parte de nuestra vida: pide un corazón entero. O todo o nada. Y cuando uno se queda a medias, llega la tristeza: la tristeza es la prueba del amor inacabado.',
   'La alegría, en cambio, nace del encuentro con Jesús y de dejarlo todo para seguirlo. La Iglesia, dice el Papa, no es solo una maestra de normas, sino una esposa enamorada del Señor.',
   'De Nuncio Sulprizio dice que fue un joven santo, valiente y humilde, que supo encontrar a Jesús en el sufrimiento, en el silencio y en la entrega de sí mismo.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Homily at the canonization Mass, 2018', 'paras': [
   'On October 14, 2018, in Saint Peter’s Square, Pope Francis canonized seven saints: Paul VI, Óscar Romero, Francesco Spinelli, Vincenzo Romano, Maria Katharina Kasper, Nazaria Ignacia of Saint Teresa of Jesus and Nunzio Sulprizio.',
   'The homily comments on the Gospel of the rich young man, who asked Jesus what he must do to inherit eternal life and went away sad because he had many possessions.',
   'The Pope explains that Jesus leads that man from keeping rules to a relationship of love, in which one gives oneself entirely. Possessions can take the place of God and of others in the heart.',
   'Jesus does not ask for part of our life: he asks for an undivided heart. All or nothing. And when we stop halfway, sadness comes: sadness is the proof of unfinished love.',
   'Joy, on the other hand, comes from meeting Jesus and leaving everything to follow him. The Church, the Pope says, is not only a teacher of rules but a bride in love with the Lord.',
   'Of Nunzio Sulprizio he says he was a young saint, brave and humble, who found Jesus in suffering, in silence and in the gift of himself.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
