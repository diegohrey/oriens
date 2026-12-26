import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 23 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-23'}
CE = {'label': 'Catholic Encyclopedia · St. Ildephonsus (New Advent)', 'url': 'https://www.newadvent.org/cathen/07649b.htm'}
OX = {'label': 'Universidad de Oxford, Cult of Saints · Ildefonso empieza su obra Sobre la virginidad de Santa María con una oración (en inglés)', 'url': 'https://portal.sds.ox.ac.uk/articles/online_resource/E05940_Ildefonsus_of_Toledo_Spain_begins_his_work_On_the_Virginity_of_Holy_Mary_with_an_elaborate_prayer_to_Mary_mother_of_Christ_S00033_Composed_in_Latin_in_Toledo_before_667_/13876778'}
OXEN = {'label': 'University of Oxford, Cult of Saints · Ildefonsus begins On the Virginity of Holy Mary with a prayer to Mary', 'url': OX['url']}

AM = ('San Ildefonso de Toledo, / tu padre no quería que fueras monje, / y tú seguiste el camino que Dios te mostraba. // '
      'Fuiste abad de tu monasterio / y después obispo de tu ciudad. // '
      'Amaste mucho a la Virgen María / y escribiste un libro entero en su honor. / Lo empezaste con una oración: / mi Señora, / Madre de mi Señor. // '
      'Hoy es sábado, / el día que la Iglesia dedica a María. / Queremos rezarle con tu misma confianza, / como hijos que hablan con su madre. // '
      'Santa María, / pide para nosotros el Espíritu Santo, / para conocer a tu Hijo / y amarlo de verdad. // '
      'Bendice a los obispos y a los sacerdotes, / y a todos los que enseñan la fe / con paciencia y con cariño. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Ildefonso le pedía a María / saber hablar bien de ella / y amarla de verdad. // '
      'Esta noche dile tú también, / con tus propias palabras, / lo que llevas en el corazón. / Ella escucha sin cansarse. // '
      'Reza un Avemaría / por alguien que necesita una madre esta noche. // '
      'Mañana es domingo. / Que María te prepare / para encontrarte con Jesús. // '
      'San Ildefonso, / ruega por nosotros / y por todas las madres. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Ildephonsus of Toledo, your father did not want you to become a monk, and you followed the path God showed you. You were abbot of your monastery and then bishop of your city. '
         'You loved the Virgin Mary deeply and wrote a whole book in her honor. You began it with a prayer: my Lady, Mother of my Lord. Today is Saturday, the day the Church dedicates to Mary. We want to pray to her with your same trust, like children speaking to their mother. '
         'Holy Mary, ask the Holy Spirit for us, so that we may know your Son and truly love him. Bless bishops and priests, and all who teach the faith with patience and love. Amen.')

