import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 13 de junio de 2027: XI domingo del tiempo ordinario', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-13'}
VN = {'label': 'Vatican News · Santos del 13 de junio: San Antonio de Padua, presbítero y doctor de la Iglesia', 'url': 'https://www.vaticannews.va/es/santos/06/13.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 10 de febrero de 2010: San Antonio de Padua (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20100210.html'}
BXEN = {'label': 'Benedict XVI · General Audience, February 10, 2010: Saint Anthony of Padua (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2010/documents/hf_ben-xvi_aud_20100210.html'}

AM = ('Señor Jesús, / hoy nos cuentas que el reino de Dios / se parece a un hombre que echa la semilla en la tierra. / Él duerme de noche y se levanta de mañana, / y la semilla germina y va creciendo, / sin que él sepa cómo. / La tierra va dando fruto por sí sola: / primero el tallo, luego la espiga, / después el grano. / Y nos dices también que el reino de Dios / es como un grano de mostaza, / la más pequeña de las semillas, / que crece y se hace más alta que las demás hortalizas, / y los pájaros anidan a su sombra. // '
      'Señor, / siembra hoy tu palabra en mí / y hazla crecer, / aunque yo no sepa cómo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / es bueno dar gracias al Señor. // '
      'Hoy es el undécimo domingo del tiempo ordinario, / y recordamos también a San Antonio de Padua, / uno de los santos más queridos de la Iglesia. / Nació en Lisboa, se hizo franciscano / y predicó el Evangelio en Italia y en Francia. / Muchos le piden ayuda / cuando buscan algo que han perdido. // '
      'Esta noche, / antes de dormir, / da gracias a Dios por lo que creció hoy en ti. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us that the kingdom of God is as if a man were to scatter seed on the land. He would sleep and rise night and day, and the seed would sprout and grow, he knows not how. Of its own accord the land yields fruit: first the blade, then the ear, then the full grain. And you tell us also that the kingdom of God is like a mustard seed, the smallest of all seeds, which springs up and becomes the largest of plants, and the birds of the sky dwell in its shade. '
         'Lord, sow your word in me today and make it grow, even though I do not know how. Amen.')

