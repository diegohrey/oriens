import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 3 de abril de 2027: sábado de la octava de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-03'}
EN = {'label': 'Pablo VI · Evangelii nuntiandi, sobre la evangelización en el mundo contemporáneo, 8 de diciembre de 1975 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/es/apost_exhortations/documents/hf_p-vi_exh_19751208_evangelii-nuntiandi.html'}
ENEN = {'label': 'Paul VI · Evangelii nuntiandi, on evangelization in the modern world, December 8, 1975 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/en/apost_exhortations/documents/hf_p-vi_exh_19751208_evangelii-nuntiandi.html'}

AM = ('Señor Jesús resucitado, / el primer día de la semana / te apareciste primero a María Magdalena, / y ella fue a anunciarlo a los que habían estado contigo, / que estaban tristes y llorando. / Pero no la creyeron. // '
      'Después te apareciste a dos de ellos / que iban de camino al campo, / y tampoco los creyeron. // '
      'Por último te apareciste a los once, / cuando estaban a la mesa, / les echaste en cara su incredulidad / y la dureza de su corazón, / y les dijiste: / id al mundo entero / y proclamad el Evangelio a toda la creación. // '
      'Señor, / cura nuestra incredulidad, / ablanda nuestro corazón, / y envíanos hoy / a contar a todos que estás vivo, / con la alegría de la Pascua. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Pedro y Juan dijeron hoy: / nosotros no podemos dejar de hablar / de lo que hemos visto y oído. // '
      'Esta noche, / antes de dormir, / reza con San Ricardo, obispo de Chichester, / la oración que la tradición le atribuye: / Señor, / que te conozca más claramente, / que te ame más tiernamente, / que te siga más de cerca, / día a día. // '
      'Y mañana, / en el Domingo de la Misericordia, / ve a misa con alegría. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, on the first day of the week you appeared first to Mary Magdalene, and she went and told those who had been with you, who were mourning and weeping. But they did not believe her. Afterward you appeared to two of them walking into the country, and they did not believe them either. '
         'Finally you appeared to the Eleven as they were at table, rebuked their unbelief and hardness of heart, and said to them: go into the whole world and proclaim the Gospel to every creature. Lord, heal our unbelief, soften our hearts, and send us today to tell everyone that you are alive, with the joy of Easter. Amen.')

