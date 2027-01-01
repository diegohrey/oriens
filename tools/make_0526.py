import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 26 de mayo de 2027: San Felipe Neri', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-26'}
VN = {'label': 'Vatican News · Santos del 26 de mayo: San Felipe Neri', 'url': 'https://www.vaticannews.va/es/santos/05/26.html'}
FR = {'label': 'Papa Francisco · Mensaje en el quinto centenario del nacimiento de San Felipe Neri, 26 de mayo de 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/messages/pont-messages/2015/documents/papa-francesco_20150526_messaggio-v-centenario-san-filippo-neri.html'}
FREN = {'label': 'Pope Francis · Message for the fifth centenary of the birth of Saint Philip Neri, May 26, 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/messages/pont-messages/2015/documents/papa-francesco_20150526_messaggio-v-centenario-san-filippo-neri.html'}

AM = ('Señor Jesús, / hoy subías a Jerusalén delante de tus discípulos, / y Santiago y Juan te pidieron / sentarse uno a tu derecha y otro a tu izquierda / en tu gloria. / Y tú les dijiste: / no sabéis lo que pedís. / El que quiera ser grande entre vosotros, / que sea vuestro servidor, / porque el Hijo del hombre no ha venido a ser servido, / sino a servir / y a dar su vida en rescate por muchos. // '
      'Señor, / dame la alegría de San Felipe Neri, / que servía a todos con buen humor / y preparaba a los jóvenes para confesarse y rezar. / Quítame la tristeza y el orgullo, / y hazme hoy instrumento de tu alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / muéstranos, Señor, la luz de tu misericordia. // '
      'Hoy recordamos a San Felipe Neri, / el apóstol de Roma, / el santo de la alegría. / Reunía a los jóvenes para rezar, / cantar y leer la Biblia, / y así nació el Oratorio. / Pasaba horas en el confesionario / y enseñaba con buen humor. // '
      'Esta noche, / antes de dormir, / da gracias a Dios por tres alegrías del día. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you were going up to Jerusalem ahead of your disciples, and James and John asked you to let them sit one at your right and the other at your left in your glory. And you said to them: you do not know what you are asking. Whoever wishes to be great among you will be your servant, for the Son of Man did not come to be served but to serve and to give his life as a ransom for many. '
         'Lord, give me the joy of Saint Philip Neri, who served everyone with good humor and prepared young people to go to confession and to pray. Take from me sadness and pride, and make me today an instrument of your joy. Amen.')

