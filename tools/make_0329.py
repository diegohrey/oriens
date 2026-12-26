import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 29 de marzo de 2027: lunes de la octava de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-29'}
EX = {'label': 'USCCB · Exsultet: Cristo, nuestra luz, comentario al pregón pascual', 'url': 'https://www.usccb.org/es/prayer-and-worship/liturgical-year-and-calendar/easter/commentary-on-easter-proclamation-exsultet'}
EXEN = {'label': 'USCCB · Commentary on the Easter Proclamation (Exsultet)', 'url': 'https://www.usccb.org/prayer-and-worship/liturgical-year-and-calendar/easter/commentary-on-easter-proclamation-exsultet'}

AM = ('Señor Jesús resucitado, / hoy el Evangelio nos cuenta / que las mujeres se alejaron del sepulcro a toda prisa, / con miedo y con mucha alegría, / para dar la noticia a los discípulos. // '
      'Y de pronto tú les saliste al encuentro / y les dijiste: / alegraos. / Ellas se acercaron, / se abrazaron a tus pies / y te adoraron. / Y tú les dijiste: / no temáis. / Id a decir a mis hermanos / que vayan a Galilea: / allí me verán. // '
      'Hoy Pedro anuncia en Jerusalén: / Dios lo resucitó, / y de eso todos nosotros somos testigos. // '
      'Señor, / que también nosotros salgamos hoy a tu encuentro / con alegría, / y que no tengamos miedo / de anunciar que estás vivo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / protégeme, Dios mío, que me refugio en ti. / Me enseñarás el sendero de la vida, / me saciarás de gozo en tu presencia. // '
      'Esta noche, / antes de dormir, / reza el Regina Caeli: / Reina del cielo, alégrate, aleluya, / porque el que mereciste llevar en tu seno / ha resucitado, según su palabra, aleluya. / Ruega por nosotros a Dios, aleluya. // Y duerme en paz, / con la alegría de la Pascua. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, today the Gospel tells us that the women hurried away from the tomb, fearful yet overjoyed, to bring the news to the disciples. And suddenly you met them and said: rejoice. They came up, took hold of your feet and worshipped you. And you said to them: do not be afraid. Go and tell my brothers to go to Galilee: there they will see me. '
         'Today Peter proclaims in Jerusalem: God raised him up, and of this we are all witnesses. Lord, may we too go out to meet you today with joy, and not be afraid to proclaim that you are alive. Amen.')

