import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 2 de febrero de 2027: Presentación del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-02'}
B11 = {'label': 'Benedicto XVI · Homilía del 2 de febrero de 2011, Presentación del Señor y Jornada de la Vida Consagrada (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2011/documents/hf_ben-xvi_hom_20110202_vita-consacrata.html'}
B11EN = {'label': 'Benedict XVI · Homily of February 2, 2011, Presentation of the Lord and Day of Consecrated Life (vatican.va, in Spanish)', 'url': B11['url']}
B06 = {'label': 'Benedicto XVI · Homilía del 2 de febrero de 2006, Presentación del Señor (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2006/documents/hf_ben-xvi_hom_20060202_presentation-lord.html'}

AM = ('Señor Jesús, / hoy, cuarenta días después de Navidad, / María y José te llevan al templo de Jerusalén / para presentarte al Padre. // '
      'Allí te esperaba un anciano, / Simeón. / Te tomó en sus brazos / y bendijo a Dios diciendo: / ahora, Señor, / puedes dejar a tu siervo irse en paz, / porque mis ojos han visto a tu Salvador, / luz para alumbrar a las naciones. // '
      'También estaba Ana, / una anciana que no se apartaba del templo / y hablaba de ti a todos los que esperaban. // '
      'Hoy encendemos las velas / porque tú eres nuestra luz. // '
      'Bendice a los abuelos que esperan con fe, / y a los religiosos y religiosas / que te han entregado su vida. // '
      'Santa María de la Candelaria, / ruega por nosotros. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Simeón esperó toda su vida / y pudo decir al final: / mis ojos han visto a tu Salvador. // '
      'Esta noche, / si tienes una vela, / enciéndela un momento / y reza con sus palabras: / ahora, Señor, / deja a tu siervo irse en paz. // '
      'Pide por las religiosas y los religiosos que conoces, / y por los ancianos que viven solos. // '
      'Que la luz de Cristo / guarde tu casa esta noche. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today, forty days after Christmas, Mary and Joseph bring you to the temple in Jerusalem to present you to the Father. An old man, Simeon, was waiting for you there. He took you in his arms and blessed God, saying: now, Lord, you let your servant go in peace, for my eyes have seen your salvation, a light to enlighten the nations. '
         'Anna was there too, an old woman who never left the temple, and she spoke of you to all who were waiting. Today we light candles because you are our light. '
         'Bless grandparents who wait in faith, and the men and women religious who have given you their lives. Holy Mary of Candlemas, pray for us. Amen.')

