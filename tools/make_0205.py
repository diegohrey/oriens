import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 5 de febrero de 2027: Santa Águeda', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-05'}
VN = {'label': 'Vatican News · St. Agatha, Virgin and Martyr (en inglés)', 'url': 'https://www.vaticannews.va/en/saints/02/05/st--agata--virgin-and-martyr.html'}
VNEN = {'label': 'Vatican News · St. Agatha, Virgin and Martyr', 'url': VN['url']}
LEO = {'label': 'Vatican News · León XIV: Santa Águeda muestra la victoria del amor sobre la muerte, agosto de 2026 (en inglés)', 'url': 'https://www.vaticannews.va/en/pope/news/2026-08/pope-saint-agatha-demonstrates-the-victory-of-love-over-death.html'}
MD = {'label': 'Juan Pablo II · Mulieris dignitatem, carta apostólica sobre la dignidad de la mujer, 15 de agosto de 1988 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/1988/documents/hf_jp-ii_apl_19880815_mulieris-dignitatem.html'}
MDEN = {'label': 'John Paul II · Mulieris dignitatem, on the dignity of women, August 15, 1988 (vatican.va, in Spanish)', 'url': MD['url']}

AM = ('Santa Águeda, / joven de Sicilia, / te consagraste a Cristo / y no quisiste renegar de él / cuando llegó la persecución. // '
      'Te hicieron sufrir mucho, / y tú rezabas con confianza. / Así diste la vida por tu Señor. // '
      'Tu nombre se dice todavía en la Misa, / en la primera plegaria eucarística, / junto al de otras santas mártires. // '
      'En Catania, tu ciudad, / te llaman con cariño la santita, / y cuentan que tu velo detuvo la lava del volcán. // '
      'Hoy el Evangelio cuenta / que Juan Bautista dio la vida por la verdad. // '
      'Señor, / danos la valentía de Águeda / para no avergonzarnos de ti. / Protege a las mujeres que sufren violencia / y a las que cuidan a los enfermos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor es mi luz y mi salvación, / ¿a quién temeré? // '
      'Esta noche dile a Dios, / con sencillez, / qué es lo que te da miedo, / y déjalo en sus manos de Padre. // '
      'Reza por las mujeres que viven con miedo, / por las que sufren en su cuerpo / y por las enfermeras que las cuidan. // '
      'Santa Águeda, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Agatha, young woman of Sicily, you consecrated yourself to Christ and would not deny him when persecution came. They made you suffer greatly, and you prayed with trust. So you gave your life for your Lord. '
         'Your name is still spoken at Mass, in the first Eucharistic Prayer, beside other holy women martyrs. In Catania, your city, they lovingly call you the little saint, and they say your veil stopped the volcano’s lava. Today the Gospel tells how John the Baptist gave his life for the truth. '
         'Lord, give us Agatha’s courage, so that we are not ashamed of you. Protect women who suffer violence and those who care for the sick. Amen.')

