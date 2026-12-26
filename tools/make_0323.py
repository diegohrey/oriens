import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 23 de marzo de 2027: Martes Santo', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-23'}
VN = {'label': 'Vatican News · Santos del 23 de marzo: Santo Toribio de Mogrovejo', 'url': 'https://www.vaticannews.va/es/santos/03/23.html'}
CE = {'label': 'Catholic Encyclopedia · St. Toribio Alfonso Mogrovejo (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/14781a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Toribio Alfonso Mogrovejo (New Advent)', 'url': CE['url']}
PL = {'label': 'Doctrina cristiana y catecismo para instrucción de los indios, Lima, 1584 (Primeros Libros de las Américas)', 'url': 'https://primeroslibros.org/spotlight/primeros-libros-de-las-americas/catalog/34086ade07de4709f2a232e2a379dcd8'}
JCB = {'label': 'John Carter Brown Library · The Doctrina christiana of Lima, 1584', 'url': 'https://www.brown.edu/Facilities/John_Carter_Brown_Library/exhibitions/peru/peru/ch_doctrino.php'}

AM = ('Señor Jesús, / en la última cena, / con el corazón turbado, / dijiste: / uno de vosotros me va a entregar. / Judas tomó el bocado y salió. / Y el evangelio añade: / era de noche. // '
      'A Pedro, que prometía dar la vida por ti, / le dijiste con tristeza y con amor: / antes de que cante el gallo / me negarás tres veces. // '
      'Hoy recordamos también a Santo Toribio de Mogrovejo, / arzobispo de Lima, / que recorrió a pie los caminos del Perú / para anunciarte en la lengua de cada pueblo, / bautizando, confirmando / y fundando escuelas y hospitales. // '
      'Señor, / cuando te fallemos, / no dejes de mirarnos / como miraste a Pedro, / y danos la gracia de volver a ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Isaías dice hoy: / el Señor me llamó desde el seno materno, / y me hizo luz de las naciones, / para que su salvación llegue hasta el confín de la tierra. // '
      'Esta noche, / antes de dormir, / reza por los obispos de América Latina, / y por quienes llevan el Evangelio a lugares lejanos, / a pie, con paciencia y en la lengua de cada pueblo. // '
      'Santo Toribio, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, at the Last Supper, troubled in spirit, you said: one of you will betray me. Judas took the morsel and went out. And the Gospel adds: it was night. To Peter, who promised to lay down his life for you, you said with sorrow and with love: before the cock crows you will deny me three times. '
         'Today we also remember Saint Toribio of Mogrovejo, archbishop of Lima, who walked the roads of Peru to proclaim you in the language of each people, baptizing, confirming and founding schools and hospitals. Lord, when we fail you, do not stop looking at us as you looked at Peter, and give us the grace to return to you. Amen.')

