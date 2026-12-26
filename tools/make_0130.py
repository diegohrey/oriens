import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 30 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-30'}
CE = {'label': 'Catholic Encyclopedia · St. Hyacintha Mariscotti (New Advent)', 'url': 'https://www.newadvent.org/cathen/07591c.htm'}
MV = {'label': 'Francisco · Misericordiae vultus, bula del Jubileo de la Misericordia, 11 de abril de 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/bulls/documents/papa-francesco_bolla_20150411_misericordiae-vultus.html'}
MVPDF = {'label': 'Francisco · Misericordiae vultus, en PDF (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/bulls/documents/papa-francesco_bolla_20150411_misericordiae-vultus.pdf'}
MVEN = {'label': 'Francis · Misericordiae vultus, bull of the Jubilee of Mercy (vatican.va, in Spanish)', 'url': MV['url']}

AM = ('Santa Jacinta Mariscotti, / querías casarte, / y cuando eligieron a tu hermana / entraste al convento con el corazón herido. // '
      'Durante años viviste allí con lujos y comodidades, / sin darle a Dios todo tu corazón. // '
      'Pero una enfermedad grave / y las palabras de tu confesor / te despertaron. / Pediste perdón delante de tus hermanas / y empezaste una vida nueva. // '
      'Desde entonces cuidaste a los enfermos, / a los presos / y a los pobres que tenían vergüenza de pedir, / y buscaste casa para los ancianos. // '
      'Hoy el Evangelio cuenta / que Jesús calmó la tormenta en el lago. // '
      'Señor, / calma también las tormentas de nuestro corazón. / Cambia lo que tengas que cambiar, / y haznos misericordiosos con los que sufren. // '
      'Santa María, / madre de misericordia, / ruega por nosotros. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Santa Jacinta empezó tarde / a darle todo a Dios, / y llegó a ser santa. / Nunca es tarde para volver. // '
      'Esta noche entrégale a Jesús / la tormenta que llevas dentro, / y escúchalo decir: / ¿por qué tienen miedo? // '
      'Y piensa en un enfermo, / un preso / o un anciano solo. / Reza por él, / y si puedes, / mañana haz algo por alguien así, con cariño. // '
      'Santa Jacinta, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Hyacintha Mariscotti, you wanted to marry, and when your sister was chosen instead you entered the convent with a wounded heart. For years you lived there with luxuries and comforts, without giving God your whole heart. '
         'But a serious illness and your confessor’s words woke you up. You asked forgiveness before your sisters and began a new life. From then on you cared for the sick, for prisoners and for the poor who were ashamed to beg, and you sought a home for the elderly. '
         'Today the Gospel tells how Jesus calmed the storm on the lake. Lord, calm the storms of our hearts too. Change what you need to change, and make us merciful to those who suffer. Holy Mary, mother of mercy, pray for us. Amen.')

