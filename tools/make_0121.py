import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 21 de enero de 2027: Santa Inés, virgen y mártir', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-21'}
CE = {'label': 'Catholic Encyclopedia · St. Agnes of Rome (New Advent)', 'url': 'https://www.newadvent.org/cathen/01214a.htm'}
AMB = {'label': 'San Ambrosio · Sobre las vírgenes, libro I (New Advent, en inglés)', 'url': 'https://www.newadvent.org/fathers/34071.htm'}
AMBEN = {'label': 'Ambrose · Concerning Virgins, Book I (New Advent)', 'url': 'https://www.newadvent.org/fathers/34071.htm'}

AM = ('Santa Inés, / eras casi una niña, / de doce o trece años, / y ya amabas a Jesús / con todo el corazón. // '
      'Cuando quisieron obligarte a dejarlo, / no tuviste miedo. / San Ambrosio cuenta / que fuiste más valiente / que muchos hombres grandes. // '
      'Por eso hoy en Roma / se bendicen dos corderitos, / y con su lana se tejen / los palios de los arzobispos. // '
      'Te pedimos por las niñas y los jóvenes / de Bucaramanga y del mundo. / Que nadie les haga daño, / que crezcan cuidados y queridos, / y que descubran lo mucho que Dios los ama. // '
      'Danos tu pureza de corazón / y tu valentía, / para decirle sí a Jesús / aunque cueste, / y para defender a los pequeños / cuando alguien los quiera lastimar. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Inés no tenía poder ni años, / pero tenía a Jesús, / y eso le bastó. // '
      'Esta noche pon en las manos de Dios / a los niños de tu familia / y a los que no tienen quién los cuide. / Pide también por los que hoy sufren / por ser fieles. // '
      'Y si algo te da miedo, / dilo en voz baja: / Jesús, / en ti confío. // '
      'Santa Inés, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Agnes, you were almost a child, twelve or thirteen years old, and you already loved Jesus with all your heart. When they tried to force you to leave him, you were not afraid. Saint Ambrose says you were braver than many grown men. '
         'That is why today in Rome two little lambs are blessed, and from their wool the pallia of archbishops are woven. We pray for the girls and young people of Bucaramanga and of the world. May no one harm them, may they grow up cared for and loved, and may they discover how much God loves them. '
         'Give us your purity of heart and your courage, to say yes to Jesus even when it costs. Amen.')

