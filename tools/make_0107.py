import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 7 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-07'}
EW = {'label': 'EWTN · San Raimundo de Peñafort', 'url': 'https://www.ewtn.com/es/catolicismo/santos/raimundo-de-penafort-15066'}
VN = {'label': 'Vatican News · San Raimundo de Peñafort, sacerdote dominico, cofundador de los Mercedarios', 'url': 'https://www.vaticannews.va/es/santos/01/07/s--raimondo-de-penafort--sacerdote-dominico--confundador-de-los-.html'}
CE = {'label': 'Catholic Encyclopedia · St. Raymond of Peñafort (New Advent)', 'url': 'https://www.newadvent.org/advent/cathen/12671c.htm'}
SCG = {'label': 'Thomas Aquinas · Of God and His Creatures, Summa contra Gentiles abridged, tr. 1905 (University of Notre Dame)', 'url': 'https://www3.nd.edu/~maritain/jmc/etext/gc0.htm'}

AM = ('San Raimundo de Peñafort, / tú fuiste un sabio de la ley / y un hombre de oración. // '
      'Ayudaste a fundar una orden / para rescatar a los cautivos / y pasaste muchas horas escuchando confesiones. // '
      'Ruega por los que hoy están presos / por una deuda, / por un vicio / o por una culpa que no se atreven a contar. / Que encuentren la libertad de los hijos de Dios. // '
      'Bendice a los abogados y a los jueces, / para que busquen la justicia / con misericordia. // '
      'Bendice a los sacerdotes que confiesan: / que reciban a cada uno / como el padre recibe al hijo que vuelve. // '
      'Y a nosotros danos un corazón humilde / para pedir perdón / y para perdonar. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Raimundo vivió casi cien años. / Fue maestro, / consejero del papa / y superior de su orden, / y renunció a los cargos / para volver a la oración y a la confesión. // '
      'Antes de dormir, / repasa tu día con Dios: / da gracias por lo bueno / y pide perdón por lo que no estuvo bien. // '
      'Mañana Dios te da otra oportunidad. // '
      'San Raimundo, / ruega por los que están presos / y por todos nosotros. // Amén.')
PR_EN = ('Saint Raymond of Peñafort, you were a scholar of the law and a man of prayer. You helped found an order to ransom captives and spent many hours hearing confessions. '
         'Pray for those who are imprisoned today by a debt, by a vice or by a guilt they dare not tell. May they find the freedom of the children of God. Bless lawyers and judges, '
         'that they may seek justice with mercy. Bless priests who hear confessions: may they receive each person as the father receives the son who returns. And give us a humble heart to ask forgiveness and to forgive. Amen.')

