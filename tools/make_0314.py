import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 14 de marzo de 2027: V domingo de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-14'}
VN = {'label': 'Vatican News · Santos del 14 de marzo: Santa Matilde, reina', 'url': 'https://www.vaticannews.va/es/santos/03/14.html'}
CIC = {'label': 'Catecismo de la Iglesia Católica · La ley moral y la Ley nueva, números 1950-1986 (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s1c3a1_sp.html'}
CICEN = {'label': 'Catechism of the Catholic Church · The moral law and the New Law, 1950-1986 (vatican.va, in Spanish)', 'url': CIC['url']}

AM = ('Señor Jesús, / hoy unos griegos se acercan a Felipe / y le dicen: / queremos ver a Jesús. // '
      'Y tú respondes: / ha llegado la hora. / El grano de trigo que cae en tierra / y se deshace en ella, / no se queda solo: / da mucho fruto. / Y cuando yo sea levantado de la tierra, / atraeré a todos hacia mí. // '
      'Por el profeta Jeremías, / Dios promete una alianza nueva: / pondré mi ley en su interior / y la escribiré en su corazón. // '
      'Hoy recordamos también a Santa Matilde, / reina de Alemania, / que quiso ser santa / más que rica, / y ayudó con generosidad a los pobres. // '
      'Señor, / enséñanos a entregarnos como el grano de trigo, / para dar fruto en ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / oh Dios, / crea en mí un corazón puro, / renuévame por dentro con espíritu firme. / Devuélveme la alegría de tu salvación. // '
      'Esta noche, / antes de dormir, / piensa en algo pequeño que podrías entregar mañana: / tu tiempo, tu paciencia, / una palabra amable. / Ese es tu grano de trigo. / Ponlo en las manos de Jesús, / y él lo hará fecundo, / aunque tú no lo veas. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today some Greeks come to Philip and say: we wish to see Jesus. And you answer: the hour has come. The grain of wheat that falls into the earth and gives itself up there does not remain alone: it bears much fruit. And when I am lifted up from the earth, I will draw all people to myself. '
         'Through the prophet Jeremiah, God promises a new covenant: I will put my law within them and write it on their hearts. Today we also remember Saint Matilda, queen of Germany, who wanted to be a saint more than to be rich, and helped the poor generously. Lord, teach us to give ourselves like the grain of wheat, so as to bear fruit in you. Amen.')