D = {'date': '2027-05-26', 'slug': 'san-felipe-neri', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Felipe Neri, presbítero', 'title': 'El santo de la alegría', 'am': AM, 'pm': PM,
  'liturgy': 'San Felipe Neri · Eclo 36,1.4-5a.10-17; Sal 78; Mc 10,32-45',
  'virtue': 'Alegría',
  'gesture': 'Hoy haz reír a alguien que está triste.',
  'life': ['Felipe Neri nació en Florencia el 21 de julio de 1515. Joven todavía, dejó un buen futuro en los negocios de un pariente y se fue a Roma, donde vivió sesenta años. Allí fue primero un laico que estudiaba, rezaba en las catacumbas y servía a los pobres y a los enfermos.',
           'Cuentan que en la fiesta de Pentecostés de 1544, rezando en las catacumbas de San Sebastián, sintió con tanta fuerza el amor del Espíritu Santo que su corazón quedó ardiendo para siempre. En 1548 fundó una cofradía para atender a los peregrinos pobres.',
           'En 1551 fue ordenado sacerdote. Pasaba horas en el confesionario, y reunía a jóvenes y adultos para rezar, leer la Biblia y las vidas de los santos, cantar y ayudar a los pobres. Así nació el Oratorio, aprobado por el papa Gregorio XIII en 1575, y de sus cantos nació la forma musical que llamamos oratorio.',
           'Era famoso por su buen humor y su sencillez: decía que un corazón alegre se hace santo más fácilmente. Partió a la casa del Padre en Roma el 26 de mayo de 1595, y fue canonizado en 1622, el mismo día que San Ignacio, Santa Teresa, San Francisco Javier y San Isidro.'],
  'facts': ['Vivió sesenta años en Roma y lo llaman el apóstol de Roma.', 'Fundó el Oratorio, aprobado en 1575.', 'De su Oratorio nació la forma musical del oratorio.'],
  'book': {'title': 'Mensaje en el quinto centenario de San Felipe Neri', 'author': 'Papa Francisco, 2015', 'quote': 'Estas peculiaridades suyas tenían su origen en su ardiente experiencia de Cristo.', 'cite': 'Mensaje del 26 de mayo de 2015', 'note': 'El papa Francisco escribió a los oratorianos en los quinientos años del nacimiento de su fundador.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Felipe viene del griego «Phílippos»: el amigo de los caballos.'},
 'en': {'name': 'Saint Philip Neri, Priest', 'title': 'The saint of joy', 'prayer': PR_EN,
  'liturgy': 'Saint Philip Neri · Sir 36:1, 4-5a, 10-17; Ps 79; Mk 10:32-45',
  'virtue': 'Joy',
  'gesture': 'Today make someone who is sad laugh.',
  'life': ['Philip Neri was born in Florence on July 21, 1515. Still young, he left a good future in a relative’s business and went to Rome, where he lived for sixty years. There he was first a layman who studied, prayed in the catacombs and served the poor and the sick.',
           'It is said that on the feast of Pentecost in 1544, praying in the catacombs of Saint Sebastian, he felt the love of the Holy Spirit so strongly that his heart was set on fire forever. In 1548 he founded a confraternity to care for poor pilgrims.',
           'In 1551 he was ordained a priest. He spent hours in the confessional, and gathered young people and adults to pray, read the Bible and the lives of the saints, sing and help the poor. So the Oratory was born, approved by Pope Gregory XIII in 1575, and from its songs came the musical form we call the oratorio.',
           'He was famous for his good humor and simplicity: he said a cheerful heart becomes holy more easily. He went home to the Father in Rome on May 26, 1595, and was canonized in 1622, on the same day as Saint Ignatius, Saint Teresa, Saint Francis Xavier and Saint Isidore.'],
  'facts': ['He lived sixty years in Rome and is called the apostle of Rome.', 'He founded the Oratory, approved in 1575.', 'From his Oratory came the musical form of the oratorio.'],
  'book': {'title': 'Message for the fifth centenary of Saint Philip Neri', 'author': 'Pope Francis, 2015', 'quote': '', 'cite': '', 'note': 'Pope Francis wrote to the Oratorians on the five hundredth anniversary of their founder’s birth.'},
  'sources': [FREN],
  'nameNote': 'Philip comes from the Greek “Philippos”: lover of horses.'},
 'short': {
  'it': ('San Filippo Neri, presbitero', 'Il santo della gioia', 'Oggi fa’ sorridere qualcuno che è triste.', 'Signore, fammi strumento della tua gioia. Amen.', 'Fondò l’Oratorio, approvato nel 1575.', 'Gioia'),
  'pt': ('São Filipe Néri, presbítero', 'O santo da alegria', 'Hoje faz rir alguém que está triste.', 'Senhor, faz-me instrumento da tua alegria. Amém.', 'Fundou o Oratório, aprovado em 1575.', 'Alegria'),
  'fr': ('Saint Philippe Néri, prêtre', 'Le saint de la joie', 'Aujourd’hui, fais rire quelqu’un qui est triste.', 'Seigneur, fais de moi l’instrument de ta joie. Amen.', 'Il fonda l’Oratoire, approuvé en 1575.', 'Joie'),
  'de': ('Heiliger Philipp Neri, Priester', 'Der Heilige der Freude', 'Bring heute jemanden, der traurig ist, zum Lachen.', 'Herr, mach mich zum Werkzeug deiner Freude. Amen.', 'Er gründete das Oratorium, 1575 bestätigt.', 'Freude'),
  'la': ('Sanctus Philippus Nerius, presbyter', 'Sanctus laetitiae', 'Hodie tristem ride fac.', 'Domine, fac me instrumentum laetitiae tuae. Amen.', 'Oratorium condidit.', 'Laetitia')},
 'bookShort': ('Nuntius in V centenario S. Philippi Nerii', 'Franciscus'),
 'names': {'la': 'Philippus', 'es': 'Felipe', 'it': 'Filippo', 'pt': 'Filipe', 'fr': 'Philippe', 'en': 'Philip', 'de': 'Philipp', 'pl': 'Filip', 'tl': 'Felipe', 'sw': 'Filipo'},
 'feast': k('26 de mayo', 'May 26', '26 maggio', '26 de maio', '26 mai', '26. Mai', 'VII Kalendas Iunias'),
 'places': [
  {'lat': 43.7696, 'lon': 11.2558, 'year': '1515', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Florencia', 'Donde nació.'), ('en', 'Florence', 'Where he was born.'), ('it', 'Firenze', 'Vi nacque.'), ('pt', 'Florença', 'Ali nasceu.'), ('fr', 'Florence', 'Il y naquit.'), ('de', 'Florenz', 'Geburtsort.'), ('la', 'Florentia', 'Natus est.')]}},
  {'lat': 41.8985, 'lon': 12.4692, 'year': '1575', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Santa María en Vallicella', 'La Chiesa Nuova, casa del Oratorio.'), ('en', 'Rome, Santa Maria in Vallicella', 'The Chiesa Nuova, home of the Oratory.'), ('it', 'Roma, Chiesa Nuova', 'Casa dell’Oratorio.'), ('pt', 'Roma, Chiesa Nuova', 'Casa do Oratório.'), ('fr', 'Rome, Chiesa Nuova', 'Maison de l’Oratoire.'), ('de', 'Rom, Chiesa Nuova', 'Haus des Oratoriums.'), ('la', 'Roma, S. Maria in Vallicella', 'Oratorium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Felipe Neri', 'lead': '«Gaudete in Domino semper», «estad siempre alegres en el Señor», para el santo de la alegría; «Super flumina Babylonis», de Palestrina, el gran músico de la Roma de Felipe, y «Exsultate justi», de Viadana, «aclamad, justos, al Señor».'},
                'en': {'title': 'Music for Saint Philip Neri', 'lead': '“Gaudete in Domino semper,” “rejoice in the Lord always,” for the saint of joy; Palestrina’s “Super flumina Babylonis,” by the great musician of Philip’s Rome; and Viadana’s “Exsultate justi,” “rejoice in the Lord, you just.”'}},
 'hymns': [
  {'title': 'Gaudete in Domino semper', 'lang': 'la', 'sub': k('Introito gregoriano', 'Gregorian introit', 'Introito gregoriano', 'Intróito gregoriano', 'Introït grégorien', 'Gregorianischer Introitus', 'Introitus'),
   'note': k('«Estad siempre alegres en el Señor; os lo repito: estad alegres»: el lema de toda su vida.', '“Rejoice in the Lord always; again I say, rejoice”: the motto of his whole life.', '', '', '', '', ''),
   'listen': [listen('Graduale Project', 'chant', 'https://www.youtube.com/watch?v=fh-s8GgB8q8')]},
  {'title': 'Super flumina Babylonis · Palestrina', 'lang': 'la', 'sub': k('Motete sobre el salmo 136', 'Motet on Psalm 137', 'Mottetto sul salmo 136', 'Moteto sobre o salmo 136', 'Motet sur le psaume 136', 'Motette über Psalm 137', 'Motettum'),
   'note': k('Palestrina, el maestro de la música sagrada en la Roma de San Felipe, al que tradicionalmente se cuenta entre sus amigos.', 'Palestrina, master of sacred music in Saint Philip’s Rome, traditionally counted among his friends.', '', '', '', '', ''),
   'listen': [listen('UNT A Cappella Choir', 'polyphony', 'https://www.youtube.com/watch?v=_19wqEm8zs8')]},
  {'title': 'Exsultate justi · Viadana', 'lang': 'la', 'sub': k('Motete sobre el salmo 32', 'Motet on Psalm 33', 'Mottetto sul salmo 32', 'Moteto sobre o salmo 32', 'Motet sur le psaume 32', 'Motette über Psalm 33', 'Motettum'),
   'note': k('«Aclamad, justos, al Señor»: un canto alegre de su tiempo, como los que animaban el Oratorio.', '“Rejoice in the Lord, you just”: a joyful song of his time, like those that enlivened the Oratory.', '', '', '', '', ''),
   'listen': [listen('Paul Jernberg', 'choir', 'https://www.youtube.com/watch?v=N06oUUJArrQ')]}],
 'playlistLabel': k('San Felipe Neri: escucha las tres piezas seguidas', 'Saint Philip Neri: play all three pieces', 'San Filippo Neri: ascolta tutti i brani', 'São Filipe Néri: ouve todas as peças', 'Saint Philippe Néri : écoute les trois pièces', 'Hl. Philipp Neri: alle Stücke anhören', 'S. Philippus Nerius: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Mensaje en el quinto centenario de San Felipe Neri', 'paras': [
   'El 26 de mayo de 2015, el papa Francisco escribió a la Confederación del Oratorio en los quinientos años del nacimiento de San Felipe Neri, nacido en Florencia el 21 de julio de 1515.',
   'Recuerda que Felipe vivió sesenta años en Roma y que se ganó el título de apóstol de Roma. Su apostolado se basaba en la relación personal y la amistad.',
   'Explica que la alegría es el fundamento del espíritu oratoriano, y desea que siga siendo el clima de sus comunidades y de su trabajo apostólico.',
   'Describe el Oratorio como una comunidad de la Iglesia centrada en la oración, la Escritura, la preparación para los sacramentos, las vidas de los santos y la caridad con los pobres.',
   'Habla de su entrega apasionada al sacramento de la confesión y de cómo acompañaba a sus discípulos en su crecimiento espiritual y en las dificultades de la vida.',
   'Dice que todas esas peculiaridades nacían de su ardiente experiencia de Cristo, y que hoy los jóvenes necesitan personas que recen y enseñen a rezar.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Message for the fifth centenary of Saint Philip Neri', 'paras': [
   'On May 26, 2015, Pope Francis wrote to the Confederation of the Oratory for the five hundredth anniversary of the birth of Saint Philip Neri, born in Florence on July 21, 1515.',
   'He recalls that Philip lived sixty years in Rome and earned the title of apostle of Rome. His apostolate rested on personal relationship and friendship.',
   'He explains that joy is the foundation of the Oratorian spirit, and hopes it will remain the atmosphere of their communities and their apostolic work.',
   'He describes the Oratory as a Church community centered on prayer, Scripture, preparation for the sacraments, the lives of the saints and charity to the poor.',
   'He speaks of Philip’s passionate dedication to the sacrament of confession and of how he accompanied his disciples in their spiritual growth and in life’s difficulties.',
   'He says that all these traits were born of his ardent experience of Christ, and that young people today need people who pray and teach others to pray.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
