import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 19 de abril de 2027: lunes de la IV semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-19'}
VN = {'label': 'Vatican News · Santos del 19 de abril: San León IX, papa', 'url': 'https://www.vaticannews.va/es/santos/04/19.html'}
UR = {'label': 'Concilio Vaticano II · Unitatis redintegratio, decreto sobre el ecumenismo, 1964 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19641121_unitatis-redintegratio_sp.html'}
UREN = {'label': 'Second Vatican Council · Unitatis redintegratio, Decree on Ecumenism, 1964 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19641121_unitatis-redintegratio_en.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / el que entra por la puerta es pastor de las ovejas. / Él llama a sus ovejas por su nombre / y las saca fuera; / camina delante de ellas, / y las ovejas lo siguen, / porque conocen su voz. // '
      'Yo soy la puerta: / quien entre por mí se salvará, / podrá entrar y salir, / y encontrará pastos. / Yo he venido para que tengan vida, / y la tengan en abundancia. // '
      'Hoy Pedro cuenta en los Hechos / que Dios dio su Espíritu también a los paganos, / y dice: / ¿quién era yo para oponerme a Dios? // '
      'Señor, / ábreme hoy tu puerta, / y no me dejes cerrar la mía a nadie. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / mi alma tiene sed de Dios, / del Dios vivo. // '
      'Hoy recordamos al papa San León IX, / que recorrió Europa para renovar la Iglesia / y pedir a los pastores una vida limpia. // '
      'Esta noche, / antes de dormir, / reza por el papa / y por la unidad de todos los cristianos, / para que haya un solo rebaño / y un solo pastor. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: whoever enters through the gate is the shepherd of the sheep. He calls his own sheep by name and leads them out; he walks ahead of them, and the sheep follow him, because they know his voice. I am the gate: whoever enters through me will be saved, will come in and go out and find pasture. I came so that they might have life, and have it abundantly. '
         'Today Peter tells in the Acts that God gave his Spirit to the Gentiles too, and he says: who was I to hinder God? Lord, open your gate to me today, and let me close mine to no one. Amen.')

