import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 22 de abril de 2027: jueves de la IV semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-22'}
VN = {'label': 'Vatican News · Santos del 22 de abril: San Sotero, papa', 'url': 'https://www.vaticannews.va/es/santos/04/22.html'}
DG = {'label': 'Carta a Diogneto, capítulos 5 y 6: los cristianos en el mundo (vatican.va)', 'url': 'https://www.vatican.va/spirit/documents/spirit_20010522_diogneto_sp.html'}
DGEN = {'label': 'Letter to Diognetus, chapters 5 and 6 (vatican.va)', 'url': 'https://www.vatican.va/spirit/documents/spirit_20010522_diogneto_en.html'}

AM = ('Señor Jesús, / después de lavar los pies a tus discípulos, / les dijiste: / el criado no es más que su amo, / ni el enviado es más que el que lo envía. / Puesto que sabéis esto, / dichosos vosotros si lo ponéis en práctica. // '
      'El que recibe a mi enviado, / me recibe a mí; / y el que me recibe a mí, / recibe al que me ha enviado. // '
      'Hoy los Hechos cuentan / que Pablo anunció en Antioquía de Pisidia / que Dios había cumplido su promesa / y había enviado a Jesús como salvador. // '
      'Señor, / que hoy sepa servir sin hacer ruido, como tú, / y recibirte con alegría en cada persona / que tú me envíes. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / cantaré eternamente las misericordias del Señor. // '
      'Hoy recordamos al papa San Sotero, / que cuidó con amor de los cristianos pobres / y enviaba ayuda a las Iglesias lejanas, / para que nadie se quedara solo en la necesidad. // '
      'Esta noche, / antes de dormir, / piensa a quién puedes ayudar mañana / sin que nadie lo sepa, / y pon a esa persona en manos de Dios. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, after washing your disciples’ feet, you told them: no slave is greater than his master, nor is a messenger greater than the one who sent him. If you understand this, blessed are you if you do it. Whoever receives the one I send receives me, and whoever receives me receives the one who sent me. '
         'Today the Acts tell us that Paul proclaimed in Antioch of Pisidia that God had kept his promise and had sent Jesus as savior. Lord, may I know how to serve quietly today, as you did, and to receive you with joy in every person you send me. Amen.')

