import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 29 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-29'}
CE = {'label': 'Catholic Encyclopedia · St. Gildas (New Advent)', 'url': 'https://www.newadvent.org/cathen/06557c.htm'}
GU = {'label': 'Gildas · On the Ruin of Britain, traducción inglesa de J. A. Giles (Project Gutenberg, en inglés)', 'url': 'https://www.gutenberg.org/ebooks/1949'}
GUEN = {'label': 'Gildas · On the Ruin of Britain, translated by J. A. Giles (Project Gutenberg)', 'url': GU['url']}

AM = ('San Gildas, / naciste en la isla de Britania / y desde joven buscaste a Dios / en la escuela de los monjes. // '
      'Viste a tu tierra sufrir guerras / y a muchos de los que mandaban olvidar el Evangelio, / y tuviste el valor de llamarlos a la conversión, / con palabras de la Biblia. // '
      'Después cruzaste el mar / y en Bretaña, / en la costa de Francia, / fundaste un monasterio / donde rezaste y enseñaste. // '
      'Hoy el Evangelio habla de una semilla pequeña, / la de mostaza, / que crece hasta dar sombra a los pájaros. // '
      'Señor, / tu Reino crece en silencio, / aunque no lo veamos. / Danos paciencia para sembrar el bien, / valor para decir la verdad con caridad / y confianza en que tú haces crecer lo sembrado. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Jesús dice que la semilla crece / mientras el sembrador duerme, / sin que él sepa cómo. // '
      'Esta noche deja en manos de Dios / lo que sembraste hoy: / una palabra, / un trabajo, / un esfuerzo que parece no dar fruto. // '
      'Él lo hace crecer. / Tú descansa. // '
      'Y pide por los que tienen que decir una verdad difícil, / para que la digan con amor. // '
      'San Gildas, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Gildas, you were born on the island of Britain and from your youth you sought God in the school of the monks. You saw your land suffer wars and many of those in power forget the Gospel, and you had the courage to call them to conversion with the words of the Bible. '
         'Then you crossed the sea, and in Brittany, on the coast of France, you founded a monastery where you prayed and taught. Today the Gospel speaks of a small seed, the mustard seed, that grows until it gives shade to the birds. '
         'Lord, your Kingdom grows in silence, even when we do not see it. Give us patience to sow what is good, courage to speak the truth with charity, and trust that you make what is sown grow. Amen.')

