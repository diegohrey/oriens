import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 25 de marzo de 2027: Jueves Santo, misa de la Cena del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-25'}
DD = {'label': 'Papa Francisco · Desiderio desideravi, sobre la formación litúrgica, 29 de junio de 2022 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/apost_letters/documents/20220629-lettera-ap-desiderio-desideravi.html'}
DDEN = {'label': 'Pope Francis · Desiderio desideravi, on liturgical formation, June 29, 2022 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/apost_letters/documents/20220629-lettera-ap-desiderio-desideravi.html'}

AM = ('Señor Jesús, / hoy es Jueves Santo. / Sabías que había llegado tu hora / de pasar de este mundo al Padre, / y habiendo amado a los tuyos, / los amaste hasta el extremo. // '
      'Te levantaste de la mesa, / te quitaste el manto, / tomaste una toalla / y lavaste los pies de tus discípulos. / Después les dijiste: / os he dado ejemplo, / para que hagáis vosotros lo mismo. // '
      'Esa noche tomaste el pan y el vino / y nos dejaste tu cuerpo y tu sangre: / haced esto en memoria mía. // '
      'Señor, / gracias por la Eucaristía y por el sacerdocio. / Enséñanos a servir / como tú, / de rodillas, / con una toalla en las manos / y el corazón abierto. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche Jesús va al huerto de los Olivos / y pide a sus amigos: / quedaos aquí y velad conmigo. // '
      'Si puedes, / visita esta noche un monumento, / donde se guarda la Eucaristía, / y acompáñalo un rato en silencio. / Si no puedes salir, / acompáñalo desde tu casa, / con una vela encendida / y una oración sencilla. // '
      '¿Cómo pagaré al Señor todo el bien que me ha dado? // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today is Holy Thursday. You knew that your hour had come to pass from this world to the Father, and having loved your own, you loved them to the end. You rose from the table, took off your outer garment, took a towel and washed your disciples’ feet. Then you told them: I have given you an example, so that you also should do as I have done. '
         'That night you took bread and wine and left us your body and blood: do this in memory of me. Lord, thank you for the Eucharist and for the priesthood. Teach us to serve as you did, on our knees, with a towel in our hands and an open heart. Amen.')

