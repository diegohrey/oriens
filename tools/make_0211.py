import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 11 de febrero de 2027: jueves después de Ceniza, Nuestra Señora de Lourdes', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-11'}
VN = {'label': 'Vatican News · 11 de febrero: fiesta de Nuestra Señora de Lourdes', 'url': 'https://www.vaticannews.va/es/iglesia/news/2019-02/11-de-febrero-fiesta-de-nuestra-senora-de-lourdes.html'}
LEO = {'label': 'Vatican News · El Papa en la gruta de Lourdes de los Jardines Vaticanos, febrero de 2026', 'url': 'https://www.vaticannews.va/es/papa/news/2026-02/el-papa-en-la-gruta-de-lourdes-jardenies-vaticanos-oracion.html'}
B08 = {'label': 'Benedicto XVI · Homilía en la Misa con los enfermos, Lourdes, 15 de septiembre de 2008 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2008/documents/hf_ben-xvi_hom_20080915_lourdes-malati.html'}
B08EN = {'label': 'Benedict XVI · Homily at Mass for the sick, Lourdes, September 15, 2008 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/homilies/2008/documents/hf_ben-xvi_hom_20080915_lourdes-malati.html'}

AM = ('Santa María, / Virgen de Lourdes, / hace casi ciento setenta años / te apareciste en una gruta al pie de los Pirineos / a Bernardita, / una muchacha pobre y sencilla. // '
      'Le sonreíste, / rezaste con ella el rosario / y le pediste oración y penitencia. / Un día le dijiste tu nombre: / yo soy la Inmaculada Concepción. // '
      'Desde entonces, / millones de peregrinos, / muchos de ellos enfermos, / van a Lourdes / a rezar ante la gruta. // '
      'Hoy el Evangelio dice / que el que quiera seguir a Jesús / tome su cruz cada día. // '
      'Madre, / tú conoces la cruz de los enfermos. / Acompaña hoy a los que están en el hospital, / a los que esperan un resultado, / a los que ya no pueden salir de casa / y a los que los cuidan con paciencia. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy es la Jornada Mundial del Enfermo. / Esta noche reza por un enfermo que conozcas, / diciendo su nombre. // '
      'Y si tú estás enfermo, / ofrece tu cansancio a Jesús, / que también cargó la cruz. / No estás solo. // '
      'El salmo de hoy dice: / dichoso el que confía en el Señor; / será como un árbol plantado junto al agua. // '
      'Nuestra Señora de Lourdes, / salud de los enfermos, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Holy Mary, Virgin of Lourdes, almost one hundred seventy years ago you appeared in a grotto at the foot of the Pyrenees to Bernadette, a poor and simple girl. You smiled at her, prayed the rosary with her and asked for prayer and penance. One day you told her your name: I am the Immaculate Conception. '
         'Since then millions of pilgrims, many of them sick, go to Lourdes to pray before the grotto. Today the Gospel says that whoever wishes to follow Jesus must take up his cross each day. '
         'Mother, you know the cross of the sick. Be with those in hospital today, with those waiting for a test result, with those who can no longer leave home, and with those who care for them with patience. Amen.')

