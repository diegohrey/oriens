import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 9 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-09'}
FOR = {'label': 'Bede · Ecclesiastical History IV, 1-3: Theodore and Hadrian (Fordham Medieval Sourcebook)', 'url': 'https://sourcebooks.web.fordham.edu/source/710bede-ecchist-4-1-3-hadrian.asp'}
GUT = {'label': 'Bede · Ecclesiastical History of England, tr. A. M. Sellar (Project Gutenberg)', 'url': 'https://www.gutenberg.org/ebooks/38326'}
B16 = {'label': 'Benedicto XVI · Catequesis sobre San Beda el Venerable, 18 de febrero de 2009 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2009/documents/hf_ben-xvi_aud_20090218.html'}

AM = ('San Adriano, / tú naciste en África / y llegaste a Inglaterra / para servir a una Iglesia joven. // '
      'Te ofrecieron ser obispo / y dijiste que no eras digno. / Pero aceptaste acompañar a otro / y trabajar a su lado. // '
      'Durante casi cuarenta años / enseñaste la Escritura, / el griego y el latín, / a jóvenes que luego llevaron la fe a muchos pueblos. // '
      'Bendice a los maestros / y a los estudiantes que hoy vuelven a los libros. / Que aprendan con alegría / y busquen la verdad. // '
      'Ruega por los que viven lejos de su tierra / y sirven en un país que no es el suyo. // '
      'Y enséñanos a trabajar en equipo, / sin buscar el primer lugar. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Beda cuenta que los alumnos de Adriano / llegaron a hablar el griego y el latín / como su propia lengua. // '
      'La buena enseñanza deja frutos / que el maestro a veces no ve, / porque crecen despacio / en el corazón de los alumnos. // '
      'Esta noche da gracias / por un maestro que marcó tu vida, / y reza por él, / esté donde esté. // '
      'San Adriano, / ruega por los maestros / y por todos los que aprenden. // Amén.')
PR_EN = ('Saint Hadrian, you were born in Africa and came to England to serve a young Church. You were offered the office of bishop and said you were not worthy. But you agreed to go with another and work at his side. '
         'For almost forty years you taught the Scriptures, Greek and Latin, to young people who later carried the faith to many peoples. Bless teachers and the students going back to their books today. '
         'May they learn with joy and seek the truth. Pray for those who live far from their homeland and serve in a country not their own. And teach us to work as a team, without seeking first place. Amen.')