D = {'date': '2027-03-25', 'slug': 'jueves-santo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Jueves Santo', 'title': 'La Cena del Señor', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves Santo · Misa vespertina de la Cena del Señor · Ex 12,1-8.11-14; Sal 116; 1 Cor 11,23-26; Jn 13,1-15 · La solemnidad de la Anunciación se traslada este año al lunes 5 de abril',
  'virtue': 'Servir con amor',
  'gesture': 'Hoy haz un servicio humilde a alguien de tu casa, sin que te lo pidan.',
  'life': ['Con la misa vespertina de la Cena del Señor termina la Cuaresma y empieza el Triduo pascual, los tres días más santos del año. Por la mañana, en muchas catedrales, el obispo celebra con sus sacerdotes la misa crismal, en la que se bendicen los óleos y los sacerdotes renuevan sus promesas.',
           'La primera lectura cuenta la cena de la Pascua judía: un cordero sin defecto, la sangre en las puertas, la comida a toda prisa, con la cintura ceñida y el bastón en la mano. San Pablo, en la segunda lectura, transmite lo que recibió: que el Señor, la noche en que iba a ser entregado, tomó pan, dio gracias, lo partió y dijo: esto es mi cuerpo.',
           'El evangelio de Juan no cuenta la institución de la Eucaristía, sino el lavatorio de los pies. Jesús, sabiendo que había llegado su hora, se levantó de la mesa, se ciñó una toalla y lavó los pies de sus discípulos. Pedro no quería, y Jesús le dijo: si no te lavo, no tienes parte conmigo. Después de la homilía, el sacerdote repite ese gesto.',
           'Al final de la misa, la Eucaristía se lleva en procesión a un lugar preparado, que en muchos países se llama monumento, y los fieles la acompañan en adoración. Los altares quedan desnudos y las campanas callan hasta la Vigilia pascual. Este año la solemnidad de la Anunciación, que cae hoy, se celebrará el lunes 5 de abril.'],
  'facts': ['Hoy empieza el Triduo pascual.', 'Jesús lavó los pies de sus discípulos.', 'Las campanas callan hasta la Vigilia pascual.'],
  'book': {'title': 'Desiderio desideravi', 'author': 'Papa Francisco, 2022', 'quote': 'La Liturgia no dice «yo» sino «nosotros»…', 'cite': 'Desiderio desideravi', 'note': 'La carta del papa Francisco sobre la belleza de la liturgia, que empieza con las palabras de Jesús en la última cena.'},
  'sources': [EV, DD],
  'nameNote': '«Eucaristía» viene del griego eucharistía, «acción de gracias», porque Jesús dio gracias antes de partir el pan.'},
 'en': {'name': 'Holy Thursday', 'title': 'The Lord’s Supper', 'prayer': PR_EN,
  'liturgy': 'Holy Thursday · Evening Mass of the Lord’s Supper · Ex 12:1-8, 11-14; Ps 116; 1 Cor 11:23-26; Jn 13:1-15 · The solemnity of the Annunciation is transferred this year to Monday, April 5',
  'virtue': 'Serving with love',
  'gesture': 'Today do a humble service for someone at home, without being asked.',
  'life': ['With the evening Mass of the Lord’s Supper, Lent ends and the Easter Triduum begins, the three holiest days of the year. In the morning, in many cathedrals, the bishop celebrates the Chrism Mass with his priests, in which the holy oils are blessed and priests renew their promises.',
           'The first reading tells of the Jewish Passover meal: an unblemished lamb, the blood on the doorposts, the meal eaten in haste, with loins girt and staff in hand. Saint Paul, in the second reading, hands on what he received: that the Lord, on the night he was handed over, took bread, gave thanks, broke it and said: this is my body.',
           'John’s Gospel does not tell of the institution of the Eucharist but of the washing of the feet. Jesus, knowing that his hour had come, rose from the table, tied a towel around himself and washed his disciples’ feet. Peter refused, and Jesus told him: unless I wash you, you have no share with me. After the homily, the priest repeats that gesture.',
           'At the end of Mass, the Eucharist is carried in procession to a place of repose, and the faithful keep watch in adoration. The altars are stripped and the bells fall silent until the Easter Vigil. This year the solemnity of the Annunciation, which falls today, will be celebrated on Monday, April 5.'],
  'facts': ['Today the Easter Triduum begins.', 'Jesus washed his disciples’ feet.', 'The bells fall silent until the Easter Vigil.'],
  'book': {'title': 'Desiderio desideravi', 'author': 'Pope Francis, 2022', 'quote': '', 'cite': '', 'note': 'Pope Francis’s letter on the beauty of the liturgy, which opens with Jesus’ words at the Last Supper.'},
  'sources': [DDEN],
  'nameNote': '“Eucharist” comes from the Greek eucharistia, “thanksgiving,” because Jesus gave thanks before breaking the bread.'},
 'short': {
  'it': ('Giovedì Santo', 'La Cena del Signore', 'Oggi fai un servizio umile a qualcuno di casa, senza che te lo chiedano.', 'Signore, insegnaci a servire come te. Amen.', 'Gesù lava i piedi ai discepoli.', 'Servire con amore'),
  'pt': ('Quinta-feira Santa', 'A Ceia do Senhor', 'Hoje faz um serviço humilde a alguém de casa, sem que te peçam.', 'Senhor, ensina-nos a servir como tu. Amém.', 'Jesus lava os pés dos discípulos.', 'Servir com amor'),
  'fr': ('Jeudi saint', 'La Cène du Seigneur', 'Aujourd’hui, rends un service humble à quelqu’un de la maison, sans qu’on te le demande.', 'Seigneur, apprends-nous à servir comme toi. Amen.', 'Jésus lave les pieds de ses disciples.', 'Servir avec amour'),
  'de': ('Gründonnerstag', 'Das Abendmahl des Herrn', 'Erweise heute jemandem zu Hause einen kleinen Dienst, ungefragt.', 'Herr, lehre uns dienen wie du. Amen.', 'Jesus wäscht den Jüngern die Füße.', 'Mit Liebe dienen'),
  'la': ('Feria V in Cena Domini', 'Cena Domini', 'Hodie humile servitium praesta.', 'Domine, doce nos servire sicut tu. Amen.', 'Iesus pedes discipulorum lavat.', 'Servire cum amore')},
 'bookShort': ('Desiderio desideravi', 'Franciscus'),
 'namesTitle': {'es': 'Qué significa «Eucaristía»', 'la': 'Quid significet «Eucharistia»', 'en': 'What “Eucharist” means', 'it': 'Che cosa significa «Eucaristia»', 'pt': 'O que significa «Eucaristia»', 'fr': 'Ce que signifie « Eucharistie »', 'de': 'Was „Eucharistie“ bedeutet', 'pl': 'Co znaczy „Eucharystia”', 'tl': 'Ano ang kahulugan ng «Eukaristiya»', 'sw': 'Maana ya «Ekaristi»'},
 'names': {'la': 'Eucharistia', 'es': 'Eucaristía', 'it': 'Eucaristia', 'pt': 'Eucaristia', 'fr': 'Eucharistie', 'en': 'Eucharist', 'de': 'Eucharistie', 'pl': 'Eucharystia', 'tl': 'Eukaristiya', 'sw': 'Ekaristi'},
 'feast': k('Jueves Santo, 25 de marzo de 2027', 'Holy Thursday, March 25, 2027', 'Giovedì Santo, 25 marzo 2027', 'Quinta-feira Santa, 25 de março de 2027', 'Jeudi saint, 25 mars 2027', 'Gründonnerstag, 25. März 2027', 'Feria V in Cena Domini'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2290, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Cenáculo', 'La sala de la última cena.'), ('en', 'Jerusalem, the Upper Room', 'The room of the Last Supper.'), ('it', 'Gerusalemme, Cenacolo', 'L’ultima cena.'), ('pt', 'Jerusalém, Cenáculo', 'A última ceia.'), ('fr', 'Jérusalem, Cénacle', 'La Cène.'), ('de', 'Jerusalem, Abendmahlssaal', 'Das Abendmahl.'), ('la', 'Hierosolyma, Cenaculum', 'Cena Domini.')]}},
  {'lat': 31.7794, 'lon': 35.2397, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Getsemaní', 'El huerto donde Jesús oró esa noche.'), ('en', 'Gethsemane', 'The garden where Jesus prayed that night.'), ('it', 'Getsemani', 'La preghiera nell’orto.'), ('pt', 'Getsêmani', 'A oração no horto.'), ('fr', 'Gethsémani', 'La prière au jardin.'), ('de', 'Getsemani', 'Das Gebet im Garten.'), ('la', 'Gethsemani', 'Oratio in horto.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Jueves Santo', 'lead': '«Ubi caritas», el canto del lavatorio de los pies, en la música de Maurice Duruflé; el «Pange lingua» de Santo Tomás de Aquino, que acompaña la procesión con la Eucaristía al final de la misa, y el «Ave verum corpus» de Mozart.'},
                'en': {'title': 'Music for Holy Thursday', 'lead': '“Ubi caritas,” the chant of the washing of the feet, set by Maurice Duruflé; Saint Thomas Aquinas’s “Pange lingua,” which accompanies the procession with the Eucharist at the end of Mass; and Mozart’s “Ave verum corpus.”'}},
 'hymns': [
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Canto del lavatorio de los pies', 'Chant for the washing of the feet', 'Canto della lavanda dei piedi', 'Canto do lava-pés', 'Chant du lavement des pieds', 'Gesang zur Fußwaschung', 'Ad mandatum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: el canto que acompaña el gesto de Jesús.', '“Where charity and love are, God is there”: the chant that accompanies Jesus’ gesture.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]},
  {'title': 'Pange lingua', 'lang': 'la', 'sub': k('Himno eucarístico de Santo Tomás de Aquino', 'Eucharistic hymn of Saint Thomas Aquinas', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus eucharisticus'),
   'note': k('«Canta, lengua, el misterio del cuerpo glorioso»: el himno de la procesión al monumento.', '“Sing, my tongue, the Saviour’s glory”: the hymn of the procession to the altar of repose.', '', '', '', '', ''),
   'listen': [listen('Voces para la Paz', 'chant', 'https://www.youtube.com/watch?v=7AFr720M4dU')]},
  {'title': 'Ave verum corpus · Mozart', 'lang': 'la', 'sub': k('Motete eucarístico, KV 618', 'Eucharistic motet, K. 618', 'Mottetto eucaristico', 'Moteto eucarístico', 'Motet eucharistique', 'Eucharistische Motette', 'Motetum'),
   'note': k('«Salve, verdadero cuerpo, nacido de María Virgen»: una adoración breve y luminosa.', '“Hail, true body, born of the Virgin Mary”: a brief and luminous act of adoration.', '', '', '', '', ''),
   'listen': [listen('Niños Cantores de Viena', 'choir', 'https://www.youtube.com/watch?v=spZ9FufCQT0')]}],
 'playlistLabel': k('Jueves Santo: escucha las tres piezas seguidas', 'Holy Thursday: play all three pieces', 'Giovedì Santo: ascolta tutti i brani', 'Quinta-feira Santa: ouve todas as peças', 'Jeudi saint : écoute les trois pièces', 'Gründonnerstag: alle Stücke anhören', 'Cena Domini: omnia audi'),
 'bookDeep': {'links': [DD | {'lang': 'es'}, DDEN | {'lang': 'en'}],
  'es': {'title': 'Desiderio desideravi', 'paras': [
   'El 29 de junio de 2022, solemnidad de San Pedro y San Pablo, el papa Francisco firmó la carta apostólica Desiderio desideravi, sobre la formación litúrgica del pueblo de Dios. Va dirigida a obispos, sacerdotes, diáconos, consagrados y a todos los fieles laicos.',
   'Su título son las palabras de Jesús en la última cena, según el evangelio de Lucas: «Desiderio desideravi hoc Pascha manducare vobiscum, antequam patiar», he deseado ardientemente comer esta Pascua con vosotros antes de padecer.',
   'Francisco explica que la liturgia es el «hoy» de la historia de la salvación y el lugar del encuentro con Cristo: lo que Jesús hizo en la cena no queda en el pasado, sino que llega a nosotros cada vez que celebramos.',
   'Habla de la Iglesia como sacramento del Cuerpo de Cristo, y recuerda que la Liturgia no dice «yo» sino «nosotros»: nadie celebra solo, siempre lo hacemos como pueblo.',
   'Pide redescubrir cada día la belleza de la celebración y no perder el asombro ante el misterio pascual. Dice también que la liturgia es, por su propia naturaleza, el antídoto más eficaz contra los venenos que describe: una fe reducida a ideas y una vida cristiana que confía solo en el propio esfuerzo.',
   'La última parte trata de la formación litúrgica y del «ars celebrandi», el arte de celebrar bien: el silencio, los gestos, la palabra, la belleza sencilla.',
   'La carta está gratis en la página del Vaticano. Leer sus primeros números esta noche, antes o después de la misa de la Cena del Señor, es una buena manera de entrar en el Triduo.']},
  'en': {'title': 'Desiderio desideravi', 'paras': [
   'On June 29, 2022, the solemnity of Saints Peter and Paul, Pope Francis signed the apostolic letter Desiderio desideravi, on the liturgical formation of the people of God. It is addressed to bishops, priests, deacons, consecrated persons and all the lay faithful.',
   'Its title is Jesus’ words at the Last Supper, according to Luke’s Gospel: “Desiderio desideravi hoc Pascha manducare vobiscum, antequam patiar,” I have earnestly desired to eat this Passover with you before I suffer.',
   'Francis explains that the liturgy is the “today” of the history of salvation and the place of encounter with Christ: what Jesus did at the supper does not remain in the past but reaches us each time we celebrate.',
   'He speaks of the Church as sacrament of the Body of Christ, and recalls that the liturgy does not say “I” but “we”: no one celebrates alone; we always do so as a people.',
   'He asks us to rediscover each day the beauty of the celebration and not to lose our astonishment before the paschal mystery. He also says that the liturgy is, by its very nature, the most effective antidote to the poisons it describes: a faith reduced to ideas and a Christian life that trusts only in its own effort.',
   'The last part deals with liturgical formation and the “ars celebrandi,” the art of celebrating well: silence, gestures, the word, simple beauty.',
   'The letter is free on the Vatican website. Reading its first numbers tonight, before or after the Mass of the Lord’s Supper, is a good way to enter the Triduum.']}}}

if __name__ == '__main__':
    build(D)
