import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 15 de marzo de 2027: lunes de la V semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-15'}
VN = {'label': 'Vatican News · Santos del 15 de marzo: San Clemente María Hofbauer', 'url': 'https://www.vaticannews.va/es/santos/03/15.html'}
CE = {'label': 'Catholic Encyclopedia · Clement Mary Hofbauer (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/04044a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · Clement Mary Hofbauer (New Advent)', 'url': CE['url']}
NCE = {'label': 'New Catholic Encyclopedia · Hofbauer, Clement Mary, St. (encyclopedia.com, en inglés)', 'url': 'https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/hofbauer-clement-mary-st'}
RM = {'label': 'Juan Pablo II · Redemptoris missio, sobre la validez del mandato misionero, 7 de diciembre de 1990 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_07121990_redemptoris-missio.html'}
RMEN = {'label': 'John Paul II · Redemptoris missio, on the permanent validity of the missionary mandate, December 7, 1990 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_07121990_redemptoris-missio.html'}

AM = ('San Clemente María Hofbauer, / fuiste aprendiz de panadero en Moravia, / estudiabas en tus ratos libres, / y fuiste a pie hasta Roma / buscando la voluntad de Dios. // '
      'Allí te hiciste redentorista y sacerdote. / En Varsovia, durante veinte años, / predicaste cada día, / abriste un orfanato y una escuela, / y cuando te expulsaron, / no perdiste la alegría ni la confianza en Dios. // '
      'En Viena fuiste apóstol de todos, / del emperador y de los más pobres, / y sobre todo de los jóvenes. // '
      'Hoy Jesús le dice a una mujer / que todos querían condenar: / tampoco yo te condeno. / Vete, y en adelante no peques más. // '
      'Señor, / que sepamos anunciar tu misericordia / con la alegría de San Clemente. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / el Señor es mi pastor, nada me falta. / Aunque camine por cañadas oscuras, / nada temo, / porque tú vas conmigo. // '
      'Esta noche, / antes de dormir, / no condenes a nadie en tu corazón. / Pon en las manos de Dios / a quien hoy te hizo daño, / y pídele que también a ti / te mire con misericordia. // '
      'San Clemente, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Clement Mary Hofbauer, you were a baker’s apprentice in Moravia, studied in your spare time, and walked all the way to Rome seeking God’s will. There you became a Redemptorist and a priest. In Warsaw, for twenty years, you preached every day, opened an orphanage and a school, and when you were expelled, you did not lose your joy or your trust in God. '
         'In Vienna you were the apostle of all, from the emperor to the poorest, and above all of the young. Today Jesus tells a woman everyone wanted to condemn: neither do I condemn you. Go, and from now on sin no more. Lord, may we proclaim your mercy with the joy of Saint Clement. Amen.')

