import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del domingo 24 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-24'}
AI = {'label': 'Francisco · Aperuit illis, carta apostólica que instituye el Domingo de la Palabra de Dios, 30 de septiembre de 2019 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/motu_proprio/documents/papa-francesco-motu-proprio-20190930_aperuit-illis.html'}
AIEN = {'label': 'Francis · Aperuit illis, instituting the Sunday of the Word of God, September 30, 2019 (press.vatican.va)', 'url': 'https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2019/09/30/190930c.html'}
FS = {'label': 'Benedicto XVI · Audiencia general del 2 de marzo de 2011: San Francisco de Sales (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2011/documents/hf_ben-xvi_aud_20110302.html'}
FSFR = {'label': 'Benoît XVI · Audience générale du 2 mars 2011 : saint François de Sales (vatican.va)', 'url': 'https://w2.vatican.va/content/benedict-xvi/fr/audiences/2011/documents/hf_ben-xvi_aud_20110302.html'}

AM = ('Señor Jesús, / hoy es domingo, / el domingo de la Palabra de Dios. // '
      'En el Evangelio pasas por la orilla del lago / y dices: / el tiempo se ha cumplido, / el Reino de Dios está cerca, / conviértanse y crean en el Evangelio. // '
      'Simón y Andrés dejaron las redes, / Santiago y Juan dejaron la barca / y te siguieron. // '
      'Hoy también nos llamas a nosotros, / en el trabajo, / en la casa, / en lo que hacemos cada día. / Danos un corazón que escuche tu Palabra / y no la deje para mañana. // '
      'Hoy recordamos a San Francisco de Sales, / que enseñó que todos podemos ser santos / en nuestra propia vida. // '
      'Que tu Palabra esté en nuestras casas, / en nuestras manos / y en nuestra boca. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Francisco de Sales decía / que Dios es el Dios del corazón humano. // '
      'Esta noche abre la Biblia, / aunque sea un momento, / y lee despacio el Evangelio de hoy: / Jesús llama a unos pescadores. // '
      'Pregúntale qué red te pide dejar, / qué te quita la paz, / qué te impide seguirlo. // '
      'Y duerme tranquilo: / el que te llama / camina contigo. // '
      'San Francisco de Sales, / ruega por nosotros / y por los que enseñan la fe. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today is Sunday, the Sunday of the Word of God. In the Gospel you walk along the lakeshore and say: the time is fulfilled, the Kingdom of God is near, repent and believe in the Gospel. Simon and Andrew left their nets, James and John left the boat and followed you. '
         'Today you call us too, at work, at home, in what we do every day. Give us a heart that listens to your Word and does not put it off until tomorrow. '
         'Today we remember Saint Francis de Sales, who taught that all of us can be saints in our own lives. May your Word be in our homes, in our hands and on our lips. Amen.')

