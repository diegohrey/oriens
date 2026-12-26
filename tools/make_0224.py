import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 24 de febrero de 2027: miércoles de la II semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-24'}
VN = {'label': 'Vatican News · Santos del 24 de febrero: San Evecio y San Pedro, mártires', 'url': 'https://www.vaticannews.va/es/santos/02/24.html'}
EU = {'label': 'Eusebio de Cesarea · Historia eclesiástica, libro VIII (New Advent, en inglés)', 'url': 'https://www.newadvent.org/fathers/250108.htm'}
EUEN = {'label': 'Eusebius of Caesarea · Church History, Book VIII (New Advent)', 'url': EU['url']}

AM = ('San Evecio y San Pedro, / cristianos de Nicomedia, / en tiempos del emperador Diocleciano. // '
      'Cuando el emperador ordenó derribar las iglesias / y quemar los libros santos, / Evecio, hombre importante de la ciudad, / arrancó en público el edicto / y no tuvo miedo de decir que era de Cristo. // '
      'Pedro era un servidor del palacio. / Le pidieron que ofreciera sacrificios a los ídolos, / y él se mantuvo firme, / fiel a su nombre de piedra. // '
      'Hoy Jesús nos dice: / el que quiera ser grande entre ustedes, / que sea su servidor, / como el Hijo del hombre, / que no vino a ser servido, / sino a servir. // '
      'Señor, / danos valor para no avergonzarnos de ti / y humildad para servir sin buscar aplausos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / yo confío en ti, Señor, / tú eres mi Dios. / En tus manos están mis días. // '
      'Esta noche, / antes de dormir, / pon en las manos de Dios lo que hoy te preocupa. / Y recuerda a alguien que te sirvió hoy sin que lo notaras: / la persona que cocinó, / la que limpió, / la que te esperó. / Dale gracias a Dios por ella. // '
      'San Evecio y San Pedro, / rueguen por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Euethius and Saint Peter, Christians of Nicomedia in the time of the emperor Diocletian. When the emperor ordered the churches pulled down and the holy books burned, Euethius, a man of standing in the city, tore down the edict in public and was not afraid to say that he belonged to Christ. '
         'Peter was a servant of the palace. They asked him to offer sacrifice to the idols, and he stood firm, true to his name of rock. Today Jesus tells us: whoever wishes to be great among you must be your servant, like the Son of Man, who came not to be served but to serve. '
         'Lord, give us courage not to be ashamed of you, and humility to serve without seeking applause. Amen.')

