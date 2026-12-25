import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 8 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-08'}
EUG = {'label': 'Eugippius · The Life of Saint Severinus, tr. G. W. Robinson, 1914 (tertullian.org)', 'url': 'https://tertullian.org/fathers/severinus_02_text.htm'}
EUG0 = {'label': 'Eugippius · The Life of Saint Severinus, introducción (tertullian.org)', 'url': 'https://tertullian.org/fathers/severinus_01_intro.htm'}

AM = ('San Severino, / llegaste a una tierra en guerra / cuando todo parecía derrumbarse. // '
      'No trajiste armas ni riquezas: / trajiste oración, / pan para los que tenían hambre / y consejo para los que tenían miedo. // '
      'Caminabas descalzo aun en invierno / y decías que lo bueno que hacías / no era mérito tuyo, / sino regalo de Dios. // '
      'Ruega por los pueblos que hoy sufren la guerra, / por los refugiados / y por los que pasan frío. / Que encuentren manos que los reciban / y un lugar seguro donde descansar. // '
      'Enséñanos a compartir lo que guardamos / cuando otros pasan necesidad. // '
      'Y danos paz en medio de las tormentas, / la paz de quien confía en Dios / y no se deja vencer por el miedo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Cuando Severino supo que se acercaba su partida, / pidió a sus monjes que no lloraran / y cantó con ellos el último salmo: / alaben al Señor en su santuario. // '
      'Esta noche, / antes de dormir, / alaba tú también a Dios / por una cosa buena de este día, / aunque haya sido pequeña. / Todo lo que respira alabe al Señor. // '
      'San Severino, / ruega por los que sufren la guerra / y cuida nuestro descanso. // Amén.')
PR_EN = ('Saint Severinus, you came to a land at war when everything seemed to be falling apart. You brought no weapons or riches: you brought prayer, bread for the hungry and counsel for the frightened. '
         'You walked barefoot even in winter and said that the good you did was not your merit but God’s gift. Pray for the peoples who suffer war today, for refugees and for those who are cold. May they find hands that welcome them and a safe place to rest. '
         'Teach us to share what we keep when others are in need. And give us peace in the midst of storms, the peace of those who trust in God and are not overcome by fear. Amen.')