D = {'date': '2027-04-22', 'slug': 'san-sotero', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Sotero, papa', 'title': 'El papa de la caridad', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la IV semana de Pascua · Hch 13,13-25; Sal 88; Jn 13,16-20',
  'virtue': 'Caridad generosa',
  'gesture': 'Hoy ayuda a alguien en secreto, sin que lo sepa nadie.',
  'life': ['Sotero nació en Fondi, en Italia, y fue obispo de Roma más o menos entre los años 166 y 175, después de San Aniceto. Era un tiempo de persecución, en que los cristianos de muchas ciudades vivían con miedo y en pobreza.',
           'Su pontificado se recuerda sobre todo por la caridad. La Iglesia de Roma ayudaba a los cristianos pobres, a los que trabajaban en las minas por su fe y a las Iglesias de otras ciudades.',
           'Eusebio de Cesarea conserva una carta de San Dionisio, obispo de Corinto, que da gracias a Sotero por esa costumbre de Roma de enviar ayuda, y cuenta que la carta de Sotero se leía en la iglesia de Corinto los domingos.',
           'Sotero partió a la casa del Padre hacia el año 175, y la tradición lo venera como mártir. Su nombre, en griego, significa «salvador»: en su servicio a los pobres se veía el rostro de Cristo.'],
  'facts': ['San Sotero fue papa más o menos entre los años 166 y 175.', 'La Iglesia de Roma enviaba ayuda a los cristianos pobres de otras ciudades.', 'San Dionisio de Corinto le agradeció esa caridad en una carta.'],
  'book': {'title': 'Carta a Diogneto', 'author': 'Autor anónimo, siglo II', 'quote': 'Los cristianos son en el mundo lo que el alma es en el cuerpo.', 'cite': 'Carta a Diogneto, 6', 'note': 'Un escrito de la misma época de San Sotero, que cuenta cómo vivían los primeros cristianos en medio del mundo.'},
  'sources': [EV, VN, DG],
  'nameNote': 'Sotero viene del griego «sotér»: salvador.'},
 'en': {'name': 'Saint Soter, Pope', 'title': 'The pope of charity', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Fourth Week of Easter · Acts 13:13-25; Ps 89; Jn 13:16-20',
  'virtue': 'Generous charity',
  'gesture': 'Today help someone in secret, without anyone knowing.',
  'life': ['Soter was born in Fondi, in Italy, and was bishop of Rome roughly between 166 and 175, after Saint Anicetus. It was a time of persecution, when Christians in many cities lived in fear and poverty.',
           'His pontificate is remembered above all for charity. The Church of Rome helped poor Christians, those sent to work in the mines for their faith, and the Churches of other cities.',
           'Eusebius of Caesarea preserves a letter from Saint Dionysius, bishop of Corinth, thanking Soter for this custom of Rome of sending help, and telling that Soter’s letter was read in the church of Corinth on Sundays.',
           'Soter went home to the Father around 175, and tradition venerates him as a martyr. His name, in Greek, means “savior”: in his service of the poor the face of Christ could be seen.'],
  'facts': ['Saint Soter was pope roughly between 166 and 175.', 'The Church of Rome sent help to poor Christians in other cities.', 'Saint Dionysius of Corinth thanked him for this charity in a letter.'],
  'book': {'title': 'Letter to Diognetus', 'author': 'Anonymous, second century', 'quote': '', 'cite': '', 'note': 'A writing from Saint Soter’s own time, which tells how the first Christians lived in the midst of the world.'},
  'sources': [DGEN],
  'nameNote': 'Soter comes from the Greek “soter”: savior.'},
 'short': {
  'it': ('San Sotero, papa', 'Il papa della carità', 'Oggi aiuta qualcuno in segreto.', 'Signore, insegnami a servire senza rumore. Amen.', 'Roma mandava aiuti alle Chiese povere.', 'Carità generosa'),
  'pt': ('São Sotero, papa', 'O papa da caridade', 'Hoje ajuda alguém em segredo.', 'Senhor, ensina-me a servir sem ruído. Amém.', 'Roma enviava ajuda às Igrejas pobres.', 'Caridade generosa'),
  'fr': ('Saint Soter, pape', 'Le pape de la charité', 'Aujourd’hui, aide quelqu’un en secret.', 'Seigneur, apprends-moi à servir sans bruit. Amen.', 'Rome envoyait de l’aide aux Églises pauvres.', 'Charité généreuse'),
  'de': ('Heiliger Soter, Papst', 'Der Papst der Nächstenliebe', 'Hilf heute jemandem im Verborgenen.', 'Herr, lehre mich, still zu dienen. Amen.', 'Rom schickte Hilfe an arme Gemeinden.', 'Großzügige Liebe'),
  'la': ('Sanctus Soter, papa', 'Papa caritatis', 'Hodie in occulto adiuva.', 'Domine, doce me servire. Amen.', 'Roma ecclesiis pauperibus subveniebat.', 'Caritas')},
 'bookShort': ('Epistula ad Diognetum', 'Saeculum II'),
 'names': {'la': 'Soter', 'es': 'Sotero', 'it': 'Sotero', 'pt': 'Sotero', 'fr': 'Soter', 'en': 'Soter', 'de': 'Soter', 'pl': 'Soter', 'tl': 'Sotero', 'sw': 'Sotero'},
 'feast': k('22 de abril', 'April 22', '22 aprile', '22 de abril', '22 avril', '22. April', 'X Kalendas Maias'),
 'places': [
  {'lat': 41.3567, 'lon': 13.4247, 'year': '120', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Fondi', 'Su ciudad natal.'), ('en', 'Fondi', 'His birthplace.'), ('it', 'Fondi', 'Città natale.'), ('pt', 'Fondi', 'Cidade natal.'), ('fr', 'Fondi', 'Ville natale.'), ('de', 'Fondi', 'Geburtsort.'), ('la', 'Fundi', 'Patria.')]}},
  {'lat': 37.9057, 'lon': 22.8792, 'year': '170', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Corinto', 'Donde se leía su carta los domingos.'), ('en', 'Corinth', 'Where his letter was read on Sundays.'), ('it', 'Corinto', 'Vi si leggeva la sua lettera.'), ('pt', 'Corinto', 'Lia-se a sua carta.'), ('fr', 'Corinthe', 'On y lisait sa lettre.'), ('de', 'Korinth', 'Sein Brief wurde verlesen.'), ('la', 'Corinthus', 'Epistula eius legebatur.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Sotero', 'lead': '«Misericordias Domini», «cantaré eternamente las misericordias del Señor», el salmo 88 del día en la música de Mozart; «Ubi caritas» de Maurice Duruflé, «donde hay caridad y amor, allí está Dios», y «Tu es Petrus» de Palestrina, para un sucesor de Pedro.'},
                'en': {'title': 'Music for Saint Soter', 'lead': '“Misericordias Domini,” “I will sing for ever of the mercies of the Lord,” the day’s Psalm 89 set by Mozart; Maurice Duruflé’s “Ubi caritas,” “where charity and love are, God is there”; and Palestrina’s “Tu es Petrus,” for a successor of Peter.'}},
 'hymns': [
  {'title': 'Misericordias Domini · Mozart', 'lang': 'la', 'sub': k('Ofertorio, K. 222', 'Offertory, K. 222', 'Offertorio, K. 222', 'Ofertório, K. 222', 'Offertoire, K. 222', 'Offertorium, KV 222', 'Offertorium'),
   'note': k('El salmo de hoy: cantaré eternamente las misericordias del Señor.', 'Today’s psalm: I will sing for ever of the mercies of the Lord.', '', '', '', '', ''),
   'listen': [listen('Anthony Mondon', 'orchestra', 'https://www.youtube.com/watch?v=u5dGgwydwG4')]},
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Motete sobre el canto gregoriano', 'Motet on the Gregorian chant', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: para el papa de la caridad.', '“Where charity and love are, God is there”: for the pope of charity.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]},
  {'title': 'Tu es Petrus · Palestrina', 'lang': 'la', 'sub': k('Motete para los papas', 'Motet for the popes', 'Mottetto per i papi', 'Moteto para os papas', 'Motet pour les papes', 'Motette für die Päpste', 'Motettum'),
   'note': k('«Tú eres Pedro, y sobre esta piedra edificaré mi Iglesia»: para uno de los primeros sucesores de Pedro.', '“You are Peter, and on this rock I will build my Church”: for one of Peter’s first successors.', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=dPsMQwkDUdo')]}],
 'playlistLabel': k('San Sotero: escucha las tres piezas seguidas', 'Saint Soter: play all three pieces', 'San Sotero: ascolta tutti i brani', 'São Sotero: ouve todas as peças', 'Saint Soter : écoute les trois pièces', 'Hl. Soter: alle Stücke anhören', 'S. Soter: omnia audi'),
 'bookDeep': {'links': [DG | {'lang': 'es'}, DGEN | {'lang': 'en'}],
  'es': {'title': 'Carta a Diogneto', 'paras': [
   'La Carta a Diogneto es un escrito cristiano del siglo II, de la misma época de San Sotero. No sabemos quién la escribió. Responde a un pagano culto, Diogneto, que quería saber quiénes eran los cristianos y cómo vivían.',
   'El Vaticano ofrece los capítulos cinco y seis, los más famosos. Empiezan así: los cristianos no se distinguen de los demás hombres ni por el lugar donde viven, ni por su lengua, ni por sus costumbres.',
   'Viven en sus ciudades, se visten y comen como los demás. Pero su manera de vivir es admirable: se casan y tienen hijos, pero no abandonan a los niños; comparten la mesa, pero no el lecho.',
   'Obedecen las leyes, y con su vida van más allá de las leyes. Aman a todos, y todos los persiguen. Son pobres, y enriquecen a muchos. Es la caridad que vivía la Iglesia de Sotero.',
   'El capítulo seis tiene la frase más conocida: los cristianos son en el mundo lo que el alma es en el cuerpo. El alma está en todo el cuerpo, y los cristianos están en todas las ciudades del mundo.',
   'Dios les ha confiado un puesto que no les está permitido abandonar. Es una invitación a vivir la fe en medio de la vida de todos los días, sin huir del mundo.',
   'El texto está gratis en la página del Vaticano y se lee en cinco minutos.']},
  'en': {'title': 'Letter to Diognetus', 'paras': [
   'The Letter to Diognetus is a Christian writing from the second century, from Saint Soter’s own time. We do not know who wrote it. It answers an educated pagan, Diognetus, who wanted to know who the Christians were and how they lived.',
   'The Vatican offers chapters five and six, the most famous. They begin: Christians are indistinguishable from other men either by nationality, language or customs.',
   'They live in their cities, dress and eat like others. But their way of life is admirable: they marry and have children, but do not abandon infants; they share their table, but not their bed.',
   'They obey the laws, and in their lives go beyond the laws. They love all, and all persecute them. They are poor, and make many rich. It is the charity the Church of Soter lived.',
   'Chapter six has the best-known sentence: what the soul is in the body, that Christians are in the world. The soul is in the whole body, and Christians are in all the cities of the world.',
   'God has given them a post they are not allowed to abandon. It is an invitation to live the faith in the midst of everyday life, without fleeing the world.',
   'The text is free on the Vatican website and takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
