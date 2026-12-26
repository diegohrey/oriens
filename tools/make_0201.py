import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 1 de febrero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-01'}
CE = {'label': 'Catholic Encyclopedia · St. Brigid of Ireland (New Advent)', 'url': 'https://www.newadvent.org/cathen/02784b.htm'}
LB = {'label': 'On the Life of St. Brigit, vida irlandesa antigua, traducción de Whitley Stokes, 1876 (CELT, University College Cork, en inglés)', 'url': 'https://celt.ucc.ie/published/T201010.html'}
LBEN = {'label': 'On the Life of St. Brigit, Old Irish Life, translated by Whitley Stokes, 1876 (CELT, University College Cork)', 'url': LB['url']}

AM = ('Santa Brígida de Kildare, / naciste en Irlanda, / hija de un jefe y de una esclava, / y desde niña diste a los pobres lo que tenías. // '
      'Cuentan que un día batiste la mantequilla, / la repartiste en partes para los apóstoles y para Cristo, / y luego la regalaste toda a los necesitados. // '
      'Bajo un gran roble / fundaste un monasterio, / y aquel lugar se llamó la iglesia del roble, / Kildare. // '
      'Allí recibías a los peregrinos, / a los enfermos / y a los pobres / como si fueran el mismo Cristo. // '
      'Hoy el Evangelio cuenta / que Jesús liberó a un hombre atormentado / y lo mandó a su casa / a contar lo que Dios había hecho por él. // '
      'Señor, / danos un corazón generoso como el de Brígida, / y manos abiertas para los que llegan a nuestra puerta. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'En Irlanda, / en la víspera de Santa Brígida, / muchas familias tejen una cruz con juncos / y la ponen en la casa / para pedir la bendición de Dios. // '
      'Esta noche bendice tu casa con una oración sencilla. / Pide por los que viven contigo / y por el que llegue mañana a tu puerta. // '
      'Y cuéntale a Jesús, / como el hombre del Evangelio, / algo bueno que él hizo hoy por ti. // '
      'Santa Brígida, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Brigid of Kildare, you were born in Ireland, daughter of a chieftain and a slave, and from childhood you gave the poor what you had. They say that one day you churned the butter, divided it into shares for the apostles and for Christ, and then gave it all to the needy. '
         'Under a great oak you founded a monastery, and that place was called the church of the oak, Kildare. There you welcomed pilgrims, the sick and the poor as if they were Christ himself. '
         'Today the Gospel tells how Jesus freed a tormented man and sent him home to tell what God had done for him. Lord, give us a generous heart like Brigid’s, and open hands for those who come to our door. Amen.')

