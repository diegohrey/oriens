import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 17 de febrero de 2027: miércoles de la I semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-17'}
VN = {'label': 'Vatican News · Santos Siete Fundadores de la Orden de los Siervos de María', 'url': 'https://www.vaticannews.va/es/santos/02/17/ss--siete-fundadores-de-la-orden-de-los-siervos-de-maria--entre-.html'}
MC = {'label': 'Pablo VI · Marialis cultus, exhortación apostólica sobre el culto a la Virgen María, 2 de febrero de 1974 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/es/apost_exhortations/documents/hf_p-vi_exh_19740202_marialis-cultus.html'}
MCEN = {'label': 'Paul VI · Marialis cultus, on devotion to the Blessed Virgin Mary, February 2, 1974 (vatican.va, in Spanish)', 'url': MC['url']}

AM = ('Santos Siete Fundadores, / mercaderes de Florencia, / ricos y respetados, / un día lo dejaron todo / y repartieron sus bienes entre los pobres. // '
      'Se retiraron juntos / a una vida de oración y penitencia, / y en el monte Senario / levantaron unas celdas sencillas / y una pequeña iglesia. // '
      'Quisieron llamarse siervos de María, / para servir a Cristo / con el corazón de su Madre, / con sencillez y alegría. // '
      'Hoy la primera lectura cuenta / que la gran ciudad de Nínive escuchó a Jonás, / se convirtió, / y Dios tuvo compasión de ella. // '
      'Señor, / danos un corazón humilde, / un corazón que se deje convertir, / y enséñanos a servirte, / al lado de María, / en lo pequeño de cada día. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / oh Dios, / crea en mí un corazón puro, / renuévame por dentro con espíritu firme. // '
      'Esta noche, / como los siete amigos de Florencia, / pregúntate qué te sobra / y a quién podrías dárselo. // '
      'Y pídele a la Virgen María / que te enseñe a servir sin hacer ruido, / como ella en la casa de Nazaret. // '
      'Santos Siete Fundadores, / rueguen por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Holy Seven Founders, merchants of Florence, rich and respected, one day you left everything and gave your goods to the poor. You withdrew together to a life of prayer and penance, and on Monte Senario you built simple cells and a small church. You wished to be called servants of Mary, to serve Christ with his Mother’s heart, with simplicity and joy. '
         'Today the Bible tells how the great city of Nineveh listened to Jonah, was converted, and God had compassion on it. '
         'Lord, give us a humble heart, a heart that lets itself be converted, and teach us to serve you, beside Mary, in the small things of each day. Amen.')