D = {'date': '2027-01-07', 'slug': 'san-raimundo-de-penafort', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Raimundo de Peñafort', 'title': 'Presbítero dominico, maestro del derecho', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria libre de San Raimundo de Peñafort, presbítero · tiempo de Navidad',
  'virtue': 'La justicia con misericordia',
  'gesture': 'Hoy perdona de corazón una deuda o una ofensa pequeña, sin pedir nada a cambio.',
  'life': ['Raimundo nació hacia 1175 en Peñafort, cerca de Barcelona. Muy joven enseñaba en Barcelona, y luego estudió y enseñó derecho en la Universidad de Bolonia, en Italia, la más famosa de su tiempo para esa ciencia.',
           'En 1222, ya de vuelta en Barcelona, entró en la Orden de Predicadores, los dominicos, poco después de la partida de Santo Domingo. Con San Pedro Nolasco ayudó a fundar la Orden de la Merced, dedicada a rescatar a los cristianos cautivos.',
           'El papa Gregorio IX lo llamó a Roma como confesor y le pidió reunir en una sola colección las leyes de la Iglesia: así nacieron las Decretales. También escribió una obra para ayudar a los confesores a resolver casos difíciles de conciencia.',
           'En 1238 fue elegido maestro general de los dominicos y renunció dos años después. Según la tradición, animó a Santo Tomás de Aquino a escribir la Suma contra los gentiles. Partió en Barcelona el 6 de enero de 1275, con casi cien años. Fue canonizado en 1601.'],
  'facts': ['Ayudó a fundar la Orden de la Merced con San Pedro Nolasco, para rescatar a los cautivos.', 'Por encargo del papa Gregorio IX reunió las Decretales, una gran colección de leyes de la Iglesia.', 'Fue maestro general de los dominicos desde 1238 y renunció dos años después; partió en 1275, con casi cien años.'],
  'book': {'title': 'Suma contra los gentiles', 'author': 'Santo Tomás de Aquino, hacia 1260', 'quote': '', 'cite': '', 'note': 'La obra que, según la Enciclopedia Católica, Santo Tomás escribió a pedido de San Raimundo, para explicar la fe con razones a quienes no la compartían.'},
  'sources': [EW, VN, CE],
  'nameNote': '«Raimundo» viene del germánico ragin, «consejo», y mund, «protección».'},
 'en': {'name': 'Saint Raymond of Peñafort', 'title': 'Dominican priest, master of law', 'prayer': PR_EN,
  'liturgy': 'Optional memorial of Saint Raymond of Peñafort, priest · Christmas season',
  'virtue': 'Justice with mercy',
  'gesture': 'Today forgive from the heart a small debt or offense, asking nothing in return.',
  'life': ['Raymond was born around 1175 in Peñafort, near Barcelona. Very young he was teaching in Barcelona, and then he studied and taught law at the University of Bologna in Italy, the most famous in his time for that field.',
           'In 1222, back in Barcelona, he entered the Order of Preachers, the Dominicans, shortly after Saint Dominic’s passing. With Saint Peter Nolasco he helped found the Order of Mercy, devoted to ransoming Christian captives.',
           'Pope Gregory IX called him to Rome as his confessor and asked him to gather the laws of the Church into a single collection: so the Decretals were born. He also wrote a work to help confessors resolve difficult cases of conscience.',
           'In 1238 he was elected master general of the Dominicans and resigned two years later. According to tradition, he encouraged Saint Thomas Aquinas to write the Summa contra Gentiles. He went home to God in Barcelona on January 6, 1275, almost a hundred years old. He was canonized in 1601.'],
  'facts': ['He helped found the Order of Mercy with Saint Peter Nolasco, to ransom captives.', 'At the request of Pope Gregory IX he compiled the Decretals, a great collection of Church law.', 'He was master general of the Dominicans from 1238 and resigned two years later; he died in 1275, almost a hundred.'],
  'book': {'title': 'Summa contra Gentiles', 'author': 'Saint Thomas Aquinas, around 1260', 'quote': '', 'cite': '', 'note': 'The work which, according to the Catholic Encyclopedia, Saint Thomas wrote at Saint Raymond’s request, to explain the faith with reasons to those who did not share it.'},
  'sources': [CE, EW],
  'nameNote': '“Raymond” comes from the Germanic ragin, “counsel,” and mund, “protection.”'},
 'short': {
  'it': ('San Raimondo di Peñafort', 'Sacerdote domenicano, maestro del diritto', 'Oggi perdona di cuore un piccolo debito o un’offesa.', 'San Raimondo, prega per chi è prigioniero e donaci un cuore umile per chiedere perdono e perdonare. Amen.', 'Con San Pietro Nolasco fondò l’Ordine della Mercede per riscattare i prigionieri.', 'La giustizia con misericordia'),
  'pt': ('São Raimundo de Penaforte', 'Sacerdote dominicano, mestre do direito', 'Hoje perdoa de coração uma pequena dívida ou ofensa.', 'São Raimundo, roga pelos presos e dá-nos um coração humilde para pedir perdão e perdoar. Amém.', 'Com São Pedro Nolasco fundou a Ordem das Mercês para resgatar cativos.', 'A justiça com misericórdia'),
  'fr': ('Saint Raymond de Peñafort', 'Prêtre dominicain, maître du droit', 'Aujourd’hui, pardonne de bon cœur une petite dette ou offense.', 'Saint Raymond, prie pour les prisonniers et donne-nous un cœur humble pour demander pardon et pardonner. Amen.', 'Avec saint Pierre Nolasque, il fonda l’ordre de la Merci pour racheter les captifs.', 'La justice avec miséricorde'),
  'de': ('Heiliger Raimund von Peñafort', 'Dominikanerpriester, Meister des Rechts', 'Vergib heute von Herzen eine kleine Schuld oder Kränkung.', 'Heiliger Raimund, bitte für die Gefangenen und schenk uns ein demütiges Herz, um Vergebung zu bitten und zu vergeben. Amen.', 'Mit dem heiligen Petrus Nolascus gründete er den Mercedarierorden zum Freikauf von Gefangenen.', 'Gerechtigkeit mit Barmherzigkeit'),
  'la': ('Sanctus Raimundus de Penyafort', 'Sacerdos Ordinis Praedicatorum', 'Hodie parvum debitum ex corde dimitte.', 'Sancte Raimunde, ora pro captivis. Amen.', 'Cum S. Petro Nolasco Ordinem de Mercede condidit.', 'Iustitia cum misericordia')},
 'bookShort': ('Summa contra Gentiles', 'S. Thomas Aquinas'),
 'names': {'la': 'Raimundus', 'es': 'Raimundo', 'it': 'Raimondo', 'pt': 'Raimundo', 'fr': 'Raymond', 'en': 'Raymond', 'de': 'Raimund', 'pl': 'Rajmund', 'tl': 'Raymundo', 'sw': 'Raimundo'},
 'feast': k('7 de enero', 'January 7', '7 gennaio', '7 de janeiro', '7 janvier', '7. Januar', 'Die VII Ianuarii'),
 'places': [
  {'lat': 44.4949, 'lon': 11.3426, 'year': '1210', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Bolonia', 'Estudia y enseña derecho en la universidad.'), ('en', 'Bologna', 'Studies and teaches law at the university.'), ('it', 'Bologna', 'Studia e insegna diritto.'), ('pt', 'Bolonha', 'Estuda e ensina direito.'), ('fr', 'Bologne', 'Il étudie et enseigne le droit.'), ('de', 'Bologna', 'Studiert und lehrt Recht.'), ('la', 'Bononia', 'Ius studet et docet.')]}},
  {'lat': 41.9028, 'lon': 12.4964, 'year': '1230', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Confesor del papa; reúne las Decretales.'), ('en', 'Rome', 'Confessor to the pope; compiles the Decretals.'), ('it', 'Roma', 'Confessore del papa.'), ('pt', 'Roma', 'Confessor do papa.'), ('fr', 'Rome', 'Confesseur du pape.'), ('de', 'Rom', 'Beichtvater des Papstes.'), ('la', 'Roma', 'Confessarius papae.')]}},
  {'lat': 41.3874, 'lon': 2.1686, 'year': '1275', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Barcelona', 'Entra con los dominicos, funda la Merced y parte en 1275.'), ('en', 'Barcelona', 'Joins the Dominicans, founds the Order of Mercy and goes home to God in 1275.'), ('it', 'Barcellona', 'Domenicano; fonda la Mercede.'), ('pt', 'Barcelona', 'Dominicano; funda as Mercês.'), ('fr', 'Barcelone', 'Dominicain; fonde la Merci.'), ('de', 'Barcelona', 'Dominikaner; gründet die Mercedarier.'), ('la', 'Barcino', 'Ordinem de Mercede condit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Raimundo de Peñafort', 'lead': 'La antífona de los dominicos a su fundador, un canto de peregrinos de la Cataluña medieval y una canción de Navidad catalana, en este tiempo de Navidad.'},
                'en': {'title': 'Music for Saint Raymond of Peñafort', 'lead': 'The Dominicans’ antiphon to their founder, a pilgrims’ song from medieval Catalonia and a Catalan Christmas song, in this Christmas season.'}},
 'hymns': [
  {'title': 'O lumen Ecclesiae', 'lang': 'la', 'sub': k('Antífona dominicana a Santo Domingo', 'Dominican antiphon to Saint Dominic', 'Antifona domenicana a San Domenico', 'Antífona dominicana a São Domingos', 'Antienne dominicaine à saint Dominique', 'Dominikanische Antiphon zum hl. Dominikus', 'Antiphona de S. Dominico'),
   'note': k('«Oh luz de la Iglesia, doctor de la verdad»: los dominicos la cantan a su fundador desde el siglo XIII, la orden que Raimundo gobernó.', '“O light of the Church, teacher of truth”: Dominicans have sung it to their founder since the 13th century, the order Raymond governed.', '', '', '', '', ''),
   'latin': ['O lumen Ecclesiae,\ndoctor veritatis,\nrosa patientiae,\nebur castitatis,\naquam sapientiae\npropinasti gratis:\npraedicator gratiae,\nnos iunge beatis.'],
   'tr': k(['Oh luz de la Iglesia,\ndoctor de la verdad,\nrosa de la paciencia,\nmarfil de la castidad,\nel agua de la sabiduría\nofreciste gratis:\npredicador de la gracia,\núnenos a los bienaventurados.'], ['O light of the Church,\nteacher of truth,\nrose of patience,\nivory of chastity,\nthe water of wisdom\nyou poured out freely:\npreacher of grace,\njoin us to the blessed.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Godzdogz, frailes dominicos', 'chant', 'https://www.youtube.com/watch?v=Ic2SFS1LbrM')]},
  {'title': 'O Virgo splendens', 'lang': 'la', 'sub': k('Llibre Vermell de Montserrat, siglo XIV', 'Llibre Vermell de Montserrat, 14th century', 'Llibre Vermell de Montserrat, XIV secolo', 'Llibre Vermell de Montserrat, século XIV', 'Llibre Vermell de Montserrat, XIVᵉ siècle', 'Llibre Vermell de Montserrat, 14. Jh.', 'Liber Ruber Montisserrati'),
   'note': k('Un canto a la Virgen de los peregrinos que subían a Montserrat, en la Cataluña de Raimundo, recogido en el «Libro rojo» del monasterio.', 'A song to the Virgin by pilgrims climbing to Montserrat, in Raymond’s Catalonia, preserved in the monastery’s “Red Book.”', '', '', '', '', ''),
   'listen': [listen('Jordi Savall, Hespèrion XXI', 'polyphony', 'https://www.youtube.com/watch?v=s1nbCOE4Z_8')]},
  {'title': 'El cant dels ocells', 'lang': 'ca', 'sub': k('Canción de Navidad catalana', 'Catalan Christmas song', 'Canto natalizio catalano', 'Canção de Natal catalã', 'Noël catalan', 'Katalanisches Weihnachtslied', 'Cantio Catalana'),
   'note': k('«El canto de los pájaros»: los pájaros celebran al Niño que nace en Belén. Aquí, por el Orfeó Català de Barcelona.', '“The song of the birds”: the birds celebrate the Child born in Bethlehem. Here, by the Orfeó Català of Barcelona.', '', '', '', '', ''),
   'listen': [listen('Orfeó Català', 'choir', 'https://www.youtube.com/watch?v=0KKQSrDzy2s')]}],
 'playlistLabel': k('San Raimundo: escucha las tres piezas seguidas', 'Saint Raymond: play all three pieces', 'San Raimondo: ascolta tutti i brani', 'São Raimundo: ouve todas as peças', 'Saint Raymond : écoute les trois pièces', 'Heiliger Raimund: alle Stücke anhören', 'S. Raimundus: omnia audi'),
 'bookDeep': {'links': [SCG | {'lang': 'en'}, CE | {'lang': 'en'}, EW | {'lang': 'es'}],
  'es': {'title': 'Suma contra los gentiles, de Santo Tomás de Aquino', 'paras': [
   'La Suma contra los gentiles es una de las grandes obras de Santo Tomás de Aquino, escrita hacia los años 1259 a 1265. La Enciclopedia Católica recoge que Santo Tomás la compuso a pedido de San Raimundo de Peñafort.',
   'Raimundo se preocupaba por los misioneros que debían hablar de la fe con musulmanes y judíos en España y en el norte de África. Para eso fundó escuelas de lenguas orientales. Necesitaban un libro que explicara la fe con razones, no solo con citas que el otro no aceptaba.',
   'La idea central es que la razón humana puede llegar por sí misma a muchas verdades sobre Dios, y que la fe no contradice la razón, sino que la supera y la completa.',
   'Está hecha en cuatro libros: los tres primeros tratan de lo que la razón puede conocer de Dios, de la creación y del destino del ser humano; el cuarto, de lo que solo conocemos por la revelación, como la Trinidad, la Encarnación y los sacramentos.',
   'Siguen sirviendo dos ideas: que se puede dialogar con quien no cree buscando juntos la verdad, con respeto; y que pensar bien es también una forma de amar a Dios.',
   'Para un cuarto de hora, lee los primeros capítulos del libro primero, donde Santo Tomás explica qué es la sabiduría. Hay una traducción inglesa abreviada de 1905, gratis en la Universidad de Notre Dame.']},
  'en': {'title': 'Summa contra Gentiles, by Saint Thomas Aquinas', 'paras': [
   'The Summa contra Gentiles is one of Saint Thomas Aquinas’s great works, written around 1259 to 1265. The Catholic Encyclopedia records that Saint Thomas wrote it at the request of Saint Raymond of Peñafort.',
   'Raymond cared for the missionaries who had to speak of the faith with Muslims and Jews in Spain and North Africa. For them he founded schools of Oriental languages. They needed a book that explained the faith with reasons, not only with quotations the other side did not accept.',
   'The central idea is that human reason can reach many truths about God by itself, and that faith does not contradict reason but goes beyond it and completes it.',
   'It has four books: the first three deal with what reason can know of God, of creation and of human destiny; the fourth with what we know only through revelation, such as the Trinity, the Incarnation and the sacraments.',
   'Two ideas still help: that one can talk with an unbeliever by seeking the truth together, with respect; and that thinking well is also a way of loving God.',
   'For a quarter of an hour, read the first chapters of book one, where Saint Thomas explains what wisdom is. An abridged English translation from 1905 is free at the University of Notre Dame.']}}}

if __name__ == '__main__':
    build(D)
