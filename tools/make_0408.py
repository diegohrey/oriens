import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 8 de abril de 2027: jueves de la II semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-08'}
VN = {'label': 'Vatican News · Santos del 8 de abril: San Dionisio, obispo de Corinto', 'url': 'https://www.vaticannews.va/es/santos/04/08.html'}
EU = {'label': 'Eusebio de Cesarea · Historia eclesiástica, libro IV (mercaba.es, PDF)', 'url': 'https://www.mercaba.es/teologia/historia_eclesiastica_IV_de_eusebio.pdf'}
EUEN = {'label': 'Eusebius of Caesarea · Church History, Book IV (New Advent)', 'url': 'https://www.newadvent.org/fathers/250104.htm'}

AM = ('Señor Jesús, / el que viene de lo alto / está por encima de todos. / El que Dios envió / habla las palabras de Dios, / porque Dios da el Espíritu sin medida. / El Padre ama al Hijo / y todo lo ha puesto en su mano. / Quien cree en el Hijo / tiene vida eterna. // '
      'Hoy Pedro y los apóstoles, ante el Sanedrín, / dicen con valentía: / hay que obedecer a Dios antes que a los hombres. / El Dios de nuestros padres resucitó a Jesús, / y nosotros somos testigos de esto, / nosotros y el Espíritu Santo. // '
      'Señor, / danos esa valentía, / para decir la verdad con amor / y para obedecerte en todo, / aunque nos cueste, / como les costó a ellos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / gustad y ved qué bueno es el Señor, / dichoso el que se acoge a él. // '
      'Hoy recordamos a San Dionisio, obispo de Corinto, / que escribía cartas a muchas iglesias / para animarlas en la fe / y para pedirles paz y unidad. // '
      'Esta noche, / antes de dormir, / piensa en alguien que necesita una palabra de ánimo, / y mañana escríbele unas líneas, / como hacía San Dionisio. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, the one who comes from above is above all. The one whom God sent speaks the words of God, for God gives the Spirit without measure. The Father loves the Son and has given everything into his hand. Whoever believes in the Son has eternal life. '
         'Today Peter and the apostles, before the Sanhedrin, say boldly: we must obey God rather than men. The God of our fathers raised Jesus, and we are witnesses of these things, we and the Holy Spirit. Lord, give us that courage, to speak the truth with love and to obey you in all things, even when it costs us, as it cost them. Amen.')

