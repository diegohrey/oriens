import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 16 de abril de 2027: viernes de la III semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-16'}
VN = {'label': 'Vatican News · Santos del 16 de abril: Santa Bernardita Soubirous', 'url': 'https://www.vaticannews.va/es/santos/04/16.html'}
CP = {'label': 'Benedicto XVI · Audiencia general del 3 de septiembre de 2008: la conversión de San Pablo (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080903.html'}
CPEN = {'label': 'Benedict XVI · General Audience, September 3, 2008: Saint Paul’s conversion (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2008/documents/hf_ben-xvi_aud_20080903.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / el que come mi carne y bebe mi sangre / habita en mí y yo en él. / Como el Padre que vive me ha enviado / y yo vivo por el Padre, / así el que me come vivirá por mí. // '
      'Hoy los Hechos cuentan / que Saulo iba camino de Damasco / y una luz del cielo lo envolvió. / Oyó tu voz que le decía: / Saulo, Saulo, ¿por qué me persigues? / Quedó ciego tres días, / y Ananías le impuso las manos, / recobró la vista y se bautizó. // '
      'Señor, / sal hoy a mi encuentro en el camino, / quítame lo que me impide verte, / y quédate hoy conmigo, Señor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / id al mundo entero / y proclamad el Evangelio. // '
      'Hoy recordamos a Santa Bernardita, / la muchacha pobre de Lourdes / a quien la Virgen se apareció en la gruta. / Ella decía que no le tocaba hacer creer a nadie, / solo contar lo que había visto. // '
      'Esta noche, / antes de dormir, / reza un avemaría / por los enfermos que tú conoces, / y por los que los cuidan. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: whoever eats my flesh and drinks my blood remains in me and I in him. Just as the living Father sent me and I live because of the Father, so whoever eats me will live because of me. Today the Acts tell us that Saul was on the road to Damascus and a light from heaven flashed around him. '
         'He heard your voice saying: Saul, Saul, why are you persecuting me? He was blind for three days, and Ananias laid hands on him; he regained his sight and was baptized. Lord, come to meet me on the road today, take away whatever keeps me from seeing you, and stay with me. Amen.')

