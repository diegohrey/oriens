import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 26 de abril de 2027: lunes de la V semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-26'}
VN = {'label': 'Vatican News · Santos del 26 de abril: San Cleto, papa', 'url': 'https://www.vaticannews.va/es/santos/04/26.html'}
PR = {'label': 'Benedicto XVI · Audiencia general del 7 de junio de 2006: Pedro, la roca (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20060607.html'}
PREN = {'label': 'Benedict XVI · General Audience, June 7, 2006: Peter, the rock (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20060607.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / el que acepta mis mandamientos y los guarda, / ese me ama; / y al que me ama lo amará mi Padre, / y yo también lo amaré / y me manifestaré a él. // '
      'El que me ama guardará mi palabra, / y mi Padre lo amará, / y vendremos a él / y haremos morada en él. // '
      'El Paráclito, el Espíritu Santo, / que enviará el Padre en mi nombre, / será quien os lo enseñe todo / y os vaya recordando todo lo que os he dicho. // '
      'Hoy en los Hechos, / Pablo y Bernabé dicen a la gente: / somos hombres como vosotros, / y os anunciamos al Dios vivo. // '
      'Señor, / ven hoy a mi casa y quédate, / y que tu Espíritu me recuerde tus palabras. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / no a nosotros, Señor, no a nosotros, / sino a tu nombre da la gloria. // '
      'Hoy recordamos al papa San Cleto, / el tercer obispo de Roma después de San Pedro, / que según la tradición cuidó el lugar / donde descansaba el apóstol. // '
      'Esta noche, / antes de dormir, / reza por el papa / y por los obispos que guían hoy la Iglesia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: whoever has my commandments and keeps them is the one who loves me; and whoever loves me will be loved by my Father, and I will love him and reveal myself to him. Whoever loves me will keep my word, and my Father will love him, and we will come to him and make our dwelling with him. '
         'The Advocate, the Holy Spirit, whom the Father will send in my name, will teach you everything and remind you of all that I told you. Today in the Acts, Paul and Barnabas tell the people: we are human beings like you, and we proclaim to you the living God. Lord, come to my house today and stay, and may your Spirit remind me of your words. Amen.')

