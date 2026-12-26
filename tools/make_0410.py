import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 10 de abril de 2027: sábado de la II semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-10'}
VN = {'label': 'Vatican News · Santos del 10 de abril: Santa Magdalena de Canossa', 'url': 'https://www.vaticannews.va/es/santos/04/10.html'}
DC = {'label': 'Benedicto XVI · Deus caritas est, sobre el amor cristiano, 25 de diciembre de 2005 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html'}
DCEN = {'label': 'Benedict XVI · Deus caritas est, on Christian love, December 25, 2005 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html'}

AM = ('Señor Jesús, / al atardecer tus discípulos bajaron al lago, / subieron a la barca / y empezaron a cruzar hacia Cafarnaún. / Ya había oscurecido del todo, / y tú todavía no habías llegado. / Soplaba un viento fuerte / y el lago se iba encrespando. // '
      'Habían remado unos cinco o seis kilómetros / cuando te vieron caminar sobre el agua / y acercarte a la barca, / y se asustaron. / Pero tú les dijiste: / soy yo, no temáis. // '
      'Quisieron recibirte en la barca, / y enseguida la barca tocó tierra / en el lugar a donde iban. // '
      'Señor, / cuando sople fuerte el viento en mi vida, / acércate a mi barca / y dime otra vez: / soy yo, no temas, / estoy contigo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / que tu misericordia, Señor, venga sobre nosotros, / como lo esperamos de ti. // '
      'Hoy recordamos a Santa Magdalena de Canossa, / que dejó su palacio en Verona / para servir a los pobres / con alegría y sencillez. // '
      'Esta noche, / antes de dormir, / repite con Santa Teresa: / nada te turbe, / nada te espante, / solo Dios basta. / Y deja en sus manos / todo lo que te preocupa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, when evening came your disciples went down to the lake, got into the boat and began to cross to Capernaum. It was already dark, and you had not yet come to them. A strong wind was blowing and the sea was growing rough. When they had rowed about three or four miles, they saw you walking on the water and coming near the boat, and they were afraid. '
         'But you said to them: it is I, do not be afraid. They wanted to take you into the boat, and at once the boat reached the shore where they were heading. Lord, when the wind blows hard in my life, come near my boat and tell me again: it is I, do not be afraid, I am with you. Amen.')

