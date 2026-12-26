import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 25 de febrero de 2027: jueves de la II semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-25'}
NCE = {'label': 'New Catholic Encyclopedia · Aparicio, Sebastián de, Bl. (encyclopedia.com, en inglés)', 'url': 'https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/aparicio-sebastian-de-bl'}
NCEEN = {'label': 'New Catholic Encyclopedia · Aparicio, Sebastián de, Bl. (encyclopedia.com)', 'url': NCE['url']}
DCE = {'label': 'Benedicto XVI · Deus caritas est, encíclica sobre el amor cristiano, 25 de diciembre de 2005 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html'}
DCEEN = {'label': 'Benedict XVI · Deus caritas est, encyclical on Christian love, December 25, 2005 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html'}

AM = ('Beato Sebastián de Aparicio, / campesino de Galicia, / cruzaste el mar hasta la Nueva España. / En Puebla trabajaste con tus carretas y tus bueyes, / y abriste caminos / que unieron pueblos y ciudades / y por donde llegaba el pan. // '
      'Ganaste mucho dinero, / pero nunca cerraste la puerta a los pobres. / Ya anciano, / lo diste todo / y te hiciste hermano franciscano, / y recorriste aquellos caminos pidiendo limosna para tus hermanos. // '
      'Hoy Jesús nos cuenta / la parábola del rico y del pobre Lázaro, / que esperaba a la puerta, / con hambre, / sin que nadie lo mirara. // '
      'Señor, / abre nuestros ojos / para ver a los Lázaros que tenemos cerca, / y danos un corazón generoso / como el de fray Sebastián. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / dichoso el que pone su gozo en la ley del Señor. / Será como un árbol plantado junto al agua, / que da fruto a su tiempo / y no se marchitan sus hojas. // '
      'Esta noche, / antes de dormir, / pregúntate: / ¿a quién no miré hoy? / ¿Qué pobre está a mi puerta? / Y piensa qué puedes hacer mañana por él. // '
      'Beato Sebastián, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Blessed Sebastián de Aparicio, farm boy from Galicia, you crossed the sea to New Spain. In Puebla you worked with your carts and oxen, and opened roads that joined towns and cities and carried bread. You earned a great deal of money, but you never shut your door to the poor. '
         'When you were old, you gave everything away and became a Franciscan brother, and travelled those roads begging alms for your brothers. Today Jesus tells us the parable of the rich man and poor Lazarus, who waited at the gate, hungry, with no one looking at him. '
         'Lord, open our eyes to see the Lazaruses near us, and give us a generous heart like Brother Sebastián’s. Amen.')