D = {'date': '2027-04-26', 'slug': 'san-cleto', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Cleto, papa', 'title': 'El tercer sucesor de Pedro', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la V semana de Pascua · Hch 14,5-18; Sal 113B; Jn 14,21-26',
  'virtue': 'Fidelidad',
  'gesture': 'Hoy reza un padrenuestro por el papa.',
  'life': ['Cleto, también llamado Anacleto, fue el tercer obispo de Roma después de San Pedro y San Lino. Así lo recuerdan las listas más antiguas de los papas, como la de San Ireneo de Lyon.',
           'Vivió en el siglo I, cuando la Iglesia de Roma era todavía pequeña y había conocido la persecución de Nerón. Durante su pontificado, más o menos entre los años 80 y 90, se inauguró el Coliseo de Roma.',
           'Sabemos muy poco de su vida. Según la tradición, cuidó la memoria del sepulcro de San Pedro en la colina del Vaticano y quiso ser sepultado cerca de él. La Iglesia lo venera como mártir.',
           'Su nombre aparece en el Canon Romano de la misa, junto a Lino y Clemente: «Lino, Cleto, Clemente…». Cada vez que se reza esa plegaria, la Iglesia lo recuerda.'],
  'facts': ['San Cleto fue el tercer obispo de Roma después de San Pedro.', 'Su nombre aparece en el Canon Romano de la misa.', 'Según la tradición, fue sepultado cerca de San Pedro.'],
  'book': {'title': 'Pedro, la roca', 'author': 'Benedicto XVI, 2006', 'quote': 'Sólo juntos podemos estar con Cristo, que es el Señor de todos.', 'cite': 'Audiencia general del 7 de junio de 2006', 'note': 'La catequesis de Benedicto XVI sobre San Pedro, la roca sobre la que Cristo edificó su Iglesia, para el día de uno de sus primeros sucesores.'},
  'sources': [EV, VN, PR],
  'nameNote': 'Cleto viene del griego «kletós»: llamado; Anacleto, «el que ha sido llamado de nuevo».'},
 'en': {'name': 'Saint Cletus, Pope', 'title': 'The third successor of Peter', 'prayer': PR_EN,
  'liturgy': 'Monday of the Fifth Week of Easter · Acts 14:5-18; Ps 115; Jn 14:21-26',
  'virtue': 'Faithfulness',
  'gesture': 'Today pray an Our Father for the pope.',
  'life': ['Cletus, also called Anacletus, was the third bishop of Rome after Saint Peter and Saint Linus. So the oldest lists of popes remember him, such as that of Saint Irenaeus of Lyon.',
           'He lived in the first century, when the Church of Rome was still small and had known Nero’s persecution. During his pontificate, roughly between the years 80 and 90, the Colosseum in Rome was inaugurated.',
           'We know very little of his life. According to tradition, he cared for the memorial of Saint Peter’s tomb on the Vatican hill and wished to be buried near it. The Church venerates him as a martyr.',
           'His name appears in the Roman Canon of the Mass, beside Linus and Clement: “Linus, Cletus, Clement…”. Each time that prayer is said, the Church remembers him.'],
  'facts': ['Saint Cletus was the third bishop of Rome after Saint Peter.', 'His name appears in the Roman Canon of the Mass.', 'According to tradition, he was buried near Saint Peter.'],
  'book': {'title': 'Peter, the rock', 'author': 'Benedict XVI, 2006', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Peter, the rock on which Christ built his Church, for the day of one of his first successors.'},
  'sources': [PREN],
  'nameNote': 'Cletus comes from the Greek “kletos”: called; Anacletus, “called again”.'},
 'short': {
  'it': ('San Cleto, papa', 'Il terzo successore di Pietro', 'Oggi prega un Padre nostro per il papa.', 'Signore, vieni nella mia casa e rimani. Amen.', 'Il suo nome è nel Canone romano.', 'Fedeltà'),
  'pt': ('São Cleto, papa', 'O terceiro sucessor de Pedro', 'Hoje reza um pai-nosso pelo papa.', 'Senhor, vem à minha casa e fica. Amém.', 'O seu nome está no Cânone romano.', 'Fidelidade'),
  'fr': ('Saint Clet, pape', 'Le troisième successeur de Pierre', 'Aujourd’hui, prie un Notre Père pour le pape.', 'Seigneur, viens dans ma maison et demeure. Amen.', 'Son nom est dans le Canon romain.', 'Fidélité'),
  'de': ('Heiliger Kletus, Papst', 'Der dritte Nachfolger Petri', 'Bete heute ein Vaterunser für den Papst.', 'Herr, komm in mein Haus und bleibe. Amen.', 'Sein Name steht im Römischen Kanon.', 'Treue'),
  'la': ('Sanctus Cletus, papa', 'Tertius Petri successor', 'Hodie pro papa ora.', 'Domine, mane nobiscum. Amen.', 'In Canone Romano nominatur.', 'Fidelitas')},
 'bookShort': ('Petrus, petra', 'Benedictus XVI'),
 'names': {'la': 'Cletus', 'es': 'Cleto', 'it': 'Cleto', 'pt': 'Cleto', 'fr': 'Clet', 'en': 'Cletus', 'de': 'Kletus', 'pl': 'Klet', 'tl': 'Cleto', 'sw': 'Kleto'},
 'feast': k('26 de abril', 'April 26', '26 aprile', '26 de abril', '26 avril', '26. April', 'VI Kalendas Maias'),
 'places': [
  {'lat': 41.9022, 'lon': 12.4539, 'year': '90', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, colina del Vaticano', 'Junto al sepulcro de San Pedro.'), ('en', 'Rome, Vatican hill', 'Beside Saint Peter’s tomb.'), ('it', 'Roma, Vaticano', 'Presso la tomba di Pietro.'), ('pt', 'Roma, Vaticano', 'Junto ao túmulo de Pedro.'), ('fr', 'Rome, Vatican', 'Près du tombeau de Pierre.'), ('de', 'Rom, Vatikan', 'Am Petrusgrab.'), ('la', 'Roma, Vaticanum', 'Iuxta sepulcrum Petri.')]}},
  {'lat': 41.8902, 'lon': 12.4922, 'year': '80', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, el Coliseo', 'Inaugurado en tiempos de su pontificado.'), ('en', 'Rome, the Colosseum', 'Inaugurated during his pontificate.'), ('it', 'Roma, Colosseo', 'Inaugurato in quegli anni.'), ('pt', 'Roma, Coliseu', 'Inaugurado nesses anos.'), ('fr', 'Rome, Colisée', 'Inauguré à cette époque.'), ('de', 'Rom, Kolosseum', 'In dieser Zeit eröffnet.'), ('la', 'Roma, Colosseum', 'Tunc dedicatum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Cleto', 'lead': '«Non nobis, Domine», «no a nosotros, Señor, sino a tu nombre da la gloria», el salmo del día en el canon de William Byrd; «Veni Creator Spiritus», para el Paráclito que nos lo enseña todo, y «Ecce sacerdos magnus» de Anton Bruckner, para un pastor de la Iglesia de Roma.'},
                'en': {'title': 'Music for Saint Cletus', 'lead': '“Non nobis, Domine,” “not to us, Lord, but to your name give glory,” the day’s psalm in William Byrd’s canon; “Veni Creator Spiritus,” for the Advocate who teaches us everything; and Anton Bruckner’s “Ecce sacerdos magnus,” for a shepherd of the Church of Rome.'}},
 'hymns': [
  {'title': 'Non nobis, Domine · Byrd', 'lang': 'la', 'sub': k('Canon sobre el salmo 113B', 'Canon on Psalm 115', 'Canone sul salmo 115', 'Cânone sobre o salmo 115', 'Canon sur le psaume 115', 'Kanon über Psalm 115', 'Canon'),
   'note': k('El salmo de hoy: no a nosotros, Señor, sino a tu nombre da la gloria.', 'Today’s psalm: not to us, Lord, but to your name give glory.', '', '', '', '', ''),
   'listen': [listen('Sine Nomine: Renaissance Choir', 'polyphony', 'https://www.youtube.com/watch?v=n_PZmCuzyVo')]},
  {'title': 'Veni Creator Spiritus', 'lang': 'la', 'sub': k('Himno al Espíritu Santo', 'Hymn to the Holy Spirit', 'Inno allo Spirito Santo', 'Hino ao Espírito Santo', 'Hymne à l’Esprit Saint', 'Hymnus an den Heiligen Geist', 'Hymnus'),
   'note': k('«Ven, Espíritu Creador»: el Paráclito que os lo enseñará todo.', '“Come, Creator Spirit”: the Advocate who will teach you everything.', '', '', '', '', ''),
   'listen': [listen('Sacra Musica', 'chant', 'https://www.youtube.com/watch?v=zsPo3lNAZsY')]},
  {'title': 'Ecce sacerdos magnus · Bruckner', 'lang': 'la', 'sub': k('Motete para la llegada de un obispo', 'Motet for a bishop’s arrival', 'Mottetto per un vescovo', 'Moteto para um bispo', 'Motet pour un évêque', 'Motette zum Bischofsempfang', 'Motettum'),
   'note': k('«He aquí el gran sacerdote»: para uno de los primeros obispos de Roma.', '“Behold the great priest”: for one of the first bishops of Rome.', '', '', '', '', ''),
   'listen': [listen('John Eliot Gardiner', 'choir', 'https://www.youtube.com/watch?v=3cnO7FdWicc')]}],
 'playlistLabel': k('San Cleto: escucha las tres piezas seguidas', 'Saint Cletus: play all three pieces', 'San Cleto: ascolta tutti i brani', 'São Cleto: ouve todas as peças', 'Saint Clet : écoute les trois pièces', 'Hl. Kletus: alle Stücke anhören', 'S. Cletus: omnia audi'),
 'bookDeep': {'links': [PR | {'lang': 'es'}, PREN | {'lang': 'en'}],
  'es': {'title': 'Pedro, la roca', 'paras': [
   'El 7 de junio de 2006, Benedicto XVI continuó en su audiencia general la serie de catequesis sobre San Pedro, el primero de los apóstoles.',
   'El Papa recuerda que Jesús le cambió el nombre a Simón y lo llamó Cefas, que significa roca. En griego y en latín ese nombre se convirtió en Pedro, y era una misión más que un apodo.',
   'Los Evangelios muestran el lugar especial de Pedro: Jesús se queda en su casa, sube a su barca, lo nombra el primero entre los Doce, y Pedro habla muchas veces en nombre de todos.',
   'En Cesarea de Filipo, Pedro confiesa que Jesús es el Mesías, y Jesús le responde que sobre esa roca edificará su Iglesia y que le dará las llaves del Reino.',
   'Después de la Resurrección, Pedro es el primero en ver al Señor resucitado y guía a la primera comunidad. El Papa une su misión a la Última Cena y a la Eucaristía: Pedro es el que guarda la comunión.',
   'Al final pide rezar por la unidad de todos los cristianos, porque solo juntos podemos estar con Cristo, que es el Señor de todos. Los sucesores de Pedro, como San Cleto, sirven a esa unidad.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Peter, the rock', 'paras': [
   'On June 7, 2006, Benedict XVI continued in his general audience the series of catecheses on Saint Peter, the first of the apostles.',
   'The Pope recalls that Jesus changed Simon’s name and called him Cephas, which means rock. In Greek and Latin that name became Peter, and it was a mission more than a nickname.',
   'The Gospels show Peter’s special place: Jesus stays at his house, gets into his boat, names him first among the Twelve, and Peter often speaks for all.',
   'At Caesarea Philippi, Peter confesses that Jesus is the Messiah, and Jesus answers that on this rock he will build his Church and give him the keys of the Kingdom.',
   'After the Resurrection, Peter is the first to see the risen Lord and guides the first community. The Pope links his mission to the Last Supper and the Eucharist: Peter is the one who guards communion.',
   'At the end he asks us to pray for the unity of all Christians, because only together can we be with Christ, who is Lord of all. The successors of Peter, like Saint Cletus, serve that unity.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
