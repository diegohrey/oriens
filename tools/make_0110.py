import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del Bautismo del Señor, 10 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-10'}
CAL = {'label': 'GCatholic · Calendario litúrgico de Colombia 2027', 'url': 'https://gcatholic.org/calendar/2027/CO-es'}
GR_ES = {'label': 'San Gregorio Nacianceno · Sermón 39, «Cristo es iluminado» (ACI Prensa)', 'url': 'https://www.aciprensa.com/fiestas/bautismo/bautismo4.htm'}
GR_EN = {'label': 'Gregory Nazianzen · Oration 39, on the Holy Lights (New Advent)', 'url': 'https://www.newadvent.org/fathers/310239.htm'}
VN = {'label': 'Vatican News · Santos del 10 de enero', 'url': 'https://www.vaticannews.va/en/saints/01/10.html'}

AM = ('Señor Jesús, / hoy bajas al río Jordán / en la fila de los pecadores, / tú que no tenías pecado. // '
      'Se abre el cielo, / baja el Espíritu como una paloma / y el Padre dice: / este es mi Hijo amado. // '
      'Gracias por el día de nuestro bautismo, / cuando también a nosotros / nos llamaste hijos / y nos diste una familia en la Iglesia. // '
      'Renueva hoy en nosotros esa gracia. / Que vivamos como hijos amados, / sin miedo, / sabiendo que el Padre se alegra en nosotros. // '
      'Bendice a los niños que serán bautizados este año, / a sus papás y a sus padrinos, / para que les enseñen a rezar. // '
      'Y danos tu Espíritu / para empezar el tiempo ordinario / con fe, / esperanza / y amor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Gregorio Nacianceno decía: / Cristo es iluminado, / dejémonos iluminar con él; / Cristo baja al agua, / bajemos con él / para subir con él. // '
      'Hoy termina la Navidad. / El Niño del pesebre / sale ahora a los caminos / a hacer el bien. // Esta noche, / al lavarte las manos o la cara, / recuerda tu bautismo / y haz la señal de la cruz. / Eres hijo amado de Dios. // '
      'Padre, / que siempre vivamos como hijos tuyos. // Amén.')
PR_EN = ('Lord Jesus, today you go down into the river Jordan in the line of sinners, you who had no sin. Heaven opens, the Spirit comes down like a dove and the Father says: this is my beloved Son. '
         'Thank you for the day of our baptism, when you called us children too and gave us a family in the Church. Renew that grace in us today. May we live as beloved children, without fear, knowing that the Father delights in us. '
         'Bless the children who will be baptized this year, their parents and their godparents, that they may teach them to pray. And give us your Spirit to begin Ordinary Time with faith, hope and love. Amen.')