D = {'date': '2027-02-25', 'slug': 'beato-sebastian-de-aparicio', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Beato Sebastián de Aparicio', 'title': 'Hermano franciscano, constructor de caminos', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la II semana de Cuaresma · Martirologio: Beato Sebastián de Aparicio, religioso · Jer 17,5-10; Sal 1; Lc 16,19-31',
  'virtue': 'La generosidad',
  'gesture': 'Hoy da algo tuyo a alguien que lo necesita.',
  'life': ['Sebastián de Aparicio nació el 20 de enero de 1502 en A Gudiña, en Galicia, en una familia de campesinos pobres. De joven trabajó como pastor y como criado en varias casas, hasta que en 1533 se embarcó hacia la Nueva España, el actual México.',
           'Se estableció en Puebla de los Ángeles. Allí trabajó con carretas tiradas por bueyes, algo casi desconocido entonces en aquellas tierras, y desde 1542 empezó a abrir el camino que con el tiempo unió la ciudad de México con Zacatecas. Prosperó y se hizo rico, pero ayudaba siempre a los pobres.',
           'Se casó dos veces y enviudó las dos. Después de la segunda viudez vendió todo lo que tenía y repartió el dinero entre los pobres. Con setenta y dos años recibió el hábito franciscano en el convento de San Francisco de México, y en 1575 hizo su profesión como hermano lego.',
           'En el convento de Puebla pasó sus últimos años pidiendo limosna por los caminos para sus hermanos. Partió al cielo en Puebla el 25 de febrero de 1600, con noventa y ocho años. El papa Pío VI lo beatificó el 17 de mayo de 1787. Su cuerpo se venera en la iglesia de San Francisco de Puebla.'],
  'facts': ['Abrió uno de los primeros caminos para carretas de México.', 'Entró en los franciscanos a los setenta y dos años.', 'Su cuerpo se venera en la iglesia de San Francisco de Puebla.'],
  'book': {'title': 'Deus caritas est', 'author': 'Benedicto XVI, 2005', 'quote': 'La Iglesia no puede descuidar el servicio de la caridad, como no puede omitir los Sacramentos y la Palabra.', 'cite': 'Deus caritas est, 22', 'note': 'La primera encíclica de Benedicto XVI, sobre el amor de Dios y el amor al prójimo, que cita la parábola del rico y Lázaro.'},
  'sources': [EV, NCE, DCE],
  'nameNote': '«Sebastián» viene del griego y significa «venerable, digno de respeto».'},
 'en': {'name': 'Blessed Sebastián de Aparicio', 'title': 'Franciscan brother, road builder', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Second Week of Lent · Roman Martyrology: Blessed Sebastián de Aparicio, religious · Jer 17:5-10; Ps 1; Lk 16:19-31',
  'virtue': 'Generosity',
  'gesture': 'Today give something of yours to someone who needs it.',
  'life': ['Sebastián de Aparicio was born on January 20, 1502, in A Gudiña, in Galicia, into a poor farming family. As a young man he worked as a shepherd and as a servant in several houses, until in 1533 he sailed for New Spain, today’s Mexico.',
           'He settled in Puebla de los Ángeles. There he worked with ox-drawn carts, then almost unknown in those lands, and from 1542 began to open the road that in time joined Mexico City with Zacatecas. He prospered and grew rich, but always helped the poor.',
           'He married twice and was widowed both times. After he was widowed the second time he sold all he had and gave the money to the poor. At seventy-two he received the Franciscan habit at the convent of San Francisco in Mexico City, and in 1575 he made his profession as a lay brother.',
           'At the convent of Puebla he spent his last years begging alms along the roads for his brothers. He went to heaven in Puebla on February 25, 1600, at ninety-eight. Pope Pius VI beatified him on May 17, 1787. His body is venerated in the church of San Francisco in Puebla.'],
  'facts': ['He opened one of the first cart roads in Mexico.', 'He joined the Franciscans at seventy-two.', 'His body is venerated in the church of San Francisco in Puebla.'],
  'book': {'title': 'Deus caritas est', 'author': 'Benedict XVI, 2005', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s first encyclical, on God’s love and love of neighbor, which cites the parable of the rich man and Lazarus.'},
  'sources': [NCEEN, DCEEN],
  'nameNote': '“Sebastian” comes from Greek and means “venerable, worthy of respect.”'},
 'short': {
  'it': ('Beato Sebastiano de Aparicio', 'Fratello francescano', 'Oggi dona qualcosa di tuo a chi ne ha bisogno.', 'Beato Sebastiano, prega per noi. Amen.', 'Costruttore di strade in Messico.', 'La generosità'),
  'pt': ('Beato Sebastião de Aparício', 'Irmão franciscano', 'Hoje dá algo teu a quem precisa.', 'Beato Sebastião, rogai por nós. Amém.', 'Construtor de estradas no México.', 'A generosidade'),
  'fr': ('Bienheureux Sébastien d’Aparicio', 'Frère franciscain', 'Aujourd’hui, donne quelque chose à qui en a besoin.', 'Bienheureux Sébastien, prie pour nous. Amen.', 'Bâtisseur de routes au Mexique.', 'La générosité'),
  'de': ('Seliger Sebastian de Aparicio', 'Franziskanerbruder', 'Gib heute etwas von dir einem, der es braucht.', 'Seliger Sebastian, bitte für uns. Amen.', 'Straßenbauer in Mexiko.', 'Großzügigkeit'),
  'la': ('Beatus Sebastianus de Aparicio', 'Frater franciscanus', 'Hodie aliquid tuum da egenti.', 'Beate Sebastiane, ora pro nobis. Amen.', 'Viarum aedificator in Mexico.', 'Liberalitas')},
 'bookShort': ('Deus caritas est', 'Benedictus XVI'),
 'names': {'la': 'Sebastianus', 'es': 'Sebastián', 'it': 'Sebastiano', 'pt': 'Sebastião', 'fr': 'Sébastien', 'en': 'Sebastian', 'de': 'Sebastian', 'pl': 'Sebastian', 'tl': 'Sebastian', 'sw': 'Sebastiani'},
 'feast': k('25 de febrero', 'February 25', '25 febbraio', '25 de fevereiro', '25 février', '25. Februar', 'V Kalendas Martias'),
 'places': [
  {'lat': 42.0608, 'lon': -7.1403, 'year': '1502', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'A Gudiña, Galicia', 'Allí nació.'), ('en', 'A Gudiña, Galicia', 'He was born here.'), ('it', 'A Gudiña', 'Nascita.'), ('pt', 'A Gudiña', 'Nascimento.'), ('fr', 'A Gudiña', 'Naissance.'), ('de', 'A Gudiña', 'Geburtsort.'), ('la', 'A Gudiña', 'Natus.')]}},
  {'lat': 19.0414, 'lon': -98.2063, 'year': '1600', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Puebla, México', 'Hermano franciscano; allí partió al cielo.'), ('en', 'Puebla, Mexico', 'Franciscan brother; he went to heaven here.'), ('it', 'Puebla', 'Frate francescano.'), ('pt', 'Puebla', 'Irmão franciscano.'), ('fr', 'Puebla', 'Frère franciscain.'), ('de', 'Puebla', 'Franziskanerbruder.'), ('la', 'Angelopolis', 'Frater franciscanus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de fray Sebastián', 'lead': 'La «Salve Regina» de Hernando Franco, maestro de capilla en la catedral de México en tiempos de fray Sebastián, la misa «Ego flos campi» de Juan Gutiérrez de Padilla, maestro de capilla de la catedral de Puebla, y el Cántico de las criaturas de San Francisco.'},
                'en': {'title': 'Music for Brother Sebastián', 'lead': 'The “Salve Regina” of Hernando Franco, chapel master at Mexico City cathedral in Brother Sebastián’s time, the Mass “Ego flos campi” by Juan Gutiérrez de Padilla, chapel master of Puebla cathedral, and Saint Francis’s Canticle of the Creatures.'}},
 'hymns': [
  {'title': 'Salve Regina · Hernando Franco', 'lang': 'la', 'sub': k('Polifonía de la Nueva España, siglo XVI', 'Polyphony of New Spain, 16th century', 'Polifonia della Nuova Spagna', 'Polifonia da Nova Espanha', 'Polyphonie de la Nouvelle-Espagne', 'Polyphonie aus Neuspanien', 'Polyphonia Novae Hispaniae'),
   'note': k('Hernando Franco, extremeño, fue maestro de capilla de la catedral de México en los mismos años en que fray Sebastián recorría sus caminos.', 'Hernando Franco, from Extremadura, was chapel master of Mexico City cathedral in the same years that Brother Sebastián travelled its roads.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=1GD6lxHMnyA')]},
  {'title': 'Missa Ego flos campi · Gutiérrez de Padilla', 'lang': 'la', 'sub': k('Misa a ocho voces, catedral de Puebla', 'Mass for eight voices, Puebla cathedral', 'Messa a otto voci, Puebla', 'Missa a oito vozes, Puebla', 'Messe à huit voix, Puebla', 'Achtstimmige Messe, Puebla', 'Missa octo vocum'),
   'note': k('Juan Gutiérrez de Padilla fue maestro de capilla en Puebla, la ciudad donde vivió y descansa fray Sebastián.', 'Juan Gutiérrez de Padilla was chapel master in Puebla, the city where Brother Sebastián lived and rests.', '', '', '', '', ''),
   'listen': [listen('Ars Longa de La Habana', 'polyphony', 'https://www.youtube.com/watch?v=pO2Y64QKAgw')]},
  {'title': 'Cantico delle creature · Frisina', 'lang': 'it', 'sub': k('Cántico de San Francisco', 'Canticle of Saint Francis', 'Cantico di san Francesco', 'Cântico de São Francisco', 'Cantique de saint François', 'Sonnengesang des heiligen Franziskus', 'Canticum'),
   'note': k('«Altísimo, omnipotente, buen Señor»: el cántico de San Francisco, padre de fray Sebastián, que amaba a los animales y a toda la creación.', '“Most High, all-powerful, good Lord”: the canticle of Saint Francis, father of Brother Sebastián, who loved animals and all creation.', '', '', '', '', ''),
   'listen': [listen('Sulla via di Emmaus', 'choir', 'https://www.youtube.com/watch?v=H5MbL8NDk08')]}],
 'playlistLabel': k('Fray Sebastián: escucha las tres piezas seguidas', 'Brother Sebastián: play all three pieces', 'Beato Sebastiano: ascolta tutti i brani', 'Beato Sebastião: ouve todas as peças', 'Bienheureux Sébastien : écoute les trois pièces', 'Seliger Sebastian: alle Stücke anhören', 'Beatus Sebastianus: omnia audi'),
 'bookDeep': {'links': [DCE | {'lang': 'es'}, DCEEN | {'lang': 'en'}],
  'es': {'title': 'Deus caritas est', 'paras': [
   'El 25 de diciembre de 2005, en su primera Navidad como Papa, Benedicto XVI publicó esta encíclica sobre el amor. Su título viene de la primera carta de San Juan: «Dios es amor».',
   'Al comienzo dice una frase que se ha hecho famosa: no se comienza a ser cristiano por una decisión ética o una gran idea, sino por el encuentro con un acontecimiento, con una Persona, que da un nuevo horizonte a la vida.',
   'La primera parte explica la unidad del amor: el amor humano y el amor de Dios no se oponen, sino que Dios lo purifica y lo hace más grande. Amar a Dios y amar al prójimo son inseparables.',
   'En esa parte cita la parábola del rico y Lázaro, el Evangelio de hoy: el rico pide desde el lugar del tormento que alguien avise a sus hermanos. El Papa la usa para mostrar que el amor al prójimo no puede esperar.',
   'La segunda parte trata de la caridad de la Iglesia como comunidad de amor. Recuerda a los diáconos de los Hechos de los Apóstoles y a tantos santos de la caridad, y afirma que la Iglesia no puede descuidar el servicio de la caridad, como no puede omitir los sacramentos y la Palabra.',
   'Fray Sebastián de Aparicio es un ejemplo sencillo de esta encíclica: un hombre que lo dio todo y pasó su vejez sirviendo a los demás por amor de Dios.',
   'La encíclica está gratis en la página del Vaticano. Se lee en una hora.']},
  'en': {'title': 'Deus caritas est', 'paras': [
   'On December 25, 2005, his first Christmas as Pope, Benedict XVI published this encyclical on love. Its title comes from the first letter of Saint John: “God is love.”',
   'At the start he writes a sentence that has become famous: being Christian is not the result of an ethical choice or a lofty idea, but the encounter with an event, a person, which gives life a new horizon.',
   'The first part explains the unity of love: human love and God’s love are not opposed; God purifies it and makes it greater. Love of God and love of neighbor are inseparable.',
   'In that part he cites the parable of the rich man and Lazarus, today’s Gospel: the rich man begs from the place of torment that someone warn his brothers. The Pope uses it to show that love of neighbor cannot wait.',
   'The second part deals with the Church’s charity as a community of love. It recalls the deacons of the Acts of the Apostles and so many saints of charity, and affirms that the Church cannot neglect the service of charity any more than she can neglect the sacraments and the Word.',
   'Brother Sebastián de Aparicio is a simple example of this encyclical: a man who gave everything and spent his old age serving others for the love of God.',
   'The encyclical is free on the Vatican website, in English and Spanish. It can be read in an hour.']}}}

if __name__ == '__main__':
    build(D)
