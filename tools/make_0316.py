import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 16 de marzo de 2027: martes de la V semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-16'}
CE = {'label': 'Catholic Encyclopedia · St. Heribert (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/07264a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Heribert (New Advent)', 'url': CE['url']}
PT = {'label': 'Juan XXIII · Pacem in terris, encíclica sobre la paz, 11 de abril de 1963 (vatican.va)', 'url': 'https://www.vatican.va/content/john-xxiii/es/encyclicals/documents/hf_j-xxiii_enc_11041963_pacem.html'}
PTEN = {'label': 'John XXIII · Pacem in terris, encyclical on peace, April 11, 1963 (vatican.va)', 'url': 'https://www.vatican.va/content/john-xxiii/en/encyclicals/documents/hf_j-xxiii_enc_11041963_pacem.html'}

AM = ('San Heriberto, / hijo de un duque de Worms, / estudiaste junto a los monjes / y fuiste canciller del emperador Otón. // '
      'Te eligieron arzobispo de Colonia / cuando estabas lejos, en Italia, / y el papa Silvestre te dio el palio. / Acompañaste los restos del joven emperador / de vuelta a su tierra, / y aunque el nuevo rey desconfió de ti, / lo serviste con lealtad / hasta que él mismo te pidió perdón. // '
      'Fundaste la abadía de Deutz, / junto al Rin, / para que allí no faltara nunca la oración de los monjes. // '
      'Hoy Jesús nos dice: / cuando levantéis al Hijo del hombre, / sabréis que yo soy. // '
      'Señor, / que sepamos servir con lealtad / y perdonar sin rencor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / Señor, escucha mi oración, / que mi grito llegue hasta ti. / No me escondas tu rostro / el día de la angustia. // '
      'Esta noche, / antes de dormir, / mira una cruz, / como el pueblo miraba la serpiente de bronce en el desierto, / y pon en ella lo que hoy te dolió. / Jesús levantado / es tu sanación. // '
      'San Heriberto, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Heribert, son of a duke of Worms, you studied alongside monks and became chancellor to Emperor Otto. You were elected archbishop of Cologne while far away in Italy, and Pope Sylvester gave you the pallium. You accompanied the remains of the young emperor back to his land, and though the new king distrusted you, you served him loyally until he himself asked your forgiveness. '
         'You founded the abbey of Deutz, by the Rhine, so that prayer would never be lacking there. Today Jesus tells us: when you lift up the Son of Man, you will know that I am. Lord, may we serve loyally and forgive without resentment. Amen.')

