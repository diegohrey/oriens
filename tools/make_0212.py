import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 12 de febrero de 2027: viernes después de Ceniza', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-12'}
VN = {'label': 'Vatican News · Santos del 12 de febrero: Saturnino y compañeros, mártires de Abitina (en inglés)', 'url': 'https://www.vaticannews.va/en/saints/02/12.html'}
BARI = {'label': 'Benedicto XVI · Homilía en Bari, clausura del Congreso Eucarístico Nacional italiano, 29 de mayo de 2005 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2005/documents/hf_ben-xvi_hom_20050529_bari.html'}
BARIEN = {'label': 'Benedict XVI · Homily in Bari, closing of the Italian National Eucharistic Congress, May 29, 2005 (vatican.va, in Spanish)', 'url': BARI['url']}

AM = ('Santos Saturnino y compañeros, / mártires de Abitina, / en el norte de África. // '
      'Hace más de mil setecientos años / el emperador prohibió a los cristianos / reunirse el domingo para la Eucaristía. // '
      'Ustedes eran cuarenta y nueve, / hombres y mujeres de todas las edades. / Los encontraron reunidos en una casa, / celebrando la Misa. // '
      'Cuando el juez les preguntó por qué desobedecían, / uno de ellos, / Emérito, / respondió: / sin el domingo no podemos vivir. // '
      'Hoy el profeta Isaías dice / que el ayuno que agrada a Dios / es romper las cadenas injustas / y compartir el pan con el hambriento. // '
      'Señor, / que nunca nos falte la Misa del domingo, / y que de ella salgamos / a compartir nuestro pan / con alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy es el primer viernes de Cuaresma. / Isaías promete: / si compartes tu pan con el hambriento, / tu luz despuntará como la aurora. // '
      'Esta noche, / antes de dormir, / piensa a quién puedes ayudar mañana, / aunque sea con poco: / una visita, / una llamada, / un plato de comida. // '
      'Y prepara ya tu corazón / para la Misa del domingo. / Como los mártires de Abitina, / sin el domingo no podemos vivir. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Saints Saturninus and companions, martyrs of Abitina in North Africa, more than seventeen hundred years ago the emperor forbade Christians to gather on Sunday for the Eucharist. You were forty-nine, men and women of every age. You were found gathered in a house, celebrating Mass. '
         'When the judge asked why you disobeyed, one of you, Emeritus, answered: without Sunday we cannot live. Today the prophet Isaiah says that the fast pleasing to God is to break unjust chains and share bread with the hungry. '
         'Lord, may we never lack Sunday Mass, and may we go out from it to share our bread with joy. Amen.')

