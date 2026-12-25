import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día (Hch 6,8-10; 7,54-60 · Mt 10,17-22)', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/26.html'}
BXVI = {'label': 'Benedicto XVI · Catequesis sobre San Esteban, 10 de enero de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070110.html'}
CAL = {'label': 'EWTN Noticias · Calendario litúrgico de diciembre de 2026', 'url': 'https://www.ewtnnews.com/es/eventos/calendario-liturgico-diciembre-2026'}

AM = ('San Esteban, / primer testigo de Jesús, // tú partiste perdonando: / «Señor, no les tengas en cuenta este pecado». // '
      'Ayer celebramos al Niño en el pesebre; / hoy tú nos recuerdas / que seguirlo también cuesta. // '
      'Tú servías la mesa de los pobres / y hablabas de Dios sin miedo. / Viste el cielo abierto / y a Jesús de pie, esperándote. // '
      'Hoy rezamos también por los cristianos / que sufren por su fe / en tantos lugares del mundo. // '
      'Danos tu valentía / y, sobre todo, / tu corazón capaz de perdonar. // '
      'Que hoy no guardemos rencor a nadie. / Que sepamos servir sin hacer ruido / y hablar de Jesús con sencillez. // '
      'Y si algo nos duele, / que levantemos los ojos al cielo, / como tú. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'En los Hechos de los Apóstoles, / Esteban parte perdonando, / como Jesús en la cruz. // '
      'Sus últimas palabras fueron para quienes le hacían daño: / «Señor, no les tengas en cuenta este pecado». // '
      'Antes de dormir, / perdona a alguien en tu corazón. / No hace falta decírselo todavía; / basta con ponerlo en manos de Dios. // '
      'Descansarás mejor. // Señor Jesús, / recibe nuestro día / como recibiste el espíritu de Esteban, / y danos un sueño tranquilo. // Amén.')
PR_EN = ('Saint Stephen, first witness of Jesus, you went home to God forgiving: “Lord, do not hold this sin against them.” '
         'Yesterday we celebrated the Child in the manger; today you remind us that following him also has a cost. '
         'You served the tables of the poor and spoke of God without fear. You saw heaven opened and Jesus standing, waiting for you. Today we also pray for the Christians who suffer for their faith in so many places in the world. '
         'Give us your courage and, above all, your heart that is able to forgive. May we hold no grudge today, serve without fuss '
         'and speak of Jesus simply. And if something hurts, may we lift our eyes to heaven, like you. Amen.')