D = {'date': '2027-03-15', 'slug': 'san-clemente-maria-hofbauer', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Clemente María Hofbauer', 'title': 'Sacerdote redentorista, apóstol de Viena', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la V semana de Cuaresma · Martirologio: San Clemente María Hofbauer, presbítero · Dn 13,1-9.15-17.19-30.33-62; Sal 23; Jn 8,1-11',
  'virtue': 'Anunciar con alegría',
  'gesture': 'Hoy perdona en tu corazón a alguien que te hizo daño.',
  'life': ['Juan Dvořák, en alemán Hofbauer, nació el 26 de diciembre de 1751 en Tasswitz, en Moravia, en la actual República Checa. Su familia no podía pagarle los estudios, y trabajó como ayudante de panadero mientras estudiaba en sus ratos libres.',
           'Vivió un tiempo como ermitaño, estudió en Viena gracias a unos bienhechores e hizo varias peregrinaciones a Roma, la última a pie con su amigo Thaddäus Hübl. En 1784 los dos entraron en el noviciado de los redentoristas; Clemente profesó el 19 de marzo de 1785 y pocos días después fue ordenado sacerdote.',
           'El rey Estanislao de Polonia confió a los redentoristas la iglesia de San Benón, en Varsovia. Allí Clemente predicó durante unos veinte años, abrió un orfanato y una escuela para niños, hasta que en 1808, por órdenes llegadas de París, la comunidad fue suprimida y expulsada.',
           'Pasó sus últimos doce años en Viena, como capellán de las ursulinas, atendiendo a todos, desde el emperador hasta los más pobres, y dedicándose sobre todo a los jóvenes. Partió al cielo en Viena el 15 de marzo de 1820. Fue canonizado el 20 de mayo de 1909, y San Pío X lo nombró patrono de Viena y de los panaderos.'],
  'facts': ['De joven fue ayudante de panadero.', 'Trabajó unos veinte años en la iglesia de San Benón, en Varsovia.', 'Es patrono de Viena y de los panaderos.'],
  'book': {'title': 'Redemptoris missio', 'author': 'Juan Pablo II, 1990', 'quote': 'La misión de Cristo Redentor, confiada a la Iglesia, está aún lejos de cumplirse.', 'cite': 'Redemptoris missio, 1', 'note': 'La encíclica de Juan Pablo II sobre la misión, que habla de una nueva evangelización como la que soñó San Clemente.'},
  'sources': [EV, VN, CE, NCE, RM],
  'nameNote': '«Clemente» viene del latín clemens, «el que es bondadoso y perdona».'},
 'en': {'name': 'Saint Clement Mary Hofbauer', 'title': 'Redemptorist priest, apostle of Vienna', 'prayer': PR_EN,
  'liturgy': 'Monday of the Fifth Week of Lent · Roman Martyrology: Saint Clement Mary Hofbauer, priest · Dn 13:1-9, 15-17, 19-30, 33-62; Ps 23; Jn 8:1-11',
  'virtue': 'Proclaiming with joy',
  'gesture': 'Today forgive in your heart someone who hurt you.',
  'life': ['John Dvořák, in German Hofbauer, was born on December 26, 1751, in Tasswitz, in Moravia, in today’s Czech Republic. His family could not pay for his studies, and he worked as a baker’s assistant while studying in his spare time.',
           'He lived for a time as a hermit, studied in Vienna thanks to some benefactors and made several pilgrimages to Rome, the last on foot with his friend Thaddäus Hübl. In 1784 the two entered the Redemptorist novitiate; Clement was professed on March 19, 1785, and a few days later was ordained a priest.',
           'King Stanislaus of Poland entrusted the church of Saint Benno, in Warsaw, to the Redemptorists. There Clement preached for some twenty years, opened an orphanage and a school for boys, until in 1808, by orders from Paris, the community was suppressed and expelled.',
           'He spent his last twelve years in Vienna, as chaplain to the Ursulines, caring for everyone, from the emperor to the poorest, and devoting himself above all to the young. He went to heaven in Vienna on March 15, 1820. He was canonized on May 20, 1909, and Saint Pius X named him patron of Vienna and of bakers.'],
  'facts': ['As a young man he was a baker’s assistant.', 'He worked some twenty years at the church of Saint Benno, in Warsaw.', 'He is patron of Vienna and of bakers.'],
  'book': {'title': 'Redemptoris missio', 'author': 'John Paul II, 1990', 'quote': '', 'cite': '', 'note': 'John Paul II’s encyclical on mission, which speaks of a new evangelization like the one Saint Clement dreamed of.'},
  'sources': [CEEN, RMEN],
  'nameNote': '“Clement” comes from the Latin clemens, “kind and forgiving.”'},
 'short': {
  'it': ('San Clemente Maria Hofbauer', 'Sacerdote redentorista, apostolo di Vienna', 'Oggi perdona nel cuore chi ti ha fatto del male.', 'San Clemente, prega per noi. Amen.', 'Da garzone fornaio ad apostolo di Vienna.', 'Annunciare con gioia'),
  'pt': ('São Clemente Maria Hofbauer', 'Sacerdote redentorista, apóstolo de Viena', 'Hoje perdoa no coração quem te magoou.', 'São Clemente, rogai por nós. Amém.', 'De ajudante de padeiro a apóstolo de Viena.', 'Anunciar com alegria'),
  'fr': ('Saint Clément-Marie Hofbauer', 'Prêtre rédemptoriste, apôtre de Vienne', 'Aujourd’hui, pardonne dans ton cœur à qui t’a blessé.', 'Saint Clément, prie pour nous. Amen.', 'D’apprenti boulanger à apôtre de Vienne.', 'Annoncer avec joie'),
  'de': ('Heiliger Klemens Maria Hofbauer', 'Redemptoristenpriester, Apostel Wiens', 'Vergib heute im Herzen dem, der dir wehgetan hat.', 'Heiliger Klemens, bitte für uns. Amen.', 'Vom Bäckergesellen zum Apostel Wiens.', 'Mit Freude verkünden'),
  'la': ('Sanctus Clemens Maria Hofbauer', 'Sacerdos Redemptorista, apostolus Vindobonae', 'Hodie ex corde ignosce ei qui te laesit.', 'Sancte Clemens, ora pro nobis. Amen.', 'Pistor iuvenis, apostolus Vindobonae.', 'Cum gaudio nuntiare')},
 'bookShort': ('Redemptoris missio', 'Ioannes Paulus II'),
 'names': {'la': 'Clemens', 'es': 'Clemente', 'it': 'Clemente', 'pt': 'Clemente', 'fr': 'Clément', 'en': 'Clement', 'de': 'Klemens', 'pl': 'Klemens', 'tl': 'Clemente', 'sw': 'Klementi'},
 'feast': k('15 de marzo', 'March 15', '15 marzo', '15 de março', '15 mars', '15. März', 'Idibus Martiis'),
 'places': [
  {'lat': 52.2297, 'lon': 21.0122, 'year': '1786', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Varsovia', 'La iglesia de San Benón.'), ('en', 'Warsaw', 'The church of Saint Benno.'), ('it', 'Varsavia', 'San Bennone.'), ('pt', 'Varsóvia', 'São Benão.'), ('fr', 'Varsovie', 'Saint-Bennon.'), ('de', 'Warschau', 'St. Benno.'), ('la', 'Varsovia', 'S. Benno.')]}},
  {'lat': 48.2082, 'lon': 16.3738, 'year': '1820', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Viena', 'Apóstol de la ciudad; allí partió al cielo.'), ('en', 'Vienna', 'Apostle of the city; he went to heaven here.'), ('it', 'Vienna', 'Apostolo della città.'), ('pt', 'Viena', 'Apóstolo da cidade.'), ('fr', 'Vienne', 'Apôtre de la ville.'), ('de', 'Wien', 'Apostel der Stadt.'), ('la', 'Vindobona', 'Apostolus urbis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Clemente María Hofbauer', 'lead': 'Música de la Viena de su tiempo: el «Ave verum corpus» de Mozart, cantado por los Niños Cantores de Viena, y el canto de entrada de la Misa alemana de Schubert, escrita pocos años después de su partida. Y el salmo 23 del día, «El Señor es mi pastor», en la música de John Rutter.'},
                'en': {'title': 'Music for Saint Clement Mary Hofbauer', 'lead': 'Music from the Vienna of his time: Mozart’s “Ave verum corpus,” sung by the Vienna Boys’ Choir, and the opening hymn of Schubert’s German Mass, written a few years after his passing. And the day’s Psalm 23, “The Lord is my shepherd,” set by John Rutter.'}},
 'hymns': [
  {'title': 'Ave verum corpus · Mozart', 'lang': 'la', 'sub': k('Motete eucarístico', 'Eucharistic motet', 'Mottetto eucaristico', 'Motete eucarístico', 'Motet eucharistique', 'Eucharistische Motette', 'Motectum eucharisticum'),
   'note': k('El motete que Mozart escribió en 1791 cerca de Viena, la ciudad donde Clemente había estudiado.', 'The motet Mozart wrote in 1791 near Vienna, the city where Clement had studied.', '', '', '', '', ''),
   'listen': [listen('Niños Cantores de Viena', 'choir', 'https://www.youtube.com/watch?v=spZ9FufCQT0')]},
  {'title': 'Wohin soll ich mich wenden · Schubert', 'lang': 'de', 'sub': k('Canto de entrada de la Misa alemana', 'Opening hymn of the German Mass', 'Canto d’ingresso della Messa tedesca', 'Canto de entrada da Missa alemã', 'Chant d’entrée de la Messe allemande', 'Zum Eingang, Deutsche Messe', 'Introitus'),
   'note': k('«¿A dónde me dirigiré cuando me oprimen las penas?»: el canto con que empieza la Misa alemana de Franz Schubert, el músico de Viena.', '“Where shall I turn when sorrows weigh me down?”: the hymn that opens the German Mass of Franz Schubert, Vienna’s composer.', '', '', '', '', ''),
   'listen': [listen('Klaus Breuninger', 'choir', 'https://www.youtube.com/watch?v=AVJUFoTefek')]},
  {'title': 'The Lord is my shepherd · Rutter', 'lang': 'en', 'sub': k('Salmo 23', 'Psalm 23', 'Salmo 23', 'Salmo 23', 'Psaume 23', 'Psalm 23', 'Psalmus XXII'),
   'note': k('«El Señor es mi pastor, nada me falta»: el salmo responsorial de hoy, en la música de John Rutter.', '“The Lord is my shepherd, I shall not want”: today’s responsorial psalm, set by John Rutter.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=wqGJ_Gh6Fnk')]}],
 'playlistLabel': k('San Clemente María Hofbauer: escucha las tres piezas seguidas', 'Saint Clement Mary Hofbauer: play all three pieces', 'San Clemente Maria Hofbauer: ascolta tutti i brani', 'São Clemente Maria Hofbauer: ouve todas as peças', 'Saint Clément-Marie Hofbauer : écoute les trois pièces', 'Heiliger Klemens Maria Hofbauer: alle Stücke anhören', 'Sanctus Clemens Maria: omnia audi'),
 'bookDeep': {'links': [RM | {'lang': 'es'}, RMEN | {'lang': 'en'}],
  'es': {'title': 'Redemptoris missio', 'paras': [
   'El 7 de diciembre de 1990 San Juan Pablo II publicó Redemptoris missio, una encíclica sobre la validez permanente del mandato misionero, veinticinco años después del decreto del Concilio sobre las misiones.',
   'Empieza con una frase que despierta: la misión de Cristo Redentor, confiada a la Iglesia, está aún lejos de cumplirse.',
   'Los primeros capítulos presentan a Jesucristo como único salvador, explican el Reino de Dios y muestran al Espíritu Santo como protagonista de la misión.',
   'El capítulo cuarto distingue tres situaciones: los pueblos que todavía no conocen a Cristo, las comunidades cristianas vivas, y los bautizados que han perdido el sentido vivo de la fe. Para estos últimos, dice el número 33, es necesaria una nueva evangelización.',
   'Los últimos capítulos hablan de los caminos de la misión, de los misioneros, de la cooperación de todos y de la espiritualidad misionera.',
   'San Clemente María Hofbauer fue un misionero de esa nueva evangelización mucho antes de que tuviera nombre: en Varsovia y en Viena, en tiempos difíciles, anunció el Evangelio de nuevo y con alegría.',
   'El texto está gratis en la página del Vaticano. El capítulo cuarto se lee en veinte minutos.']},
  'en': {'title': 'Redemptoris missio', 'paras': [
   'On December 7, 1990, Saint John Paul II published Redemptoris missio, an encyclical on the permanent validity of the missionary mandate, twenty-five years after the Council’s decree on the missions.',
   'It begins with a sentence that wakes us up: the mission of Christ the Redeemer, entrusted to the Church, is still very far from completion.',
   'The first chapters present Jesus Christ as the one Savior, explain the Kingdom of God and show the Holy Spirit as the principal agent of mission.',
   'The fourth chapter distinguishes three situations: peoples who do not yet know Christ, living Christian communities, and baptized people who have lost a living sense of the faith. For these, says number 33, a new evangelization is needed.',
   'The last chapters speak of the paths of mission, of missionaries, of everyone’s cooperation and of missionary spirituality.',
   'Saint Clement Mary Hofbauer was a missionary of that new evangelization long before it had a name: in Warsaw and in Vienna, in hard times, he proclaimed the Gospel anew and with joy.',
   'The text is free on the Vatican website, in English and Spanish. The fourth chapter can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
