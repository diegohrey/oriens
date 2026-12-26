import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 14 de febrero de 2027: I domingo de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-14'}
B13 = {'label': 'Benedicto XVI · Audiencia general del 13 de febrero de 2013: las tentaciones de Jesús y la conversión (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2013/documents/hf_ben-xvi_aud_20130213.html'}
B13EN = {'label': 'Benedict XVI · General audience of February 13, 2013: the temptations of Jesus and conversion (vatican.va, in Spanish)', 'url': B13['url']}
CM = {'label': 'Vatican News · Santos Cirilo y Metodio, patronos de Europa (en inglés)', 'url': 'https://www.vaticannews.va/en/saints/02/14/sts--cyril--monk-and-methodius--bishop-patrons-of-europe.html'}
CMEN = {'label': 'Vatican News · Sts. Cyril and Methodius, Patrons of Europe', 'url': CM['url']}

AM = ('Señor Jesús, / hoy el Evangelio cuenta / que el Espíritu te llevó al desierto. / Allí estuviste cuarenta días, / entre las fieras, / tentado por Satanás, / y los ángeles te servían. // '
      'Después saliste a Galilea a anunciar: / el tiempo se ha cumplido, / el Reino de Dios está cerca, / conviértanse y crean en el Evangelio. // '
      'En la primera lectura / Dios pone su arco en las nubes, / como señal de su alianza con Noé / y con toda la tierra. // '
      'Hoy recordamos también a San Cirilo y San Metodio, / dos hermanos que llevaron el Evangelio a los pueblos eslavos / en su propia lengua. // '
      'Señor, / acompáñanos en el desierto de esta Cuaresma. / Cuando llegue la tentación, / que te elijamos a ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / Señor, enséñame tus caminos, / instrúyeme en tus sendas. // '
      'Esta noche, / en silencio, / hazte con sinceridad una pregunta: / ¿quién manda en mi vida? / ¿Dios, o yo? / Y pídele que te ayude a ponerlo a él primero, / en tus decisiones de cada día. // '
      'Si mañana ves un arco iris, / acuérdate de que Dios no rompe su alianza. / Él es fiel aunque nosotros fallemos. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Gospel tells how the Spirit drove you into the desert. There you stayed forty days, among the wild beasts, tempted by Satan, and the angels ministered to you. Then you went into Galilee proclaiming: the time is fulfilled, the Kingdom of God is at hand, repent and believe in the Gospel. '
         'In the first reading God sets his bow in the clouds as a sign of his covenant with Noah and with all the earth. Today we also remember Saints Cyril and Methodius, two brothers who brought the Gospel to the Slavic peoples in their own language. '
         'Lord, be with us in the desert of this Lent. When temptation comes, may we choose you. Amen.')

