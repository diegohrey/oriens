import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 7 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-07'}
VN = {'label': 'Vatican News · Santos del 7 de junio: San Antonio María Gianelli, obispo', 'url': 'https://www.vaticannews.va/es/santos/06/07.html'}
GE = {'label': 'Papa Francisco · Gaudete et exsultate, exhortación sobre la llamada a la santidad en el mundo actual, 2018 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/apost_exhortations/documents/papa-francesco_esortazione-ap_20180319_gaudete-et-exsultate.html'}
GEEN = {'label': 'Pope Francis · Gaudete et exsultate, exhortation on the call to holiness in today’s world, 2018 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/apost_exhortations/documents/papa-francesco_esortazione-ap_20180319_gaudete-et-exsultate.html'}

AM = ('Señor Jesús, / hoy, al ver a la gente, / subiste al monte, / te sentaste, / y tus discípulos se acercaron. / Y te pusiste a enseñarles: / dichosos los pobres en el espíritu, / porque de ellos es el reino de los cielos. / Dichosos los que lloran, / porque serán consolados. / Dichosos los mansos, / los misericordiosos, / los limpios de corazón, / porque ellos verán a Dios. / Dichosos los que trabajan por la paz, / porque serán llamados hijos de Dios. / Dichosos vosotros cuando os persigan por mi causa. / Alegraos y regocijaos, / porque vuestra recompensa será grande en el cielo. // '
      'Señor, / que hoy viva una de tus bienaventuranzas / en mi casa y en mi trabajo, / con alegría y con paz. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / gustad y ved qué bueno es el Señor. // '
      'Hoy recordamos a San Antonio María Gianelli, / un sacerdote italiano que fue párroco en Chiavari, / cerca de Génova. / Allí fundó una congregación de religiosas / para educar a las niñas pobres, / y después fue obispo de Bobbio. / Lo recuerdan como un pastor bueno y trabajador. // '
      'Esta noche, / antes de dormir, / da gracias por un consuelo que Dios te dio hoy. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today, seeing the crowds, you went up the mountain, you sat down, and your disciples came to you. And you began to teach them: blessed are the poor in spirit, for theirs is the kingdom of heaven. Blessed are they who mourn, for they will be comforted. Blessed are the meek, the merciful, the clean of heart, for they will see God. Blessed are the peacemakers, for they will be called children of God. Blessed are you when they persecute you because of me. Rejoice and be glad, for your reward will be great in heaven. '
         'Lord, may I live one of your beatitudes today in my home and in my work, with joy and peace. Amen.')