D = {'date': '2027-01-10', 'slug': 'bautismo-del-senor', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Bautismo del Señor', 'title': 'Fiesta · fin del tiempo de Navidad', 'am': AM, 'pm': PM,
  'liturgy': 'Fiesta del Bautismo del Señor · termina el tiempo de Navidad · hoy se recuerda también al papa San Agatón',
  'virtue': 'Vivir como hijos amados',
  'gesture': 'Hoy averigua la fecha de tu bautismo y, si puedes, visita la iglesia donde te bautizaron o llama a tu padrino o madrina.',
  'life': ['Con la fiesta del Bautismo del Señor termina el tiempo de Navidad. Jesús, ya adulto, deja Nazaret y va al río Jordán, donde Juan bautizaba a la gente que quería cambiar de vida.',
           'El Evangelio de hoy (Mc 1,7-11) cuenta que, al salir del agua, Jesús vio el cielo abierto y al Espíritu bajar sobre él como una paloma, y se oyó una voz: «Tú eres mi Hijo amado, en ti me complazco».',
           'Jesús no necesitaba ser bautizado, porque no tenía pecado. Se puso en la fila de los pecadores para estar con nosotros y para santificar las aguas del bautismo. Isaías lo había anunciado como el siervo en quien Dios pone su Espíritu (Is 42,1).',
           'Para cada cristiano, esta fiesta recuerda su propio bautismo: el día en que Dios también le dijo «hijo amado». San Pedro resume en la segunda lectura que Jesús, ungido por el Espíritu, «pasó haciendo el bien» (Hch 10,38).'],
  'facts': ['Con el Bautismo del Señor termina el tiempo de Navidad; al día siguiente empieza el tiempo ordinario.', 'Este año el Evangelio es el de San Marcos (Mc 1,7-11), con la voz del Padre: «Tú eres mi Hijo amado».', 'San Gregorio Nacianceno predicó sobre el Bautismo de Cristo en el año 381, en su sermón sobre las santas Luces.'],
  'book': {'title': 'Sermón 39, en las santas Luces', 'author': 'San Gregorio Nacianceno, 381', 'quote': 'Cristo es iluminado: dejémonos iluminar junto con él.', 'cite': 'Sermón 39, Oficio de lectura', 'note': 'El sermón que Gregorio predicó en Constantinopla en la fiesta de la Epifanía del año 381. La Iglesia lo lee hoy en el Oficio de lectura.'},
  'sources': [EV, CAL, GR_ES],
  'nameNote': '«Bautismo» viene del griego baptízein, «sumergir».'},
 'en': {'name': 'The Baptism of the Lord', 'title': 'Feast · end of the Christmas season', 'prayer': PR_EN,
  'liturgy': 'Feast of the Baptism of the Lord · the Christmas season ends · Pope Saint Agatho is also remembered today',
  'virtue': 'Living as beloved children',
  'gesture': 'Today find out the date of your baptism and, if you can, visit the church where you were baptized or call your godparent.',
  'life': ['With the feast of the Baptism of the Lord the Christmas season ends. Jesus, now grown, leaves Nazareth and goes to the river Jordan, where John was baptizing people who wanted to change their lives.',
           'Today’s Gospel (Mk 1:7-11) tells that, coming up out of the water, Jesus saw the heavens torn open and the Spirit descending upon him like a dove, and a voice came: “You are my beloved Son; with you I am well pleased.”',
           'Jesus did not need to be baptized, because he had no sin. He joined the line of sinners to be with us and to sanctify the waters of baptism. Isaiah had announced him as the servant upon whom God puts his Spirit (Is 42:1).',
           'For every Christian, this feast recalls their own baptism: the day God called them “beloved child” too. Saint Peter sums it up in the second reading: Jesus, anointed with the Spirit, “went about doing good” (Acts 10:38).'],
  'facts': ['The Baptism of the Lord ends the Christmas season; Ordinary Time begins the next day.', 'This year the Gospel is from Saint Mark (Mk 1:7-11), with the Father’s voice: “You are my beloved Son.”', 'Saint Gregory Nazianzen preached: “Christ is baptized, let us descend with Him that we may also ascend with Him” (Oration 39, 14).'],
  'book': {'title': 'Oration 39, on the Holy Lights', 'author': 'Saint Gregory Nazianzen, 381', 'quote': 'Christ is baptized, let us descend with Him that we may also ascend with Him.', 'cite': 'Oration 39, 14', 'note': 'The sermon Gregory preached in Constantinople on the feast of the Epiphany in 381. The Church reads it today in the Office of Readings.'},
  'sources': [GR_EN, CAL],
  'nameNote': '“Baptism” comes from the Greek baptízein, “to immerse.”'},
 'short': {
  'it': ('Battesimo del Signore', 'Festa · fine del tempo di Natale', 'Oggi cerca la data del tuo battesimo e ringrazia Dio.', 'Signore Gesù, grazie per il giorno del nostro battesimo: fa’ che viviamo come figli amati. Amen.', '«Tu sei il Figlio mio, l’amato: in te ho posto il mio compiacimento» (Mc 1,11).', 'Vivere da figli amati'),
  'pt': ('Batismo do Senhor', 'Festa · fim do tempo do Natal', 'Hoje procura a data do teu batismo e dá graças a Deus.', 'Senhor Jesus, obrigado pelo dia do nosso batismo: que vivamos como filhos amados. Amém.', '«Tu és o meu Filho muito amado, em ti pus toda a minha complacência» (Mc 1,11).', 'Viver como filhos amados'),
  'fr': ('Baptême du Seigneur', 'Fête · fin du temps de Noël', 'Aujourd’hui, cherche la date de ton baptême et rends grâce.', 'Seigneur Jésus, merci pour le jour de notre baptême : fais que nous vivions en enfants bien-aimés. Amen.', '« Tu es mon Fils bien-aimé ; en toi, je trouve ma joie » (Mc 1,11).', 'Vivre en enfants bien-aimés'),
  'de': ('Taufe des Herrn', 'Fest · Ende der Weihnachtszeit', 'Finde heute das Datum deiner Taufe heraus und danke Gott.', 'Herr Jesus, danke für den Tag unserer Taufe: Lass uns als geliebte Kinder leben. Amen.', '„Du bist mein geliebter Sohn, an dir habe ich Wohlgefallen gefunden“ (Mk 1,11).', 'Als geliebte Kinder leben'),
  'la': ('Baptisma Domini', 'Festum · finis temporis Nativitatis', 'Hodie diem baptismi tui quaere.', 'Domine Iesu, gratias pro baptismo nostro. Amen.', '«Tu es Filius meus dilectus, in te complacui» (Mc 1,11).', 'Ut filii dilecti vivere')},
 'bookShort': ('Oratio XXXIX', 'S. Gregorius Nazianzenus'),
 'namesTitle': {'es': 'Qué significa «Bautismo»', 'la': 'Quid significet «Baptisma»', 'en': 'What “Baptism” means', 'it': 'Che cosa significa «Battesimo»', 'pt': 'O que significa «Batismo»', 'fr': 'Ce que signifie « Baptême »', 'de': 'Was „Taufe“ bedeutet', 'pl': 'Co znaczy „Chrzest”', 'tl': 'Ano ang kahulugan ng «Binyag»', 'sw': 'Maana ya «Ubatizo»'},
 'names': {'la': 'Baptisma', 'es': 'Bautismo', 'it': 'Battesimo', 'pt': 'Batismo', 'fr': 'Baptême', 'en': 'Baptism', 'de': 'Taufe', 'pl': 'Chrzest', 'tl': 'Binyag', 'sw': 'Ubatizo'},
 'feast': k('Domingo 10 de enero de 2027', 'Sunday, January 10, 2027', 'Domenica 10 gennaio 2027', 'Domingo, 10 de janeiro de 2027', 'Dimanche 10 janvier 2027', 'Sonntag, 10. Januar 2027', 'Dominica, die X Ianuarii'),
 'places': [
  {'lat': 31.8370, 'lon': 35.5503, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Río Jordán', 'Juan bautiza a Jesús y se oye la voz del Padre.'), ('en', 'River Jordan', 'John baptizes Jesus and the Father’s voice is heard.'), ('it', 'Fiume Giordano', 'Giovanni battezza Gesù.'), ('pt', 'Rio Jordão', 'João batiza Jesus.'), ('fr', 'Jourdain', 'Jean baptise Jésus.'), ('de', 'Jordan', 'Johannes tauft Jesus.'), ('la', 'Iordanis', 'Ioannes Iesum baptizat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Bautismo del Señor', 'lead': 'La antífona de los tres milagros, el canto del agua bendita y el gran coral de Bach sobre Cristo que llega al Jordán.'},
                'en': {'title': 'Music for the Baptism of the Lord', 'lead': 'The antiphon of the three wonders, the chant of blessed water and Bach’s great chorus on Christ coming to the Jordan.'}},
 'hymns': [
  {'title': 'Tribus miraculis', 'lang': 'la', 'sub': k('Antífona gregoriana de la Epifanía', 'Gregorian antiphon of the Epiphany', 'Antifona gregoriana dell’Epifania', 'Antífona gregoriana da Epifania', 'Antienne grégorienne de l’Épiphanie', 'Gregorianische Antiphon zu Epiphanie', 'Antiphona in Epiphania'),
   'note': k('Une en un solo canto los tres signos con que Jesús se manifiesta: la estrella de los Magos, el agua hecha vino en Caná y el bautismo en el Jordán.', 'It joins in one song the three signs by which Jesus is revealed: the Magi’s star, water made wine at Cana and the baptism in the Jordan.', '', '', '', '', ''),
   'latin': ['Tribus miraculis ornatum diem sanctum colimus:\nhodie stella Magos duxit ad praesepium;\nhodie vinum ex aqua factum est ad nuptias;\nhodie in Iordane a Ioanne Christus baptizari voluit,\nut salvaret nos, alleluia.'],
   'tr': k(['Celebramos un día santo adornado con tres milagros:\nhoy la estrella guió a los Magos al pesebre;\nhoy el agua se convirtió en vino en las bodas;\nhoy Cristo quiso ser bautizado por Juan en el Jordán\npara salvarnos, aleluya.'], ['We keep a holy day adorned with three wonders:\ntoday the star led the Magi to the manger;\ntoday water was made wine at the wedding;\ntoday Christ willed to be baptized by John in the Jordan\nto save us, alleluia.'], [''], [''], [''], [''], ['']),
   'listen': [listen('École grégorienne', 'chant', 'https://www.youtube.com/watch?v=8qsjmKEZb7Q')]},
  {'title': 'Vidi aquam', 'lang': 'la', 'sub': k('Antífona gregoriana de la aspersión', 'Gregorian antiphon for the sprinkling rite', 'Antifona gregoriana dell’aspersione', 'Antífona gregoriana da aspersão', 'Antienne grégorienne de l’aspersion', 'Gregorianische Antiphon zur Besprengung', 'Antiphona ad aspersionem'),
   'note': k('«Vi el agua que brotaba del templo»: el canto que acompaña la aspersión con agua bendita, recuerdo de nuestro bautismo.', '“I saw water flowing from the temple”: the chant that accompanies the sprinkling with holy water, a reminder of our baptism.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=s2wYUuzqPqk')]},
  {'title': 'Christ unser Herr zum Jordan kam · Bach', 'lang': 'de', 'sub': k('Cantata BWV 7, coro inicial, 1724', 'Cantata BWV 7, opening chorus, 1724', 'Cantata BWV 7, coro iniziale', 'Cantata BWV 7, coro inicial', 'Cantate BWV 7, chœur d’ouverture', 'Kantate BWV 7, Eingangschor', 'Cantata BWV 7'),
   'note': k('«Cristo, nuestro Señor, vino al Jordán»: Bach pinta con los violines el movimiento del agua del río.', '“Christ our Lord came to the Jordan”: Bach paints the flowing water of the river with the violins.', '', '', '', '', ''),
   'listen': [listen('Kay Johannsen, Bach-Stiftung', 'choir', 'https://www.youtube.com/watch?v=IjFoo391224')]}],
 'playlistLabel': k('Bautismo del Señor: escucha las tres piezas seguidas', 'Baptism of the Lord: play all three pieces', 'Battesimo del Signore: ascolta tutti i brani', 'Batismo do Senhor: ouve todas as peças', 'Baptême du Seigneur : écoute les trois pièces', 'Taufe des Herrn: alle Stücke anhören', 'Baptisma Domini: omnia audi'),
 'bookDeep': {'links': [GR_ES | {'lang': 'es'}, GR_EN | {'lang': 'en'}, EV | {'lang': 'es'}],
  'es': {'title': 'Sermón 39, de San Gregorio Nacianceno', 'paras': [
   'San Gregorio Nacianceno predicó este sermón en Constantinopla en el año 381, en la fiesta de las santas Luces, como llamaban los cristianos de Oriente a la Epifanía, cuando celebraban sobre todo el bautismo de Cristo.',
   'Gregorio era entonces obispo de Constantinopla, en una ciudad dividida por discusiones sobre la Trinidad. Predicaba a fieles que se preparaban para el bautismo y a otros que lo retrasaban por miedo o por comodidad.',
   'La idea central es que Cristo baja al agua para levantarnos con él: «Cristo es iluminado, dejémonos iluminar junto con él; Cristo se hace bautizar, descendamos al mismo tiempo que él». Lo que él vive, lo vivimos nosotros en el bautismo.',
   'El sermón recorre las purificaciones del Antiguo Testamento, el bautismo de Juan y el de Jesús, y explica por qué el Señor quiso ser bautizado. Termina invitando a vivir como luces en el mundo, purificados por el Espíritu.',
   'Siguen sirviendo dos ideas: que el bautismo no es un trámite del pasado, sino una vida nueva que se renueva cada día; y que, como Jesús en la fila del Jordán, Dios se acerca a nosotros donde estamos.',
   'Encaja con el día de hoy porque es el texto que la Iglesia lee en el Oficio de lectura de esta fiesta. Para un cuarto de hora, léelo despacio y subraya una frase para repetir durante la semana.']},
  'en': {'title': 'Oration 39, by Saint Gregory Nazianzen', 'paras': [
   'Saint Gregory Nazianzen preached this sermon in Constantinople in 381, on the feast of the Holy Lights, as Eastern Christians called the Epiphany, when they celebrated above all the baptism of Christ.',
   'Gregory was then bishop of Constantinople, in a city divided by arguments about the Trinity. He was preaching to believers preparing for baptism and to others who kept delaying it out of fear or comfort.',
   'The central idea is that Christ goes down into the water to raise us with him: “Christ is baptized, let us descend with Him that we may also ascend with Him.” What he lives, we live in baptism.',
   'The sermon goes through the purifications of the Old Testament, the baptism of John and that of Jesus, and explains why the Lord willed to be baptized. It ends by inviting us to live as lights in the world, cleansed by the Spirit.',
   'Two ideas still help: that baptism is not a formality of the past but a new life renewed each day; and that, like Jesus in the line at the Jordan, God comes close to us where we are.',
   'It fits today because it is the text the Church reads in the Office of Readings on this feast. For a quarter of an hour, read it slowly and underline one sentence to repeat during the week.']}}}

if __name__ == '__main__':
    build(D)