D = {'date': '2027-02-14', 'slug': 'i-domingo-de-cuaresma', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'I Domingo de Cuaresma', 'title': 'Jesús en el desierto', 'am': AM, 'pm': PM,
  'liturgy': 'I Domingo de Cuaresma, ciclo B · Gn 9,8-15; Sal 25; 1 Pe 3,18-22; Mc 1,12-15',
  'virtue': 'La fidelidad en la tentación',
  'gesture': 'Hoy elige a Dios en una tentación pequeña y concreta.',
  'life': ['El primer domingo de Cuaresma la Iglesia lee siempre el relato de las tentaciones de Jesús. Este año, ciclo B, lo cuenta San Marcos en pocas líneas: el Espíritu llevó a Jesús al desierto, allí estuvo cuarenta días, tentado por Satanás, vivía entre las fieras y los ángeles le servían. Después empezó a predicar en Galilea: «conviértanse y crean en el Evangelio».',
           'La primera lectura recuerda la alianza de Dios con Noé después del diluvio, con el arco iris como señal. San Pedro, en la segunda lectura, ve en las aguas del diluvio una figura del bautismo. Por eso la Cuaresma es también el tiempo en que los catecúmenos se preparan para ser bautizados en la Vigilia Pascual.',
           'El 14 de febrero se recuerda a San Cirilo y San Metodio, dos hermanos de Tesalónica que en el año 863 fueron enviados a la Gran Moravia para predicar en lengua eslava. Crearon un alfabeto para escribirla, el glagolítico, y tradujeron las Escrituras. Cirilo partió al cielo el 14 de febrero de 869; Metodio, ya obispo, siguió la misión hasta el año 885. En 1980 San Juan Pablo II los proclamó patronos de Europa. Este año su memoria cede el lugar al domingo.',
           'El 13 de febrero de 2013, el Miércoles de Ceniza, Benedicto XVI habló de las tentaciones de Jesús en su catequesis. Explicó que en todas ellas el tentador propone lo mismo: usar a Dios para los propios intereses y ponerlo en segundo lugar. Y resumió la pregunta de la Cuaresma así: «¿Es Él el Señor o lo soy yo?».'],
  'facts': ['San Marcos cuenta las tentaciones en solo dos versículos.', 'Cirilo y Metodio crearon un alfabeto para escribir la lengua eslava.', 'Benedicto XVI habló de las tentaciones el mismo día en que explicó su renuncia a los fieles, en 2013.'],
  'book': {'title': 'Las tentaciones de Jesús y la conversión', 'author': 'Benedicto XVI, catequesis de 2013', 'quote': '¿Es Él el Señor o lo soy yo?', 'cite': 'Benedicto XVI, 13 de febrero de 2013', 'note': 'La catequesis de Benedicto XVI sobre el desierto, las tres tentaciones y la conversión, al comienzo de la Cuaresma de 2013.'},
  'sources': [EV, B13, CM],
  'nameNote': 'Los eslavos llaman a Cirilo y Metodio «apóstoles de los eslavos». El alfabeto cirílico, que se usa en Rusia, Ucrania o Bulgaria, lleva el nombre de Cirilo.'},
 'en': {'name': 'First Sunday of Lent', 'title': 'Jesus in the desert', 'prayer': PR_EN,
  'liturgy': 'First Sunday of Lent, Year B · Gn 9:8-15; Ps 25; 1 Pt 3:18-22; Mk 1:12-15',
  'virtue': 'Faithfulness in temptation',
  'gesture': 'Today choose God in one small, concrete temptation.',
  'life': ['On the First Sunday of Lent the Church always reads the account of Jesus’ temptations. This year, Year B, Saint Mark tells it in a few lines: the Spirit drove Jesus into the desert, he stayed there forty days, tempted by Satan, he was among the wild beasts, and the angels ministered to him. Then he began to preach in Galilee: “repent and believe in the Gospel.”',
           'The first reading recalls God’s covenant with Noah after the flood, with the rainbow as its sign. Saint Peter, in the second reading, sees in the waters of the flood a figure of baptism. That is why Lent is also the time when catechumens prepare to be baptized at the Easter Vigil.',
           'February 14 recalls Saints Cyril and Methodius, two brothers from Thessalonica who in 863 were sent to Great Moravia to preach in the Slavic language. They created an alphabet to write it, the Glagolitic, and translated the Scriptures. Cyril went to heaven on February 14, 869; Methodius, by then a bishop, carried on the mission until 885. In 1980 Saint John Paul II proclaimed them patrons of Europe. This year their memorial gives way to the Sunday.',
           'On February 13, 2013, Ash Wednesday, Benedict XVI spoke about Jesus’ temptations in his catechesis. He explained that in all of them the tempter proposes the same thing: using God for one’s own interests and putting him in second place. And he summed up the question of Lent: “Is he the Lord, or am I?”'],
  'facts': ['Saint Mark tells of the temptations in just two verses.', 'Cyril and Methodius created an alphabet to write the Slavic language.', 'Benedict XVI spoke about the temptations on the same day he explained his resignation to the faithful, in 2013.'],
  'book': {'title': 'The temptations of Jesus and conversion', 'author': 'Benedict XVI, catechesis of 2013', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on the desert, the three temptations and conversion, at the start of Lent 2013.'},
  'sources': [B13EN, CMEN],
  'nameNote': 'The Slavs call Cyril and Methodius the “apostles of the Slavs.” The Cyrillic alphabet, used in Russia, Ukraine and Bulgaria, bears Cyril’s name.'},
 'namesTitle': {'es': 'Qué significa «desierto»', 'la': 'Quid significet «desertum»', 'en': 'What “desert” means', 'it': 'Che cosa significa «deserto»', 'pt': 'O que significa «deserto»', 'fr': 'Ce que signifie « désert »', 'de': 'Was „Wüste“ bedeutet', 'pl': 'Co znaczy „pustynia”', 'tl': 'Ano ang kahulugan ng «ilang»', 'sw': 'Maana ya «jangwa»'},
 'short': {
  'it': ('I Domenica di Quaresima', 'Gesù nel deserto', 'Oggi scegli Dio in una piccola tentazione.', 'Signore, accompagnaci nel deserto. Amen.', 'Le tentazioni di Gesù secondo Marco.', 'Fedeltà nella tentazione'),
  'pt': ('I Domingo da Quaresma', 'Jesus no deserto', 'Hoje escolhe Deus numa pequena tentação.', 'Senhor, acompanha-nos no deserto. Amém.', 'As tentações de Jesus segundo Marcos.', 'Fidelidade na tentação'),
  'fr': ('Ier dimanche de Carême', 'Jésus au désert', 'Aujourd’hui, choisis Dieu dans une petite tentation.', 'Seigneur, accompagne-nous au désert. Amen.', 'Les tentations de Jésus selon Marc.', 'Fidélité dans la tentation'),
  'de': ('Erster Fastensonntag', 'Jesus in der Wüste', 'Wähle heute Gott in einer kleinen Versuchung.', 'Herr, begleite uns in der Wüste. Amen.', 'Die Versuchungen Jesu nach Markus.', 'Treue in der Versuchung'),
  'la': ('Dominica I in Quadragesima', 'Iesus in deserto', 'Hodie Deum in parva tentatione elige.', 'Domine, comitare nos in deserto. Amen.', 'Tentationes Iesu secundum Marcum.', 'Fidelitas in tentatione')},
 'bookShort': ('De tentationibus Iesu, MMXIII', 'Benedictus XVI'),
 'names': {'la': 'Desertum', 'es': 'Desierto', 'it': 'Deserto', 'pt': 'Deserto', 'fr': 'Désert', 'en': 'Desert', 'de': 'Wüste', 'pl': 'Pustynia', 'tl': 'Ilang', 'sw': 'Jangwa'},
 'feast': k('I Domingo de Cuaresma, 14 de febrero de 2027', 'First Sunday of Lent, February 14, 2027', 'I Domenica di Quaresima, 14 febbraio 2027', 'I Domingo da Quaresma, 14 de fevereiro de 2027', 'Ier dimanche de Carême, 14 février 2027', 'Erster Fastensonntag, 14. Februar 2027', 'Dominica I in Quadragesima'),
 'places': [
  {'lat': 49.0889, 'lon': 17.4621, 'year': '885', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Velehrad', 'Allí reposa San Metodio, apóstol de los eslavos.'), ('en', 'Velehrad', 'Resting place of Saint Methodius, apostle of the Slavs.'), ('it', 'Velehrad', 'San Metodio.'), ('pt', 'Velehrad', 'São Metódio.'), ('fr', 'Velehrad', 'Saint Méthode.'), ('de', 'Velehrad', 'Heiliger Methodius.'), ('la', 'Velehradum', 'Sanctus Methodius.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del I domingo de Cuaresma', 'lead': 'El himno de Vísperas de Cuaresma, «Audi benigne Conditor», el salmo 25 del día en el canto gregoriano «Ad te levavi», y un himno eslavo en honor de San Cirilo y San Metodio.'},
                'en': {'title': 'Music for the First Sunday of Lent', 'lead': 'The Lenten Vespers hymn “Audi benigne Conditor,” the day’s Psalm 25 in the Gregorian chant “Ad te levavi,” and a Slavic hymn in honor of Saints Cyril and Methodius.'}},
 'hymns': [
  {'title': 'Audi benigne Conditor', 'lang': 'la', 'sub': k('Himno de Vísperas de Cuaresma', 'Vespers hymn for Lent', 'Inno dei Vespri di Quaresima', 'Hino de Vésperas da Quaresma', 'Hymne des Vêpres du Carême', 'Vesperhymnus der Fastenzeit', 'Hymnus ad Vesperas'),
   'note': k('«Escucha, Creador bondadoso, nuestras súplicas y lágrimas en este ayuno de cuarenta días»: el himno con que la Iglesia reza cada tarde de Cuaresma.', '“Hear, kind Creator, our prayers and tears in this fast of forty days”: the hymn the Church prays each Lenten evening.', '', '', '', '', ''),
   'listen': [listen('Capella Antiqua München', 'chant', 'https://www.youtube.com/watch?v=xdeT2tzATdU')]},
  {'title': 'Ad te levavi', 'lang': 'la', 'sub': k('Canto gregoriano sobre el salmo 25', 'Gregorian chant on Psalm 25', 'Canto gregoriano sul salmo 25', 'Canto gregoriano sobre o salmo 25', 'Chant grégorien sur le psaume 25', 'Gregorianischer Gesang zu Psalm 25', 'Psalmus XXIV'),
   'note': k('«A ti, Señor, levanto mi alma»: las primeras palabras del salmo de hoy, cantadas en gregoriano.', '“To you, O Lord, I lift up my soul”: the opening words of today’s psalm, sung in Gregorian chant.', '', '', '', '', ''),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=eWzkHG2MiVk')]},
  {'title': 'Himno a San Cirilo y San Metodio', 'lang': 'cu', 'sub': k('Canto eslavo', 'Slavic chant', 'Canto slavo', 'Canto eslavo', 'Chant slave', 'Slawischer Gesang', 'Cantus Slavicus'),
   'note': k('Un canto en honor de los dos hermanos que dieron a los pueblos eslavos la Escritura y la liturgia en su propia lengua.', 'A song in honor of the two brothers who gave the Slavic peoples the Scriptures and the liturgy in their own language.', '', '', '', '', ''),
   'listen': [listen('Ensemble Rukovet', 'choir', 'https://www.youtube.com/watch?v=_dEny_ZBMKM')]}],
 'playlistLabel': k('I domingo de Cuaresma: escucha las tres piezas seguidas', 'First Sunday of Lent: play all three pieces', 'I Domenica di Quaresima: ascolta tutti i brani', 'I Domingo da Quaresma: ouve todas as peças', 'Ier dimanche de Carême : écoute les trois pièces', 'Erster Fastensonntag: alle Stücke anhören', 'Dominica I Quadragesimae: omnia audi'),
 'bookDeep': {'links': [B13 | {'lang': 'es'}],
  'es': {'title': 'Las tentaciones de Jesús y la conversión', 'paras': [
   'El 13 de febrero de 2013 era Miércoles de Ceniza. Dos días antes, Benedicto XVI había anunciado su renuncia, y en la audiencia de ese miércoles la explicó brevemente a los fieles: lo había decidido con plena libertad, por el bien de la Iglesia. Después habló del comienzo de la Cuaresma.',
   'Recuerda que el número cuarenta aparece muchas veces en la Biblia: los cuarenta años de Israel en el desierto, los cuarenta días de camino de Elías. Y explica que el desierto es lugar de silencio, de pobreza y de soledad, donde es más fácil encontrar a Dios, pero también lugar de tentación.',
   'Luego repasa las tres tentaciones: convertir las piedras en pan, buscar el poder del mundo y obligar a Dios a actuar. En el fondo, dice, las tres son la misma: usar a Dios para los propios intereses y quitarlo del primer lugar. Por eso afirma que, sin respuesta al hambre de verdad y de Dios, el hombre no se puede salvar.',
   'Convertirse, explica, significa dejar que Dios nos transforme y ponerlo en el primer lugar, y hay que renovar esa decisión cada día. Ya no basta haber nacido en un ambiente cristiano.',
   'Para mostrar que la conversión es posible, presenta testigos: San Pablo y San Agustín, y también personas del siglo veinte, como Pável Florenski, Etty Hillesum y Dorothy Day, que encontraron a Dios por caminos distintos.',
   'Termina con una imagen del Apocalipsis: Cristo está a la puerta y llama. La Cuaresma es el tiempo de apagar el ruido para oírlo y abrirle. Y deja la pregunta que resume todo: «¿Es Él el Señor o lo soy yo?».',
   'La catequesis está gratis en la página del Vaticano y se lee en un cuarto de hora. Es una buena lectura para el primer domingo de Cuaresma.']},
  'en': {'title': 'The temptations of Jesus and conversion', 'paras': [
   'February 13, 2013, was Ash Wednesday. Two days earlier Benedict XVI had announced his resignation, and at that Wednesday’s audience he explained it briefly to the faithful: he had decided in full freedom, for the good of the Church. Then he spoke of the beginning of Lent.',
   'He recalls that the number forty appears many times in the Bible: Israel’s forty years in the desert, Elijah’s forty days of journey. And he explains that the desert is a place of silence, poverty and solitude, where it is easier to meet God, but also a place of temptation.',
   'Then he goes through the three temptations: turning stones into bread, seeking worldly power, and forcing God to act. Deep down, he says, all three are the same: using God for one’s own interests and removing him from first place. Without an answer to the hunger for truth and for God, man cannot be saved.',
   'To convert, he explains, means letting God transform us and putting him in first place, and that decision must be renewed every day. It is no longer enough to have been born in a Christian setting.',
   'To show that conversion is possible he presents witnesses: Saint Paul and Saint Augustine, and also twentieth-century figures such as Pavel Florensky, Etty Hillesum and Dorothy Day, who found God along different paths.',
   'He ends with an image from Revelation: Christ stands at the door and knocks. Lent is the time to quiet the noise so as to hear him and open. And he leaves the question that sums it all up: “Is he the Lord, or am I?”',
   'The catechesis is free on the Vatican website, in Spanish and other languages, and takes about fifteen minutes to read.']}}}

if __name__ == '__main__':
    build(D)
