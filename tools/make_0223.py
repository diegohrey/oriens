import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 23 de febrero de 2027: martes de la II semana de Cuaresma, con la conmemoración de San Policarpo', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-23'}
VN = {'label': 'Vatican News · Santos del 23 de febrero: San Policarpo, obispo de Esmirna y mártir', 'url': 'https://www.vaticannews.va/es/santos/02/23.html'}
MP = {'label': 'El martirio de Policarpo, carta de la Iglesia de Esmirna (New Advent, en inglés)', 'url': 'https://www.newadvent.org/fathers/0102.htm'}
MPEN = {'label': 'The Martyrdom of Polycarp, letter of the Church of Smyrna (New Advent)', 'url': MP['url']}

AM = ('San Policarpo, / obispo de Esmirna, / discípulo del apóstol Juan. / Escuchaste a los que habían visto al Señor, / y guardaste su enseñanza / durante toda tu larga vida. // '
      'Cuando ya eras anciano, / te pidieron que renegaras de Cristo, / y respondiste: / ochenta y seis años hace que le sirvo, / y nunca me ha hecho ningún mal. / ¿Cómo voy a ofender a mi Rey, / que me ha salvado? // '
      'Así diste la vida por Cristo, / dando gracias a Dios / por llamarte a compartir el cáliz de su Hijo. // '
      'Hoy Jesús nos dice: / el que se humilla será enaltecido. // '
      'Señor, / danos una fe fiel como la de Policarpo, / que no se canse con los años / y que te dé gracias en todo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El profeta Isaías dice hoy de parte de Dios: / aunque sus pecados sean rojos como la púrpura, / quedarán blancos como la nieve. // '
      'Esta noche, / antes de dormir, / dale gracias a Dios por los años que te ha dado, / por las personas que te enseñaron la fe, / y por su perdón, / que siempre es más grande que nuestra culpa. // '
      'San Policarpo, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Polycarp, bishop of Smyrna, disciple of the apostle John. You listened to those who had seen the Lord, and kept their teaching all through your long life. When you were already old, you were asked to deny Christ, and you answered: eighty-six years have I served him, and he has never done me any wrong. How can I offend my King who saved me? '
         'So you gave your life for Christ, giving thanks to God for calling you to share the cup of his Son. Today Jesus tells us: whoever humbles himself will be exalted. Lord, give us a faithful faith like Polycarp’s, that does not tire with the years and gives you thanks in everything. Amen.')