D = {'date': '2027-03-16', 'slug': 'san-heriberto-de-colonia', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Heriberto de Colonia', 'title': 'Arzobispo de Colonia', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la V semana de Cuaresma · Martirologio: San Heriberto, obispo · Nm 21,4-9; Sal 102; Jn 8,21-30',
  'virtue': 'La lealtad que perdona',
  'gesture': 'Hoy sirve con lealtad a alguien que no confía en ti.',
  'life': ['Heriberto nació en Worms, en Alemania, hacia el año 970. Era hijo del duque Hugo de Worms. Estudió en la escuela de la catedral de su ciudad y pasó un tiempo como huésped en el monasterio de Gorze, donde aprendió a amar la vida de los monjes. En 994 fue ordenado sacerdote.',
           'El joven emperador Otón III lo hizo su canciller, primero para Italia y luego para Alemania. En 999, mientras estaba en Italia, fue elegido arzobispo de Colonia. El papa Silvestre II le entregó el palio en Benevento, y fue consagrado en Colonia el día de Navidad.',
           'Estuvo junto a Otón III cuando partió al cielo, en 1002, y acompañó sus restos de vuelta a Alemania. El nuevo rey, Enrique II, lo retuvo un tiempo y desconfió de él durante años, pero Heriberto lo sirvió con lealtad, y en 1021 el rey le pidió perdón.',
           'Fundó y dotó la abadía benedictina de Deutz, a orillas del Rin, frente a Colonia, donde está sepultado. Partió al cielo en Colonia el 16 de marzo de 1021, y el papa San Gregorio VII lo canonizó pocos años después.'],
  'facts': ['Fue canciller del emperador Otón III.', 'Fundó la abadía benedictina de Deutz, junto al Rin.', 'Lo canonizó el papa San Gregorio VII.'],
  'book': {'title': 'Pacem in terris', 'author': 'Juan XXIII, 1963', 'quote': 'La paz en la tierra, suprema aspiración de toda la humanidad a través de la historia…', 'cite': 'Pacem in terris, 1', 'note': 'La encíclica de San Juan XXIII sobre la paz, la verdad y la justicia entre los pueblos, una paz que Heriberto buscó entre emperadores.'},
  'sources': [EV, CE, PT],
  'nameNote': '«Heriberto» viene del germánico heri, «ejército», y berht, «brillante»: «el que brilla en el ejército».'},
 'en': {'name': 'Saint Heribert of Cologne', 'title': 'Archbishop of Cologne', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Fifth Week of Lent · Roman Martyrology: Saint Heribert, bishop · Nm 21:4-9; Ps 102; Jn 8:21-30',
  'virtue': 'Loyalty that forgives',
  'gesture': 'Today serve loyally someone who does not trust you.',
  'life': ['Heribert was born in Worms, in Germany, around 970. He was the son of Duke Hugo of Worms. He studied at the cathedral school of his city and spent time as a guest at the monastery of Gorze, where he learned to love monastic life. In 994 he was ordained a priest.',
           'The young Emperor Otto III made him his chancellor, first for Italy and then for Germany. In 999, while in Italy, he was elected archbishop of Cologne. Pope Sylvester II gave him the pallium at Benevento, and he was consecrated in Cologne on Christmas Day.',
           'He was beside Otto III when the emperor went to heaven, in 1002, and accompanied his remains back to Germany. The new king, Henry II, held him for a time and distrusted him for years, but Heribert served him loyally, and in 1021 the king asked his forgiveness.',
           'He founded and endowed the Benedictine abbey of Deutz, on the bank of the Rhine opposite Cologne, where he is buried. He went to heaven in Cologne on March 16, 1021, and Pope Saint Gregory VII canonized him a few decades later.'],
  'facts': ['He was chancellor to Emperor Otto III.', 'He founded the Benedictine abbey of Deutz, by the Rhine.', 'Pope Saint Gregory VII canonized him.'],
  'book': {'title': 'Pacem in terris', 'author': 'John XXIII, 1963', 'quote': '', 'cite': '', 'note': 'Saint John XXIII’s encyclical on peace, truth and justice among peoples, a peace Heribert sought among emperors.'},
  'sources': [CEEN, PTEN],
  'nameNote': '“Heribert” comes from the Germanic heri, “army,” and berht, “bright”: “bright in the army.”'},
 'short': {
  'it': ('Sant’Eriberto di Colonia', 'Arcivescovo di Colonia', 'Oggi servi con lealtà chi non si fida di te.', 'Sant’Eriberto, prega per noi. Amen.', 'Fu cancelliere dell’imperatore e uomo di pace.', 'Lealtà che perdona'),
  'pt': ('Santo Heriberto de Colónia', 'Arcebispo de Colónia', 'Hoje serve com lealdade quem não confia em ti.', 'Santo Heriberto, rogai por nós. Amém.', 'Foi chanceler do imperador e homem de paz.', 'Lealdade que perdoa'),
  'fr': ('Saint Héribert de Cologne', 'Archevêque de Cologne', 'Aujourd’hui, sers loyalement qui se méfie de toi.', 'Saint Héribert, prie pour nous. Amen.', 'Chancelier de l’empereur et homme de paix.', 'La loyauté qui pardonne'),
  'de': ('Heiliger Heribert von Köln', 'Erzbischof von Köln', 'Diene heute treu jemandem, der dir misstraut.', 'Heiliger Heribert, bitte für uns. Amen.', 'Kanzler des Kaisers und Mann des Friedens.', 'Treue, die vergibt'),
  'la': ('Sanctus Heribertus Coloniensis', 'Archiepiscopus Coloniensis', 'Hodie fideliter servi ei qui tibi diffidit.', 'Sancte Heriberte, ora pro nobis. Amen.', 'Cancellarius imperatoris, vir pacis.', 'Fidelitas quae ignoscit')},
 'bookShort': ('Pacem in terris', 'Ioannes XXIII'),
 'names': {'la': 'Heribertus', 'es': 'Heriberto', 'it': 'Eriberto', 'pt': 'Heriberto', 'fr': 'Héribert', 'en': 'Heribert', 'de': 'Heribert', 'pl': 'Herybert', 'tl': 'Heriberto', 'sw': 'Heriberti'},
 'feast': k('16 de marzo', 'March 16', '16 marzo', '16 de março', '16 mars', '16. März', 'XVII Kalendas Apriles'),
 'places': [
  {'lat': 49.6341, 'lon': 8.3507, 'year': '970', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Worms', 'Allí nació.'), ('en', 'Worms', 'He was born here.'), ('it', 'Worms', 'Nascita.'), ('pt', 'Worms', 'Nascimento.'), ('fr', 'Worms', 'Naissance.'), ('de', 'Worms', 'Geburtsort.'), ('la', 'Wormatia', 'Natus.')]}},
  {'lat': 50.9375, 'lon': 6.9750, 'year': '1021', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Colonia y Deutz', 'Su sede y su abadía, a orillas del Rin.'), ('en', 'Cologne and Deutz', 'His see and his abbey, on the Rhine.'), ('it', 'Colonia e Deutz', 'Sede e abbazia.'), ('pt', 'Colónia e Deutz', 'Sé e abadia.'), ('fr', 'Cologne et Deutz', 'Siège et abbaye.'), ('de', 'Köln und Deutz', 'Bischofssitz und Abtei.'), ('la', 'Colonia et Tuitium', 'Sedes et abbatia.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Heriberto', 'lead': 'El salmo 102 del día, «Señor, escucha mi oración», en la música de Henry Purcell, el motete de Heinrich Schütz sobre la serpiente de bronce que Moisés levantó en el desierto, y el gran himno alemán de alabanza «Großer Gott, wir loben dich», en la tierra de Heriberto.'},
                'en': {'title': 'Music for Saint Heribert', 'lead': 'The day’s Psalm 102, “Hear my prayer, O Lord,” set by Henry Purcell, Heinrich Schütz’s motet on the bronze serpent Moses lifted up in the desert, and the great German hymn of praise “Großer Gott, wir loben dich,” in Heribert’s homeland.'}},
 'hymns': [
  {'title': 'Hear my prayer, O Lord · Purcell', 'lang': 'en', 'sub': k('Motete sobre el salmo 102', 'Anthem on Psalm 102', 'Anthem sul Salmo 102', 'Anthem sobre o Salmo 102', 'Anthem sur le psaume 102', 'Anthem über Psalm 102', 'Motectum'),
   'note': k('«Señor, escucha mi oración, y que mi grito llegue a ti»: el salmo responsorial de hoy.', '“Hear my prayer, O Lord, and let my crying come unto thee”: today’s responsorial psalm.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=Nazoc1_CPIQ')]},
  {'title': 'Sicut Moses serpentem · Schütz', 'lang': 'la', 'sub': k('Motete sobre Juan 3,14', 'Motet on John 3:14', 'Mottetto su Giovanni 3,14', 'Motete sobre João 3,14', 'Motet sur Jean 3,14', 'Motette über Johannes 3,14', 'Motectum'),
   'note': k('«Como Moisés levantó la serpiente en el desierto, así tiene que ser levantado el Hijo del hombre»: la primera lectura de hoy leída a la luz de la cruz.', '“As Moses lifted up the serpent in the desert, so must the Son of Man be lifted up”: today’s first reading in the light of the cross.', '', '', '', '', ''),
   'listen': [listen('Evangelische Kantorei Bad Ems', 'choir', 'https://www.youtube.com/watch?v=np4opMjr658')]},
  {'title': 'Großer Gott, wir loben dich', 'lang': 'de', 'sub': k('Himno alemán de alabanza, el «Te Deum» alemán', 'German hymn of praise, the German “Te Deum”', 'Inno tedesco di lode', 'Hino alemão de louvor', 'Hymne allemand de louange', 'Deutsches Te Deum', 'Hymnus Germanicus'),
   'note': k('«Gran Dios, te alabamos»: el canto con que las iglesias de Alemania alaban a Dios, en la tierra de Heriberto.', '“Holy God, we praise thy name”: the song with which the churches of Germany praise God, in Heribert’s land.', '', '', '', '', ''),
   'listen': [listen('Chris Bartle, órgano', 'organ', 'https://www.youtube.com/watch?v=Z4O3Ia_QlUY')]}],
 'playlistLabel': k('San Heriberto: escucha las tres piezas seguidas', 'Saint Heribert: play all three pieces', 'Sant’Eriberto: ascolta tutti i brani', 'Santo Heriberto: ouve todas as peças', 'Saint Héribert : écoute les trois pièces', 'Heiliger Heribert: alle Stücke anhören', 'Sanctus Heribertus: omnia audi'),
 'bookDeep': {'links': [PT | {'lang': 'es'}, PTEN | {'lang': 'en'}],
  'es': {'title': 'Pacem in terris', 'paras': [
   'El 11 de abril de 1963, Jueves Santo, San Juan XXIII publicó Pacem in terris, una encíclica sobre la paz entre todos los pueblos. Por primera vez una encíclica se dirigía no solo a los católicos, sino a todos los hombres de buena voluntad.',
   'Empieza así: la paz en la tierra, suprema aspiración de toda la humanidad a través de la historia, solo puede establecerse y consolidarse respetando el orden que Dios ha querido.',
   'La primera parte habla de los derechos y deberes de cada persona: a la vida, a la verdad, a la libertad religiosa, al trabajo, a una vida digna.',
   'Las partes siguientes tratan de la autoridad y del bien común, de las relaciones entre las naciones, que deben basarse en la verdad, la justicia, la solidaridad y la libertad, y de la comunidad mundial.',
   'La última parte da normas a los cristianos para actuar en la vida pública, con competencia y con un corazón unido a Dios.',
   'San Heriberto, canciller de emperadores y arzobispo, vivió entre poderosos y buscó la paz con lealtad y perdón. Este texto ayuda a entender esa vocación.',
   'El texto está gratis en la página del Vaticano. La introducción y la primera parte se leen en media hora.']},
  'en': {'title': 'Pacem in terris', 'paras': [
   'On April 11, 1963, Holy Thursday, Saint John XXIII published Pacem in terris, an encyclical on peace among all peoples. For the first time an encyclical was addressed not only to Catholics but to all people of good will.',
   'It begins: peace on earth, which all men of every era have most eagerly yearned for, can be firmly established only if the order laid down by God is dutifully observed.',
   'The first part speaks of the rights and duties of each person: to life, to truth, to religious freedom, to work, to a dignified life.',
   'The following parts treat authority and the common good, the relations between nations, which must rest on truth, justice, solidarity and freedom, and the world community.',
   'The last part gives Christians guidelines for acting in public life, with competence and with a heart united to God.',
   'Saint Heribert, chancellor of emperors and archbishop, lived among the powerful and sought peace with loyalty and forgiveness. This text helps us understand that vocation.',
   'The text is free on the Vatican website, in English and Spanish. The introduction and first part can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