D = {'date': '2027-02-05', 'slug': 'santa-agueda', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santa Águeda', 'title': 'Virgen y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de Santa Águeda, virgen y mártir · Heb 13,1-8; Sal 27; Mc 6,14-29',
  'virtue': 'La valentía de la fe',
  'gesture': 'Hoy reza por una mujer que esté sufriendo y, si puedes, acompáñala.',
  'life': ['Águeda vivió en Sicilia en el siglo III. Según el relato de su martirio, nació hacia el año 235 en una familia noble, al pie del Etna; Catania y Palermo se disputan el honor de ser su ciudad natal. Muy joven se consagró a Cristo y recibió el velo de las vírgenes consagradas.',
           'En el año 250 el emperador Decio publicó un edicto contra los cristianos, y en Catania el procónsul Quinciano se encargó de cumplirlo. Águeda se negó a renegar de su fe. La encarcelaron y la hicieron sufrir mucho, y allí partió al cielo después de una oración, el 5 de febrero de 251.',
           'Su culto empezó muy pronto y se extendió por toda la Iglesia. Su nombre está en el Canon Romano, la primera plegaria eucarística de la Misa, junto a Felicidad, Perpetua, Lucía, Inés y otras santas. La tradición cuenta que, un año después de su martirio, el Etna entró en erupción y la lava se detuvo ante su velo.',
           'Es patrona de Catania, que la llama la Santuzza, la santita. Sus reliquias se guardan en la catedral de la ciudad, y en 2026 se celebraron los novecientos años de su regreso a Catania. El papa León XIV escribió entonces que en ella se contempla la victoria de la fe sobre el miedo y de la caridad sobre la muerte.'],
  'facts': ['Su nombre está en el Canon Romano, la primera plegaria eucarística.', 'Es patrona de Catania, que la llama la Santuzza.', 'En 2026 se celebraron los novecientos años del regreso de sus reliquias a Catania.'],
  'book': {'title': 'Mulieris dignitatem', 'author': 'Juan Pablo II, 1988', 'quote': '', 'cite': '', 'note': 'La carta de Juan Pablo II sobre la dignidad y la vocación de la mujer, con un capítulo sobre la virginidad consagrada y la maternidad.'},
  'sources': [EV, VN, LEO],
  'nameNote': '«Águeda» viene del griego Agathé, «la buena». En Italia se dice Agata.'},
 'en': {'name': 'Saint Agatha', 'title': 'Virgin and martyr', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saint Agatha, virgin and martyr · Heb 13:1-8; Ps 27; Mk 6:14-29',
  'virtue': 'The courage of faith',
  'gesture': 'Today pray for a woman who is suffering and, if you can, keep her company.',
  'life': ['Agatha lived in Sicily in the third century. According to the account of her martyrdom, she was born around the year 235 into a noble family at the foot of Etna; Catania and Palermo both claim to be her birthplace. Very young she consecrated herself to Christ and received the veil of consecrated virgins.',
           'In the year 250 the emperor Decius issued an edict against Christians, and in Catania the proconsul Quintian was charged with enforcing it. Agatha refused to deny her faith. She was imprisoned and made to suffer greatly, and there she went to heaven after a prayer, on February 5, 251.',
           'Her cult began very early and spread throughout the Church. Her name is in the Roman Canon, the first Eucharistic Prayer of the Mass, beside Felicity, Perpetua, Lucy, Agnes and other women saints. Tradition says that a year after her martyrdom Etna erupted and the lava stopped before her veil.',
           'She is the patroness of Catania, which calls her the Santuzza, the little saint. Her relics are kept in the city’s cathedral, and in 2026 the nine hundredth anniversary of their return to Catania was celebrated. Pope Leo XIV wrote then that in her we contemplate the victory of faith over fear and of charity over death.'],
  'facts': ['Her name is in the Roman Canon, the first Eucharistic Prayer.', 'She is the patroness of Catania, which calls her the Santuzza.', 'In 2026 Catania celebrated nine hundred years since her relics returned.'],
  'book': {'title': 'Mulieris dignitatem', 'author': 'John Paul II, 1988', 'quote': '', 'cite': '', 'note': 'John Paul II’s letter on the dignity and vocation of women, with a chapter on consecrated virginity and motherhood.'},
  'sources': [VNEN, MDEN],
  'nameNote': '“Agatha” comes from the Greek Agathe, “the good one.”'},
 'short': {
  'it': ('Sant’Agata', 'Vergine e martire', 'Oggi prega per una donna che soffre.', 'Sant’Agata, prega per noi. Amen.', 'Martire di Catania nel 251, ricordata nel Canone Romano.', 'Il coraggio della fede'),
  'pt': ('Santa Águeda', 'Virgem e mártir', 'Hoje reza por uma mulher que sofre.', 'Santa Águeda, roga por nós. Amém.', 'Mártir de Catânia em 251, lembrada no Cânone Romano.', 'A coragem da fé'),
  'fr': ('Sainte Agathe', 'Vierge et martyre', 'Aujourd’hui, prie pour une femme qui souffre.', 'Sainte Agathe, prie pour nous. Amen.', 'Martyre à Catane en 251, nommée dans le Canon romain.', 'Le courage de la foi'),
  'de': ('Heilige Agatha', 'Jungfrau und Märtyrin', 'Bete heute für eine Frau, die leidet.', 'Heilige Agatha, bitte für uns. Amen.', 'Märtyrin in Catania 251, im Römischen Kanon genannt.', 'Mut des Glaubens'),
  'la': ('Sancta Agatha', 'Virgo et martyr', 'Hodie ora pro muliere dolente.', 'Sancta Agatha, ora pro nobis. Amen.', 'Martyr Catinensis, in Canone Romano nominata.', 'Fortitudo fidei')},
 'bookShort': ('Mulieris dignitatem', 'Ioannes Paulus II'),
 'names': {'la': 'Agatha', 'es': 'Águeda', 'it': 'Agata', 'pt': 'Águeda', 'fr': 'Agathe', 'en': 'Agatha', 'de': 'Agatha', 'pl': 'Agata', 'tl': 'Agueda', 'sw': 'Agatha'},
 'feast': k('5 de febrero', 'February 5', '5 febbraio', '5 de fevereiro', '5 février', '5. Februar', 'Nonis Februariis'),
 'places': [
  {'lat': 37.5079, 'lon': 15.0830, 'year': '251', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Catania', 'Virgen y mártir, patrona de la ciudad.'), ('en', 'Catania', 'Virgin and martyr, patroness of the city.'), ('it', 'Catania', 'Vergine e martire, patrona.'), ('pt', 'Catânia', 'Virgem e mártir, padroeira.'), ('fr', 'Catane', 'Vierge et martyre, patronne.'), ('de', 'Catania', 'Jungfrau und Märtyrin, Patronin.'), ('la', 'Catina', 'Virgo et martyr.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Águeda', 'lead': 'El himno con que Catania la canta en su catedral, el himno de las vírgenes, «Jesús, corona de las vírgenes», y el salmo 27 del día, «El Señor es mi luz», en la música de John Rutter.'},
                'en': {'title': 'Music for Saint Agatha', 'lead': 'The hymn Catania sings to her in its cathedral, the hymn of virgins, “Jesus, crown of virgins,” and the day’s Psalm 27, “The Lord is my light,” set by John Rutter.'}},
 'hymns': [
  {'title': 'Inno a Sant’Agata', 'lang': 'it', 'sub': k('Himno de Catania a su patrona', 'Catania’s hymn to its patroness', 'Inno di Catania alla patrona', 'Hino de Catânia à padroeira', 'Hymne de Catane à sa patronne', 'Hymnus Catanias an seine Patronin', 'Hymnus'),
   'note': k('El himno a Santa Águeda cantado por la Capilla Musical de la catedral de Catania, donde se guardan sus reliquias.', 'The hymn to Saint Agatha sung by the Cappella Musicale of Catania Cathedral, where her relics are kept.', '', '', '', '', ''),
   'listen': [listen('Cappella Musicale del Duomo di Catania', 'choir', 'https://www.youtube.com/watch?v=3T6P1txj72U')]},
  {'title': 'Iesu, corona virginum', 'lang': 'la', 'sub': k('Himno gregoriano de las vírgenes', 'Gregorian hymn of virgins', 'Inno gregoriano delle vergini', 'Hino gregoriano das virgens', 'Hymne grégorienne des vierges', 'Gregorianischer Hymnus der Jungfrauen', 'Hymnus'),
   'note': k('El himno de las santas vírgenes, para la joven de Sicilia que se consagró a Cristo.', 'The hymn of holy virgins, for the young woman of Sicily who consecrated herself to Christ.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=7st3Qthm3HI')]},
  {'title': 'The Lord is my light · Rutter', 'lang': 'en', 'sub': k('Salmo 27', 'Psalm 27', 'Salmo 27', 'Salmo 27', 'Psaume 27', 'Psalm 27', 'Psalmus XXVI'),
   'note': k('El salmo responsorial de hoy, «El Señor es mi luz y mi salvación, ¿a quién temeré?», en la música de John Rutter.', 'Today’s responsorial psalm, “The Lord is my light and my salvation, whom shall I fear?”, set by John Rutter.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=1KXsmd4a2Bs')]}],
 'playlistLabel': k('Santa Águeda: escucha las tres piezas seguidas', 'Saint Agatha: play all three pieces', 'Sant’Agata: ascolta tutti i brani', 'Santa Águeda: ouve todas as peças', 'Sainte Agathe : écoute les trois pièces', 'Heilige Agatha: alle Stücke anhören', 'Sancta Agatha: omnia audi'),
 'bookDeep': {'links': [MD | {'lang': 'es'}, VN | {'lang': 'en'}],
  'es': {'title': 'Mulieris dignitatem', 'paras': [
   'El 15 de agosto de 1988, en el Año Mariano, Juan Pablo II publicó una carta apostólica sobre la dignidad y la vocación de la mujer. Su título, Mulieris dignitatem, quiere decir «la dignidad de la mujer».',
   'Empieza por María, la Madre de Dios. En la Anunciación, dice el Papa, Dios pide el sí libre de una mujer, y María responde sirviendo. Su grandeza no está en el poder, sino en el amor.',
   'Después vuelve al Génesis: el hombre y la mujer son imagen de Dios en el mismo grado, y están hechos el uno para el otro, como un don. El dominio de uno sobre otro no viene de Dios, sino del pecado.',
   'Un capítulo entero muestra cómo trataba Jesús a las mujeres: hablaba con ellas, las defendía, las curaba, y fueron ellas las primeras testigos de su resurrección.',
   'Otro capítulo habla de la maternidad y de la virginidad como dos caminos de la vocación de la mujer. La virginidad consagrada, la de Águeda, no es un no al amor, sino una manera de amar a Cristo con todo el corazón y de ser madre de muchos de otra forma.',
   'En un tiempo en que tantas mujeres sufren violencia, la carta recuerda que cada mujer tiene una dignidad que nadie puede quitarle. Águeda la defendió hasta el final.',
   'La carta está gratis en la página del Vaticano. Se lee en una hora y media, y cada capítulo por separado.']},
  'en': {'title': 'Mulieris dignitatem', 'paras': [
   'On August 15, 1988, during the Marian Year, John Paul II published an apostolic letter on the dignity and vocation of women. Its title, Mulieris dignitatem, means “the dignity of woman.”',
   'It begins with Mary, the Mother of God. At the Annunciation, the Pope says, God asks for the free yes of a woman, and Mary answers by serving. Her greatness lies not in power but in love.',
   'Then it returns to Genesis: man and woman are the image of God to the same degree, made for each other as a gift. The domination of one over the other comes not from God but from sin.',
   'A whole chapter shows how Jesus treated women: he spoke with them, defended them, healed them, and they were the first witnesses of his resurrection.',
   'Another chapter speaks of motherhood and virginity as two paths of a woman’s vocation. Consecrated virginity, Agatha’s, is not a no to love but a way of loving Christ with one’s whole heart and of being a mother to many in another way.',
   'At a time when so many women suffer violence, the letter recalls that every woman has a dignity no one can take away. Agatha defended it to the end.',
   'The letter is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
