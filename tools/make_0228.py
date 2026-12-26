import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 28 de febrero de 2027: III domingo de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-28'}
CIC = {'label': 'Catecismo de la Iglesia Católica · Los diez mandamientos, números 2052-2082 (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s2_sp.html'}
CICEN = {'label': 'Catechism of the Catholic Church · The Ten Commandments, 2052-2082 (vatican.va, in Spanish)', 'url': CIC['url']}
VN = {'label': 'Vatican News · Santos del 28 de febrero: San Román, abad', 'url': 'https://www.vaticannews.va/es/santos/02/28.html'}

AM = ('Señor Jesús, / hoy el Evangelio cuenta / que subiste a Jerusalén para la Pascua / y encontraste el templo lleno de vendedores. / Hiciste un látigo de cuerdas, / volcaste las mesas de los cambistas / y dijiste: / no conviertan en un mercado la casa de mi Padre. // '
      'Y hablaste de otro templo: / destruyan este templo, / y en tres días lo levantaré. / Hablabas de tu cuerpo, / que iba a resucitar. // '
      'En la primera lectura / Dios da a su pueblo los diez mandamientos, / camino de libertad. // '
      'Hoy recordamos también a San Román, / ermitaño de los montes del Jura, / que abrazó a los pobres enfermos. // '
      'Señor, / limpia el templo de nuestro corazón, / para que solo tú vivas en él. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / la ley del Señor es perfecta / y da descanso al alma. / Los mandatos del Señor son rectos / y alegran el corazón. / Son más deseables que el oro, / más dulces que la miel. // '
      'Esta noche, / antes de dormir, / repasa despacio los diez mandamientos. / Mira cuál te cuesta más / y pídele a Jesús que ordene tu corazón, / como ordenó el templo, / con paciencia y con amor. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Gospel tells how you went up to Jerusalem for the Passover and found the temple full of sellers. You made a whip of cords, overturned the money changers’ tables and said: do not make my Father’s house a marketplace. '
         'And you spoke of another temple: destroy this temple, and in three days I will raise it up. You were speaking of your body, which would rise. In the first reading God gives his people the Ten Commandments, a road to freedom. Today we also remember Saint Romanus, hermit of the Jura mountains, who embraced the sick poor. '
         'Lord, cleanse the temple of our heart, so that you alone may dwell there. Amen.')

