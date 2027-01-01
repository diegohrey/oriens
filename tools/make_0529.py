import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 29 de mayo de 2027: San Pablo VI', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-29'}
VN = {'label': 'Vatican News · Santos del 29 de mayo: San Pablo VI, papa', 'url': 'https://www.vaticannews.va/es/santos/05/29.html'}
PV = {'label': 'Pablo VI · Homilía en la misa para los campesinos colombianos, Bogotá, 23 de agosto de 1968 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/es/homilies/1968/documents/hf_p-vi_hom_19680823.html'}
PVEN = {'label': 'Paul VI · Homily at the Mass for Colombian farmworkers, Bogotá, August 23, 1968 (vatican.va, in Spanish)', 'url': PV['url']}

AM = ('Señor Jesús, / hoy, mientras paseabas por el templo, / se te acercaron los sumos sacerdotes, / los escribas y los ancianos, / y te preguntaron: / ¿con qué autoridad haces esto? / Tú les preguntaste por el bautismo de Juan, / y ellos no quisieron responder. // '
      'Y la Palabra nos dice hoy: / desde mi juventud busqué la sabiduría en la oración, / y mi corazón se alegró en ella. // '
      'Señor, / tu autoridad es la del amor / que sirve y da la vida. / Como San Pablo VI, / que amó a la Iglesia y al mundo / y vino a Colombia a abrazar a los campesinos, / dame un corazón humilde y valiente, / que busque tu verdad / y la diga con caridad. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / los mandatos del Señor alegran el corazón. // '
      'Hoy recordamos a San Pablo sexto, el papa que terminó el Concilio Vaticano segundo. / Fue el primer papa que visitó América Latina: / en mil novecientos sesenta y ocho vino a Colombia / y les dijo a los campesinos: / vosotros sois Cristo para nos. // '
      'Esta noche, / antes de dormir, / reza por el papa y por los campesinos de Colombia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today as you were walking in the temple, the chief priests, the scribes and the elders approached you and asked: by what authority are you doing these things? You asked them about the baptism of John, and they would not answer. And the Word tells us today: from my youth I sought wisdom in prayer, and my heart delighted in her. '
         'Lord, your authority is that of love which serves and gives its life. Like Saint Paul VI, who loved the Church and the world and came to Colombia to embrace its farmworkers, give me a humble and brave heart, one that seeks your truth and speaks it with charity. Amen.')

