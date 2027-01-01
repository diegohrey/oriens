import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 11 de mayo de 2027: martes de la VII semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-11'}
VN = {'label': 'Vatican News · Santos del 11 de mayo: San Antimo, mártir de la Vía Salaria', 'url': 'https://www.vaticannews.va/es/santos/05/11.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 25 de enero de 2012: la oración sacerdotal de Jesús (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2012/documents/hf_ben-xvi_aud_20120125.html'}
BXEN = {'label': 'Benedict XVI · General Audience, January 25, 2012: the priestly prayer of Jesus (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2012/documents/hf_ben-xvi_aud_20120125.html'}

AM = ('Señor Jesús, / hoy levantaste los ojos al cielo y dijiste: / Padre, ha llegado la hora, / glorifica a tu Hijo, / para que tu Hijo te glorifique. / Esta es la vida eterna: / que te conozcan a ti, / único Dios verdadero, / y a tu enviado, Jesucristo. // '
      'Y Pablo dijo hoy a los presbíteros de Éfeso: / no me importa la vida, / con tal de completar mi carrera / y cumplir el encargo que me dio el Señor Jesús: / ser testigo del Evangelio de la gracia de Dios. // '
      'Señor, / tú rezas por nosotros al Padre. / Hazme conocerte cada día un poco más, / y que mi vida entera / sea testimonio de tu gracia / para los que viven conmigo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / reyes de la tierra, cantad a Dios. // '
      'Hoy recordamos a San Antimo, / un cristiano de Roma de los primeros siglos. / Según la tradición, / rezaba escondido en una casa de la Vía Salaria, / ayudó a otro a encontrar a Cristo / y dio la vida por su fe. // '
      'Esta noche, / antes de dormir, / dale gracias a Jesús / porque reza por ti al Padre. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you raised your eyes to heaven and said: Father, the hour has come. Give glory to your son, so that your son may glorify you. Now this is eternal life, that they should know you, the only true God, and the one whom you sent, Jesus Christ. And Paul told the presbyters of Ephesus today: I consider life of no importance to me, '
         'if only I may finish my course and the ministry that I received from the Lord Jesus, to bear witness to the Gospel of God’s grace. Lord, you pray for us to the Father. Help me know you a little more each day, and may my whole life be a witness to your grace for those who live with me. Amen.')