D = {'date': '2027-02-17', 'slug': 'siete-santos-fundadores-de-los-servitas', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Siete Santos Fundadores de los Siervos de María', 'title': 'Religiosos de Florencia', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la I semana de Cuaresma · Conmemoración de los Siete Santos Fundadores de los Servitas · Jon 3,1-10; Sal 51; Lc 11,29-32',
  'virtue': 'El servicio humilde',
  'gesture': 'Hoy regala algo que te sobra a quien lo necesite.',
  'life': ['En la Florencia del siglo trece, siete mercaderes ricos pertenecían a una cofradía de laicos que alababa a la Virgen. Hacia 1233 dejaron el comercio, repartieron sus bienes entre los pobres y, el 8 de septiembre de ese año, empezaron una vida en común en las afueras de la ciudad.',
           'En 1234 el obispo de Florencia les dio un terreno en el monte Senario, a unos dieciocho kilómetros, donde construyeron celdas sencillas y una pequeña iglesia. Vivían en oración, penitencia y trabajo. En 1239 un legado del Papa les dio la Regla de San Agustín, y se llamaron Siervos de María.',
           'Sus nombres eran Bonfiglio, que los guiaba, Bonagiunta, Manetto, Amadio, Sostegno, Uguccione y Alessio. La orden pasó momentos difíciles, en que estuvo a punto de desaparecer; San Felipe Benicio consiguió su reconocimiento, y en 1304 el papa Benedicto XI la aprobó definitivamente.',
           'Alessio Falconieri fue el último en partir al cielo, el 17 de febrero de 1310, con casi ciento diez años; por eso la Iglesia los recuerda juntos ese día. León XIII los canonizó a los siete en 1888. Los servitas han difundido por el mundo la devoción a la Virgen de los Dolores.'],
  'facts': ['Eran siete mercaderes de Florencia que repartieron sus bienes entre los pobres.', 'Alessio, el último de ellos, partió al cielo con casi ciento diez años.', 'León XIII los canonizó juntos en 1888.'],
  'book': {'title': 'Marialis cultus', 'author': 'Pablo VI, 1974', 'quote': 'María es la «Virgen oyente», que acoge con fe la palabra de Dios.', 'cite': 'Marialis cultus, primera parte', 'note': 'La exhortación de Pablo VI sobre la verdadera devoción a la Virgen, con su propuesta del Ángelus y del Rosario.'},
  'sources': [EV, VN, MC],
  'nameNote': '«Servita» viene del latín servus, «siervo»: los Siervos de María.'},
 'en': {'name': 'Seven Holy Founders of the Servants of Mary', 'title': 'Religious of Florence', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the First Week of Lent · Commemoration of the Seven Holy Founders of the Servites · Jon 3:1-10; Ps 51; Lk 11:29-32',
  'virtue': 'Humble service',
  'gesture': 'Today give something you do not need to someone who does.',
  'life': ['In thirteenth-century Florence, seven rich merchants belonged to a lay confraternity that sang the praises of the Virgin. Around 1233 they left commerce, gave their goods to the poor and, on September 8 of that year, began a common life on the outskirts of the city.',
           'In 1234 the bishop of Florence gave them land on Monte Senario, about eighteen kilometers away, where they built simple cells and a small church. They lived in prayer, penance and work. In 1239 a papal legate gave them the Rule of Saint Augustine, and they were called the Servants of Mary.',
           'Their names were Bonfiglio, who led them, Bonagiunta, Manetto, Amadio, Sostegno, Uguccione and Alessio. The Order went through hard times when it nearly disappeared; Saint Philip Benizi secured its recognition, and in 1304 Pope Benedict XI gave it final approval.',
           'Alessio Falconieri was the last to go to heaven, on February 17, 1310, at almost one hundred and ten; that is why the Church remembers them together on that day. Leo XIII canonized all seven in 1888. The Servites have spread devotion to Our Lady of Sorrows throughout the world.'],
  'facts': ['They were seven merchants of Florence who gave their goods to the poor.', 'Alessio, the last of them, went to heaven at almost one hundred and ten.', 'Leo XIII canonized them together in 1888.'],
  'book': {'title': 'Marialis cultus', 'author': 'Paul VI, 1974', 'quote': '', 'cite': '', 'note': 'Paul VI’s exhortation on true devotion to the Virgin, recommending the Angelus and the Rosary.'},
  'sources': [MCEN, VN],
  'nameNote': '“Servite” comes from the Latin servus, “servant”: the Servants of Mary.'},
 'short': {
  'it': ('Sette Santi Fondatori dei Servi di Maria', 'Religiosi di Firenze', 'Oggi dona qualcosa che ti avanza.', 'Santi Sette Fondatori, pregate per noi. Amen.', 'Mercanti fiorentini, poi Servi di Maria.', 'Il servizio umile'),
  'pt': ('Sete Santos Fundadores dos Servitas', 'Religiosos de Florença', 'Hoje dá algo que te sobra.', 'Santos Sete Fundadores, rogai por nós. Amém.', 'Mercadores florentinos, depois Servos de Maria.', 'O serviço humilde'),
  'fr': ('Sept saints fondateurs des Servites', 'Religieux de Florence', 'Aujourd’hui, donne ce que tu as en trop.', 'Saints sept fondateurs, priez pour nous. Amen.', 'Marchands florentins devenus Servites de Marie.', 'Le service humble'),
  'de': ('Sieben heilige Gründer der Serviten', 'Ordensleute aus Florenz', 'Verschenke heute etwas, das du nicht brauchst.', 'Heilige sieben Gründer, bittet für uns. Amen.', 'Florentiner Kaufleute, dann Diener Mariens.', 'Demütiger Dienst'),
  'la': ('Septem Sancti Fundatores Servorum Mariae', 'Religiosi Florentini', 'Hodie da quod tibi superest.', 'Sancti septem Fundatores, orate pro nobis. Amen.', 'Mercatores Florentini, deinde Servi Mariae.', 'Humile servitium')},
 'bookShort': ('Marialis cultus', 'Paulus VI'),
 'names': {'la': 'Servi Mariae', 'es': 'Siervos de María', 'it': 'Servi di Maria', 'pt': 'Servos de Maria', 'fr': 'Servites de Marie', 'en': 'Servants of Mary', 'de': 'Diener Mariens', 'pl': 'Słudzy Maryi', 'tl': 'Mga Lingkod ni Maria', 'sw': 'Watumishi wa Maria'},
 'namesTitle': {'es': 'Qué significa «Siervos de María»', 'la': 'Quid significet «Servi Mariae»', 'en': 'What “Servants of Mary” means', 'it': 'Che cosa significa «Servi di Maria»', 'pt': 'O que significa «Servos de Maria»', 'fr': 'Ce que signifie « Servites de Marie »', 'de': 'Was „Diener Mariens“ bedeutet', 'pl': 'Co znaczy „Słudzy Maryi”', 'tl': 'Ano ang kahulugan ng «Mga Lingkod ni Maria»', 'sw': 'Maana ya «Watumishi wa Maria»'},
 'feast': k('17 de febrero', 'February 17', '17 febbraio', '17 de fevereiro', '17 février', '17. Februar', 'XIII Kalendas Martias'),
 'places': [
  {'lat': 43.8960, 'lon': 11.3480, 'year': '1234', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Monte Senario', 'Primeras celdas de los Siervos de María.'), ('en', 'Monte Senario', 'First cells of the Servants of Mary.'), ('it', 'Monte Senario', 'Prime celle dei Servi di Maria.'), ('pt', 'Monte Senario', 'Primeiras celas dos Servitas.'), ('fr', 'Mont Senario', 'Premières cellules des Servites.'), ('de', 'Monte Senario', 'Erste Zellen der Serviten.'), ('la', 'Mons Senarius', 'Primae cellae Servorum Mariae.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los Siete Santos Fundadores', 'lead': 'El «Stabat Mater» de Pergolesi, para la Virgen de los Dolores que los servitas veneran, el himno «Ave maris stella», y el salmo 51 del día, «Crea en mí, oh Dios, un corazón puro», en la música de Brahms.'},
                'en': {'title': 'Music for the Seven Holy Founders', 'lead': 'Pergolesi’s “Stabat Mater,” for Our Lady of Sorrows whom the Servites honor, the hymn “Ave maris stella,” and the day’s Psalm 51, “Create in me a clean heart, O God,” set by Brahms.'}},
 'hymns': [
  {'title': 'Stabat Mater · Pergolesi', 'lang': 'la', 'sub': k('Secuencia de la Virgen de los Dolores', 'Sequence of Our Lady of Sorrows', 'Sequenza dell’Addolorata', 'Sequência de Nossa Senhora das Dores', 'Séquence de Notre-Dame des Douleurs', 'Sequenz der Schmerzhaften Mutter', 'Sequentia'),
   'note': k('«Estaba la Madre dolorosa junto a la cruz»: el primer movimiento de la obra de Pergolesi, para la Virgen que los servitas aprendieron a acompañar en su dolor.', '“The sorrowful Mother stood beside the cross”: the first movement of Pergolesi’s work, for the Virgin the Servites learned to accompany in her sorrow.', '', '', '', '', ''),
   'listen': [listen('Margaret Marshall', 'voice', 'https://www.youtube.com/watch?v=2MR63GfUnMw')]},
  {'title': 'Ave maris stella', 'lang': 'la', 'sub': k('Himno mariano gregoriano', 'Gregorian Marian hymn', 'Inno mariano gregoriano', 'Hino mariano gregoriano', 'Hymne mariale grégorienne', 'Gregorianischer Marienhymnus', 'Hymnus'),
   'note': k('«Salve, estrella del mar»: el antiguo himno de Vísperas de la Virgen, que la Iglesia canta desde hace más de mil años.', '“Hail, star of the sea”: the ancient Vespers hymn of the Virgin.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis, Giovanni Vianini', 'chant', 'https://www.youtube.com/watch?v=NOipola4doE')]},
  {'title': 'Schaffe in mir, Gott · Brahms', 'lang': 'de', 'sub': k('Salmo 51', 'Psalm 51', 'Salmo 51', 'Salmo 51', 'Psaume 51', 'Psalm 51', 'Psalmus L'),
   'note': k('El salmo responsorial de hoy, «Crea en mí, oh Dios, un corazón puro», en un motete de Johannes Brahms.', 'Today’s responsorial psalm, “Create in me a clean heart, O God,” in a motet by Johannes Brahms.', '', '', '', '', ''),
   'listen': [listen('Pacific Chorale', 'choir', 'https://www.youtube.com/watch?v=3qGARDlYdJ0')]}],
 'playlistLabel': k('Siete Santos Fundadores: escucha las tres piezas seguidas', 'Seven Holy Founders: play all three pieces', 'Sette Santi Fondatori: ascolta tutti i brani', 'Sete Santos Fundadores: ouve todas as peças', 'Sept saints fondateurs : écoute les trois pièces', 'Sieben heilige Gründer: alle Stücke anhören', 'Septem Fundatores: omnia audi'),
 'bookDeep': {'links': [MC | {'lang': 'es'}],
  'es': {'title': 'Marialis cultus', 'paras': [
   'El 2 de febrero de 1974 Pablo VI publicó una exhortación apostólica sobre el culto a la Virgen María. Quería ayudar a que la devoción mariana se renovara según el espíritu del Concilio Vaticano II.',
   'La primera parte recorre el lugar de María en la liturgia renovada: el calendario, el Misal, el Leccionario y la Liturgia de las Horas. Y la presenta como modelo de la Iglesia cuando rinde culto a Dios.',
   'Pablo VI describe a María con cuatro rasgos: es la Virgen oyente, que acoge con fe la palabra de Dios; la Virgen orante; la Virgen madre; y la Virgen oferente, que presenta a su Hijo en el templo y lo acompaña hasta la cruz.',
   'La segunda parte pide que toda devoción a María tenga raíces en la Trinidad, en Cristo y en la Iglesia, y propone cuatro orientaciones: bíblica, litúrgica, ecuménica y antropológica. También advierte contra exageraciones y devociones vacías.',
   'La tercera parte habla del Ángelus, que según el Papa no necesita cambios, y del Rosario, al que llama una oración excelente, recomendada sobre todo en familia.',
   'Para unos religiosos que se llamaron siervos de María, esta exhortación es un buen espejo: servir a la Virgen es aprender de ella a escuchar, a rezar y a ofrecerse con Cristo.',
   'La exhortación está gratis en la página del Vaticano y se lee en una hora y media, o por partes.']},
  'en': {'title': 'Marialis cultus', 'paras': [
   'On February 2, 1974, Paul VI published an apostolic exhortation on devotion to the Virgin Mary. He wanted Marian devotion to be renewed in the spirit of the Second Vatican Council.',
   'The first part goes through Mary’s place in the renewed liturgy: the calendar, the Missal, the Lectionary and the Liturgy of the Hours. And it presents her as the model of the Church in its worship of God.',
   'Paul VI describes Mary with four traits: the attentive Virgin, who receives God’s word in faith; the Virgin at prayer; the Virgin mother; and the Virgin presenting offerings, who presents her Son in the temple and accompanies him to the cross.',
   'The second part asks that all devotion to Mary be rooted in the Trinity, in Christ and in the Church, and proposes four guidelines: biblical, liturgical, ecumenical and anthropological. It also warns against exaggerations and empty devotions.',
   'The third part speaks of the Angelus, which the Pope says needs no change, and of the Rosary, which he calls an excellent prayer, recommended especially in the family.',
   'For religious who called themselves servants of Mary, this exhortation is a good mirror: to serve the Virgin is to learn from her to listen, to pray and to offer oneself with Christ.',
   'The exhortation is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