D = {'date': '2027-01-09', 'slug': 'san-adriano-de-canterbury', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Adriano de Canterbury', 'title': 'Abad y maestro, nacido en África', 'am': AM, 'pm': PM,
  'liturgy': 'Feria del tiempo de Navidad · se recuerda a San Adriano, abad',
  'virtue': 'La humildad del que enseña',
  'gesture': 'Hoy enséñale con paciencia algo que sabes a alguien que quiere aprenderlo.',
  'life': ['San Beda cuenta que Adriano era africano de nacimiento. Fue abad de un monasterio cerca de Nápoles, en Italia, y conocía muy bien el griego y el latín, la Sagrada Escritura y la vida de los monjes.',
           'En el siglo VII el papa Vitaliano quiso nombrarlo arzobispo de Canterbury, en Inglaterra. Adriano respondió que no era digno y propuso a otro monje, Teodoro de Tarso. El papa aceptó, con la condición de que Adriano lo acompañara y lo ayudara.',
           'Teodoro llegó a Canterbury en el año 669, y Adriano fue abad del monasterio de San Pedro y San Pablo de esa ciudad. Juntos abrieron una escuela donde enseñaban la Escritura, la poesía sagrada, la astronomía y el cálculo del calendario litúrgico.',
           'Según Beda, algunos de sus alumnos llegaron a dominar el griego y el latín como su propia lengua. Adriano enseñó cerca de cuarenta años y partió en Canterbury a comienzos del siglo VIII. Por su escuela, muchos lo consideran uno de los padres de la cultura cristiana en Inglaterra.'],
  'facts': ['San Beda dice que Adriano era «africano de nacimiento» y abad de un monasterio cerca de Nápoles.', 'Rechazó ser arzobispo de Canterbury y propuso a Teodoro de Tarso, con quien viajó a Inglaterra.', 'Según Beda, algunos de sus alumnos hablaban el griego y el latín tan bien como su propia lengua.'],
  'book': {'title': 'Historia eclesiástica del pueblo de los anglos', 'author': 'San Beda el Venerable, 731', 'quote': '', 'cite': '', 'note': 'La gran historia de los comienzos de la fe en Inglaterra, escrita por un monje que conoció a los discípulos de Adriano. Le valió a Beda el nombre de padre de la historia inglesa.'},
  'sources': [FOR, B16, EV],
  'nameNote': '«Adriano» viene del latín Hadrianus, «de Adria», una ciudad junto al mar Adriático.'},
 'en': {'name': 'Saint Hadrian of Canterbury', 'title': 'Abbot and teacher, born in Africa', 'prayer': PR_EN,
  'liturgy': 'Christmas weekday · Saint Hadrian, abbot, is remembered',
  'virtue': 'The humility of the teacher',
  'gesture': 'Today patiently teach something you know to someone who wants to learn it.',
  'life': ['Saint Bede says Hadrian was “by nation an African.” He was abbot of a monastery near Naples, in Italy, and knew Greek and Latin very well, as well as Sacred Scripture and monastic life.',
           'In the 7th century Pope Vitalian wanted to make him archbishop of Canterbury, in England. Hadrian answered that he was not worthy and proposed another monk, Theodore of Tarsus. The pope agreed, on condition that Hadrian go with him and help him.',
           'Theodore reached Canterbury in 669, and Hadrian became abbot of the monastery of Saints Peter and Paul in that city. Together they opened a school where they taught Scripture, sacred poetry, astronomy and the reckoning of the Church calendar.',
           'According to Bede, some of their pupils came to know Greek and Latin “as well as in their own” tongue. Hadrian taught for nearly forty years and went home to God in Canterbury early in the 8th century. Because of his school, many see him as one of the fathers of Christian learning in England.'],
  'facts': ['Saint Bede says Hadrian was “by nation an African” and abbot of a monastery near Naples.', 'He refused to become archbishop of Canterbury and proposed Theodore of Tarsus, with whom he travelled to England.', 'According to Bede, some of their scholars were “as well versed in the Greek and Latin tongues as in their own.”'],
  'book': {'title': 'Ecclesiastical History of the English People', 'author': 'Saint Bede the Venerable, 731', 'quote': 'As well versed in the Greek and Latin tongues as in their own.', 'cite': 'Ecclesiastical History IV, 2', 'note': 'The great history of the beginnings of the faith in England, written by a monk who knew Hadrian’s disciples. It earned Bede the name of father of English history.'},
  'sources': [FOR, GUT],
  'nameNote': '“Hadrian” comes from the Latin Hadrianus, “of Adria,” a town by the Adriatic Sea.'},
 'short': {
  'it': ('Sant’Adriano di Canterbury', 'Abate e maestro, nato in Africa', 'Oggi insegna con pazienza qualcosa che sai a chi vuole impararlo.', 'Sant’Adriano, benedici i maestri e gli studenti e insegnaci a lavorare senza cercare il primo posto. Amen.', 'Africano, rifiutò di essere arcivescovo e insegnò per quasi quarant’anni a Canterbury.', 'L’umiltà di chi insegna'),
  'pt': ('Santo Adriano de Cantuária', 'Abade e mestre, nascido em África', 'Hoje ensina com paciência algo que sabes a quem quer aprender.', 'Santo Adriano, abençoa os professores e os alunos e ensina-nos a trabalhar sem procurar o primeiro lugar. Amém.', 'Africano, recusou ser arcebispo e ensinou quase quarenta anos em Cantuária.', 'A humildade de quem ensina'),
  'fr': ('Saint Adrien de Cantorbéry', 'Abbé et maître, né en Afrique', 'Aujourd’hui, enseigne patiemment ce que tu sais à qui veut l’apprendre.', 'Saint Adrien, bénis les maîtres et les élèves et apprends-nous à travailler sans chercher la première place. Amen.', 'Africain, il refusa d’être archevêque et enseigna près de quarante ans à Cantorbéry.', 'L’humilité de celui qui enseigne'),
  'de': ('Heiliger Hadrian von Canterbury', 'Abt und Lehrer, geboren in Afrika', 'Bring heute geduldig jemandem etwas bei, der es lernen will.', 'Heiliger Hadrian, segne Lehrer und Schüler und lehre uns, ohne den ersten Platz zu suchen zu arbeiten. Amen.', 'Der Afrikaner lehnte das Erzbischofsamt ab und lehrte fast vierzig Jahre in Canterbury.', 'Die Demut des Lehrers'),
  'la': ('Sanctus Hadrianus Cantuariensis', 'Abbas et magister, natione Afer', 'Hodie aliquem patienter doce.', 'Sancte Hadriane, benedic magistris et discipulis. Amen.', '«Vir natione Afer», ut Beda scribit.', 'Humilitas docentis')},
 'bookShort': ('Historia ecclesiastica gentis Anglorum', 'S. Beda Venerabilis'),
 'names': {'la': 'Hadrianus', 'es': 'Adriano', 'it': 'Adriano', 'pt': 'Adriano', 'fr': 'Adrien', 'en': 'Hadrian', 'de': 'Hadrian', 'pl': 'Hadrian', 'tl': 'Adriano', 'sw': 'Adriano'},
 'feast': k('9 de enero', 'January 9', '9 gennaio', '9 de janeiro', '9 janvier', '9. Januar', 'Die IX Ianuarii'),
 'places': [
  {'lat': 40.8518, 'lon': 14.2681, 'year': 's. VII', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cerca de Nápoles', 'Abad de un monasterio; rechaza ser arzobispo.'), ('en', 'Near Naples', 'Abbot of a monastery; declines to be archbishop.'), ('it', 'Presso Napoli', 'Abate di un monastero.'), ('pt', 'Perto de Nápoles', 'Abade de um mosteiro.'), ('fr', 'Près de Naples', 'Abbé d’un monastère.'), ('de', 'Bei Neapel', 'Abt eines Klosters.'), ('la', 'Prope Neapolim', 'Abbas monasterii.')]}},
  {'lat': 51.2802, 'lon': 1.0789, 'year': '669', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Canterbury', 'Abad y maestro durante casi cuarenta años.'), ('en', 'Canterbury', 'Abbot and teacher for nearly forty years.'), ('it', 'Canterbury', 'Abate e maestro.'), ('pt', 'Cantuária', 'Abade e mestre.'), ('fr', 'Cantorbéry', 'Abbé et maître.'), ('de', 'Canterbury', 'Abt und Lehrer.'), ('la', 'Cantuaria', 'Abbas et magister.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Adriano', 'lead': 'El primer poema cristiano en inglés antiguo, nacido en la Inglaterra de su tiempo, el Trisagio griego de la lengua que él enseñaba, y el himno latino de los santos confesores.'},
                'en': {'title': 'Music for Saint Hadrian', 'lead': 'The first Christian poem in Old English, born in the England of his time, the Greek Trisagion in the language he taught, and the Latin hymn of holy confessors.'}},
 'hymns': [
  {'title': 'Himno de Cædmon', 'lang': 'ang', 'sub': k('Inglés antiguo, siglo VII', 'Old English, 7th century', 'Inglese antico, VII secolo', 'Inglês antigo, século VII', 'Vieil anglais, VIIᵉ siècle', 'Altenglisch, 7. Jh.', 'Anglice antiqua'),
   'note': k('Beda cuenta que Cædmon, un pastor sin estudios, recibió en sueños este canto a Dios creador. Es de la misma época en que Adriano enseñaba en Canterbury.', 'Bede tells that Cædmon, an unlettered herdsman, received this song to God the Creator in a dream. It dates from the same time Hadrian was teaching in Canterbury.', '', '', '', '', ''),
   'listen': [listen('Medieval Tales in Performance', 'chant', 'https://www.youtube.com/watch?v=Lg4mg7q4bSQ')]},
  {'title': 'Agios o Theos', 'lang': 'grc', 'sub': k('Trisagio, himno griego antiguo', 'Trisagion, ancient Greek hymn', 'Trisagio, inno greco antico', 'Triságio, hino grego antigo', 'Trisagion, hymne grec ancien', 'Trishagion, altgriechischer Hymnus', 'Trisagion'),
   'note': k('«Santo Dios, santo fuerte, santo inmortal, ten piedad de nosotros»: un himno en griego, la lengua que Adriano enseñaba a los jóvenes ingleses.', '“Holy God, holy mighty, holy immortal, have mercy on us”: a hymn in Greek, the language Hadrian taught young Englishmen.', '', '', '', '', ''),
   'listen': [listen('Schola Albertinum', 'chant', 'https://www.youtube.com/watch?v=rlOhYSbuly0')]},
  {'title': 'Iste confessor', 'lang': 'la', 'sub': k('Himno gregoriano de los santos confesores', 'Gregorian hymn of holy confessors', 'Inno gregoriano dei confessori', 'Hino gregoriano dos confessores', 'Hymne grégorienne des confesseurs', 'Gregorianischer Hymnus der Bekenner', 'Hymnus de confessoribus'),
   'note': k('El himno con que la liturgia latina celebra a los santos pastores y maestros que dieron testimonio con su vida.', 'The hymn with which the Latin liturgy celebrates holy pastors and teachers who bore witness with their lives.', '', '', '', '', ''),
   'listen': [listen('Pieter Stevens', 'chant', 'https://www.youtube.com/watch?v=bfMy8JDl6Hg')]}],
 'playlistLabel': k('San Adriano: escucha las tres piezas seguidas', 'Saint Hadrian: play all three pieces', 'Sant’Adriano: ascolta tutti i brani', 'Santo Adriano: ouve todas as peças', 'Saint Adrien : écoute les trois pièces', 'Heiliger Hadrian: alle Stücke anhören', 'S. Hadrianus: omnia audi'),
 'bookDeep': {'links': [GUT | {'lang': 'en'}, FOR | {'lang': 'en'}, B16 | {'lang': 'es'}],
  'es': {'title': 'Historia eclesiástica del pueblo de los anglos, de San Beda', 'paras': [
   'San Beda el Venerable terminó su Historia eclesiástica en el año 731, en el monasterio de Jarrow, en el norte de Inglaterra. Es la principal fuente sobre cómo llegó y creció la fe cristiana entre los ingleses.',
   'Beda escribió para su pueblo, que se había hecho cristiano hacía poco más de un siglo. Quería que conocieran a quienes les habían llevado el Evangelio y que aprendieran de su ejemplo. Por eso cuidó mucho de citar sus fuentes, algo poco común en su época.',
   'La idea central es que Dios guía la historia de los pueblos, y que la fe llega por medio de personas concretas: misioneros, reyes, monjes, maestros, como Teodoro y Adriano.',
   'La obra tiene cinco libros. En el cuarto, Beda cuenta la llegada de Teodoro y de Adriano a Canterbury, su escuela y el fruto que dio. Benedicto XVI dedicó a Beda una catequesis y recordó que es llamado padre de la historia inglesa.',
   'Siguen sirviendo dos ideas: que la fe se transmite de persona a persona, y que una buena escuela puede cambiar a todo un pueblo durante generaciones.',
   'Para un cuarto de hora, lee los capítulos 1 y 2 del libro cuarto, sobre Teodoro y Adriano. El texto inglés está gratis en Project Gutenberg y en el Medieval Sourcebook de Fordham; en español, la catequesis de Benedicto XVI resume la vida y la obra de Beda.']},
  'en': {'title': 'Ecclesiastical History of the English People, by Saint Bede', 'paras': [
   'Saint Bede the Venerable finished his Ecclesiastical History in 731, at the monastery of Jarrow in northern England. It is the main source on how the Christian faith came to and grew among the English.',
   'Bede wrote for his people, who had become Christian only a little over a century before. He wanted them to know those who had brought them the Gospel and to learn from their example. That is why he took great care to name his sources, something unusual in his time.',
   'The central idea is that God guides the history of peoples, and that faith arrives through concrete people: missionaries, kings, monks and teachers, like Theodore and Hadrian.',
   'The work has five books. In the fourth, Bede tells of Theodore and Hadrian’s arrival in Canterbury, their school and the fruit it bore: scholars “as well versed in the Greek and Latin tongues as in their own.”',
   'Two ideas still help: that faith is passed on from person to person, and that a good school can change a whole people for generations.',
   'For a quarter of an hour, read chapters 1 and 2 of book four, on Theodore and Hadrian. The English text is free on Project Gutenberg and in Fordham’s Medieval Sourcebook.']}}}

if __name__ == '__main__':
    build(D)