D = {'date': '2027-05-29', 'slug': 'san-pablo-vi', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'San Pablo VI, papa', 'title': 'El papa que vino a Colombia', 'am': AM, 'pm': PM,
  'liturgy': 'San Pablo VI · Eclo 51,12-20; Sal 18; Mc 11,27-33',
  'virtue': 'Amor a la Iglesia',
  'gesture': 'Hoy reza por el papa y por alguien que trabaja en el campo.',
  'life': ['Giovanni Battista Montini nació el 26 de septiembre de 1897 en Concesio, cerca de Brescia, en Italia. Fue ordenado sacerdote en 1920, trabajó muchos años en la Secretaría de Estado del Vaticano y en 1954 fue nombrado arzobispo de Milán.',
           'Fue elegido papa el 21 de junio de 1963 y tomó el nombre de Pablo, como el apóstol de los pueblos. Continuó y terminó el Concilio Vaticano II, que había comenzado San Juan XXIII, y guio con paciencia la renovación de la Iglesia.',
           'Fue el primer papa en viajar en avión y en visitar los cinco continentes. En 1964 fue a Tierra Santa y abrazó al patriarca Atenágoras, y en 1965 habló en las Naciones Unidas pidiendo «nunca más la guerra». En agosto de 1968 vino a Bogotá para el Congreso Eucarístico: fue el primer papa que pisó América Latina.',
           'Escribió documentos muy importantes, como Evangelii nuntiandi, sobre la evangelización, y defendió la vida y a los pueblos pobres. Partió a la casa del Padre en Castel Gandolfo el 6 de agosto de 1978, fiesta de la Transfiguración, y el papa Francisco lo canonizó en 2018.'],
  'facts': ['Terminó el Concilio Vaticano II.', 'Fue el primer papa que visitó América Latina, en Bogotá, en 1968.', 'Francisco lo canonizó en 2018.'],
  'book': {'title': 'Homilía a los campesinos colombianos', 'author': 'San Pablo VI, 1968', 'quote': 'Amadísimos hijos, vosotros sois Cristo para Nos.', 'cite': 'Homilía en Bogotá, 23 de agosto de 1968', 'note': 'La homilía que San Pablo VI dirigió a los campesinos de Colombia durante el Congreso Eucarístico de Bogotá.'},
  'sources': [EV, VN, PV],
  'nameNote': 'Pablo viene del latín «Paulus»: pequeño.'},
 'en': {'name': 'Saint Paul VI, Pope', 'title': 'The pope who came to Colombia', 'prayer': PR_EN,
  'liturgy': 'Saint Paul VI · Sir 51:12cd-20; Ps 19; Mk 11:27-33',
  'virtue': 'Love for the Church',
  'gesture': 'Today pray for the pope and for someone who works the land.',
  'life': ['Giovanni Battista Montini was born on September 26, 1897, in Concesio, near Brescia, in Italy. He was ordained a priest in 1920, worked for many years in the Vatican Secretariat of State and in 1954 was named archbishop of Milan.',
           'He was elected pope on June 21, 1963, and took the name Paul, like the apostle of the nations. He continued and concluded the Second Vatican Council, which Saint John XXIII had begun, and patiently guided the renewal of the Church.',
           'He was the first pope to travel by plane and to visit the five continents. In 1964 he went to the Holy Land and embraced Patriarch Athenagoras, and in 1965 he spoke at the United Nations, calling for “war never again.” In August 1968 he came to Bogotá for the Eucharistic Congress: he was the first pope to set foot in Latin America.',
           'He wrote very important documents, such as Evangelii nuntiandi, on evangelization, and defended life and poor nations. He went home to the Father at Castel Gandolfo on August 6, 1978, feast of the Transfiguration, and Pope Francis canonized him in 2018.'],
  'facts': ['He concluded the Second Vatican Council.', 'He was the first pope to visit Latin America, in Bogotá, in 1968.', 'Francis canonized him in 2018.'],
  'book': {'title': 'Homily to the farmworkers of Colombia', 'author': 'Saint Paul VI, 1968', 'quote': '', 'cite': '', 'note': 'The homily Saint Paul VI addressed to the farmworkers of Colombia during the Eucharistic Congress in Bogotá. The Vatican website has it in Spanish and Italian.'},
  'sources': [PVEN],
  'nameNote': 'Paul comes from the Latin “Paulus”: small.'},
 'short': {
  'it': ('San Paolo VI, papa', 'Il papa che andò in Colombia', 'Oggi prega per il papa e per chi lavora la terra.', 'Signore, dammi un cuore umile e coraggioso. Amen.', 'Concluse il Concilio Vaticano II.', 'Amore per la Chiesa'),
  'pt': ('São Paulo VI, papa', 'O papa que foi à Colômbia', 'Hoje reza pelo papa e por quem trabalha no campo.', 'Senhor, dá-me um coração humilde e corajoso. Amém.', 'Concluiu o Concílio Vaticano II.', 'Amor à Igreja'),
  'fr': ('Saint Paul VI, pape', 'Le pape venu en Colombie', 'Aujourd’hui, prie pour le pape et pour ceux qui travaillent la terre.', 'Seigneur, donne-moi un cœur humble et courageux. Amen.', 'Il conclut le concile Vatican II.', 'Amour de l’Église'),
  'de': ('Heiliger Paul VI., Papst', 'Der Papst, der nach Kolumbien kam', 'Bete heute für den Papst und für die Bauern.', 'Herr, schenke mir ein demütiges und mutiges Herz. Amen.', 'Er vollendete das Zweite Vatikanische Konzil.', 'Liebe zur Kirche'),
  'la': ('Sanctus Paulus VI, papa', 'Papa qui Columbiam visitavit', 'Hodie pro papa et agricolis ora.', 'Domine, da mihi cor humile et forte. Amen.', 'Concilium Vaticanum II conclusit.', 'Amor Ecclesiae')},
 'bookShort': ('Homilia ad agricolas Columbianos', 'Paulus VI'),
 'names': {'la': 'Paulus', 'es': 'Pablo', 'it': 'Paolo', 'pt': 'Paulo', 'fr': 'Paul', 'en': 'Paul', 'de': 'Paul', 'pl': 'Paweł', 'tl': 'Pablo', 'sw': 'Paulo'},
 'feast': k('29 de mayo', 'May 29', '29 maggio', '29 de maio', '29 mai', '29. Mai', 'IV Kalendas Iunias'),
 'places': [
  {'lat': 45.6062, 'lon': 10.2173, 'year': '1897', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Concesio, Italia', 'Donde nació.'), ('en', 'Concesio, Italy', 'Where he was born.'), ('it', 'Concesio', 'Vi nacque.'), ('pt', 'Concesio', 'Ali nasceu.'), ('fr', 'Concesio', 'Il y naquit.'), ('de', 'Concesio', 'Geburtsort.'), ('la', 'Concesium', 'Natus est.')]}},
  {'lat': 4.7110, 'lon': -74.0721, 'year': '1968', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Bogotá, Colombia', 'El primer papa en América Latina, en el Congreso Eucarístico.'), ('en', 'Bogotá, Colombia', 'The first pope in Latin America, at the Eucharistic Congress.'), ('it', 'Bogotá', 'Primo papa in America Latina.'), ('pt', 'Bogotá', 'Primeiro papa na América Latina.'), ('fr', 'Bogotá', 'Premier pape en Amérique latine.'), ('de', 'Bogotá', 'Erster Papst in Lateinamerika.'), ('la', 'Bogota', 'Primus papa in America Latina.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Pablo VI', 'lead': '«Tu es Petrus», de Palestrina, «tú eres Pedro», cantado en la Capilla Sixtina; el «Veni Creator Spiritus», con el que se abrían las sesiones del Concilio, y «Adoro te devote», el himno eucarístico de Santo Tomás, para el papa del Congreso Eucarístico de Bogotá.'},
                'en': {'title': 'Music for Saint Paul VI', 'lead': 'Palestrina’s “Tu es Petrus,” “you are Peter,” sung in the Sistine Chapel; the “Veni Creator Spiritus,” with which the Council sessions opened; and “Adoro te devote,” Saint Thomas’s Eucharistic hymn, for the pope of the Eucharistic Congress of Bogotá.'}},
 'hymns': [
  {'title': 'Tu es Petrus · Palestrina', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Tú eres Pedro, y sobre esta piedra edificaré mi Iglesia»: para un sucesor de Pedro.', '“You are Peter, and upon this rock I will build my Church”: for a successor of Peter.', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=dPsMQwkDUdo')]},
  {'title': 'Veni Creator Spiritus', 'lang': 'la', 'sub': k('Himno al Espíritu Santo', 'Hymn to the Holy Spirit', 'Inno allo Spirito Santo', 'Hino ao Espírito Santo', 'Hymne à l’Esprit Saint', 'Hymnus an den Heiligen Geist', 'Hymnus'),
   'note': k('«Ven, Espíritu Creador»: el himno que invocaba al Espíritu sobre el Concilio.', '“Come, Creator Spirit”: the hymn that called down the Spirit upon the Council.', '', '', '', '', ''),
   'listen': [listen('Sacra Musica', 'chant', 'https://www.youtube.com/watch?v=zsPo3lNAZsY')]},
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno eucarístico de Santo Tomás', 'Eucharistic hymn of Saint Thomas', 'Inno eucaristico di san Tommaso', 'Hino eucarístico de São Tomás', 'Hymne eucharistique de saint Thomas', 'Eucharistischer Hymnus des hl. Thomas', 'Hymnus'),
   'note': k('«Te adoro con devoción, Dios escondido»: para el papa que vino a Bogotá a un Congreso Eucarístico.', '“I adore you devoutly, hidden God”: for the pope who came to Bogotá for a Eucharistic Congress.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]}],
 'playlistLabel': k('San Pablo VI: escucha las tres piezas seguidas', 'Saint Paul VI: play all three pieces', 'San Paolo VI: ascolta tutti i brani', 'São Paulo VI: ouve todas as peças', 'Saint Paul VI : écoute les trois pièces', 'Hl. Paul VI.: alle Stücke anhören', 'S. Paulus VI: omnia audi'),
 'bookDeep': {'links': [PV | {'lang': 'es'}, PVEN | {'lang': 'en'}],
  'es': {'title': 'Homilía a los campesinos colombianos', 'paras': [
   'El 23 de agosto de 1968, durante el Congreso Eucarístico Internacional de Bogotá, San Pablo VI celebró una misa para los campesinos de Colombia y de toda América Latina.',
   'La presenta como uno de los momentos más importantes de su viaje, y saluda a los campesinos con un cariño muy grande.',
   'Siguiendo el Evangelio de Mateo, capítulo 25, les dice que los pobres son un signo de la presencia de Cristo, y les dice: vosotros sois Cristo para nos.',
   'Expresa su amor de pastor y su solidaridad con las duras condiciones en que vivían muchos de ellos, y recuerda la enseñanza social de la Iglesia y del Concilio.',
   'Se compromete a defender su dignidad y pide a los gobiernos y a quienes tienen más que trabajen por reformas justas, también en el reparto de la tierra.',
   'Los anima a valorar su riqueza espiritual, a rechazar la violencia, a unirse y a mejorar su trabajo, y termina con su bendición para ellos y sus familias.',
   'El texto está gratis en la página del Vaticano y se lee en quince minutos.']},
  'en': {'title': 'Homily to the farmworkers of Colombia', 'paras': [
   'On August 23, 1968, during the International Eucharistic Congress of Bogotá, Saint Paul VI celebrated a Mass for the farmworkers of Colombia and all of Latin America.',
   'He presents it as one of the most important moments of his journey, and greets the farmworkers with great affection.',
   'Following the Gospel of Matthew, chapter 25, he tells them that the poor are a sign of Christ’s presence, and says: you are Christ for us.',
   'He expresses his love as a shepherd and his solidarity with the hard conditions in which many of them lived, and recalls the social teaching of the Church and of the Council.',
   'He commits himself to defending their dignity and asks governments and those who have more to work for just reforms, including the distribution of land.',
   'He encourages them to value their spiritual riches, to reject violence, to unite and to improve their work, and ends with his blessing for them and their families.',
   'The text is free on the Vatican website, in Spanish, and takes fifteen minutes to read.']}}}

if __name__ == '__main__':
    build(D)
