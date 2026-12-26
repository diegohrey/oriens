import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 2 de abril de 2027: viernes de la octava de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-02'}
BX = {'label': 'Benedicto XVI · Audiencia general del 24 de mayo de 2006: Pedro, el apóstol (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20060524.html'}
BXEN = {'label': 'Benedict XVI · General Audience, May 24, 2006: Peter, the Apostle (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20060524.html'}

AM = ('Señor Jesús resucitado, / Pedro dijo a los otros: / me voy a pescar. / Y salieron con él, / pero aquella noche no pescaron nada. // '
      'Al amanecer, / tú estabas en la orilla, / aunque ellos no sabían que eras tú. / Les dijiste: / echad la red a la derecha de la barca / y encontraréis. / La echaron, / y ya no podían sacarla por la cantidad de peces. // '
      'Entonces el discípulo amado dijo a Pedro: / es el Señor. / Y Pedro se tiró al agua. / En la orilla había unas brasas, / con pescado y pan, / y tú les dijiste: / venid a almorzar. // '
      'Señor, / cuando trabajamos toda la noche y no sacamos nada, / ponte en la orilla de nuestra vida / y dinos dónde echar la red. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy Pedro dice en Jerusalén: / no hay otro nombre bajo el cielo / por el que podamos salvarnos, / sino el nombre de Jesús. // '
      'Hoy recordamos a San Francisco de Paula, / el ermitaño de Calabria / que fundó la Orden de los Mínimos / y tenía por lema una sola palabra: / caridad. // '
      'Esta noche, / antes de dormir, / repite despacio el nombre de Jesús, / y pon en sus manos el trabajo de mañana. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, Peter said to the others: I am going fishing. And they went out with him, but that night they caught nothing. At daybreak you were standing on the shore, though they did not know it was you. You said to them: cast the net on the right side of the boat and you will find some. They cast it, and could no longer haul it in for the number of fish. '
         'Then the beloved disciple said to Peter: it is the Lord. And Peter jumped into the water. On the shore there was a charcoal fire, with fish and bread, and you said to them: come, have breakfast. Lord, when we work all night and catch nothing, stand on the shore of our life and tell us where to cast the net. Amen.')