D = {'date': '2027-03-14', 'slug': 'v-domingo-de-cuaresma', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'V Domingo de Cuaresma', 'title': 'El grano de trigo que da mucho fruto', 'am': AM, 'pm': PM,
  'liturgy': 'V Domingo de Cuaresma · Martirologio: Santa Matilde, reina · Jer 31,31-34; Sal 51; Hb 5,7-9; Jn 12,20-33',
  'virtue': 'Entregarse para dar fruto',
  'gesture': 'Hoy entrega algo tuyo sin esperar nada a cambio.',
  'life': ['El quinto domingo de Cuaresma abre las dos últimas semanas antes de la Pascua. El canto de entrada empieza con las palabras «Iudica me, Deus», «hazme justicia, oh Dios», y por eso este domingo se llamaba antes domingo «Iudica».',
           'La primera lectura, de Jeremías, anuncia una alianza nueva: Dios ya no escribirá su ley en tablas de piedra, sino en el corazón de su pueblo. El salmo 51 pide justamente eso: oh Dios, crea en mí un corazón puro.',
           'En el evangelio, unos griegos que han subido a Jerusalén para la fiesta piden ver a Jesús. Jesús responde con la imagen del grano de trigo que cae en tierra y se deshace en ella para dar mucho fruto, y anuncia que cuando sea levantado en la cruz atraerá a todos hacia él.',
           'Este domingo cae el día de Santa Matilde, reina del siglo X. Se casó con el duque de Sajonia, que llegó a ser rey de Alemania, y de ella descendieron cuatro emperadores. Pero, como dice Vatican News, más que aspirar a la riqueza, Matilde quería ser santa.'],
  'facts': ['El quinto domingo de Cuaresma se llamaba domingo «Iudica».', 'Jeremías anuncia una alianza escrita en el corazón.', 'Santa Matilde es especialmente venerada en Alemania.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: la Ley nueva', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'La Ley nueva es la gracia del Espíritu Santo dada a los fieles mediante la fe en Cristo.', 'cite': 'Catecismo, 1966', 'note': 'Los números del Catecismo sobre la ley moral y la Ley nueva, la ley escrita en el corazón que anuncia Jeremías.'},
  'sources': [EV, VN, CIC],
  'nameNote': '«Grano» viene del latín granum, la semilla. Jesús usa la imagen del grano de trigo para hablar de su entrega.'},
 'en': {'name': 'Fifth Sunday of Lent', 'title': 'The grain of wheat that bears much fruit', 'prayer': PR_EN,
  'liturgy': 'Fifth Sunday of Lent · Roman Martyrology: Saint Matilda, queen · Jer 31:31-34; Ps 51; Heb 5:7-9; Jn 12:20-33',
  'virtue': 'Giving oneself to bear fruit',
  'gesture': 'Today give something of yours without expecting anything back.',
  'life': ['The Fifth Sunday of Lent opens the last two weeks before Easter. The entrance chant begins with the words “Iudica me, Deus,” “give me justice, O God,” and so this Sunday used to be called “Iudica” Sunday.',
           'The first reading, from Jeremiah, announces a new covenant: God will no longer write his law on tablets of stone, but on the heart of his people. Psalm 51 asks for exactly that: create a clean heart in me, O God.',
           'In the Gospel, some Greeks who have come up to Jerusalem for the feast ask to see Jesus. Jesus answers with the image of the grain of wheat that falls into the earth and gives itself up to bear much fruit, and announces that when he is lifted up on the cross he will draw all people to himself.',
           'This Sunday falls on the day of Saint Matilda, a tenth-century queen. She married the Duke of Saxony, who became king of Germany, and four emperors descended from her. But, as Vatican News says, more than seeking wealth, Matilda wanted to be a saint.'],
  'facts': ['The Fifth Sunday of Lent used to be called “Iudica” Sunday.', 'Jeremiah announces a covenant written on the heart.', 'Saint Matilda is especially venerated in Germany.'],
  'book': {'title': 'Catechism of the Catholic Church: the New Law', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s numbers on the moral law and the New Law, the law written on the heart that Jeremiah announces.'},
  'sources': [CICEN, VN],
  'nameNote': '“Grain” comes from the Latin granum, seed. Jesus uses the image of the grain of wheat to speak of his self-giving.'},
 'namesTitle': {'es': 'Qué significa «grano»', 'la': 'Quid significet «granum»', 'en': 'What “grain” means', 'it': 'Che cosa significa «chicco»', 'pt': 'O que significa «grão»', 'fr': 'Ce que signifie « grain »', 'de': 'Was „Korn“ bedeutet', 'pl': 'Co znaczy „ziarno”', 'tl': 'Ano ang kahulugan ng «butil»', 'sw': 'Maana ya «punje»'},
 'short': {
  'it': ('V Domenica di Quaresima', 'Il chicco di grano che porta molto frutto', 'Oggi dona qualcosa senza aspettare nulla.', 'Signore, insegnaci a donarci come il chicco di grano. Amen.', 'Gesù parla del chicco di grano.', 'Donarsi per portare frutto'),
  'pt': ('V Domingo da Quaresma', 'O grão de trigo que dá muito fruto', 'Hoje dá algo sem esperar nada em troca.', 'Senhor, ensina-nos a dar-nos como o grão de trigo. Amém.', 'Jesus fala do grão de trigo.', 'Dar-se para dar fruto'),
  'fr': ('Ve dimanche de Carême', 'Le grain de blé qui porte beaucoup de fruit', 'Aujourd’hui, donne sans rien attendre en retour.', 'Seigneur, apprends-nous à nous donner comme le grain de blé. Amen.', 'Jésus parle du grain de blé.', 'Se donner pour porter du fruit'),
  'de': ('Fünfter Fastensonntag', 'Das Weizenkorn, das reiche Frucht bringt', 'Gib heute etwas, ohne etwas zurückzuerwarten.', 'Herr, lehre uns, uns hinzugeben wie das Weizenkorn. Amen.', 'Jesus spricht vom Weizenkorn.', 'Sich hingeben, um Frucht zu bringen'),
  'la': ('Dominica V in Quadragesima', 'Granum frumenti fructum affert', 'Hodie da sine mercede.', 'Domine, doce nos ut granum frumenti nos dare. Amen.', 'Iesus de grano frumenti loquitur.', 'Se dare ut fructum ferat')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'Ecclesia'),
 'names': {'la': 'Granum', 'es': 'Grano', 'it': 'Chicco', 'pt': 'Grão', 'fr': 'Grain', 'en': 'Grain', 'de': 'Korn', 'pl': 'Ziarno', 'tl': 'Butil', 'sw': 'Punje'},
 'feast': k('V Domingo de Cuaresma, 14 de marzo de 2027', 'Fifth Sunday of Lent, March 14, 2027', 'V Domenica di Quaresima, 14 marzo 2027', 'V Domingo da Quaresma, 14 de março de 2027', 'Ve dimanche de Carême, 14 mars 2027', 'Fünfter Fastensonntag, 14. März 2027', 'Dominica V in Quadragesima'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Unos griegos piden ver a Jesús.'), ('en', 'Jerusalem', 'Some Greeks ask to see Jesus.'), ('it', 'Gerusalemme', 'Alcuni greci vogliono vedere Gesù.'), ('pt', 'Jerusalém', 'Uns gregos querem ver Jesus.'), ('fr', 'Jérusalem', 'Des Grecs veulent voir Jésus.'), ('de', 'Jerusalem', 'Griechen wollen Jesus sehen.'), ('la', 'Hierosolyma', 'Graeci Iesum videre volunt.')]}},
  {'lat': 51.7887, 'lon': 11.1418, 'year': '968', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Quedlinburg', 'Santa Matilde, reina.'), ('en', 'Quedlinburg', 'Saint Matilda, queen.'), ('it', 'Quedlinburg', 'Santa Matilde.'), ('pt', 'Quedlinburg', 'Santa Matilde.'), ('fr', 'Quedlinbourg', 'Sainte Mathilde.'), ('de', 'Quedlinburg', 'Heilige Mathilde.'), ('la', 'Quedlinburgum', 'S. Mathildis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del V domingo de Cuaresma', 'lead': 'El canto de entrada de este domingo, «Iudica me, Deus», el salmo 51 del día, «Crea en mí un corazón puro», en la música de Johannes Brahms, y el himno de la cruz «Vexilla regis», porque Jesús anuncia hoy que será levantado.'},
                'en': {'title': 'Music for the Fifth Sunday of Lent', 'lead': 'This Sunday’s entrance chant, “Iudica me, Deus,” the day’s Psalm 51, “Create in me a clean heart,” set by Johannes Brahms, and the hymn of the cross “Vexilla regis,” because today Jesus announces that he will be lifted up.'}},
 'hymns': [
  {'title': 'Iudica me, Deus', 'lang': 'la', 'sub': k('Introito gregoriano del V domingo de Cuaresma', 'Gregorian introit, Fifth Sunday of Lent', 'Introito gregoriano', 'Intróito gregoriano', 'Introït grégorien', 'Gregorianischer Introitus', 'Introitus'),
   'note': k('«Hazme justicia, oh Dios»: el canto de entrada que daba nombre a este domingo.', '“Give me justice, O God”: the entrance chant that gave this Sunday its name.', '', '', '', '', ''),
   'listen': [listen('St. John Cantius', 'chant', 'https://www.youtube.com/watch?v=Og3KOSvdif0')]},
  {'title': 'Schaffe in mir, Gott · Brahms', 'lang': 'de', 'sub': k('Motete sobre el salmo 51', 'Motet on Psalm 51', 'Mottetto sul Salmo 51', 'Motete sobre o Salmo 51', 'Motet sur le psaume 51', 'Motette über Psalm 51', 'Motectum'),
   'note': k('«Crea en mí, oh Dios, un corazón puro»: el salmo responsorial de hoy en la música de Johannes Brahms.', '“Create in me, O God, a clean heart”: today’s responsorial psalm set by Johannes Brahms.', '', '', '', '', ''),
   'listen': [listen('Pacific Chorale', 'choir', 'https://www.youtube.com/watch?v=3qGARDlYdJ0')]},
  {'title': 'Vexilla regis', 'lang': 'la', 'sub': k('Himno de la cruz, de Venancio Fortunato', 'Hymn of the cross, by Venantius Fortunatus', 'Inno della croce', 'Hino da cruz', 'Hymne de la croix', 'Kreuzhymnus', 'Hymnus de cruce'),
   'note': k('«Avanzan los estandartes del Rey, resplandece el misterio de la cruz»: el himno de las últimas semanas de Cuaresma.', '“The royal banners forward go, the cross shines forth in mystic glow”: the hymn of the last weeks of Lent.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis · Giovanni Vianini', 'chant', 'https://www.youtube.com/watch?v=fhzmE5elEEI')]}],
 'playlistLabel': k('V domingo de Cuaresma: escucha las tres piezas seguidas', 'Fifth Sunday of Lent: play all three pieces', 'V Domenica di Quaresima: ascolta tutti i brani', 'V Domingo da Quaresma: ouve todas as peças', 'Ve dimanche de Carême : écoute les trois pièces', 'Fünfter Fastensonntag: alle Stücke anhören', 'Dominica V in Quadragesima: omnia audi'),
 'bookDeep': {'links': [CIC | {'lang': 'es'}],
  'es': {'title': 'La ley moral y la Ley nueva, en el Catecismo', 'paras': [
   'El Catecismo de la Iglesia Católica dedica los números 1950 a 1986 a la ley moral. Es la parte que mejor explica la promesa de Jeremías que escuchamos hoy: una ley escrita en el corazón.',
   'Empieza explicando que la ley moral es obra de la Sabiduría de Dios, una enseñanza de padre que indica los caminos que llevan a la felicidad y los que alejan de ella.',
   'Después habla de la ley natural, que todos llevamos inscrita en la conciencia, y de la Ley antigua, la que Dios dio a Moisés en el Sinaí, resumida en los diez mandamientos.',
   'El número 1965 presenta la Ley nueva o Ley evangélica como la perfección de la ley divina, y cita la profecía de Jeremías: pondré mis leyes en su mente, en sus corazones las grabaré.',
   'El número 1966 explica en qué consiste: la Ley nueva es la gracia del Espíritu Santo dada a los fieles mediante la fe en Cristo. Se expresa sobre todo en el Sermón de la Montaña.',
   'Es lo que pide el salmo de hoy: un corazón nuevo. Y es lo que Jesús hace posible entregándose como el grano de trigo.',
   'El texto está gratis en la página del Vaticano. La parte sobre la Ley nueva se lee en un cuarto de hora.']},
  'en': {'title': 'The moral law and the New Law, in the Catechism', 'paras': [
   'The Catechism of the Catholic Church devotes numbers 1950 to 1986 to the moral law. It is the part that best explains Jeremiah’s promise we hear today: a law written on the heart.',
   'It begins by explaining that the moral law is the work of God’s Wisdom, a fatherly instruction that shows the ways that lead to happiness and those that lead away from it.',
   'Then it speaks of the natural law, which we all carry written in our conscience, and of the Old Law, the one God gave Moses on Sinai, summed up in the Ten Commandments.',
   'Number 1965 presents the New Law or Law of the Gospel as the perfection of the divine law, and quotes Jeremiah’s prophecy: I will put my laws into their minds, and write them on their hearts.',
   'Number 1966 explains what it consists of: the New Law is the grace of the Holy Spirit given to the faithful through faith in Christ. It is expressed above all in the Sermon on the Mount.',
   'It is what today’s psalm asks for: a new heart. And it is what Jesus makes possible by giving himself like the grain of wheat.',
   'The text is free on the Vatican website, in Spanish. The part on the New Law can be read in a quarter of an hour.']}}}

if __name__ == '__main__':
    build(D)