D = {'date': '2027-01-08', 'slug': 'san-severino-de-norico', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Severino de Nórico', 'title': 'Monje y apóstol de Nórico', 'am': AM, 'pm': PM,
  'liturgy': 'Feria del tiempo de Navidad · se recuerda a San Severino, monje',
  'virtue': 'La caridad en tiempos difíciles',
  'gesture': 'Hoy comparte algo que tienes guardado, comida, ropa o tiempo, con alguien que lo necesita.',
  'life': ['Severino llegó del Oriente hacia el tiempo en que falleció Atila, en el siglo V, a las tierras de Nórico, a orillas del río Danubio, en lo que hoy es Austria. El Imperio romano se derrumbaba y los pueblos vivían con miedo a las invasiones.',
           'Nunca quiso contar de dónde venía. Cuando le preguntaban, respondía que eso alimentaría la vanidad, y que lo importante era la patria del cielo. Vivía con gran pobreza y, según su biógrafo, caminaba descalzo aun en pleno invierno.',
           'Fundó un monasterio cerca de la ciudad de Favianis. En tiempo de hambre convenció a los que guardaban trigo de compartirlo con los pobres, rescató cautivos, aconsejó a los pueblos y a los jefes, y animó a todos a rezar y a ayunar.',
           'Partió un 8 de enero, a fines del siglo V, cantando con sus monjes el salmo 150. Su discípulo Eugipio escribió su vida, que se conserva y es una de las fuentes más valiosas sobre el fin del Imperio romano en esas tierras.'],
  'facts': ['Llegó a Nórico, a orillas del Danubio, hacia el tiempo en que falleció Atila, según su biógrafo Eugipio.', 'Nunca reveló de dónde venía: decía que contarlo alimentaría la vanidad.', 'Partió un 8 de enero cantando con sus monjes el salmo 150, «Alaben al Señor en su santuario».'],
  'book': {'title': 'Vida de San Severino', 'author': 'Eugipio, hacia 511', 'quote': '', 'cite': '', 'note': 'La biografía que escribió su discípulo Eugipio: un relato de primera mano sobre un santo que sostuvo a un pueblo cuando caía el Imperio romano.'},
  'sources': [EUG, EUG0, EV],
  'nameNote': '«Severino» viene del latín severus, «serio, firme».'},
 'en': {'name': 'Saint Severinus of Noricum', 'title': 'Monk and apostle of Noricum', 'prayer': PR_EN,
  'liturgy': 'Christmas weekday · Saint Severinus, monk, is remembered',
  'virtue': 'Charity in hard times',
  'gesture': 'Today share something you keep stored, food, clothing or time, with someone who needs it.',
  'life': ['Severinus came from the East around the time of Attila’s death, in the 5th century, to the lands of Noricum, on the banks of the Danube, in what is now Austria. The Roman Empire was collapsing and the people lived in fear of invasion.',
           'He never wanted to say where he came from. When asked, he answered that it would feed vainglory, and that what mattered was the homeland of heaven. He lived in great poverty and, according to his biographer, walked barefoot even in the depths of winter.',
           'He founded a monastery near the town of Favianis. In time of famine he persuaded those who hoarded grain to share it with the poor, ransomed captives, advised peoples and chiefs, and encouraged everyone to pray and fast.',
           'He went home to God on a January 8, at the end of the 5th century, singing Psalm 150 with his monks. His disciple Eugippius wrote his life, which survives and is one of the most valuable sources on the end of the Roman Empire in those lands.'],
  'facts': ['He came to Noricum, on the Danube, around the time of Attila’s death, according to his biographer Eugippius.', 'He never revealed where he came from: he said telling it would feed vainglory.', 'He died on a January 8 singing Psalm 150 with his monks, “Praise ye the Lord in his sanctuary.”'],
  'book': {'title': 'The Life of Saint Severinus', 'author': 'Eugippius, around 511', 'quote': 'Think not that what ye see is of my merit.', 'cite': 'Life of Saint Severinus, 4 (tr. Robinson)', 'note': 'The biography written by his disciple Eugippius: a firsthand account of a saint who held a people together as the Roman Empire fell.'},
  'sources': [EUG, EUG0],
  'nameNote': '“Severinus” comes from the Latin severus, “serious, steadfast.”'},
 'short': {
  'it': ('San Severino del Norico', 'Monaco e apostolo del Norico', 'Oggi condividi qualcosa che tieni da parte con chi ne ha bisogno.', 'San Severino, prega per i popoli che soffrono la guerra e insegnaci a condividere. Amen.', 'Visse povero sul Danubio, sfamò i poveri e riscattò i prigionieri.', 'La carità nei tempi difficili'),
  'pt': ('São Severino do Nórico', 'Monge e apóstolo do Nórico', 'Hoje partilha algo que tens guardado com quem precisa.', 'São Severino, roga pelos povos que sofrem a guerra e ensina-nos a partilhar. Amém.', 'Viveu pobre no Danúbio, alimentou os pobres e resgatou cativos.', 'A caridade em tempos difíceis'),
  'fr': ('Saint Séverin du Norique', 'Moine et apôtre du Norique', 'Aujourd’hui, partage ce que tu gardes avec quelqu’un qui en a besoin.', 'Saint Séverin, prie pour les peuples qui souffrent de la guerre et apprends-nous à partager. Amen.', 'Il vécut pauvre au bord du Danube, nourrit les pauvres et racheta des captifs.', 'La charité dans les temps difficiles'),
  'de': ('Heiliger Severin von Noricum', 'Mönch und Apostel Noricums', 'Teile heute etwas, das du aufbewahrst, mit jemandem in Not.', 'Heiliger Severin, bitte für die Völker im Krieg und lehre uns zu teilen. Amen.', 'Er lebte arm an der Donau, speiste die Armen und kaufte Gefangene frei.', 'Nächstenliebe in schweren Zeiten'),
  'la': ('Sanctus Severinus Noricensis', 'Monachus et apostolus Norici', 'Hodie cum egenis aliquid communica.', 'Sancte Severine, ora pro populis in bello. Amen.', 'Ad Danuvium pauper vixit et captivos redemit.', 'Caritas in temporibus difficilibus')},
 'bookShort': ('Vita Sancti Severini', 'Eugippius'),
 'names': {'la': 'Severinus', 'es': 'Severino', 'it': 'Severino', 'pt': 'Severino', 'fr': 'Séverin', 'en': 'Severinus', 'de': 'Severin', 'pl': 'Seweryn', 'tl': 'Severino', 'sw': 'Severino'},
 'feast': k('8 de enero', 'January 8', '8 gennaio', '8 de janeiro', '8 janvier', '8. Januar', 'Die VIII Ianuarii'),
 'places': [
  {'lat': 48.3833, 'lon': 15.5333, 'year': 's. V', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Favianis, a orillas del Danubio', 'Funda su monasterio y sirve a los pobres en tiempo de hambre.'), ('en', 'Favianis, on the Danube', 'Founds his monastery and serves the poor in time of famine.'), ('it', 'Favianis, sul Danubio', 'Fonda il suo monastero.'), ('pt', 'Favianis, no Danúbio', 'Funda o seu mosteiro.'), ('fr', 'Favianis, sur le Danube', 'Il fonde son monastère.'), ('de', 'Favianis an der Donau', 'Gründet sein Kloster.'), ('la', 'Favianis ad Danuvium', 'Monasterium condit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Severino', 'lead': 'El salmo 150 que Severino cantó al partir, en canto llano y en la versión de Monteverdi, y la canción de Navidad nacida a orillas de un río de Austria.'},
                'en': {'title': 'Music for Saint Severinus', 'lead': 'Psalm 150, which Severinus sang as he died, in plainchant and in Monteverdi’s setting, and the Christmas song born on the banks of an Austrian river.'}},
 'hymns': [
  {'title': 'Laudate Dominum in sanctis eius', 'lang': 'la', 'sub': k('Salmo 150, canto llano', 'Psalm 150, plainchant', 'Salmo 150, canto piano', 'Salmo 150, cantochão', 'Psaume 150, plain-chant', 'Psalm 150, Choral', 'Psalmus CL'),
   'note': k('«Alaben al Señor en su santuario»: el salmo que, según Eugipio, Severino cantó con sus monjes en su último día.', '“Praise ye the Lord in his sanctuary”: the psalm which, according to Eugippius, Severinus sang with his monks on his last day.', '', '', '', '', ''),
   'latin': ['Laudate Dominum in sanctis eius,\nlaudate eum in firmamento virtutis eius.\nOmnis spiritus laudet Dominum.'],
   'tr': k(['Alaben al Señor en su santuario,\nalábenlo en su poderoso firmamento.\nTodo lo que respira alabe al Señor.'], ['Praise the Lord in his sanctuary,\npraise him in the firmament of his power.\nLet everything that breathes praise the Lord.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Ensemble für frühe Musik Augsburg', 'chant', 'https://www.youtube.com/watch?v=A7Ys4T6Psd8')]},
  {'title': 'Laudate Dominum in sanctis eius · Monteverdi', 'lang': 'la', 'sub': k('Claudio Monteverdi, siglo XVII', 'Claudio Monteverdi, 17th century', 'Claudio Monteverdi, XVII secolo', 'Claudio Monteverdi, século XVII', 'Claudio Monteverdi, XVIIᵉ siècle', 'Claudio Monteverdi, 17. Jh.', 'Claudius Monteverdi'),
   'note': k('El mismo salmo convertido en una fiesta de voces e instrumentos por el gran maestro de Venecia.', 'The same psalm turned into a feast of voices and instruments by the great master of Venice.', '', '', '', '', ''),
   'listen': [listen('Cappella Stravagante', 'choir', 'https://www.youtube.com/watch?v=ho3N1_GZ5fo')]},
  {'title': 'Stille Nacht', 'lang': 'de', 'sub': k('Joseph Mohr y Franz Xaver Gruber, Oberndorf, 1818', 'Joseph Mohr and Franz Xaver Gruber, Oberndorf, 1818', 'Joseph Mohr e Franz Xaver Gruber, 1818', 'Joseph Mohr e Franz Xaver Gruber, 1818', 'Joseph Mohr et Franz Xaver Gruber, 1818', 'Joseph Mohr und Franz Xaver Gruber, 1818', 'Mohr et Gruber, 1818'),
   'note': k('«Noche de paz» nació en Austria, la antigua tierra de Nórico, y se cantó por primera vez con guitarra. Aquí, en su versión original, en Oberndorf.', '“Silent Night” was born in Austria, the old land of Noricum, and was first sung with a guitar. Here, in its original version, in Oberndorf.', '', '', '', '', ''),
   'listen': [listen('Johannes Braunias', 'choir', 'https://www.youtube.com/watch?v=cesxg94Sc74')]}],
 'playlistLabel': k('San Severino: escucha las tres piezas seguidas', 'Saint Severinus: play all three pieces', 'San Severino: ascolta tutti i brani', 'São Severino: ouve todas as peças', 'Saint Séverin : écoute les trois pièces', 'Heiliger Severin: alle Stücke anhören', 'S. Severinus: omnia audi'),
 'bookDeep': {'links': [EUG | {'lang': 'en'}, EUG0 | {'lang': 'en'}, EV | {'lang': 'es'}],
  'es': {'title': 'Vida de San Severino, de Eugipio', 'paras': [
   'La Vida de San Severino fue escrita por Eugipio, su discípulo, unos treinta años después de la partida del santo, hacia el año 511. Eugipio era monje y vivía entonces en un monasterio cerca de Nápoles, adonde los monjes habían llevado los restos de Severino.',
   'Eugipio escribió para que no se perdiera la memoria de un hombre que había sostenido a todo un pueblo en el peor momento: cuando las guarniciones romanas del Danubio quedaban abandonadas y las ciudades sufrían saqueos y hambre.',
   'La idea central es que la santidad no es huir del mundo cuando se cae, sino quedarse para servir: rezar, compartir el pan, consolar, aconsejar, rescatar a los cautivos y dar esperanza.',
   'El libro está hecho de capítulos breves, cada uno con un episodio: la llegada de Severino, sus avisos a las ciudades, el hambre de Favianis, el rescate de prisioneros, sus encuentros con los reyes de los pueblos vecinos y su partida cantando un salmo.',
   'Siguen sirviendo dos ideas: que en tiempos de crisis hace falta gente que no se deje vencer por el miedo; y que el bien que hacemos es regalo de Dios, no mérito propio, como repetía Severino.',
   'Para un cuarto de hora, lee el capítulo 3, sobre el hambre en Favianis, y el capítulo 43, sobre su partida. La traducción inglesa de 1914 está gratis en internet.']},
  'en': {'title': 'The Life of Saint Severinus, by Eugippius', 'paras': [
   'The Life of Saint Severinus was written by Eugippius, his disciple, some thirty years after the saint’s passing, around 511. Eugippius was a monk then living in a monastery near Naples, where the monks had brought Severinus’s remains.',
   'Eugippius wrote so that the memory of a man who had held a whole people together at the worst moment would not be lost: when the Roman garrisons on the Danube were left abandoned and the towns suffered raids and famine.',
   'The central idea is that holiness is not fleeing the world when it collapses, but staying to serve: praying, sharing bread, comforting, advising, ransoming captives and giving hope.',
   'The book is made of short chapters, each with one episode: Severinus’s arrival, his warnings to the towns, the famine at Favianis, the ransom of prisoners, his meetings with the kings of neighboring peoples and his passing while singing a psalm.',
   'Two ideas still help: that in times of crisis we need people who are not overcome by fear; and that the good we do is God’s gift, not our own merit, as Severinus kept saying: “Think not that what ye see is of my merit.”',
   'For a quarter of an hour, read chapter 3, on the famine at Favianis, and chapter 43, on his passing. The 1914 English translation is free online.']}}}

if __name__ == '__main__':
    build(D)