D = {'date': '2027-02-01', 'slug': 'santa-brigida-de-kildare', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Brígida de Kildare', 'title': 'Abadesa, patrona de Irlanda', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la IV semana del tiempo ordinario · el Martirologio recuerda a Santa Brígida, abadesa de Kildare · Heb 11,32-40; Sal 31; Mc 5,1-20',
  'virtue': 'La hospitalidad generosa',
  'gesture': 'Hoy comparte algo tuyo con alguien que lo necesite, sin esperar nada.',
  'life': ['Brígida nació hacia el año 452 en Faughart, cerca de Dundalk, en el este de Irlanda. Su padre, Dubhthach, era un jefe de Leinster, y según varias de sus vidas antiguas su madre era una esclava de su casa. Rechazó varias propuestas de matrimonio para consagrarse a Dios.',
           'Recibió el velo de manos de un obispo, que la tradición llama San Macaille, y se cuenta que San Mel de Ardagh la confirmó como abadesa. Junto a un gran roble fundó un monasterio que se llamó Cill-Dara, «la iglesia del roble», el actual Kildare.',
           'Kildare fue un monasterio doble, de mujeres y de hombres, y Brígida eligió a San Conleth como su pastor. Tuvo una escuela de arte y un taller de copistas, de donde salió el Libro de Kildare, un evangeliario muy elogiado que se perdió en el siglo XVI.',
           'Partió al cielo en Kildare el 1 de febrero de 525. Hacia el año 878 sus restos fueron llevados a Downpatrick y puestos en la tumba de San Patricio y San Columba. Sus vidas antiguas están llenas de relatos difíciles de comprobar, pero todas la recuerdan por su generosidad con los pobres. Es patrona de Irlanda.'],
  'facts': ['Nació hacia el año 452 en Faughart, cerca de Dundalk.', 'Kildare viene de Cill-Dara, «la iglesia del roble».', 'Sus restos fueron llevados a Downpatrick, a la tumba de San Patricio y San Columba.'],
  'book': {'title': 'Vida de Santa Brígida', 'author': 'Vida irlandesa antigua, anónima', 'quote': '', 'cite': '', 'note': 'Una de las vidas medievales de Brígida, llena de relatos sencillos sobre su generosidad, como el de la mantequilla repartida entre los pobres.'},
  'sources': [EV, CE, LB],
  'nameNote': 'El nombre «Brígida» viene del irlandés antiguo Brigit. Su sentido se suele explicar como «la elevada» o «la fuerte».'},
 'en': {'name': 'Saint Brigid of Kildare', 'title': 'Abbess, patroness of Ireland', 'prayer': PR_EN,
  'liturgy': 'Monday of the Fourth Week in Ordinary Time · the Martyrology remembers Saint Brigid, abbess of Kildare · Heb 11:32-40; Ps 31; Mk 5:1-20',
  'virtue': 'Generous hospitality',
  'gesture': 'Today share something of yours with someone who needs it, expecting nothing back.',
  'life': ['Brigid was born around the year 452 at Faughart, near Dundalk, in eastern Ireland. Her father, Dubhthach, was a chieftain of Leinster, and according to several of her ancient lives her mother was a slave in his household. She refused several offers of marriage in order to consecrate herself to God.',
           'She received the veil from a bishop whom tradition calls Saint Macaille, and it is said that Saint Mel of Ardagh confirmed her as abbess. Beside a great oak she founded a monastery called Cill-Dara, “the church of the oak,” today’s Kildare.',
           'Kildare was a double monastery, of women and of men, and Brigid chose Saint Conleth as its pastor. It had a school of art and a scriptorium, from which came the Book of Kildare, a much-praised Gospel book lost in the sixteenth century.',
           'She went to heaven at Kildare on February 1, 525. Around the year 878 her remains were taken to Downpatrick and placed in the tomb of Saint Patrick and Saint Columba. Her ancient lives are full of stories that are hard to verify, but all remember her generosity to the poor. She is a patroness of Ireland.'],
  'facts': ['She was born around the year 452 at Faughart, near Dundalk.', 'Kildare comes from Cill-Dara, “the church of the oak.”', 'Her remains were taken to Downpatrick, to the tomb of Saint Patrick and Saint Columba.'],
  'book': {'title': 'Life of Saint Brigid', 'author': 'Old Irish Life, anonymous', 'quote': '', 'cite': '', 'note': 'One of the medieval lives of Brigid, full of simple stories about her generosity, like the butter shared out among the poor.'},
  'sources': [CE, LBEN],
  'nameNote': 'The name “Brigid” comes from the Old Irish Brigit. Its meaning is usually explained as “the exalted one” or “the strong one.”'},
 'short': {
  'it': ('Santa Brigida di Kildare', 'Badessa, patrona d’Irlanda', 'Oggi condividi qualcosa con chi ne ha bisogno.', 'Santa Brigida, prega per noi. Amen.', 'Fondò il monastero di Kildare, «la chiesa della quercia».', 'L’ospitalità generosa'),
  'pt': ('Santa Brígida de Kildare', 'Abadessa, padroeira da Irlanda', 'Hoje partilha algo com quem precisa.', 'Santa Brígida, roga por nós. Amém.', 'Fundou o mosteiro de Kildare, «a igreja do carvalho».', 'A hospitalidade generosa'),
  'fr': ('Sainte Brigitte de Kildare', 'Abbesse, patronne de l’Irlande', 'Aujourd’hui, partage quelque chose avec qui en a besoin.', 'Sainte Brigitte, prie pour nous. Amen.', 'Elle fonda le monastère de Kildare, « l’église du chêne ».', 'L’hospitalité généreuse'),
  'de': ('Heilige Brigida von Kildare', 'Äbtissin, Patronin Irlands', 'Teile heute etwas mit jemandem, der es braucht.', 'Heilige Brigida, bitte für uns. Amen.', 'Sie gründete das Kloster Kildare, „die Kirche der Eiche“.', 'Großzügige Gastfreundschaft'),
  'la': ('Sancta Brigida Kildariensis', 'Abbatissa', 'Hodie aliquid cum egente communica.', 'Sancta Brigida, ora pro nobis. Amen.', 'Monasterium Cill-Dara, «ecclesiam quercus», condidit.', 'Hospitalitas larga')},
 'bookShort': ('Vita Sanctae Brigidae', 'Anonymus'),
 'names': {'la': 'Brigida', 'es': 'Brígida', 'it': 'Brigida', 'pt': 'Brígida', 'fr': 'Brigitte', 'en': 'Brigid', 'de': 'Brigida', 'pl': 'Brygida', 'tl': 'Brigida', 'sw': 'Brigida'},
 'feast': k('1 de febrero', 'February 1', '1 febbraio', '1 de fevereiro', '1er février', '1. Februar', 'Kalendis Februariis'),
 'places': [
  {'lat': 54.0517, 'lon': -6.3758, 'year': '452', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Faughart', 'Nace cerca de Dundalk.'), ('en', 'Faughart', 'Born near Dundalk.'), ('it', 'Faughart', 'Nasce vicino a Dundalk.'), ('pt', 'Faughart', 'Nasce perto de Dundalk.'), ('fr', 'Faughart', 'Naît près de Dundalk.'), ('de', 'Faughart', 'Geboren bei Dundalk.'), ('la', 'Fochart', 'Nascitur.')]}},
  {'lat': 53.1589, 'lon': -6.9097, 'year': 's. V', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Kildare', 'Funda la iglesia del roble.'), ('en', 'Kildare', 'Founds the church of the oak.'), ('it', 'Kildare', 'Fonda la chiesa della quercia.'), ('pt', 'Kildare', 'Funda a igreja do carvalho.'), ('fr', 'Kildare', 'Fonde l’église du chêne.'), ('de', 'Kildare', 'Gründet die Kirche der Eiche.'), ('la', 'Cill-Dara', 'Ecclesiam quercus condit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Brígida', 'lead': 'Un canto tradicional irlandés en su honor, «Alabo a Brígida»; la coraza de San Patricio, el otro gran santo de Irlanda; y el responsorio de las santas consagradas, «El reino del mundo».'},
                'en': {'title': 'Music for Saint Brigid', 'lead': 'A traditional Irish hymn in her honor, “I praise Brigid”; Saint Patrick’s Breastplate, from Ireland’s other great saint; and the responsory of consecrated women saints, “The kingdom of the world.”'}},
 'hymns': [
  {'title': 'Gabhaim Molta Bríde', 'lang': 'ga', 'sub': k('Canto tradicional irlandés a Santa Brígida', 'Traditional Irish hymn to Saint Brigid', 'Canto tradizionale irlandese', 'Canto tradicional irlandês', 'Chant traditionnel irlandais', 'Traditionelles irisches Lied', 'Cantus Hibernicus'),
   'note': k('«Alabo a Brígida»: un canto en irlandés que la llama perla de Irlanda, cantado por Áine Minogue.', '“I praise Brigid”: a song in Irish that calls her the pearl of Ireland, sung by Áine Minogue.', '', '', '', '', ''),
   'listen': [listen('Áine Minogue', 'voice', 'https://www.youtube.com/watch?v=x_-WtdNS3FE')]},
  {'title': 'St Patrick’s Breastplate', 'lang': 'en', 'sub': k('La coraza de San Patricio', 'Saint Patrick’s Breastplate', 'La corazza di san Patrizio', 'A couraça de São Patrício', 'La cuirasse de saint Patrick', 'Der Brustpanzer des hl. Patrick', 'Lorica Sancti Patricii'),
   'note': k('La oración atribuida a San Patricio, «Cristo conmigo, Cristo delante de mí», cantada por el coro del Keble College de Oxford.', 'The prayer attributed to Saint Patrick, “Christ with me, Christ before me,” sung by the Choir of Keble College, Oxford.', '', '', '', '', ''),
   'listen': [listen('Coro del Keble College, Oxford', 'choir', 'https://www.youtube.com/watch?v=FOtuA7RYO5o')]},
  {'title': 'Regnum mundi', 'lang': 'la', 'sub': k('Responsorio de las santas consagradas', 'Responsory for consecrated women saints', 'Responsorio', 'Responsório', 'Répons', 'Responsorium', 'Responsorium'),
   'note': k('«Desprecié el reino del mundo y todo su adorno por amor de mi Señor Jesucristo»: las palabras que la Iglesia pone en boca de las santas que lo dejaron todo.', '“I have despised the kingdom of the world and all its splendor for love of my Lord Jesus Christ”: the words the Church gives to the holy women who left everything.', '', '', '', '', ''),
   'listen': [listen('Key2Singing', 'choir', 'https://www.youtube.com/watch?v=maiKvshlons')]}],
 'playlistLabel': k('Santa Brígida: escucha las tres piezas seguidas', 'Saint Brigid: play all three pieces', 'Santa Brigida: ascolta tutti i brani', 'Santa Brígida: ouve todas as peças', 'Sainte Brigitte : écoute les trois pièces', 'Heilige Brigida: alle Stücke anhören', 'Sancta Brigida: omnia audi'),
 'bookDeep': {'links': [LB | {'lang': 'en'}, CE | {'lang': 'en'}],
  'es': {'title': 'Vida de Santa Brígida', 'paras': [
   'De Santa Brígida se escribieron varias vidas en la Edad Media, en latín y en irlandés. Una de ellas, en irlandés antiguo, fue traducida al inglés por Whitley Stokes en 1876, y hoy se puede leer gratis en la biblioteca digital de textos irlandeses de la Universidad de Cork.',
   'Hay que leerla como lo que es: una vida de santo de aquella época, escrita para alabar a Dios en ella. Está llena de prodigios y de escenas sencillas que no se pueden comprobar, y la Iglesia no pide creer cada detalle como si fuera historia.',
   'Lo que sí muestra con claridad es cómo la recordaban. Cuenta que, la primera vez que batió la mantequilla, la repartió en doce partes por los apóstoles y una más grande por Cristo, y después lo regaló todo a los pobres.',
   'Cuenta también que en casa de su padre daba a los hambrientos lo que estaba preparado para los invitados, y que repartía el ganado y la comida sin medida. Una y otra vez aparece la misma idea: en el pobre, Brígida veía a Cristo.',
   'La vida recoge además curaciones de enfermos y ciegos, y tantos hechos que el autor dice que no se podrían contar todos. Detrás de esa abundancia está la fama de una mujer que abrió su casa a todos.',
   'Para hoy deja una pregunta sencilla: ¿qué tengo yo que podría repartir? No hace falta un monasterio: basta una mesa, una visita, un rato de escucha.',
   'El texto está en inglés en la página del CELT, de la Universidad de Cork. Se puede leer a trozos, como se leían antes las vidas de los santos.']},
  'en': {'title': 'Life of Saint Brigid', 'paras': [
   'Several lives of Saint Brigid were written in the Middle Ages, in Latin and in Irish. One of them, in Old Irish, was translated into English by Whitley Stokes in 1876, and today it can be read free in the digital library of Irish texts at University College Cork.',
   'It should be read for what it is: a saint’s life of that age, written to praise God in her. It is full of wonders and simple scenes that cannot be verified, and the Church does not ask us to believe every detail as history.',
   'What it does show clearly is how she was remembered. It tells how, the first time she churned butter, she divided it into twelve shares for the apostles and a larger one for Christ, and then gave it all to the poor.',
   'It also tells how in her father’s house she gave the hungry what had been prepared for guests, and shared out cattle and food without measure. Again and again the same idea appears: in the poor, Brigid saw Christ.',
   'The life also records healings of the sick and the blind, and so many deeds that the author says they could not all be told. Behind that abundance lies the fame of a woman who opened her house to all.',
   'For today it leaves a simple question: what do I have that I could share? No monastery is needed: a table, a visit, a while spent listening will do.',
   'The text is in English on the CELT website of University College Cork. It can be read a little at a time, as saints’ lives used to be read.']}}}

if __name__ == '__main__':
    build(D)
