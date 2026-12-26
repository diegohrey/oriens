import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 17 de marzo de 2027: miércoles de la V semana de Cuaresma, San Patricio', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-17'}
VN = {'label': 'Vatican News · San Patricio, 17 de marzo', 'url': 'https://www.vaticannews.va/es/santos/03/17.html'}
RIA = {'label': 'Royal Irish Academy · La Confesión de San Patricio, gratis y en varias lenguas en confessio.ie', 'url': 'https://www.ria.ie/node/101302'}
CF = {'label': 'Saint Patrick’s Confessio · Royal Irish Academy (confessio.ie)', 'url': 'https://confessio.ie/etexts/confessio_verse'}

AM = ('San Patricio, / hijo de un diácono y nieto de un sacerdote, / a los dieciséis años te llevaron cautivo a Irlanda. / Allí, cuidando ovejas, / aprendiste a rezar: / hasta cien veces en el día / y otras tantas en la noche. // '
      'Después de seis años escapaste, / y ya libre, en tu tierra, / soñaste que el pueblo de Irlanda te llamaba: / te rogamos, muchacho santo, / ven a caminar otra vez entre nosotros. // '
      'Y volviste, / ya no como esclavo, / sino como obispo y pastor, / a anunciar a Cristo al pueblo que te había tenido cautivo. // '
      'Hoy Jesús nos dice: / la verdad os hará libres. // '
      'Señor, / que nuestra fe sea tan fuerte / como la de San Patricio. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche, / antes de dormir, / reza como San Patricio: / Cristo conmigo, Cristo delante de mí, / Cristo detrás de mí, Cristo dentro de mí, / Cristo debajo de mí, Cristo encima de mí. // '
      'Y bendice a Dios / como los tres jóvenes en el horno: / bendito eres, Señor, Dios de nuestros padres. // '
      'San Patricio, / ruega por Irlanda / y por todos los que anuncian el Evangelio con valentía. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Patrick, son of a deacon and grandson of a priest, at sixteen you were taken captive to Ireland. There, tending sheep, you learned to pray: up to a hundred times by day and as many by night. After six years you escaped, and free again in your homeland, you dreamed that the people of Ireland were calling you: we beg you, holy boy, come and walk among us once more. '
         'And you went back, no longer as a slave but as bishop and shepherd, to proclaim Christ to the people who had held you captive. Today Jesus tells us: the truth will set you free. Lord, may our faith be as strong as Saint Patrick’s. Amen.')