D = {'date': '2026-12-26', 'slug': 'san-esteban', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San Esteban', 'title': 'Diácono y primer mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Fiesta de San Esteban, protomártir · segundo día de la Octava de Navidad',
  'virtue': 'El perdón que no guarda rencor',
  'gesture': 'Hoy perdona en tu corazón a alguien que te hizo daño, y reza por esa persona por su nombre.',
  'life': ['Esteban fue uno de los siete hombres que los apóstoles eligieron en Jerusalén para atender a las viudas y a los pobres de la primera comunidad cristiana. Los Hechos de los Apóstoles lo describen «lleno de gracia y de poder» y lleno del Espíritu Santo (Hch 6,5-8).',
           'Además de servir las mesas, anunciaba a Jesús con valentía. Llevado ante el Sanedrín, hizo un largo repaso de la historia de Israel, de Abraham a Moisés y a David, y la leyó a la luz de Cristo (Hch 7).',
           'Mientras lo apedreaban fuera de la ciudad, miró al cielo y dijo que veía «el cielo abierto y al Hijo del hombre de pie a la derecha de Dios». Partió rezando como Jesús en la cruz: entregó su espíritu y pidió perdón para quienes le quitaban la vida (Hch 7,55-60).',
           'Un joven llamado Saulo cuidaba los mantos de los que lo apedreaban. Ese joven sería después San Pablo. Por eso la Iglesia celebra a Esteban al día siguiente de la Navidad: el Niño que nace en Belén despierta testigos capaces de amar hasta el final.'],
  'facts': ['«Esteban» viene del griego Stéphanos, que significa «corona».', 'Es uno de los siete elegidos para el servicio de los pobres en Jerusalén (Hch 6,5), por eso se le considera uno de los primeros diáconos.', 'Saulo, el futuro San Pablo, estaba presente y cuidaba los mantos de quienes lo apedreaban (Hch 7,58).'],
  'book': {'title': 'Hechos de los Apóstoles, capítulos 6 y 7', 'author': 'San Lucas, siglo I', 'quote': 'Veo el cielo abierto y al Hijo del hombre de pie a la derecha de Dios.', 'cite': 'Hch 7,56 (El Libro del Pueblo de Dios)', 'note': 'San Lucas cuenta en dos capítulos quién era Esteban, qué predicó y cómo partió perdonando.'},
  'sources': [EV, BXVI, CAL],
  'nameNote': '«Esteban» viene del griego Stéphanos, «corona»: el primer mártir lleva en el nombre la corona que recibió.'},
 'en': {'name': 'Saint Stephen', 'title': 'Deacon and first martyr', 'prayer': PR_EN,
  'liturgy': 'Feast of Saint Stephen, protomartyr · second day of the Christmas Octave',
  'virtue': 'Forgiveness that holds no grudge',
  'gesture': 'Today forgive in your heart someone who hurt you, and pray for that person by name.',
  'life': ['Stephen was one of the seven men the apostles chose in Jerusalem to care for the widows and the poor of the first Christian community. The Acts of the Apostles describe him as “full of grace and power” and filled with the Holy Spirit (Acts 6:5-8).',
           'Besides serving at table, he proclaimed Jesus boldly. Brought before the Sanhedrin, he retold the history of Israel, from Abraham to Moses and David, and read it in the light of Christ (Acts 7).',
           'As they stoned him outside the city, he looked up and said he saw “the heavens opened and the Son of Man standing at the right hand of God.” He went home to God praying as Jesus did on the cross: he handed over his spirit and asked forgiveness for those who were taking his life (Acts 7:55-60).',
           'A young man named Saul was looking after the cloaks of those who stoned him. That young man would later become Saint Paul. This is why the Church keeps Stephen’s feast the day after Christmas: the Child born in Bethlehem awakens witnesses able to love to the end.'],
  'facts': ['“Stephen” comes from the Greek Stéphanos, meaning “crown.”', 'He was one of the seven chosen to serve the poor in Jerusalem (Acts 6:5), which is why he is counted among the first deacons.', 'Saul, the future Saint Paul, was present and kept the cloaks of those who stoned him (Acts 7:58).'],
  'book': {'title': 'Acts of the Apostles, chapters 6 and 7', 'author': 'Saint Luke, 1st century', 'quote': 'Behold, I see the heavens opened and the Son of Man standing at the right hand of God.', 'cite': 'Acts 7:56 (NABRE)', 'note': 'In two chapters Saint Luke tells who Stephen was, what he preached and how he went home to God forgiving.'},
  'sources': [{'label': 'USCCB · Acts of the Apostles, chapter 7 (NABRE)', 'url': 'https://bible.usccb.org/bible/acts/7'}, BXVI],
  'nameNote': '“Stephen” comes from the Greek Stéphanos, “crown”: the first martyr carries in his name the crown he received.'},
 'short': {
  'it': ('Santo Stefano', 'Diacono e primo martire', 'Oggi perdona nel tuo cuore chi ti ha fatto del male e prega per lui.', 'Santo Stefano, primo testimone di Gesù, tu sei partito perdonando. Donaci il tuo coraggio e un cuore capace di perdonare. Amen.', 'Uno dei sette scelti per servire i poveri di Gerusalemme; partì pregando per chi lo lapidava (At 7,60).', 'Il perdono senza rancore'),
  'pt': ('Santo Estêvão', 'Diácono e primeiro mártir', 'Hoje perdoa no teu coração quem te fez mal e reza por essa pessoa.', 'Santo Estêvão, primeira testemunha de Jesus, partiste perdoando. Dá-nos a tua coragem e um coração capaz de perdoar. Amém.', 'Um dos sete escolhidos para servir os pobres de Jerusalém; partiu rezando por quem o apedrejava (At 7,60).', 'O perdão sem rancor'),
  'fr': ('Saint Étienne', 'Diacre et premier martyr', 'Aujourd’hui, pardonne dans ton cœur à quelqu’un qui t’a blessé et prie pour lui.', 'Saint Étienne, premier témoin de Jésus, tu es parti en pardonnant. Donne-nous ton courage et un cœur capable de pardonner. Amen.', 'L’un des sept choisis pour servir les pauvres de Jérusalem ; il partit en priant pour ceux qui le lapidaient (Ac 7,60).', 'Le pardon sans rancune'),
  'de': ('Heiliger Stephanus', 'Diakon und erster Märtyrer', 'Vergib heute in deinem Herzen jemandem, der dich verletzt hat, und bete für ihn.', 'Heiliger Stephanus, erster Zeuge Jesu, du bist vergebend heimgegangen. Schenke uns deinen Mut und ein Herz, das vergeben kann. Amen.', 'Einer der Sieben, die den Armen Jerusalems dienten; er ging heim und betete für die, die ihn steinigten (Apg 7,60).', 'Vergebung ohne Groll'),
  'la': ('Sanctus Stephanus', 'Diaconus et protomartyr', 'Hodie ignosce in corde tuo ei qui te laesit et pro eo ora.', 'Sancte Stephane, primus Iesu testis, ignoscens migrasti. Da nobis fortitudinem tuam et cor ad ignoscendum paratum. Amen.', '«Domine, ne statuas illis hoc peccatum» (Act 7,60).', 'Venia sine rancore')},
 'bookShort': ('Actus Apostolorum 6–7', 'S. Lucas'),
 'names': {'la': 'Stephanus', 'es': 'Esteban', 'it': 'Stefano', 'pt': 'Estêvão', 'fr': 'Étienne', 'en': 'Stephen', 'de': 'Stephan · Stefan', 'pl': 'Szczepan', 'tl': 'Esteban', 'sw': 'Stefano'},
 'feast': k('26 de diciembre', 'December 26', '26 dicembre', '26 de dezembro', '26 décembre', '26. Dezember', 'Die XXVI Decembris'),
 'places': [{'lat': 31.7767, 'lon': 35.2345, 'year': 'c. 34',
   **{L: {'place': p, 'note': n} for L, p, n in [
     ('es', 'Jerusalén', 'Sirve a los pobres de la primera comunidad y parte perdonando, apedreado fuera de la ciudad.'),
     ('en', 'Jerusalem', 'Serves the poor of the first community and goes home to God forgiving, stoned outside the city.'),
     ('it', 'Gerusalemme', 'Serve i poveri della prima comunità e parte perdonando.'),
     ('pt', 'Jerusalém', 'Serve os pobres da primeira comunidade e parte perdoando.'),
     ('fr', 'Jérusalem', 'Il sert les pauvres de la première communauté et part en pardonnant.'),
     ('de', 'Jerusalem', 'Dient den Armen der ersten Gemeinde und geht vergebend heim.'),
     ('la', 'Hierosolyma', 'Pauperibus servit et ignoscens migrat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Esteban', 'lead': 'Un villancico inglés que nombra su fiesta, el canto gregoriano de su Misa y la gran polifonía de Notre Dame escrita para su día.'},
                'en': {'title': 'Music for Saint Stephen', 'lead': 'An English carol that names his feast, the Gregorian chant of his Mass and the great Notre-Dame polyphony written for his day.'}},
 'hymns': [M['2026-12-26'][0],
  {'title': 'Sederunt principes', 'lang': 'la', 'sub': k('Gradual de la Misa de San Esteban', 'Gradual of the Mass of Saint Stephen', 'Graduale della Messa di santo Stefano', 'Gradual da Missa de Santo Estêvão', 'Graduel de la messe de saint Étienne', 'Graduale der Messe des hl. Stephanus', 'Graduale Missae S. Stephani'),
   'note': k('«Se sentaron los príncipes y hablaban contra mí»: el canto, tomado del Salmo 118, que la Iglesia ha cantado durante siglos en la Misa del 26 de diciembre.', '“Princes sat and spoke against me”: the chant, taken from Psalm 119, that the Church has sung for centuries at the Mass of December 26.', '', '', '', '', ''),
   'latin': ['Sederunt principes,\net adversum me loquebantur:\net iniqui persecuti sunt me.'],
   'tr': k(['Se sentaron los príncipes\ny hablaban contra mí;\nlos malvados me persiguieron.'], ['Princes sat\nand spoke against me;\nthe wicked persecuted me.'], ['Sedettero i potenti\ne parlavano contro di me.'], ['Sentaram-se os príncipes\ne falavam contra mim.'], ['Les princes se sont assis\net parlaient contre moi.'], ['Fürsten saßen\nund redeten gegen mich.'], ['']),
   'listen': [listen('Tradycja i Wiara', 'chant', 'https://www.youtube.com/watch?v=g7z1yArw4y0')]},
  {'title': 'Sederunt principes · Pérotin', 'lang': 'la', 'sub': k('Organum a cuatro voces, París, hacia 1199', 'Four-voice organum, Paris, around 1199', 'Organum a quattro voci, Parigi, 1199 circa', 'Organum a quatro vozes, Paris, c. 1199', 'Organum à quatre voix, Paris, vers 1199', 'Vierstimmiges Organum, Paris, um 1199', 'Organum quattuor vocum, Parisiis, c. MCXCIX'),
   'note': k('El maestro Pérotin, de la catedral de Notre Dame de París, alargó este mismo canto de San Esteban en una de las primeras grandes obras a cuatro voces de la historia.', 'Master Pérotin of Notre-Dame in Paris stretched this same chant of Saint Stephen into one of the first great four-voice works in history.', '', '', '', '', ''),
   'listen': [listen('The Orlando Consort', 'polyphony', 'https://www.youtube.com/watch?v=dxudYAyioIA')]}],
 'playlistLabel': k('San Esteban: escucha las tres piezas seguidas', 'Saint Stephen: play all three pieces', 'Santo Stefano: ascolta tutti i brani', 'Santo Estêvão: ouve todas as peças', 'Saint Étienne : écoute les trois pièces', 'Hl. Stephanus: alle Stücke anhören', 'S. Stephanus: omnia audi'),
 'bookDeep': {'links': [
   {'label': 'Hechos de los Apóstoles, capítulo 6 · El Libro del Pueblo de Dios (vatican.va)', 'lang': 'es', 'url': 'https://www.vatican.va/archive/ESL0506/__PWX.HTM'},
   {'label': 'Hechos de los Apóstoles, capítulo 7 · El Libro del Pueblo de Dios (vatican.va)', 'lang': 'es', 'url': 'https://www.vatican.va/archive/ESL0506/__PWY.HTM'},
   {'label': 'Acts of the Apostles, chapter 7 · NABRE (USCCB)', 'lang': 'en', 'url': 'https://bible.usccb.org/bible/acts/7'},
   BXVI | {'lang': 'es'}],
  'es': {'title': 'Hechos de los Apóstoles, capítulos 6 y 7', 'paras': [
   'Los Hechos de los Apóstoles son la segunda parte de la obra de San Lucas: después del Evangelio, cuenta cómo nació la Iglesia en Jerusalén y cómo la Buena Noticia llegó hasta Roma. Se escribió en el siglo I, pocas décadas después de los hechos que narra.',
   'Los capítulos 6 y 7 nacen de un problema muy concreto: las viudas de lengua griega se sentían olvidadas en el reparto diario. Los apóstoles no lo esconden: reúnen a la comunidad, rezan y eligen a siete hombres de buena fama para servir. Entre ellos está Esteban.',
   'La idea central es que el servicio y el anuncio van juntos. Esteban reparte el pan y, al mismo tiempo, habla de Jesús con una sabiduría que sus adversarios no pueden contradecir. Benedicto XVI lo resumió diciendo que en él la caridad y el anuncio van siempre unidos.',
   'El capítulo 7 es casi entero un discurso. Esteban recorre la historia de Israel, de Abraham a Moisés, al templo de Salomón, y muestra que Dios nunca estuvo encerrado en un lugar: siempre fue delante de su pueblo. Es una lectura de toda la Biblia a la luz de Cristo.',
   'Dos ideas siguen sirviendo hoy. La primera: la Iglesia resuelve sus problemas escuchando, rezando y repartiendo responsabilidades. La segunda: el perdón de Esteban, que repite las palabras de Jesús en la cruz, no es debilidad, sino la fuerza más grande del cristiano.',
   'Encaja con el día de hoy porque la Navidad no termina en el pesebre. El Niño que contemplamos ayer es el mismo Señor que Esteban ve de pie a la derecha de Dios. Y la sangre del primer mártir fue semilla: la persecución que siguió dispersó a los cristianos y el Evangelio salió de Jerusalén.',
   'Para un cuarto de hora: lee Hechos 6,1-15 y luego 7,51-60, el final del discurso y la muerte del mártir. Fíjate en el joven Saulo, que aparece en el último versículo: el perdón de Esteban preparó, sin saberlo, al apóstol de los gentiles.']},
  'en': {'title': 'Acts of the Apostles, chapters 6 and 7', 'paras': [
   'The Acts of the Apostles is the second part of Saint Luke’s work: after the Gospel, it tells how the Church was born in Jerusalem and how the Good News reached Rome. It was written in the first century, a few decades after the events it narrates.',
   'Chapters 6 and 7 begin with a very concrete problem: the Greek-speaking widows felt overlooked in the daily distribution. The apostles do not hide it: they gather the community, pray and choose seven men of good reputation to serve. Stephen is among them.',
   'The central idea is that service and proclamation go together. Stephen hands out bread and, at the same time, speaks of Jesus with a wisdom his opponents cannot refute. Benedict XVI summed it up by saying that in him charity and proclamation always go together.',
   'Chapter 7 is almost entirely a speech. Stephen walks through the history of Israel, from Abraham to Moses and Solomon’s temple, and shows that God was never shut up in one place: he always went ahead of his people. It is a reading of the whole Bible in the light of Christ.',
   'Two ideas still help today. First: the Church solves its problems by listening, praying and sharing responsibility. Second: Stephen’s forgiveness, which repeats the words of Jesus on the cross, is not weakness but the greatest strength of a Christian.',
   'It fits today because Christmas does not end at the manger. The Child we contemplated yesterday is the same Lord whom Stephen sees standing at the right hand of God. And the blood of the first martyr was a seed: the persecution that followed scattered the Christians, and the Gospel went out from Jerusalem.',
   'For a quarter of an hour: read Acts 6:1-15 and then 7:51-60, the end of the speech and the martyr’s passing. Notice the young Saul, who appears in the last verse: Stephen’s forgiveness prepared, without knowing it, the apostle to the Gentiles.']}}}

if __name__ == '__main__':
    build(D)
