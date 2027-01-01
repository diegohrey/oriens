import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 16 de mayo de 2027: Domingo de Pentecostés', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-16'}
VN = {'label': 'Vatican News · Santos del 16 de mayo: San Alejandro, obispo de Jerusalén', 'url': 'https://www.vaticannews.va/es/santos/05/16.html'}
DV = {'label': 'Juan Pablo II · Dominum et vivificantem, carta encíclica sobre el Espíritu Santo, 1986 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_18051986_dominum-et-vivificantem.html'}
DVEN = {'label': 'John Paul II · Dominum et vivificantem, encyclical on the Holy Spirit, 1986 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_18051986_dominum-et-vivificantem.html'}

AM = ('Señor Jesús, / hoy, al llegar el día de Pentecostés, / estaban todos reunidos en el mismo lugar. / De repente vino del cielo un ruido / como de un viento recio, / y vieron aparecer unas lenguas como de fuego, / que se posaron sobre cada uno de ellos. / Se llenaron todos del Espíritu Santo / y empezaron a hablar en otras lenguas. // '
      'Y tú, resucitado, / te pusiste en medio de tus discípulos y les dijiste: / paz a vosotros. / Como el Padre me ha enviado, / así también os envío yo. / Y exhalaste tu aliento sobre ellos: / recibid el Espíritu Santo. // '
      'Ven, Espíritu Santo, / llena mi corazón / y enciende en mí el fuego de tu amor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / envía tu Espíritu, Señor, / y repuebla la faz de la tierra. // '
      'Hoy celebramos Pentecostés: / el Espíritu Santo bajó sobre María y los apóstoles, / y nació la Iglesia. / Con este día termina el tiempo de Pascua. / Recordamos también a San Alejandro, / obispo de Jerusalén, / que dio la vida por Cristo. // '
      'Esta noche, / antes de dormir, / dile despacio: / ven, Espíritu Santo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today, when the day of Pentecost came, they were all in one place together. And suddenly there came from the sky a noise like a strong driving wind, and there appeared to them tongues as of fire, which came to rest on each one of them. And they were all filled with the Holy Spirit and began to speak in different tongues. '
         'And you, risen, stood in the midst of your disciples and said to them: peace be with you. As the Father has sent me, so I send you. And you breathed on them: receive the Holy Spirit. Come, Holy Spirit, fill my heart and kindle in me the fire of your love. Amen.')