D = {'date': '2027-01-30', 'slug': 'santa-jacinta-mariscotti', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Jacinta Mariscotti', 'title': 'Virgen, terciaria franciscana', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la III semana del tiempo ordinario · memoria libre de Santa María en sábado · el Martirologio recuerda a Santa Jacinta Mariscotti · Heb 11,1-2.8-19; Cántico Lc 1,69-75; Mc 4,35-41',
  'virtue': 'La conversión que se vuelve misericordia',
  'gesture': 'Hoy haz algo concreto por un enfermo, un anciano o alguien que pasa necesidad.',
  'life': ['Jacinta nació en 1585 en Vignanello, cerca de Viterbo, en el centro de Italia, en una familia noble. La bautizaron con el nombre de Clarisa y se educó en el convento de San Bernardino de Viterbo, donde ya era monja una de sus hermanas.',
           'Hacia los veinte años esperaba casarse con un marqués, pero él eligió a su hermana menor. Dolida, entró en el mismo convento de San Bernardino, de la Tercera Orden de San Francisco, y tomó el nombre de Jacinta. Durante unos diez años vivió allí con lujos y comodidades, aunque guardó la fe y la oración.',
           'Una enfermedad grave y la insistencia de su confesor la hicieron cambiar. Confesó públicamente sus faltas ante la comunidad, dejó los vestidos caros y empezó una vida de oración y penitencia. Tuvo gran devoción a la Virgen María, a la Eucaristía y a la Pasión de Cristo, y cuidó a los enfermos durante una epidemia en Viterbo.',
           'Fundó dos cofradías, llamadas Oblatos de María: una recogía limosnas para los convalecientes, para los pobres que no se atrevían a pedir y para los presos; la otra daba casa a los ancianos. Partió al cielo en Viterbo el 30 de enero de 1640. Benedicto XIII la beatificó en 1726 y Pío VII la canonizó en 1807.'],
  'facts': ['La bautizaron con el nombre de Clarisa; Jacinta fue su nombre de religiosa.', 'Fundó cofradías para ayudar a convalecientes, presos, pobres y ancianos.', 'Pío VII la canonizó en 1807.'],
  'book': {'title': 'Misericordiae vultus', 'author': 'Papa Francisco, 2015', 'quote': 'Jesucristo es el rostro de la misericordia del Padre.', 'cite': 'Misericordiae vultus, 1', 'note': 'La bula del Jubileo de la Misericordia, con las obras de misericordia que Jacinta vivió en Viterbo.'},
  'sources': [EV, CE, MV],
  'nameNote': '«Jacinta» viene del griego hyákinthos, el nombre de una flor. Su nombre de bautismo era Clarisa.'},
 'en': {'name': 'Saint Hyacintha Mariscotti', 'title': 'Virgin, Franciscan tertiary', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Third Week in Ordinary Time · optional memorial of the Blessed Virgin Mary on Saturday · the Martyrology remembers Saint Hyacintha Mariscotti · Heb 11:1-2, 8-19; Canticle Lk 1:69-75; Mk 4:35-41',
  'virtue': 'Conversion that becomes mercy',
  'gesture': 'Today do something concrete for someone sick, elderly or in need.',
  'life': ['Hyacintha was born in 1585 at Vignanello, near Viterbo in central Italy, into a noble family. She was baptized Clarice and was educated at the convent of Saint Bernardine in Viterbo, where one of her sisters was already a nun.',
           'At about twenty she hoped to marry a marquis, but he chose her younger sister. Hurt, she entered the same convent of Saint Bernardine, of the Third Order of Saint Francis, and took the name Hyacintha. For about ten years she lived there with luxuries and comforts, though she kept her faith and prayer.',
           'A serious illness and her confessor’s insistence changed her. She publicly confessed her faults before the community, gave up her costly clothes and began a life of prayer and penance. She had great devotion to the Virgin Mary, the Eucharist and the Passion of Christ, and nursed the sick during an epidemic in Viterbo.',
           'She founded two confraternities, called the Oblates of Mary: one collected alms for convalescents, for the poor who were ashamed to beg and for prisoners; the other gave a home to the elderly. She went to heaven in Viterbo on January 30, 1640. Benedict XIII beatified her in 1726 and Pius VII canonized her in 1807.'],
  'facts': ['She was baptized Clarice; Hyacintha was her name in religion.', 'She founded confraternities to help convalescents, prisoners, the poor and the elderly.', 'Pius VII canonized her in 1807.'],
  'book': {'title': 'Misericordiae vultus', 'author': 'Pope Francis, 2015', 'quote': 'Jesus Christ is the face of the Father’s mercy.', 'cite': 'Misericordiae vultus, 1', 'note': 'The bull of the Jubilee of Mercy, with the works of mercy Hyacintha lived in Viterbo.'},
  'sources': [CE, MVEN],
  'nameNote': '“Hyacintha” comes from the Greek hyakinthos, the name of a flower. Her baptismal name was Clarice.'},
 'short': {
  'it': ('Santa Giacinta Marescotti', 'Vergine, terziaria francescana', 'Oggi fa’ qualcosa per un malato o un anziano.', 'Santa Giacinta, prega per noi. Amen.', 'Convertita dopo una grave malattia, servì malati, poveri e carcerati a Viterbo.', 'La conversione che diventa misericordia'),
  'pt': ('Santa Jacinta Marescotti', 'Virgem, terceira franciscana', 'Hoje faz algo por um doente ou um idoso.', 'Santa Jacinta, roga por nós. Amém.', 'Convertida após uma doença grave, serviu doentes, pobres e presos em Viterbo.', 'A conversão que se torna misericórdia'),
  'fr': ('Sainte Hyacinthe Mariscotti', 'Vierge, tertiaire franciscaine', 'Aujourd’hui, fais quelque chose pour un malade ou une personne âgée.', 'Sainte Hyacinthe, prie pour nous. Amen.', 'Convertie après une grave maladie, elle servit malades, pauvres et prisonniers à Viterbe.', 'La conversion qui devient miséricorde'),
  'de': ('Heilige Hyazintha Mariscotti', 'Jungfrau, Franziskanertertiarin', 'Tu heute etwas für einen Kranken oder alten Menschen.', 'Heilige Hyazintha, bitte für uns. Amen.', 'Nach schwerer Krankheit bekehrt, diente sie in Viterbo Kranken, Armen und Gefangenen.', 'Bekehrung, die zur Barmherzigkeit wird'),
  'la': ('Sancta Hyacintha Mariscotti', 'Virgo', 'Hodie aliquid fac pro aegroto aut sene.', 'Sancta Hyacintha, ora pro nobis. Amen.', 'Viterbii aegrotis, pauperibus et captivis servivit.', 'Conversio in misericordiam')},
 'bookShort': ('Misericordiae vultus', 'Franciscus'),
 'names': {'la': 'Hyacintha', 'es': 'Jacinta', 'it': 'Giacinta', 'pt': 'Jacinta', 'fr': 'Hyacinthe', 'en': 'Hyacintha', 'de': 'Hyazintha', 'pl': 'Hiacynta', 'tl': 'Jacinta', 'sw': 'Jacinta'},
 'feast': k('30 de enero', 'January 30', '30 gennaio', '30 de janeiro', '30 janvier', '30. Januar', 'Die XXX Ianuarii'),
 'places': [
  {'lat': 42.3836, 'lon': 12.2797, 'year': '1585', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Vignanello', 'Nace en una familia noble.'), ('en', 'Vignanello', 'Born into a noble family.'), ('it', 'Vignanello', 'Nasce in una famiglia nobile.'), ('pt', 'Vignanello', 'Nasce numa família nobre.'), ('fr', 'Vignanello', 'Naît dans une famille noble.'), ('de', 'Vignanello', 'Geboren in einer Adelsfamilie.'), ('la', 'Vineanellum', 'Nascitur.')]}},
  {'lat': 42.4207, 'lon': 12.1077, 'year': '1640', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Viterbo', 'Sirve a enfermos, pobres y presos.'), ('en', 'Viterbo', 'Serves the sick, the poor and prisoners.'), ('it', 'Viterbo', 'Serve malati, poveri e carcerati.'), ('pt', 'Viterbo', 'Serve doentes, pobres e presos.'), ('fr', 'Viterbe', 'Sert malades, pauvres et prisonniers.'), ('de', 'Viterbo', 'Dient Kranken, Armen und Gefangenen.'), ('la', 'Viterbium', 'Pauperibus servit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Jacinta', 'lead': 'Para un sábado de la Virgen y una santa que amó la Eucaristía y la Pasión: la antífona «Madre del Redentor», que se canta hasta el 2 de febrero, el «Ave verum» de Mozart y el «Stabat Mater».'},
                'en': {'title': 'Music for Saint Hyacintha', 'lead': 'For a Saturday of Our Lady and a saint who loved the Eucharist and the Passion: the antiphon “Loving Mother of the Redeemer,” sung until February 2, Mozart’s “Ave verum” and the “Stabat Mater.”'}},
 'hymns': [
  {'title': 'Alma Redemptoris Mater', 'lang': 'la', 'sub': k('Antífona mariana hasta el 2 de febrero', 'Marian antiphon until February 2', 'Antifona mariana fino al 2 febbraio', 'Antífona mariana até 2 de fevereiro', 'Antienne mariale jusqu’au 2 février', 'Marianische Antiphon bis 2. Februar', 'Antiphona'),
   'note': k('«Madre del Redentor, puerta del cielo, estrella del mar, socorre al pueblo que cae y quiere levantarse.» Una oración para quien, como Jacinta, quiere empezar de nuevo.', '“Loving Mother of the Redeemer, gate of heaven, star of the sea, help your people who fall and long to rise.” A prayer for whoever, like Hyacintha, wants to begin again.', '', '', '', '', ''),
   'latin': ['Alma Redemptoris Mater, quae pervia caeli\nporta manes, et stella maris,\nsuccurre cadenti, surgere qui curat, populo.'],
   'tr': k(['Madre del Redentor, que eres puerta abierta del cielo\ny estrella del mar,\nsocorre al pueblo que cae y quiere levantarse.'], ['Loving Mother of the Redeemer, open gate of heaven\nand star of the sea,\nhelp your people who fall and long to rise.'], [''], [''], [''], [''], ['']),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=6PlhNc-sRFo')]},
  {'title': 'Ave verum corpus · Mozart', 'lang': 'la', 'sub': k('Motete eucarístico', 'Eucharistic motet', 'Mottetto eucaristico', 'Moteto eucarístico', 'Motet eucharistique', 'Eucharistische Motette', 'Motetum'),
   'note': k('«Salve, verdadero cuerpo nacido de María Virgen»: la Eucaristía y la Pasión juntas, como en la devoción de Jacinta, cantadas por los Niños Cantores de Viena.', '“Hail, true body born of the Virgin Mary”: the Eucharist and the Passion together, as in Hyacintha’s devotion, sung by the Vienna Boys Choir.', '', '', '', '', ''),
   'listen': [listen('Niños Cantores de Viena', 'choir', 'https://www.youtube.com/watch?v=spZ9FufCQT0')]},
  {'title': 'Stabat Mater', 'lang': 'la', 'sub': k('Secuencia gregoriana de la Virgen Dolorosa', 'Gregorian sequence of Our Lady of Sorrows', 'Sequenza gregoriana', 'Sequência gregoriana', 'Séquence grégorienne', 'Gregorianische Sequenz', 'Sequentia'),
   'note': k('«Estaba la Madre dolorosa junto a la cruz»: el canto franciscano de la Pasión, que Jacinta tanto meditó.', '“The sorrowful Mother stood beside the cross”: the Franciscan song of the Passion that Hyacintha meditated so much.', '', '', '', '', ''),
   'listen': [listen('Schola liturgiczna WSD Paulinów', 'chant', 'https://www.youtube.com/watch?v=SAB2dR6-1vA')]}],
 'playlistLabel': k('Santa Jacinta: escucha las tres piezas seguidas', 'Saint Hyacintha: play all three pieces', 'Santa Giacinta: ascolta tutti i brani', 'Santa Jacinta: ouve todas as peças', 'Sainte Hyacinthe : écoute les trois pièces', 'Heilige Hyazintha: alle Stücke anhören', 'Sancta Hyacintha: omnia audi'),
 'bookDeep': {'links': [MV | {'lang': 'es'}, MVPDF | {'lang': 'es'}],
  'es': {'title': 'Misericordiae vultus', 'paras': [
   'El 11 de abril de 2015 el papa Francisco convocó el Jubileo extraordinario de la Misericordia con una bula que empieza así: Jesucristo es el rostro de la misericordia del Padre.',
   'La primera parte mira a Dios. En Jesús, dice el Papa, la misericordia se hizo viva y visible: en sus gestos con los enfermos, con los pecadores, con los que nadie quería. Las parábolas de la oveja perdida, de la moneda y del hijo pródigo muestran a un Dios que sale a buscar.',
   'Después mira a la Iglesia. Francisco escribe que la misericordia es la viga maestra que sostiene la vida de la Iglesia. Sin el testimonio del perdón, la vida de la Iglesia se vuelve estéril.',
   'En el número quince pide redescubrir las obras de misericordia. Las corporales: dar de comer al hambriento, dar de beber al sediento, vestir al desnudo, acoger al forastero, asistir a los enfermos, visitar a los presos y enterrar a los difuntos. Y las espirituales: aconsejar, enseñar, corregir, consolar, perdonar, soportar con paciencia y rezar por vivos y difuntos.',
   'Esa lista parece escrita para Santa Jacinta. Después de su conversión hizo, en Viterbo, casi todas esas obras: cuidó enfermos, buscó ayuda para los presos y para los pobres que no se atrevían a pedir, y dio casa a los ancianos.',
   'La bula recuerda también que la misericordia empieza por dejarse perdonar. Jacinta lo vivió: antes de ayudar a otros pidió perdón ante sus hermanas.',
   'El texto completo está gratis en la página del Vaticano, en la web y en PDF. Se lee en unos cuarenta minutos, y el número quince solo, en cinco.']},
  'en': {'title': 'Misericordiae vultus', 'paras': [
   'On April 11, 2015, Pope Francis called the Extraordinary Jubilee of Mercy with a bull that begins: Jesus Christ is the face of the Father’s mercy.',
   'The first part looks at God. In Jesus, the Pope says, mercy became living and visible: in his gestures toward the sick, toward sinners, toward those nobody wanted. The parables of the lost sheep, the lost coin and the prodigal son show a God who goes out to search.',
   'Then he looks at the Church. Francis writes that mercy is the beam that holds up the life of the Church. Without the witness of forgiveness, the Church’s life becomes barren.',
   'In number fifteen he asks us to rediscover the works of mercy. The corporal ones: feed the hungry, give drink to the thirsty, clothe the naked, welcome the stranger, care for the sick, visit prisoners and bury the dead. And the spiritual ones: counsel, teach, correct, comfort, forgive, bear wrongs patiently and pray for the living and the dead.',
   'That list seems written for Saint Hyacintha. After her conversion she did almost all of those works in Viterbo: she cared for the sick, sought help for prisoners and for the poor who were ashamed to beg, and gave a home to the elderly.',
   'The bull also recalls that mercy begins by letting ourselves be forgiven. Hyacintha lived it: before helping others, she asked forgiveness before her sisters.',
   'The full text is free on the Vatican website, in Spanish and other languages. Number fifteen alone takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