D = {'date': '2027-05-11', 'slug': 'san-antimo', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Antimo, mártir', 'title': 'El mártir de la Vía Salaria', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la VII semana de Pascua · Hch 20,17-27; Sal 67; Jn 17,1-11',
  'virtue': 'Constancia',
  'gesture': 'Hoy dedica diez minutos a leer el Evangelio de Juan, capítulo diecisiete.',
  'life': ['San Antimo fue un cristiano de Roma de los primeros siglos, de los tiempos en que seguir a Cristo podía costar la vida. Su memoria está unida a la Vía Salaria, una de las grandes calzadas que salían de la ciudad.',
           'Según la tradición, se refugiaba en una casa de campo a lo largo de esa vía y allí rezaba. Cuentan que ayudó a un sacerdote del dios pagano Silvano a conocer a Cristo, y que destruyó una imagen de aquel ídolo.',
           'Fue descubierto y detenido, y dio la vida por su fe. Sus compañeros lo sepultaron en el mismo lugar donde acostumbraba rezar.',
           'Es uno de tantos mártires de Roma de los que sabemos muy poco, pero cuyo nombre la Iglesia ha guardado. Hoy el Evangelio nos deja oír la oración de Jesús por los suyos, la misma que sostuvo a estos testigos.'],
  'facts': ['Su memoria está unida a la Vía Salaria, en Roma.', 'Según la tradición, ayudó a un sacerdote pagano a conocer a Cristo.', 'Fue sepultado donde acostumbraba rezar.'],
  'book': {'title': 'La oración sacerdotal de Jesús', 'author': 'Benedicto XVI, 2012', 'quote': 'La Iglesia nace de la oración de Jesús.', 'cite': 'Audiencia general del 25 de enero de 2012', 'note': 'La catequesis de Benedicto XVI sobre la oración de Jesús en la Última Cena, el Evangelio de estos días.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Antimo viene del griego «Ánthimos»: florido, el que florece.'},
 'en': {'name': 'Saint Anthimus, Martyr', 'title': 'The martyr of the Via Salaria', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Seventh Week of Easter · Acts 20:17-27; Ps 68; Jn 17:1-11',
  'virtue': 'Constancy',
  'gesture': 'Today spend ten minutes reading chapter seventeen of John’s Gospel.',
  'life': ['Saint Anthimus was a Christian of Rome in the first centuries, in the days when following Christ could cost one’s life. His memory is bound to the Via Salaria, one of the great roads leading out of the city.',
           'According to tradition, he took refuge in a country house along that road and prayed there. It is said that he helped a priest of the pagan god Silvanus come to know Christ, and that he destroyed an image of that idol.',
           'He was discovered and arrested, and gave his life for his faith. His companions buried him in the very place where he used to pray.',
           'He is one of many martyrs of Rome of whom we know very little, but whose name the Church has kept. Today the Gospel lets us hear Jesus’ prayer for his own, the same prayer that sustained these witnesses.'],
  'facts': ['His memory is bound to the Via Salaria in Rome.', 'According to tradition, he helped a pagan priest come to know Christ.', 'He was buried where he used to pray.'],
  'book': {'title': 'The priestly prayer of Jesus', 'author': 'Benedict XVI, 2012', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Jesus’ prayer at the Last Supper, the Gospel of these days.'},
  'sources': [BXEN],
  'nameNote': 'Anthimus comes from the Greek “Anthimos”: flowering, one who blossoms.'},
 'short': {
  'it': ('Sant’Antimo, martire', 'Il martire della Via Salaria', 'Oggi leggi il capitolo diciassette del Vangelo di Giovanni.', 'Signore, fa’ che io ti conosca ogni giorno di più. Amen.', 'Sepolto dove pregava.', 'Costanza'),
  'pt': ('Santo Antimo, mártir', 'O mártir da Via Salária', 'Hoje lê o capítulo dezessete do Evangelho de João.', 'Senhor, que eu te conheça cada dia mais. Amém.', 'Sepultado onde rezava.', 'Constância'),
  'fr': ('Saint Anthime, martyr', 'Le martyr de la Via Salaria', 'Aujourd’hui, lis le chapitre dix-sept de l’Évangile de Jean.', 'Seigneur, fais que je te connaisse chaque jour davantage. Amen.', 'Enseveli là où il priait.', 'Constance'),
  'de': ('Heiliger Anthimus, Märtyrer', 'Der Märtyrer der Via Salaria', 'Lies heute das siebzehnte Kapitel des Johannesevangeliums.', 'Herr, lass mich dich jeden Tag mehr erkennen. Amen.', 'Begraben, wo er betete.', 'Beständigkeit'),
  'la': ('Sanctus Anthimus, martyr', 'Martyr viae Salariae', 'Hodie caput septimum decimum Ioannis lege.', 'Domine, fac ut te magis cognoscam. Amen.', 'Sepultus ubi orabat.', 'Constantia')},
 'bookShort': ('De oratione sacerdotali Iesu', 'Benedictus XVI'),
 'names': {'la': 'Anthimus', 'es': 'Antimo', 'it': 'Antimo', 'pt': 'Antimo', 'fr': 'Anthime', 'en': 'Anthimus', 'de': 'Anthimus', 'pl': 'Antym', 'tl': 'Antimo', 'sw': 'Antimo'},
 'feast': k('11 de mayo', 'May 11', '11 maggio', '11 de maio', '11 mai', '11. Mai', 'V Idus Maias'),
 'places': [
  {'lat': 41.9330, 'lon': 12.5050, 'year': '303', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Vía Salaria', 'Donde rezaba y fue sepultado.'), ('en', 'Rome, Via Salaria', 'Where he prayed and was buried.'), ('it', 'Roma, Via Salaria', 'Vi pregava.'), ('pt', 'Roma, Via Salária', 'Ali rezava.'), ('fr', 'Rome, Via Salaria', 'Il y priait.'), ('de', 'Rom, Via Salaria', 'Hier betete er.'), ('la', 'Roma, via Salaria', 'Hic orabat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Antimo', 'lead': '«Sicut cervus», de Palestrina: «como busca la cierva corrientes de agua», porque la vida eterna es conocer a Dios; «Os iusti», «la boca del justo medita la sabiduría», y «Adoro te devote», la oración ante el Señor escondido.'},
                'en': {'title': 'Music for Saint Anthimus', 'lead': 'Palestrina’s “Sicut cervus,” “as the deer longs for running streams,” because eternal life is knowing God; “Os iusti,” “the mouth of the just utters wisdom”; and “Adoro te devote,” the prayer before the hidden Lord.'}},
 'hymns': [
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Motete sobre el salmo 42', 'Motet on Psalm 42', 'Mottetto sul salmo 42', 'Moteto sobre o salmo 42', 'Motet sur le psaume 42', 'Motette über Psalm 42', 'Motettum'),
   'note': k('«Mi alma tiene sed de Dios»: esta es la vida eterna, conocerte a ti.', '“My soul thirsts for God”: this is eternal life, to know you.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=P7j1JEXWP3g')]},
  {'title': 'Os iusti', 'lang': 'la', 'sub': k('Gradual gregoriano', 'Gregorian gradual', 'Graduale gregoriano', 'Gradual gregoriano', 'Graduel grégorien', 'Gregorianisches Graduale', 'Graduale'),
   'note': k('«La boca del justo medita la sabiduría»: para un testigo que rezaba escondido.', '“The mouth of the just utters wisdom”: for a witness who prayed in hiding.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=rm1f0bxPAnA')]},
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('«Te adoro con devoción, Dios escondido»: la oración de quien busca a Cristo en lo secreto.', '“I adore you devoutly, hidden God”: the prayer of one who seeks Christ in secret.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]}],
 'playlistLabel': k('San Antimo: escucha las tres piezas seguidas', 'Saint Anthimus: play all three pieces', 'Sant’Antimo: ascolta tutti i brani', 'Santo Antimo: ouve todas as peças', 'Saint Anthime : écoute les trois pièces', 'Hl. Anthimus: alle Stücke anhören', 'S. Anthimus: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'La oración sacerdotal de Jesús', 'paras': [
   'El 25 de enero de 2012, Benedicto XVI dedicó su audiencia general a la oración de Jesús en la Última Cena, el capítulo diecisiete de San Juan, que la tradición llama oración sacerdotal.',
   'Explica que Jesús la reza en su Hora, la hora de su glorificación, y que su estructura recuerda la fiesta judía de la Expiación, el Yom Kipur, cuando el sumo sacerdote pedía perdón por sí mismo, por los sacerdotes y por todo el pueblo.',
   'Jesús pide al Padre su gloria. Para él, la gloria es la obediencia total, que llega a su cumbre en la cruz: allí el amor se muestra como la verdadera gloria de Dios.',
   'Después reza por sus discípulos, para que sean consagrados en la verdad. Consagrar quiere decir pasar una realidad a la propiedad de Dios, apartarla para él y, al mismo tiempo, enviarla al mundo.',
   'Por último, reza por los que creerán por la palabra de los apóstoles, es decir, por nosotros. Pide que todos sean uno, para que el mundo crea.',
   'Por eso, dice el Papa, la Iglesia nace de la oración de Jesús. Y nos invita a rezar con esa oración, sabiendo que Jesús reza por nosotros.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'The priestly prayer of Jesus', 'paras': [
   'On January 25, 2012, Benedict XVI devoted his general audience to Jesus’ prayer at the Last Supper, chapter seventeen of Saint John, which tradition calls the priestly prayer.',
   'He explains that Jesus prays it in his Hour, the hour of his glorification, and that its structure recalls the Jewish feast of Atonement, Yom Kippur, when the high priest asked forgiveness for himself, for the priests and for the whole people.',
   'Jesus asks the Father for his glory. For him, glory is total obedience, which reaches its summit on the cross: there love shows itself as the true glory of God.',
   'Then he prays for his disciples, that they be consecrated in the truth. To consecrate means to transfer a reality into God’s ownership, to set it apart for him and, at the same time, to send it into the world.',
   'Finally he prays for those who will believe through the apostles’ word, that is, for us. He asks that all may be one, so that the world may believe.',
   'That is why, the Pope says, the Church is born from Jesus’ prayer. And he invites us to pray with that prayer, knowing that Jesus prays for us.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