D = {'date': '2027-06-07', 'slug': 'san-antonio-maria-gianelli', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Antonio María Gianelli, obispo', 'title': 'El párroco que educó a las niñas pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la X semana del tiempo ordinario · 2 Cor 1,1-7; Sal 33; Mt 5,1-12',
  'virtue': 'Celo pastoral',
  'gesture': 'Hoy consuela a alguien que esté pasando un mal momento.',
  'life': ['Antonio María Gianelli nació en 1789 en un pueblo de Liguria, en el norte de Italia, en una familia campesina. Estudió en Génova gracias a la ayuda de una bienhechora, y fue ordenado sacerdote en 1812.',
           'Fue profesor en el seminario y predicador de misiones populares, y en 1826 lo nombraron arcipreste de Chiavari, una ciudad de la costa. Allí visitaba a los enfermos, predicaba y cuidaba de los pobres de la parroquia.',
           'Para educar a las niñas pobres y atender a los enfermos fundó en Chiavari, en 1829, la congregación de las Hijas de María Santísima del Huerto, que hoy trabaja en varios países, también en América Latina. Fundó además una comunidad de sacerdotes misioneros.',
           'En 1838 fue nombrado obispo de Bobbio, donde visitó todas las parroquias y reformó el seminario. Partió a la casa del Padre en 1846, y el papa Pío XII lo canonizó en 1951.'],
  'facts': ['Fue arcipreste de Chiavari, cerca de Génova.', 'Fundó las Hijas de María Santísima del Huerto.', 'Fue obispo de Bobbio y Pío XII lo canonizó.'],
  'book': {'title': 'Gaudete et exsultate', 'author': 'Papa Francisco, 2018', 'quote': 'Son como el carnet de identidad del cristiano.', 'cite': 'Gaudete et exsultate, 63, sobre las bienaventuranzas', 'note': 'La exhortación del papa Francisco sobre la santidad explica una por una las bienaventuranzas que se leen hoy.'},
  'sources': [EV, VN, GE],
  'nameNote': 'Antonio viene del latín «Antonius», nombre de una antigua familia romana.'},
 'en': {'name': 'Saint Anthony Mary Gianelli, Bishop', 'title': 'The pastor who educated poor girls', 'prayer': PR_EN,
  'liturgy': 'Monday of the Tenth Week in Ordinary Time · 2 Cor 1:1-7; Ps 34; Mt 5:1-12',
  'virtue': 'Pastoral zeal',
  'gesture': 'Today comfort someone who is going through a hard time.',
  'life': ['Anthony Mary Gianelli was born in 1789 in a village in Liguria, in northern Italy, into a farming family. He studied in Genoa thanks to the help of a benefactor, and was ordained a priest in 1812.',
           'He was a seminary teacher and a preacher of parish missions, and in 1826 he was named archpriest of Chiavari, a town on the coast. There he visited the sick, preached and cared for the poor of the parish.',
           'To educate poor girls and care for the sick he founded in Chiavari, in 1829, the congregation of the Daughters of Mary Most Holy of the Garden, which today works in several countries, also in Latin America. He also founded a community of missionary priests.',
           'In 1838 he was named bishop of Bobbio, where he visited every parish and reformed the seminary. He went home to the Father in 1846, and Pope Pius XII canonized him in 1951.'],
  'facts': ['He was archpriest of Chiavari, near Genoa.', 'He founded the Daughters of Mary Most Holy of the Garden.', 'He was bishop of Bobbio and was canonized by Pius XII.'],
  'book': {'title': 'Gaudete et exsultate', 'author': 'Pope Francis, 2018', 'quote': '', 'cite': '', 'note': 'Pope Francis’s exhortation on holiness explains one by one the Beatitudes read today.'},
  'sources': [GEEN],
  'nameNote': 'Anthony comes from the Latin “Antonius,” the name of an ancient Roman family.'},
 'short': {
  'it': ('Sant’Antonio Maria Gianelli, vescovo', 'Il parroco che educò le bambine povere', 'Oggi consola qualcuno che sta passando un momento difficile.', 'Signore, fa’ che oggi viva una delle tue beatitudini. Amen.', 'Fondò le Figlie di Maria dell’Orto.', 'Zelo pastorale'),
  'pt': ('Santo António Maria Gianelli, bispo', 'O pároco que educou as meninas pobres', 'Hoje consola alguém que passa um mau momento.', 'Senhor, que hoje viva uma das tuas bem-aventuranças. Amém.', 'Fundou as Filhas de Maria do Horto.', 'Zelo pastoral'),
  'fr': ('Saint Antoine-Marie Gianelli, évêque', 'Le curé qui instruisit les fillettes pauvres', 'Aujourd’hui, console quelqu’un qui traverse un moment difficile.', 'Seigneur, que je vive aujourd’hui une de tes béatitudes. Amen.', 'Il fonda les Filles de Marie du Jardin.', 'Zèle pastoral'),
  'de': ('Heiliger Antonius Maria Gianelli, Bischof', 'Der Pfarrer, der arme Mädchen unterrichtete', 'Tröste heute jemanden, dem es schlecht geht.', 'Herr, lass mich heute eine deiner Seligpreisungen leben. Amen.', 'Gründer der Töchter Mariens vom Garten.', 'Seeleneifer'),
  'la': ('Sanctus Antonius Maria Gianelli, episcopus', 'Parochus puellarum pauperum', 'Hodie aliquem in tristitia consolare.', 'Domine, da ut hodie unam ex beatitudinibus tuis vivam. Amen.', 'Filias Mariae ab Horto condidit.', 'Zelus pastoralis')},
 'bookShort': ('Gaudete et exsultate', 'Franciscus'),
 'names': {'la': 'Antonius', 'es': 'Antonio', 'it': 'Antonio', 'pt': 'António', 'fr': 'Antoine', 'en': 'Anthony', 'de': 'Anton', 'pl': 'Antoni', 'tl': 'Antonio', 'sw': 'Antoni'},
 'feast': k('7 de junio', 'June 7', '7 giugno', '7 de junho', '7 juin', '7. Juni', 'VII Idus Iunias'),
 'places': [
  {'lat': 44.3167, 'lon': 9.3227, 'year': '1829', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Chiavari, Italia', 'Donde fue arcipreste y fundó las Hijas de María del Huerto.'), ('en', 'Chiavari, Italy', 'Where he was archpriest and founded the Daughters of Mary of the Garden.'), ('it', 'Chiavari, Italia', 'Arciprete e fondatore.'), ('pt', 'Chiavari, Itália', 'Arcipreste e fundador.'), ('fr', 'Chiavari, Italie', 'Archiprêtre et fondateur.'), ('de', 'Chiavari, Italien', 'Erzpriester und Gründer.'), ('la', 'Clavarum', 'Archipresbyter.')]}},
  {'lat': 44.7675, 'lon': 9.3861, 'year': '1838', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Bobbio, Italia', 'Su diócesis como obispo.'), ('en', 'Bobbio, Italy', 'His diocese as bishop.'), ('it', 'Bobbio, Italia', 'Vescovo.'), ('pt', 'Bobbio, Itália', 'Bispo.'), ('fr', 'Bobbio, Italie', 'Évêque.'), ('de', 'Bobbio, Italien', 'Bischof.'), ('la', 'Bobium', 'Episcopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Antonio María Gianelli', 'lead': '«Beati quorum via», de Stanford, «dichosos los que caminan sin mancha»; «Da pacem Domine», de Arvo Pärt, por los que trabajan por la paz, y «Ubi caritas», de Ola Gjeilo, «donde hay caridad y amor, allí está Dios».'},
                'en': {'title': 'Music for Saint Anthony Mary Gianelli', 'lead': 'Stanford’s “Beati quorum via,” “blessed are those whose way is blameless”; Arvo Pärt’s “Da pacem Domine,” for the peacemakers; and Ola Gjeilo’s “Ubi caritas,” “where charity and love are, God is there.”'}},
 'hymns': [
  {'title': 'Beati quorum via · Stanford', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Dichosos los que caminan sin mancha, los que siguen la ley del Señor».', '“Blessed are those whose way is blameless, who walk in the law of the Lord.”', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=2biQbSLVu1o')]},
  {'title': 'Da pacem Domine · Pärt', 'lang': 'la', 'sub': k('Antífona por la paz', 'Antiphon for peace', 'Antifona per la pace', 'Antífona pela paz', 'Antienne pour la paix', 'Friedensantiphon', 'Antiphona'),
   'note': k('«Danos la paz, Señor, en nuestros días»: dichosos los que trabajan por la paz.', '“Give peace, O Lord, in our days”: blessed are the peacemakers.', '', '', '', '', ''),
   'listen': [listen('Coro de Cámara de la Filarmónica de Estonia, Paul Hillier', 'choir', 'https://www.youtube.com/watch?v=YOpa5Ec3i4s')]},
  {'title': 'Ubi caritas · Gjeilo', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: el corazón de las bienaventuranzas.', '“Where charity and love are, God is there”: the heart of the Beatitudes.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'choir', 'https://www.youtube.com/watch?v=NLn1aUqXW50')]}],
 'playlistLabel': k('San Antonio María Gianelli: escucha las tres piezas seguidas', 'Saint Anthony Mary Gianelli: play all three pieces', 'Sant’Antonio Maria Gianelli: ascolta tutti i brani', 'Santo António Maria Gianelli: ouve todas as peças', 'Saint Antoine-Marie Gianelli : écoute les trois pièces', 'Hl. Antonius Maria Gianelli: alle Stücke anhören', 'S. Antonius Maria Gianelli: omnia audi'),
 'bookDeep': {'links': [GE | {'lang': 'es'}, GEEN | {'lang': 'en'}],
  'es': {'title': 'Gaudete et exsultate', 'paras': [
   'Gaudete et exsultate, «alegraos y regocijaos», es la exhortación del papa Francisco sobre la llamada a la santidad en el mundo actual, publicada el 19 de marzo de 2018. Su título está tomado del final del Evangelio de hoy.',
   'El primer capítulo recuerda que todos estamos llamados a ser santos, cada uno en su vida: los padres que crían a sus hijos, los que trabajan para llevar el pan a casa, los enfermos, los ancianos.',
   'El segundo advierte contra dos modos falsos de santidad: creer que basta con saber mucho y creer que basta con el propio esfuerzo, sin la gracia de Dios.',
   'El tercero, «A la luz del Maestro», explica una por una las bienaventuranzas, que son como el carnet de identidad del cristiano, y termina con el juicio final de Mateo 25, sobre lo que hicimos con el más pequeño.',
   'El cuarto describe algunas notas de la santidad hoy: aguante, paciencia y mansedumbre, alegría y sentido del humor, audacia y fervor, vida en comunidad y oración constante.',
   'El quinto habla del combate espiritual y del discernimiento, para saber qué viene de Dios en nuestra vida diaria.',
   'El texto está gratis en la página del Vaticano. Se puede leer un capítulo por día.']},
  'en': {'title': 'Gaudete et exsultate', 'paras': [
   'Gaudete et exsultate, “rejoice and be glad,” is Pope Francis’s exhortation on the call to holiness in today’s world, published on March 19, 2018. Its title is taken from the end of today’s Gospel.',
   'The first chapter recalls that we are all called to be saints, each in his or her own life: parents raising their children, those who work to bring bread home, the sick, the elderly.',
   'The second warns against two false forms of holiness: thinking that knowing a lot is enough, and thinking that one’s own effort is enough, without God’s grace.',
   'The third, “In the light of the Master,” explains the Beatitudes one by one, which are like a Christian’s identity card, and ends with the last judgment of Matthew 25, on what we did for the least.',
   'The fourth describes some signs of holiness today: perseverance, patience and meekness, joy and a sense of humor, boldness and passion, life in community, and constant prayer.',
   'The fifth speaks of spiritual combat and discernment, to know what comes from God in our daily life.',
   'The text is free on the Vatican website. It can be read one chapter a day.']}}}

if __name__ == '__main__':
    build(D)
