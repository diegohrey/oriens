import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2026/12/31.html'}
NA = {'label': 'Augustine · Confessions, Book XI (New Advent)', 'url': 'https://www.newadvent.org/fathers/110111.htm'}

AM = ('Señor, / se acaba el año / y venimos a darte gracias. // '
      'Gracias por cada amanecer, / por los que nos acompañaron, / por lo que aprendimos / incluso en lo difícil. // '
      'Gracias por la mesa compartida, / por el trabajo, / por la salud que tuvimos / y por la fuerza que nos diste cuando faltó. // '
      'Te dejamos lo que no salió bien / y te pedimos perdón. / Y perdonamos también / a quien nos hizo daño este año. // '
      'Ponemos en tus manos a los que partieron / y a los que hoy están lejos. / Bendice el año que empieza: / que sea un año de paz para Colombia / y para el mundo entero. // '
      'San Silvestre, / ruega por nosotros / para que empecemos el nuevo año / en paz. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Es el último sol del año. // '
      'San Agustín se preguntaba qué es el tiempo, / y encontró que todo tiempo está en las manos de Dios. // '
      'Entregamos este año / con lo bueno y lo difícil. / Lo que no entendimos, / Dios lo entiende. // '
      'Esta noche no hay prisa: / da gracias antes de los abrazos / y bendice a los tuyos. / Piensa en quien pasa esta noche solo / y llévalo en tu oración. // '
      'Que la medianoche nos encuentre en paz / y abrazando a los nuestros. // Amén.')
PR_EN = ('Lord, the year is ending and we come to thank you. Thank you for every sunrise, for those who walked with us, for what we learned even in hard times. '
         'Thank you for the shared table, for work, for the health we had and for the strength you gave us when it was lacking. We leave with you what did not go well '
         'and ask your forgiveness. And we also forgive those who hurt us this year. We place in your hands those who have gone home to you and those who are far away today. Bless the year that begins: may it be a year of peace for Colombia and for the whole world. '
         'Saint Sylvester, pray for us, that we may begin the new year in peace. Amen.')