D = {'date': '2027-02-28', 'slug': 'iii-domingo-de-cuaresma', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'III Domingo de Cuaresma', 'title': 'Jesús purifica el templo', 'am': AM, 'pm': PM,
  'liturgy': 'III Domingo de Cuaresma, ciclo B · Ex 20,1-17; Sal 19; 1 Cor 1,22-25; Jn 2,13-25',
  'virtue': 'Un corazón ordenado',
  'gesture': 'Hoy deja algo que te aparta de Dios.',
  'life': ['El tercer domingo de Cuaresma del ciclo B la Iglesia lee el Evangelio de San Juan sobre la purificación del templo. Cerca de la Pascua, Jesús sube a Jerusalén, encuentra en el templo vendedores de bueyes, ovejas y palomas y cambistas de monedas, hace un látigo de cuerdas, vuelca sus mesas y dice: «No conviertan en un mercado la casa de mi Padre».',
           'Cuando le piden una señal, responde: «Destruyan este templo, y en tres días lo levantaré». San Juan explica que hablaba del templo de su cuerpo, y que los discípulos lo entendieron después de la Resurrección.',
           'La primera lectura recuerda los diez mandamientos, que Dios dio a su pueblo en el Sinaí después de liberarlo de Egipto. San Pablo, en la segunda lectura, anuncia a Cristo crucificado, que parece locura, pero es fuerza y sabiduría de Dios.',
           'El 28 de febrero se recuerda a San Román, que en el siglo V se retiró a los montes del Jura, en la actual Francia, con una Biblia y unas herramientas. Su hermano Lupicino se le unió, y juntos fundaron el monasterio de Condat. La tradición recuerda que abrazó a dos leprosos pobres. Este año su memoria cede el lugar al domingo.'],
  'facts': ['San Juan pone la purificación del templo al comienzo de la vida pública de Jesús.', 'Los diez mandamientos aparecen dos veces en la Biblia: en el Éxodo y en el Deuteronomio.', 'Al tercer domingo de Cuaresma se le llamaba «Oculi», por la primera palabra de su canto de entrada.'],
  'book': {'title': 'Los diez mandamientos', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Maestro, ¿qué he de hacer yo de bueno para conseguir la vida eterna?', 'cite': 'Catecismo, 2052', 'note': 'La sección del Catecismo que explica los diez mandamientos a partir de la pregunta del joven rico a Jesús.'},
  'sources': [EV, CIC, VN],
  'nameNote': '«Templo» viene del latín templum, el espacio sagrado reservado a Dios. Jesús llama templo a su propio cuerpo.'},
 'en': {'name': 'Third Sunday of Lent', 'title': 'Jesus cleanses the temple', 'prayer': PR_EN,
  'liturgy': 'Third Sunday of Lent, Year B · Ex 20:1-17; Ps 19; 1 Cor 1:22-25; Jn 2:13-25',
  'virtue': 'An ordered heart',
  'gesture': 'Today let go of something that keeps you from God.',
  'life': ['On the Third Sunday of Lent in Year B the Church reads Saint John’s Gospel of the cleansing of the temple. Near the Passover, Jesus goes up to Jerusalem, finds in the temple sellers of oxen, sheep and doves and money changers, makes a whip of cords, overturns their tables and says: “Do not make my Father’s house a marketplace.”',
           'When they ask him for a sign, he answers: “Destroy this temple, and in three days I will raise it up.” Saint John explains that he was speaking of the temple of his body, and that the disciples understood after the Resurrection.',
           'The first reading recalls the Ten Commandments, which God gave his people at Sinai after freeing them from Egypt. Saint Paul, in the second reading, proclaims Christ crucified, who seems foolishness but is the power and wisdom of God.',
           'February 28 recalls Saint Romanus, who in the fifth century withdrew to the Jura mountains, in today’s France, with a Bible and some tools. His brother Lupicinus joined him, and together they founded the monastery of Condat. Tradition recalls that he embraced two poor lepers. This year his memorial gives way to the Sunday.'],
  'facts': ['Saint John places the cleansing of the temple at the start of Jesus’ public life.', 'The Ten Commandments appear twice in the Bible: in Exodus and in Deuteronomy.', 'The Third Sunday of Lent used to be called “Oculi,” from the first word of its entrance chant.'],
  'book': {'title': 'The Ten Commandments', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The section of the Catechism that explains the Ten Commandments, starting from the rich young man’s question to Jesus.'},
  'sources': [CICEN, VN],
  'nameNote': '“Temple” comes from the Latin templum, the sacred space set apart for God. Jesus calls his own body a temple.'},
 'namesTitle': {'es': 'Qué significa «templo»', 'la': 'Quid significet «templum»', 'en': 'What “temple” means', 'it': 'Che cosa significa «tempio»', 'pt': 'O que significa «templo»', 'fr': 'Ce que signifie « temple »', 'de': 'Was „Tempel“ bedeutet', 'pl': 'Co znaczy „świątynia”', 'tl': 'Ano ang kahulugan ng «templo»', 'sw': 'Maana ya «hekalu»'},
 'short': {
  'it': ('III Domenica di Quaresima', 'Gesù purifica il tempio', 'Oggi lascia qualcosa che ti allontana da Dio.', 'Signore, purifica il tempio del nostro cuore. Amen.', 'Gesù scaccia i venditori dal tempio.', 'Un cuore ordinato'),
  'pt': ('III Domingo da Quaresma', 'Jesus purifica o templo', 'Hoje deixa algo que te afasta de Deus.', 'Senhor, purifica o templo do nosso coração. Amém.', 'Jesus expulsa os vendedores do templo.', 'Um coração ordenado'),
  'fr': ('IIIe dimanche de Carême', 'Jésus purifie le Temple', 'Aujourd’hui, laisse ce qui t’éloigne de Dieu.', 'Seigneur, purifie le temple de notre cœur. Amen.', 'Jésus chasse les vendeurs du Temple.', 'Un cœur ordonné'),
  'de': ('Dritter Fastensonntag', 'Jesus reinigt den Tempel', 'Lass heute etwas, das dich von Gott fernhält.', 'Herr, reinige den Tempel unseres Herzens. Amen.', 'Jesus vertreibt die Händler aus dem Tempel.', 'Ein geordnetes Herz'),
  'la': ('Dominica III in Quadragesima', 'Iesus templum purgat', 'Hodie relinque quod te a Deo separat.', 'Domine, purga templum cordis nostri. Amen.', 'Iesus vendentes e templo eicit.', 'Cor ordinatum')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'Decem praecepta'),
 'names': {'la': 'Templum', 'es': 'Templo', 'it': 'Tempio', 'pt': 'Templo', 'fr': 'Temple', 'en': 'Temple', 'de': 'Tempel', 'pl': 'Świątynia', 'tl': 'Templo', 'sw': 'Hekalu'},
 'feast': k('III Domingo de Cuaresma, 28 de febrero de 2027', 'Third Sunday of Lent, February 28, 2027', 'III Domenica di Quaresima, 28 febbraio 2027', 'III Domingo da Quaresma, 28 de fevereiro de 2027', 'IIIe dimanche de Carême, 28 février 2027', 'Dritter Fastensonntag, 28. Februar 2027', 'Dominica III in Quadragesima'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Templo de Jerusalén', 'Allí Jesús expulsó a los vendedores.'), ('en', 'Temple of Jerusalem', 'Here Jesus drove out the sellers.'), ('it', 'Tempio di Gerusalemme', 'Gesù scaccia i venditori.'), ('pt', 'Templo de Jerusalém', 'Jesus expulsa os vendedores.'), ('fr', 'Temple de Jérusalem', 'Jésus chasse les vendeurs.'), ('de', 'Tempel in Jerusalem', 'Tempelreinigung.'), ('la', 'Templum Hierosolymitanum', 'Purgatio templi.')]}},
  {'lat': 46.3876, 'lon': 5.8640, 'year': '435', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Saint-Claude (antigua Condat), Jura', 'El monasterio de San Román y San Lupicino.'), ('en', 'Saint-Claude (formerly Condat), Jura', 'Monastery of Saints Romanus and Lupicinus.'), ('it', 'Saint-Claude (Condat)', 'Monastero di san Romano.'), ('pt', 'Saint-Claude (Condat)', 'Mosteiro de São Romão.'), ('fr', 'Saint-Claude (Condat)', 'Monastère de saint Romain.'), ('de', 'Saint-Claude (Condat)', 'Kloster des hl. Romanus.'), ('la', 'Condatiscum', 'Monasterium sancti Romani.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del III domingo de Cuaresma', 'lead': 'El canto de entrada de este domingo, «Oculi mei», el salmo 19 del día, «Los cielos proclaman la gloria de Dios», en el oratorio La Creación de Haydn, y «Locus iste» de Bruckner, sobre la casa de Dios.'},
                'en': {'title': 'Music for the Third Sunday of Lent', 'lead': 'This Sunday’s entrance chant, “Oculi mei,” the day’s Psalm 19, “The heavens are telling the glory of God,” from Haydn’s oratorio The Creation, and Bruckner’s “Locus iste,” on the house of God.'}},
 'hymns': [
  {'title': 'Oculi mei semper ad Dominum', 'lang': 'la', 'sub': k('Introito gregoriano del III domingo de Cuaresma', 'Gregorian introit, Third Sunday of Lent', 'Introito gregoriano', 'Intróito gregoriano', 'Introït grégorien', 'Gregorianischer Introitus', 'Introitus'),
   'note': k('«Mis ojos están siempre fijos en el Señor»: el antiguo canto de entrada que dio nombre a este domingo.', '“My eyes are ever toward the Lord”: the ancient entrance chant that gave this Sunday its name.', '', '', '', '', ''),
   'listen': [listen('Giovanni Vianini', 'chant', 'https://www.youtube.com/watch?v=Bq_GmIaWvC4')]},
  {'title': 'The Heavens are telling · Haydn', 'lang': 'en', 'sub': k('Coro de La Creación, sobre el salmo 19', 'Chorus from The Creation, on Psalm 19', 'Coro dalla Creazione', 'Coro da Criação', 'Chœur de La Création', 'Chor aus der Schöpfung', 'Chorus'),
   'note': k('«Los cielos proclaman la gloria de Dios»: el salmo responsorial de hoy, en el coro más famoso del oratorio La Creación de Joseph Haydn.', '“The heavens are telling the glory of God”: today’s responsorial psalm, in the most famous chorus of Joseph Haydn’s oratorio The Creation.', '', '', '', '', ''),
   'listen': [listen('Central City Chorus & Orchestra · Bryan Zaros', 'orchestra', 'https://www.youtube.com/watch?v=xCkZWZ2vaN4')]},
  {'title': 'Locus iste · Bruckner', 'lang': 'la', 'sub': k('Gradual de la dedicación de una iglesia', 'Gradual for the dedication of a church', 'Graduale della dedicazione', 'Gradual da dedicação', 'Graduel de la dédicace', 'Graduale zur Kirchweihe', 'Graduale'),
   'note': k('«Este lugar lo hizo Dios, misterio inestimable»: el canto de la casa de Dios, que Jesús defiende hoy.', '“This place was made by God, a priceless mystery”: the song of the house of God, which Jesus defends today.', '', '', '', '', ''),
   'listen': [listen('Monteverdi Choir', 'choir', 'https://www.youtube.com/watch?v=8AzUtGM-dC8')]}],
 'playlistLabel': k('III domingo de Cuaresma: escucha las tres piezas seguidas', 'Third Sunday of Lent: play all three pieces', 'III Domenica di Quaresima: ascolta tutti i brani', 'III Domingo da Quaresma: ouve todas as peças', 'IIIe dimanche de Carême : écoute les trois pièces', 'Dritter Fastensonntag: alle Stücke anhören', 'Dominica III Quadragesimae: omnia audi'),
 'bookDeep': {'links': [CIC | {'lang': 'es'}],
  'es': {'title': 'Los diez mandamientos en el Catecismo', 'paras': [
   'El Catecismo de la Iglesia Católica, publicado por San Juan Pablo II en 1992, dedica su tercera parte a la vida en Cristo. La segunda sección de esa parte explica los diez mandamientos, uno por uno.',
   'Empieza con la pregunta del joven rico: «Maestro, ¿qué he de hacer yo de bueno para conseguir la vida eterna?». Jesús le responde: si quieres entrar en la vida, guarda los mandamientos. Y después lo invita a seguirlo.',
   'El Catecismo explica que el Decálogo es la ley de la alianza: Dios no da primero los mandamientos y después la libertad, sino que primero libera a su pueblo de Egipto y después le muestra cómo vivir como pueblo libre.',
   'Enseña también que los mandamientos forman una unidad, que expresan la ley natural escrita en el corazón, y que se resumen en el doble mandamiento del amor a Dios y al prójimo.',
   'Después, cada mandamiento tiene su capítulo: el amor a Dios en los tres primeros, y el amor al prójimo en los otros siete.',
   'Leído en este domingo, ayuda a hacer un buen examen de conciencia antes de confesarse en Cuaresma, y a ver los mandamientos como un camino de libertad.',
   'El texto está gratis en la página del Vaticano. La introducción se lee en quince minutos.']},
  'en': {'title': 'The Ten Commandments in the Catechism', 'paras': [
   'The Catechism of the Catholic Church, published by Saint John Paul II in 1992, devotes its third part to life in Christ. The second section of that part explains the Ten Commandments, one by one.',
   'It begins with the rich young man’s question: “Teacher, what good deed must I do to have eternal life?” Jesus answers: if you would enter life, keep the commandments. And then he invites him to follow him.',
   'The Catechism explains that the Decalogue is the law of the covenant: God does not first give the commandments and then freedom; he first frees his people from Egypt and then shows them how to live as a free people.',
   'It also teaches that the commandments form a unity, that they express the natural law written on the heart, and that they are summed up in the twofold commandment of love of God and neighbor.',
   'Then each commandment has its own chapter: love of God in the first three, and love of neighbor in the other seven.',
   'Read on this Sunday, it helps us make a good examination of conscience before going to confession in Lent, and see the commandments as a road to freedom.',
   'The text is free on the Vatican website, in Spanish and other languages. The introduction can be read in fifteen minutes.']}}}

if __name__ == '__main__':
    build(D)