D = {'date': '2027-06-13', 'slug': 'xi-domingo-del-tiempo-ordinario', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'XI domingo del tiempo ordinario', 'title': 'La semilla que crece sola', 'am': AM, 'pm': PM,
  'liturgy': 'XI domingo del tiempo ordinario · Ez 17,22-24; Sal 91; 2 Cor 5,6-10; Mc 4,26-34',
  'virtue': 'Paciencia',
  'gesture': 'Hoy siembra algo bueno sin esperar ver el fruto.',
  'life': ['Este es el undécimo domingo del tiempo ordinario, del año B. El Evangelio de San Marcos trae dos parábolas del Reino: la semilla que crece sola mientras el sembrador duerme, y el grano de mostaza, pequeño al principio y grande al final.',
           'La primera lectura, del profeta Ezequiel, tiene la misma imagen: Dios toma una ramita de un cedro alto y la planta en un monte, y se hace un cedro magnífico. El Reino empieza pequeño, pero es Dios quien lo hace crecer.',
           'Este año el 13 de junio cae en domingo, y la memoria de San Antonio de Padua cede el paso. Antonio nació en Lisboa hacia 1195 y se llamaba Fernando. Fue canónigo agustino en Coimbra, y en 1220, al ver los restos de cinco franciscanos martirizados en Marruecos, se hizo franciscano y tomó el nombre de Antonio.',
           'Quiso ir a Marruecos, pero una enfermedad lo llevó a Italia. Allí se reveló como un gran predicador, en Italia y en Francia. Partió a la casa del Padre cerca de Padua el 13 de junio de 1231. Fue canonizado al año siguiente, y Pío XII lo declaró doctor de la Iglesia, el doctor evangélico.'],
  'facts': ['El Evangelio trae la parábola del grano de mostaza.', 'San Antonio nació en Lisboa y se hizo franciscano.', 'Pío XII lo declaró doctor evangélico en 1946.'],
  'book': {'title': 'Catequesis sobre San Antonio de Padua', 'author': 'Benedicto XVI, 2010', 'quote': 'Se trata de uno de los santos más populares de toda la Iglesia católica.', 'cite': 'Audiencia general del 10 de febrero de 2010', 'note': 'Benedicto XVI presenta la vida y la predicación de San Antonio, el doctor evangélico.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Antonio viene del latín «Antonius», nombre de una antigua familia romana.'},
 'en': {'name': 'Eleventh Sunday in Ordinary Time', 'title': 'The seed that grows by itself', 'prayer': PR_EN,
  'liturgy': 'Eleventh Sunday in Ordinary Time · Ez 17:22-24; Ps 92; 2 Cor 5:6-10; Mk 4:26-34',
  'virtue': 'Patience',
  'gesture': 'Today sow something good without expecting to see the fruit.',
  'life': ['This is the Eleventh Sunday in Ordinary Time, Year B. Saint Mark’s Gospel brings two parables of the Kingdom: the seed that grows by itself while the sower sleeps, and the mustard seed, small at the beginning and great at the end.',
           'The first reading, from the prophet Ezekiel, has the same image: God takes a shoot from a tall cedar and plants it on a mountain, and it becomes a majestic cedar. The Kingdom begins small, but it is God who makes it grow.',
           'This year June 13 falls on a Sunday, and the memorial of Saint Anthony of Padua gives way. Anthony was born in Lisbon around 1195 and was named Fernando. He was an Augustinian canon in Coimbra, and in 1220, on seeing the remains of five Franciscans martyred in Morocco, he became a Franciscan and took the name Anthony.',
           'He wanted to go to Morocco, but an illness brought him to Italy. There he proved a great preacher, in Italy and in France. He went home to the Father near Padua on June 13, 1231. He was canonized the next year, and Pius XII declared him a Doctor of the Church, the evangelical doctor.'],
  'facts': ['The Gospel brings the parable of the mustard seed.', 'Saint Anthony was born in Lisbon and became a Franciscan.', 'Pius XII declared him the evangelical doctor in 1946.'],
  'book': {'title': 'Catechesis on Saint Anthony of Padua', 'author': 'Benedict XVI, 2010', 'quote': '', 'cite': '', 'note': 'Benedict XVI presents the life and preaching of Saint Anthony, the evangelical doctor.'},
  'sources': [BXEN],
  'nameNote': 'Anthony comes from the Latin “Antonius,” the name of an ancient Roman family.'},
 'short': {
  'it': ('XI domenica del tempo ordinario', 'Il seme che cresce da solo', 'Oggi semina qualcosa di buono senza aspettare il frutto.', 'Signore, semina in me la tua parola. Amen.', 'Il granello di senape.', 'Pazienza'),
  'pt': ('XI domingo do tempo comum', 'A semente que cresce sozinha', 'Hoje semeia algo bom sem esperar ver o fruto.', 'Senhor, semeia em mim a tua palavra. Amém.', 'O grão de mostarda.', 'Paciência'),
  'fr': ('XIe dimanche du temps ordinaire', 'La semence qui pousse seule', 'Aujourd’hui, sème quelque chose de bon sans attendre le fruit.', 'Seigneur, sème en moi ta parole. Amen.', 'La graine de moutarde.', 'Patience'),
  'de': ('11. Sonntag im Jahreskreis', 'Die Saat, die von selbst wächst', 'Säe heute etwas Gutes, ohne die Frucht zu erwarten.', 'Herr, säe dein Wort in mich. Amen.', 'Das Senfkorn.', 'Geduld'),
  'la': ('Dominica XI per annum', 'Semen quod sponte crescit', 'Hodie bonum semina.', 'Domine, semina in me verbum tuum. Amen.', 'Granum sinapis.', 'Patientia')},
 'bookShort': ('De sancto Antonio Patavino', 'Benedictus XVI'),
 'namesTitle': {'es': 'Cómo se dice «semilla»', 'la': 'Quomodo dicatur «semen»', 'en': 'How to say “seed”', 'it': 'Come si dice «seme»', 'pt': 'Como se diz «semente»', 'fr': 'Comment dire « semence »', 'de': 'Wie man „Samen“ sagt', 'pl': 'Jak się mówi „ziarno”', 'tl': 'Paano sabihin ang «binhi»', 'sw': 'Jinsi ya kusema «mbegu»'},
 'names': {'la': 'Semen', 'es': 'Semilla', 'it': 'Seme', 'pt': 'Semente', 'fr': 'Semence', 'en': 'Seed', 'de': 'Samen', 'pl': 'Ziarno', 'tl': 'Binhi', 'sw': 'Mbegu'},
 'feast': k('13 de junio de 2027', 'June 13, 2027', '13 giugno 2027', '13 de junho de 2027', '13 juin 2027', '13. Juni 2027', 'Idibus Iuniis'),
 'places': [
  {'lat': 32.8806, 'lon': 35.5750, 'year': '28', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Orilla del lago de Galilea', 'Jesús enseña en parábolas.'), ('en', 'Shore of the Sea of Galilee', 'Jesus teaches in parables.'), ('it', 'Lago di Galilea', 'Le parabole.'), ('pt', 'Lago da Galileia', 'As parábolas.'), ('fr', 'Lac de Galilée', 'Les paraboles.'), ('de', 'See Gennesaret', 'Die Gleichnisse.'), ('la', 'Mare Galilaeae', 'Parabolae.')]}},
  {'lat': 45.4014, 'lon': 11.8809, 'year': '1231', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Padua, basílica de San Antonio', 'Donde se guardan sus restos.'), ('en', 'Padua, Basilica of Saint Anthony', 'Where his remains are kept.'), ('it', 'Padova, Basilica del Santo', 'Le reliquie.'), ('pt', 'Pádua, basílica de Santo António', 'As relíquias.'), ('fr', 'Padoue, basilique Saint-Antoine', 'Les reliques.'), ('de', 'Padua, Basilika des hl. Antonius', 'Die Reliquien.'), ('la', 'Patavium', 'Reliquiae.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del XI domingo', 'lead': '«Iustus ut palma florebit», «el justo florecerá como la palmera», del salmo de hoy; «Laudate Dominum» de Taizé, para dar gracias al Señor, y «Si quaeris miracula», el responsorio de San Antonio de Padua que se canta desde la Edad Media.'},
                'en': {'title': 'Music for the Eleventh Sunday', 'lead': '“Iustus ut palma florebit,” “the just shall flourish like the palm tree,” from today’s psalm; Taizé’s “Laudate Dominum,” to give thanks to the Lord; and “Si quaeris miracula,” the responsory of Saint Anthony of Padua sung since the Middle Ages.'}},
 'hymns': [
  {'title': 'Iustus ut palma florebit', 'lang': 'la', 'sub': k('Salmo 91', 'Psalm 92', 'Salmo 91', 'Salmo 91', 'Psaume 91', 'Psalm 92', 'Psalmus XCI'),
   'note': k('«El justo crecerá como la palmera, se alzará como cedro del Líbano»: del salmo de hoy.', '“The just shall flourish like the palm tree, like a cedar of Lebanon shall he grow”: from today’s psalm.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=tGhxrpDFpjM')]},
  {'title': 'Laudate Dominum · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Canticum'),
   'note': k('«Alabad al Señor, todos los pueblos»: es bueno dar gracias al Señor.', '“Praise the Lord, all you peoples”: it is good to give thanks to the Lord.', '', '', '', '', ''),
   'listen': [listen('OneWingedSeraphim', 'choir', 'https://www.youtube.com/watch?v=mwRMT2_pi9c')]},
  {'title': 'Si quaeris miracula', 'lang': 'la', 'sub': k('Responsorio de San Antonio', 'Responsory of Saint Anthony', 'Responsorio di sant’Antonio', 'Responsório de Santo António', 'Répons de saint Antoine', 'Antonius-Responsorium', 'Responsorium'),
   'note': k('«Si buscas milagros»: el canto de San Antonio, atribuido a fray Julián de Espira, del siglo XIII.', '“If you seek miracles”: the song of Saint Anthony, attributed to Friar Julian of Speyer, thirteenth century.', '', '', '', '', ''),
   'listen': [listen('Coro Hispánico de Mallorca', 'choir', 'https://www.youtube.com/watch?v=hg6CPl6A3HE')]}],
 'playlistLabel': k('XI domingo: escucha las tres piezas seguidas', 'Eleventh Sunday: play all three pieces', 'XI domenica: ascolta tutti i brani', 'XI domingo: ouve todas as peças', 'XIe dimanche : écoute les trois pièces', '11. Sonntag: alle Stücke anhören', 'Dominica XI: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Catequesis sobre San Antonio de Padua', 'paras': [
   'El 10 de febrero de 2010, en su serie de catequesis sobre los grandes maestros de la Iglesia medieval, Benedicto XVI habló de San Antonio de Padua, uno de los santos más populares de toda la Iglesia.',
   'Recuerda su vida: nacido en Lisboa hacia 1195 con el nombre de Fernando, canónigo agustino en Coimbra, y franciscano desde 1220, después de ver los restos de los primeros mártires franciscanos de Marruecos.',
   'Cuenta cómo una enfermedad lo llevó a Italia, y cómo en Forlì, casi por casualidad, se descubrió su talento de predicador. San Francisco lo encargó de enseñar teología a los frailes.',
   'Explica que Antonio predicaba contra la usura y a favor de los pobres, y que enseñaba que la caridad es el alma de la fe: sin el amor, la fe no tiene vida.',
   'Destaca sus Sermones, llenos de Biblia, y su enseñanza sobre la oración, que para él tiene cuatro momentos: abrir el corazón a Dios, hablarle con afecto, presentarle nuestras necesidades y alabarlo.',
   'Termina con su amor a Cristo pobre y crucificado, y lo propone como ejemplo de predicador que vive lo que predica.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Catechesis on Saint Anthony of Padua', 'paras': [
   'On February 10, 2010, in his series of catecheses on the great teachers of the medieval Church, Benedict XVI spoke of Saint Anthony of Padua, one of the most popular saints of the whole Church.',
   'He recalls his life: born in Lisbon around 1195 with the name Fernando, an Augustinian canon in Coimbra, and a Franciscan from 1220, after seeing the remains of the first Franciscan martyrs of Morocco.',
   'He tells how an illness brought him to Italy, and how at Forlì, almost by chance, his talent as a preacher was discovered. Saint Francis entrusted him with teaching theology to the friars.',
   'He explains that Anthony preached against usury and in favor of the poor, and taught that charity is the soul of faith: without love, faith has no life.',
   'He highlights his Sermons, full of the Bible, and his teaching on prayer, which for him has four moments: opening the heart to God, speaking to him with affection, presenting our needs and praising him.',
   'He ends with his love for the poor and crucified Christ, and proposes him as an example of a preacher who lives what he preaches.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
