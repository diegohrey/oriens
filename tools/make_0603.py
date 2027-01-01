import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 3 de junio de 2027: San Carlos Lwanga y compañeros, mártires', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-03'}
FR = {'label': 'Papa Francisco · Homilía en el santuario de los mártires de Namugongo, Uganda, 28 de noviembre de 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/homilies/2015/documents/papa-francesco_20151128_uganda-omelia-martiri.html'}
FREN = {'label': 'Pope Francis · Homily at the shrine of the martyrs of Namugongo, Uganda, November 28, 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/homilies/2015/documents/papa-francesco_20151128_uganda-omelia-martiri.html'}

AM = ('Señor Jesús, / hoy un escriba te preguntó: / ¿qué mandamiento es el primero de todos? / Y tú respondiste: / escucha, Israel, / el Señor nuestro Dios es el único Señor. / Amarás al Señor tu Dios con todo tu corazón, / con toda tu alma, / con toda tu mente / y con todas tus fuerzas. / El segundo es este: / amarás a tu prójimo como a ti mismo. / Y al ver que había respondido con sensatez, / le dijiste: / no estás lejos del reino de Dios. // '
      'Señor, / como los mártires de Uganda, / jóvenes que te amaron más que a su vida, / dame un amor entero para ti / y para los que tengo cerca, / y un corazón limpio y valiente. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / dichoso el que teme al Señor / y sigue sus caminos. // '
      'Hoy recordamos a San Carlos Lwanga y a sus compañeros, / veintidós mártires católicos de Uganda. / Muchos eran jóvenes pajes del rey. / Carlos los protegía y les enseñaba la fe, / y todos prefirieron ser fieles a Cristo. / Dieron la vida en Namugongo en mil ochocientos ochenta y seis. // '
      'Esta noche, / antes de dormir, / reza por los jóvenes de África. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today a scribe asked you: which is the first of all the commandments? And you answered: hear, O Israel, the Lord our God is Lord alone. You shall love the Lord your God with all your heart, with all your soul, with all your mind, and with all your strength. The second is this: you shall love your neighbor as yourself. And seeing that he answered with understanding, you said to him: you are not far from the kingdom of God. '
         'Lord, like the martyrs of Uganda, young people who loved you more than their own lives, give me a whole love for you and for those near me, and a clean and brave heart. Amen.')