D = {'date': '2026-12-31', 'slug': 'san-silvestre', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Silvestre I', 'title': 'Papa · último día del año', 'am': AM, 'pm': PM,
  'liturgy': 'Séptimo día de la Octava de Navidad · memoria libre de San Silvestre I, papa',
  'virtue': 'La gratitud que cierra bien un año',
  'gesture': 'Hoy escribe tres cosas por las que das gracias este año y léelas en voz alta antes de la medianoche.',
  'life': ['Silvestre fue obispo de Roma de 314 a 335, en los años en que la Iglesia salía de las persecuciones. Poco antes, en 313, el emperador Constantino había dado libertad a los cristianos para practicar su fe.',
           'Durante su pontificado se reunió el Concilio de Nicea (325), que proclamó que el Hijo es de la misma naturaleza que el Padre, como rezamos en el Credo. Silvestre envió representantes, y en Roma se levantaron las primeras grandes basílicas, como la de Letrán.',
           'Partió a la casa del Padre el 31 de diciembre de 335 y fue sepultado en la catacumba de Priscila, en la vía Salaria. Fue de los primeros santos venerados en Roma sin haber sido mártir.',
           'Por caer su fiesta el último día del año, en muchos países el 31 de diciembre se llama «San Silvestre». La Iglesia nos invita hoy a terminar el año como empieza la Navidad: dando gracias y poniendo el tiempo en manos de Dios.'],
  'facts': ['Fue papa de 314 a 335, uno de los pontificados más largos de los primeros siglos.', 'Durante su pontificado se celebró el Concilio de Nicea, en el año 325.', 'Fue sepultado en la catacumba de Priscila, en Roma.'],
  'book': {'title': 'Confesiones, libro XI', 'author': 'San Agustín, hacia 400', 'quote': '', 'cite': '', 'note': 'En el libro XI de sus Confesiones, San Agustín se pregunta qué es el tiempo y descubre que solo en Dios, que es eterno, el tiempo encuentra sentido.'},
  'sources': [EV, NA],
  'nameNote': '«Silvestre» viene del latín silvester, «del bosque», de silva, «selva».'},
 'en': {'name': 'Saint Sylvester I', 'title': 'Pope · last day of the year', 'prayer': PR_EN,
  'liturgy': 'Seventh day of the Christmas Octave · optional memorial of Saint Sylvester I, pope',
  'virtue': 'The gratitude that closes a year well',
  'gesture': 'Today write three things you are thankful for this year and read them aloud before midnight.',
  'life': ['Sylvester was bishop of Rome from 314 to 335, in the years when the Church was emerging from persecution. Shortly before, in 313, the emperor Constantine had given Christians freedom to practice their faith.',
           'During his pontificate the Council of Nicaea (325) met and proclaimed that the Son is of the same nature as the Father, as we pray in the Creed. Sylvester sent representatives, and in Rome the first great basilicas rose, such as the Lateran.',
           'He went home to the Father on December 31, 335 and was buried in the catacomb of Priscilla on the Via Salaria. He was among the first saints venerated in Rome without having been a martyr.',
           'Because his feast falls on the last day of the year, in many countries December 31 is called “Saint Sylvester.” Today the Church invites us to end the year the way Christmas begins: giving thanks and placing time in God’s hands.'],
  'facts': ['He was pope from 314 to 335, one of the longest pontificates of the early centuries.', 'The Council of Nicaea was held during his pontificate, in 325.', 'He was buried in the catacomb of Priscilla in Rome.'],
  'book': {'title': 'Confessions, Book XI', 'author': 'Saint Augustine, around 400', 'quote': 'If no one ask of me, I know; if I wish to explain to him who asks, I know not.', 'cite': 'Confessions XI, 14, 17 (tr. Pilkington)', 'note': 'In Book XI of his Confessions, Saint Augustine asks what time is and discovers that only in God, who is eternal, does time find its meaning.'},
  'sources': [NA],
  'nameNote': '“Sylvester” comes from the Latin silvester, “of the forest,” from silva, “woods.”'},
 'short': {
  'it': ('San Silvestro I', 'Papa · ultimo giorno dell’anno', 'Oggi scrivi tre motivi per cui ringrazi quest’anno.', 'Signore, finisce l’anno e veniamo a ringraziarti. San Silvestro, prega per noi perché iniziamo il nuovo anno in pace. Amen.', 'Vescovo di Roma dal 314 al 335, al tempo del Concilio di Nicea.', 'La gratitudine che chiude bene un anno'),
  'pt': ('São Silvestre I', 'Papa · último dia do ano', 'Hoje escreve três coisas pelas quais agradeces este ano.', 'Senhor, acaba o ano e vimos agradecer-te. São Silvestre, roga por nós para que comecemos o ano novo em paz. Amém.', 'Bispo de Roma de 314 a 335, no tempo do Concílio de Niceia.', 'A gratidão que fecha bem um ano'),
  'fr': ('Saint Sylvestre Iᵉʳ', 'Pape · dernier jour de l’année', 'Aujourd’hui, écris trois choses pour lesquelles tu rends grâce cette année.', 'Seigneur, l’année s’achève et nous venons te rendre grâce. Saint Sylvestre, prie pour nous afin que nous commencions l’année nouvelle dans la paix. Amen.', 'Évêque de Rome de 314 à 335, au temps du concile de Nicée.', 'La gratitude qui clôt bien une année'),
  'de': ('Heiliger Silvester I.', 'Papst · letzter Tag des Jahres', 'Schreib heute drei Dinge auf, für die du in diesem Jahr dankst.', 'Herr, das Jahr geht zu Ende, und wir kommen, um dir zu danken. Heiliger Silvester, bitte für uns, dass wir das neue Jahr in Frieden beginnen. Amen.', 'Bischof von Rom von 314 bis 335, zur Zeit des Konzils von Nizäa.', 'Die Dankbarkeit, die ein Jahr gut abschließt'),
  'la': ('Sanctus Silvester I', 'Papa · ultimus dies anni', 'Hodie tres res scribe pro quibus gratias agis.', 'Domine, annus finitur et venimus gratias tibi agere. Sancte Silvester, ora pro nobis ut novum annum in pace incipiamus. Amen.', 'Episcopus Romanus ab anno CCCXIV ad CCCXXXV.', 'Gratia quae annum bene claudit')},
 'bookShort': ('Confessiones XI', 'S. Augustinus'),
 'names': {'la': 'Silvester', 'es': 'Silvestre', 'it': 'Silvestro', 'pt': 'Silvestre', 'fr': 'Sylvestre', 'en': 'Sylvester', 'de': 'Silvester', 'pl': 'Sylwester', 'tl': 'Silvestre', 'sw': 'Silvesta'},
 'feast': k('31 de diciembre', 'December 31', '31 dicembre', '31 de dezembro', '31 décembre', '31. Dezember', 'Die XXXI Decembris'),
 'places': [{'lat': 41.9264, 'lon': 12.5098, 'year': '335', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Obispo de Roma de 314 a 335; descansa en la catacumba de Priscila.'), ('en', 'Rome', 'Bishop of Rome from 314 to 335; rests in the catacomb of Priscilla.'),
    ('it', 'Roma', 'Vescovo di Roma dal 314 al 335.'), ('pt', 'Roma', 'Bispo de Roma de 314 a 335.'), ('fr', 'Rome', 'Évêque de Rome de 314 à 335.'), ('de', 'Rom', 'Bischof von Rom von 314 bis 335.'), ('la', 'Roma', 'Episcopus Romanus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del último día del año', 'lead': 'El Te Deum con que la Iglesia da gracias al terminar el año, en canto gregoriano y en la fanfarria de Charpentier, y el coral de Bach para despedir el año viejo.'},
                'en': {'title': 'Music for the last day of the year', 'lead': 'The Te Deum with which the Church gives thanks at year’s end, in Gregorian chant and in Charpentier’s fanfare, and Bach’s chorale for farewell to the old year.'}},
 'hymns': [M['2026-12-31'][0],
  {'title': 'Te Deum, H. 146 · Charpentier (Preludio)', 'lang': 'la', 'sub': k('Marc-Antoine Charpentier, hacia 1690', 'Marc-Antoine Charpentier, around 1690', 'Marc-Antoine Charpentier, 1690 circa', 'Marc-Antoine Charpentier, c. 1690', 'Marc-Antoine Charpentier, vers 1690', 'Marc-Antoine Charpentier, um 1690', 'M.-A. Charpentier, c. MDCXC'),
   'note': k('El preludio festivo del Te Deum del compositor francés: la música de acción de gracias más conocida del Barroco.', 'The festive prelude to the French composer’s Te Deum: the best-known thanksgiving music of the Baroque.', '', '', '', '', ''),
   'listen': [listen('Jakarta Sinfonietta', 'orchestra', 'https://www.youtube.com/watch?v=F0jf8pIreiQ')]},
  {'title': 'Das alte Jahr vergangen ist, BWV 614 · Bach', 'lang': 'de', 'sub': k('Coral para órgano del Orgelbüchlein', 'Organ chorale from the Orgelbüchlein', 'Corale per organo dall’Orgelbüchlein', 'Coral para órgão do Orgelbüchlein', 'Choral pour orgue de l’Orgelbüchlein', 'Choralvorspiel aus dem Orgelbüchlein', 'Choralis pro organo'),
   'note': k('«El año viejo ha pasado»: Bach escribió este coral breve y recogido para despedir el año dando gracias a Dios.', '“The old year has passed away”: Bach wrote this short, prayerful chorale to say farewell to the year with thanks to God.', '', '', '', '', ''),
   'listen': [listen('Silva Manfrè', 'organ', 'https://www.youtube.com/watch?v=Ipk-lijQ59A')]}],
 'playlistLabel': k('Fin de año: escucha las tres piezas seguidas', 'Year’s end: play all three pieces', 'Fine anno: ascolta tutti i brani', 'Fim de ano: ouve todas as peças', 'Fin d’année : écoute les trois pièces', 'Jahresende: alle Stücke anhören', 'Finis anni: omnia audi'),
 'bookDeep': {'links': [
   NA | {'lang': 'en'},
   {'label': 'Confesiones · texto en español (augustinus.it)', 'lang': 'es', 'url': 'https://www.augustinus.it/spagnolo/confessioni/index2.htm'}],
  'es': {'title': 'Confesiones, libro XI, de San Agustín', 'paras': [
   'Las Confesiones son el libro más conocido de San Agustín, obispo de Hipona, en el norte de África. Las escribió hacia el año 400, unos diez años después de su conversión: son una larga oración en la que cuenta su vida a Dios y le da gracias.',
   'Los primeros nueve libros narran su historia: su infancia, su juventud inquieta, la oración de su madre Mónica y su conversión en un jardín de Milán. Los últimos libros dejan de contar y empiezan a pensar: sobre la memoria, el tiempo y la creación.',
   'El libro XI es una meditación sobre el tiempo. Agustín se pregunta qué es el tiempo y confiesa que, si nadie se lo pregunta, lo sabe, pero si quiere explicarlo, ya no lo sabe. El pasado ya no es, el futuro todavía no es, y el presente pasa en un instante.',
   'Está hecho como un diálogo con Dios. Agustín no escribe un tratado frío: pregunta, duda, reza y vuelve a preguntar. Al final descubre que el tiempo vive en el alma, en la memoria, la atención y la espera, y que solo Dios está fuera del tiempo y lo sostiene.',
   'Dos ideas siguen sirviendo: que no somos dueños del tiempo, sino que lo recibimos como un regalo; y que vivir bien es recoger el pasado con gratitud y esperar el futuro con confianza en Dios.',
   'Encaja con el último día del año porque hoy todos pensamos en el tiempo que se va. Para un cuarto de hora, lee los capítulos 14 a 20 del libro XI, donde aparece la famosa pregunta «¿Qué es, pues, el tiempo?». Se puede leer gratis en español y en inglés.']},
  'en': {'title': 'Confessions, Book XI, by Saint Augustine', 'paras': [
   'The Confessions is the best-known book of Saint Augustine, bishop of Hippo in North Africa. He wrote it around the year 400, some ten years after his conversion: it is a long prayer in which he tells his life to God and thanks him.',
   'The first nine books tell his story: his childhood, his restless youth, the prayer of his mother Monica and his conversion in a garden in Milan. The last books stop narrating and begin to reflect: on memory, time and creation.',
   'Book XI is a meditation on time. Augustine asks what time is and confesses: “If no one ask of me, I know; if I wish to explain to him who asks, I know not.” The past no longer is, the future is not yet, and the present passes in an instant.',
   'It is written as a dialogue with God. Augustine does not write a cold treatise: he asks, doubts, prays and asks again. In the end he discovers that time lives in the soul, in memory, attention and expectation, and that only God stands outside time and holds it.',
   'Two ideas still help: that we are not masters of time but receive it as a gift; and that living well means gathering up the past with gratitude and awaiting the future with trust in God.',
   'It fits the last day of the year because today we all think about the time that is passing. For a quarter of an hour, read chapters 14 to 20 of Book XI, where the famous question “What, then, is time?” appears. It can be read free in English and Spanish.']}}}

if __name__ == '__main__':
    build(D)