D = {'date': '2027-01-29', 'slug': 'san-gildas-el-sabio', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Gildas el Sabio', 'title': 'Abad', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la III semana del tiempo ordinario · el Martirologio recuerda a San Gildas, abad · Heb 10,32-39; Sal 37; Mc 4,26-34',
  'virtue': 'La valentía para decir la verdad',
  'gesture': 'Hoy di una verdad que cuesta, pero dila con cariño.',
  'life': ['Gildas nació a comienzos del siglo VI en la Britania del norte, según sus biografías cerca del río Clyde, en la actual Escocia, en una familia noble. Muy joven se fue a estudiar a Gales, a la escuela del abad San Iltud, donde se formaron otros santos de la época, como San Sansón.',
           'Las tradiciones antiguas cuentan que fue ordenado sacerdote y que predicó también en Irlanda, donde fundó iglesias y monasterios. Se dice además que peregrinó a Roma, aunque de esto no hay certeza.',
           'Escribió en latín una obra que se llama Sobre la ruina de Britania. En ella cuenta la historia de su tierra y llama a la conversión a cinco reyes y a los clérigos de su tiempo, con muchísimas citas de la Biblia. Por su saber lo llamaron Gildas el Sabio.',
           'Pasó sus últimos años en Bretaña, en la costa de Francia. Vivió primero en la pequeña isla de Houat y después fundó un monasterio en Rhuys, en tierra firme. Según la tradición partió al cielo hacia el año 570. Sus dos biografías se escribieron siglos más tarde y no siempre coinciden, por eso muchos detalles de su vida son inciertos.'],
  'facts': ['Se formó en Gales, en la escuela del abad San Iltud.', 'Escribió en latín Sobre la ruina de Britania.', 'Fundó un monasterio en Rhuys, en Bretaña, donde todavía hay un pueblo que lleva su nombre.'],
  'book': {'title': 'Sobre la ruina de Britania', 'author': 'San Gildas', 'quote': '', 'cite': '', 'note': 'Una llamada a la conversión escrita en el siglo VI, con la Biblia en la mano, a los que gobernaban y a los pastores de su tierra.'},
  'sources': [EV, CE, GU],
  'nameNote': 'El origen del nombre «Gildas» es incierto. Lo llamaron «el Sabio», en latín Gildas Sapiens, por lo mucho que sabía de la Escritura.'},
 'en': {'name': 'Saint Gildas the Wise', 'title': 'Abbot', 'prayer': PR_EN,
  'liturgy': 'Friday of the Third Week in Ordinary Time · the Martyrology remembers Saint Gildas, abbot · Heb 10:32-39; Ps 37; Mk 4:26-34',
  'virtue': 'Courage to speak the truth',
  'gesture': 'Today speak a truth that costs you, but say it kindly.',
  'life': ['Gildas was born at the beginning of the sixth century in northern Britain, according to his biographies near the River Clyde in today’s Scotland, into a noble family. As a youth he went to study in Wales, at the school of the abbot Saint Illtud, where other saints of the time were trained, such as Saint Samson.',
           'Ancient traditions say he was ordained a priest and also preached in Ireland, where he founded churches and monasteries. It is also said that he went on pilgrimage to Rome, though this is not certain.',
           'He wrote a work in Latin called On the Ruin of Britain. In it he tells the history of his land and calls five kings and the clergy of his time to conversion, with a great many quotations from the Bible. For his learning he was called Gildas the Wise.',
           'He spent his last years in Brittany, on the coast of France. He lived first on the small island of Houat and then founded a monastery at Rhuys, on the mainland. According to tradition he went to heaven around the year 570. His two biographies were written centuries later and do not always agree, so many details of his life are uncertain.'],
  'facts': ['He was trained in Wales, at the school of the abbot Saint Illtud.', 'He wrote On the Ruin of Britain in Latin.', 'He founded a monastery at Rhuys, in Brittany, where a village still bears his name.'],
  'book': {'title': 'On the Ruin of Britain', 'author': 'Saint Gildas', 'quote': '', 'cite': '', 'note': 'A call to conversion written in the sixth century, Bible in hand, to the rulers and pastors of his land.'},
  'sources': [CE, GUEN],
  'nameNote': 'The origin of the name “Gildas” is uncertain. He was called “the Wise,” Gildas Sapiens in Latin, for his great knowledge of Scripture.'},
 'short': {
  'it': ('San Gildas il Saggio', 'Abate', 'Oggi di’ una verità difficile, ma con affetto.', 'San Gildas, prega per noi. Amen.', 'Formato in Galles, fondò un monastero a Rhuys, in Bretagna.', 'Il coraggio della verità'),
  'pt': ('São Gildas, o Sábio', 'Abade', 'Hoje diz uma verdade difícil, mas com carinho.', 'São Gildas, roga por nós. Amém.', 'Formado no País de Gales, fundou um mosteiro em Rhuys, na Bretanha.', 'A coragem da verdade'),
  'fr': ('Saint Gildas le Sage', 'Abbé', 'Aujourd’hui, dis une vérité difficile, mais avec douceur.', 'Saint Gildas, prie pour nous. Amen.', 'Formé au pays de Galles, il fonda un monastère à Rhuys, en Bretagne.', 'Le courage de la vérité'),
  'de': ('Heiliger Gildas der Weise', 'Abt', 'Sag heute eine schwere Wahrheit, aber liebevoll.', 'Heiliger Gildas, bitte für uns. Amen.', 'In Wales ausgebildet, gründete er ein Kloster in Rhuys in der Bretagne.', 'Mut zur Wahrheit'),
  'la': ('Sanctus Gildas Sapiens', 'Abbas', 'Hodie veritatem difficilem cum caritate dic.', 'Sancte Gilda, ora pro nobis. Amen.', 'Monasterium in Ruiensi paeninsula condidit.', 'Fortitudo veritatis')},
 'bookShort': ('De excidio Britanniae', 'Sanctus Gildas'),
 'names': {'la': 'Gildas', 'es': 'Gildas', 'it': 'Gildas', 'pt': 'Gildas', 'fr': 'Gildas', 'en': 'Gildas', 'de': 'Gildas', 'pl': 'Gildas', 'tl': 'Gildas', 'sw': 'Gildas'},
 'feast': k('29 de enero', 'January 29', '29 gennaio', '29 de janeiro', '29 janvier', '29. Januar', 'Die XXIX Ianuarii'),
 'places': [
  {'lat': 51.4081, 'lon': -3.4870, 'year': 's. VI', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Llanilltud Fawr', 'Estudia en la escuela de San Iltud.'), ('en', 'Llantwit Major', 'Studies at Saint Illtud’s school.'), ('it', 'Llantwit Major', 'Studia alla scuola di sant’Iltud.'), ('pt', 'Llantwit Major', 'Estuda na escola de Santo Iltud.'), ('fr', 'Llantwit Major', 'Étudie à l’école de saint Illtud.'), ('de', 'Llantwit Major', 'Lernt in der Schule des hl. Illtud.'), ('la', 'Lanilltutus', 'Discit.')]}},
  {'lat': 47.5003, 'lon': -2.8392, 'year': 's. VI', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Saint-Gildas-de-Rhuys', 'Funda su monasterio en Bretaña.'), ('en', 'Saint-Gildas-de-Rhuys', 'Founds his monastery in Brittany.'), ('it', 'Saint-Gildas-de-Rhuys', 'Fonda il suo monastero.'), ('pt', 'Saint-Gildas-de-Rhuys', 'Funda o seu mosteiro.'), ('fr', 'Saint-Gildas-de-Rhuys', 'Fonde son monastère.'), ('de', 'Saint-Gildas-de-Rhuys', 'Gründet sein Kloster.'), ('la', 'Ruium', 'Monasterium condit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Gildas', 'lead': '«La boca del justo medita la sabiduría», en el canto gregoriano y en la versión de Bruckner, y un himno irlandés antiguo, «Sé tú mi visión», de las tierras donde predicó.'},
                'en': {'title': 'Music for Saint Gildas', 'lead': '“The mouth of the just meditates wisdom,” in Gregorian chant and in Bruckner’s setting, and an old Irish hymn, “Be Thou My Vision,” from the lands where he preached.'}},
 'hymns': [
  {'title': 'Os iusti', 'lang': 'la', 'sub': k('Gradual gregoriano', 'Gregorian gradual', 'Graduale gregoriano', 'Gradual gregoriano', 'Graduel grégorien', 'Gregorianisches Graduale', 'Graduale'),
   'note': k('Del salmo 37, el mismo que se reza hoy en la Misa: la boca del justo medita la sabiduría y su lengua habla lo que es recto.', 'From Psalm 37, the one prayed at Mass today: the mouth of the just meditates wisdom and his tongue speaks what is right.', '', '', '', '', ''),
   'latin': ['Os iusti meditabitur sapientiam,\net lingua eius loquetur iudicium.'],
   'tr': k(['La boca del justo medita la sabiduría,\ny su lengua habla lo que es recto.'], ['The mouth of the just meditates wisdom,\nand his tongue speaks what is right.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=rm1f0bxPAnA')]},
  {'title': 'Os justi · Bruckner', 'lang': 'la', 'sub': k('Motete sobre el mismo salmo', 'Motet on the same psalm', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motetum'),
   'note': k('Las mismas palabras en el motete de Anton Bruckner, cantado por el coro de la Universidad de Múnich.', 'The same words in Anton Bruckner’s motet, sung by the University Choir of Munich.', '', '', '', '', ''),
   'listen': [listen('UniversitätsChor München', 'choir', 'https://www.youtube.com/watch?v=SAey-AsoEZI')]},
  {'title': 'Be Thou My Vision', 'lang': 'en', 'sub': k('Himno sobre un antiguo poema irlandés', 'Hymn on an ancient Irish poem', 'Inno su un antico poema irlandese', 'Hino sobre um antigo poema irlandês', 'Hymne sur un ancien poème irlandais', 'Hymnus nach einem altirischen Gedicht', 'Hymnus'),
   'note': k('«Sé tú mi visión, Señor de mi corazón»: un poema antiguo de Irlanda, una de las tierras donde, según la tradición, predicó Gildas, cantado por el coro de la catedral de Salisbury.', '“Be thou my vision, O Lord of my heart”: an ancient poem from Ireland, one of the lands where, according to tradition, Gildas preached, sung by Salisbury Cathedral Choir.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Salisbury', 'choir', 'https://www.youtube.com/watch?v=8v8FnoHbDgY')]}],
 'playlistLabel': k('San Gildas: escucha las tres piezas seguidas', 'Saint Gildas: play all three pieces', 'San Gildas: ascolta tutti i brani', 'São Gildas: ouve todas as peças', 'Saint Gildas : écoute les trois pièces', 'Heiliger Gildas: alle Stücke anhören', 'Sanctus Gildas: omnia audi'),
 'bookDeep': {'links': [GU | {'lang': 'en'}, CE | {'lang': 'en'}],
  'es': {'title': 'Sobre la ruina de Britania', 'paras': [
   'El título latino es De excidio et conquestu Britanniae, «Sobre la ruina y la conquista de Britania». Gildas lo escribió en el siglo VI, y es uno de los pocos textos de aquella tierra y de aquel tiempo que han llegado hasta nosotros.',
   'La obra tiene tres partes. Empieza con un prefacio en el que Gildas explica por qué escribe: le duele lo que ve y siente que no puede callar.',
   'La segunda parte cuenta la historia de Britania desde los romanos hasta su tiempo. No es una crónica fría: Gildas lee esa historia como la Biblia lee la historia de Israel, buscando en ella la mano de Dios y la llamada a volver a él.',
   'La tercera parte es una carta a cinco reyes de su época y a los clérigos. Les reprocha la violencia, la injusticia y la pereza en su servicio, y los llama a convertirse. Casi cada página está llena de citas de los profetas, de los salmos y del Evangelio.',
   'Es un texto fuerte, y hay que leerlo como lo que es: la voz de un monje que quería despertar a los que tenían poder y a los pastores de su pueblo. No desprecia a su tierra; le duele porque la ama.',
   'Para hoy deja una pregunta sencilla: ¿a quién le debo una palabra de verdad dicha con amor? Y también una confianza: Dios puede rehacer lo que parece perdido.',
   'Project Gutenberg ofrece gratis la traducción inglesa de J. A. Giles, del siglo XIX. Hay ediciones en español en bibliotecas, pero no conocemos una gratuita en internet.']},
  'en': {'title': 'On the Ruin of Britain', 'paras': [
   'The Latin title is De excidio et conquestu Britanniae, “On the Ruin and Conquest of Britain.” Gildas wrote it in the sixth century, and it is one of the few texts from that land and time to have reached us.',
   'The work has three parts. It begins with a preface in which Gildas explains why he writes: what he sees grieves him and he feels he cannot remain silent.',
   'The second part tells the history of Britain from the Romans to his own day. It is not a cold chronicle: Gildas reads that history as the Bible reads the history of Israel, looking for the hand of God and the call to return to him.',
   'The third part is a letter to five kings of his time and to the clergy. He reproaches them for violence, injustice and sloth in their service, and calls them to conversion. Almost every page is full of quotations from the prophets, the psalms and the Gospel.',
   'It is a strong text, and should be read for what it is: the voice of a monk who wanted to wake up those in power and the pastors of his people. He does not despise his land; it grieves him because he loves it.',
   'For today it leaves a simple question: to whom do I owe a word of truth spoken with love? And also a trust: God can rebuild what seems lost.',
   'Project Gutenberg offers J. A. Giles’s nineteenth-century English translation free of charge.']}}}

if __name__ == '__main__':
    build(D)
