import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 27 de febrero de 2027: sábado de la II semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-27'}
VN = {'label': 'Vatican News · Santo do dia, 27 de fevereiro: São Gregório de Narek (en portugués)', 'url': 'https://www.vaticannews.va/pt/santo-do-dia/02/27/sao-gregorio-de-narek.html'}
VNES = {'label': 'Vatican News · Santos del 27 de febrero: San Gabriel de la Dolorosa y San Gregorio de Narek', 'url': 'https://www.vaticannews.va/es/santos/02/27.html'}
DM = {'label': 'Juan Pablo II · Dives in misericordia, encíclica sobre la misericordia divina, 30 de noviembre de 1980 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_30111980_dives-in-misericordia.html'}
DMEN = {'label': 'John Paul II · Dives in misericordia, encyclical on the mercy of God, November 30, 1980 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_30111980_dives-in-misericordia.html'}

AM = ('San Gregorio de Narek, / monje y poeta de Armenia, / doctor de la Iglesia. / En tu monasterio, junto al lago Van, / escribiste un libro de oraciones / que habla con Dios desde lo hondo del corazón. // '
      'Te reconocías pecador, / pero nunca dejaste de confiar en la misericordia. / Y rezabas incluso por los que te hacían sufrir: / no los destruyas, Señor, / transfórmalos. // '
      'Hoy Jesús nos cuenta / la parábola del hijo que vuelve a casa, / y del padre que lo ve de lejos, / corre a abrazarlo / y hace fiesta, / porque estaba perdido / y lo ha encontrado. // '
      'Señor, / que no tengamos miedo de volver a ti. / Danos un corazón de hijo / y un corazón de padre para perdonar. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El profeta Miqueas dice hoy: / ¿qué Dios hay como tú, / que perdona el pecado / y se complace en la misericordia? / Arrojarás al fondo del mar todos nuestros pecados. // '
      'Esta noche, / antes de dormir, / vuelve a casa como el hijo de la parábola. / Dile al Padre lo que pesa en tu corazón, / y déjate abrazar. / Él te espera con los brazos abiertos. // '
      'San Gregorio de Narek, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Gregory of Narek, monk and poet of Armenia, Doctor of the Church. In your monastery near Lake Van you wrote a book of prayers that speaks with God from the depths of the heart. You knew yourself a sinner, but never stopped trusting in mercy. And you prayed even for those who made you suffer: do not destroy them, Lord, transform them. '
         'Today Jesus tells us the parable of the son who comes home, and of the father who sees him from afar, runs to embrace him and throws a feast, because he was lost and is found. '
         'Lord, may we not be afraid to come back to you. Give us the heart of a son and the heart of a father, to forgive. Amen.')