D = {'date': '2027-02-12', 'slug': 'martires-de-abitina', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santos Saturnino y compañeros, mártires de Abitina', 'title': 'Mártires del domingo', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes después de Ceniza · Martirologio: Santos Saturnino, Dativo y compañeros, mártires de Abitina · Is 58,1-9a; Sal 51; Mt 9,14-15',
  'virtue': 'La fidelidad a la Misa del domingo',
  'gesture': 'Hoy invita a alguien a la Misa del domingo y comparte algo.',
  'life': ['Abitina era una pequeña ciudad de la provincia romana de África, en lo que hoy es Túnez. En el año 304 el emperador Diocleciano prohibió a los cristianos, bajo graves castigos, tener las Escrituras, reunirse el domingo para celebrar la Eucaristía y construir lugares para sus asambleas.',
           'Un domingo, cuarenta y nueve cristianos de Abitina fueron sorprendidos mientras celebraban la Eucaristía en la casa de Octavio Félix. Entre ellos estaba el sacerdote Saturnino, que presidía la celebración, y había hombres y mujeres de todas las edades.',
           'Los llevaron ante el procónsul, que les preguntó por qué habían desobedecido la orden del emperador. Uno de ellos, Emérito, respondió en latín: «Sine dominico non possumus», sin el domingo no podemos vivir. Después de duros tormentos, todos dieron la vida por Cristo.',
           'En 2005 el Congreso Eucarístico Nacional de Italia tomó esa frase como lema. Benedicto XVI, en la homilía de clausura en Bari, recordó a los mártires de Abitina. Para el Papa, su testimonio enseña que el domingo no es una obligación impuesta desde fuera, sino una necesidad y una alegría.'],
  'facts': ['Eran cuarenta y nueve cristianos, sorprendidos un domingo mientras celebraban la Eucaristía.', 'Su frase, «Sine dominico non possumus», fue el lema del Congreso Eucarístico italiano de 2005.', 'Abitina estaba en la provincia romana de África, en el actual Túnez.'],
  'book': {'title': 'Homilía en Bari, 2005', 'author': 'Benedicto XVI', 'quote': 'Sine dominico non possumus.', 'cite': 'Respuesta de Emérito, citada por Benedicto XVI, 29 de mayo de 2005', 'note': 'La homilía de Benedicto XVI al cerrar el Congreso Eucarístico italiano, sobre los mártires de Abitina y la alegría del domingo.'},
  'sources': [EV, BARI, VN],
  'nameNote': '«Domingo» viene del latín dies dominicus, «el día del Señor». Por eso los mártires decían: sin el dominicum, sin lo del Señor, no podemos.'},
 'en': {'name': 'Saints Saturninus and companions, martyrs of Abitina', 'title': 'Martyrs of Sunday', 'prayer': PR_EN,
  'liturgy': 'Friday after Ash Wednesday · Roman Martyrology: Saints Saturninus, Dativus and companions, martyrs of Abitina · Is 58:1-9a; Ps 51; Mt 9:14-15',
  'virtue': 'Faithfulness to Sunday Mass',
  'gesture': 'Today invite someone to Sunday Mass and share something.',
  'life': ['Abitina was a small town in the Roman province of Africa, in what is now Tunisia. In the year 304 the emperor Diocletian forbade Christians, under severe penalties, to keep the Scriptures, to gather on Sunday to celebrate the Eucharist, and to build places for their assemblies.',
           'One Sunday, forty-nine Christians of Abitina were caught celebrating the Eucharist in the house of Octavius Felix. Among them was the priest Saturninus, who presided, and there were men and women of every age.',
           'They were brought before the proconsul, who asked why they had disobeyed the emperor’s order. One of them, Emeritus, answered in Latin: “Sine dominico non possumus,” without Sunday we cannot live. After harsh torments, all of them gave their lives for Christ.',
           'In 2005 Italy’s National Eucharistic Congress took that sentence as its motto. Benedict XVI, in the closing homily at Bari, recalled the martyrs of Abitina. For the Pope, their witness teaches that Sunday is not an obligation imposed from outside, but a need and a joy.'],
  'facts': ['They were forty-nine Christians, caught one Sunday celebrating the Eucharist.', 'Their words, “Sine dominico non possumus,” were the motto of Italy’s 2005 Eucharistic Congress.', 'Abitina was in the Roman province of Africa, in today’s Tunisia.'],
  'book': {'title': 'Homily in Bari, 2005', 'author': 'Benedict XVI', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s homily closing the Italian Eucharistic Congress, on the martyrs of Abitina and the joy of Sunday.'},
  'sources': [BARIEN, VN],
  'nameNote': '“Sunday” in Latin languages comes from dies dominicus, “the Lord’s day.”'},
 'short': {
  'it': ('Santi martiri di Abitina', 'Martiri della domenica', 'Oggi invita qualcuno alla Messa domenicale.', 'Santi martiri di Abitina, pregate per noi. Amen.', '«Senza la domenica non possiamo vivere», 304.', 'Fedeltà alla domenica'),
  'pt': ('Santos mártires de Abitina', 'Mártires do domingo', 'Hoje convida alguém para a Missa de domingo.', 'Santos mártires de Abitina, rogai por nós. Amém.', '«Sem o domingo não podemos viver», 304.', 'Fidelidade ao domingo'),
  'fr': ('Saints martyrs d’Abitène', 'Martyrs du dimanche', 'Aujourd’hui, invite quelqu’un à la messe du dimanche.', 'Saints martyrs d’Abitène, priez pour nous. Amen.', '« Sans le dimanche nous ne pouvons pas vivre », 304.', 'Fidélité au dimanche'),
  'de': ('Heilige Märtyrer von Abitina', 'Märtyrer des Sonntags', 'Lade heute jemanden zur Sonntagsmesse ein.', 'Heilige Märtyrer von Abitina, bittet für uns. Amen.', '„Ohne den Sonntag können wir nicht leben“, 304.', 'Treue zum Sonntag'),
  'la': ('Sancti Martyres Abitinenses', 'Martyres dominici', 'Hodie aliquem ad Missam dominicam invita.', 'Sancti Martyres Abitinenses, orate pro nobis. Amen.', 'Sine dominico non possumus.', 'Fidelitas dominicae')},
 'bookShort': ('Homilia Barii MMV', 'Benedictus XVI'),
 'names': {'la': 'Saturninus', 'es': 'Saturnino', 'it': 'Saturnino', 'pt': 'Saturnino', 'fr': 'Saturnin', 'en': 'Saturninus', 'de': 'Saturninus', 'pl': 'Saturnin', 'tl': 'Saturnino', 'sw': 'Saturnino'},
 'feast': k('12 de febrero', 'February 12', '12 febbraio', '12 de fevereiro', '12 février', '12. Februar', 'Pridie Idus Februarias'),
 'places': [
  {'lat': 36.8065, 'lon': 10.1815, 'year': '304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Abitina, en el actual Túnez', 'Cuarenta y nueve mártires del domingo.'), ('en', 'Abitina, in today’s Tunisia', 'Forty-nine martyrs of Sunday.'), ('it', 'Abitina, oggi Tunisia', 'Martiri della domenica.'), ('pt', 'Abitina, hoje Tunísia', 'Mártires do domingo.'), ('fr', 'Abitène, Tunisie actuelle', 'Martyrs du dimanche.'), ('de', 'Abitina, heute Tunesien', 'Märtyrer des Sonntags.'), ('la', 'Abitina', 'Martyres dominici.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los mártires de Abitina', 'lead': 'Tres cantos a la Eucaristía, por la que dieron la vida: «O sacrum convivium», de Messiaen; «Ave verum corpus», de William Byrd; y «Sicut cervus», de Palestrina, el salmo del que desea llegar a la casa de Dios.'},
                'en': {'title': 'Music for the martyrs of Abitina', 'lead': 'Three songs for the Eucharist, for which they gave their lives: Messiaen’s “O sacrum convivium,” William Byrd’s “Ave verum corpus,” and Palestrina’s “Sicut cervus,” the psalm of one who longs to reach God’s house.'}},
 'hymns': [
  {'title': 'O sacrum convivium · Messiaen', 'lang': 'la', 'sub': k('Antífona eucarística', 'Eucharistic antiphon', 'Antifona eucaristica', 'Antífona eucarística', 'Antienne eucharistique', 'Eucharistische Antiphon', 'Antiphona'),
   'note': k('«Oh sagrado banquete, en que Cristo es nuestra comida»: el texto de Santo Tomás de Aquino, en la música de Olivier Messiaen.', '“O sacred banquet, in which Christ is received”: the text of Saint Thomas Aquinas, set by Olivier Messiaen.', '', '', '', '', ''),
   'listen': [listen('Choir of Clare College, Cambridge; Graham Ross', 'choir', 'https://www.youtube.com/watch?v=atc_0ERYlWs')]},
  {'title': 'Ave verum corpus · Byrd', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('William Byrd lo compuso en la Inglaterra de su tiempo, donde la Misa estaba prohibida y los católicos se reunían a escondidas, como en Abitina.', 'William Byrd wrote it in the England of his day, where Mass was forbidden and Catholics met in secret, as in Abitina.', '', '', '', '', ''),
   'listen': [listen('St. Martin’s Chamber Choir', 'choir', 'https://www.youtube.com/watch?v=M2GdQFJBDRY')]},
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Salmo 42', 'Psalm 42', 'Salmo 42', 'Salmo 42', 'Psaume 42', 'Psalm 42', 'Psalmus XLI'),
   'note': k('«Como busca la cierva corrientes de agua, así mi alma te busca a ti, Dios mío»: el deseo de entrar en la casa de Dios.', '“As the deer longs for running streams, so my soul longs for you, O God”: the desire to enter God’s house.', '', '', '', '', ''),
   'listen': [listen('James Kennerley', 'polyphony', 'https://www.youtube.com/watch?v=WUE2bAQHyns')]}],
 'playlistLabel': k('Mártires de Abitina: escucha las tres piezas seguidas', 'Martyrs of Abitina: play all three pieces', 'Martiri di Abitina: ascolta tutti i brani', 'Mártires de Abitina: ouve todas as peças', 'Martyrs d’Abitène : écoute les trois pièces', 'Märtyrer von Abitina: alle Stücke anhören', 'Martyres Abitinenses: omnia audi'),
 'bookDeep': {'links': [BARI | {'lang': 'es'}],
  'es': {'title': 'Homilía en Bari, 2005', 'paras': [
   'El 29 de mayo de 2005, pocas semanas después de ser elegido, Benedicto XVI viajó a Bari, en el sur de Italia, para clausurar el Congreso Eucarístico Nacional. El lema del congreso era «Sin el domingo no podemos vivir».',
   'El Papa empieza recordando que la Eucaristía existe para alabar a Dios, y presenta el domingo como la Pascua semanal, el centro de la identidad cristiana.',
   'Luego cuenta la historia de Abitina: en el año 304, cuarenta y nueve cristianos fueron sorprendidos un domingo celebrando la Eucaristía en la casa de Octavio Félix, y Emérito respondió al procónsul: «Sine dominico non possumus».',
   'Compara nuestro tiempo con el desierto que atravesó Israel: el consumismo y la indiferencia religiosa pueden dejar el alma seca. Y recuerda que Dios alimentó a su pueblo con el maná, y que Jesús es el verdadero pan que da la vida eterna.',
   'Insiste en que ir a Misa el domingo no es una carga impuesta desde fuera, sino una necesidad y una alegría. La comunión con Cristo pide también comunión entre nosotros: perdonar y trabajar por la unidad de los cristianos.',
   'Termina con una frase de San Ignacio de Antioquía: los cristianos son los que viven «según el domingo». Y pide redescubrir la alegría del día de la Resurrección.',
   'La homilía está gratis en la página del Vaticano y se lee en un cuarto de hora. Es un buen texto para preparar el domingo.']},
  'en': {'title': 'Homily in Bari, 2005', 'paras': [
   'On May 29, 2005, a few weeks after his election, Benedict XVI traveled to Bari, in southern Italy, to close the National Eucharistic Congress. Its motto was “Without Sunday we cannot live.”',
   'The Pope begins by recalling that the Eucharist exists to praise God, and presents Sunday as the weekly Easter, the center of Christian identity.',
   'Then he tells the story of Abitina: in the year 304, forty-nine Christians were caught one Sunday celebrating the Eucharist in the house of Octavius Felix, and Emeritus answered the proconsul: “Sine dominico non possumus.”',
   'He compares our time to the desert Israel crossed: consumerism and religious indifference can leave the soul dry. And he recalls that God fed his people with manna, and that Jesus is the true bread that gives eternal life.',
   'He insists that going to Mass on Sunday is not a burden imposed from outside, but a need and a joy. Communion with Christ also asks for communion among us: forgiving and working for the unity of Christians.',
   'He ends with a phrase of Saint Ignatius of Antioch: Christians are those who live “according to Sunday.” And he asks us to rediscover the joy of the day of the Resurrection.',
   'The homily is free on the Vatican website, in Spanish and other languages, and takes about fifteen minutes to read.']}}}

if __name__ == '__main__':
    build(D)