D = {'date': '2027-01-24', 'slug': 'iii-domingo-del-tiempo-ordinario', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'III Domingo del Tiempo Ordinario', 'title': 'Domingo de la Palabra de Dios · con San Francisco de Sales', 'am': AM, 'pm': PM,
  'liturgy': 'III Domingo del tiempo ordinario, ciclo B · Domingo de la Palabra de Dios · Jon 3; Sal 25; 1 Cor 7; Mc 1,14-20 · se recuerda a San Francisco de Sales',
  'virtue': 'La escucha de la Palabra',
  'gesture': 'Hoy lee despacio el Evangelio del domingo, Marcos 1,14-20, y quédate con una frase para toda la semana.',
  'life': ['En el Evangelio de este domingo, Jesús empieza a predicar en Galilea: «El tiempo se ha cumplido y el Reino de Dios está al llegar; convertíos y creed en el Evangelio». Luego, junto al lago, llama a Simón y a Andrés, y después a Santiago y a Juan: «Seguidme y haré que seáis pescadores de hombres». Ellos dejan las redes y lo siguen.',
           'La primera lectura cuenta cómo Jonás predica en Nínive, y la ciudad entera se convierte. Desde 2019, el tercer domingo del tiempo ordinario es también el Domingo de la Palabra de Dios, que el papa Francisco instituyó con la carta Aperuit illis.',
           'Este domingo cae el 24 de enero, día de San Francisco de Sales. Nació en 1567 en una familia noble de Saboya, estudió en París y se doctoró en derecho en Padua. Hacia los veinte años pasó por una crisis interior muy honda y salió de ella decidiendo amar a Dios sin esperar nada a cambio.',
           'Fue ordenado sacerdote en 1593 y fue obispo de Ginebra desde 1602, con sede en Annecy. Escribió la Introducción a la vida devota y el Tratado del amor de Dios, y fundó con Santa Juana Francisca de Chantal la Orden de la Visitación. Partió hacia Dios en 1622, a los 55 años, y el papa Pío IX lo proclamó doctor de la Iglesia.'],
  'facts': ['El Evangelio de este domingo, ciclo B, es Marcos 1,14-20: la llamada de los primeros pescadores.', 'El papa Francisco dedicó el tercer domingo del tiempo ordinario a la Palabra de Dios en 2019, con la carta Aperuit illis.', 'San Francisco de Sales escribió su Introducción a la vida devota para los que viven en la ciudad, en el matrimonio y en el trabajo, recuerda Benedicto XVI.'],
  'book': {'title': 'Aperuit illis', 'author': 'Papa Francisco, 2019', 'quote': 'La Biblia no puede ser sólo patrimonio de algunos.', 'cite': 'Aperuit illis, 4', 'note': 'La carta breve con la que el papa Francisco creó el Domingo de la Palabra de Dios. Se lee en un rato y explica por qué la Biblia es para todos.'},
  'sources': [EV, AI, FS],
  'nameNote': '«Palabra de Dios» traduce el latín Verbum Dei; en el Evangelio de Juan, el Verbo es Jesús mismo.'},
 'en': {'name': 'Third Sunday in Ordinary Time', 'title': 'Sunday of the Word of God · with Saint Francis de Sales', 'prayer': PR_EN,
  'liturgy': 'Third Sunday in Ordinary Time, Year B · Sunday of the Word of God · Jon 3; Ps 25; 1 Cor 7; Mk 1:14-20 · Saint Francis de Sales is remembered',
  'virtue': 'Listening to the Word',
  'gesture': 'Today read Sunday’s Gospel slowly, Mark 1:14-20, and keep one sentence with you all week.',
  'life': ['In this Sunday’s Gospel, Jesus begins to preach in Galilee: “The time is fulfilled, and the Kingdom of God is at hand; repent, and believe in the Gospel.” Then, by the lake, he calls Simon and Andrew, and then James and John: “Follow me and I will make you fishers of men.” They leave their nets and follow him.',
           'The first reading tells how Jonah preached in Nineveh, and the whole city turned back to God. Since 2019, the Third Sunday in Ordinary Time is also the Sunday of the Word of God, which Pope Francis established with the letter Aperuit illis.',
           'This Sunday falls on January 24, the day of Saint Francis de Sales. He was born in 1567 into a noble family of Savoy, studied in Paris and took his doctorate in law at Padua. At about twenty he went through a deep inner crisis and came out of it by deciding to love God without expecting anything in return.',
           'He was ordained a priest in 1593 and was bishop of Geneva from 1602, with his seat at Annecy. He wrote the Introduction to the Devout Life and the Treatise on the Love of God, and founded the Order of the Visitation with Saint Jane Frances de Chantal. He went home to God in 1622, at 55, and Pope Pius IX proclaimed him a Doctor of the Church.'],
  'facts': ['This Sunday’s Gospel, Year B, is Mark 1:14-20: the call of the first fishermen.', 'Pope Francis dedicated the Third Sunday in Ordinary Time to the Word of God in 2019, with the letter Aperuit illis.', 'Saint Francis de Sales wrote his Introduction to the Devout Life for people living in the city, in marriage and at work, as Benedict XVI recalled.'],
  'book': {'title': 'Aperuit illis', 'author': 'Pope Francis, 2019', 'quote': '', 'cite': '', 'note': 'The short letter with which Pope Francis created the Sunday of the Word of God. It can be read in a short while and explains why the Bible is for everyone.'},
  'sources': [AIEN, FSFR],
  'nameNote': '“Word of God” translates the Latin Verbum Dei; in John’s Gospel, the Word is Jesus himself.'},
 'short': {
  'it': ('III Domenica del Tempo Ordinario', 'Domenica della Parola di Dio', 'Oggi leggi con calma il Vangelo della domenica.', 'Signore Gesù, donaci un cuore che ascolta la tua Parola. Amen.', '«Seguitemi, vi farò pescatori di uomini»: Simone, Andrea, Giacomo e Giovanni lasciano le reti.', 'L’ascolto della Parola'),
  'pt': ('III Domingo do Tempo Comum', 'Domingo da Palavra de Deus', 'Hoje lê com calma o Evangelho do domingo.', 'Senhor Jesus, dá-nos um coração que escuta a tua Palavra. Amém.', '«Segui-me e farei de vós pescadores de homens»: os primeiros discípulos deixam as redes.', 'A escuta da Palavra'),
  'fr': ('IIIe dimanche du Temps ordinaire', 'Dimanche de la Parole de Dieu', 'Aujourd’hui, lis lentement l’Évangile du dimanche.', 'Seigneur Jésus, donne-nous un cœur qui écoute ta Parole. Amen.', '« Venez à ma suite, je vous ferai pêcheurs d’hommes » : les premiers disciples laissent leurs filets.', 'L’écoute de la Parole'),
  'de': ('Dritter Sonntag im Jahreskreis', 'Sonntag des Wortes Gottes', 'Lies heute langsam das Sonntagsevangelium.', 'Herr Jesus, schenke uns ein Herz, das dein Wort hört. Amen.', '„Kommt her, mir nach! Ich werde euch zu Menschenfischern machen“: die ersten Jünger verlassen ihre Netze.', 'Das Hören auf das Wort'),
  'la': ('Dominica III per annum', 'Dominica Verbi Dei', 'Hodie Evangelium dominicae lente lege.', 'Domine Iesu, da nobis cor quod Verbum tuum audiat. Amen.', '«Venite post me, et faciam vos fieri piscatores hominum.»', 'Auditio Verbi')},
 'bookShort': ('Aperuit illis', 'Franciscus'),
 'namesTitle': {'es': 'Qué significa «Palabra de Dios»', 'la': 'Quid significet «Verbum Dei»', 'en': 'What “Word of God” means', 'it': 'Che cosa significa «Parola di Dio»', 'pt': 'O que significa «Palavra de Deus»', 'fr': 'Ce que signifie « Parole de Dieu »', 'de': 'Was „Wort Gottes“ bedeutet', 'pl': 'Co znaczy „Słowo Boże”', 'tl': 'Ano ang kahulugan ng «Salita ng Diyos»', 'sw': 'Maana ya «Neno la Mungu»'},
 'names': {'la': 'Verbum Dei', 'es': 'Palabra de Dios', 'it': 'Parola di Dio', 'pt': 'Palavra de Deus', 'fr': 'Parole de Dieu', 'en': 'Word of God', 'de': 'Wort Gottes', 'pl': 'Słowo Boże', 'tl': 'Salita ng Diyos', 'sw': 'Neno la Mungu'},
 'feast': k('Domingo 24 de enero de 2027', 'Sunday, January 24, 2027', 'Domenica 24 gennaio 2027', 'Domingo, 24 de janeiro de 2027', 'Dimanche 24 janvier 2027', 'Sonntag, 24. Januar 2027', 'Dominica XXIV Ianuarii MMXXVII'),
 'places': [
  {'lat': 32.8800, 'lon': 35.5750, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Mar de Galilea', 'Jesús llama a los primeros pescadores.'), ('en', 'Sea of Galilee', 'Jesus calls the first fishermen.'), ('it', 'Mare di Galilea', 'Gesù chiama i primi pescatori.'), ('pt', 'Mar da Galileia', 'Jesus chama os primeiros pescadores.'), ('fr', 'Mer de Galilée', 'Jésus appelle les premiers pêcheurs.'), ('de', 'See Gennesaret', 'Jesus ruft die ersten Fischer.'), ('la', 'Mare Galilaeae', 'Iesus piscatores vocat.')]}},
  {'lat': 45.8992, 'lon': 6.1294, 'year': '1602', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Annecy', 'San Francisco de Sales, obispo de Ginebra.'), ('en', 'Annecy', 'Saint Francis de Sales, bishop of Geneva.'), ('it', 'Annecy', 'San Francesco di Sales, vescovo.'), ('pt', 'Annecy', 'São Francisco de Sales, bispo.'), ('fr', 'Annecy', 'Saint François de Sales, évêque.'), ('de', 'Annecy', 'Franz von Sales, Bischof.'), ('la', 'Anneciacum', 'S. Franciscus Salesius, episcopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del III domingo', 'lead': 'La antífona de comunión de este domingo, «Venid detrás de mí», el canto más querido sobre los pescadores del lago, y el salmo 25 del día en canto gregoriano.'},
                'en': {'title': 'Music for the Third Sunday', 'lead': 'This Sunday’s communion antiphon, “Come after me,” the best-loved hymn about the fishermen of the lake, and the day’s Psalm 25 in Gregorian chant.'}},
 'hymns': [
  {'title': 'Venite post me', 'lang': 'la', 'sub': k('Antífona de comunión del III domingo', 'Communion antiphon of the Third Sunday', 'Antifona di comunione', 'Antífona de comunhão', 'Antienne de communion', 'Communio', 'Communio'),
   'note': k('Las palabras de Jesús en el Evangelio de hoy, cantadas en la comunión.', 'Jesus’ words in today’s Gospel, sung at communion.', '', '', '', '', ''),
   'latin': ['Venite post me:\nfaciam vos fieri piscatores hominum;\nat illi, relictis retibus et navi,\nsecuti sunt Dominum.'],
   'tr': k(['Venid detrás de mí:\nos haré pescadores de hombres;\ny ellos, dejando las redes y la barca,\nsiguieron al Señor.'], ['Come after me:\nI will make you fishers of men;\nand they left their nets and the boat\nand followed the Lord.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=oimYNgNTk-U')]},
  {'title': 'Pescador de hombres', 'lang': 'es', 'sub': k('Canto de Cesáreo Gabaráin', 'Hymn by Cesáreo Gabaráin', 'Canto di Cesáreo Gabaráin', 'Canto de Cesáreo Gabaráin', 'Chant de Cesáreo Gabaráin', 'Lied von Cesáreo Gabaráin', 'Cantus'),
   'note': k('«Tú has venido a la orilla»: el canto que se ha cantado en tantas parroquias, sobre el mismo Evangelio de hoy.', '“You have come down to the lakeshore”: the hymn sung in so many parishes, on today’s very Gospel.', '', '', '', '', ''),
   'listen': [listen('EzerYah Producciones', 'voice', 'https://www.youtube.com/watch?v=CHK8tcBI2C4')]},
  {'title': 'Ad te levavi', 'lang': 'la', 'sub': k('Salmo 25 en canto gregoriano', 'Psalm 25 in Gregorian chant', 'Salmo 25, canto gregoriano', 'Salmo 25, canto gregoriano', 'Psaume 25, chant grégorien', 'Psalm 25, gregorianisch', 'Psalmus XXIV'),
   'note': k('«A ti, Señor, levanto mi alma»: el salmo 25, el mismo del salmo responsorial de hoy, que pide al Señor enseñarnos sus caminos.', '“To you, O Lord, I lift up my soul”: Psalm 25, today’s responsorial psalm, which asks the Lord to teach us his ways.', '', '', '', '', ''),
   'listen': [listen('Vox Clamantis', 'chant', 'https://www.youtube.com/watch?v=BtxHgMSeLA0')]}],
 'playlistLabel': k('III domingo: escucha las tres piezas seguidas', 'Third Sunday: play all three pieces', 'III domenica: ascolta tutti i brani', 'III domingo: ouve todas as peças', 'IIIe dimanche : écoute les trois pièces', 'Dritter Sonntag: alle Stücke anhören', 'Dominica III: omnia audi'),
 'bookDeep': {'links': [AI | {'lang': 'es'}, AIEN | {'lang': 'en'}, FS | {'lang': 'es'}],
  'es': {'title': 'Aperuit illis', 'paras': [
   'El papa Francisco firmó esta carta el 30 de septiembre de 2019, en la memoria de San Jerónimo, al empezar los mil seiscientos años de su partida. Su título viene del Evangelio de Lucas: «Les abrió el entendimiento para comprender las Escrituras».',
   'Con ella dedicó el tercer domingo del tiempo ordinario a celebrar, estudiar y difundir la Palabra de Dios. Recuerda una frase de San Jerónimo: «La ignorancia de las Escrituras es ignorancia de Cristo».',
   'El Papa explica que eligió una fecha cercana a los días en que los cristianos rezan por su unidad, porque la Biblia nos une. Por eso este domingo tiene también un valor ecuménico.',
   'Una idea recorre toda la carta: la Biblia no puede ser solo patrimonio de algunos. Es el libro de todo el pueblo de Dios.',
   'La carta vuelve varias veces al relato de Emaús, cuando Jesús resucitado explica las Escrituras a dos discípulos que caminan tristes, y ellos le dicen: «Quédate con nosotros, porque atardece». Y recuerda que María es bienaventurada porque creyó en la Palabra.',
   'Siguen sirviendo dos ideas: tener la Biblia a mano en casa y leerla un poco cada día; y dejar que la Palabra nos lleve a los demás, sobre todo a los pobres.',
   'Para un cuarto de hora, lee la carta completa, que tiene quince números cortos, gratis en la página del Vaticano.']},
  'en': {'title': 'Aperuit illis', 'paras': [
   'Pope Francis signed this letter on September 30, 2019, the memorial of Saint Jerome, at the start of the 1600th anniversary of his death. Its title comes from Luke’s Gospel: “He opened their minds to understand the Scriptures.”',
   'With it he dedicated the Third Sunday in Ordinary Time to celebrating, studying and spreading the Word of God. He recalls Saint Jerome’s saying: “Ignorance of the Scriptures is ignorance of Christ.”',
   'The Pope explains that he chose a date close to the days when Christians pray for their unity, because the Bible unites us. So this Sunday also has ecumenical value.',
   'One idea runs through the whole letter: the Bible cannot be the heritage of only a few. It is the book of the whole people of God.',
   'The letter returns several times to the story of Emmaus, when the risen Jesus explains the Scriptures to two sad disciples on the road, and they say to him: “Stay with us, for it is evening.” And it recalls that Mary is blessed because she believed the Word.',
   'Two ideas still help: keep the Bible at hand at home and read a little each day; and let the Word lead us to others, especially the poor.',
   'For a quarter of an hour, read the whole letter, fifteen short numbers, free on the Vatican website.']}}}

if __name__ == '__main__':
    build(D)