D = {'date': '2027-02-11', 'slug': 'nuestra-senora-de-lourdes', 'kind': 'feast', 'era': 'contemporanea',
 'es': {'name': 'Nuestra Señora de Lourdes', 'title': 'Jueves después de Ceniza · Jornada Mundial del Enfermo', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves después de Ceniza · Conmemoración de Nuestra Señora de Lourdes · Dt 30,15-20; Sal 1; Lc 9,22-25',
  'virtue': 'La confianza en la cruz de cada día',
  'gesture': 'Hoy llama o visita a un enfermo y reza por él.',
  'life': ['El 11 de febrero de 1858, Bernardita Soubirous, una muchacha de catorce años de una familia muy pobre de Lourdes, en el sur de Francia, fue a recoger leña junto al río. En la gruta de Massabielle vio a una joven vestida de blanco que le sonrió y rezó con ella el rosario.',
           'La Señora se le apareció varias veces entre febrero y julio de aquel año. Le pidió oración y penitencia por los pecadores, y que se levantara allí una capilla. Un día le indicó que escarbara en el suelo de la gruta, y brotó un manantial que todavía corre. El 25 de marzo, fiesta de la Anunciación, le dijo: «Yo soy la Inmaculada Concepción». El papa Pío IX había proclamado ese dogma cuatro años antes, y Bernardita no entendía esas palabras.',
           'En 1862 el obispo de Tarbes reconoció las apariciones. Bernardita se hizo religiosa en Nevers, partió al cielo en 1879 y fue canonizada en 1933. Lourdes es hoy uno de los grandes santuarios marianos del mundo. La Iglesia ha reconocido como milagrosas algunas curaciones, después de estudios médicos muy rigurosos, pero el gran regalo de Lourdes es la fe y el consuelo que reciben los enfermos.',
           'En 1992 San Juan Pablo II instituyó la Jornada Mundial del Enfermo, que se celebra cada 11 de febrero. En 2027 cae al día siguiente del Miércoles de Ceniza, y por eso la Virgen de Lourdes se recuerda como conmemoración. El 11 de febrero de 2026, el papa León XIV rezó con enfermos ante la gruta de Lourdes de los Jardines Vaticanos y pidió por ellos y por los médicos y enfermeros que los cuidan.'],
  'facts': ['«Yo soy la Inmaculada Concepción», dijo la Virgen a Bernardita el 25 de marzo de 1858.', 'Cada 11 de febrero se celebra la Jornada Mundial del Enfermo, instituida por San Juan Pablo II.', 'En los Jardines Vaticanos hay una réplica de la gruta de Lourdes.'],
  'book': {'title': 'Homilía en la Misa con los enfermos, Lourdes 2008', 'author': 'Benedicto XVI', 'quote': '', 'cite': '', 'note': 'La homilía de Benedicto XVI ante los enfermos en Lourdes, en los ciento cincuenta años de las apariciones, sobre la sonrisa de María y el sufrimiento.'},
  'sources': [EV, VN, LEO],
  'nameNote': 'Bernardita oyó a la Virgen en el dialecto de su tierra: «Que soy era Immaculada Councepciou». Inmaculada quiere decir «sin mancha».'},
 'en': {'name': 'Our Lady of Lourdes', 'title': 'Thursday after Ash Wednesday · World Day of the Sick', 'prayer': PR_EN,
  'liturgy': 'Thursday after Ash Wednesday · Commemoration of Our Lady of Lourdes · Dt 30:15-20; Ps 1; Lk 9:22-25',
  'virtue': 'Trust in the daily cross',
  'gesture': 'Today call or visit someone who is sick and pray for them.',
  'life': ['On February 11, 1858, Bernadette Soubirous, a fourteen-year-old girl from a very poor family in Lourdes, in southern France, went to gather firewood by the river. In the grotto of Massabielle she saw a young woman dressed in white who smiled at her and prayed the rosary with her.',
           'The Lady appeared to her several times between February and July of that year. She asked for prayer and penance for sinners, and for a chapel to be built there. One day she told her to dig in the floor of the grotto, and a spring burst forth that still flows. On March 25, the feast of the Annunciation, she said: “I am the Immaculate Conception.” Pope Pius IX had proclaimed that dogma four years earlier, and Bernadette did not understand the words.',
           'In 1862 the bishop of Tarbes recognized the apparitions. Bernadette became a sister in Nevers, went to heaven in 1879 and was canonized in 1933. Lourdes is today one of the great Marian shrines of the world. The Church has recognized some healings as miraculous after very rigorous medical study, but the great gift of Lourdes is the faith and comfort the sick receive.',
           'In 1992 Saint John Paul II instituted the World Day of the Sick, celebrated each February 11. In 2027 it falls the day after Ash Wednesday, so Our Lady of Lourdes is kept as a commemoration. On February 11, 2026, Pope Leo XIV prayed with the sick before the Lourdes grotto in the Vatican Gardens and prayed for them and for the doctors and nurses who care for them.'],
  'facts': ['“I am the Immaculate Conception,” Our Lady told Bernadette on March 25, 1858.', 'Each February 11 is the World Day of the Sick, instituted by Saint John Paul II.', 'There is a replica of the Lourdes grotto in the Vatican Gardens.'],
  'book': {'title': 'Homily at Mass for the sick, Lourdes 2008', 'author': 'Benedict XVI', 'quote': 'This smile of Mary is for all; but it is directed quite particularly to those who suffer.', 'cite': 'Benedict XVI, Lourdes, September 15, 2008', 'note': 'Benedict XVI’s homily to the sick at Lourdes, on the hundred-fiftieth anniversary of the apparitions, about Mary’s smile and suffering.'},
  'sources': [VN, B08EN],
  'nameNote': 'Bernadette heard Our Lady in her local dialect: “Que soy era Immaculada Councepciou.” Immaculate means “without stain.”'},
 'namesTitle': {'es': 'Qué significa «Inmaculada Concepción»', 'la': 'Quid significet «Immaculata Conceptio»', 'en': 'What “Immaculate Conception” means', 'it': 'Che cosa significa «Immacolata Concezione»', 'pt': 'O que significa «Imaculada Conceição»', 'fr': 'Ce que signifie « Immaculée Conception »', 'de': 'Was „Unbefleckte Empfängnis“ bedeutet', 'pl': 'Co znaczy „Niepokalane Poczęcie”', 'tl': 'Ano ang kahulugan ng «Kalinis-linisang Paglilihi»', 'sw': 'Maana ya «Kukingiwa Dhambi ya Asili»'},
 'short': {
  'it': ('Nostra Signora di Lourdes', 'Giornata mondiale del malato', 'Oggi chiama o visita un malato.', 'Nostra Signora di Lourdes, salute dei malati, prega per noi. Amen.', 'Apparizioni a Bernadette nel 1858.', 'La fiducia nella croce'),
  'pt': ('Nossa Senhora de Lourdes', 'Dia mundial do doente', 'Hoje liga ou visita um doente.', 'Nossa Senhora de Lourdes, saúde dos enfermos, roga por nós. Amém.', 'Aparições a Bernadette em 1858.', 'A confiança na cruz'),
  'fr': ('Notre-Dame de Lourdes', 'Journée mondiale du malade', 'Aujourd’hui, appelle ou visite un malade.', 'Notre-Dame de Lourdes, santé des malades, prie pour nous. Amen.', 'Apparitions à Bernadette en 1858.', 'La confiance dans la croix'),
  'de': ('Unsere Liebe Frau von Lourdes', 'Welttag der Kranken', 'Rufe heute einen Kranken an oder besuche ihn.', 'Unsere Liebe Frau von Lourdes, Heil der Kranken, bitte für uns. Amen.', 'Erscheinungen vor Bernadette 1858.', 'Vertrauen im Kreuz'),
  'la': ('Beata Maria Virgo de Lourdes', 'Dies aegrotorum', 'Hodie aegrotum visita.', 'Salus infirmorum, ora pro nobis. Amen.', 'Apparitiones Bernadettae anno 1858.', 'Fiducia in cruce')},
 'bookShort': ('Homilia ad aegrotos, Lourdes MMVIII', 'Benedictus XVI'),
 'names': {'la': 'Immaculata Conceptio', 'es': 'Inmaculada Concepción', 'it': 'Immacolata Concezione', 'pt': 'Imaculada Conceição', 'fr': 'Immaculée Conception', 'en': 'Immaculate Conception', 'de': 'Unbefleckte Empfängnis', 'pl': 'Niepokalane Poczęcie', 'tl': 'Kalinis-linisang Paglilihi', 'sw': 'Kukingiwa Dhambi ya Asili'},
 'feast': k('11 de febrero', 'February 11', '11 febbraio', '11 de fevereiro', '11 février', '11. Februar', 'III Idus Februarias'),
 'places': [
  {'lat': 43.0975, 'lon': -0.0583, 'year': '1858', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lourdes', 'Gruta de Massabielle: apariciones a Bernardita.'), ('en', 'Lourdes', 'Grotto of Massabielle: apparitions to Bernadette.'), ('it', 'Lourdes', 'Grotta di Massabielle.'), ('pt', 'Lourdes', 'Gruta de Massabielle.'), ('fr', 'Lourdes', 'Grotte de Massabielle.'), ('de', 'Lourdes', 'Grotte von Massabielle.'), ('la', 'Lapurdum', 'Specus Massabielle.')]}},
  {'lat': 46.9896, 'lon': 3.1590, 'year': '1879', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nevers', 'Bernardita, religiosa; allí partió al cielo.'), ('en', 'Nevers', 'Bernadette, a sister; she went to heaven there.'), ('it', 'Nevers', 'Bernadette, religiosa.'), ('pt', 'Nevers', 'Bernadette, religiosa.'), ('fr', 'Nevers', 'Bernadette, religieuse.'), ('de', 'Nevers', 'Bernadette, Ordensfrau.'), ('la', 'Nivernum', 'Bernadetta religiosa.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Nuestra Señora de Lourdes', 'lead': 'El Ave María de Lourdes, que los peregrinos cantan cada noche en la procesión de las antorchas, la antífona gregoriana de la Inmaculada, «Tota pulchra es», y el salmo 1 del día, «Beatus vir», en la música de Monteverdi.'},
                'en': {'title': 'Music for Our Lady of Lourdes', 'lead': 'The Lourdes Ave Maria, which pilgrims sing each night in the torchlight procession, the Gregorian antiphon of the Immaculate, “Tota pulchra es,” and the day’s Psalm 1, “Beatus vir,” set by Monteverdi.'}},
 'hymns': [
  {'title': 'Ave Maria de Lourdes', 'lang': 'fr', 'sub': k('Canto de los peregrinos de Lourdes', 'Song of the Lourdes pilgrims', 'Canto dei pellegrini di Lourdes', 'Canto dos peregrinos de Lourdes', 'Chant des pèlerins de Lourdes', 'Lied der Lourdes-Pilger', 'Canticum peregrinorum'),
   'note': k('La melodía que se canta cada noche en Lourdes durante la procesión de las antorchas, aquí al órgano.', 'The melody sung each night at Lourdes during the torchlight procession, here on the organ.', '', '', '', '', ''),
   'listen': [listen('Daniele Parussini, organista', 'organ', 'https://www.youtube.com/watch?v=Ev4MVwD9TrE')]},
  {'title': 'Tota pulchra es, Maria', 'lang': 'la', 'sub': k('Antífona gregoriana de la Inmaculada', 'Gregorian antiphon of the Immaculate', 'Antifona gregoriana dell’Immacolata', 'Antífona gregoriana da Imaculada', 'Antienne grégorienne de l’Immaculée', 'Gregorianische Antiphon der Unbefleckten', 'Antiphona'),
   'note': k('«Toda hermosa eres, María, y no hay en ti mancha original»: el canto de la Inmaculada Concepción, el nombre que la Virgen dijo a Bernardita.', '“You are all beautiful, Mary, and the original stain is not in you”: the chant of the Immaculate Conception, the name Our Lady told Bernadette.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis, Giovanni Vianini', 'chant', 'https://www.youtube.com/watch?v=IhpoHzAoTy0')]},
  {'title': 'Beatus vir · Monteverdi', 'lang': 'la', 'sub': k('Salmo 1 y salmo 112', 'Psalm 1 and Psalm 112', 'Salmo 1 e salmo 112', 'Salmo 1 e salmo 112', 'Psaume 1 et psaume 112', 'Psalm 1 und Psalm 112', 'Psalmus I'),
   'note': k('«Dichoso el hombre»: así empieza el salmo de hoy. Monteverdi puso estas palabras en una música alegre y luminosa.', '“Blessed is the man”: so begins today’s psalm. Monteverdi set these words to bright and joyful music.', '', '', '', '', ''),
   'listen': [listen('Capriccio Stravagante y Vox Luminis, Skip Sempé', 'polyphony', 'https://www.youtube.com/watch?v=Sa8LvdlIDyI')]}],
 'playlistLabel': k('Nuestra Señora de Lourdes: escucha las tres piezas seguidas', 'Our Lady of Lourdes: play all three pieces', 'Nostra Signora di Lourdes: ascolta tutti i brani', 'Nossa Senhora de Lourdes: ouve todas as peças', 'Notre-Dame de Lourdes : écoute les trois pièces', 'Unsere Liebe Frau von Lourdes: alle Stücke anhören', 'Beata Maria de Lourdes: omnia audi'),
 'bookDeep': {'links': [B08 | {'lang': 'es'}, B08EN | {'lang': 'en'}],
  'es': {'title': 'Homilía en la Misa con los enfermos, Lourdes 2008', 'paras': [
   'En septiembre de 2008, a los ciento cincuenta años de las apariciones, Benedicto XVI peregrinó a Lourdes. El día 15, memoria de la Virgen de los Dolores, celebró la Misa ante la basílica del Rosario con miles de enfermos.',
   'Empieza uniendo dos fiestas: el día anterior se había celebrado la Exaltación de la Cruz, y ese día se recordaba a María junto a la cruz de su Hijo. La compasión de María, dice, es la de una madre que no abandona.',
   'Luego habla de la sonrisa de María. Lo primero que la Virgen enseñó a Bernardita fue a conocer su sonrisa. Y añade que esa sonrisa es para todos, pero de modo especial para los que sufren.',
   'El Papa no esconde el dolor: para cada persona, dice, el sufrimiento es siempre algo extraño, que no se entiende. Por eso invita a los enfermos a volverse hacia María, que conoce las luchas humanas.',
   'Habla también del manantial de la gruta y de las piscinas donde se bañan los peregrinos: del corazón creyente y materno de María brota un agua viva que purifica y sana. Y aclara que Cristo no cura a la manera del mundo, sino entrando él mismo en el sufrimiento para llevarlo con nosotros.',
   'Antes de dar la unción de los enfermos, agradece a los que cuidan a los enfermos, a los voluntarios y a los médicos, y llama a ese servicio de caridad un servicio mariano. Termina con una oración a la Virgen de Lourdes.',
   'La homilía está gratis en la página del Vaticano y se lee en un cuarto de hora. Es un buen texto para leer junto a un enfermo.']},
  'en': {'title': 'Homily at Mass for the sick, Lourdes 2008', 'paras': [
   'In September 2008, on the hundred-fiftieth anniversary of the apparitions, Benedict XVI made a pilgrimage to Lourdes. On the 15th, the memorial of Our Lady of Sorrows, he celebrated Mass before the Basilica of the Rosary with thousands of sick people.',
   'He begins by joining two feasts: the day before was the Exaltation of the Cross, and that day recalled Mary beside her Son’s cross. Mary’s compassion, he says, is that of a mother who does not abandon.',
   'Then he speaks of Mary’s smile. The first thing Our Lady taught Bernadette was to know her smile. And he adds: “This smile of Mary is for all; but it is directed quite particularly to those who suffer.”',
   'The Pope does not hide pain: “For each individual, suffering is always something alien.” So he invites the sick to turn towards Mary, who knows human struggles.',
   'He speaks also of the spring in the grotto and the baths where pilgrims bathe: from Mary’s believing and maternal heart flows living water which purifies and heals. And he explains that Christ is not a healer in the manner of the world; he enters into suffering himself to bear it with us.',
   'Before giving the anointing of the sick, he thanks those who care for the sick, the volunteers and the doctors, and calls that service of charity a Marian service. He ends with a prayer to Our Lady of Lourdes.',
   'The homily is free on the Vatican website and takes about fifteen minutes to read. It is a good text to read beside someone who is sick.']}}}

if __name__ == '__main__':
    build(D)