D = {'date': '2027-04-03', 'slug': 'sabado-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Sábado de Pascua', 'title': 'Id al mundo entero', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la octava de Pascua · Hch 4,13-21; Sal 117; Mc 16,9-15',
  'virtue': 'Anunciar',
  'gesture': 'Hoy invita a alguien a la misa de mañana, Domingo de la Misericordia.',
  'life': ['El sábado de la octava de Pascua la Iglesia lee el final del Evangelio de Marcos. Jesús resucitado se aparece primero a María Magdalena, que va a contarlo a los discípulos, tristes y llorando, pero ellos no la creen. Después se aparece a dos que iban de camino al campo, y tampoco los creen.',
           'Por último se aparece a los once mientras están a la mesa, les reprocha su incredulidad y la dureza de su corazón, y los envía: id al mundo entero y proclamad el Evangelio a toda la creación. La Pascua termina siempre en misión: quien ha visto al Señor no puede callarlo.',
           'En la primera lectura, el Sanedrín se admira de la valentía de Pedro y Juan, hombres sencillos y sin estudios, y les prohíbe hablar en nombre de Jesús. Ellos responden: juzgad vosotros si es justo obedeceros a vosotros antes que a Dios; nosotros no podemos dejar de hablar de lo que hemos visto y oído.',
           'Hoy el Martirologio recuerda a San Ricardo, obispo de Chichester, en Inglaterra. Nació hacia 1197, estudió en Oxford, París y Bolonia, fue canciller de la Universidad de Oxford y colaborador de San Edmundo, arzobispo de Canterbury. En 1244 fue elegido obispo de Chichester; recorría a pie su diócesis, vivía con sencillez y era muy generoso con los pobres. La tradición le atribuye una oración breve que todavía se reza en muchas lenguas. Partió a la casa del Padre en 1253.'],
  'facts': ['Jesús resucitado se apareció primero a María Magdalena.', 'San Ricardo fue elegido obispo de Chichester en 1244.', 'A San Ricardo se le atribuye la oración «que te conozca más claramente, te ame más tiernamente y te siga más de cerca».'],
  'book': {'title': 'Evangelii nuntiandi', 'author': 'Pablo VI, 1975', 'quote': 'Evangelizar constituye, en efecto, la dicha y vocación propia de la Iglesia, su identidad más profunda.', 'cite': 'Evangelii nuntiandi, 14', 'note': 'La exhortación de San Pablo VI sobre el anuncio del Evangelio, que sigue siendo una referencia para toda la Iglesia.'},
  'sources': [EV, EN],
  'nameNote': 'Evangelio viene del griego «euangélion», «buena noticia»: la noticia de que Jesús ha resucitado.'},
 'en': {'name': 'Easter Saturday', 'title': 'Go into the whole world', 'prayer': PR_EN,
  'liturgy': 'Saturday within the Octave of Easter · Acts 4:13-21; Ps 118; Mk 16:9-15',
  'virtue': 'Proclaiming',
  'gesture': 'Today invite someone to tomorrow’s Mass, Divine Mercy Sunday.',
  'life': ['On Saturday of the Easter octave the Church reads the ending of Mark’s Gospel. The risen Jesus appears first to Mary Magdalene, who goes to tell the disciples, mourning and weeping, but they do not believe her. Then he appears to two who were walking into the country, and they are not believed either.',
           'Finally he appears to the Eleven as they are at table, rebukes their unbelief and hardness of heart, and sends them: go into the whole world and proclaim the Gospel to every creature. Easter always ends in mission: whoever has seen the Lord cannot keep quiet about it.',
           'In the first reading, the Sanhedrin is amazed at the boldness of Peter and John, simple, uneducated men, and forbids them to speak in the name of Jesus. They answer: judge for yourselves whether it is right to obey you rather than God; we cannot help speaking of what we have seen and heard.',
           'Today the Martyrology remembers Saint Richard, bishop of Chichester, in England. Born around 1197, he studied at Oxford, Paris and Bologna, was chancellor of the University of Oxford and a collaborator of Saint Edmund, archbishop of Canterbury. In 1244 he was elected bishop of Chichester; he went about his diocese on foot, lived simply and was very generous to the poor. Tradition attributes to him a short prayer still prayed in many languages. He went home to the Father in 1253.'],
  'facts': ['The risen Jesus appeared first to Mary Magdalene.', 'Saint Richard was elected bishop of Chichester in 1244.', 'Saint Richard is credited with the prayer “that I may know you more clearly, love you more dearly, and follow you more nearly.”'],
  'book': {'title': 'Evangelii nuntiandi', 'author': 'Paul VI, 1975', 'quote': 'Evangelizing is in fact the grace and vocation proper to the Church, her deepest identity.', 'cite': 'Evangelii nuntiandi, 14', 'note': 'Saint Paul VI’s exhortation on proclaiming the Gospel, still a reference for the whole Church.'},
  'sources': [ENEN],
  'nameNote': 'Gospel translates the Greek “euangélion,” “good news”: the news that Jesus is risen.'},
 'short': {
  'it': ('Sabato di Pasqua', 'Andate in tutto il mondo', 'Oggi invita qualcuno alla Messa di domani, Domenica della Misericordia.', 'Signore, guarisci la nostra incredulità e mandaci ad annunciarti. Amen.', 'Apparve prima a Maria di Magdala.', 'Annunciare'),
  'pt': ('Sábado de Páscoa', 'Ide por todo o mundo', 'Hoje convida alguém para a missa de amanhã, Domingo da Misericórdia.', 'Senhor, cura a nossa incredulidade e envia-nos a anunciar-te. Amém.', 'Apareceu primeiro a Maria Madalena.', 'Anunciar'),
  'fr': ('Samedi de Pâques', 'Allez dans le monde entier', 'Aujourd’hui, invite quelqu’un à la messe de demain, dimanche de la Miséricorde.', 'Seigneur, guéris notre incrédulité et envoie-nous t’annoncer. Amen.', 'Il apparut d’abord à Marie Madeleine.', 'Annoncer'),
  'de': ('Samstag der Osteroktav', 'Geht hinaus in die ganze Welt', 'Lade heute jemanden zur Messe morgen ein, am Sonntag der Barmherzigkeit.', 'Herr, heile unseren Unglauben und sende uns, dich zu verkünden. Amen.', 'Er erschien zuerst Maria von Magdala.', 'Verkünden'),
  'la': ('Sabbato infra octavam Paschae', 'Euntes in mundum universum', 'Hodie aliquem ad Missam crastinam invita.', 'Domine, sana incredulitatem nostram. Amen.', 'Apparuit primo Mariae Magdalenae.', 'Annuntiare')},
 'bookShort': ('Evangelii nuntiandi', 'Paulus VI'),
 'namesTitle': {'es': 'Qué significa «Evangelio»', 'la': 'Quid significet «Evangelium»', 'en': 'What “Gospel” means', 'it': 'Che cosa significa «Vangelo»', 'pt': 'O que significa «Evangelho»', 'fr': 'Ce que signifie « Évangile »', 'de': 'Was „Evangelium“ bedeutet', 'pl': 'Co znaczy „Ewangelia”', 'tl': 'Ano ang kahulugan ng «Ebanghelyo»', 'sw': 'Maana ya «Injili»'},
 'names': {'la': 'Evangelium', 'es': 'Evangelio', 'it': 'Vangelo', 'pt': 'Evangelho', 'fr': 'Évangile', 'en': 'Gospel', 'de': 'Evangelium', 'pl': 'Ewangelia', 'tl': 'Ebanghelyo', 'sw': 'Injili'},
 'feast': k('Sábado de la octava de Pascua, 3 de abril de 2027', 'Saturday of the Easter octave, April 3, 2027', 'Sabato di Pasqua, 3 aprile 2027', 'Sábado de Páscoa, 3 de abril de 2027', 'Samedi de Pâques, 3 avril 2027', 'Samstag der Osteroktav, 3. April 2027', 'Sabbato infra octavam Paschae'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Pedro y Juan ante el Sanedrín.'), ('en', 'Jerusalem', 'Peter and John before the Sanhedrin.'), ('it', 'Gerusalemme', 'Pietro e Giovanni davanti al sinedrio.'), ('pt', 'Jerusalém', 'Pedro e João diante do Sinédrio.'), ('fr', 'Jérusalem', 'Pierre et Jean devant le Sanhédrin.'), ('de', 'Jerusalem', 'Petrus und Johannes vor dem Hohen Rat.'), ('la', 'Hierosolyma', 'Petrus et Ioannes coram concilio.')]}},
  {'lat': 50.8365, 'lon': -0.7792, 'year': '1244', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Chichester, Inglaterra', 'San Ricardo es elegido obispo.'), ('en', 'Chichester, England', 'Saint Richard is elected bishop.'), ('it', 'Chichester, Inghilterra', 'San Riccardo vescovo.'), ('pt', 'Chichester, Inglaterra', 'São Ricardo, bispo.'), ('fr', 'Chichester, Angleterre', 'Saint Richard, évêque.'), ('de', 'Chichester, England', 'Der hl. Richard wird Bischof.'), ('la', 'Cicestria', 'Richardus episcopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del sábado de Pascua', 'lead': 'La oración atribuida a San Ricardo de Chichester, «Day by day», «día a día», en la música de Harold Friedell; el salmo 116, «Laudate Dominum omnes gentes», «alabad al Señor todas las naciones», en las Vísperas de Mozart, y «Id y enseñad», el canto de Cesáreo Gabaráin sobre el envío de los apóstoles.'},
                'en': {'title': 'Music for Easter Saturday', 'lead': 'The prayer attributed to Saint Richard of Chichester, “Day by day,” set by Harold Friedell; Psalm 117, “Laudate Dominum omnes gentes,” “praise the Lord, all nations,” in Mozart’s Vespers; and “Id y enseñad,” Cesáreo Gabaráin’s hymn on the sending of the apostles.'}},
 'hymns': [
  {'title': 'Day by Day · Friedell', 'lang': 'en', 'sub': k('Oración de San Ricardo de Chichester', 'Prayer of Saint Richard of Chichester', 'Preghiera di san Riccardo', 'Oração de São Ricardo', 'Prière de saint Richard', 'Gebet des hl. Richard', 'Oratio sancti Richardi'),
   'note': k('«Que te conozca más claramente, te ame más tiernamente y te siga más de cerca»: la oración del santo de hoy, cantada.', '“To see thee more clearly, love thee more dearly, follow thee more nearly”: today’s saint’s prayer, sung.', '', '', '', '', ''),
   'listen': [listen('Trinity Memorial Church', 'choir', 'https://www.youtube.com/watch?v=NiLKc9xxj7M')]},
  {'title': 'Laudate Dominum · Mozart', 'lang': 'la', 'sub': k('Vesperae solennes de confessore, KV 339', 'Vesperae solennes de confessore, K. 339', 'Vesperae solennes de confessore', 'Vesperae solennes de confessore', 'Vesperae solennes de confessore', 'Vesperae solennes de confessore', 'Vesperae solennes'),
   'note': k('«Alabad al Señor todas las naciones»: el salmo más breve, para el envío al mundo entero.', '“Praise the Lord, all you nations”: the shortest psalm, for the sending into the whole world.', '', '', '', '', ''),
   'listen': [listen('Emma Kirkby', 'voice', 'https://www.youtube.com/watch?v=sUrcLzk5oKE')]},
  {'title': 'Id y enseñad', 'lang': 'es', 'sub': k('Canto de Cesáreo Gabaráin', 'Hymn by Cesáreo Gabaráin', 'Canto di Cesáreo Gabaráin', 'Canto de Cesáreo Gabaráin', 'Chant de Cesáreo Gabaráin', 'Lied von Cesáreo Gabaráin', 'Cantus'),
   'note': k('«Id, amigos, por el mundo»: el envío de los apóstoles, cantado en tantas parroquias al final de la misa.', 'The sending of the apostles, sung in so many parishes at the end of Mass.', '', '', '', '', ''),
   'listen': [listen('Alfonso Armando Alvarado', 'voice', 'https://www.youtube.com/watch?v=TAzATi_ZaQo')]}],
 'playlistLabel': k('Sábado de Pascua: escucha las tres piezas seguidas', 'Easter Saturday: play all three pieces', 'Sabato di Pasqua: ascolta tutti i brani', 'Sábado de Páscoa: ouve todas as peças', 'Samedi de Pâques : écoute les trois pièces', 'Samstag der Osteroktav: alle Stücke anhören', 'Sabbato Paschae: omnia audi'),
 'bookDeep': {'links': [EN | {'lang': 'es'}, ENEN | {'lang': 'en'}],
  'es': {'title': 'Evangelii nuntiandi', 'paras': [
   'El 8 de diciembre de 1975, San Pablo VI publicó la exhortación apostólica Evangelii nuntiandi, sobre la evangelización en el mundo contemporáneo, después del Sínodo de los Obispos de 1974 dedicado a ese tema.',
   'El primer capítulo va de Cristo evangelizador a la Iglesia evangelizadora. Jesús es el primer evangelizador, y la Iglesia nace de su envío: evangelizar es su dicha, su vocación y su identidad más profunda.',
   'El segundo explica qué es evangelizar: no solo predicar, sino renovar desde dentro la humanidad, las culturas y la vida de las personas con la fuerza del Evangelio. Y empieza por el testimonio de una vida cristiana.',
   'Ahí está una de sus frases más conocidas: el hombre contemporáneo escucha más a gusto a los que dan testimonio que a los que enseñan, y si escucha a los que enseñan, es porque dan testimonio.',
   'Los capítulos siguientes hablan del contenido de la evangelización, de sus medios, como la predicación, la liturgia, la catequesis y los medios de comunicación, de sus destinatarios, que son todos, y de quienes evangelizan: toda la Iglesia, cada uno según su vocación.',
   'El último capítulo habla del espíritu de la evangelización: el Espíritu Santo es su agente principal, y el evangelizador necesita autenticidad, unidad, amor y la alegría de quien anuncia una buena noticia.',
   'El texto está gratis en la página del Vaticano. Es una lectura ideal para el final de la octava de Pascua, cuando Jesús envía a los once al mundo entero.']},
  'en': {'title': 'Evangelii nuntiandi', 'paras': [
   'On December 8, 1975, Saint Paul VI published the apostolic exhortation Evangelii nuntiandi, on evangelization in the modern world, after the 1974 Synod of Bishops devoted to that theme.',
   'The first chapter goes from Christ the evangelizer to the evangelizing Church. Jesus is the first evangelizer, and the Church is born from his sending: evangelizing is her grace, her vocation and her deepest identity.',
   'The second explains what evangelizing is: not only preaching, but renewing humanity, cultures and people’s lives from within by the power of the Gospel. And it begins with the witness of a Christian life.',
   'There is one of its best-known lines: modern people listen more willingly to witnesses than to teachers, and if they do listen to teachers, it is because they are witnesses.',
   'The following chapters speak of the content of evangelization, its means, such as preaching, the liturgy, catechesis and the media, its recipients, who are everyone, and those who evangelize: the whole Church, each according to their vocation.',
   'The last chapter speaks of the spirit of evangelization: the Holy Spirit is its principal agent, and the evangelizer needs authenticity, unity, love and the joy of someone announcing good news.',
   'The text is free on the Vatican website. It is ideal reading for the end of the Easter octave, when Jesus sends the Eleven into the whole world.']}}}

if __name__ == '__main__':
    build(D)