D = {'date': '2027-05-16', 'slug': 'pentecostes', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Domingo de Pentecostés', 'title': 'Ven, Espíritu Santo', 'am': AM, 'pm': PM,
  'liturgy': 'Domingo de Pentecostés · Hch 2,1-11; Sal 103; 1 Cor 12,3-7.12-13; Jn 20,19-23',
  'virtue': 'Docilidad al Espíritu',
  'gesture': 'Hoy reza despacio la secuencia «Ven, Espíritu Santo».',
  'life': ['Cincuenta días después de la Pascua, la Iglesia celebra Pentecostés. Con esta fiesta termina el tiempo pascual. Pentecostés era también una fiesta judía, la de las siete semanas, en la que se daba gracias por la cosecha y se recordaba la entrega de la Ley en el Sinaí.',
           'Los Hechos de los Apóstoles cuentan que, estando todos reunidos, vino un ruido como de viento recio, aparecieron lenguas como de fuego y se llenaron del Espíritu Santo. Gente de muchos pueblos, que estaba en Jerusalén, los oía hablar cada uno en su propia lengua.',
           'En el Evangelio, Jesús resucitado sopla sobre sus discípulos y les da el Espíritu para perdonar los pecados. San Pablo explica que hay diversidad de dones, pero un mismo Espíritu, y que todos formamos un solo cuerpo.',
           'Pentecostés es el cumpleaños de la Iglesia: el Espíritu la hace nacer y la envía al mundo. Este año, el 16 de mayo se recuerda también a San Alejandro, obispo de Jerusalén en el siglo III, que fundó allí una biblioteca y una escuela.'],
  'facts': ['Pentecostés se celebra cincuenta días después de la Pascua.', 'Gente de muchos pueblos oyó a los apóstoles en su propia lengua.', 'San Alejandro fundó una biblioteca y una escuela en Jerusalén.'],
  'book': {'title': 'Dominum et vivificantem', 'author': 'Juan Pablo II, 1986', 'quote': 'De este modo el Concilio Vaticano II habla del nacimiento de la Iglesia el día de Pentecostés.', 'cite': 'Dominum et vivificantem, 25', 'note': 'La encíclica de San Juan Pablo II sobre el Espíritu Santo en la vida de la Iglesia y del mundo.'},
  'sources': [EV, VN, DV],
  'nameNote': 'Pentecostés viene del griego «pentekosté»: el día quincuagésimo.'},
 'en': {'name': 'Pentecost Sunday', 'title': 'Come, Holy Spirit', 'prayer': PR_EN,
  'liturgy': 'Pentecost Sunday · Acts 2:1-11; Ps 104; 1 Cor 12:3-7, 12-13; Jn 20:19-23',
  'virtue': 'Docility to the Spirit',
  'gesture': 'Today pray the sequence “Come, Holy Spirit” slowly.',
  'life': ['Fifty days after Easter the Church celebrates Pentecost. With this feast the Easter season ends. Pentecost was also a Jewish feast, the feast of Weeks, giving thanks for the harvest and recalling the gift of the Law at Sinai.',
           'The Acts of the Apostles tell that, as they were all gathered, there came a noise like a strong wind, tongues as of fire appeared and they were filled with the Holy Spirit. People of many nations who were in Jerusalem heard them, each in their own language.',
           'In the Gospel, the risen Jesus breathes on his disciples and gives them the Spirit to forgive sins. Saint Paul explains that there are different gifts but the same Spirit, and that we all form one body.',
           'Pentecost is the Church’s birthday: the Spirit brings her to birth and sends her into the world. This year May 16 also remembers Saint Alexander, bishop of Jerusalem in the third century, who founded a library and a school there.'],
  'facts': ['Pentecost is celebrated fifty days after Easter.', 'People of many nations heard the apostles in their own language.', 'Saint Alexander founded a library and a school in Jerusalem.'],
  'book': {'title': 'Dominum et vivificantem', 'author': 'John Paul II, 1986', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s encyclical on the Holy Spirit in the life of the Church and the world.'},
  'sources': [DVEN],
  'nameNote': 'Pentecost comes from the Greek “pentekoste”: the fiftieth day.'},
 'short': {
  'it': ('Domenica di Pentecoste', 'Vieni, Spirito Santo', 'Oggi prega lentamente «Vieni, Santo Spirito».', 'Vieni, Spirito Santo, accendi il fuoco del tuo amore. Amen.', 'Cinquanta giorni dopo la Pasqua.', 'Docilità allo Spirito'),
  'pt': ('Domingo de Pentecostes', 'Vem, Espírito Santo', 'Hoje reza devagar «Vem, Espírito Santo».', 'Vem, Espírito Santo, acende o fogo do teu amor. Amém.', 'Cinquenta dias depois da Páscoa.', 'Docilidade ao Espírito'),
  'fr': ('Dimanche de Pentecôte', 'Viens, Esprit Saint', 'Aujourd’hui, prie lentement « Viens, Esprit Saint ».', 'Viens, Esprit Saint, allume le feu de ton amour. Amen.', 'Cinquante jours après Pâques.', 'Docilité à l’Esprit'),
  'de': ('Pfingstsonntag', 'Komm, Heiliger Geist', 'Bete heute langsam „Komm herab, o Heil’ger Geist“.', 'Komm, Heiliger Geist, entzünde das Feuer deiner Liebe. Amen.', 'Fünfzig Tage nach Ostern.', 'Offenheit für den Geist'),
  'la': ('Dominica Pentecostes', 'Veni, Sancte Spiritus', 'Hodie lente ora «Veni, Sancte Spiritus».', 'Veni, Sancte Spiritus, accende ignem amoris tui. Amen.', 'Quinquaginta dies post Pascha.', 'Docilitas Spiritui')},
 'bookShort': ('Dominum et vivificantem', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «Pentecostés»', 'la': 'Quid significet «Pentecoste»', 'en': 'What “Pentecost” means', 'it': 'Che cosa significa «Pentecoste»', 'pt': 'O que significa «Pentecostes»', 'fr': 'Ce que signifie « Pentecôte »', 'de': 'Was „Pfingsten“ bedeutet', 'pl': 'Co znaczy „Pięćdziesiątnica”', 'tl': 'Ano ang kahulugan ng «Pentekostes»', 'sw': 'Maana ya «Pentekoste»'},
 'names': {'la': 'Pentecoste', 'es': 'Pentecostés', 'it': 'Pentecoste', 'pt': 'Pentecostes', 'fr': 'Pentecôte', 'en': 'Pentecost', 'de': 'Pfingsten', 'pl': 'Pięćdziesiątnica', 'tl': 'Pentekostes', 'sw': 'Pentekoste'},
 'feast': k('Domingo de Pentecostés, 16 de mayo de 2027', 'Pentecost Sunday, May 16, 2027', 'Domenica di Pentecoste, 16 maggio 2027', 'Domingo de Pentecostes, 16 de maio de 2027', 'Dimanche de Pentecôte, 16 mai 2027', 'Pfingstsonntag, 16. Mai 2027', 'Dominica Pentecostes'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2290, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Cenáculo', 'Donde bajó el Espíritu Santo.'), ('en', 'Jerusalem, the Upper Room', 'Where the Holy Spirit came down.'), ('it', 'Gerusalemme, Cenacolo', 'Discesa dello Spirito.'), ('pt', 'Jerusalém, Cenáculo', 'Descida do Espírito.'), ('fr', 'Jérusalem, Cénacle', 'Descente de l’Esprit.'), ('de', 'Jerusalem, Abendmahlssaal', 'Herabkunft des Geistes.'), ('la', 'Hierusalem, Cenaculum', 'Descensus Spiritus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Pentecostés', 'lead': '«Spiritus Domini replevit orbem terrarum», el canto de entrada de hoy: «el Espíritu del Señor llenó la tierra»; «Veni Sancte Spiritus», la secuencia de la misa de Pentecostés, y «Loquebantur variis linguis», de Thomas Tallis: «hablaban en diversas lenguas».'},
                'en': {'title': 'Music of Pentecost', 'lead': '“Spiritus Domini replevit orbem terrarum,” today’s entrance chant: “the Spirit of the Lord has filled the whole world”; “Veni Sancte Spiritus,” the sequence of the Pentecost Mass; and Thomas Tallis’s “Loquebantur variis linguis”: “they spoke in various tongues.”'}},
 'hymns': [
  {'title': 'Spiritus Domini', 'lang': 'la', 'sub': k('Introito de Pentecostés', 'Introit of Pentecost', 'Introito di Pentecoste', 'Intróito de Pentecostes', 'Introït de la Pentecôte', 'Introitus von Pfingsten', 'Introitus'),
   'note': k('«El Espíritu del Señor llenó la tierra, aleluya»: así empieza la misa de hoy.', '“The Spirit of the Lord has filled the whole world, alleluia”: so today’s Mass begins.', '', '', '', '', ''),
   'listen': [listen('Monjes de Santo Domingo de Silos', 'chant', 'https://www.youtube.com/watch?v=P8jDMGDA86g')]},
  {'title': 'Veni Sancte Spiritus', 'lang': 'la', 'sub': k('Secuencia de Pentecostés', 'Pentecost sequence', 'Sequenza di Pentecoste', 'Sequência de Pentecostes', 'Séquence de Pentecôte', 'Pfingstsequenz', 'Sequentia'),
   'note': k('«Ven, Espíritu Santo, y envía desde el cielo un rayo de tu luz»: la secuencia que se canta hoy antes del Evangelio.', '“Come, Holy Spirit, send from heaven a ray of your light”: the sequence sung today before the Gospel.', '', '', '', '', ''),
   'listen': [listen('Introibo', 'chant', 'https://www.youtube.com/watch?v=5V1q8-Cc3Eo')]},
  {'title': 'Loquebantur variis linguis · Tallis', 'lang': 'la', 'sub': k('Responsorio de Pentecostés', 'Pentecost responsory', 'Responsorio di Pentecoste', 'Responsório de Pentecostes', 'Répons de Pentecôte', 'Pfingstresponsorium', 'Responsorium'),
   'note': k('«Los apóstoles hablaban en diversas lenguas las maravillas de Dios»: la primera lectura de hoy.', '“The apostles spoke in various tongues of the wonders of God”: today’s first reading.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=nXvw43uakXw')]}],
 'playlistLabel': k('Pentecostés: escucha las tres piezas seguidas', 'Pentecost: play all three pieces', 'Pentecoste: ascolta tutti i brani', 'Pentecostes: ouve todas as peças', 'Pentecôte : écoute les trois pièces', 'Pfingsten: alle Stücke anhören', 'Pentecoste: omnia audi'),
 'bookDeep': {'links': [DV | {'lang': 'es'}, DVEN | {'lang': 'en'}],
  'es': {'title': 'Dominum et vivificantem', 'paras': [
   'Dominum et vivificantem, «Señor y dador de vida», es la encíclica de San Juan Pablo II sobre el Espíritu Santo, firmada el 18 de mayo de 1986, en la solemnidad de Pentecostés. Su título viene del Credo.',
   'La primera parte presenta al Espíritu que Jesús promete en la Última Cena: el Paráclito, el Espíritu de la verdad, que procede del Padre y del Hijo y es el Amor en persona dentro de Dios.',
   'El Papa explica que la Iglesia nació el día de Pentecostés: el Espíritu bajó sobre los apóstoles reunidos con María, y desde entonces santifica a la Iglesia sin cesar.',
   'La segunda parte comenta las palabras de Jesús: el Espíritu convencerá al mundo en lo referente al pecado, a la justicia y al juicio. El Espíritu no acusa para condenar, sino para llevarnos a la conversión y al perdón.',
   'Recuerda que Jesús resucitado sopló sobre los apóstoles y les dijo: recibid el Espíritu Santo; a quienes perdonéis los pecados, les quedan perdonados. El perdón es don del Espíritu.',
   'La última parte mira al año dos mil y a la Iglesia que camina en la historia, sostenida por el Espíritu, que da vida a los corazones y renueva la faz de la tierra.',
   'El texto está gratis en la página del Vaticano. La primera parte se lee en una hora.']},
  'en': {'title': 'Dominum et vivificantem', 'paras': [
   'Dominum et vivificantem, “the Lord and giver of life,” is Saint John Paul II’s encyclical on the Holy Spirit, signed on May 18, 1986, the solemnity of Pentecost. Its title comes from the Creed.',
   'The first part presents the Spirit whom Jesus promises at the Last Supper: the Paraclete, the Spirit of truth, who proceeds from the Father and the Son and is Love in person within God.',
   'The Pope explains that the Church was born on the day of Pentecost: the Spirit came down on the apostles gathered with Mary, and since then unceasingly sanctifies the Church.',
   'The second part comments on Jesus’ words: the Spirit will convince the world concerning sin, righteousness and judgment. The Spirit does not accuse to condemn, but to lead us to conversion and forgiveness.',
   'It recalls that the risen Jesus breathed on the apostles and said: receive the Holy Spirit; whose sins you forgive are forgiven them. Forgiveness is a gift of the Spirit.',
   'The last part looks toward the year two thousand and to the Church journeying through history, sustained by the Spirit, who gives life to hearts and renews the face of the earth.',
   'The text is free on the Vatican website. The first part takes an hour to read.']}}}

if __name__ == '__main__':
    build(D)