D = {'date': '2027-03-17', 'slug': 'san-patricio', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Patricio', 'title': 'Obispo y apóstol de Irlanda', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la V semana de Cuaresma · Conmemoración de San Patricio, obispo · Dn 3,14-20.91-92.95; Cántico Dn 3,52-56; Jn 8,31-42',
  'virtue': 'La fe que vence el miedo',
  'gesture': 'Hoy reza despacio: «Cristo conmigo, Cristo delante de mí».',
  'life': ['Patricio vivió en el siglo V. Él mismo cuenta su historia en su «Confesión»: su padre, Calpornio, era diácono, y su abuelo, Potito, sacerdote, en un lugar de Britania llamado Bannavem Taburniae. A los dieciséis años se lo llevaron cautivo a Irlanda.',
           'Allí trabajó como pastor de ovejas, y en la soledad se volvió hacia Dios: cuenta que rezaba hasta cien veces en el día y otras tantas en la noche. Después de seis años oyó una voz que le decía que su barco estaba listo, huyó y, tras muchas dificultades, volvió a su tierra.',
           'Ya en Britania, tuvo un sueño: un hombre llamado Victorico le traía cartas de Irlanda, y una empezaba con las palabras «la voz de los irlandeses». Oyó entonces que le decían: te rogamos, muchacho santo, ven a caminar otra vez entre nosotros. Con los años volvió a Irlanda como obispo, y pasó el resto de su vida anunciando el Evangelio a ese pueblo.',
           'Ya anciano escribió su «Confesión», donde se llama a sí mismo «Patricio, pecador». Según la tradición, explicaba la Santísima Trinidad con una hoja de trébol y partió al cielo un 17 de marzo. Es el patrono de Irlanda.'],
  'facts': ['Fue llevado cautivo a Irlanda a los dieciséis años.', 'Escribió una «Confesión» que todavía se conserva.', 'Es el patrono de Irlanda.'],
  'book': {'title': 'La Confesión de San Patricio', 'author': 'San Patricio, siglo V', 'quote': 'Me llamo Patricio, pecador, el más rústico y el más pequeño de todos los fieles.', 'cite': 'Confesión, 1 (en paráfrasis)', 'note': 'La autobiografía espiritual de San Patricio, escrita por él mismo, gratis en confessio.ie en varias lenguas.'},
  'sources': [EV, VN, RIA],
  'nameNote': '«Patricio» viene del latín patricius, «noble», de la clase de los patricios de Roma.'},
 'en': {'name': 'Saint Patrick', 'title': 'Bishop and apostle of Ireland', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Fifth Week of Lent · Commemoration of Saint Patrick, bishop · Dn 3:14-20, 91-92, 95; Canticle Dn 3:52-56; Jn 8:31-42',
  'virtue': 'Faith that overcomes fear',
  'gesture': 'Today pray slowly: “Christ with me, Christ before me.”',
  'life': ['Patrick lived in the fifth century. He tells his own story in his “Confession”: his father, Calpornius, was a deacon, and his grandfather, Potitus, a priest, at a place in Britain called Bannavem Taburniae. At sixteen he was taken captive to Ireland.',
           'There he worked as a shepherd, and in solitude he turned to God: he says he prayed up to a hundred times by day and as many by night. After six years he heard a voice telling him his ship was ready, fled and, after many hardships, returned home.',
           'Back in Britain, he had a dream: a man named Victoricus brought him letters from Ireland, and one began with the words “the voice of the Irish.” Then he heard them say: we beg you, holy boy, come and walk among us once more. In time he returned to Ireland as bishop, and spent the rest of his life proclaiming the Gospel to that people.',
           'As an old man he wrote his “Confession,” where he calls himself “Patrick, a sinner.” According to tradition, he explained the Holy Trinity with a shamrock and went to heaven on a March 17. He is the patron of Ireland.'],
  'facts': ['He was taken captive to Ireland at sixteen.', 'He wrote a “Confession” that still survives.', 'He is the patron of Ireland.'],
  'book': {'title': 'The Confession of Saint Patrick', 'author': 'Saint Patrick, 5th century', 'quote': '', 'cite': '', 'note': 'Saint Patrick’s spiritual autobiography, written by himself, free at confessio.ie in several languages.'},
  'sources': [CF, RIA],
  'nameNote': '“Patrick” comes from the Latin patricius, “noble,” of the patrician class of Rome.'},
 'short': {
  'it': ('San Patrizio', 'Vescovo e apostolo dell’Irlanda', 'Oggi prega piano: «Cristo con me, Cristo davanti a me».', 'San Patrizio, prega per noi. Amen.', 'Da schiavo ad apostolo dell’Irlanda.', 'La fede che vince la paura'),
  'pt': ('São Patrício', 'Bispo e apóstolo da Irlanda', 'Hoje reza devagar: «Cristo comigo, Cristo diante de mim».', 'São Patrício, rogai por nós. Amém.', 'De escravo a apóstolo da Irlanda.', 'A fé que vence o medo'),
  'fr': ('Saint Patrick', 'Évêque et apôtre de l’Irlande', 'Aujourd’hui, prie lentement : « Christ avec moi, Christ devant moi ».', 'Saint Patrick, prie pour nous. Amen.', 'D’esclave à apôtre de l’Irlande.', 'La foi qui vainc la peur'),
  'de': ('Heiliger Patrick', 'Bischof und Apostel Irlands', 'Bete heute langsam: „Christus mit mir, Christus vor mir.“', 'Heiliger Patrick, bitte für uns. Amen.', 'Vom Sklaven zum Apostel Irlands.', 'Glaube, der die Angst besiegt'),
  'la': ('Sanctus Patricius', 'Episcopus et apostolus Hiberniae', 'Hodie lente ora: «Christus mecum, Christus ante me».', 'Sancte Patrici, ora pro nobis. Amen.', 'Servus factus apostolus Hiberniae.', 'Fides quae timorem vincit')},
 'bookShort': ('Confessio', 'Patricius'),
 'names': {'la': 'Patricius', 'es': 'Patricio', 'it': 'Patrizio', 'pt': 'Patrício', 'fr': 'Patrick', 'en': 'Patrick', 'de': 'Patrick', 'pl': 'Patryk', 'tl': 'Patricio', 'sw': 'Patrisi'},
 'feast': k('17 de marzo', 'March 17', '17 marzo', '17 de março', '17 mars', '17. März', 'XVI Kalendas Apriles'),
 'places': [
  {'lat': 54.3503, 'lon': -6.6528, 'year': '450', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Armagh', 'La sede que la tradición une a San Patricio.'), ('en', 'Armagh', 'The see tradition links to Saint Patrick.'), ('it', 'Armagh', 'Sede patriziana.'), ('pt', 'Armagh', 'Sé de São Patrício.'), ('fr', 'Armagh', 'Siège de saint Patrick.'), ('de', 'Armagh', 'Bischofssitz.'), ('la', 'Ardmacha', 'Sedes.')]}},
  {'lat': 54.3297, 'lon': -5.7155, 'year': '461', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Downpatrick', 'Según la tradición, su sepulcro.'), ('en', 'Downpatrick', 'His grave, by tradition.'), ('it', 'Downpatrick', 'Sepolcro, secondo la tradizione.'), ('pt', 'Downpatrick', 'Sepulcro, segundo a tradição.'), ('fr', 'Downpatrick', 'Tombeau, selon la tradition.'), ('de', 'Downpatrick', 'Grab, nach der Überlieferung.'), ('la', 'Dunum', 'Sepulcrum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Patricio', 'lead': 'La «Coraza de San Patricio», la oración que la tradición le atribuye, el himno irlandés «Be Thou My Vision», sobre un poema antiguo, y el himno popular «Hail Glorious Saint Patrick», que cantan las parroquias el día de su fiesta.'},
                'en': {'title': 'Music for Saint Patrick', 'lead': '“Saint Patrick’s Breastplate,” the prayer tradition attributes to him, the Irish hymn “Be Thou My Vision,” on an ancient poem, and the popular hymn “Hail Glorious Saint Patrick,” sung by parishes on his feast.'}},
 'hymns': [
  {'title': 'St Patrick’s Breastplate', 'lang': 'en', 'sub': k('La coraza de San Patricio', 'Saint Patrick’s Breastplate', 'La corazza di san Patrizio', 'A couraça de São Patrício', 'La cuirasse de saint Patrick', 'Der Brustpanzer des heiligen Patrick', 'Lorica Sancti Patricii'),
   'note': k('«Cristo conmigo, Cristo delante de mí, Cristo detrás de mí»: la oración que, según la tradición, rezaba San Patricio.', '“Christ with me, Christ before me, Christ behind me”: the prayer that, by tradition, Saint Patrick prayed.', '', '', '', '', ''),
   'listen': [listen('Coro del Keble College, Oxford', 'choir', 'https://www.youtube.com/watch?v=FOtuA7RYO5o')]},
  {'title': 'Be Thou My Vision', 'lang': 'en', 'sub': k('Himno sobre un antiguo poema irlandés', 'Hymn on an ancient Irish poem', 'Inno su un antico poema irlandese', 'Hino sobre um antigo poema irlandês', 'Hymne sur un ancien poème irlandais', 'Hymnus nach einem altirischen Gedicht', 'Hymnus Hibernicus'),
   'note': k('«Sé tú mi visión, Señor de mi corazón»: la fe de los irlandeses que Patricio llevó a Cristo.', '“Be thou my vision, O Lord of my heart”: the faith of the Irish people Patrick brought to Christ.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Salisbury', 'choir', 'https://www.youtube.com/watch?v=8v8FnoHbDgY')]},
  {'title': 'Hail Glorious Saint Patrick', 'lang': 'en', 'sub': k('Himno popular de su fiesta', 'Popular hymn for his feast', 'Inno popolare', 'Hino popular', 'Hymne populaire', 'Volkstümlicher Hymnus', 'Hymnus popularis'),
   'note': k('«Salve, glorioso San Patricio, amado santo de nuestra isla»: el canto de las parroquias el 17 de marzo.', '“Hail, glorious Saint Patrick, dear saint of our isle”: the parishes’ song on March 17.', '', '', '', '', ''),
   'listen': [listen('Parroquia de San José, Bracknell', 'choir', 'https://www.youtube.com/watch?v=TVkTPbWAQ1Y')]}],
 'playlistLabel': k('San Patricio: escucha las tres piezas seguidas', 'Saint Patrick: play all three pieces', 'San Patrizio: ascolta tutti i brani', 'São Patrício: ouve todas as peças', 'Saint Patrick : écoute les trois pièces', 'Heiliger Patrick: alle Stücke anhören', 'Sanctus Patricius: omnia audi'),
 'bookDeep': {'links': [RIA | {'lang': 'es'}, CF | {'lang': 'en'}],
  'es': {'title': 'La Confesión de San Patricio', 'paras': [
   'La «Confesión» es uno de los muy pocos textos escritos por un santo misionero del primer milenio que conservamos. San Patricio la escribió ya anciano, para dar gracias a Dios y para defenderse de quienes lo criticaban.',
   'Empieza presentándose con humildad: se llama Patricio, pecador, hombre sencillo de campo, el más pequeño de todos los creyentes, despreciado por muchos.',
   'Después cuenta su cautiverio en Irlanda, cuando tenía unos dieciséis años, y cómo allí, cuidando ovejas, el amor de Dios fue creciendo en él, hasta rezar cien veces al día.',
   'Narra su huida, el barco que lo esperaba lejos de donde trabajaba, y el sueño en el que los irlandeses le pedían que volviera a caminar entre ellos.',
   'La última parte es una gran acción de gracias por la misión: miles de personas bautizadas en una tierra que no conocía a Cristo, y la certeza de que todo fue obra de Dios.',
   'Es un texto breve y muy personal, lleno de citas de la Biblia. La Real Academia Irlandesa lo ofrece gratis en confessio.ie, en varias lenguas, junto con una explicación de qué es historia y qué es leyenda.',
   'Se lee entero en menos de una hora.']},
  'en': {'title': 'The Confession of Saint Patrick', 'paras': [
   'The “Confession” is one of the very few texts written by a missionary saint of the first millennium that we still have. Saint Patrick wrote it in old age, to thank God and to answer those who criticized him.',
   'It begins with a humble self-introduction: his name is Patrick, a sinner, a simple country person, the least of all believers, looked down upon by many.',
   'Then he tells of his captivity in Ireland, when he was about sixteen, and how there, tending sheep, God’s love grew in him, until he prayed a hundred times a day.',
   'He recounts his escape, the ship waiting far from where he worked, and the dream in which the Irish asked him to come and walk among them again.',
   'The last part is a great thanksgiving for the mission: thousands baptized in a land that did not know Christ, and the certainty that it was all God’s work.',
   'It is a short and very personal text, full of quotations from the Bible. The Royal Irish Academy offers it free at confessio.ie, in several languages, together with an explanation of what is history and what is legend.',
   'It can be read whole in less than an hour.']}}}

if __name__ == '__main__':
    build(D)