D = {'date': '2027-04-19', 'slug': 'san-leon-ix', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San León IX, papa', 'title': 'El papa que recorrió Europa para renovar la Iglesia', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la IV semana de Pascua · Hch 11,1-18; Sal 41-42; Jn 10,1-10',
  'virtue': 'Celo por la Iglesia',
  'gesture': 'Hoy reza un padrenuestro por la unidad de los cristianos.',
  'life': ['Bruno de Egisheim-Dagsburg nació en Alsacia en 1002. Fue obispo de Toul, en Lorena, durante más de veinte años, y allí se ganó fama de pastor cercano, que reformó monasterios y cuidó a los pobres.',
           'En 1049 fue elegido papa y tomó el nombre de León IX. Según se cuenta, llegó a Roma como peregrino, a pie, y solo aceptó el cargo cuando el clero y el pueblo de Roma lo recibieron.',
           'Recorrió Italia, Francia y Alemania reuniendo sínodos para que los obispos y sacerdotes vivieran con limpieza y para que los cargos de la Iglesia no se compraran con dinero. Con él empezó una gran reforma de la Iglesia.',
           'En su tiempo crecieron las tensiones con el patriarca de Constantinopla, y pocos meses después de su partida, en 1054, se rompió la comunión entre Roma y Constantinopla. Partió a la casa del Padre en Roma el 19 de abril de 1054. En 1965, el papa Pablo VI y el patriarca Atenágoras levantaron las excomuniones de aquel año.'],
  'facts': ['San León IX fue elegido papa en 1049.', 'Reunió sínodos en Italia, Francia y Alemania para reformar la Iglesia.', 'En 1965 Pablo VI y el patriarca Atenágoras levantaron las excomuniones de 1054.'],
  'book': {'title': 'Unitatis redintegratio', 'author': 'Concilio Vaticano II, 1964', 'quote': 'El verdadero ecumenismo no puede darse sin la conversión interior.', 'cite': 'Unitatis redintegratio, 7', 'note': 'El decreto del Concilio sobre el ecumenismo, para pedir que se cumpla el deseo de Jesús: un solo rebaño y un solo pastor.'},
  'sources': [EV, VN, UR],
  'nameNote': 'León viene del latín «leo»: valiente como un león.'},
 'en': {'name': 'Saint Leo IX, Pope', 'title': 'The pope who traveled Europe to renew the Church', 'prayer': PR_EN,
  'liturgy': 'Monday of the Fourth Week of Easter · Acts 11:1-18; Ps 42-43; Jn 10:1-10',
  'virtue': 'Zeal for the Church',
  'gesture': 'Today pray an Our Father for the unity of Christians.',
  'life': ['Bruno of Egisheim-Dagsburg was born in Alsace in 1002. He was bishop of Toul, in Lorraine, for more than twenty years, and there earned a name as a close pastor who reformed monasteries and cared for the poor.',
           'In 1049 he was elected pope and took the name Leo IX. It is said that he came to Rome as a pilgrim, on foot, and accepted the office only when the clergy and people of Rome received him.',
           'He traveled through Italy, France and Germany holding synods so that bishops and priests would live cleanly and Church offices would not be bought with money. With him a great reform of the Church began.',
           'In his time tensions grew with the patriarch of Constantinople, and a few months after he went home to the Father, in 1054, communion between Rome and Constantinople was broken. He went home to the Father in Rome on April 19, 1054. In 1965 Pope Paul VI and Patriarch Athenagoras lifted the excommunications of that year.'],
  'facts': ['Saint Leo IX was elected pope in 1049.', 'He held synods in Italy, France and Germany to reform the Church.', 'In 1965 Paul VI and Patriarch Athenagoras lifted the excommunications of 1054.'],
  'book': {'title': 'Unitatis redintegratio', 'author': 'Second Vatican Council, 1964', 'quote': '', 'cite': '', 'note': 'The Council’s decree on ecumenism, to ask that Jesus’ desire be fulfilled: one flock and one shepherd.'},
  'sources': [UREN],
  'nameNote': 'Leo comes from the Latin “leo”: brave as a lion.'},
 'short': {
  'it': ('San Leone IX, papa', 'Il papa che percorse l’Europa per rinnovare la Chiesa', 'Oggi prega un Padre nostro per l’unità dei cristiani.', 'Signore, aprimi oggi la tua porta. Amen.', 'Fu eletto papa nel 1049.', 'Zelo per la Chiesa'),
  'pt': ('São Leão IX, papa', 'O papa que percorreu a Europa para renovar a Igreja', 'Hoje reza um pai-nosso pela unidade dos cristãos.', 'Senhor, abre-me hoje a tua porta. Amém.', 'Foi eleito papa em 1049.', 'Zelo pela Igreja'),
  'fr': ('Saint Léon IX, pape', 'Le pape qui parcourut l’Europe pour renouveler l’Église', 'Aujourd’hui, prie un Notre Père pour l’unité des chrétiens.', 'Seigneur, ouvre-moi ta porte aujourd’hui. Amen.', 'Il fut élu pape en 1049.', 'Zèle pour l’Église'),
  'de': ('Heiliger Leo IX., Papst', 'Der Papst, der Europa bereiste, um die Kirche zu erneuern', 'Bete heute ein Vaterunser für die Einheit der Christen.', 'Herr, öffne mir heute deine Tür. Amen.', 'Er wurde 1049 zum Papst gewählt.', 'Eifer für die Kirche'),
  'la': ('Sanctus Leo IX, papa', 'Papa qui Ecclesiam renovavit', 'Hodie pro unitate christianorum ora.', 'Domine, aperi mihi ostium tuum. Amen.', 'Anno MXLIX electus.', 'Zelus Ecclesiae')},
 'bookShort': ('Unitatis redintegratio', 'Concilium Vaticanum II'),
 'names': {'la': 'Leo', 'es': 'León', 'it': 'Leone', 'pt': 'Leão', 'fr': 'Léon', 'en': 'Leo', 'de': 'Leo', 'pl': 'Leon', 'tl': 'Leon', 'sw': 'Leo'},
 'feast': k('19 de abril', 'April 19', '19 aprile', '19 de abril', '19 avril', '19. April', 'XIII Kalendas Maias'),
 'places': [
  {'lat': 48.6754, 'lon': 5.8913, 'year': '1026', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Toul, Lorena', 'Fue obispo durante más de veinte años.'), ('en', 'Toul, Lorraine', 'Bishop for more than twenty years.'), ('it', 'Toul', 'Vescovo per oltre vent’anni.'), ('pt', 'Toul', 'Bispo por mais de vinte anos.'), ('fr', 'Toul', 'Évêque pendant plus de vingt ans.'), ('de', 'Toul', 'Über zwanzig Jahre Bischof.'), ('la', 'Tullum', 'Episcopus.')]}},
  {'lat': 41.9022, 'lon': 12.4539, 'year': '1054', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, San Pedro', 'Partió a la casa del Padre y descansa aquí.'), ('en', 'Rome, Saint Peter’s', 'He went home to the Father and rests here.'), ('it', 'Roma, San Pietro', 'Riposa qui.'), ('pt', 'Roma, São Pedro', 'Repousa aqui.'), ('fr', 'Rome, Saint-Pierre', 'Il repose ici.'), ('de', 'Rom, Petersdom', 'Er ruht hier.'), ('la', 'Roma', 'Hic quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San León IX', 'lead': '«Ubi caritas», «donde hay caridad y amor, allí está Dios», en canto gregoriano; «Like as the hart», «como busca la cierva», el salmo 41 del día en la música de Herbert Howells, y «Ecce quam bonum», «ved qué bueno es vivir los hermanos unidos», para pedir la unidad de los cristianos.'},
                'en': {'title': 'Music for Saint Leo IX', 'lead': '“Ubi caritas,” “where charity and love are, God is there,” in Gregorian chant; “Like as the hart,” the day’s Psalm 42 set by Herbert Howells; and “Ecce quam bonum,” “how good it is for brothers to live in unity,” to pray for the unity of Christians.'}},
 'hymns': [
  {'title': 'Ubi caritas', 'lang': 'la', 'sub': k('Antífona gregoriana', 'Gregorian antiphon', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('«Que cesen las discordias y las peleas, y que en medio de nosotros esté Cristo Dios.»', '“Let strife and quarrels cease, and in our midst be Christ our God.”', '', '', '', '', ''),
   'listen': [listen('André Dagenais', 'chant', 'https://www.youtube.com/watch?v=YivJVTv9JlY')]},
  {'title': 'Like as the hart · Howells', 'lang': 'en', 'sub': k('Salmo 41', 'Psalm 42', 'Salmo 42', 'Salmo 42', 'Psaume 42', 'Psalm 42', 'Psalmus XLI'),
   'note': k('«Mi alma tiene sed de Dios, del Dios vivo»: el salmo de hoy.', '“My soul is athirst for God, yea, even for the living God”: today’s psalm.', '', '', '', '', ''),
   'listen': [listen('Coro del St John’s College de Cambridge', 'choir', 'https://www.youtube.com/watch?v=AdHDAhBERl8')]},
  {'title': 'Ecce quam bonum', 'lang': 'la', 'sub': k('Salmo 132', 'Psalm 133', 'Salmo 133', 'Salmo 133', 'Psaume 133', 'Psalm 133', 'Psalmus CXXXII'),
   'note': k('«Ved qué dulzura, qué delicia, convivir los hermanos unidos»: por la unidad de la Iglesia.', '“How good and pleasant it is when brothers live in unity”: for the unity of the Church.', '', '', '', '', ''),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=jdp3LnXEoy0')]}],
 'playlistLabel': k('San León IX: escucha las tres piezas seguidas', 'Saint Leo IX: play all three pieces', 'San Leone IX: ascolta tutti i brani', 'São Leão IX: ouve todas as peças', 'Saint Léon IX : écoute les trois pièces', 'Hl. Leo IX.: alle Stücke anhören', 'S. Leo IX: omnia audi'),
 'bookDeep': {'links': [UR | {'lang': 'es'}, UREN | {'lang': 'en'}],
  'es': {'title': 'Unitatis redintegratio', 'paras': [
   'El Concilio Vaticano II aprobó este decreto sobre el ecumenismo el 21 de noviembre de 1964. Empieza diciendo que promover la unidad entre todos los cristianos es uno de los fines principales del Concilio.',
   'El documento recuerda que Cristo fundó una sola Iglesia, y que la división entre los cristianos contradice su voluntad y es un escándalo para el mundo.',
   'El primer capítulo explica los principios católicos sobre el ecumenismo. Reconoce que en otras Iglesias y comunidades hay muchos elementos de santificación y de verdad, y que sus fieles, bautizados, son hermanos en Cristo.',
   'El segundo habla de la práctica: la renovación de la Iglesia, la oración en común, el diálogo y el conocimiento mutuo. El Concilio dice que el verdadero ecumenismo no puede darse sin la conversión interior.',
   'Llama a esa oración por la unidad, unida a la conversión del corazón, el alma de todo el movimiento ecuménico.',
   'El tercer capítulo habla con respeto de las Iglesias de Oriente, separadas desde el siglo XI, y de sus tradiciones, su liturgia y sus santos. Un año después, en 1965, Pablo VI y el patriarca Atenágoras levantaron las excomuniones de 1054.',
   'El texto está gratis en la página del Vaticano y es breve: se lee en media hora.']},
  'en': {'title': 'Unitatis redintegratio', 'paras': [
   'The Second Vatican Council approved this decree on ecumenism on November 21, 1964. It begins by saying that promoting the restoration of unity among all Christians is one of the principal concerns of the Council.',
   'The document recalls that Christ founded one Church, and that division among Christians contradicts his will and is a scandal to the world.',
   'The first chapter explains the Catholic principles of ecumenism. It recognizes that in other Churches and communities there are many elements of sanctification and truth, and that their baptized faithful are brothers and sisters in Christ.',
   'The second speaks of practice: the renewal of the Church, common prayer, dialogue and mutual knowledge. The Council says there can be no true ecumenism without interior conversion.',
   'It calls this prayer for unity, joined to conversion of heart, the soul of the whole ecumenical movement.',
   'The third chapter speaks with respect of the Churches of the East, separated since the eleventh century, and of their traditions, liturgy and saints. A year later, in 1965, Paul VI and Patriarch Athenagoras lifted the excommunications of 1054.',
   'The text is free on the Vatican website and is short: it can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