D = {'date': '2027-04-08', 'slug': 'san-dionisio-de-corinto', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Dionisio de Corinto', 'title': 'El obispo que escribía cartas', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la II semana de Pascua · Hch 5,27-33; Sal 33; Jn 3,31-36',
  'virtue': 'Animar en la fe',
  'gesture': 'Hoy escribe un mensaje de ánimo a alguien que lo necesita.',
  'life': ['Dionisio fue obispo de Corinto, en Grecia, en el siglo II, hacia el año 170. Conocía muy bien la Palabra de Dios y era un gran predicador.',
           'Lo recordamos sobre todo por sus cartas. Escribió a varias iglesias: a la de Esparta, a la de Atenas, a la de Nicomedia, a las de Creta y a la de Roma, para animarlas en la fe, pedirles paz y unidad y prevenirlas contra los errores de su tiempo.',
           'En su carta a la Iglesia de Roma, a su obispo San Sotero, alabó la costumbre de los cristianos romanos de enviar ayuda a muchas iglesias y a los hermanos condenados a trabajar en las minas. Y contó que en Corinto se leía en domingo la carta que San Clemente de Roma les había escrito años antes.',
           'Sus cartas se perdieron, pero Eusebio de Cesarea copió fragmentos en su Historia eclesiástica, y gracias a él sabemos cómo vivían y se ayudaban las primeras comunidades cristianas.'],
  'facts': ['San Dionisio escribió cartas a las iglesias de Esparta, Atenas, Nicomedia, Creta y Roma.', 'Contó que en Corinto se leía en domingo la carta de San Clemente de Roma.', 'Eusebio de Cesarea conservó fragmentos de sus cartas.'],
  'book': {'title': 'Historia eclesiástica', 'author': 'Eusebio de Cesarea, siglo IV', 'quote': 'Hoy, pues, hemos celebrado el día santo del Señor y hemos leído vuestra carta.', 'cite': 'Historia eclesiástica, IV, 23, 11, citando a San Dionisio', 'note': 'La primera gran historia de la Iglesia, donde Eusebio conserva las cartas de San Dionisio.'},
  'sources': [EV, VN, EU],
  'nameNote': 'Dionisio viene del griego Dionýsios. Como tantos nombres antiguos, los cristianos lo hicieron suyo por los santos que lo llevaron.'},
 'en': {'name': 'Saint Dionysius of Corinth', 'title': 'The bishop who wrote letters', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Second Week of Easter · Acts 5:27-33; Ps 34; Jn 3:31-36',
  'virtue': 'Encouraging in faith',
  'gesture': 'Today write a message of encouragement to someone who needs it.',
  'life': ['Dionysius was bishop of Corinth, in Greece, in the second century, around the year 170. He knew the Word of God very well and was a great preacher.',
           'We remember him above all for his letters. He wrote to several churches: to Sparta, to Athens, to Nicomedia, to the churches of Crete and to Rome, to encourage them in faith, ask them for peace and unity and warn them against the errors of his time.',
           'In his letter to the Church of Rome, to its bishop Saint Soter, he praised the custom of the Roman Christians of sending help to many churches and to the brethren condemned to work in the mines. And he told how in Corinth they read on Sundays the letter Saint Clement of Rome had written them years before.',
           'His letters were lost, but Eusebius of Caesarea copied fragments into his Church History, and thanks to him we know how the first Christian communities lived and helped one another.'],
  'facts': ['Saint Dionysius wrote letters to the churches of Sparta, Athens, Nicomedia, Crete and Rome.', 'He told how in Corinth they read Saint Clement of Rome’s letter on Sundays.', 'Eusebius of Caesarea preserved fragments of his letters.'],
  'book': {'title': 'Church History', 'author': 'Eusebius of Caesarea, fourth century', 'quote': 'To-day we have passed the Lord’s holy day, in which we have read your epistle.', 'cite': 'Church History, IV, 23, quoting Saint Dionysius', 'note': 'The first great history of the Church, in which Eusebius preserves Saint Dionysius’s letters.'},
  'sources': [EUEN],
  'nameNote': 'Dionysius comes from the Greek Dionysios. Like many ancient names, Christians made it their own through the saints who bore it.'},
 'short': {
  'it': ('San Dionigi di Corinto', 'Il vescovo che scriveva lettere', 'Oggi scrivi un messaggio di incoraggiamento a chi ne ha bisogno.', 'Signore, dacci il coraggio di dire la verità con amore. Amen.', 'Scrisse lettere a molte chiese.', 'Incoraggiare nella fede'),
  'pt': ('São Dionísio de Corinto', 'O bispo que escrevia cartas', 'Hoje escreve uma mensagem de ânimo a quem precisa.', 'Senhor, dá-nos coragem para dizer a verdade com amor. Amém.', 'Escreveu cartas a muitas igrejas.', 'Animar na fé'),
  'fr': ('Saint Denys de Corinthe', 'L’évêque qui écrivait des lettres', 'Aujourd’hui, écris un message d’encouragement à quelqu’un qui en a besoin.', 'Seigneur, donne-nous le courage de dire la vérité avec amour. Amen.', 'Il écrivit à de nombreuses Églises.', 'Encourager dans la foi'),
  'de': ('Heiliger Dionysius von Korinth', 'Der Bischof, der Briefe schrieb', 'Schreib heute jemandem, der es braucht, ein ermutigendes Wort.', 'Herr, schenke uns den Mut, die Wahrheit in Liebe zu sagen. Amen.', 'Er schrieb Briefe an viele Kirchen.', 'Im Glauben ermutigen'),
  'la': ('Sanctus Dionysius Corinthius', 'Episcopus qui epistulas scribebat', 'Hodie alicui verbum consolationis scribe.', 'Domine, da nobis fortitudinem. Amen.', 'Multis ecclesiis scripsit.', 'In fide confirmare')},
 'bookShort': ('Historia ecclesiastica', 'Eusebius Caesariensis'),
 'names': {'la': 'Dionysius', 'es': 'Dionisio', 'it': 'Dionigi', 'pt': 'Dionísio', 'fr': 'Denys', 'en': 'Dionysius', 'de': 'Dionysius', 'pl': 'Dionizy', 'tl': 'Dionisio', 'sw': 'Dionisio'},
 'feast': k('8 de abril', 'April 8', '8 aprile', '8 de abril', '8 avril', '8. April', 'VI Idus Apriles'),
 'places': [
  {'lat': 37.9057, 'lon': 22.8778, 'year': '170', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Corinto, Grecia', 'Dionisio es obispo y escribe sus cartas.'), ('en', 'Corinth, Greece', 'Dionysius is bishop and writes his letters.'), ('it', 'Corinto, Grecia', 'Dionigi vescovo.'), ('pt', 'Corinto, Grécia', 'Dionísio, bispo.'), ('fr', 'Corinthe, Grèce', 'Denys, évêque.'), ('de', 'Korinth, Griechenland', 'Dionysius, Bischof.'), ('la', 'Corinthus', 'Dionysius episcopus.')]}},
  {'lat': 41.9022, 'lon': 12.4539, 'year': '170', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Escribe al papa San Sotero.'), ('en', 'Rome', 'He writes to Pope Saint Soter.'), ('it', 'Roma', 'Scrive a papa Sotero.'), ('pt', 'Roma', 'Escreve ao papa Sotero.'), ('fr', 'Rome', 'Il écrit au pape Soter.'), ('de', 'Rom', 'Brief an Papst Soter.'), ('la', 'Roma', 'Soteri scribit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Dionisio de Corinto', 'lead': '«O taste and see», «gustad y ved», el salmo de hoy en la música de Ralph Vaughan Williams; el mismo verso en el canto gregoriano de comunión «Gustate et videte», y el «Christos anesti», el canto pascual en griego, la lengua de la Iglesia de Corinto.'},
                'en': {'title': 'Music for Saint Dionysius of Corinth', 'lead': '“O taste and see,” today’s psalm set by Ralph Vaughan Williams; the same verse in the Gregorian communion chant “Gustate et videte”; and “Christos anesti,” the Easter hymn in Greek, the language of the Church of Corinth.'}},
 'hymns': [
  {'title': 'O taste and see · Vaughan Williams', 'lang': 'en', 'sub': k('Salmo 33,9', 'Psalm 34:8', 'Salmo 34', 'Salmo 34', 'Psaume 34', 'Psalm 34', 'Psalmus XXXIII'),
   'note': k('Una melodía breve y luminosa sobre el verso del salmo de hoy.', 'A short, luminous melody on the verse of today’s psalm.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=3bpggDDg2ro')]},
  {'title': 'Gustate et videte', 'lang': 'la', 'sub': k('Canto gregoriano de comunión', 'Gregorian communion chant', 'Canto gregoriano di comunione', 'Canto gregoriano de comunhão', 'Chant grégorien de communion', 'Gregorianischer Kommuniongesang', 'Communio'),
   'note': k('«Gustad y ved qué bueno es el Señor»: el canto antiguo de la comunión.', '“Taste and see that the Lord is good”: the ancient communion chant.', '', '', '', '', ''),
   'listen': [listen('Euterpe', 'chant', 'https://www.youtube.com/watch?v=CcmHDUwD9Jc')]},
  {'title': 'Christos anesti', 'lang': 'grc', 'sub': k('Tropario pascual bizantino', 'Byzantine Paschal troparion', 'Tropario pasquale', 'Tropário pascal', 'Tropaire pascal', 'Ostertroparion', 'Troparium paschale'),
   'note': k('«Cristo ha resucitado»: el canto que las Iglesias de lengua griega repiten en todo el tiempo pascual.', '“Christ is risen”: the hymn the Greek-speaking Churches repeat throughout Eastertide.', '', '', '', '', ''),
   'listen': [listen('Ars Gratia Populi', 'eastern', 'https://www.youtube.com/watch?v=k3ruT8wwY5U')]}],
 'playlistLabel': k('San Dionisio de Corinto: escucha las tres piezas seguidas', 'Saint Dionysius of Corinth: play all three pieces', 'San Dionigi di Corinto: ascolta tutti i brani', 'São Dionísio de Corinto: ouve todas as peças', 'Saint Denys de Corinthe : écoute les trois pièces', 'Hl. Dionysius von Korinth: alle Stücke anhören', 'S. Dionysius: omnia audi'),
 'bookDeep': {'links': [EU | {'lang': 'es'}, EUEN | {'lang': 'en'}],
  'es': {'title': 'Historia eclesiástica', 'paras': [
   'Eusebio de Cesarea, obispo en Palestina a comienzos del siglo IV, escribió la primera gran historia de la Iglesia, desde Jesús hasta el emperador Constantino, en diez libros.',
   'Su valor está en que copia muchos textos de autores anteriores que después se perdieron. Gracias a él conocemos fragmentos de cartas, listas de obispos y relatos de las primeras comunidades.',
   'El libro cuarto trata del siglo II, y su capítulo veintitrés está dedicado a San Dionisio de Corinto y a sus cartas a las iglesias.',
   'Allí Eusebio resume a quién escribió Dionisio y qué les decía: a unos les pedía paz y unidad, a otros les explicaba la fe, a otros los prevenía contra las doctrinas que la deformaban.',
   'Copia también fragmentos de la carta a los romanos, donde Dionisio alaba su caridad con las iglesias pobres y con los cristianos condenados a las minas, y cuenta que en Corinto, al celebrar el día del Señor, habían leído su carta, igual que leían la de San Clemente.',
   'Es uno de los testimonios más antiguos de que los cristianos se reunían el domingo, leían juntos las cartas de los pastores y se sentían una sola Iglesia, de Corinto a Roma.',
   'El libro cuarto está gratis en español en la página de Mercaba, en PDF, y en inglés en New Advent; el capítulo veintitrés se lee en cinco minutos.']},
  'en': {'title': 'Church History', 'paras': [
   'Eusebius of Caesarea, a bishop in Palestine at the beginning of the fourth century, wrote the first great history of the Church, from Jesus to the emperor Constantine, in ten books.',
   'Its value is that it copies many texts by earlier authors that were later lost. Thanks to him we know fragments of letters, lists of bishops and accounts of the first communities.',
   'Book four covers the second century, and its chapter twenty-three is devoted to Saint Dionysius of Corinth and his letters to the churches.',
   'There Eusebius summarizes to whom Dionysius wrote and what he told them: some he asked for peace and unity, others he taught the faith, others he warned against teachings that distorted it.',
   'He also copies fragments of the letter to the Romans, where Dionysius praises their charity to poor churches and to Christians condemned to the mines, and tells how in Corinth, celebrating the Lord’s day, they had read their letter, just as they read Saint Clement’s.',
   'It is one of the oldest witnesses that Christians gathered on Sunday, read their pastors’ letters together and felt themselves one Church, from Corinth to Rome.',
   'Book four is free in English on New Advent, and in Spanish as a PDF on Mercaba; chapter twenty-three takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
