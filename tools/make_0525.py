import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 25 de mayo de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-25'}
VN = {'label': 'Vatican News · Santos del 25 de mayo: San Beda el Venerable', 'url': 'https://www.vaticannews.va/es/santos/05/25.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 18 de febrero de 2009: San Beda el Venerable (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2009/documents/hf_ben-xvi_aud_20090218.html'}
BXEN = {'label': 'Benedict XVI · General Audience, February 18, 2009: Saint Bede the Venerable (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2009/documents/hf_ben-xvi_aud_20090218.html'}

AM = ('Señor Jesús, / hoy Pedro te dijo: / ya ves que nosotros lo hemos dejado todo / y te hemos seguido. / Y tú le respondiste: / nadie que deje casa, o hermanos, o padres, o hijos, o tierras, / por mí y por el Evangelio, / dejará de recibir cien veces más / ya en esta vida, / con persecuciones, / y en la edad futura, / vida eterna. / Muchos primeros serán últimos, / y muchos últimos, primeros. // '
      'Señor, / como San Beda, / que pasó toda su vida en el monasterio / rezando, estudiando y enseñando, / dame amor a tu Palabra / y fidelidad en las cosas pequeñas de cada día. / Que todo lo que haga hoy / sea una ofrenda para ti, / con alegría y sin buscar ser el primero. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / al que sigue buen camino / le haré ver la salvación de Dios. // '
      'Hoy recordamos a San Beda el Venerable, / un monje de Inglaterra / que escribió la historia de la Iglesia de su pueblo / y explicó la Biblia con amor. / Gracias a él contamos los años / desde el nacimiento de Cristo. // '
      'Esta noche, / antes de dormir, / lee despacio un versículo de la Biblia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today Peter said to you: we have given up everything and followed you. And you answered him: there is no one who has given up house or brothers or sisters or mother or father or children or lands for my sake and for the sake of the gospel who will not receive a hundred times more now in this present age, with persecutions, and eternal life in the age to come. Many that are first will be last, and the last will be first. '
         'Lord, like Saint Bede, who spent his whole life in the monastery praying, studying and teaching, give me love for your Word and faithfulness in the small things of each day. May all I do today be an offering to you, with joy and without seeking to be first. Amen.')