D = {'date': '2027-03-29', 'slug': 'lunes-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Lunes de Pascua', 'title': 'Alegraos, no temáis', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la octava de Pascua · Hch 2,14.22-33; Sal 16; Mt 28,8-15',
  'virtue': 'Anunciar con alegría',
  'gesture': 'Hoy cuéntale a alguien una buena noticia que te dio Dios.',
  'life': ['La octava de Pascua son ocho días que la Iglesia celebra como un solo día de fiesta. Cada día se repite: este es el día que hizo el Señor. En muchos países el lunes de Pascua se llama también «lunes del ángel», por el ángel que anunció la resurrección a las mujeres.',
           'El evangelio de hoy, de San Mateo, cuenta que las mujeres se alejaron deprisa del sepulcro, con miedo y con gran alegría, y corrieron a dar la noticia a los discípulos. Jesús les salió al encuentro y les dijo: alegraos. Ellas se acercaron, se abrazaron a sus pies y lo adoraron. Jesús les dijo: no temáis; id a decir a mis hermanos que vayan a Galilea, y allí me verán.',
           'El mismo evangelio cuenta que los guardias del sepulcro informaron a los sumos sacerdotes, y que estos les dieron dinero para que dijeran que los discípulos se habían llevado el cuerpo durante la noche. Así, desde el primer día, la noticia de la resurrección encontró quien quisiera taparla.',
           'En la primera lectura, Pedro habla por primera vez a la multitud en Jerusalén, el día de Pentecostés: a Jesús de Nazaret Dios lo resucitó, y de eso todos nosotros somos testigos. Durante el tiempo pascual, en lugar del Ángelus, la Iglesia reza el Regina Caeli, la alegría de María por la resurrección de su Hijo.'],
  'facts': ['La octava de Pascua se celebra como un solo día.', 'Jesús salió al encuentro de las mujeres y les dijo: alegraos.', 'En el tiempo pascual se reza el Regina Caeli.'],
  'book': {'title': 'El pregón pascual, Exsultet', 'author': 'Misal Romano; comentario de la Conferencia Episcopal de Estados Unidos', 'quote': 'Madre de todas las santas vigilias…', 'cite': 'San Agustín, sobre la Vigilia pascual', 'note': 'El himno que se canta junto al cirio en la noche de Pascua, con un comentario que explica su historia y su sentido.'},
  'sources': [EV, EX],
  'nameNote': '«Resurrección» viene del latín resurgere, «levantarse de nuevo»; en griego, anástasis, «ponerse en pie».'},
 'en': {'name': 'Easter Monday', 'title': 'Rejoice, do not be afraid', 'prayer': PR_EN,
  'liturgy': 'Monday within the Octave of Easter · Acts 2:14, 22-33; Ps 16; Mt 28:8-15',
  'virtue': 'Proclaiming with joy',
  'gesture': 'Today tell someone a piece of good news God has given you.',
  'life': ['The Easter octave is eight days that the Church celebrates as a single day of feast. Every day the Church repeats: this is the day the Lord has made. In many countries Easter Monday is also called “Monday of the Angel,” after the angel who announced the resurrection to the women.',
           'Today’s Gospel, from Saint Matthew, tells that the women hurried away from the tomb, fearful yet overjoyed, and ran to tell the disciples. Jesus met them and said: rejoice. They came up, took hold of his feet and worshipped him. Jesus said to them: do not be afraid; go and tell my brothers to go to Galilee, and there they will see me.',
           'The same Gospel tells that the guards of the tomb reported to the chief priests, who gave them money to say that the disciples had stolen the body during the night. So, from the very first day, the news of the resurrection met those who wanted to cover it up.',
           'In the first reading, Peter speaks for the first time to the crowd in Jerusalem, on the day of Pentecost: God raised Jesus of Nazareth, and of this we are all witnesses. During Eastertide, instead of the Angelus, the Church prays the Regina Caeli, Mary’s joy at her Son’s resurrection.'],
  'facts': ['The Easter octave is celebrated as a single day.', 'Jesus met the women and said: rejoice.', 'In Eastertide the Regina Caeli is prayed.'],
  'book': {'title': 'The Easter Proclamation, Exsultet', 'author': 'Roman Missal; commentary by the United States Conference of Catholic Bishops', 'quote': '', 'cite': '', 'note': 'The hymn sung beside the candle on Easter night, with a commentary explaining its history and meaning.'},
  'sources': [EXEN],
  'nameNote': '“Resurrection” comes from the Latin resurgere, “to rise again”; in Greek, anastasis, “standing up.”'},
 'short': {
  'it': ('Lunedì dell’Angelo', 'Rallegratevi, non temete', 'Oggi racconta a qualcuno una buona notizia che Dio ti ha dato.', 'Regina del cielo, rallegrati, alleluia. Amen.', 'Gesù va incontro alle donne.', 'Annunciare con gioia'),
  'pt': ('Segunda-feira de Páscoa', 'Alegrai-vos, não temais', 'Hoje conta a alguém uma boa notícia que Deus te deu.', 'Rainha do céu, alegrai-vos, aleluia. Amém.', 'Jesus vai ao encontro das mulheres.', 'Anunciar com alegria'),
  'fr': ('Lundi de Pâques', 'Réjouissez-vous, n’ayez pas peur', 'Aujourd’hui, raconte à quelqu’un une bonne nouvelle que Dieu t’a donnée.', 'Reine du ciel, réjouis-toi, alléluia. Amen.', 'Jésus vient à la rencontre des femmes.', 'Annoncer avec joie'),
  'de': ('Ostermontag', 'Seid gegrüßt, fürchtet euch nicht', 'Erzähle heute jemandem eine gute Nachricht, die Gott dir geschenkt hat.', 'Freu dich, du Himmelskönigin, Halleluja. Amen.', 'Jesus kommt den Frauen entgegen.', 'Mit Freude verkünden'),
  'la': ('Feria II infra octavam Paschae', 'Avete, nolite timere', 'Hodie bonum nuntium narra.', 'Regina caeli, laetare, alleluia. Amen.', 'Iesus occurrit mulieribus.', 'Cum gaudio nuntiare')},
 'bookShort': ('Exsultet', 'Missale Romanum'),
 'namesTitle': {'es': 'Qué significa «resurrección»', 'la': 'Quid significet «resurrectio»', 'en': 'What “resurrection” means', 'it': 'Che cosa significa «risurrezione»', 'pt': 'O que significa «ressurreição»', 'fr': 'Ce que signifie « résurrection »', 'de': 'Was „Auferstehung“ bedeutet', 'pl': 'Co znaczy „zmartwychwstanie”', 'tl': 'Ano ang kahulugan ng «muling pagkabuhay»', 'sw': 'Maana ya «ufufuko»'},
 'names': {'la': 'Resurrectio', 'es': 'Resurrección', 'it': 'Risurrezione', 'pt': 'Ressurreição', 'fr': 'Résurrection', 'en': 'Resurrection', 'de': 'Auferstehung', 'pl': 'Zmartwychwstanie', 'tl': 'Muling pagkabuhay', 'sw': 'Ufufuko'},
 'feast': k('Lunes de la octava de Pascua, 29 de marzo de 2027', 'Easter Monday, March 29, 2027', 'Lunedì dell’Angelo, 29 marzo 2027', 'Segunda-feira de Páscoa, 29 de março de 2027', 'Lundi de Pâques, 29 mars 2027', 'Ostermontag, 29. März 2027', 'Feria II infra octavam Paschae'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2296, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Jesús sale al encuentro de las mujeres.'), ('en', 'Jerusalem', 'Jesus meets the women.'), ('it', 'Gerusalemme', 'Incontro con le donne.'), ('pt', 'Jerusalém', 'Encontro com as mulheres.'), ('fr', 'Jérusalem', 'Rencontre des femmes.'), ('de', 'Jerusalem', 'Begegnung mit den Frauen.'), ('la', 'Hierosolyma', 'Occursus mulierum.')]}},
  {'lat': 32.8333, 'lon': 35.5833, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Galilea', 'Allí me verán, dijo Jesús.'), ('en', 'Galilee', 'There they will see me, said Jesus.'), ('it', 'Galilea', 'Là mi vedranno.'), ('pt', 'Galileia', 'Lá me verão.'), ('fr', 'Galilée', 'Là, ils me verront.'), ('de', 'Galiläa', 'Dort werden sie mich sehen.'), ('la', 'Galilaea', 'Ibi me videbunt.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del lunes de Pascua', 'lead': 'El «Regina Caeli», la antífona a la Virgen que se canta en todo el tiempo pascual; el canto francés medieval «O filii et filiae», con su aleluya repetido, y el himno inglés «Jesus Christ is risen today».'},
                'en': {'title': 'Music for Easter Monday', 'lead': 'The “Regina Caeli,” the antiphon to the Virgin sung throughout Eastertide; the medieval French carol “O filii et filiae,” with its repeated alleluia; and the English hymn “Jesus Christ is risen today.”'}},
 'hymns': [
  {'title': 'Regina caeli', 'lang': 'la', 'sub': k('Antífona mariana del tiempo pascual', 'Marian antiphon of Eastertide', 'Antifona mariana del tempo pasquale', 'Antífona mariana do tempo pascal', 'Antienne mariale du temps pascal', 'Marianische Osterantiphon', 'Antiphona Mariana'),
   'note': k('«Reina del cielo, alégrate, aleluya»: la alegría de María, que reemplaza al Ángelus hasta Pentecostés.', '“Queen of heaven, rejoice, alleluia”: Mary’s joy, which replaces the Angelus until Pentecost.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'chant', 'https://www.youtube.com/watch?v=fkghcNdfpxs')]},
  {'title': 'O filii et filiae', 'lang': 'la', 'sub': k('Canto pascual francés del siglo XV', 'Fifteenth-century French Easter carol', 'Canto pasquale', 'Canto pascal', 'Chant pascal', 'Osterlied', 'Canticum paschale'),
   'note': k('«Hijos e hijas, el Rey del cielo se levantó hoy de la tumba, aleluya».', '“Ye sons and daughters, the King of heaven today has risen, alleluia.”', '', '', '', '', ''),
   'listen': [listen('Neumes and Tunes', 'chant', 'https://www.youtube.com/watch?v=GMUDkNHZRvY')]},
  {'title': 'Jesus Christ is risen today', 'lang': 'en', 'sub': k('Himno pascual inglés', 'English Easter hymn', 'Inno pasquale inglese', 'Hino pascal inglês', 'Hymne pascal anglais', 'Englischer Osterhymnus', 'Hymnus paschalis'),
   'note': k('«Jesucristo ha resucitado hoy, aleluya»: el himno de Pascua más cantado en el mundo de lengua inglesa.', '“Jesus Christ is risen today, alleluia”: the most sung Easter hymn in the English-speaking world.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=rMwPEmUMP7U')]}],
 'playlistLabel': k('Lunes de Pascua: escucha las tres piezas seguidas', 'Easter Monday: play all three pieces', 'Lunedì dell’Angelo: ascolta tutti i brani', 'Segunda-feira de Páscoa: ouve todas as peças', 'Lundi de Pâques : écoute les trois pièces', 'Ostermontag: alle Stücke anhören', 'Feria II Paschae: omnia audi'),
 'bookDeep': {'links': [EX | {'lang': 'es'}, EXEN | {'lang': 'en'}],
  'es': {'title': 'El Exsultet, el pregón de la noche de Pascua', 'paras': [
   'El Exsultet es el pregón pascual, el himno que se canta en la Vigilia de Pascua junto al cirio recién encendido, en la iglesia todavía a oscuras. Su nombre viene de su primera palabra: «exulten».',
   'Nace de los antiguos lucernarios, las celebraciones de la tarde en las que se encendía una lámpara como signo de Cristo, luz del mundo. Un sacramentario del siglo IX, preparado para la corte de Carlomagno, ya contiene casi el mismo texto que se canta hoy.',
   'El pregón alaba las obras de Dios en la historia: recuerda la Pascua de Israel, la columna de fuego y el paso del mar Rojo, que anuncian el bautismo. Repite varias veces: esta es la noche. Y se atreve a llamar «feliz culpa» al pecado de Adán, que nos mereció tan gran Redentor.',
   'También alaba el cirio, fruto del trabajo de las abejas. En la versión antigua había un largo elogio de las abejas, que hoy se ha reducido a dos menciones.',
   'Lo canta normalmente el diácono, o si no un sacerdote o un cantor, y existe una forma breve. En el sur de Italia se escribían grandes rollos ilustrados con su texto, los «rollos del Exsultet».',
   'San Agustín llamó a la Vigilia pascual «madre de todas las santas vigilias». Escuchar o leer hoy el Exsultet es una manera de prolongar la alegría de esa noche durante toda la octava.',
   'El comentario de la Conferencia Episcopal de Estados Unidos está gratis en español y en inglés, y el texto del pregón está en el Misal Romano.']},
  'en': {'title': 'The Exsultet, the proclamation of Easter night', 'paras': [
   'The Exsultet is the Easter proclamation, the hymn sung at the Easter Vigil beside the newly lit candle, in the still-dark church. Its name comes from its first word: “exult.”',
   'It grew out of the ancient lucernaria, evening services in which a lamp was lit as a sign of Christ, light of the world. A ninth-century sacramentary prepared for Charlemagne’s court already contains almost the same text sung today.',
   'The proclamation praises God’s works in history: it recalls Israel’s Passover, the pillar of fire and the crossing of the Red Sea, which foreshadow baptism. It repeats several times: this is the night. And it dares to call Adam’s sin a “happy fault,” which gained for us so great a Redeemer.',
   'It also praises the candle, the work of bees. The ancient version had a long praise of the bees, now reduced to two mentions.',
   'It is normally sung by the deacon, or otherwise by a priest or a cantor, and there is a shorter form. In southern Italy great illustrated scrolls of the text were made, the “Exultet rolls,” which the deacon unrolled from the ambo while the people looked at the pictures.',
   'Saint Augustine called the Easter Vigil “the mother of all holy vigils.” Hearing or reading the Exsultet today is a way to prolong the joy of that night throughout the octave.',
   'The commentary by the United States bishops is free in Spanish and English, and the text of the proclamation is in the Roman Missal.']}}}

if __name__ == '__main__':
    build(D)
