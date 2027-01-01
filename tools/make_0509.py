import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 9 de mayo de 2027: Ascensión del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-09'}
VN = {'label': 'Vatican News · Santos del 9 de mayo: San Pacomio, abad', 'url': 'https://www.vaticannews.va/es/santos/05/09.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 659-667: Jesús subió a los cielos (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p1s2c2a6_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 659-664: He ascended into heaven (vatican.va)', 'url': 'https://www.vatican.va/archive/ENG0015/__P1T.HTM'}

AM = ('Señor Jesús, / hoy, antes de subir al cielo, / dijiste a tus discípulos: / recibiréis la fuerza del Espíritu Santo, / que vendrá sobre vosotros, / y seréis mis testigos en Jerusalén, / en toda Judea y Samaría, / y hasta los confines de la tierra. // '
      'Dicho esto, / a la vista de ellos, / fuiste elevado al cielo, / y una nube te ocultó a sus ojos. / Mientras miraban fijos al cielo, / dos hombres vestidos de blanco les dijeron: / galileos, ¿qué hacéis ahí plantados mirando al cielo? / Este mismo Jesús / volverá como lo habéis visto marcharse. // '
      'Señor, / tú nos dices: id al mundo entero / y proclamad el Evangelio a toda la creación. / Que hoy mire al cielo / y trabaje en la tierra, / como testigo tuyo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / Dios asciende entre aclamaciones; / el Señor, al son de trompetas. // '
      'Hoy celebramos la Ascensión del Señor: / Jesús sube al Padre / y se queda con nosotros. / Recordamos también a San Pacomio, / el monje de Egipto que enseñó a vivir en comunidad. // '
      'Esta noche, / antes de dormir, / mira al cielo y dile a Jesús: / espero en ti, / llévame contigo a la casa del Padre. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today, before going up to heaven, you told your disciples: you will receive power when the Holy Spirit comes upon you, and you will be my witnesses in Jerusalem, throughout Judea and Samaria, and to the ends of the earth. When you had said this, as they were looking on, you were lifted up, and a cloud took you from their sight. '
         'While they were looking intently at the sky, two men dressed in white said to them: men of Galilee, why are you standing there looking at the sky? This Jesus will return in the same way as you have seen him going. Lord, you tell us: go into the whole world and proclaim the Gospel to every creature. May I look to heaven today and work on earth, as your witness. Amen.')

