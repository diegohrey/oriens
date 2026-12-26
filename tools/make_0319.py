import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 19 de marzo de 2027: solemnidad de San José, esposo de la Virgen María', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-19'}
RC = {'label': 'Juan Pablo II · Redemptoris custos, sobre San José, 15 de agosto de 1989 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_exhortations/documents/hf_jp-ii_exh_15081989_redemptoris-custos.html'}
RCEN = {'label': 'John Paul II · Redemptoris custos, on Saint Joseph, August 15, 1989 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_exhortations/documents/hf_jp-ii_exh_15081989_redemptoris-custos.html'}

AM = ('San José, / esposo de la Virgen María, / hombre justo y silencioso, / hoy toda la Iglesia celebra tu fiesta con alegría, / en medio de la Cuaresma. // '
      'Cuando no entendías, / Dios te habló en sueños: / José, hijo de David, / no temas recibir a María, tu esposa. / Y al despertar, / hiciste lo que el ángel del Señor te había mandado. // '
      'Cuidaste a Jesús y a María, / los llevaste a Egipto para protegerlos, / les diste una casa en Nazaret, / y enseñaste a Jesús tu oficio de carpintero. // '
      'Como Abrahán, / creíste esperando contra toda esperanza. // '
      'San José, / custodio del Redentor, / cuida de nuestras familias, / de los padres, de los trabajadores / y de toda la Iglesia. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche, / como San José, / deja en las manos de Dios lo que no entiendes. / Él te habla también / en el silencio y en la noche. // '
      'Reza por tu padre, / esté aquí o ya en el cielo, / y por todos los que trabajan / para cuidar a su familia, / con cansancio y con amor. // '
      'San José, / patrono de la Iglesia / y de las familias, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Joseph, husband of the Virgin Mary, just and silent man, today the whole Church joyfully celebrates your feast, in the middle of Lent. When you did not understand, God spoke to you in dreams: Joseph, son of David, do not be afraid to take Mary as your wife. And when you awoke, you did as the angel of the Lord had commanded you. '
         'You cared for Jesus and Mary, took them to Egypt to protect them, gave them a home in Nazareth and taught Jesus your trade as a carpenter. Like Abraham, you believed, hoping against hope. Saint Joseph, guardian of the Redeemer, watch over our families, fathers, workers and the whole Church. Amen.')