D = {'date': '2027-01-23', 'slug': 'san-ildefonso-de-toledo', 'kind': 'saint', 'era': 'medieval',
 'es': {'name': 'San Ildefonso de Toledo', 'title': 'Obispo, devoto de la Virgen', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la II semana del tiempo ordinario · memoria libre de Santa María en sábado · se recuerda a San Ildefonso, obispo de Toledo',
  'virtue': 'La devoción filial a María',
  'gesture': 'Hoy reza un Avemaría despacio y dile a María, con tus palabras, lo que llevas en el corazón.',
  'life': ['Ildefonso vivió en el siglo VII en Toledo, en la Hispania de los visigodos. Venía de una familia distinguida y era sobrino de San Eugenio, obispo de Toledo antes que él.',
           'Contra la voluntad firme de su padre, entró en el monasterio de Agali, cerca de la ciudad, y con el tiempo llegó a ser su abad. Un relato escrito un siglo después dice que fue discípulo de San Isidoro de Sevilla.',
           'A finales del año 657 el rey Recesvinto lo llamó a ser obispo de Toledo, y gobernó la diócesis algo más de nueve años. Escribió un libro en defensa de la virginidad perpetua de María, una obra sobre hombres ilustres de la Iglesia de Toledo y un tratado sobre el bautismo.',
           'Partió hacia Dios el 23 de enero de 667 y fue sepultado en la basílica de Santa Leocadia. Relatos posteriores cuentan que la Virgen se le apareció y le regaló una casulla por su amor a ella; por eso se le pinta recibiéndola de sus manos.'],
  'facts': ['Era sobrino de San Eugenio, su antecesor como obispo de Toledo, según la Enciclopedia Católica.', 'Escribió un libro sobre la virginidad perpetua de María, que empieza con una oración a ella.', 'La tradición cuenta que la Virgen le regaló una casulla, y así se le representa.'],
  'book': {'title': 'Sobre la virginidad perpetua de Santa María', 'author': 'San Ildefonso de Toledo, entre 657 y 667', 'quote': '', 'cite': '', 'note': 'El libro que Ildefonso escribió en honor de María. Empieza con una oración en la que la llama «mi Señora» y pide el Espíritu para hablar bien de ella.'},
  'sources': [CE, OX, EV],
  'nameNote': '«Ildefonso» viene del germánico de los visigodos: hild, «combate», y funs, «dispuesto».'},
 'en': {'name': 'Saint Ildephonsus of Toledo', 'title': 'Bishop, devoted to the Virgin', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Second Week in Ordinary Time · optional memorial of Saint Mary on Saturday · Saint Ildephonsus, bishop of Toledo, is remembered',
  'virtue': 'Filial devotion to Mary',
  'gesture': 'Today pray a Hail Mary slowly and tell Mary, in your own words, what is in your heart.',
  'life': ['Ildephonsus lived in the 7th century in Toledo, in Visigothic Spain. He came from a distinguished family and was the nephew of Saint Eugenius, bishop of Toledo before him.',
           'Against his father’s strong opposition, he entered the monastery of Agali, near the city, and in time became its abbot. An account written a century later says he was a disciple of Saint Isidore of Seville.',
           'Toward the end of 657 King Reccesvinth called him to be bishop of Toledo, and he governed the diocese a little more than nine years. He wrote a book defending Mary’s perpetual virginity, a work on illustrious men of the Church of Toledo and a treatise on baptism.',
           'He went home to God on January 23, 667, and was buried in the basilica of Saint Leocadia. Later accounts tell that the Virgin appeared to him and gave him a chasuble for his love of her; so he is painted receiving it from her hands.'],
  'facts': ['He was the nephew of Saint Eugenius, his predecessor as bishop of Toledo, according to the Catholic Encyclopedia.', 'He wrote a book on Mary’s perpetual virginity, which begins with a prayer to her.', 'Tradition says the Virgin gave him a chasuble, and he is shown that way.'],
  'book': {'title': 'On the Perpetual Virginity of Holy Mary', 'author': 'Saint Ildephonsus of Toledo, between 657 and 667', 'quote': 'My Lady, my Ruler, who rules over me, my Lord’s Mother.', 'cite': 'Opening prayer, tr. Cult of Saints, Oxford', 'note': 'The book Ildephonsus wrote in Mary’s honor. It begins with a prayer calling her “my Lady” and asking for the Spirit to speak rightly of her.'},
  'sources': [CE, OXEN],
  'nameNote': '“Ildephonsus” comes from Visigothic Germanic: hild, “battle,” and funs, “ready.”'},
 'short': {
  'it': ('Sant’Ildefonso di Toledo', 'Vescovo, devoto della Vergine', 'Oggi prega un’Ave Maria con calma.', 'Sant’Ildefonso, insegnaci ad amare Maria come figli. Amen.', 'Abate e vescovo di Toledo, scrisse un libro in onore della verginità di Maria.', 'La devozione filiale a Maria'),
  'pt': ('Santo Ildefonso de Toledo', 'Bispo, devoto da Virgem', 'Hoje reza uma Ave-Maria com calma.', 'Santo Ildefonso, ensina-nos a amar Maria como filhos. Amém.', 'Abade e bispo de Toledo, escreveu um livro em honra da virgindade de Maria.', 'A devoção filial a Maria'),
  'fr': ('Saint Ildefonse de Tolède', 'Évêque, dévot de la Vierge', 'Aujourd’hui, prie un Je vous salue Marie lentement.', 'Saint Ildefonse, apprends-nous à aimer Marie comme ses enfants. Amen.', 'Abbé puis évêque de Tolède, il écrivit un livre en l’honneur de la virginité de Marie.', 'La dévotion filiale à Marie'),
  'de': ('Heiliger Ildefons von Toledo', 'Bischof, Marienverehrer', 'Bete heute langsam ein Ave Maria.', 'Heiliger Ildefons, lehre uns, Maria wie Kinder zu lieben. Amen.', 'Abt und Bischof von Toledo, schrieb ein Buch zur Ehre der Jungfräulichkeit Mariens.', 'Kindliche Marienliebe'),
  'la': ('Sanctus Ildephonsus Toletanus', 'Episcopus', 'Hodie lente Ave Maria ora.', 'Sancte Ildephonse, doce nos Mariam diligere. Amen.', 'Abbas et episcopus Toletanus, de virginitate Mariae scripsit.', 'Pietas filialis erga Mariam')},
 'bookShort': ('De virginitate perpetua S. Mariae', 'S. Ildephonsus'),
 'names': {'la': 'Ildephonsus', 'es': 'Ildefonso', 'it': 'Ildefonso', 'pt': 'Ildefonso', 'fr': 'Ildefonse', 'en': 'Ildephonsus', 'de': 'Ildefons', 'pl': 'Ildefons', 'tl': 'Ildefonso', 'sw': 'Ildefonso'},
 'feast': k('23 de enero', 'January 23', '23 gennaio', '23 de janeiro', '23 janvier', '23. Januar', 'Die XXIII Ianuarii'),
 'places': [
  {'lat': 39.8628, 'lon': -4.0273, 'year': '657', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Toledo', 'Abad de Agali y obispo de Toledo.'), ('en', 'Toledo', 'Abbot of Agali and bishop of Toledo.'), ('it', 'Toledo', 'Abate e vescovo.'), ('pt', 'Toledo', 'Abade e bispo.'), ('fr', 'Tolède', 'Abbé et évêque.'), ('de', 'Toledo', 'Abt und Bischof.'), ('la', 'Toletum', 'Abbas et episcopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Ildefonso', 'lead': 'Un canto de la antigua liturgia hispana, que Ildefonso rezaba en Toledo, y la Salve de Tomás Luis de Victoria en su versión de la catedral de Toledo.'},
                'en': {'title': 'Music for Saint Ildephonsus', 'lead': 'A chant of the ancient Hispanic liturgy that Ildephonsus prayed in Toledo, and Tomás Luis de Victoria’s Salve Regina in its Toledo Cathedral version.'}},
 'hymns': [
  {'title': 'Gratias Dei Patris', 'lang': 'la', 'sub': k('Canto mozárabe, liturgia hispana', 'Mozarabic chant, Hispanic liturgy', 'Canto mozarabico', 'Canto moçárabe', 'Chant mozarabe', 'Mozarabischer Gesang', 'Cantus Mozarabicus'),
   'note': k('Un canto del rito hispano o mozárabe, la liturgia propia de Hispania en tiempos de Ildefonso, que todavía se celebra en Toledo.', 'A chant of the Hispanic or Mozarabic rite, the liturgy of Spain in Ildephonsus’s time, still celebrated in Toledo.', '', '', '', '', ''),
   'listen': [listen('Canto mozárabe', 'chant', 'https://www.youtube.com/watch?v=1L1rMHXvrpE')]},
  {'title': 'Salve Regina · Victoria (versión toledana)', 'lang': 'la', 'sub': k('Antífona a 8 voces', 'Antiphon for 8 voices', 'Antifona a 8 voci', 'Antífona a 8 vozes', 'Antienne à 8 voix', 'Antiphon zu 8 Stimmen', 'Antiphona'),
   'note': k('La Salve del gran compositor de Ávila, en la versión que se cantaba en la catedral de Toledo, la ciudad de Ildefonso.', 'The Salve Regina of the great composer from Ávila, in the version sung at Toledo Cathedral, Ildephonsus’s city.', '', '', '', '', ''),
   'latin': ['Salve, Regina, mater misericordiae,\nvita, dulcedo et spes nostra, salve.'],
   'tr': k(['Dios te salve, Reina y Madre de misericordia,\nvida, dulzura y esperanza nuestra, Dios te salve.'], ['Hail, holy Queen, mother of mercy,\nour life, our sweetness and our hope.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Ensemble Plus Ultra', 'polyphony', 'https://www.youtube.com/watch?v=UgFtpeqVaNY')]},
  {'title': 'Ave maris stella', 'lang': 'la', 'sub': k('Himno gregoriano de las vísperas de la Virgen', 'Gregorian vespers hymn of the Virgin', 'Inno gregoriano', 'Hino gregoriano', 'Hymne grégorienne', 'Gregorianischer Hymnus', 'Hymnus'),
   'note': k('El himno del sábado de María: «Salve, estrella del mar».', 'The hymn for Mary’s Saturday: “Hail, star of the sea.”', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=83VCRk8nMkw')]}],
 'playlistLabel': k('San Ildefonso: escucha las tres piezas seguidas', 'Saint Ildephonsus: play all three pieces', 'Sant’Ildefonso: ascolta tutti i brani', 'Santo Ildefonso: ouve todas as peças', 'Saint Ildefonse : écoute les trois pièces', 'Heiliger Ildefons: alle Stücke anhören', 'S. Ildephonsus: omnia audi'),
 'bookDeep': {'links': [OX | {'lang': 'en'}, CE | {'lang': 'en'}],
  'es': {'title': 'Sobre la virginidad perpetua de Santa María', 'paras': [
   'Ildefonso escribió este libro siendo obispo de Toledo, entre los años 657 y 667. Su título completo dice que es contra tres que no creían: defiende la virginidad perpetua de María frente a quienes la negaban.',
   'Lo más conocido del libro es su comienzo: una larga oración a María. Ildefonso la llama su Señora y la Madre de su Señor, y le pide al Espíritu de Dios saber conocer, decir y amar lo que es verdad sobre ella.',
   'En esa oración la alaba como bendita entre las mujeres, elegida por Dios y saludada por el ángel, virgen que da a luz a Dios y permanece pura. Y termina prometiendo alabarla y servirla.',
   'Detrás de la defensa de la doctrina hay un hombre que ama. Ildefonso no escribe sobre María desde lejos: le habla a ella mientras escribe, como un hijo.',
   'Por este amor, los relatos posteriores contaron que la Virgen le regaló una casulla, y Toledo lo tiene como uno de sus grandes santos.',
   'Sigue sirviendo una idea sencilla: antes de hablar de Dios o de María, pedir el Espíritu Santo para hablar con verdad y con amor.',
   'Para un cuarto de hora, lee la descripción de la oración inicial en el registro del proyecto Cult of Saints de la Universidad de Oxford, en inglés.']},
  'en': {'title': 'On the Perpetual Virginity of Holy Mary', 'paras': [
   'Ildephonsus wrote this book as bishop of Toledo, between 657 and 667. Its full title says it is against three unbelievers: it defends Mary’s perpetual virginity against those who denied it.',
   'The best-known part of the book is its beginning: a long prayer to Mary. Ildephonsus calls her his Lady and the Mother of his Lord, and asks the Spirit of God to know, speak and love what is true of her.',
   'In that prayer he praises her as blessed among women, chosen by God and greeted by the angel, a virgin who gives birth to God and remains pure. And he ends by promising to praise and serve her.',
   'Behind the defense of doctrine is a man who loves. Ildephonsus does not write about Mary from a distance: he speaks to her as he writes, like a son.',
   'Because of this love, later accounts told that the Virgin gave him a chasuble, and Toledo honors him as one of its great saints.',
   'One simple idea still helps: before speaking of God or of Mary, ask the Holy Spirit to speak truthfully and lovingly.',
   'For a quarter of an hour, read the description of the opening prayer in the Cult of Saints record of the University of Oxford.']}}}

if __name__ == '__main__':
    build(D)