D = {'date': '2027-01-21', 'slug': 'santa-ines', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Inés', 'title': 'Virgen y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de Santa Inés, virgen y mártir · jueves de la II semana del tiempo ordinario · Heb 7,25–8,6; Sal 40; Mc 3,7-12',
  'virtue': 'La valentía de los pequeños',
  'gesture': 'Hoy reza un Avemaría por una niña o un joven que conozcas, y hazle saber que lo quieres.',
  'life': ['Inés fue una joven cristiana de Roma, venerada como mártir por lo menos desde el siglo cuarto. Su fiesta se celebra el 21 de enero, y su nombre está en el Canon Romano de la misa.',
           'San Ambrosio dice que tenía doce años cuando dio la vida por Cristo, y San Agustín dice que trece. Ambrosio, en su libro Sobre las vírgenes, la pone como ejemplo: tan pequeña que apenas cabía en ella una herida, y sin embargo firme ante el juez.',
           'Ambrosio habla de la espada; el papa San Dámaso, en una inscripción que hizo poner sobre su tumba, habla del fuego. Relatos posteriores añaden más detalles. La fecha exacta no se conoce: pudo ser en una de las persecuciones del siglo tercero o al comienzo del cuarto.',
           'Fue sepultada en la vía Nomentana, en Roma. Allí se construyó una basílica en tiempos de Constantino, con la ayuda de su hija Constantina. Se la representa con un cordero, y cada 21 de enero se bendicen dos corderos cuya lana sirve para tejer los palios de los arzobispos.'],
  'facts': ['San Ambrosio dice que tenía doce años; San Agustín, trece.', 'Su nombre está en el Canon Romano, la primera plegaria eucarística de la misa.', 'Cada 21 de enero se bendicen dos corderos; con su lana se tejen los palios de los arzobispos.'],
  'book': {'title': 'Sobre las vírgenes', 'author': 'San Ambrosio de Milán, año 377', 'quote': '', 'cite': '', 'note': 'El obispo de Milán escribe a su hermana Marcelina y empieza por contar la historia de Inés.'},
  'sources': [CE, AMB, EV],
  'nameNote': '«Inés» viene del griego hagné, «pura». En latín, Agnes suena como agnus, «cordero», y por eso se la pinta con un cordero.'},
 'en': {'name': 'Saint Agnes', 'title': 'Virgin and martyr', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saint Agnes, virgin and martyr · Thursday of the Second Week in Ordinary Time · Heb 7:25–8:6; Ps 40; Mk 3:7-12',
  'virtue': 'The courage of the little ones',
  'gesture': 'Today pray a Hail Mary for a girl or young person you know, and let them know you care.',
  'life': ['Agnes was a young Christian of Rome, venerated as a martyr since at least the fourth century. Her feast is January 21, and her name is in the Roman Canon of the Mass.',
           'Saint Ambrose says she was twelve when she died, and Saint Augustine says thirteen. Ambrose, in his book Concerning Virgins, holds her up as an example: so small there was hardly room in her for a wound, and yet firm before the judge.',
           'Ambrose speaks of death by the sword; Pope Saint Damasus, in an inscription he placed over her tomb, speaks of fire. Later accounts add more details. The exact date is not known: it may have been in one of the persecutions of the third century or early in the fourth.',
           'She was buried on the Via Nomentana in Rome. A basilica was built there in Constantine’s time, with help from his daughter Constantina. She is shown with a lamb, and every January 21 two lambs are blessed whose wool is used to weave the pallia of archbishops.'],
  'facts': ['Saint Ambrose says she was twelve; Saint Augustine, thirteen.', 'Her name is in the Roman Canon, the first Eucharistic Prayer of the Mass.', 'Every January 21 two lambs are blessed; their wool is woven into the pallia of archbishops.'],
  'book': {'title': 'Concerning Virgins', 'author': 'Saint Ambrose of Milan, 377', 'quote': '', 'cite': '', 'note': 'The bishop of Milan writes to his sister Marcellina and begins by telling the story of Agnes.'},
  'sources': [CE, AMBEN],
  'nameNote': '“Agnes” comes from the Greek hagne, “pure.” In Latin, Agnes sounds like agnus, “lamb,” which is why she is painted with a lamb.'},
 'short': {
  'it': ('Sant’Agnese', 'Vergine e martire', 'Oggi prega un’Ave Maria per una ragazza o un giovane che conosci.', 'Sant’Agnese, donaci il tuo coraggio. Amen.', 'Giovane martire di Roma, sepolta sulla via Nomentana; il suo nome è nel Canone Romano.', 'Il coraggio dei piccoli'),
  'pt': ('Santa Inês', 'Virgem e mártir', 'Hoje reza uma Ave-Maria por uma menina ou um jovem que conheças.', 'Santa Inês, dá-nos a tua coragem. Amém.', 'Jovem mártir de Roma, sepultada na via Nomentana; o seu nome está no Cânone Romano.', 'A coragem dos pequenos'),
  'fr': ('Sainte Agnès', 'Vierge et martyre', 'Aujourd’hui, prie un Je vous salue Marie pour une jeune fille ou un jeune que tu connais.', 'Sainte Agnès, donne-nous ton courage. Amen.', 'Jeune martyre de Rome, ensevelie sur la via Nomentana ; son nom est au Canon romain.', 'Le courage des petits'),
  'de': ('Heilige Agnes', 'Jungfrau und Märtyrin', 'Bete heute ein Ave Maria für ein Mädchen oder einen jungen Menschen, den du kennst.', 'Heilige Agnes, schenke uns deinen Mut. Amen.', 'Junge Märtyrin Roms, an der Via Nomentana begraben; ihr Name steht im Römischen Kanon.', 'Der Mut der Kleinen'),
  'la': ('Sancta Agnes', 'Virgo et martyr', 'Hodie Ave Maria pro puella aut iuvene ora.', 'Sancta Agnes, da nobis fortitudinem tuam. Amen.', 'Martyr Romana, in via Nomentana sepulta.', 'Fortitudo parvulorum')},
 'bookShort': ('De virginibus', 'Sanctus Ambrosius'),
 'names': {'la': 'Agnes', 'es': 'Inés', 'it': 'Agnese', 'pt': 'Inês', 'fr': 'Agnès', 'en': 'Agnes', 'de': 'Agnes', 'pl': 'Agnieszka', 'tl': 'Agnes', 'sw': 'Agnesi'},
 'feast': k('21 de enero', 'January 21', '21 gennaio', '21 de janeiro', '21 janvier', '21. Januar', 'Die XXI Ianuarii'),
 'places': [
  {'lat': 41.8988, 'lon': 12.4730, 'year': 'c. 304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sant’Agnese in Agone, plaza Navona, Roma', 'La tradición sitúa aquí su martirio.'), ('en', 'Sant’Agnese in Agone, Piazza Navona, Rome', 'Tradition places her martyrdom here.'), ('it', 'Sant’Agnese in Agone, Piazza Navona', 'Luogo tradizionale del martirio.'), ('pt', 'Sant’Agnese in Agone, Roma', 'Lugar tradicional do martírio.'), ('fr', 'Sainte-Agnès-en-Agone, Rome', 'Lieu traditionnel du martyre.'), ('de', 'Sant’Agnese in Agone, Rom', 'Traditioneller Ort des Martyriums.'), ('la', 'S. Agnes in Agone', 'Locus martyrii traditus.')]}},
  {'lat': 41.9228, 'lon': 12.5185, 'year': 'c. 340', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sant’Agnese fuori le mura, vía Nomentana, Roma', 'Su tumba y la basílica; allí se bendicen los corderos.'), ('en', 'Sant’Agnese fuori le mura, Via Nomentana, Rome', 'Her tomb and basilica; the lambs are blessed there.'), ('it', 'Sant’Agnese fuori le mura, Roma', 'La sua tomba e la basilica.'), ('pt', 'Sant’Agnese fuori le mura, Roma', 'O seu túmulo e a basílica.'), ('fr', 'Sainte-Agnès-hors-les-Murs, Rome', 'Sa tombe et la basilique.'), ('de', 'Sant’Agnese fuori le mura, Rom', 'Ihr Grab und die Basilika.'), ('la', 'Basilica S. Agnetis, via Nomentana', 'Sepulcrum et basilica.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Inés', 'lead': 'El himno que San Ambrosio le dedicó, en el canto antiguo de Milán y en gregoriano, y la antífona de las vírgenes que Palestrina puso en música.'},
                'en': {'title': 'Music for Saint Agnes', 'lead': 'The hymn Saint Ambrose dedicated to her, in the old chant of Milan and in Gregorian, and the antiphon of virgins that Palestrina set to music.'}},
 'hymns': [
  {'title': 'Agnes beatae virginis', 'lang': 'la', 'sub': k('Himno atribuido a San Ambrosio', 'Hymn attributed to Saint Ambrose', 'Inno attribuito a sant’Ambrogio', 'Hino atribuído a santo Ambrósio', 'Hymne attribuée à saint Ambroise', 'Hymnus, dem hl. Ambrosius zugeschrieben', 'Hymnus S. Ambrosio tributus'),
   'note': k('«Es el día natalicio de Inés, la virgen bienaventurada»: así llamaban los primeros cristianos al día en que un mártir nacía para el cielo.', '“It is the birthday of Agnes, the blessed virgin”: so the first Christians called the day a martyr was born into heaven.', '', '', '', '', ''),
   'latin': ['Agnes beatae virginis\nnatalis est, quo spiritum\ncaelo refudit debitum,\npio sacrata sanguine.'],
   'tr': k(['Es el natalicio de Inés, la virgen bienaventurada,\nen que devolvió al cielo el espíritu que le debía,\nconsagrada por su sangre fiel.'], ['It is the birthday of Agnes, the blessed virgin,\nwhen she gave back to heaven the spirit she owed,\nhallowed by her faithful blood.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Cappella Musicale del Duomo di Milano', 'chant', 'https://www.youtube.com/watch?v=aVOK4yNOYK8'), listen('Giovanni Vianini', 'chant', 'https://www.youtube.com/watch?v=QunEjAlu6iA')]},
  {'title': 'Veni sponsa Christi · antífona', 'lang': 'la', 'sub': k('Antífona gregoriana del común de vírgenes', 'Gregorian antiphon for virgins', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona Gregoriana'),
   'note': k('«Ven, esposa de Cristo, recibe la corona que el Señor te ha preparado para siempre.»', '“Come, bride of Christ, receive the crown the Lord has prepared for you forever.”', '', '', '', '', ''),
   'latin': ['Veni, sponsa Christi,\naccipe coronam,\nquam tibi Dominus praeparavit in aeternum.'],
   'tr': k(['Ven, esposa de Cristo,\nrecibe la corona\nque el Señor te ha preparado para siempre.'], ['Come, bride of Christ,\nreceive the crown\nthe Lord has prepared for you forever.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Bogna Białecka', 'chant', 'https://www.youtube.com/watch?v=SjZZRcoXcUU')]},
  {'title': 'Veni sponsa Christi · Palestrina', 'lang': 'la', 'sub': k('Motete a cuatro voces', 'Motet for four voices', 'Mottetto a quattro voci', 'Moteto a quatro vozes', 'Motet à quatre voix', 'Motette zu vier Stimmen', 'Motettum quattuor vocum'),
   'note': k('La misma antífona en la polifonía de Palestrina, cantada por The Sixteen.', 'The same antiphon in Palestrina’s polyphony, sung by The Sixteen.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=Gxp61-ugquc')]}],
 'playlistLabel': k('Santa Inés: escucha las piezas seguidas', 'Saint Agnes: play all the pieces', 'Sant’Agnese: ascolta tutti i brani', 'Santa Inês: ouve todas as peças', 'Sainte Agnès : écoute toutes les pièces', 'Heilige Agnes: alle Stücke anhören', 'S. Agnes: omnia audi'),
 'bookDeep': {'links': [AMBEN | {'lang': 'en'}, CE | {'lang': 'en'}],
  'es': {'title': 'Sobre las vírgenes', 'paras': [
   'San Ambrosio fue obispo de Milán desde el año 374. Hacia el 377 escribió este libro en tres partes, dirigido a su hermana mayor, Marcelina, que había consagrado su vida a Dios en Roma.',
   'El libro nace de sus sermones. Ambrosio quiere animar a las jóvenes que se consagran a Cristo y explicar a todos el valor de esa vida.',
   'Empieza el primer libro con Inés, porque, dice, era el día de su fiesta. La presenta como una niña de doce años que dio un testimonio que los mayores no se atrevían a dar.',
   'Ambrosio escribe con imágenes vivas: la niña que no tiembla ante el verdugo, que no cede a las amenazas ni a las promesas, y que ofrece el cuello con calma. Su conclusión es que en una sola víctima hubo un doble martirio: el de la pureza y el de la fe.',
   'Después el libro habla de la virginidad consagrada, de María como modelo y de la vida de oración y sencillez. Ambrosio insiste en que esta vida no desprecia el matrimonio, sino que muestra otro modo de amar a Cristo.',
   'Este texto, junto con el himno que se le atribuye, hizo que Inés fuera una de las santas más queridas de la Iglesia antigua. Parte de este libro se lee en la Liturgia de las Horas en su fiesta.',
   'La traducción inglesa se lee gratis en New Advent. Para un cuarto de hora, lee los capítulos segundo y tercero del primer libro, sobre Inés.']},
  'en': {'title': 'Concerning Virgins', 'paras': [
   'Saint Ambrose was bishop of Milan from 374. Around 377 he wrote this book in three parts, addressed to his older sister Marcellina, who had consecrated her life to God in Rome.',
   'The book grew out of his sermons. Ambrose wants to encourage young women consecrating themselves to Christ and to explain the value of that life to everyone.',
   'He begins the first book with Agnes, because, he says, it was her feast day. He presents her as a girl of twelve who gave a witness grown-ups did not dare to give.',
   'Ambrose writes with vivid images: the girl who does not tremble before the executioner, who yields neither to threats nor to promises, and who calmly offers her neck. His conclusion is that in one victim there was a twofold martyrdom: of purity and of faith.',
   'Then the book speaks of consecrated virginity, of Mary as model, and of a life of prayer and simplicity. Ambrose insists that this life does not despise marriage, but shows another way of loving Christ.',
   'This text, with the hymn attributed to him, made Agnes one of the best-loved saints of the early Church. Part of this book is read in the Liturgy of the Hours on her feast.',
   'The English translation is free to read at New Advent. For a quarter of an hour, read chapters two and three of the first book, on Agnes.']}}}

if __name__ == '__main__':
    build(D)