D = {'date': '2027-02-23', 'slug': 'san-policarpo', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Policarpo', 'title': 'Obispo de Esmirna y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la II semana de Cuaresma · Conmemoración de San Policarpo, obispo y mártir · Is 1,10.16-20; Sal 50; Mt 23,1-12',
  'virtue': 'La fidelidad de toda una vida',
  'gesture': 'Hoy da gracias a alguien mayor que te enseñó la fe.',
  'life': ['Policarpo nació hacia el año 70, en una familia cristiana. Según San Ireneo, que lo conoció de joven, fue discípulo del apóstol San Juan y trató a otros que habían visto al Señor. Los apóstoles lo pusieron como obispo de Esmirna, una ciudad de Asia Menor que hoy se llama Izmir, en Turquía.',
           'Fue amigo de San Ignacio de Antioquía, que le escribió una carta cuando lo llevaban preso a Roma. Policarpo, a su vez, escribió una carta a los cristianos de Filipos, que se conserva. Ya anciano, viajó a Roma para hablar con el papa Aniceto sobre la fecha de la Pascua: no se pusieron de acuerdo, pero se despidieron en paz y celebraron juntos la Eucaristía.',
           'Hacia el año 155, en una persecución, lo arrestaron. El procónsul le pidió que maldijera a Cristo, y él respondió: «Ochenta y seis años hace que le sirvo y nunca me ha hecho ningún mal; ¿cómo voy a blasfemar de mi Rey, que me ha salvado?». Lo condenaron a la hoguera. Antes rezó una larga oración de acción de gracias. Según el relato, el fuego lo rodeó como la vela de un barco.',
           'La Iglesia de Esmirna escribió el relato de su martirio a las demás Iglesias. Los cristianos guardaron sus restos, «más valiosos que piedras preciosas», y se propusieron celebrar cada año el día de su nacimiento al cielo. Es uno de los primeros testimonios del culto a los santos.'],
  'facts': ['Fue discípulo del apóstol San Juan, según San Ireneo.', 'Su martirio es el relato más antiguo que se conserva de un mártir fuera del Nuevo Testamento.', 'Tenía al menos ochenta y seis años cuando dio testimonio de Cristo.'],
  'book': {'title': 'El martirio de Policarpo', 'author': 'La Iglesia de Esmirna, siglo II', 'quote': 'Ochenta y seis años hace que le sirvo y nunca me ha hecho ningún mal; ¿cómo voy a blasfemar de mi Rey, que me ha salvado?', 'cite': 'Martirio de Policarpo, 9', 'note': 'La carta en que los cristianos de Esmirna contaron a las demás Iglesias el testimonio de su obispo.'},
  'sources': [EV, VN, MP],
  'nameNote': '«Policarpo» viene del griego y significa «el de mucho fruto».'},
 'en': {'name': 'Saint Polycarp', 'title': 'Bishop of Smyrna and martyr', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Second Week of Lent · Commemoration of Saint Polycarp, bishop and martyr · Is 1:10, 16-20; Ps 50; Mt 23:1-12',
  'virtue': 'A lifetime of faithfulness',
  'gesture': 'Today thank an older person who taught you the faith.',
  'life': ['Polycarp was born around the year 70, into a Christian family. According to Saint Irenaeus, who knew him as a young man, he was a disciple of the apostle Saint John and knew others who had seen the Lord. The apostles made him bishop of Smyrna, a city of Asia Minor that is today Izmir, in Turkey.',
           'He was a friend of Saint Ignatius of Antioch, who wrote him a letter while being taken as a prisoner to Rome. Polycarp in turn wrote a letter to the Christians of Philippi, which survives. When he was old, he travelled to Rome to speak with Pope Anicetus about the date of Easter: they did not agree, but they parted in peace and celebrated the Eucharist together.',
           'Around the year 155, during a persecution, he was arrested. The proconsul ordered him to curse Christ, and he answered: “Eighty-six years have I served him, and he never did me any wrong; how can I blaspheme my King who saved me?” He was condemned to the fire. Before that he prayed a long prayer of thanksgiving. According to the account, the fire surrounded him like the sail of a ship.',
           'The Church of Smyrna wrote the account of his martyrdom to the other Churches. The Christians kept his remains, “more precious than precious stones,” and resolved to celebrate each year the day of his birth into heaven. It is one of the first witnesses to the veneration of the saints.'],
  'facts': ['He was a disciple of the apostle Saint John, according to Saint Irenaeus.', 'His martyrdom is the oldest surviving account of a martyr outside the New Testament.', 'He was at least eighty-six when he bore witness to Christ.'],
  'book': {'title': 'The Martyrdom of Polycarp', 'author': 'The Church of Smyrna, 2nd century', 'quote': '', 'cite': '', 'note': 'The letter in which the Christians of Smyrna told the other Churches of their bishop’s witness.'},
  'sources': [MPEN],
  'nameNote': '“Polycarp” comes from the Greek and means “much fruit.”'},
 'short': {
  'it': ('San Policarpo', 'Vescovo di Smirne e martire', 'Oggi ringrazia una persona anziana che ti ha insegnato la fede.', 'San Policarpo, prega per noi. Amen.', 'Discepolo di san Giovanni, vescovo di Smirne.', 'La fedeltà di tutta una vita'),
  'pt': ('São Policarpo', 'Bispo de Esmirna e mártir', 'Hoje agradece a alguém mais velho que te ensinou a fé.', 'São Policarpo, rogai por nós. Amém.', 'Discípulo de São João, bispo de Esmirna.', 'A fidelidade de toda uma vida'),
  'fr': ('Saint Polycarpe', 'Évêque de Smyrne et martyr', 'Aujourd’hui, remercie une personne âgée qui t’a transmis la foi.', 'Saint Polycarpe, prie pour nous. Amen.', 'Disciple de saint Jean, évêque de Smyrne.', 'La fidélité de toute une vie'),
  'de': ('Heiliger Polykarp', 'Bischof von Smyrna und Märtyrer', 'Danke heute einem älteren Menschen, der dir den Glauben gezeigt hat.', 'Heiliger Polykarp, bitte für uns. Amen.', 'Schüler des Apostels Johannes, Bischof von Smyrna.', 'Treue eines ganzen Lebens'),
  'la': ('Sanctus Polycarpus', 'Episcopus Smyrnensis et martyr', 'Hodie gratias age seni qui te fidem docuit.', 'Sancte Polycarpe, ora pro nobis. Amen.', 'Discipulus sancti Ioannis, episcopus Smyrnae.', 'Fidelitas totius vitae')},
 'bookShort': ('Martyrium Polycarpi', 'Ecclesia Smyrnensis'),
 'names': {'la': 'Polycarpus', 'es': 'Policarpo', 'it': 'Policarpo', 'pt': 'Policarpo', 'fr': 'Polycarpe', 'en': 'Polycarp', 'de': 'Polykarp', 'pl': 'Polikarp', 'tl': 'Policarpo', 'sw': 'Polikarpo'},
 'feast': k('23 de febrero', 'February 23', '23 febbraio', '23 de fevereiro', '23 février', '23. Februar', 'VII Kalendas Martias'),
 'places': [
  {'lat': 38.4237, 'lon': 27.1428, 'year': '155', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Esmirna, hoy Izmir (Turquía)', 'Fue obispo y allí dio la vida por Cristo.'), ('en', 'Smyrna, today Izmir (Turkey)', 'He was bishop and gave his life for Christ there.'), ('it', 'Smirne', 'Vescovo e martire.'), ('pt', 'Esmirna', 'Bispo e mártir.'), ('fr', 'Smyrne', 'Évêque et martyr.'), ('de', 'Smyrna', 'Bischof und Märtyrer.'), ('la', 'Smyrna', 'Episcopus et martyr.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Policarpo', 'lead': 'El «Te Deum», que alaba a Dios con el «blanco ejército de los mártires», el «Asperges me», que pide quedar más blancos que la nieve, como promete Isaías hoy, y el himno «Deus tuorum militum» para un mártir, en la música de Vivaldi.'},
                'en': {'title': 'Music for Saint Polycarp', 'lead': 'The “Te Deum,” which praises God with the “white-robed army of martyrs,” the “Asperges me,” which asks to be made whiter than snow, as Isaiah promises today, and the hymn for a martyr “Deus tuorum militum,” set by Vivaldi.'}},
 'hymns': [
  {'title': 'Te Deum', 'lang': 'la', 'sub': k('Himno de acción de gracias, canto gregoriano', 'Hymn of thanksgiving, Gregorian chant', 'Inno di ringraziamento, canto gregoriano', 'Hino de ação de graças, canto gregoriano', 'Hymne d’action de grâce, chant grégorien', 'Dankhymnus, gregorianisch', 'Hymnus'),
   'note': k('«A ti te alaba el blanco ejército de los mártires»: el gran himno de acción de gracias, como la oración con que Policarpo dio gracias antes de su testimonio.', '“The white-robed army of martyrs praises you”: the great hymn of thanksgiving, like the prayer with which Polycarp gave thanks before his witness.', '', '', '', '', ''),
   'listen': [listen('Cantus Planus Gregorian', 'chant', 'https://www.youtube.com/watch?v=N88eBGitrxA')]},
  {'title': 'Asperges me', 'lang': 'la', 'sub': k('Antífona gregoriana del salmo 51', 'Gregorian antiphon from Psalm 51', 'Antifona gregoriana dal salmo 51', 'Antífona gregoriana do salmo 51', 'Antienne grégorienne du psaume 51', 'Gregorianische Antiphon aus Psalm 51', 'Antiphona'),
   'note': k('«Lávame, y quedaré más blanco que la nieve»: la antífona del rito de la aspersión, que responde a la promesa de Isaías en la lectura de hoy.', '“Wash me, and I shall be whiter than snow”: the antiphon of the sprinkling rite, which answers Isaiah’s promise in today’s reading.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=pTElhpQOnG0')]},
  {'title': 'Deus tuorum militum · Vivaldi', 'lang': 'la', 'sub': k('Himno de un mártir, RV 612', 'Hymn for a martyr, RV 612', 'Inno di un martire, RV 612', 'Hino de um mártir, RV 612', 'Hymne d’un martyr, RV 612', 'Hymnus für einen Märtyrer, RV 612', 'Hymnus unius martyris'),
   'note': k('«Oh Dios, premio y corona de tus soldados»: el himno de Vísperas para un mártir, en la música de Antonio Vivaldi.', '“O God, the reward and crown of your soldiers”: the Vespers hymn for a martyr, set by Antonio Vivaldi.', '', '', '', '', ''),
   'listen': [listen('Delphine Galou', 'voice', 'https://www.youtube.com/watch?v=LhIpGfw241c')]}],
 'playlistLabel': k('San Policarpo: escucha las tres piezas seguidas', 'Saint Polycarp: play all three pieces', 'San Policarpo: ascolta tutti i brani', 'São Policarpo: ouve todas as peças', 'Saint Polycarpe : écoute les trois pièces', 'Heiliger Polykarp: alle Stücke anhören', 'Sanctus Polycarpus: omnia audi'),
 'bookDeep': {'links': [MP | {'lang': 'en'}],
  'es': {'title': 'El martirio de Policarpo', 'paras': [
   'Poco después del testimonio de su obispo, la Iglesia de Esmirna escribió una carta a la Iglesia de Filomelio, en Frigia, y a todas las comunidades de la Iglesia católica. Es el relato más antiguo que se conserva de un mártir cristiano, aparte de los Hechos de los Apóstoles.',
   'Los primeros capítulos hablan de la paciencia de otros mártires de Esmirna, y advierten que no hay que buscar el martirio por cuenta propia, sino esperar, como hizo el Señor, a ser entregado.',
   'Luego cuenta cómo Policarpo, ya anciano, se retiró a una casa de campo, rezando día y noche por todas las Iglesias, hasta que lo encontraron. Recibió a los que venían a buscarlo con comida y bebida, y les pidió una hora para rezar.',
   'El corazón del texto es el interrogatorio ante el procónsul y la respuesta de Policarpo: «Ochenta y seis años hace que le sirvo». Después viene su oración de acción de gracias, una de las más antiguas de la Iglesia: bendice a Dios por haberlo considerado digno de tomar parte en el cáliz de Cristo.',
   'Los últimos capítulos cuentan que los cristianos guardaron sus restos como un tesoro y quisieron reunirse cada año para celebrar su nacimiento al cielo. Así se ve nacer el culto a los santos en la Iglesia.',
   'La carta termina con una nota: un cristiano llamado Gayo la copió del ejemplar de San Ireneo, discípulo de Policarpo. Así el texto llegó hasta nosotros.',
   'La carta está gratis en New Advent, en inglés. Se lee en veinte minutos.']},
  'en': {'title': 'The Martyrdom of Polycarp', 'paras': [
   'Shortly after their bishop’s witness, the Church of Smyrna wrote a letter to the Church of Philomelium, in Phrygia, and to all the communities of the Catholic Church. It is the oldest surviving account of a Christian martyr, apart from the Acts of the Apostles.',
   'The first chapters speak of the patience of other martyrs of Smyrna, and warn that one must not seek martyrdom on one’s own, but wait, as the Lord did, to be handed over.',
   'Then it tells how Polycarp, already old, withdrew to a farm, praying night and day for all the Churches, until he was found. He welcomed those who came for him with food and drink, and asked them for an hour to pray.',
   'The heart of the text is the questioning before the proconsul and Polycarp’s answer: “Eighty-six years have I served him.” Then comes his prayer of thanksgiving, one of the oldest in the Church: he blesses God for counting him worthy to share in the cup of Christ.',
   'The last chapters tell how the Christians kept his remains as a treasure and wished to gather each year to celebrate his birth into heaven. Here we see the veneration of the saints being born in the Church.',
   'The letter ends with a note: a Christian named Gaius copied it from the copy of Saint Irenaeus, Polycarp’s disciple. That is how the text has come down to us.',
   'The letter is free on New Advent, in English. It can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