D = {'date': '2027-03-23', 'slug': 'martes-santo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Martes Santo', 'title': 'Con Santo Toribio de Mogrovejo', 'am': AM, 'pm': PM,
  'liturgy': 'Martes Santo · Is 49,1-6; Sal 71; Jn 13,21-33.36-38 · El Martirologio recuerda a Santo Toribio de Mogrovejo, obispo de Lima, cuya memoria no se celebra este año por caer en Semana Santa',
  'virtue': 'Volver después de caer',
  'gesture': 'Hoy pide perdón a alguien a quien le fallaste.',
  'life': ['El Martes Santo la Iglesia lee el anuncio de la traición. En la última cena, Jesús, profundamente turbado, dice: uno de vosotros me va a entregar. Da un bocado a Judas, y Judas sale enseguida. El evangelista añade: era de noche. Después Jesús anuncia a Pedro que lo negará tres veces antes de que cante el gallo.',
           'El Martirologio recuerda hoy a Santo Toribio de Mogrovejo. Nació en 1538 en Mayorga, en el reino de León, en España. Fue profesor de leyes en Salamanca y juez en Granada, y era todavía laico cuando el rey Felipe II lo propuso para arzobispo de Lima. Fue ordenado sacerdote en 1578 y obispo dos años después.',
           'Llegó al Perú en 1581 y caminó hasta Lima bautizando y enseñando. Recorrió tres veces su inmensa arquidiócesis, casi siempre a pie, reunió sínodos y concilios, mandó preparar un catecismo en español, quechua y aimara, y fundó en Lima, en 1591, el seminario. Entre los muchos que confirmó estaba Santa Rosa de Lima.',
           'Partió al cielo el 23 de marzo de 1606 en Saña, en el norte del Perú, durante una de sus visitas. Fue canonizado en 1726 y es patrono del episcopado latinoamericano. Solía repetir que el tiempo no es nuestro y que tendremos que dar cuenta de él.'],
  'facts': ['Jesús anunció que Pedro lo negaría tres veces.', 'Santo Toribio recorrió a pie su arquidiócesis tres veces.', 'En 1591 fundó el seminario de Lima.'],
  'book': {'title': 'Doctrina cristiana y catecismo para instrucción de los indios', 'author': 'Concilio provincial de Lima, impreso por Antonio Ricardo, Lima, 1584', 'quote': '', 'cite': '', 'note': 'El catecismo que el concilio reunido por Santo Toribio mandó preparar, en español, quechua y aimara, uno de los primeros libros impresos en el Perú.'},
  'sources': [EV, VN, CE, PL],
  'nameNote': '«Toribio» viene de Santo Toribio de Astorga, obispo del siglo V muy venerado en León, la tierra natal de Mogrovejo.'},
 'en': {'name': 'Tuesday of Holy Week', 'title': 'With Saint Toribio of Mogrovejo', 'prayer': PR_EN,
  'liturgy': 'Tuesday of Holy Week · Is 49:1-6; Ps 71; Jn 13:21-33, 36-38 · The Martyrology remembers Saint Toribio of Mogrovejo, bishop of Lima, whose memorial is not celebrated this year because it falls in Holy Week',
  'virtue': 'Coming back after falling',
  'gesture': 'Today ask forgiveness of someone you let down.',
  'life': ['On Tuesday of Holy Week the Church reads the announcement of the betrayal. At the Last Supper, Jesus, deeply troubled, says: one of you will betray me. He gives a morsel to Judas, and Judas goes out at once. The evangelist adds: it was night. Then Jesus tells Peter that he will deny him three times before the cock crows.',
           'The Martyrology today remembers Saint Toribio of Mogrovejo. He was born in 1538 in Mayorga, in the kingdom of León, in Spain. He was a professor of law at Salamanca and a judge in Granada, and was still a layman when King Philip II proposed him as archbishop of Lima. He was ordained a priest in 1578 and a bishop two years later.',
           'He reached Peru in 1581 and walked to Lima baptizing and teaching. He crossed his immense archdiocese three times, mostly on foot, held synods and councils, had a catechism prepared in Spanish, Quechua and Aymara, and founded the seminary in Lima in 1591. Among the many he confirmed was Saint Rose of Lima.',
           'He went to heaven on March 23, 1606, in Saña, in northern Peru, during one of his visits. He was canonized in 1726 and is patron of the Latin American episcopate. He used to say that time is not our own and that we will have to give an account of it.'],
  'facts': ['Jesus foretold that Peter would deny him three times.', 'Saint Toribio crossed his archdiocese on foot three times.', 'In 1591 he founded the seminary of Lima.'],
  'book': {'title': 'Christian doctrine and catechism for the instruction of the Indians', 'author': 'Provincial council of Lima, printed by Antonio Ricardo, Lima, 1584', 'quote': '', 'cite': '', 'note': 'The catechism the council gathered by Saint Toribio had prepared, in Spanish, Quechua and Aymara, one of the first books printed in Peru.'},
  'sources': [CEEN, JCB],
  'nameNote': '“Toribio” comes from Saint Toribio of Astorga, a fifth-century bishop much venerated in León, Mogrovejo’s homeland.'},
 'short': {
  'it': ('Martedì Santo', 'Con san Turibio di Mogrovejo', 'Oggi chiedi perdono a qualcuno che hai deluso.', 'Signore, guardaci come hai guardato Pietro. Amen.', 'Gesù annuncia il rinnegamento di Pietro.', 'Rialzarsi dopo la caduta'),
  'pt': ('Terça-feira Santa', 'Com São Turíbio de Mogrovejo', 'Hoje pede perdão a alguém a quem falhaste.', 'Senhor, olha-nos como olhaste para Pedro. Amém.', 'Jesus anuncia a negação de Pedro.', 'Voltar depois de cair'),
  'fr': ('Mardi saint', 'Avec saint Turibe de Mogrovejo', 'Aujourd’hui, demande pardon à quelqu’un que tu as déçu.', 'Seigneur, regarde-nous comme tu as regardé Pierre. Amen.', 'Jésus annonce le reniement de Pierre.', 'Revenir après la chute'),
  'de': ('Dienstag der Karwoche', 'Mit dem heiligen Turibio von Mogrovejo', 'Bitte heute jemanden um Verzeihung, den du enttäuscht hast.', 'Herr, schau uns an, wie du Petrus angeschaut hast. Amen.', 'Jesus kündigt die Verleugnung des Petrus an.', 'Nach dem Fall zurückkehren'),
  'la': ('Feria III Hebdomadae Sanctae', 'Cum Sancto Toribio', 'Hodie veniam pete.', 'Domine, respice nos sicut Petrum. Amen.', 'Iesus negationem Petri praedicit.', 'Post lapsum redire')},
 'bookShort': ('Doctrina christiana', 'Concilium Limense'),
 'namesTitle': {'es': 'Cómo se llama Toribio', 'la': 'Toribius', 'en': 'How Toribio is called', 'it': 'Come si chiama Turibio', 'pt': 'Como se chama Turíbio', 'fr': 'Comment s’appelle Turibe', 'de': 'Wie Turibio heißt', 'pl': 'Jak nazywa się Turybiusz', 'tl': 'Paano tinatawag si Toribio', 'sw': 'Jina la Toribio'},
 'names': {'la': 'Toribius', 'es': 'Toribio', 'it': 'Turibio', 'pt': 'Turíbio', 'fr': 'Turibe', 'en': 'Turibius', 'de': 'Turibio', 'pl': 'Turybiusz', 'tl': 'Toribio', 'sw': 'Toribio'},
 'feast': k('Martes Santo, 23 de marzo de 2027; Santo Toribio, 23 de marzo', 'Tuesday of Holy Week, March 23, 2027; Saint Toribio, March 23', 'Martedì Santo, 23 marzo 2027', 'Terça-feira Santa, 23 de março de 2027', 'Mardi saint, 23 mars 2027', 'Dienstag der Karwoche, 23. März 2027', 'Feria III Hebdomadae Sanctae'),
 'places': [
  {'lat': 42.1667, 'lon': -5.4167, 'year': '1538', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Mayorga, León', 'Pueblo natal de Santo Toribio.'), ('en', 'Mayorga, León', 'Saint Toribio’s home town.'), ('it', 'Mayorga, León', 'Paese natale.'), ('pt', 'Mayorga, León', 'Terra natal.'), ('fr', 'Mayorga, León', 'Ville natale.'), ('de', 'Mayorga, León', 'Geburtsort.'), ('la', 'Maiorica Legionensis', 'Patria.')]}},
  {'lat': -12.0464, 'lon': -77.0428, 'year': '1581', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lima', 'Su arquidiócesis y su seminario.'), ('en', 'Lima', 'His archdiocese and his seminary.'), ('it', 'Lima', 'La sua arcidiocesi.'), ('pt', 'Lima', 'A sua arquidiocese.'), ('fr', 'Lima', 'Son archidiocèse.'), ('de', 'Lima', 'Sein Erzbistum.'), ('la', 'Lima', 'Archidioecesis.')]}},
  {'lat': -6.9167, 'lon': -79.5833, 'year': '1606', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Saña, Perú', 'Allí partió al cielo, durante una visita.'), ('en', 'Saña, Peru', 'He went to heaven here, during a visit.'), ('it', 'Saña, Perù', 'Il suo ultimo viaggio.'), ('pt', 'Saña, Peru', 'A sua última viagem.'), ('fr', 'Saña, Pérou', 'Son dernier voyage.'), ('de', 'Saña, Peru', 'Seine letzte Reise.'), ('la', 'Saña', 'Iter ultimum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Martes Santo', 'lead': '«Hanacpachap cussicuinin», el himno en quechua a la Virgen publicado en Lima en 1631, la primera polifonía impresa en América, nacido de la evangelización que impulsó Santo Toribio; el aria «Erbarme dich» de Bach, el llanto de Pedro después de negar a Jesús, y «O vos omnes» de Tomás Luis de Victoria.'},
                'en': {'title': 'Music for Tuesday of Holy Week', 'lead': '“Hanacpachap cussicuinin,” the Quechua hymn to the Virgin published in Lima in 1631, the first polyphony printed in the Americas, born of the evangelization Saint Toribio promoted; Bach’s aria “Erbarme dich,” Peter’s weeping after denying Jesus; and “O vos omnes” by Tomás Luis de Victoria.'}},
 'hymns': [
  {'title': 'Hanacpachap cussicuinin', 'lang': 'qu', 'sub': k('Himno en quechua a la Virgen, Lima, 1631', 'Quechua hymn to the Virgin, Lima, 1631', 'Inno in quechua alla Vergine', 'Hino em quíchua à Virgem', 'Hymne en quechua à la Vierge', 'Quechua-Hymnus an die Jungfrau', 'Hymnus Quechua'),
   'note': k('«Alegría del cielo»: a cuatro voces, publicado por Juan Pérez de Bocanegra en su ritual de 1631, el primer canto polifónico impreso en el Nuevo Mundo.', '“Joy of heaven”: in four voices, published by Juan Pérez de Bocanegra in his ritual of 1631, the earliest vocal polyphony printed in the New World.', '', '', '', '', ''),
   'listen': [listen('Belarmo', 'choir', 'https://www.youtube.com/watch?v=0yAjqcEpNtY')]},
  {'title': 'Erbarme dich · Bach', 'lang': 'de', 'sub': k('Pasión según San Mateo, BWV 244', 'Saint Matthew Passion, BWV 244', 'Passione secondo Matteo', 'Paixão segundo São Mateus', 'Passion selon saint Matthieu', 'Matthäus-Passion', 'Passio secundum Matthaeum'),
   'note': k('«Ten piedad, Dios mío, por mis lágrimas»: el aria que sigue a la negación de Pedro, cuando el gallo canta y él llora amargamente.', '“Have mercy, my God, for the sake of my tears”: the aria that follows Peter’s denial, when the cock crows and he weeps bitterly.', '', '', '', '', ''),
   'listen': [listen('Nederlands Kamerkoor', 'orchestra', 'https://www.youtube.com/watch?v=6AH_HEfc1g4')]},
  {'title': 'O vos omnes · Victoria', 'lang': 'la', 'sub': k('Responsorio de Semana Santa, Lamentaciones 1,12', 'Holy Week responsory, Lamentations 1:12', 'Responsorio della Settimana Santa', 'Responsório da Semana Santa', 'Répons de la Semaine sainte', 'Responsorium der Karwoche', 'Responsorium'),
   'note': k('«Oh vosotros, los que pasáis por el camino, mirad si hay dolor como mi dolor».', '“O all you who pass by the way, look and see if there is any sorrow like my sorrow.”', '', '', '', '', ''),
   'listen': [listen('Coro de la Catedral de Westminster', 'polyphony', 'https://www.youtube.com/watch?v=NwAuamlVAYs')]}],
 'playlistLabel': k('Martes Santo: escucha las tres piezas seguidas', 'Tuesday of Holy Week: play all three pieces', 'Martedì Santo: ascolta tutti i brani', 'Terça-feira Santa: ouve todas as peças', 'Mardi saint : écoute les trois pièces', 'Dienstag der Karwoche: alle Stücke anhören', 'Feria III: omnia audi'),
 'bookDeep': {'links': [PL | {'lang': 'es'}, JCB | {'lang': 'en'}],
  'es': {'title': 'El catecismo de Lima de 1584', 'paras': [
   'Cuando Santo Toribio llegó al Perú, en 1581, se encontró con un territorio inmenso y con pueblos que hablaban muchas lenguas. Una de sus primeras decisiones fue reunir a los obispos de la región en un concilio provincial en Lima.',
   'Una de las tareas principales de aquel concilio fue preparar un catecismo único, con autoridad, para enseñar la fe a los indígenas recién convertidos, de modo que todos los sacerdotes enseñaran lo mismo y con las mismas palabras.',
   'El resultado fue la Doctrina cristiana y catecismo para instrucción de los indios, impresa en Lima, la Ciudad de los Reyes, en 1584, por el impresor Antonio Ricardo. Es uno de los ejemplos más importantes de los primeros libros impresos en el Perú.',
   'Lo más llamativo es su forma: el texto en español va a lo ancho de la página, y debajo, en dos columnas paralelas, aparecen las versiones en quechua y en aimara, las dos grandes lenguas de los Andes.',
   'Así, el mensaje del Evangelio llegaba a cada pueblo en su propia lengua. Para muchos, fue la primera vez que oyeron la fe explicada con sus propias palabras.',
   'Uno de los ejemplares que se conservan está en la Biblioteca General Histórica de la Universidad de Salamanca, la misma universidad donde Toribio había sido profesor de leyes.',
   'La ficha del libro, con acceso a su copia digital, está gratis en el proyecto Primeros Libros de las Américas.']},
  'en': {'title': 'The Lima catechism of 1584', 'paras': [
   'When Saint Toribio reached Peru in 1581, he found an immense territory and peoples who spoke many languages. One of his first decisions was to gather the bishops of the region in a provincial council in Lima.',
   'One of the chief tasks of that council was to prepare a single, authoritative catechism to teach the faith to newly converted Indigenous people, so that all priests would teach the same thing in the same words.',
   'The result was the Doctrina christiana y catecismo para instrucción de los indios, printed in Lima, the City of the Kings, in 1584, by the printer Antonio Ricardo. It is among the most important early examples of printing in Peru.',
   'Most striking is its layout: the Spanish text runs across the page, and below it, in two parallel columns, come the versions in Quechua and Aymara, the two great languages of the Andes.',
   'In this way the message of the Gospel reached each people in its own language. For many, it was the first time they heard the faith explained in their own words.',
   'One of the surviving copies is in the historic library of the University of Salamanca, the very university where Toribio had taught law.',
   'The John Carter Brown Library has a free page on the book, and the Primeros Libros de las Américas project gives access to a digital copy.']}}}

if __name__ == '__main__':
    build(D)