D = {'date': '2027-06-03', 'slug': 'san-carlos-lwanga-y-companeros', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Carlos Lwanga y compañeros, mártires', 'title': 'Los jóvenes mártires de Uganda', 'am': AM, 'pm': PM,
  'liturgy': 'San Carlos Lwanga y compañeros · Tob 6,10-11; 7,1.9-17; 8,4-9a; Sal 127; Mc 12,28-34',
  'virtue': 'Pureza y fortaleza',
  'gesture': 'Hoy anima en la fe a un joven que conozcas.',
  'life': ['A finales del siglo XIX, los misioneros católicos llegaron al reino de Buganda, en la actual Uganda. Muchos jóvenes de la corte del rey recibieron la fe, entre ellos pajes al servicio del palacio.',
           'El rey Mwanga II empezó a perseguir a los cristianos, porque se negaban a obedecerle en lo que iba contra la ley de Dios. José Mukasa, mayordomo del palacio, fue el primero en dar la vida, en noviembre de 1885. Carlos Lwanga, que quedó a cargo de los pajes, siguió protegiéndolos y enseñándoles la fe, y la noche antes de ser detenidos bautizó a varios de ellos.',
           'El 3 de junio de 1886, en Namugongo, Carlos y muchos de sus compañeros, algunos casi niños, dieron la vida en la hoguera por no renunciar a Cristo. Junto con ellos, también fueron martirizados cristianos anglicanos.',
           'San Pablo VI canonizó a los veintidós mártires católicos en 1964 y, en 1969, fue a Uganda, el primer viaje de un papa a África. Cada 3 de junio, muchísimos peregrinos caminan hasta el santuario de Namugongo.'],
  'facts': ['Muchos eran jóvenes pajes de la corte del rey de Buganda.', 'Dieron la vida en Namugongo el 3 de junio de 1886.', 'Pablo VI los canonizó en 1964.'],
  'book': {'title': 'Homilía en Namugongo', 'author': 'Papa Francisco, 2015', 'quote': 'El don del Espíritu Santo se da para ser compartido.', 'cite': 'Homilía del 28 de noviembre de 2015', 'note': 'El papa Francisco celebró la misa en el santuario de los mártires de Uganda y habló de su testimonio.'},
  'sources': [EV, FR],
  'nameNote': 'Carlos viene del germánico «karl»: hombre libre.'},
 'en': {'name': 'Saint Charles Lwanga and Companions, Martyrs', 'title': 'The young martyrs of Uganda', 'prayer': PR_EN,
  'liturgy': 'Saint Charles Lwanga and Companions · Tb 6:10-11; 7:1bcde, 9-17; 8:4-9a; Ps 128; Mk 12:28-34',
  'virtue': 'Purity and fortitude',
  'gesture': 'Today encourage in faith a young person you know.',
  'life': ['At the end of the nineteenth century, Catholic missionaries arrived in the kingdom of Buganda, in today’s Uganda. Many young people of the king’s court received the faith, among them pages serving in the palace.',
           'King Mwanga II began to persecute the Christians, because they refused to obey him in what went against God’s law. Joseph Mukasa, the palace majordomo, was the first to give his life, in November 1885. Charles Lwanga, left in charge of the pages, kept protecting them and teaching them the faith, and on the night before they were arrested he baptized several of them.',
           'On June 3, 1886, at Namugongo, Charles and many of his companions, some of them almost children, gave their lives at the stake rather than renounce Christ. Anglican Christians were also martyred with them.',
           'Saint Paul VI canonized the twenty-two Catholic martyrs in 1964 and, in 1969, went to Uganda, the first journey of a pope to Africa. Every June 3, a great many pilgrims walk to the shrine of Namugongo.'],
  'facts': ['Many were young pages at the court of the king of Buganda.', 'They gave their lives at Namugongo on June 3, 1886.', 'Paul VI canonized them in 1964.'],
  'book': {'title': 'Homily at Namugongo', 'author': 'Pope Francis, 2015', 'quote': '', 'cite': '', 'note': 'Pope Francis celebrated Mass at the shrine of the Uganda martyrs and spoke of their witness.'},
  'sources': [FREN],
  'nameNote': 'Charles comes from the Germanic “karl”: free man.'},
 'short': {
  'it': ('San Carlo Lwanga e compagni, martiri', 'I giovani martiri dell’Uganda', 'Oggi incoraggia nella fede un giovane che conosci.', 'Signore, dammi un amore intero. Amen.', 'Canonizzati da Paolo VI nel 1964.', 'Fortezza'),
  'pt': ('São Carlos Lwanga e companheiros, mártires', 'Os jovens mártires do Uganda', 'Hoje anima na fé um jovem que conheces.', 'Senhor, dá-me um amor inteiro. Amém.', 'Canonizados por Paulo VI em 1964.', 'Fortaleza'),
  'fr': ('Saint Charles Lwanga et ses compagnons, martyrs', 'Les jeunes martyrs de l’Ouganda', 'Aujourd’hui, encourage dans la foi un jeune que tu connais.', 'Seigneur, donne-moi un amour entier. Amen.', 'Canonisés par Paul VI en 1964.', 'Force'),
  'de': ('Heiliger Karl Lwanga und Gefährten, Märtyrer', 'Die jungen Märtyrer Ugandas', 'Ermutige heute einen jungen Menschen im Glauben.', 'Herr, schenke mir eine ganze Liebe. Amen.', 'Von Paul VI. 1964 heiliggesprochen.', 'Tapferkeit'),
  'la': ('Sanctus Carolus Lwanga et socii, martyres', 'Iuvenes martyres Ugandae', 'Hodie iuvenem in fide hortare.', 'Domine, da mihi amorem integrum. Amen.', 'A Paulo VI canonizati.', 'Fortitudo')},
 'bookShort': ('Homilia Namugongi', 'Franciscus'),
 'names': {'la': 'Carolus', 'es': 'Carlos', 'it': 'Carlo', 'pt': 'Carlos', 'fr': 'Charles', 'en': 'Charles', 'de': 'Karl', 'pl': 'Karol', 'tl': 'Carlos', 'sw': 'Karoli'},
 'feast': k('3 de junio', 'June 3', '3 giugno', '3 de junho', '3 juin', '3. Juni', 'III Nonas Iunias'),
 'places': [
  {'lat': 0.3951, 'lon': 32.6461, 'year': '1886', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Namugongo, Uganda', 'Lugar de su martirio y gran santuario.'), ('en', 'Namugongo, Uganda', 'Place of their martyrdom and great shrine.'), ('it', 'Namugongo, Uganda', 'Luogo del martirio.'), ('pt', 'Namugongo, Uganda', 'Lugar do martírio.'), ('fr', 'Namugongo, Ouganda', 'Lieu du martyre.'), ('de', 'Namugongo, Uganda', 'Ort des Martyriums.'), ('la', 'Namugongo', 'Martyrium.')]}},
  {'lat': 0.3476, 'lon': 32.5825, 'year': '1885', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Kampala, antiguo palacio de Buganda', 'Donde servían los pajes.'), ('en', 'Kampala, former palace of Buganda', 'Where the pages served.'), ('it', 'Kampala', 'La corte dei paggi.'), ('pt', 'Kampala', 'A corte dos pajens.'), ('fr', 'Kampala', 'La cour des pages.'), ('de', 'Kampala', 'Der Königshof.'), ('la', 'Kampala', 'Aula regia.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los mártires de Uganda', 'lead': 'El «Gloria» de la «Missa Luba», la misa cantada con ritmos africanos, grabada en el Congo en 1965; «Greater love hath no man», de John Ireland, «nadie tiene amor más grande que el que da la vida por sus amigos», y «Veni Sancte Spiritus», por el Espíritu del que habló Francisco en Namugongo.'},
                'en': {'title': 'Music for the martyrs of Uganda', 'lead': 'The “Gloria” of the “Missa Luba,” the Mass sung to African rhythms, recorded in the Congo in 1965; John Ireland’s “Greater love hath no man,” “no one has greater love than to lay down one’s life for one’s friends”; and “Veni Sancte Spiritus,” for the Spirit of whom Francis spoke at Namugongo.'}},
 'hymns': [
  {'title': 'Missa Luba · Gloria', 'lang': 'la', 'sub': k('Misa congoleña', 'Congolese Mass', 'Messa congolese', 'Missa congolesa', 'Messe congolaise', 'Kongolesische Messe', 'Missa Congolensis'),
   'note': k('El Gloria cantado con ritmos y voces de África: la alegría de la fe de un continente joven.', 'The Gloria sung with the rhythms and voices of Africa: the joy of the faith of a young continent.', '', '', '', '', ''),
   'listen': [listen('Coro congoleño, grabación de 1965', 'choir', 'https://www.youtube.com/watch?v=G4jeTWheAxA')]},
  {'title': 'Greater love hath no man · Ireland', 'lang': 'en', 'sub': k('Motete inglés', 'English motet', 'Mottetto inglese', 'Moteto inglês', 'Motet anglais', 'Englische Motette', 'Motettum Anglicum'),
   'note': k('«Nadie tiene amor más grande que el que da la vida por sus amigos»: el amor de los pajes de Uganda.', '“Greater love hath no man than this, that a man lay down his life for his friends”: the love of the pages of Uganda.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Guildford, Barry Rose', 'choir', 'https://www.youtube.com/watch?v=hFbwNLkCsb8')]},
  {'title': 'Veni Sancte Spiritus', 'lang': 'la', 'sub': k('Secuencia de Pentecostés', 'Pentecost sequence', 'Sequenza di Pentecoste', 'Sequência de Pentecostes', 'Séquence de Pentecôte', 'Pfingstsequenz', 'Sequentia'),
   'note': k('«Ven, Espíritu Santo»: el Espíritu que, dijo Francisco, se nos da para ser compartido.', '“Come, Holy Spirit”: the Spirit who, Francis said, is given to be shared.', '', '', '', '', ''),
   'listen': [listen('Introibo', 'chant', 'https://www.youtube.com/watch?v=5V1q8-Cc3Eo')]}],
 'playlistLabel': k('Mártires de Uganda: escucha las tres piezas seguidas', 'Martyrs of Uganda: play all three pieces', 'Martiri dell’Uganda: ascolta tutti i brani', 'Mártires do Uganda: ouve todas as peças', 'Martyrs de l’Ouganda : écoute les trois pièces', 'Märtyrer Ugandas: alle Stücke anhören', 'Martyres Ugandae: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Homilía en Namugongo', 'paras': [
   'El 28 de noviembre de 2015, durante su viaje a Kenia, Uganda y la República Centroafricana, el papa Francisco celebró la misa en el santuario de los mártires de Namugongo.',
   'El tema central es el Espíritu Santo, que nos da fuerza para ser testigos de Jesús, como dice el libro de los Hechos: recibiréis la fuerza del Espíritu y seréis mis testigos.',
   'Recuerda a los mártires católicos y también a los anglicanos, y llama a su testimonio común un ecumenismo de la sangre.',
   'Explica que recibimos el Espíritu en el bautismo y la confirmación, y que debemos renovar ese don cada día. El don del Espíritu Santo, dice, se da para ser compartido.',
   'Pone como ejemplo a San José Mukasa y a San Carlos Lwanga, que transmitieron la fe a los jóvenes que tenían a su cargo, aun en tiempos muy peligrosos.',
   'Dice que el testimonio empieza en la familia y se extiende al cuidado de los ancianos, los pobres, las viudas y los huérfanos, y que la herencia de los mártires no es para un museo, sino para vivirla hoy.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Homily at Namugongo', 'paras': [
   'On November 28, 2015, during his journey to Kenya, Uganda and the Central African Republic, Pope Francis celebrated Mass at the shrine of the martyrs of Namugongo.',
   'The central theme is the Holy Spirit, who gives us strength to be witnesses of Jesus, as the book of Acts says: you will receive power when the Holy Spirit comes upon you, and you will be my witnesses.',
   'He remembers the Catholic martyrs and also the Anglican ones, and calls their common witness an ecumenism of blood.',
   'He explains that we receive the Spirit in baptism and confirmation, and that we must renew that gift every day. The gift of the Holy Spirit, he says, is given to be shared.',
   'He gives as examples Saint Joseph Mukasa and Saint Charles Lwanga, who passed on the faith to the young people in their care, even in very dangerous times.',
   'He says witness begins in the family and extends to caring for the elderly, the poor, widows and orphans, and that the martyrs’ legacy is not for a museum, but to be lived today.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