D = {'date': '2027-02-27', 'slug': 'san-gregorio-de-narek', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Gregorio de Narek', 'title': 'Monje, poeta y doctor de la Iglesia', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la II semana de Cuaresma · Conmemoración de San Gregorio de Narek, abad y doctor de la Iglesia · Miq 7,14-15.18-20; Sal 103; Lc 15,1-3.11-32',
  'virtue': 'La confianza en la misericordia',
  'gesture': 'Hoy da el primer paso para reconciliarte con alguien.',
  'life': ['Gregorio nació hacia el año 950 en Vaspurakan, una región de la Armenia histórica, en una familia de hombres de letras. Su madre partió al cielo cuando él era pequeño, y su padre, Khosrov, llegó a ser arzobispo. Confió la educación del niño a un tío, Ananías, abad del monasterio de Narek, una escuela famosa por el estudio de la Biblia y de los Padres de la Iglesia.',
           'En Narek Gregorio estudió la Escritura, los poetas y los filósofos, fue ordenado sacerdote y vivió como monje. Escribió un comentario al Cantar de los Cantares, himnos y odas para las fiestas de la Iglesia armenia.',
           'Al final de su vida escribió su gran obra, el Libro de las Lamentaciones: noventa y cinco oraciones en forma de diálogo con Dios, en las que el orante se reconoce pecador y se abandona a la misericordia. En Armenia es tan querido que durante siglos los niños lo leían después de aprender el alfabeto. Partió al cielo en Narek hacia el año 1010.',
           'Es venerado por la Iglesia apostólica armenia y por la Iglesia católica. El 12 de abril de 2015 el papa Francisco lo proclamó doctor de la Iglesia, y en 2021 su memoria se incluyó en el calendario romano el 27 de febrero.'],
  'facts': ['Su Libro de las Lamentaciones tiene noventa y cinco oraciones.', 'En Armenia los niños lo leían después de aprender el alfabeto.', 'Es el primer armenio proclamado doctor de la Iglesia.'],
  'book': {'title': 'Dives in misericordia', 'author': 'Juan Pablo II, 1980', 'quote': 'El padre del hijo pródigo es fiel a su paternidad, fiel al amor que desde siempre sentía por su hijo.', 'cite': 'Dives in misericordia, 6', 'note': 'La encíclica de Juan Pablo II sobre la misericordia de Dios, con un capítulo entero sobre la parábola del hijo pródigo.'},
  'sources': [EV, VNES, VN, DM],
  'nameNote': '«Gregorio» viene del griego y significa «el que vela, el que está despierto». En armenio se dice Grigor Narekatsi.'},
 'en': {'name': 'Saint Gregory of Narek', 'title': 'Monk, poet and Doctor of the Church', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Second Week of Lent · Commemoration of Saint Gregory of Narek, abbot and Doctor of the Church · Mi 7:14-15, 18-20; Ps 103; Lk 15:1-3, 11-32',
  'virtue': 'Trust in mercy',
  'gesture': 'Today take the first step toward making peace with someone.',
  'life': ['Gregory was born around the year 950 in Vaspurakan, a region of historic Armenia, into a family of scholars. His mother went to heaven when he was small, and his father, Khosrov, became an archbishop. He entrusted the boy’s education to an uncle, Ananias, abbot of the monastery of Narek, a school famous for the study of the Bible and the Fathers of the Church.',
           'At Narek Gregory studied Scripture, the poets and the philosophers, was ordained a priest and lived as a monk. He wrote a commentary on the Song of Songs, and hymns and odes for the feasts of the Armenian Church.',
           'At the end of his life he wrote his great work, the Book of Lamentations: ninety-five prayers in the form of a dialogue with God, in which the one praying acknowledges himself a sinner and surrenders to mercy. In Armenia it is so beloved that for centuries children read it after learning the alphabet. He went to heaven at Narek around the year 1010.',
           'He is venerated by the Armenian Apostolic Church and by the Catholic Church. On April 12, 2015, Pope Francis proclaimed him a Doctor of the Church, and in 2021 his memorial was added to the Roman calendar on February 27.'],
  'facts': ['His Book of Lamentations has ninety-five prayers.', 'In Armenia children read it after learning the alphabet.', 'He is the first Armenian proclaimed a Doctor of the Church.'],
  'book': {'title': 'Dives in misericordia', 'author': 'John Paul II, 1980', 'quote': '', 'cite': '', 'note': 'John Paul II’s encyclical on God’s mercy, with a whole chapter on the parable of the prodigal son.'},
  'sources': [VN, DMEN],
  'nameNote': '“Gregory” comes from Greek and means “watchful, awake.” In Armenian he is Grigor Narekatsi.'},
 'short': {
  'it': ('San Gregorio di Narek', 'Monaco, poeta e dottore della Chiesa', 'Oggi fai il primo passo per riconciliarti con qualcuno.', 'San Gregorio di Narek, prega per noi. Amen.', 'Il poeta armeno della misericordia.', 'La fiducia nella misericordia'),
  'pt': ('São Gregório de Narek', 'Monge, poeta e doutor da Igreja', 'Hoje dá o primeiro passo para te reconciliares com alguém.', 'São Gregório de Narek, rogai por nós. Amém.', 'O poeta arménio da misericórdia.', 'A confiança na misericórdia'),
  'fr': ('Saint Grégoire de Narek', 'Moine, poète et docteur de l’Église', 'Aujourd’hui, fais le premier pas pour te réconcilier avec quelqu’un.', 'Saint Grégoire de Narek, prie pour nous. Amen.', 'Le poète arménien de la miséricorde.', 'La confiance en la miséricorde'),
  'de': ('Heiliger Gregor von Narek', 'Mönch, Dichter und Kirchenlehrer', 'Mach heute den ersten Schritt zur Versöhnung mit jemandem.', 'Heiliger Gregor von Narek, bitte für uns. Amen.', 'Der armenische Dichter der Barmherzigkeit.', 'Vertrauen auf die Barmherzigkeit'),
  'la': ('Sanctus Gregorius Narecensis', 'Monachus, poeta et Ecclesiae doctor', 'Hodie primum gradum ad reconciliationem fac.', 'Sancte Gregori, ora pro nobis. Amen.', 'Poeta Armenius misericordiae.', 'Fiducia in misericordia')},
 'bookShort': ('Dives in misericordia', 'Ioannes Paulus II'),
 'names': {'la': 'Gregorius', 'es': 'Gregorio', 'it': 'Gregorio', 'pt': 'Gregório', 'fr': 'Grégoire', 'en': 'Gregory', 'de': 'Gregor', 'pl': 'Grzegorz', 'tl': 'Gregorio', 'sw': 'Gregori'},
 'feast': k('27 de febrero', 'February 27', '27 febbraio', '27 de fevereiro', '27 février', '27. Februar', 'III Kalendas Martias'),
 'places': [
  {'lat': 38.3200, 'lon': 43.3200, 'year': '1010', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Narek, junto al lago Van', 'Su monasterio; allí partió al cielo.'), ('en', 'Narek, near Lake Van', 'His monastery; he went to heaven here.'), ('it', 'Narek', 'Il suo monastero.'), ('pt', 'Narek', 'O seu mosteiro.'), ('fr', 'Narek', 'Son monastère.'), ('de', 'Narek', 'Sein Kloster.'), ('la', 'Narek', 'Monasterium eius.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Gregorio de Narek', 'lead': '«Havun havun», un canto del propio Gregorio sobre la mañana de la Resurrección, el Padrenuestro armenio, «Hayr mer», en la música de Komitas, y el canto de Taizé sobre el salmo 103 del día, «Bendice, alma mía, al Señor».'},
                'en': {'title': 'Music for Saint Gregory of Narek', 'lead': '“Havun havun,” a song by Gregory himself on the morning of the Resurrection, the Armenian Our Father, “Hayr mer,” set by Komitas, and the Taizé song on the day’s Psalm 103, “Bless the Lord, my soul.”'}},
 'hymns': [
  {'title': 'Havun havun · Grigor Narekatsi', 'lang': 'hy', 'sub': k('Canto de San Gregorio de Narek', 'Song by Saint Gregory of Narek', 'Canto di san Gregorio di Narek', 'Canto de São Gregório de Narek', 'Chant de saint Grégoire de Narek', 'Gesang des heiligen Gregor von Narek', 'Canticum'),
   'note': k('Uno de los cantos que escribió Gregorio: el pájaro que anuncia la mañana y la luz de la Resurrección.', 'One of the songs Gregory wrote: the bird that announces the morning and the light of the Resurrection.', '', '', '', '', ''),
   'listen': [listen('Coro Nacional de Cámara de Armenia', 'choir', 'https://www.youtube.com/watch?v=0CCKqohToZo')]},
  {'title': 'Hayr mer · Komitas', 'lang': 'hy', 'sub': k('El Padrenuestro en armenio', 'The Our Father in Armenian', 'Il Padre nostro in armeno', 'O Pai-nosso em arménio', 'Le Notre Père en arménien', 'Das Vaterunser auf Armenisch', 'Pater noster Armenice'),
   'note': k('El Padrenuestro de la liturgia armenia, en la música del sacerdote y compositor Komitas: hoy rezamos al Padre de la parábola, que espera al hijo.', 'The Our Father of the Armenian liturgy, set by the priest and composer Komitas: today we pray to the Father of the parable, who waits for his son.', '', '', '', '', ''),
   'listen': [listen('Coro de Cámara del Estado de Ereván', 'choir', 'https://www.youtube.com/watch?v=-wI28NPyOpM')]},
  {'title': 'Bless the Lord, my soul · Taizé', 'lang': 'en', 'sub': k('Salmo 103, canto de Taizé', 'Psalm 103, Taizé chant', 'Salmo 103, canto di Taizé', 'Salmo 103, canto de Taizé', 'Psaume 103, chant de Taizé', 'Psalm 103, Gesang aus Taizé', 'Psalmus CII'),
   'note': k('«Bendice, alma mía, al Señor, que perdona todas tus culpas»: el salmo responsorial de hoy, en un canto sencillo de Taizé.', '“Bless the Lord, my soul, who forgives all your guilt”: today’s responsorial psalm, in a simple Taizé chant.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=gNFiJ0llxgQ')]}],
 'playlistLabel': k('San Gregorio de Narek: escucha las tres piezas seguidas', 'Saint Gregory of Narek: play all three pieces', 'San Gregorio di Narek: ascolta tutti i brani', 'São Gregório de Narek: ouve todas as peças', 'Saint Grégoire de Narek : écoute les trois pièces', 'Heiliger Gregor von Narek: alle Stücke anhören', 'Sanctus Gregorius Narecensis: omnia audi'),
 'bookDeep': {'links': [DM | {'lang': 'es'}, DMEN | {'lang': 'en'}],
  'es': {'title': 'Dives in misericordia', 'paras': [
   'El 30 de noviembre de 1980, primer domingo de Adviento, San Juan Pablo II publicó su segunda encíclica, dedicada a Dios rico en misericordia. Su título viene de la carta a los Efesios.',
   'Tiene siete capítulos. El primero, «Quien me ve a mí, ve al Padre», presenta a Jesús como el rostro de la misericordia del Padre. Los siguientes recorren el mensaje de Jesús y el Antiguo Testamento, donde Dios se muestra fiel y compasivo con su pueblo.',
   'El capítulo cuarto está dedicado entero a la parábola del hijo pródigo, el Evangelio de hoy. El Papa mira al hijo que malgasta la herencia y pierde su dignidad, y al padre que lo espera. Dice que el padre del hijo pródigo es fiel a su paternidad, fiel al amor que desde siempre sentía por su hijo.',
   'Explica que la misericordia no humilla: devuelve al hijo su dignidad. El hijo descubre que, aunque él dejó de comportarse como hijo, el padre nunca dejó de ser padre.',
   'Los últimos capítulos hablan del misterio pascual como revelación plena de la misericordia, de María como Madre de misericordia, y de la misión de la Iglesia de anunciarla y practicarla.',
   'San Gregorio de Narek, con sus oraciones de pecador que confía, es como un comentario poético de esta encíclica.',
   'La encíclica está gratis en la página del Vaticano. El capítulo sobre el hijo pródigo se lee en quince minutos.']},
  'en': {'title': 'Dives in misericordia', 'paras': [
   'On November 30, 1980, the First Sunday of Advent, Saint John Paul II published his second encyclical, devoted to God rich in mercy. Its title comes from the letter to the Ephesians.',
   'It has seven chapters. The first, “He who sees me sees the Father,” presents Jesus as the face of the Father’s mercy. The following ones go through Jesus’ message and the Old Testament, where God shows himself faithful and compassionate to his people.',
   'The fourth chapter is devoted entirely to the parable of the prodigal son, today’s Gospel. The Pope looks at the son who squanders his inheritance and loses his dignity, and at the father who waits for him. He says the father of the prodigal son is faithful to his fatherhood, faithful to the love he had always lavished on his son.',
   'He explains that mercy does not humiliate: it restores the son’s dignity. The son discovers that, although he stopped behaving as a son, the father never stopped being a father.',
   'The last chapters speak of the paschal mystery as the full revelation of mercy, of Mary as Mother of mercy, and of the Church’s mission to proclaim and practice it.',
   'Saint Gregory of Narek, with his prayers of a sinner who trusts, is like a poetic commentary on this encyclical.',
   'The encyclical is free on the Vatican website, in English and Spanish. The chapter on the prodigal son can be read in fifteen minutes.']}}}

if __name__ == '__main__':
    build(D)