D = {'date': '2027-05-09', 'slug': 'ascension-del-senor', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Ascensión del Señor', 'title': 'Jesús sube al Padre', 'am': AM, 'pm': PM,
  'liturgy': 'Ascensión del Señor · Hch 1,1-11; Sal 46; Ef 1,17-23; Mc 16,15-20',
  'virtue': 'Esperanza',
  'gesture': 'Hoy cuéntale a alguien una buena noticia de tu fe.',
  'life': ['Cuarenta días después de la Pascua, la Iglesia celebra la Ascensión del Señor. En Colombia, como en muchos países, la fiesta se traslada del jueves al domingo siguiente, para que todos puedan celebrarla.',
           'Los Hechos de los Apóstoles cuentan que Jesús, después de aparecerse a los discípulos durante cuarenta días, fue elevado al cielo ante sus ojos, y una nube lo ocultó. Dos hombres vestidos de blanco les anunciaron que volvería.',
           'En el Evangelio de San Marcos, Jesús envía a los once: id al mundo entero y proclamad el Evangelio. Y ellos salieron a predicar, y el Señor actuaba con ellos.',
           'La Ascensión no es una despedida: Jesús, con su humanidad, entra en la gloria del Padre y nos abre el camino. Este año, el 9 de mayo se recuerda también a San Pacomio, el monje egipcio del siglo IV que fundó las primeras comunidades de monjes que vivían juntos.'],
  'facts': ['Jesús fue elevado al cielo cuarenta días después de la Pascua.', 'Jesús envió a los once a proclamar el Evangelio al mundo entero.', 'San Pacomio fundó las primeras comunidades de monjes en Egipto.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: Jesús subió a los cielos', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Esta última etapa permanece estrechamente unida a la primera es decir, a la bajada desde el cielo realizada en la Encarnación.', 'cite': 'Catecismo de la Iglesia Católica, 661', 'note': 'El artículo del Catecismo sobre la Ascensión y sobre Cristo sentado a la derecha del Padre.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Ascensión viene del latín «ascendere»: subir.'},
 'en': {'name': 'The Ascension of the Lord', 'title': 'Jesus goes up to the Father', 'prayer': PR_EN,
  'liturgy': 'The Ascension of the Lord · Acts 1:1-11; Ps 47; Eph 1:17-23; Mk 16:15-20',
  'virtue': 'Hope',
  'gesture': 'Today share some good news of your faith with someone.',
  'life': ['Forty days after Easter the Church celebrates the Ascension of the Lord. In Colombia, as in many countries, the feast moves from Thursday to the following Sunday, so that everyone can celebrate it.',
           'The Acts of the Apostles tell that Jesus, after appearing to the disciples for forty days, was lifted up to heaven before their eyes, and a cloud hid him. Two men dressed in white announced that he would return.',
           'In the Gospel of Saint Mark, Jesus sends the Eleven: go into the whole world and proclaim the Gospel. And they went out and preached, and the Lord worked with them.',
           'The Ascension is not a farewell: Jesus, with his humanity, enters the glory of the Father and opens the way for us. This year May 9 also remembers Saint Pachomius, the fourth-century Egyptian monk who founded the first communities of monks living together.'],
  'facts': ['Jesus was lifted up to heaven forty days after Easter.', 'Jesus sent the Eleven to proclaim the Gospel to the whole world.', 'Saint Pachomius founded the first communities of monks in Egypt.'],
  'book': {'title': 'Catechism of the Catholic Church: He ascended into heaven', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s article on the Ascension and on Christ seated at the right hand of the Father.'},
  'sources': [CCEN],
  'nameNote': 'Ascension comes from the Latin “ascendere”: to go up.'},
 'short': {
  'it': ('Ascensione del Signore', 'Gesù sale al Padre', 'Oggi racconta a qualcuno una buona notizia della tua fede.', 'Signore, che io guardi al cielo e lavori sulla terra. Amen.', 'Quaranta giorni dopo la Pasqua.', 'Speranza'),
  'pt': ('Ascensão do Senhor', 'Jesus sobe ao Pai', 'Hoje conta a alguém uma boa notícia da tua fé.', 'Senhor, que eu olhe o céu e trabalhe na terra. Amém.', 'Quarenta dias depois da Páscoa.', 'Esperança'),
  'fr': ('Ascension du Seigneur', 'Jésus monte vers le Père', 'Aujourd’hui, partage une bonne nouvelle de ta foi.', 'Seigneur, que je regarde le ciel et travaille sur la terre. Amen.', 'Quarante jours après Pâques.', 'Espérance'),
  'de': ('Christi Himmelfahrt', 'Jesus geht zum Vater', 'Erzähl heute jemandem eine frohe Botschaft deines Glaubens.', 'Herr, lass mich zum Himmel schauen und auf der Erde wirken. Amen.', 'Vierzig Tage nach Ostern.', 'Hoffnung'),
  'la': ('Ascensio Domini', 'Iesus ad Patrem ascendit', 'Hodie bonum nuntium fidei tuae narra.', 'Domine, fac ut caelum aspiciam. Amen.', 'Quadraginta dies post Pascha.', 'Spes')},
 'bookShort': ('Catechismus: ascendit ad caelos', 'Catechismus Catholicae Ecclesiae'),
 'namesTitle': {'es': 'Qué significa «ascensión»', 'la': 'Quid significet «ascensio»', 'en': 'What “ascension” means', 'it': 'Che cosa significa «ascensione»', 'pt': 'O que significa «ascensão»', 'fr': 'Ce que signifie « ascension »', 'de': 'Was „Himmelfahrt“ bedeutet', 'pl': 'Co znaczy „wniebowstąpienie”', 'tl': 'Ano ang kahulugan ng «pag-akyat»', 'sw': 'Maana ya «kupaa»'},
 'names': {'la': 'ascensio', 'es': 'ascensión', 'it': 'ascensione', 'pt': 'ascensão', 'fr': 'ascension', 'en': 'ascension', 'de': 'Himmelfahrt', 'pl': 'wniebowstąpienie', 'tl': 'pag-akyat', 'sw': 'kupaa'},
 'feast': k('Ascensión del Señor, 9 de mayo de 2027', 'The Ascension of the Lord, May 9, 2027', 'Ascensione del Signore, 9 maggio 2027', 'Ascensão do Senhor, 9 de maio de 2027', 'Ascension du Seigneur, 9 mai 2027', 'Christi Himmelfahrt, 9. Mai 2027', 'In Ascensione Domini'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2443, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Monte de los Olivos', 'Donde la tradición recuerda la Ascensión.'), ('en', 'Mount of Olives', 'Where tradition remembers the Ascension.'), ('it', 'Monte degli Ulivi', 'Luogo dell’Ascensione.'), ('pt', 'Monte das Oliveiras', 'Lugar da Ascensão.'), ('fr', 'Mont des Oliviers', 'Lieu de l’Ascension.'), ('de', 'Ölberg', 'Ort der Himmelfahrt.'), ('la', 'Mons Oliveti', 'Locus Ascensionis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Ascensión', 'lead': '«Viri Galilaei», el canto de entrada de hoy: «galileos, ¿qué hacéis mirando al cielo?»; «Ascendit Deus», de Peter Philips, sobre el salmo «Dios asciende entre aclamaciones», y «God is gone up», de Gerald Finzi, una fanfarria coral de la misma fiesta.'},
                'en': {'title': 'Music of the Ascension', 'lead': '“Viri Galilaei,” today’s entrance chant: “men of Galilee, why do you stand looking at the sky?”; Peter Philips’s “Ascendit Deus,” on the psalm “God goes up with shouts of joy”; and Gerald Finzi’s “God is gone up,” a choral fanfare for the same feast.'}},
 'hymns': [
  {'title': 'Viri Galilaei', 'lang': 'la', 'sub': k('Introito de la Ascensión', 'Introit of the Ascension', 'Introito dell’Ascensione', 'Intróito da Ascensão', 'Introït de l’Ascension', 'Introitus von Christi Himmelfahrt', 'Introitus'),
   'note': k('«Galileos, ¿qué hacéis mirando al cielo?»: las palabras de los ángeles en la primera lectura.', '“Men of Galilee, why do you look up to heaven?”: the angels’ words in the first reading.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=jssp4QqiRgg')]},
  {'title': 'Ascendit Deus · Peter Philips', 'lang': 'la', 'sub': k('Motete de la Ascensión', 'Ascension motet', 'Mottetto dell’Ascensione', 'Moteto da Ascensão', 'Motet de l’Ascension', 'Himmelfahrtsmotette', 'Motettum'),
   'note': k('«Dios asciende entre aclamaciones»: el salmo de hoy, en polifonía del siglo XVII.', '“God goes up with shouts of joy”: today’s psalm, in seventeenth-century polyphony.', '', '', '', '', ''),
   'listen': [listen('Sine Nomine Virtual Choir', 'polyphony', 'https://www.youtube.com/watch?v=tLffPYFfWY0')]},
  {'title': 'God is gone up · Finzi', 'lang': 'en', 'sub': k('Himno coral', 'Anthem', 'Anthem', 'Anthem', 'Anthem', 'Anthem', 'Cantus'),
   'note': k('«Dios ha subido con alegría»: una fanfarria de júbilo para la fiesta de hoy.', '“God is gone up with a triumphant shout”: a fanfare of joy for today’s feast.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Wells', 'choir', 'https://www.youtube.com/watch?v=yrs5XR9Pd7k')]}],
 'playlistLabel': k('La Ascensión: escucha las tres piezas seguidas', 'The Ascension: play all three pieces', 'L’Ascensione: ascolta tutti i brani', 'A Ascensão: ouve todas as peças', 'L’Ascension : écoute les trois pièces', 'Himmelfahrt: alle Stücke anhören', 'Ascensio: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: Jesús subió a los cielos', 'paras': [
   'El Catecismo dedica los números 659 a 667 al artículo del Credo que dice: subió a los cielos y está sentado a la derecha de Dios Padre.',
   'Explica que, durante cuarenta días, Jesús resucitado comió y bebió con sus discípulos y les enseñó sobre el Reino. Su gloria estaba todavía velada, hasta la última aparición, que termina con su entrada definitiva en la gloria.',
   'El número 661 une la Ascensión con la Encarnación: el Hijo que bajó del cielo es el mismo que sube a él. Solo el que salió del Padre puede volver al Padre.',
   'Dejados a nuestras fuerzas, dice el Catecismo, no tendríamos acceso a la casa del Padre. Cristo nos abre ese camino, para que tengamos la esperanza de ir allí donde él nos precede.',
   'Cristo, elevado al cielo, intercede por nosotros ante el Padre como sumo sacerdote, y nos envía el Espíritu Santo.',
   'Estar sentado a la derecha del Padre significa el comienzo del reino del Mesías: un reino que no tendrá fin.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Catechism of the Catholic Church: He ascended into heaven', 'paras': [
   'The Catechism devotes numbers 659 to 667 to the article of the Creed that says: he ascended into heaven and is seated at the right hand of God the Father.',
   'It explains that for forty days the risen Jesus ate and drank with his disciples and taught them about the Kingdom. His glory was still veiled, until the last appearance, which ends with his definitive entry into glory.',
   'Number 661 links the Ascension with the Incarnation: the Son who came down from heaven is the same one who goes up to it. Only the one who came from the Father can return to the Father.',
   'Left to our own strength, the Catechism says, we would have no access to the Father’s house. Christ opens that way for us, so that we may hope to go where he has gone before us.',
   'Christ, lifted up to heaven, intercedes for us before the Father as high priest, and sends us the Holy Spirit.',
   'Being seated at the Father’s right hand means the beginning of the Messiah’s kingdom: a kingdom that will have no end.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