D = {'date': '2027-02-24', 'slug': 'san-evecio-y-san-pedro-de-nicomedia', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Evecio y San Pedro de Nicomedia', 'title': 'Mártires', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la II semana de Cuaresma · Martirologio: San Evecio y San Pedro, mártires de Nicomedia · Jer 18,18-20; Sal 31; Mt 20,17-28',
  'virtue': 'El valor humilde',
  'gesture': 'Hoy haz un servicio escondido a alguien de tu casa.',
  'life': ['A comienzos del siglo IV Nicomedia, en Asia Menor, era la ciudad donde vivía el emperador Diocleciano. En el año 303 se publicó allí el primer edicto de la gran persecución: mandaba derribar las iglesias, quemar las Escrituras y quitar sus cargos a los cristianos.',
           'Eusebio de Cesarea, que vivió aquellos años, cuenta que en cuanto se publicó el edicto en Nicomedia, un cristiano muy honrado por sus cargos lo arrancó y lo rompió en público, mientras dos de los emperadores estaban en la ciudad. Lo detuvieron, y él conservó el ánimo alegre y sereno hasta el final. La tradición le da el nombre de Evecio.',
           'Eusebio cuenta también de Pedro, uno de los servidores del palacio. Lo llevaron ante las autoridades y le mandaron ofrecer sacrificios a los dioses. Él se negó y se mantuvo firme en su propósito. Eusebio dice que fue digno de su nombre, porque se llamaba Pedro, «piedra».',
           'Con ellos dieron la vida por Cristo muchos otros cristianos de Nicomedia, entre ellos servidores del palacio y el obispo Antimo. Diez años después, en el 313, la Iglesia recibió la libertad. La Iglesia recuerda a Evecio y a Pedro el 24 de febrero.'],
  'facts': ['El edicto de Nicomedia del año 303 abrió la última gran persecución del imperio romano.', 'Eusebio de Cesarea fue testigo de aquella persecución y la contó en su Historia eclesiástica.', 'Pedro, servidor del palacio, se negó a sacrificar a los ídolos.'],
  'book': {'title': 'Historia eclesiástica, libro VIII', 'author': 'Eusebio de Cesarea, siglo IV', 'quote': 'Era digno de su nombre, porque se llamaba Pedro.', 'cite': 'Historia eclesiástica, VIII, 6', 'note': 'El libro en que Eusebio, testigo de los hechos, cuenta la gran persecución de Diocleciano y la fortaleza de los mártires.'},
  'sources': [EV, VN, EU],
  'nameNote': '«Pedro» significa «piedra», el nombre que Jesús dio a Simón. «Evecio» es un nombre de origen griego.'},
 'en': {'name': 'Saints Euethius and Peter of Nicomedia', 'title': 'Martyrs', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Second Week of Lent · Roman Martyrology: Saints Euethius and Peter, martyrs of Nicomedia · Jer 18:18-20; Ps 31; Mt 20:17-28',
  'virtue': 'Humble courage',
  'gesture': 'Today do a hidden service for someone at home.',
  'life': ['At the start of the fourth century Nicomedia, in Asia Minor, was the city where the emperor Diocletian lived. In the year 303 the first edict of the great persecution was published there: it ordered the churches pulled down, the Scriptures burned and Christians stripped of their offices.',
           'Eusebius of Caesarea, who lived through those years, tells that as soon as the edict was posted in Nicomedia, a Christian highly honored for his offices tore it down and ripped it up in public, while two of the emperors were in the city. He was arrested, and kept his spirit cheerful and calm to the end. Tradition gives him the name Euethius.',
           'Eusebius also tells of Peter, one of the servants of the palace. He was brought before the authorities and ordered to offer sacrifice to the gods. He refused and held firm in his purpose. Eusebius says he was worthy of his name, for he was called Peter, “rock.”',
           'With them many other Christians of Nicomedia gave their lives for Christ, among them servants of the palace and the bishop Anthimus. Ten years later, in 313, the Church received freedom. The Church remembers Euethius and Peter on February 24.'],
  'facts': ['The edict of Nicomedia of 303 opened the last great persecution of the Roman Empire.', 'Eusebius of Caesarea witnessed that persecution and told of it in his Church History.', 'Peter, a servant of the palace, refused to sacrifice to the idols.'],
  'book': {'title': 'Church History, Book VIII', 'author': 'Eusebius of Caesarea, 4th century', 'quote': '', 'cite': '', 'note': 'The book in which Eusebius, an eyewitness, tells of Diocletian’s great persecution and the strength of the martyrs.'},
  'sources': [VN, EUEN],
  'nameNote': '“Peter” means “rock,” the name Jesus gave to Simon. “Euethius” is a name of Greek origin.'},
 'namesTitle': {'es': 'Qué significa «mártir»', 'la': 'Quid significet «martyr»', 'en': 'What “martyr” means', 'it': 'Che cosa significa «martire»', 'pt': 'O que significa «mártir»', 'fr': 'Ce que signifie « martyr »', 'de': 'Was „Märtyrer“ bedeutet', 'pl': 'Co znaczy „męczennik”', 'tl': 'Ano ang kahulugan ng «martir»', 'sw': 'Maana ya «shahidi»'},
 'short': {
  'it': ('Santi Evezio e Pietro di Nicomedia', 'Martiri', 'Oggi fai un servizio nascosto a qualcuno di casa.', 'Santi Evezio e Pietro, pregate per noi. Amen.', 'Martiri della persecuzione di Diocleziano.', 'Il coraggio umile'),
  'pt': ('Santos Evécio e Pedro de Nicomédia', 'Mártires', 'Hoje faz um serviço escondido a alguém da tua casa.', 'Santos Evécio e Pedro, rogai por nós. Amém.', 'Mártires da perseguição de Diocleciano.', 'A coragem humilde'),
  'fr': ('Saints Évèce et Pierre de Nicomédie', 'Martyrs', 'Aujourd’hui, rends un service caché à quelqu’un de ta maison.', 'Saints Évèce et Pierre, priez pour nous. Amen.', 'Martyrs de la persécution de Dioclétien.', 'Le courage humble'),
  'de': ('Heilige Euethius und Petrus von Nikomedien', 'Märtyrer', 'Tu heute jemandem zu Hause einen verborgenen Dienst.', 'Heilige Euethius und Petrus, bittet für uns. Amen.', 'Märtyrer der Verfolgung unter Diokletian.', 'Demütiger Mut'),
  'la': ('Sancti Euethius et Petrus Nicomedienses', 'Martyres', 'Hodie alicui domi occultum servitium praesta.', 'Sancti Euethi et Petre, orate pro nobis. Amen.', 'Martyres persecutionis Diocletiani.', 'Fortitudo humilis')},
 'bookShort': ('Historia ecclesiastica VIII', 'Eusebius Caesariensis'),
 'names': {'la': 'Martyr', 'es': 'Mártir', 'it': 'Martire', 'pt': 'Mártir', 'fr': 'Martyr', 'en': 'Martyr', 'de': 'Märtyrer', 'pl': 'Męczennik', 'tl': 'Martir', 'sw': 'Shahidi'},
 'feast': k('24 de febrero', 'February 24', '24 febbraio', '24 de fevereiro', '24 février', '24. Februar', 'VI Kalendas Martias'),
 'places': [
  {'lat': 40.7654, 'lon': 29.9408, 'year': '303', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nicomedia, hoy Izmit', 'Allí se publicó el edicto de Diocleciano.'), ('en', 'Nicomedia, today Izmit', 'Diocletian’s edict was published here.'), ('it', 'Nicomedia', 'Editto di Diocleziano.'), ('pt', 'Nicomédia', 'Édito de Diocleciano.'), ('fr', 'Nicomédie', 'Édit de Dioclétien.'), ('de', 'Nikomedien', 'Edikt Diokletians.'), ('la', 'Nicomedia', 'Edictum Diocletiani.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Evecio y San Pedro', 'lead': '«In manus tuas», con las palabras del salmo de hoy, «en tus manos encomiendo mi espíritu», en la música de Thomas Tallis, el himno de la Pasión «Pange lingua gloriosi proelium certaminis», y el «Ubi caritas» de Duruflé, sobre el amor que sirve.'},
                'en': {'title': 'Music for Saints Euethius and Peter', 'lead': '“In manus tuas,” with the words of today’s psalm, “into your hands I commend my spirit,” set by Thomas Tallis, the Passion hymn “Pange lingua gloriosi proelium certaminis,” and Duruflé’s “Ubi caritas,” on the love that serves.'}},
 'hymns': [
  {'title': 'In manus tuas · Tallis', 'lang': 'la', 'sub': k('Responsorio de Completas', 'Compline responsory', 'Responsorio di Compieta', 'Responsório de Completas', 'Répons de Complies', 'Responsorium der Komplet', 'Responsorium'),
   'note': k('«En tus manos, Señor, encomiendo mi espíritu»: las palabras del salmo 31 de hoy, que Jesús rezó en la cruz, en la música del inglés Thomas Tallis.', '“Into your hands, O Lord, I commend my spirit”: the words of today’s Psalm 31, which Jesus prayed on the cross, set by the Englishman Thomas Tallis.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars · Peter Phillips', 'polyphony', 'https://www.youtube.com/watch?v=eeRE1rvX3gE')]},
  {'title': 'Pange lingua gloriosi proelium certaminis', 'lang': 'la', 'sub': k('Himno de la Pasión', 'Passion hymn', 'Inno della Passione', 'Hino da Paixão', 'Hymne de la Passion', 'Passionshymnus', 'Hymnus'),
   'note': k('«Canta, lengua, el combate glorioso»: el himno de la cruz que la Iglesia canta en Cuaresma, mientras Jesús anuncia hoy su Pasión.', '“Sing, my tongue, the glorious battle”: the hymn of the cross the Church sings in Lent, as Jesus foretells his Passion today.', '', '', '', '', ''),
   'listen': [listen('Heber Almeida', 'chant', 'https://www.youtube.com/watch?v=_Us5sPg2SOM')]},
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Motete', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: el canto del Jueves Santo, cuando Jesús lava los pies a sus discípulos, el gesto del que vino a servir.', '“Where charity and love are, there is God”: the song of Holy Thursday, when Jesus washes his disciples’ feet, the gesture of the one who came to serve.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]}],
 'playlistLabel': k('San Evecio y San Pedro: escucha las tres piezas seguidas', 'Saints Euethius and Peter: play all three pieces', 'Santi Evezio e Pietro: ascolta tutti i brani', 'Santos Evécio e Pedro: ouve todas as peças', 'Saints Évèce et Pierre : écoute les trois pièces', 'Heilige Euethius und Petrus: alle Stücke anhören', 'Sancti Euethius et Petrus: omnia audi'),
 'bookDeep': {'links': [EU | {'lang': 'en'}],
  'es': {'title': 'Historia eclesiástica, libro VIII', 'paras': [
   'Eusebio fue obispo de Cesarea, en Palestina, y vivió entre los siglos III y IV. Su Historia eclesiástica, en diez libros, es la primera gran historia de la Iglesia, desde los apóstoles hasta su propio tiempo.',
   'El libro octavo es especial, porque Eusebio cuenta lo que vio. Empieza recordando los años de paz antes de la persecución, cuando los cristianos ocupaban cargos en el gobierno y hasta en la casa del emperador, y se construían iglesias grandes.',
   'Con sinceridad reconoce que en esa paz muchos cristianos se volvieron tibios y hubo envidias entre ellos, y ve en la persecución una prueba para purificar a la Iglesia.',
   'Después cuenta los edictos: derribar las iglesias, quemar las Escrituras, encarcelar a los obispos. Y narra cómo respondieron los cristianos: unos firmes, otros débiles por el miedo. Los soldados fueron los primeros en dejar sus cargos antes que negar la fe.',
   'Los capítulos quinto y sexto hablan de Nicomedia: del hombre que arrancó el edicto, y de los servidores del palacio, Pedro, Doroteo y Gorgonio, que prefirieron perderlo todo antes que dejar a Cristo.',
   'Leído en Cuaresma, el libro anima a no avergonzarse de Cristo, y a la vez enseña a no juzgar con dureza a los débiles, porque la fuerza viene de Dios.',
   'El texto está gratis en New Advent, en inglés. El libro octavo se lee en media hora.']},
  'en': {'title': 'Church History, Book VIII', 'paras': [
   'Eusebius was bishop of Caesarea, in Palestine, and lived in the third and fourth centuries. His Church History, in ten books, is the first great history of the Church, from the apostles to his own day.',
   'The eighth book is special, because Eusebius tells what he saw. It begins by recalling the years of peace before the persecution, when Christians held government posts and even served in the emperor’s household, and large churches were built.',
   'He honestly admits that in that peace many Christians grew lukewarm and there was envy among them, and he sees the persecution as a test to purify the Church.',
   'Then he tells of the edicts: pull down the churches, burn the Scriptures, imprison the bishops. And he narrates how Christians responded: some firm, others weak with fear. The soldiers were the first to give up their posts rather than deny the faith.',
   'Chapters five and six speak of Nicomedia: of the man who tore down the edict, and of the servants of the palace, Peter, Dorotheus and Gorgonius, who preferred to lose everything rather than leave Christ.',
   'Read in Lent, the book encourages us not to be ashamed of Christ, and at the same time teaches us not to judge the weak harshly, because strength comes from God.',
   'The text is free on New Advent. Book Eight can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