D = {'date': '2027-04-10', 'slug': 'santa-magdalena-de-canossa', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Magdalena de Canossa', 'title': 'Del palacio a los pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la II semana de Pascua · Hch 6,1-7; Sal 32; Jn 6,16-21',
  'virtue': 'Alegría en el servicio',
  'gesture': 'Hoy sirve a alguien con alegría, sin que te lo pidan.',
  'life': ['Magdalena de Canossa nació en Verona, en Italia, en 1774, en una de las familias nobles más importantes de la ciudad. Vivió su infancia y su juventud en el palacio familiar.',
           'Desde joven sintió que Dios la llamaba a servir a los pobres. Durante años cuidó de su familia y administró sus bienes, mientras visitaba hospitales y ayudaba a las muchachas pobres de los barrios de Verona.',
           'En 1808 dejó el palacio y fundó las Hijas de la Caridad, hoy conocidas como canosianas, dedicadas a la educación de las niñas, a la catequesis y al cuidado de los enfermos. Años después fundó también los Hijos de la Caridad. Era tan decidida en hacer la voluntad de Dios que la llamaban «Napoleón con falda», y pedía a sus religiosas vivir con alegría y sencillez.',
           'Partió a la casa del Padre en Verona el 10 de abril de 1835. San Juan Pablo II la canonizó en 1988, y hoy sus hijas e hijos sirven a los pobres en muchos países del mundo.'],
  'facts': ['Santa Magdalena de Canossa fundó las Hijas de la Caridad en 1808.', 'Por su determinación la llamaban «Napoleón con falda».', 'San Juan Pablo II la canonizó en 1988.'],
  'book': {'title': 'Deus caritas est', 'author': 'Benedicto XVI, 2005', 'quote': 'No se comienza a ser cristiano por una decisión ética o una gran idea, sino por el encuentro con un acontecimiento, con una Persona.', 'cite': 'Deus caritas est, 1', 'note': 'La primera encíclica de Benedicto XVI, sobre el amor de Dios y la caridad de la Iglesia, que empieza con los siete diáconos de la primera lectura de hoy.'},
  'sources': [EV, VN, DC],
  'nameNote': 'Magdalena quiere decir «de Magdala», el pueblo junto al lago de Galilea; Canossa es el apellido de su familia.'},
 'en': {'name': 'Saint Magdalene of Canossa', 'title': 'From the palace to the poor', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Second Week of Easter · Acts 6:1-7; Ps 33; Jn 6:16-21',
  'virtue': 'Joy in service',
  'gesture': 'Today serve someone gladly, without being asked.',
  'life': ['Magdalene of Canossa was born in Verona, Italy, in 1774, into one of the city’s most important noble families. She spent her childhood and youth in the family palace.',
           'From a young age she felt God calling her to serve the poor. For years she looked after her family and managed its property, while she visited hospitals and helped poor girls in the neighborhoods of Verona.',
           'In 1808 she left the palace and founded the Daughters of Charity, known today as the Canossians, devoted to educating girls, catechesis and caring for the sick. Years later she also founded the Sons of Charity. She was so determined to do God’s will that people called her “Napoleon in a skirt,” and she asked her sisters to live with joy and simplicity.',
           'She went home to the Father in Verona on April 10, 1835. Saint John Paul II canonized her in 1988, and today her daughters and sons serve the poor in many countries of the world.'],
  'facts': ['Saint Magdalene of Canossa founded the Daughters of Charity in 1808.', 'Because of her determination people called her “Napoleon in a skirt.”', 'Saint John Paul II canonized her in 1988.'],
  'book': {'title': 'Deus caritas est', 'author': 'Benedict XVI, 2005', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s first encyclical, on God’s love and the Church’s charity, which looks back to the seven deacons of today’s first reading.'},
  'sources': [DCEN],
  'nameNote': 'Magdalene means “from Magdala,” the town by the Sea of Galilee; Canossa is her family name.'},
 'short': {
  'it': ('Santa Maddalena di Canossa', 'Dal palazzo ai poveri', 'Oggi servi qualcuno con gioia, senza che te lo chiedano.', 'Signore, quando soffia il vento, dimmi: sono io, non temere. Amen.', 'Fondò le Figlie della Carità nel 1808.', 'Gioia nel servizio'),
  'pt': ('Santa Madalena de Canossa', 'Do palácio aos pobres', 'Hoje serve alguém com alegria, sem que te peçam.', 'Senhor, quando soprar o vento, diz-me: sou eu, não temas. Amém.', 'Fundou as Filhas da Caridade em 1808.', 'Alegria no serviço'),
  'fr': ('Sainte Madeleine de Canossa', 'Du palais aux pauvres', 'Aujourd’hui, sers quelqu’un avec joie, sans qu’on te le demande.', 'Seigneur, quand le vent souffle, dis-moi : c’est moi, n’aie pas peur. Amen.', 'Elle fonda les Filles de la Charité en 1808.', 'Joie dans le service'),
  'de': ('Heilige Magdalena von Canossa', 'Vom Palast zu den Armen', 'Diene heute jemandem froh, ohne dass man dich bittet.', 'Herr, wenn der Wind weht, sag mir: Ich bin es, fürchte dich nicht. Amen.', 'Sie gründete 1808 die Töchter der Liebe.', 'Freude im Dienen'),
  'la': ('Sancta Magdalena a Canossa', 'A palatio ad pauperes', 'Hodie libenter servi.', 'Ego sum, nolite timere. Amen.', 'Filias Caritatis condidit MDCCCVIII.', 'Gaudium in serviendo')},
 'bookShort': ('Deus caritas est', 'Benedictus XVI'),
 'names': {'la': 'Magdalena a Canossa', 'es': 'Magdalena de Canossa', 'it': 'Maddalena di Canossa', 'pt': 'Madalena de Canossa', 'fr': 'Madeleine de Canossa', 'en': 'Magdalene of Canossa', 'de': 'Magdalena von Canossa', 'pl': 'Magdalena z Canossy', 'tl': 'Magdalena ng Canossa', 'sw': 'Magdalena wa Canossa'},
 'feast': k('10 de abril', 'April 10', '10 aprile', '10 de abril', '10 avril', '10. April', 'IV Idus Apriles'),
 'places': [
  {'lat': 45.4384, 'lon': 10.9916, 'year': '1808', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Verona, Italia', 'Funda las Hijas de la Caridad.'), ('en', 'Verona, Italy', 'She founds the Daughters of Charity.'), ('it', 'Verona', 'Fonda le Figlie della Carità.'), ('pt', 'Verona, Itália', 'Funda as Filhas da Caridade.'), ('fr', 'Vérone', 'Fondation des Filles de la Charité.'), ('de', 'Verona', 'Gründung der Töchter der Liebe.'), ('la', 'Verona', 'Filias Caritatis condit.')]}},
  {'lat': 32.8807, 'lon': 35.5751, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lago de Galilea, hacia Cafarnaún', 'Jesús camina sobre el agua.'), ('en', 'Sea of Galilee, toward Capernaum', 'Jesus walks on the water.'), ('it', 'Lago di Galilea', 'Gesù cammina sulle acque.'), ('pt', 'Lago da Galileia', 'Jesus caminha sobre as águas.'), ('fr', 'Lac de Galilée', 'Jésus marche sur les eaux.'), ('de', 'See Gennesaret', 'Jesus geht über das Wasser.'), ('la', 'Mare Galilaeae', 'Iesus super aquas ambulat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Magdalena de Canossa', 'lead': '«Exsultate justi», «aclamad, justos, al Señor», el salmo 32 del día en la polifonía alegre de Lodovico Viadana; «Nada te turbe», las palabras de Santa Teresa en el canto de Taizé, para el «no temáis» del Evangelio, y «Caritas abundat», «la caridad abunda en todo», de Santa Hildegarda de Bingen.'},
                'en': {'title': 'Music for Saint Magdalene of Canossa', 'lead': '“Exsultate justi,” “rejoice in the Lord, you just,” the day’s Psalm 33 in Lodovico Viadana’s joyful polyphony; “Nada te turbe,” Saint Teresa’s words in the Taizé chant, for the Gospel’s “do not be afraid”; and “Caritas abundat,” “charity abounds in all things,” by Saint Hildegard of Bingen.'}},
 'hymns': [
  {'title': 'Exsultate justi · Viadana', 'lang': 'la', 'sub': k('Salmo 32', 'Psalm 33', 'Salmo 33', 'Salmo 33', 'Psaume 33', 'Psalm 33', 'Psalmus XXXII'),
   'note': k('El salmo de hoy cantado con la alegría que Magdalena pedía a sus hijas.', 'Today’s psalm sung with the joy Magdalene asked of her daughters.', '', '', '', '', ''),
   'listen': [listen('Paul Jernberg', 'choir', 'https://www.youtube.com/watch?v=N06oUUJArrQ')]},
  {'title': 'Nada te turbe · Taizé', 'lang': 'es', 'sub': k('Palabras de Santa Teresa de Jesús', 'Words of Saint Teresa of Ávila', 'Parole di santa Teresa', 'Palavras de Santa Teresa', 'Paroles de sainte Thérèse', 'Worte der hl. Teresa', 'Verba S. Teresiae'),
   'note': k('«Nada te turbe, nada te espante, solo Dios basta»: para cuando sopla fuerte el viento.', '“Let nothing disturb you, nothing frighten you; God alone suffices”: for when the wind blows hard.', '', '', '', '', ''),
   'listen': [listen('Notre Dame Newman Centre', 'choir', 'https://www.youtube.com/watch?v=FgtNVMsLU0E')]},
  {'title': 'Caritas abundat · Hildegarda', 'lang': 'la', 'sub': k('Antífona de Santa Hildegarda de Bingen', 'Antiphon by Saint Hildegard of Bingen', 'Antifona di santa Ildegarda', 'Antífona de Santa Hildegarda', 'Antienne de sainte Hildegarde', 'Antiphon der hl. Hildegard', 'Antiphona'),
   'note': k('«La caridad abunda en todo, de lo más profundo a lo más alto»: el canto de una mujer santa para otra.', '“Charity abounds in all things, from the depths to the heights”: one holy woman’s song for another.', '', '', '', '', ''),
   'listen': [listen('Maris Stella', 'chant', 'https://www.youtube.com/watch?v=J8y58FD4wWY')]}],
 'playlistLabel': k('Santa Magdalena de Canossa: escucha las tres piezas seguidas', 'Saint Magdalene of Canossa: play all three pieces', 'Santa Maddalena di Canossa: ascolta tutti i brani', 'Santa Madalena de Canossa: ouve todas as peças', 'Sainte Madeleine de Canossa : écoute les trois pièces', 'Hl. Magdalena von Canossa: alle Stücke anhören', 'S. Magdalena: omnia audi'),
 'bookDeep': {'links': [DC | {'lang': 'es'}, DCEN | {'lang': 'en'}],
  'es': {'title': 'Deus caritas est', 'paras': [
   'El 25 de diciembre de 2005, Benedicto XVI publicó su primera encíclica, Deus caritas est, «Dios es amor», con las palabras de la primera carta de San Juan.',
   'Empieza con una frase muy citada: no se comienza a ser cristiano por una decisión ética o una gran idea, sino por el encuentro con un acontecimiento, con una Persona, que da a la vida un nuevo horizonte.',
   'La primera parte habla de la unidad del amor. El Papa muestra que el amor humano, el que busca y desea, y el amor que se entrega no se oponen: Dios mismo ama así, y en Cristo ese amor llega hasta la cruz.',
   'La segunda parte trata de la caridad de la Iglesia como comunidad de amor. Recuerda cómo los apóstoles eligieron a siete hombres para atender a los pobres, como cuenta la primera lectura de hoy, y que esa elección fue el principio del ministerio de los diáconos.',
   'Explica que la caridad no es una tarea secundaria: anunciar la Palabra, celebrar los sacramentos y servir en la caridad son las tres tareas de la Iglesia, y ninguna puede faltar.',
   'Termina con los santos de la caridad, como San Martín de Tours, San Vicente de Paúl o Santa Teresa de Calcuta, y con la Virgen María. Santa Magdalena de Canossa entra en esa misma familia.',
   'La encíclica está gratis en la página del Vaticano. Su introducción, de una página, es perfecta para hoy.']},
  'en': {'title': 'Deus caritas est', 'paras': [
   'On December 25, 2005, Benedict XVI published his first encyclical, Deus caritas est, “God is love,” in the words of the first letter of Saint John.',
   'It begins with a much-quoted sentence: being Christian is not the result of an ethical choice or a lofty idea, but the encounter with an event, a Person, which gives life a new horizon.',
   'The first part speaks of the unity of love. The Pope shows that human love, which seeks and desires, and the love that gives itself are not opposed: God himself loves in this way, and in Christ that love goes all the way to the cross.',
   'The second part deals with the Church’s charity as a community of love. It recalls how the apostles chose seven men to serve the poor, as today’s first reading tells, and that this choice was the beginning of the ministry of deacons.',
   'It explains that charity is not a secondary task: proclaiming the Word, celebrating the sacraments and serving in charity are the Church’s three tasks, and none can be missing.',
   'It ends with the saints of charity, such as Saint Martin of Tours, Saint Vincent de Paul and Saint Teresa of Calcutta, and with the Virgin Mary. Saint Magdalene of Canossa belongs to that same family.',
   'The encyclical is free on the Vatican website. Its one-page introduction is perfect for today.']}}}

if __name__ == '__main__':
    build(D)