D = {'date': '2027-05-25', 'slug': 'san-beda-el-venerable', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Beda el Venerable, presbítero y doctor de la Iglesia', 'title': 'El monje que contó la historia', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la VIII semana del tiempo ordinario · Eclo 35,1-12; Sal 49; Mc 10,28-31',
  'virtue': 'Estudio',
  'gesture': 'Hoy lee despacio un capítulo de los Evangelios.',
  'life': ['Beda nació hacia el año 673 en Northumbria, en el noreste de Inglaterra. A los siete años su familia lo confió a los monjes benedictinos de Wearmouth, y luego pasó al monasterio vecino de Jarrow, donde vivió el resto de su vida.',
           'Fue ordenado diácono a los diecinueve años y sacerdote a los treinta. Su vida fue sencilla: la oración de las horas, el estudio y la enseñanza. Casi nunca salió de su monasterio, pero escribió muchísimo: comentarios de la Biblia, homilías, libros de ciencia y de gramática.',
           'Su obra más famosa es la «Historia eclesiástica del pueblo inglés», terminada hacia el año 731, por la que lo llaman padre de la historia de Inglaterra. En ella cuenta, entre otras, la historia de Cædmon, el pastor que recibió en sueños el don de cantar a Dios. Beda difundió también la costumbre de contar los años desde la encarnación del Señor.',
           'Cuentan sus discípulos que, en sus últimos días, seguía dictando una traducción del Evangelio de San Juan, y que partió a la casa del Padre cantando el Gloria, en mayo del año 735. El papa León XIII lo declaró doctor de la Iglesia en 1899.'],
  'facts': ['Vivió desde niño en los monasterios de Wearmouth y Jarrow.', 'Escribió la «Historia eclesiástica del pueblo inglés».', 'León XIII lo declaró doctor de la Iglesia en 1899.'],
  'book': {'title': 'San Beda el Venerable', 'author': 'Benedicto XVI, 2009', 'quote': 'Las Sagradas Escrituras son la fuente constante de la reflexión teológica de san Beda.', 'cite': 'Audiencia general del 18 de febrero de 2009', 'note': 'La catequesis de Benedicto XVI sobre el monje inglés que unió la oración, el estudio y la enseñanza.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Beda es un nombre anglosajón antiguo; algunos lo relacionan con la palabra «bed», oración.'},
 'en': {'name': 'Saint Bede the Venerable, Priest and Doctor of the Church', 'title': 'The monk who told the story', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Eighth Week in Ordinary Time · Sir 35:1-12; Ps 50; Mk 10:28-31',
  'virtue': 'Study',
  'gesture': 'Today read a chapter of the Gospels slowly.',
  'life': ['Bede was born around 673 in Northumbria, in northeast England. At seven his family entrusted him to the Benedictine monks of Wearmouth, and then he moved to the neighboring monastery of Jarrow, where he lived the rest of his life.',
           'He was ordained deacon at nineteen and priest at thirty. His life was simple: the prayer of the hours, study and teaching. He almost never left his monastery, but he wrote a great deal: biblical commentaries, homilies, books on science and grammar.',
           'His most famous work is the “Ecclesiastical History of the English People,” finished around 731, for which he is called the father of English history. In it he tells, among others, the story of Cædmon, the herdsman who received in a dream the gift of singing to God. Bede also spread the custom of counting years from the incarnation of the Lord.',
           'His disciples tell that in his last days he was still dictating a translation of the Gospel of John, and that he went home to the Father singing the Glory Be, in May 735. Pope Leo XIII declared him a Doctor of the Church in 1899.'],
  'facts': ['From childhood he lived in the monasteries of Wearmouth and Jarrow.', 'He wrote the “Ecclesiastical History of the English People.”', 'Leo XIII declared him a Doctor of the Church in 1899.'],
  'book': {'title': 'Saint Bede the Venerable', 'author': 'Benedict XVI, 2009', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on the English monk who united prayer, study and teaching.'},
  'sources': [BXEN],
  'nameNote': 'Bede is an old Anglo-Saxon name; some link it to the word “bed,” prayer.'},
 'short': {
  'it': ('San Beda il Venerabile, presbitero e dottore', 'Il monaco che raccontò la storia', 'Oggi leggi lentamente un capitolo del Vangelo.', 'Signore, dammi amore per la tua Parola. Amen.', 'Scrisse la Storia ecclesiastica degli Angli.', 'Studio'),
  'pt': ('São Beda, o Venerável, presbítero e doutor', 'O monge que contou a história', 'Hoje lê devagar um capítulo do Evangelho.', 'Senhor, dá-me amor à tua Palavra. Amém.', 'Escreveu a História eclesiástica dos ingleses.', 'Estudo'),
  'fr': ('Saint Bède le Vénérable, prêtre et docteur', 'Le moine qui raconta l’histoire', 'Aujourd’hui, lis lentement un chapitre de l’Évangile.', 'Seigneur, donne-moi l’amour de ta Parole. Amen.', 'Il écrivit l’Histoire ecclésiastique des Anglais.', 'Étude'),
  'de': ('Heiliger Beda der Ehrwürdige, Priester und Kirchenlehrer', 'Der Mönch, der die Geschichte erzählte', 'Lies heute langsam ein Kapitel des Evangeliums.', 'Herr, schenke mir Liebe zu deinem Wort. Amen.', 'Er schrieb die Kirchengeschichte des englischen Volkes.', 'Studium'),
  'la': ('Sanctus Beda Venerabilis, presbyter et doctor', 'Monachus historicus', 'Hodie caput Evangelii lente lege.', 'Domine, da mihi amorem Verbi tui. Amen.', 'Historiam ecclesiasticam scripsit.', 'Studium')},
 'bookShort': ('De S. Beda Venerabili', 'Benedictus XVI'),
 'names': {'la': 'Beda', 'es': 'Beda', 'it': 'Beda', 'pt': 'Beda', 'fr': 'Bède', 'en': 'Bede', 'de': 'Beda', 'pl': 'Beda', 'tl': 'Beda', 'sw': 'Beda'},
 'feast': k('25 de mayo', 'May 25', '25 maggio', '25 de maio', '25 mai', '25. Mai', 'VIII Kalendas Iunias'),
 'places': [
  {'lat': 54.9800, 'lon': -1.4700, 'year': '731', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jarrow, Inglaterra', 'Su monasterio de toda la vida.'), ('en', 'Jarrow, England', 'His lifelong monastery.'), ('it', 'Jarrow, Inghilterra', 'Il suo monastero.'), ('pt', 'Jarrow, Inglaterra', 'O seu mosteiro.'), ('fr', 'Jarrow, Angleterre', 'Son monastère.'), ('de', 'Jarrow, England', 'Sein Kloster.'), ('la', 'Girvium', 'Monasterium eius.')]}},
  {'lat': 54.7753, 'lon': -1.5763, 'year': '1022', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Catedral de Durham', 'Donde reposan sus restos.'), ('en', 'Durham Cathedral', 'Where his remains rest.'), ('it', 'Cattedrale di Durham', 'Vi riposano i resti.'), ('pt', 'Catedral de Durham', 'Ali repousam os restos.'), ('fr', 'Cathédrale de Durham', 'Ses restes y reposent.'), ('de', 'Kathedrale von Durham', 'Hier ruhen seine Gebeine.'), ('la', 'Dunelmum', 'Reliquiae eius.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Beda', 'lead': 'El «Himno de Cædmon», el canto más antiguo de la lengua inglesa, que Beda conservó en su historia; «Lucis creator optime», uno de los himnos de las horas que él rezaba cada día, y el «Magnificat», que Beda comentó en una de sus homilías más conocidas.'},
                'en': {'title': 'Music for Saint Bede', 'lead': '“Cædmon’s Hymn,” the oldest song in the English language, which Bede preserved in his history; “Lucis creator optime,” one of the hymns of the hours he prayed each day; and the “Magnificat,” on which Bede wrote one of his best-known homilies.'}},
 'hymns': [
  {'title': 'Himno de Cædmon', 'lang': 'ang', 'sub': k('Inglés antiguo, siglo VII', 'Old English, 7th century', 'Inglese antico, secolo VII', 'Inglês antigo, século VII', 'Vieil anglais, VIIe siècle', 'Altenglisch, 7. Jahrhundert', 'Anglica antiqua'),
   'note': k('«Alabemos ahora al guardián del reino de los cielos»: el canto del pastor que Beda salvó del olvido.', '“Now let us praise the guardian of heaven’s kingdom”: the herdsman’s song that Bede saved from oblivion.', '', '', '', '', ''),
   'listen': [listen('Medieval Tales in Performance', 'voice', 'https://www.youtube.com/watch?v=Lg4mg7q4bSQ')]},
  {'title': 'Lucis creator optime', 'lang': 'la', 'sub': k('Himno de Vísperas del domingo', 'Sunday Vespers hymn', 'Inno dei Vespri domenicali', 'Hino de Vésperas do domingo', 'Hymne des Vêpres du dimanche', 'Hymnus zur Sonntagsvesper', 'Hymnus'),
   'note': k('«Oh buen Creador de la luz»: la oración de las horas que llenaba los días del monje.', '“O good Creator of the light”: the prayer of the hours that filled the monk’s days.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=iK3blebcjPo')]},
  {'title': 'Magnificat', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Canticum'),
   'note': k('«Proclama mi alma la grandeza del Señor»: el cántico de María que Beda comentó para sus monjes.', '“My soul proclaims the greatness of the Lord”: Mary’s canticle that Bede commented for his monks.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=-SxCIMC0IqM')]}],
 'playlistLabel': k('San Beda: escucha las tres piezas seguidas', 'Saint Bede: play all three pieces', 'San Beda: ascolta tutti i brani', 'São Beda: ouve todas as peças', 'Saint Bède : écoute les trois pièces', 'Hl. Beda: alle Stücke anhören', 'S. Beda: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'San Beda el Venerable', 'paras': [
   'El 18 de febrero de 2009, Benedicto XVI dedicó su catequesis de los miércoles a San Beda, el monje inglés que vivió entre los siglos VII y VIII.',
   'Cuenta que nació en Northumbria hacia el año 673 y que, a los siete años, su familia lo confió a un monasterio benedictino, donde se formó y pasó toda su vida.',
   'Explica que la Sagrada Escritura fue la fuente constante de su pensamiento. Beda leía la Biblia mirando a Cristo, y veía el Antiguo y el Nuevo Testamento como una sola Escritura.',
   'Habla de su «Historia eclesiástica del pueblo inglés», por la que lo llaman padre de la historia inglesa, y de sus cálculos para fijar la fecha de la Pascua y contar los años desde la encarnación del Señor.',
   'Lo presenta también como maestro de la liturgia: en sus homilías enseñaba a los fieles a vivir lo que celebraban en los sacramentos.',
   'Subraya que Beda quería que también los laicos aprendieran la fe, rezaran con frecuencia y ofrecieran a Dios su trabajo, y que los padres enseñaran la fe a sus hijos.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Bede the Venerable', 'paras': [
   'On February 18, 2009, Benedict XVI devoted his Wednesday catechesis to Saint Bede, the English monk who lived between the seventh and eighth centuries.',
   'He tells that he was born in Northumbria around 673 and that, at seven, his family entrusted him to a Benedictine monastery, where he was formed and spent his whole life.',
   'He explains that Sacred Scripture was the constant source of his thought. Bede read the Bible looking to Christ, and saw the Old and New Testaments as one single Scripture.',
   'He speaks of his “Ecclesiastical History of the English People,” for which he is called the father of English history, and of his calculations to fix the date of Easter and count the years from the Lord’s incarnation.',
   'He also presents him as a master of the liturgy: in his homilies he taught the faithful to live what they celebrated in the sacraments.',
   'He stresses that Bede wanted lay people too to learn the faith, pray often and offer their work to God, and parents to teach the faith to their children.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