D = {'date': '2027-04-02', 'slug': 'viernes-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Viernes de Pascua', 'title': 'Es el Señor', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la octava de Pascua · Hch 4,1-12; Sal 117; Jn 21,1-14',
  'virtue': 'Confiar en su palabra',
  'gesture': 'Hoy vuelve a intentar con paciencia algo que no te salió.',
  'life': ['El viernes de la octava de Pascua la Iglesia lee la aparición de Jesús junto al lago de Tiberíades. Siete discípulos, con Pedro, salieron a pescar y no pescaron nada en toda la noche. Al amanecer, Jesús estaba en la orilla, pero no lo reconocieron.',
           'Les dijo que echaran la red a la derecha de la barca, y la red se llenó de tal manera que no podían sacarla. El discípulo amado dijo: es el Señor, y Pedro se lanzó al agua. En la orilla había brasas con pescado y pan. Contaron ciento cincuenta y tres peces grandes, y la red no se rompió. Jesús les dijo: venid a almorzar, y les dio el pan y el pescado.',
           'En la primera lectura, Pedro y Juan son llevados ante el Sanedrín por haber curado al paralítico. Pedro, lleno del Espíritu Santo, responde que el hombre está sano por el nombre de Jesús, la piedra que desecharon los constructores y que se ha convertido en piedra angular, y que no hay otro nombre bajo el cielo por el que podamos salvarnos.',
           'Hoy el Martirologio recuerda a San Francisco de Paula, nacido en Calabria, en Italia, en 1416. Muy joven se retiró a vivir como ermitaño, y a él se unieron compañeros: así nació la Orden de los Mínimos, los más pequeños, que vivían una cuaresma todo el año y tenían por lema «Charitas», caridad. Según la tradición, cruzó el estrecho de Mesina sobre su manto. Es patrono de la gente de mar en Italia, y partió a la casa del Padre en Francia en 1507.'],
  'facts': ['Los discípulos contaron ciento cincuenta y tres peces grandes, y la red no se rompió.', 'San Francisco de Paula fundó la Orden de los Mínimos, cuyo lema es «Charitas».', 'San Francisco de Paula es patrono de la gente de mar en Italia.'],
  'book': {'title': 'Pedro, el apóstol', 'author': 'Benedicto XVI, 2006', 'quote': 'Señor, te quiero como sé querer.', 'cite': 'Audiencia general del 24 de mayo de 2006', 'note': 'La catequesis en la que Benedicto XVI cuenta el camino de Pedro hasta el encuentro con Jesús a la orilla del lago de Tiberíades.'},
  'sources': [EV, BX],
  'nameNote': 'Los primeros cristianos dibujaban un pez porque en griego, «ichthys», sus letras son las iniciales de «Jesús, Cristo, Hijo de Dios, Salvador».'},
 'en': {'name': 'Easter Friday', 'title': 'It is the Lord', 'prayer': PR_EN,
  'liturgy': 'Friday within the Octave of Easter · Acts 4:1-12; Ps 118; Jn 21:1-14',
  'virtue': 'Trusting his word',
  'gesture': 'Today patiently try again something that did not work out.',
  'life': ['On Friday of the Easter octave the Church reads Jesus’ appearance by the Sea of Tiberias. Seven disciples, with Peter, went out fishing and caught nothing all night. At daybreak Jesus was standing on the shore, but they did not recognize him.',
           'He told them to cast the net on the right side of the boat, and the net filled so much that they could not haul it in. The beloved disciple said: it is the Lord, and Peter threw himself into the water. On the shore there was a charcoal fire with fish and bread. They counted a hundred and fifty-three large fish, and the net was not torn. Jesus said to them: come, have breakfast, and gave them the bread and the fish.',
           'In the first reading, Peter and John are brought before the Sanhedrin for healing the lame man. Peter, filled with the Holy Spirit, answers that the man is healed by the name of Jesus, the stone rejected by the builders that has become the cornerstone, and that there is no other name under heaven by which we must be saved.',
           'Today the Martyrology remembers Saint Francis of Paola, born in Calabria, Italy, in 1416. Very young he withdrew to live as a hermit, and companions joined him: so began the Order of Minims, the least ones, who lived a Lent all year round and took as their motto “Charitas,” charity. According to tradition, he crossed the Strait of Messina on his cloak. He is patron of seafarers in Italy, and went home to the Father in France in 1507.'],
  'facts': ['The disciples counted a hundred and fifty-three large fish, and the net was not torn.', 'Saint Francis of Paola founded the Order of Minims, whose motto is “Charitas.”', 'Saint Francis of Paola is patron of seafarers in Italy.'],
  'book': {'title': 'Peter, the Apostle', 'author': 'Benedict XVI, 2006', 'quote': '', 'cite': '', 'note': 'The catechesis in which Benedict XVI tells Peter’s journey up to his meeting with Jesus on the shore of the Sea of Tiberias.'},
  'sources': [BXEN],
  'nameNote': 'The first Christians drew a fish because in Greek, “ichthys,” its letters are the initials of “Jesus, Christ, Son of God, Savior.”'},
 'short': {
  'it': ('Venerdì di Pasqua', 'È il Signore', 'Oggi riprova con pazienza qualcosa che non ti è riuscito.', 'Signore, stai sulla riva della nostra vita e dicci dove gettare la rete. Amen.', 'Contarono centocinquantatré grossi pesci.', 'Fidarsi della sua parola'),
  'pt': ('Sexta-feira de Páscoa', 'É o Senhor', 'Hoje tenta de novo, com paciência, algo que não deu certo.', 'Senhor, fica na margem da nossa vida e diz-nos onde lançar a rede. Amém.', 'Contaram cento e cinquenta e três peixes grandes.', 'Confiar na sua palavra'),
  'fr': ('Vendredi de Pâques', 'C’est le Seigneur', 'Aujourd’hui, réessaie avec patience ce qui n’a pas marché.', 'Seigneur, tiens-toi sur le rivage de notre vie et dis-nous où jeter le filet. Amen.', 'Ils comptèrent cent cinquante-trois gros poissons.', 'Se fier à sa parole'),
  'de': ('Freitag der Osteroktav', 'Es ist der Herr', 'Versuche heute geduldig noch einmal, was nicht gelungen ist.', 'Herr, steh am Ufer unseres Lebens und sag uns, wo wir das Netz auswerfen sollen. Amen.', 'Sie zählten hundertdreiundfünfzig große Fische.', 'Seinem Wort vertrauen'),
  'la': ('Feria VI infra octavam Paschae', 'Dominus est', 'Hodie patienter iterum conare.', 'Domine, sta in litore vitae nostrae. Amen.', 'Centum quinquaginta tres magni pisces.', 'Verbo eius fidere')},
 'bookShort': ('Petrus apostolus', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «ichthys»', 'la': 'Quid significet «ichthys»', 'en': 'What “ichthys” means', 'it': 'Che cosa significa «ichthys»', 'pt': 'O que significa «ichthys»', 'fr': 'Ce que signifie « ichthys »', 'de': 'Was „Ichthys“ bedeutet', 'pl': 'Co znaczy „ichthys”', 'tl': 'Ano ang kahulugan ng «ichthys»', 'sw': 'Maana ya «ichthys»'},
 'names': {'la': 'Piscis', 'es': 'Pez', 'it': 'Pesce', 'pt': 'Peixe', 'fr': 'Poisson', 'en': 'Fish', 'de': 'Fisch', 'pl': 'Ryba', 'tl': 'Isda', 'sw': 'Samaki'},
 'feast': k('Viernes de la octava de Pascua, 2 de abril de 2027', 'Friday of the Easter octave, April 2, 2027', 'Venerdì di Pasqua, 2 aprile 2027', 'Sexta-feira de Páscoa, 2 de abril de 2027', 'Vendredi de Pâques, 2 avril 2027', 'Freitag der Osteroktav, 2. April 2027', 'Feria VI infra octavam Paschae'),
 'places': [
  {'lat': 32.8722, 'lon': 35.5492, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lago de Tiberíades', 'Jesús espera a los discípulos en la orilla.'), ('en', 'Sea of Tiberias', 'Jesus waits for the disciples on the shore.'), ('it', 'Lago di Tiberiade', 'Gesù aspetta sulla riva.'), ('pt', 'Lago de Tiberíades', 'Jesus espera na margem.'), ('fr', 'Lac de Tibériade', 'Jésus attend sur le rivage.'), ('de', 'See von Tiberias', 'Jesus wartet am Ufer.'), ('la', 'Mare Tiberiadis', 'Iesus in litore.')]}},
  {'lat': 39.3615, 'lon': 16.0383, 'year': '1416', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Paola, Calabria', 'Allí nace San Francisco de Paula.'), ('en', 'Paola, Calabria', 'Saint Francis of Paola is born there.'), ('it', 'Paola, Calabria', 'Vi nasce san Francesco.'), ('pt', 'Paola, Calábria', 'Ali nasce São Francisco.'), ('fr', 'Paola, Calabre', 'Saint François y naît.'), ('de', 'Paola, Kalabrien', 'Geburtsort des hl. Franz.'), ('la', 'Paula in Calabria', 'Franciscus nascitur.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del viernes de Pascua', 'lead': '«Pescador de hombres», el canto de Cesáreo Gabaráin sobre Jesús en la orilla del lago; «Tu es Petrus», «tú eres Pedro», de Palestrina, en la voz del coro de la Capilla Sixtina, y el gradual gregoriano «Haec dies», con el salmo de hoy: este es el día en que actuó el Señor.'},
                'en': {'title': 'Music for Easter Friday', 'lead': '“Pescador de hombres,” Cesáreo Gabaráin’s hymn on Jesus at the lakeshore; Palestrina’s “Tu es Petrus,” “you are Peter,” sung by the Sistine Chapel Choir; and the Gregorian gradual “Haec dies,” with today’s psalm: this is the day the Lord has made.'}},
 'hymns': [
  {'title': 'Pescador de hombres', 'lang': 'es', 'sub': k('Canto de Cesáreo Gabaráin', 'Hymn by Cesáreo Gabaráin', 'Canto di Cesáreo Gabaráin', 'Canto de Cesáreo Gabaráin', 'Chant de Cesáreo Gabaráin', 'Lied von Cesáreo Gabaráin', 'Cantus'),
   'note': k('«Tú has venido a la orilla»: Jesús en la playa, como en el Evangelio de hoy, llamando a seguirlo.', '“You have come down to the lakeshore”: Jesus on the beach, as in today’s Gospel, calling us to follow him.', '', '', '', '', ''),
   'listen': [listen('EzerYah Producciones', 'voice', 'https://www.youtube.com/watch?v=CHK8tcBI2C4')]},
  {'title': 'Tu es Petrus · Palestrina', 'lang': 'la', 'sub': k('Motete sobre Mateo 16,18', 'Motet on Matthew 16:18', 'Mottetto su Matteo 16,18', 'Moteto sobre Mateus 16,18', 'Motet sur Matthieu 16,18', 'Motette über Matthäus 16,18', 'Motettum'),
   'note': k('El pescador del lago se convierte en la roca: Palestrina lo canta a seis voces.', 'The fisherman of the lake becomes the rock: Palestrina sings it in six voices.', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=dPsMQwkDUdo')]},
  {'title': 'Haec dies', 'lang': 'la', 'sub': k('Gradual gregoriano de la octava de Pascua', 'Gregorian gradual of the Easter octave', 'Graduale gregoriano', 'Gradual gregoriano', 'Graduel grégorien', 'Gregorianisches Graduale', 'Graduale'),
   'note': k('«Este es el día en que actuó el Señor»: el salmo 117 que se canta cada día de la octava.', '“This is the day the Lord has made”: Psalm 118, sung every day of the octave.', '', '', '', '', ''),
   'listen': [listen('Ben Bloor', 'chant', 'https://www.youtube.com/watch?v=HjfIcdAFyfg')]}],
 'playlistLabel': k('Viernes de Pascua: escucha las tres piezas seguidas', 'Easter Friday: play all three pieces', 'Venerdì di Pasqua: ascolta tutti i brani', 'Sexta-feira de Páscoa: ouve todas as peças', 'Vendredi de Pâques : écoute les trois pièces', 'Freitag der Osteroktav: alle Stücke anhören', 'Feria VI Paschae: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Pedro, el apóstol', 'paras': [
   'El 24 de mayo de 2006, Benedicto XVI dedicó su audiencia general de los miércoles a San Pedro, dentro de una serie de catequesis sobre los apóstoles.',
   'Retoma el camino de Pedro después de su llamada en el lago y de su primera confesión de fe. Tras la multiplicación de los panes, cuando muchos se van, Pedro responde por los Doce: Señor, ¿a quién vamos a ir? Tú tienes palabras de vida eterna.',
   'El Papa muestra que la fe de Pedro todavía era frágil. Pensaba en un Mesías poderoso y no entendía el camino de la cruz. Por eso, en la noche de la Pasión, negó a Jesús.',
   'Pero ese fracaso le enseñó la humildad. Pedro lloró, y su llanto le preparó para la misión. Ya no confiaba en sus propias fuerzas, sino en el amor de Jesús.',
   'La catequesis se detiene después en el lago de Tiberíades, el mismo lugar del Evangelio de hoy. Allí Jesús le pregunta tres veces si lo ama, y el Papa explica que en griego se usan dos verbos distintos: Jesús pide un amor total, y Pedro responde con humildad con el amor que puede dar.',
   'Jesús acepta esa respuesta y se adapta a Pedro. El Papa ve en eso una gran esperanza para cada discípulo: Jesús no nos pide lo imposible, sino que nos acompaña tal como somos, y nos hace crecer.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Peter, the Apostle', 'paras': [
   'On May 24, 2006, Benedict XVI devoted his Wednesday general audience to Saint Peter, within a series of catecheses on the apostles.',
   'He takes up Peter’s journey after his call by the lake and his first confession of faith. After the multiplication of the loaves, when many leave, Peter answers for the Twelve: Lord, to whom shall we go? You have the words of eternal life.',
   'The Pope shows that Peter’s faith was still fragile. He imagined a powerful Messiah and did not understand the way of the cross. That is why, on the night of the Passion, he denied Jesus.',
   'But that failure taught him humility. Peter wept, and his tears prepared him for the mission. He no longer trusted in his own strength, but in Jesus’ love.',
   'The catechesis then pauses at the Sea of Tiberias, the very place of today’s Gospel. There Jesus asks him three times whether he loves him, and the Pope explains that the Greek uses two different verbs: Jesus asks for total love, and Peter humbly answers with the love he is able to give.',
   'Jesus accepts that answer and adapts himself to Peter. The Pope sees in this a great hope for every disciple: Jesus does not ask the impossible of us, but walks with us as we are, and helps us grow.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