D = {'date': '2027-04-16', 'slug': 'santa-bernardita-soubirous', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Bernardita Soubirous', 'title': 'La muchacha de Lourdes que vio a la Virgen', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la III semana de Pascua · Hch 9,1-20; Sal 116; Jn 6,52-59',
  'virtue': 'Sencillez',
  'gesture': 'Hoy reza un avemaría por un enfermo que conozcas.',
  'life': ['Bernardita Soubirous nació en Lourdes, en el sur de Francia, el 7 de enero de 1844. Era la mayor de una familia de molineros que se quedó muy pobre. De niña estuvo a menudo enferma y apenas sabía leer.',
           'El 11 de febrero de 1858, cuando tenía catorce años, vio en la gruta de Massabielle a una Señora vestida de blanco. Entre febrero y julio la vio dieciocho veces. El 25 de marzo la Señora le dijo: «Yo soy la Inmaculada Concepción».',
           'Bernardita contó siempre lo mismo, con sencillez, ante muchas preguntas y sospechas. No buscó ser famosa. En 1866 entró en las Hermanas de la Caridad de Nevers, donde sirvió en la enfermería y vivió escondida, con mala salud, ofreciendo sus dolores.',
           'Partió a la casa del Padre en Nevers el 16 de abril de 1879, con treinta y cinco años. Pío XI la canonizó el 8 de diciembre de 1933. Su cuerpo descansa en la capilla del convento de Nevers, y muchos peregrinos van a rezar allí.'],
  'facts': ['Santa Bernardita vio a la Virgen dieciocho veces en la gruta de Massabielle en 1858.', 'En 1866 entró en las Hermanas de la Caridad de Nevers.', 'Pío XI la canonizó el 8 de diciembre de 1933.'],
  'book': {'title': 'La conversión de San Pablo', 'author': 'Benedicto XVI, 2008', 'quote': 'Sólo somos cristianos si nos encontramos con Cristo.', 'cite': 'Audiencia general del 3 de septiembre de 2008', 'note': 'La catequesis de Benedicto XVI sobre el encuentro de Saulo con Cristo en el camino de Damasco, la primera lectura de hoy.'},
  'sources': [EV, VN, CP],
  'nameNote': 'Bernardita es el diminutivo de Bernarda, del germánico «bern» y «hard», fuerte como un oso.'},
 'en': {'name': 'Saint Bernadette Soubirous', 'title': 'The girl of Lourdes who saw Our Lady', 'prayer': PR_EN,
  'liturgy': 'Friday of the Third Week of Easter · Acts 9:1-20; Ps 117; Jn 6:52-59',
  'virtue': 'Simplicity',
  'gesture': 'Today pray a Hail Mary for a sick person you know.',
  'life': ['Bernadette Soubirous was born in Lourdes, in the south of France, on January 7, 1844. She was the eldest of a family of millers who fell into great poverty. As a child she was often sick and could barely read.',
           'On February 11, 1858, when she was fourteen, she saw in the grotto of Massabielle a Lady dressed in white. Between February and July she saw her eighteen times. On March 25 the Lady told her: “I am the Immaculate Conception.”',
           'Bernadette always told the same story, simply, in the face of many questions and suspicions. She did not seek fame. In 1866 she entered the Sisters of Charity of Nevers, where she served in the infirmary and lived hidden, in poor health, offering up her pain.',
           'She went home to the Father in Nevers on April 16, 1879, at thirty-five. Pius XI canonized her on December 8, 1933. Her body rests in the chapel of the convent in Nevers, and many pilgrims go to pray there.'],
  'facts': ['Saint Bernadette saw Our Lady eighteen times in the grotto of Massabielle in 1858.', 'In 1866 she entered the Sisters of Charity of Nevers.', 'Pius XI canonized her on December 8, 1933.'],
  'book': {'title': 'The conversion of Saint Paul', 'author': 'Benedict XVI, 2008', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saul’s encounter with Christ on the road to Damascus, today’s first reading.'},
  'sources': [CPEN],
  'nameNote': 'Bernadette is the diminutive of Bernarde, from the Germanic “bern” and “hard,” strong as a bear.'},
 'short': {
  'it': ('Santa Bernadette Soubirous', 'La ragazza di Lourdes che vide la Madonna', 'Oggi recita un’Ave Maria per un malato che conosci.', 'Signore, vienimi incontro sulla strada. Amen.', 'Vide la Madonna diciotto volte nel 1858.', 'Semplicità'),
  'pt': ('Santa Bernadete Soubirous', 'A menina de Lourdes que viu Nossa Senhora', 'Hoje reza uma ave-maria por um doente que conheças.', 'Senhor, vem ao meu encontro no caminho. Amém.', 'Viu Nossa Senhora dezoito vezes em 1858.', 'Simplicidade'),
  'fr': ('Sainte Bernadette Soubirous', 'La jeune fille de Lourdes qui vit la Vierge', 'Aujourd’hui, prie un Je vous salue Marie pour un malade que tu connais.', 'Seigneur, viens à ma rencontre sur la route. Amen.', 'Elle vit la Vierge dix-huit fois en 1858.', 'Simplicité'),
  'de': ('Heilige Bernadette Soubirous', 'Das Mädchen von Lourdes, das die Muttergottes sah', 'Bete heute ein Ave Maria für einen Kranken, den du kennst.', 'Herr, komm mir auf dem Weg entgegen. Amen.', 'Sie sah die Muttergottes 1858 achtzehnmal.', 'Einfachheit'),
  'la': ('Sancta Bernadetta Soubirous', 'Puella Lapurdensis quae Virginem vidit', 'Hodie Ave Maria pro aegroto dic.', 'Domine, occurre mihi in via. Amen.', 'Virginem duodeviciens vidit.', 'Simplicitas')},
 'bookShort': ('De conversione Sancti Pauli', 'Benedictus XVI'),
 'names': {'la': 'Bernadetta', 'es': 'Bernardita', 'it': 'Bernadette', 'pt': 'Bernadete', 'fr': 'Bernadette', 'en': 'Bernadette', 'de': 'Bernadette', 'pl': 'Bernadetta', 'tl': 'Bernadette', 'sw': 'Bernadeta'},
 'feast': k('16 de abril', 'April 16', '16 aprile', '16 de abril', '16 avril', '16. April', 'XVI Kalendas Maias'),
 'places': [
  {'lat': 43.0975, 'lon': -0.0581, 'year': '1858', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lourdes, gruta de Massabielle', 'Lugar de las apariciones.'), ('en', 'Lourdes, grotto of Massabielle', 'Place of the apparitions.'), ('it', 'Lourdes, grotta di Massabielle', 'Luogo delle apparizioni.'), ('pt', 'Lourdes, gruta de Massabielle', 'Lugar das aparições.'), ('fr', 'Lourdes, grotte de Massabielle', 'Lieu des apparitions.'), ('de', 'Lourdes, Grotte von Massabielle', 'Ort der Erscheinungen.'), ('la', 'Lapurdum, specus Massabielle', 'Locus apparitionum.')]}},
  {'lat': 46.9896, 'lon': 3.1590, 'year': '1879', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nevers, convento de San Gildardo', 'Donde vivió como religiosa y descansa su cuerpo.'), ('en', 'Nevers, convent of Saint-Gildard', 'Where she lived as a sister and where her body rests.'), ('it', 'Nevers, convento di Saint-Gildard', 'Dove riposa il suo corpo.'), ('pt', 'Nevers, convento de Saint-Gildard', 'Onde repousa o seu corpo.'), ('fr', 'Nevers, couvent Saint-Gildard', 'Où repose son corps.'), ('de', 'Nevers, Kloster Saint-Gildard', 'Wo ihr Leib ruht.'), ('la', 'Nivernum, coenobium', 'Ubi corpus eius quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Bernardita', 'lead': '«Laudate Dominum», «alabad al Señor, todas las naciones», el salmo 116 del día en el canto de Taizé; «Salve Regina», el saludo a la Virgen con el que se cierra cada noche, y «Panis angelicus», «el pan de los ángeles», para el Evangelio de hoy: el que come mi carne habita en mí.'},
                'en': {'title': 'Music for Saint Bernadette', 'lead': '“Laudate Dominum,” “praise the Lord, all nations,” the day’s Psalm 117 in the Taizé chant; “Salve Regina,” the greeting to Our Lady that closes each night; and “Panis angelicus,” “the bread of angels,” for today’s Gospel: whoever eats my flesh remains in me.'}},
 'hymns': [
  {'title': 'Laudate Dominum · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé, salmo 116', 'Taizé chant, Psalm 117', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Taizé-Gesang', 'Cantus Taizé'),
   'note': k('El salmo de hoy, cantado sin descanso, como se canta en los santuarios.', 'Today’s psalm, sung over and over, as it is sung in shrines.', '', '', '', '', ''),
   'listen': [listen('OneWingedSeraphim', 'choir', 'https://www.youtube.com/watch?v=mwRMT2_pi9c')]},
  {'title': 'Salve Regina', 'lang': 'la', 'sub': k('Antífona mariana', 'Marian antiphon', 'Antifona mariana', 'Antífona mariana', 'Antienne mariale', 'Marianische Antiphon', 'Antiphona Mariana'),
   'note': k('«Dios te salve, Reina y Madre de misericordia»: para la religiosa que vivió escondida en Nevers.', '“Hail, holy Queen, Mother of mercy”: for the sister who lived hidden in Nevers.', '', '', '', '', ''),
   'listen': [listen('Monjes de la Grande Chartreuse', 'chant', 'https://www.youtube.com/watch?v=kW0Tcl3Du1A')]},
  {'title': 'Panis angelicus · Franck', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('«El pan de los ángeles se hace pan de los hombres»: el Evangelio de hoy.', '“The bread of angels becomes the bread of men”: today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('Luciano Pavarotti', 'voice', 'https://www.youtube.com/watch?v=Ss_4E90f-iM')]}],
 'playlistLabel': k('Santa Bernardita: escucha las tres piezas seguidas', 'Saint Bernadette: play all three pieces', 'Santa Bernadette: ascolta tutti i brani', 'Santa Bernadete: ouve todas as peças', 'Sainte Bernadette : écoute les trois pièces', 'Hl. Bernadette: alle Stücke anhören', 'S. Bernadetta: omnia audi'),
 'bookDeep': {'links': [CP | {'lang': 'es'}, CPEN | {'lang': 'en'}],
  'es': {'title': 'La conversión de San Pablo', 'paras': [
   'El 3 de septiembre de 2008, Benedicto XVI dedicó la tercera catequesis de su serie sobre San Pablo a lo que pasó en el camino de Damasco, que se lee hoy en la misa.',
   'El Papa recuerda que tenemos dos clases de fuentes: los tres relatos de los Hechos de los Apóstoles, escritos por San Lucas, y las cartas del mismo Pablo, que habla de ese momento como el encuentro con Cristo resucitado.',
   'Saulo había perseguido a la Iglesia. El Papa insiste en que su cambio no fue el resultado de pensarlo mucho ni de una evolución de su carácter, sino de un encuentro con Cristo vivo que vino a buscarlo.',
   'Para Pablo, ese encuentro fue como dejar atrás la vida de antes y empezar una nueva. Desde entonces todo lo vio a la luz de Jesús.',
   'La fe nueva no lo encerró. Al contrario, le abrió la mente y el corazón a todos, y lo convirtió en el apóstol de los pueblos que no conocían a Dios.',
   'La conclusión es para nosotros: el cristianismo no es una filosofía ni una moral más. Sólo somos cristianos si nos encontramos con Cristo, en la Escritura, en la oración y en la liturgia. Santa Bernardita vivió así: sin estudios, pero con un encuentro.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'The conversion of Saint Paul', 'paras': [
   'On September 3, 2008, Benedict XVI devoted the third catechesis of his series on Saint Paul to what happened on the road to Damascus, which is read at Mass today.',
   'The Pope recalls that we have two kinds of sources: the three accounts in the Acts of the Apostles, written by Saint Luke, and Paul’s own letters, where he speaks of that moment as his encounter with the risen Christ.',
   'Saul had persecuted the Church. The Pope insists that his change was not the result of much thinking or of a development of his character, but of an encounter with the living Christ who came looking for him.',
   'For Paul, that encounter was like leaving his old life behind and beginning a new one. From then on he saw everything in the light of Jesus.',
   'The new faith did not close him in. On the contrary, it opened his mind and heart to everyone, and made him the apostle of the peoples who did not know God.',
   'The conclusion is for us: Christianity is not one more philosophy or moral code. We are Christians only if we encounter Christ, in Scripture, in prayer and in the liturgy. Saint Bernadette lived this way: without studies, but with an encounter.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