D = {'date': '2027-02-02', 'slug': 'presentacion-del-senor', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Presentación del Señor', 'title': 'La Candelaria · Jornada de la Vida Consagrada', 'am': AM, 'pm': PM,
  'liturgy': 'Fiesta de la Presentación del Señor · Mal 3,1-4; Sal 24; Heb 2,14-18; Lc 2,22-40 · bendición de las candelas · Jornada Mundial de la Vida Consagrada',
  'virtue': 'La espera llena de esperanza',
  'gesture': 'Hoy enciende una vela en casa y reza el cántico de Simeón.',
  'life': ['Cuarenta días después del nacimiento de Jesús, María y José lo llevan al templo de Jerusalén para presentarlo al Señor, como mandaba la ley de Moisés para los primogénitos, y ofrecen un par de tórtolas o dos pichones, la ofrenda de las familias pobres.',
           'En el templo los espera Simeón, un hombre justo a quien el Espíritu Santo había anunciado que no partiría sin ver al Mesías. Toma al niño en brazos y bendice a Dios: «Ahora, Señor, según tu promesa, puedes dejar a tu siervo irse en paz, porque mis ojos han visto a tu Salvador». Y a María le anuncia que una espada le atravesará el alma.',
           'Llega también Ana, una profetisa muy anciana que servía a Dios día y noche en el templo, y habla del niño a todos los que esperaban la liberación de Jerusalén. Benedicto XVI recuerda que, en medio del ir y venir del templo, solo estos dos ancianos, guiados por el Espíritu, reconocieron en el niño el cumplimiento de la promesa.',
           'Por las palabras de Simeón, «luz para alumbrar a las naciones», la Misa de hoy puede empezar con la bendición de las candelas y una procesión, y por eso la fiesta se llama también la Candelaria. Juan Pablo II eligió este día para la Jornada de la Vida Consagrada, en la que se reza por los religiosos y las religiosas.'],
  'facts': ['El Evangelio de hoy es Lucas 2,22-40: Simeón y Ana reciben a Jesús en el templo.', 'Juan Pablo II eligió esta fiesta para la Jornada de la Vida Consagrada, recuerda Benedicto XVI.', 'La fiesta se llama la Candelaria por la bendición de las velas al comienzo de la Misa.'],
  'book': {'title': 'Homilía de la Presentación del Señor', 'author': 'Benedicto XVI, 2011', 'quote': 'Jesús es un niño como los demás.', 'cite': 'Benedicto XVI, 2 de febrero de 2011', 'note': 'Una homilía breve sobre Simeón y Ana, la luz de Cristo y el sentido de la vida consagrada.'},
  'sources': [EV, B11, B06],
  'nameNote': '«Presentación» traduce el latín praesentatio, «poner delante». Por las velas que se bendicen hoy, el pueblo la llama la Candelaria, y en Colombia la Virgen de la Candelaria es muy querida en Cartagena y en Medellín.'},
 'en': {'name': 'Presentation of the Lord', 'title': 'Candlemas · Day of Consecrated Life', 'prayer': PR_EN,
  'liturgy': 'Feast of the Presentation of the Lord · Mal 3:1-4; Ps 24; Heb 2:14-18; Lk 2:22-40 · blessing of candles · World Day of Consecrated Life',
  'virtue': 'Waiting full of hope',
  'gesture': 'Today light a candle at home and pray the canticle of Simeon.',
  'life': ['Forty days after the birth of Jesus, Mary and Joseph bring him to the temple in Jerusalem to present him to the Lord, as the law of Moses required for the firstborn, and they offer a pair of turtledoves or two young pigeons, the offering of poor families.',
           'In the temple Simeon is waiting for them, a righteous man to whom the Holy Spirit had revealed that he would not depart before seeing the Messiah. He takes the child in his arms and blesses God: “Now, Lord, you let your servant go in peace, according to your word, for my eyes have seen your salvation.” And he tells Mary that a sword will pierce her soul.',
           'Anna also comes, a very old prophetess who served God night and day in the temple, and she speaks of the child to all who were waiting for the redemption of Jerusalem. Benedict XVI recalls that amid the bustle of the temple, only these two elderly people, guided by the Spirit, recognized in the child the fulfillment of the promise.',
           'Because of Simeon’s words, “a light to enlighten the nations,” today’s Mass may begin with the blessing of candles and a procession, which is why the feast is also called Candlemas. John Paul II chose this day for the Day of Consecrated Life, when we pray for men and women religious.'],
  'facts': ['Today’s Gospel is Luke 2:22-40: Simeon and Anna welcome Jesus in the temple.', 'John Paul II chose this feast for the Day of Consecrated Life, as Benedict XVI recalls.', 'The feast is called Candlemas because candles are blessed at the start of Mass.'],
  'book': {'title': 'Homily for the Presentation of the Lord', 'author': 'Benedict XVI, 2011', 'quote': '', 'cite': '', 'note': 'A short homily on Simeon and Anna, the light of Christ and the meaning of consecrated life.'},
  'sources': [B11EN],
  'nameNote': '“Presentation” translates the Latin praesentatio, “placing before.” Because of the candles blessed today, it is also called Candlemas, and in Colombia Our Lady of Candelaria is much loved in Cartagena and Medellín.'},
 'short': {
  'it': ('Presentazione del Signore', 'La Candelora', 'Oggi accendi una candela e prega il cantico di Simeone.', 'Signore Gesù, luce delle genti, illumina la nostra casa. Amen.', 'Simeone e Anna accolgono Gesù nel tempio: «luce per illuminare le genti».', 'L’attesa piena di speranza'),
  'pt': ('Apresentação do Senhor', 'A Candelária', 'Hoje acende uma vela e reza o cântico de Simeão.', 'Senhor Jesus, luz das nações, ilumina a nossa casa. Amém.', 'Simeão e Ana acolhem Jesus no templo: «luz para iluminar as nações».', 'A espera cheia de esperança'),
  'fr': ('Présentation du Seigneur', 'La Chandeleur', 'Aujourd’hui, allume une bougie et prie le cantique de Siméon.', 'Seigneur Jésus, lumière des nations, éclaire notre maison. Amen.', 'Siméon et Anne accueillent Jésus au Temple : « lumière pour éclairer les nations ».', 'L’attente pleine d’espérance'),
  'de': ('Darstellung des Herrn', 'Mariä Lichtmess', 'Zünde heute eine Kerze an und bete den Lobgesang des Simeon.', 'Herr Jesus, Licht der Völker, erleuchte unser Haus. Amen.', 'Simeon und Hanna empfangen Jesus im Tempel: „ein Licht, das die Heiden erleuchtet“.', 'Warten voller Hoffnung'),
  'la': ('In Praesentatione Domini', 'Festum candelarum', 'Hodie candelam accende et canticum Simeonis ora.', 'Domine Iesu, lumen gentium, illumina domum nostram. Amen.', '«Lumen ad revelationem gentium.»', 'Exspectatio plena spei')},
 'bookShort': ('Homilia in Praesentatione Domini', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «Presentación del Señor»', 'la': 'Quid significet «Praesentatio Domini»', 'en': 'What “Presentation of the Lord” means', 'it': 'Che cosa significa «Presentazione del Signore»', 'pt': 'O que significa «Apresentação do Senhor»', 'fr': 'Ce que signifie « Présentation du Seigneur »', 'de': 'Was „Darstellung des Herrn“ bedeutet', 'pl': 'Co znaczy „Ofiarowanie Pańskie”', 'tl': 'Ano ang kahulugan ng «Paghahandog sa Panginoon»', 'sw': 'Maana ya «Kutolewa kwa Bwana Hekaluni»'},
 'names': {'la': 'Praesentatio Domini', 'es': 'Presentación del Señor', 'it': 'Presentazione del Signore', 'pt': 'Apresentação do Senhor', 'fr': 'Présentation du Seigneur', 'en': 'Presentation of the Lord', 'de': 'Darstellung des Herrn', 'pl': 'Ofiarowanie Pańskie', 'tl': 'Paghahandog sa Panginoon', 'sw': 'Kutolewa kwa Bwana Hekaluni'},
 'feast': k('2 de febrero', 'February 2', '2 febbraio', '2 de fevereiro', '2 février', '2. Februar', 'Die II Februarii'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Templo de Jerusalén', 'Simeón y Ana reciben a Jesús.'), ('en', 'Temple of Jerusalem', 'Simeon and Anna welcome Jesus.'), ('it', 'Tempio di Gerusalemme', 'Simeone e Anna accolgono Gesù.'), ('pt', 'Templo de Jerusalém', 'Simeão e Ana acolhem Jesus.'), ('fr', 'Temple de Jérusalem', 'Siméon et Anne accueillent Jésus.'), ('de', 'Tempel von Jerusalem', 'Simeon und Hanna empfangen Jesus.'), ('la', 'Templum Hierosolymitanum', 'Simeon et Anna Iesum excipiunt.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Candelaria', 'lead': 'La antífona de la procesión de las velas, «Luz para alumbrar a las naciones»; el cántico de Simeón, «Ahora, Señor», en la versión de Holst; y el «Senex puerum portabat» de William Byrd: el anciano llevaba al niño, y el niño guiaba al anciano.'},
                'en': {'title': 'Music for Candlemas', 'lead': 'The antiphon of the candle procession, “A light to enlighten the nations”; Simeon’s canticle, “Now, Lord,” in Holst’s setting; and William Byrd’s “Senex puerum portabat”: the old man carried the child, and the child guided the old man.'}},
 'hymns': [
  {'title': 'Lumen ad revelationem gentium', 'lang': 'la', 'sub': k('Antífona de la procesión de las velas', 'Antiphon of the candle procession', 'Antifona della processione', 'Antífona da procissão', 'Antienne de la procession', 'Antiphon zur Lichterprozession', 'Antiphona'),
   'note': k('Las palabras de Simeón que se cantan mientras se encienden y se llevan las velas.', 'Simeon’s words, sung as the candles are lit and carried.', '', '', '', '', ''),
   'latin': ['Lumen ad revelationem gentium,\net gloriam plebis tuae Israel.'],
   'tr': k(['Luz para alumbrar a las naciones\ny gloria de tu pueblo Israel.'], ['A light to enlighten the nations\nand the glory of your people Israel.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Margot Kalse', 'chant', 'https://www.youtube.com/watch?v=a59bGYOnD1w')]},
  {'title': 'Nunc dimittis · Holst', 'lang': 'la', 'sub': k('El cántico de Simeón', 'The canticle of Simeon', 'Il cantico di Simeone', 'O cântico de Simeão', 'Le cantique de Siméon', 'Der Lobgesang des Simeon', 'Canticum Simeonis'),
   'note': k('«Ahora, Señor, puedes dejar a tu siervo irse en paz»: el cántico que la Iglesia reza cada noche antes de dormir, en la versión de Gustav Holst, cantada por el coro de la catedral de Ely.', '“Now, Lord, you let your servant go in peace”: the canticle the Church prays every night before sleep, in Gustav Holst’s setting, sung by the Choir of Ely Cathedral.', '', '', '', '', ''),
   'latin': ['Nunc dimittis servum tuum, Domine,\nsecundum verbum tuum in pace.'],
   'tr': k(['Ahora, Señor, según tu promesa,\npuedes dejar a tu siervo irse en paz.'], ['Now, Lord, you let your servant\ngo in peace, according to your word.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Coro de la catedral de Ely', 'choir', 'https://www.youtube.com/watch?v=kUA-ePa2nD4')]},
  {'title': 'Senex puerum portabat · Byrd', 'lang': 'la', 'sub': k('Motete para la Candelaria', 'Motet for Candlemas', 'Mottetto per la Candelora', 'Moteto para a Candelária', 'Motet pour la Chandeleur', 'Motette zu Lichtmess', 'Motetum'),
   'note': k('«El anciano llevaba al niño, y el niño guiaba al anciano»: la antigua antífona de la fiesta en la polifonía de William Byrd, cantada por The Cardinall’s Musick.', '“The old man carried the child, but the child guided the old man”: the ancient antiphon of the feast in William Byrd’s polyphony, sung by The Cardinall’s Musick.', '', '', '', '', ''),
   'listen': [listen('The Cardinall’s Musick', 'polyphony', 'https://www.youtube.com/watch?v=zV2k5TiF-AE')]}],
 'playlistLabel': k('La Candelaria: escucha las tres piezas seguidas', 'Candlemas: play all three pieces', 'La Candelora: ascolta tutti i brani', 'A Candelária: ouve todas as peças', 'La Chandeleur : écoute les trois pièces', 'Lichtmess: alle Stücke anhören', 'Festum candelarum: omnia audi'),
 'bookDeep': {'links': [B11 | {'lang': 'es'}, B06 | {'lang': 'es'}],
  'es': {'title': 'Homilía de la Presentación del Señor', 'paras': [
   'El 2 de febrero de 2011, en las vísperas de la fiesta, Benedicto XVI predicó a los religiosos y religiosas en la Jornada de la Vida Consagrada.',
   'Empieza por la escena: María y José llevan a Jesús al templo. Para todos los que pasan, es un niño como los demás. Los sacerdotes, ocupados, no se dan cuenta de quién es.',
   'Solo dos ancianos lo reconocen, Simeón y Ana, porque el Espíritu Santo los guía y porque han esperado toda la vida. El Papa ve en ellos a los que saben mirar con los ojos de la fe lo que otros no ven.',
   'Jesús es presentado al Padre como el consagrado por excelencia, y por eso esta fiesta es la de la vida consagrada. Los religiosos y religiosas, con la pobreza, la castidad y la obediencia, quieren parecerse a Cristo y entregarse del todo a Dios.',
   'Después propone tres palabras para la vida consagrada: luz, porque refleja la belleza de Cristo; profecía, porque recuerda que Dios es lo primero y anuncia el Evangelio a los pobres; y sabiduría, porque busca el rostro de Dios escuchando su Palabra.',
   'Lo que dice a los consagrados sirve a todos: no dejarse absorber por el ruido, esperar con paciencia como Simeón y Ana, y dejar que la luz de Cristo se vea en la vida de cada día.',
   'La homilía está gratis en la página del Vaticano y se lee en un cuarto de hora. Si quieres otra, la de 2006 explica el cántico de Simeón.']},
  'en': {'title': 'Homily for the Presentation of the Lord', 'paras': [
   'On February 2, 2011, at Vespers of the feast, Benedict XVI preached to men and women religious on the Day of Consecrated Life.',
   'He begins with the scene: Mary and Joseph bring Jesus to the temple. To everyone passing by, he is a child like any other. The busy priests do not notice who he is.',
   'Only two old people recognize him, Simeon and Anna, because the Holy Spirit guides them and because they have waited all their lives. The Pope sees in them those who know how to see with the eyes of faith what others do not see.',
   'Jesus is presented to the Father as the consecrated one par excellence, which is why this feast belongs to consecrated life. Men and women religious, through poverty, chastity and obedience, seek to resemble Christ and give themselves wholly to God.',
   'He then proposes three words for consecrated life: light, because it reflects the beauty of Christ; prophecy, because it recalls that God comes first and proclaims the Gospel to the poor; and wisdom, because it seeks God’s face by listening to his Word.',
   'What he says to consecrated people serves everyone: do not let yourself be swallowed by noise, wait patiently like Simeon and Anna, and let the light of Christ be seen in everyday life.',
   'The homily is free on the Vatican website, in Spanish and other languages, and takes about a quarter of an hour to read.']}}}

if __name__ == '__main__':
    build(D)