D = {'date': '2027-03-19', 'slug': 'san-jose', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San José', 'title': 'Esposo de la Virgen María', 'am': AM, 'pm': PM,
  'liturgy': 'Solemnidad de San José, esposo de la Virgen María · 2 Sam 7,4-5a.12-14a.16; Sal 89; Rom 4,13.16-18.22; Mt 1,16.18-21.24a o Lc 2,41-51a',
  'virtue': 'La fidelidad callada',
  'gesture': 'Hoy da gracias a Dios por tu padre o por quien te cuidó.',
  'life': ['José era descendiente del rey David y vivía en Nazaret, en Galilea. Estaba comprometido con María cuando ella, antes de vivir juntos, esperaba un hijo por obra del Espíritu Santo. El evangelio de Mateo lo llama «hombre justo», y cuenta que pensaba dejarla en secreto para no exponerla.',
           'Entonces un ángel del Señor le habló en sueños: José, hijo de David, no temas recibir a María, tu esposa, porque lo que ha concebido viene del Espíritu Santo. Le pondrás por nombre Jesús. Al despertar, José hizo lo que el ángel le había mandado.',
           'Cuidó a María y al Niño en Belén, los llevó a Egipto para protegerlos y volvió con ellos a Nazaret. Allí era conocido como el carpintero, y Jesús era llamado «el hijo del carpintero». Cuando Jesús tenía doce años, lo buscó con María durante tres días hasta encontrarlo en el templo.',
           'Los evangelios no recogen ninguna palabra suya: hablan sus obras. El beato Pío IX lo declaró patrono de la Iglesia universal en 1870, León XIII le dedicó la encíclica Quamquam pluries en 1889, y San Juan Pablo II la exhortación Redemptoris custos cien años después.'],
  'facts': ['Los evangelios no recogen ninguna palabra de José.', 'Era carpintero en Nazaret.', 'Es patrono de la Iglesia universal desde 1870.'],
  'book': {'title': 'Redemptoris custos', 'author': 'Juan Pablo II, 1989', 'quote': 'Llamado a ser el Custodio del Redentor…', 'cite': 'Redemptoris custos, 1', 'note': 'La exhortación de Juan Pablo II sobre la figura y la misión de San José en la vida de Cristo y de la Iglesia.'},
  'sources': [EV, RC],
  'nameNote': '«José» viene del hebreo Yosef, «Dios añadirá».'},
 'en': {'name': 'Saint Joseph', 'title': 'Husband of the Virgin Mary', 'prayer': PR_EN,
  'liturgy': 'Solemnity of Saint Joseph, Husband of the Blessed Virgin Mary · 2 Sm 7:4-5a, 12-14a, 16; Ps 89; Rom 4:13, 16-18, 22; Mt 1:16, 18-21, 24a or Lk 2:41-51a',
  'virtue': 'Quiet faithfulness',
  'gesture': 'Today thank God for your father or for whoever cared for you.',
  'life': ['Joseph was a descendant of King David and lived in Nazareth, in Galilee. He was betrothed to Mary when she, before they lived together, was found with child by the Holy Spirit. Matthew’s Gospel calls him “a just man,” and tells that he planned to send her away quietly so as not to expose her.',
           'Then an angel of the Lord spoke to him in a dream: Joseph, son of David, do not be afraid to take Mary as your wife, for what is conceived in her is from the Holy Spirit. You shall call him Jesus. When Joseph awoke, he did as the angel had commanded him.',
           'He cared for Mary and the Child in Bethlehem, took them to Egypt to protect them and returned with them to Nazareth. There he was known as the carpenter, and Jesus was called “the carpenter’s son.” When Jesus was twelve, he searched for him with Mary for three days until finding him in the temple.',
           'The Gospels record no word of his: his deeds speak. Blessed Pius IX declared him patron of the universal Church in 1870, Leo XIII devoted the encyclical Quamquam pluries to him in 1889, and Saint John Paul II the exhortation Redemptoris custos a hundred years later.'],
  'facts': ['The Gospels record no word of Joseph.', 'He was a carpenter in Nazareth.', 'He has been patron of the universal Church since 1870.'],
  'book': {'title': 'Redemptoris custos', 'author': 'John Paul II, 1989', 'quote': '', 'cite': '', 'note': 'John Paul II’s exhortation on the person and mission of Saint Joseph in the life of Christ and the Church.'},
  'sources': [RCEN],
  'nameNote': '“Joseph” comes from the Hebrew Yosef, “God will add.”'},
 'short': {
  'it': ('San Giuseppe', 'Sposo della Vergine Maria', 'Oggi ringrazia Dio per tuo padre o per chi ti ha curato.', 'San Giuseppe, custode del Redentore, prega per noi. Amen.', 'L’uomo giusto che custodì Gesù e Maria.', 'La fedeltà silenziosa'),
  'pt': ('São José', 'Esposo da Virgem Maria', 'Hoje agradece a Deus pelo teu pai ou por quem cuidou de ti.', 'São José, guarda do Redentor, rogai por nós. Amém.', 'O homem justo que guardou Jesus e Maria.', 'A fidelidade silenciosa'),
  'fr': ('Saint Joseph', 'Époux de la Vierge Marie', 'Aujourd’hui, remercie Dieu pour ton père ou pour qui a pris soin de toi.', 'Saint Joseph, gardien du Rédempteur, prie pour nous. Amen.', 'L’homme juste qui garda Jésus et Marie.', 'La fidélité silencieuse'),
  'de': ('Heiliger Josef', 'Bräutigam der Jungfrau Maria', 'Danke Gott heute für deinen Vater oder für den, der für dich sorgte.', 'Heiliger Josef, Beschützer des Erlösers, bitte für uns. Amen.', 'Der Gerechte, der Jesus und Maria behütete.', 'Stille Treue'),
  'la': ('Sanctus Ioseph', 'Sponsus Beatae Mariae Virginis', 'Hodie Deo gratias age pro patre tuo.', 'Sancte Ioseph, custos Redemptoris, ora pro nobis. Amen.', 'Vir iustus qui Iesum et Mariam custodivit.', 'Fidelitas tacita')},
 'bookShort': ('Redemptoris custos', 'Ioannes Paulus II'),
 'names': {'la': 'Ioseph', 'es': 'José', 'it': 'Giuseppe', 'pt': 'José', 'fr': 'Joseph', 'en': 'Joseph', 'de': 'Josef', 'pl': 'Józef', 'tl': 'Jose', 'sw': 'Yosefu'},
 'feast': k('19 de marzo', 'March 19', '19 marzo', '19 de março', '19 mars', '19. März', 'XIV Kalendas Apriles'),
 'places': [
  {'lat': 32.7019, 'lon': 35.3033, 'year': '1', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nazaret', 'Su casa y su taller de carpintero.'), ('en', 'Nazareth', 'His home and carpenter’s workshop.'), ('it', 'Nazaret', 'La casa e la bottega.'), ('pt', 'Nazaré', 'A casa e a oficina.'), ('fr', 'Nazareth', 'La maison et l’atelier.'), ('de', 'Nazaret', 'Haus und Werkstatt.'), ('la', 'Nazareth', 'Domus et officina.')]}},
  {'lat': 31.7054, 'lon': 35.2024, 'year': '-4', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Belén', 'Allí nació Jesús, bajo su cuidado.'), ('en', 'Bethlehem', 'Jesus was born here, in his care.'), ('it', 'Betlemme', 'Nascita di Gesù.'), ('pt', 'Belém', 'Nascimento de Jesus.'), ('fr', 'Bethléem', 'Naissance de Jésus.'), ('de', 'Betlehem', 'Geburt Jesu.'), ('la', 'Bethlehem', 'Nativitas Iesu.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San José', 'lead': 'El himno de las Vísperas de San José, «Te Ioseph celebrent», el canto gregoriano «Iustus ut palma florebit», «el justo florecerá como la palmera», y el salmo 89 del día, «Misericordias Domini in aeternum cantabo», en la música de Mozart.'},
                'en': {'title': 'Music for Saint Joseph', 'lead': 'The Vespers hymn of Saint Joseph, “Te Ioseph celebrent,” the Gregorian chant “Iustus ut palma florebit,” “the just man shall flourish like the palm tree,” and the day’s Psalm 89, “Misericordias Domini in aeternum cantabo,” set by Mozart.'}},
 'hymns': [
  {'title': 'Te Ioseph celebrent', 'lang': 'la', 'sub': k('Himno gregoriano de San José', 'Gregorian hymn of Saint Joseph', 'Inno gregoriano di san Giuseppe', 'Hino gregoriano de São José', 'Hymne grégorienne de saint Joseph', 'Gregorianischer Josefshymnus', 'Hymnus Sancti Ioseph'),
   'note': k('«Que te celebren, José, los ejércitos del cielo»: el himno de las Vísperas de su fiesta.', '“Let the hosts of heaven celebrate you, Joseph”: the Vespers hymn of his feast.', '', '', '', '', ''),
   'listen': [listen('Meditation and Hymns', 'chant', 'https://www.youtube.com/watch?v=5owi6_6TbwI')]},
  {'title': 'Iustus ut palma florebit', 'lang': 'la', 'sub': k('Canto gregoriano, salmo 92', 'Gregorian chant, Psalm 92', 'Canto gregoriano', 'Canto gregoriano', 'Chant grégorien', 'Gregorianischer Gesang', 'Cantus Gregorianus'),
   'note': k('«El justo florecerá como la palmera»: el canto de la misa de San José, el hombre justo.', '“The just man shall flourish like the palm tree”: the chant of the Mass of Saint Joseph, the just man.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=tGhxrpDFpjM')]},
  {'title': 'Misericordias Domini · Mozart', 'lang': 'la', 'sub': k('Ofertorio sobre el salmo 89, KV 222', 'Offertory on Psalm 89, K. 222', 'Offertorio sul Salmo 89', 'Ofertório sobre o Salmo 89', 'Offertoire sur le psaume 89', 'Offertorium über Psalm 89', 'Offertorium'),
   'note': k('«Cantaré eternamente las misericordias del Señor»: el salmo responsorial de hoy, sobre la fidelidad de Dios a la casa de David.', '“I will sing for ever of the mercies of the Lord”: today’s responsorial psalm, on God’s faithfulness to the house of David.', '', '', '', '', ''),
   'listen': [listen('Anthony Mondon', 'orchestra', 'https://www.youtube.com/watch?v=u5dGgwydwG4')]}],
 'playlistLabel': k('San José: escucha las tres piezas seguidas', 'Saint Joseph: play all three pieces', 'San Giuseppe: ascolta tutti i brani', 'São José: ouve todas as peças', 'Saint Joseph : écoute les trois pièces', 'Heiliger Josef: alle Stücke anhören', 'Sanctus Ioseph: omnia audi'),
 'bookDeep': {'links': [RC | {'lang': 'es'}, RCEN | {'lang': 'en'}],
  'es': {'title': 'Redemptoris custos', 'paras': [
   'El 15 de agosto de 1989, solemnidad de la Asunción, San Juan Pablo II publicó Redemptoris custos, «el custodio del Redentor», al cumplirse cien años de la encíclica Quamquam pluries de León XIII sobre San José.',
   'Empieza recordando la vocación de José: llamado a ser el custodio del Redentor, hizo lo que le había mandado el ángel del Señor y recibió a su esposa.',
   'El primer capítulo recorre los evangelios. El segundo presenta a José como depositario del misterio de Dios, el primero, después de María, en conocer el secreto de la Encarnación.',
   'El tercero habla de José como el varón justo y el esposo de María, y el cuarto del trabajo como expresión de amor: en el taller de Nazaret, el Hijo de Dios aprendió a trabajar con manos de hombre.',
   'El quinto capítulo trata del primado de la vida interior: el silencio de José está lleno de contemplación. El sexto lo presenta como patrono de la Iglesia de nuestro tiempo.',
   'Es un texto sereno y cercano, ideal para leer en su fiesta, sobre todo para los padres de familia y para quienes trabajan con sus manos.',
   'El texto está gratis en la página del Vaticano. El capítulo sobre el trabajo se lee en diez minutos.']},
  'en': {'title': 'Redemptoris custos', 'paras': [
   'On August 15, 1989, the solemnity of the Assumption, Saint John Paul II published Redemptoris custos, “the guardian of the Redeemer,” on the centenary of Leo XIII’s encyclical Quamquam pluries on Saint Joseph.',
   'It begins by recalling Joseph’s vocation: called to be the guardian of the Redeemer, he did as the angel of the Lord commanded him and took his wife.',
   'The first chapter goes through the Gospels. The second presents Joseph as the depositary of the mystery of God, the first after Mary to know the secret of the Incarnation.',
   'The third speaks of Joseph as the just man and the husband of Mary, and the fourth of work as an expression of love: in the Nazareth workshop, the Son of God learned to work with human hands.',
   'The fifth chapter deals with the primacy of the interior life: Joseph’s silence is full of contemplation. The sixth presents him as patron of the Church in our day.',
   'It is a serene and accessible text, ideal for reading on his feast, especially for fathers and for those who work with their hands.',
   'The text is free on the Vatican website, in English and Spanish. The chapter on work can be read in ten minutes.']}}}

if __name__ == '__main__':
    build(D)
