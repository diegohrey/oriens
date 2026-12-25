import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 18 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-18'}
VS = {'label': 'Vatican State · Saint of the day: Saint Margaret of Hungary (vaticanstate.va)', 'url': 'https://vaticanstate.va/en/state-and-government/general-informations/saint-of-the-day/3481-january-18-saint-margaret-of-hungary.html'}
CE = {'label': 'Catholic Encyclopedia · St. Margaret of Hungary (New Advent)', 'url': 'https://www.newadvent.org/cathen/09654a.htm'}
UR = {'label': 'Concilio Vaticano II · Unitatis redintegratio, decreto sobre el ecumenismo, 1964 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19641121_unitatis-redintegratio_sp.html'}
UREN = {'label': 'Second Vatican Council · Unitatis redintegratio, Decree on Ecumenism, 1964 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19641121_unitatis-redintegratio_en.html'}
LEO = {'label': 'León XIV · Catequesis sobre Unitatis redintegratio, 2 de diciembre de 2026 (vatican.va)', 'url': 'https://www.vatican.va/content/leo-xiv/es/audiences/2026/documents/20261202-udienza-generale.html'}

AM = ('Santa Margarita de Hungría, / eras hija de un rey, / y elegiste la vida sencilla del convento / en una isla del río Danubio. // '
      'Te ofrecieron casarte con un rey / y dijiste que no, / porque tu corazón ya era de Cristo. // '
      'Cocinabas, / lavabas la ropa / y cuidabas a las hermanas enfermas / como la última de la casa. // '
      'Y cuando tu padre y tu hermano se pelearon, / trabajaste para que hicieran las paces. // '
      'Hoy empieza la semana de oración / por la unidad de los cristianos. / Ruega para que los que creemos en Jesús / dejemos de dividirnos / y aprendamos a rezar juntos. // '
      'Enséñanos a servir sin buscar el primer lugar, / y a ser puentes de paz / en nuestra familia / y en nuestro barrio. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Jesús le pidió al Padre / que todos los suyos fueran uno. // '
      'Esta noche reza por los cristianos de otras iglesias / que conoces: / un vecino, / un compañero, / un familiar. / Pide por ellos con cariño. // '
      'Y si tienes un pleito pendiente en casa, / pídele a Dios la humildad / de dar el primer paso, / como Margarita entre su padre y su hermano. // '
      'Santa Margarita, / ruega por nosotros / y por la paz de nuestras familias. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Margaret of Hungary, you were a king’s daughter, and you chose the simple life of the convent on an island in the river Danube. They offered you marriage to a king and you said no, because your heart already belonged to Christ. '
         'You cooked, washed clothes and cared for the sick sisters as the least in the house. And when your father and your brother quarrelled, you worked to bring them to peace. '
         'Today the week of prayer for Christian unity begins. Pray that we who believe in Jesus may stop dividing ourselves and learn to pray together. Teach us to serve without seeking the first place, and to be bridges of peace in our family and our neighborhood. Amen.')

D = {'date': '2027-01-18', 'slug': 'santa-margarita-de-hungria', 'kind': 'saint', 'era': 'medieval',
 'es': {'name': 'Santa Margarita de Hungría', 'title': 'Virgen, monja dominica', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la II semana del tiempo ordinario · se recuerda a Santa Margarita de Hungría · empieza la Semana de oración por la unidad de los cristianos',
  'virtue': 'La humildad que hace la paz',
  'gesture': 'Hoy reza el Padrenuestro por la unidad de los cristianos, o da el primer paso para hacer las paces con alguien.',
  'life': ['Margarita nació en 1242, probablemente en el castillo de Turóc. Era hija del rey Béla IV de Hungría y de la reina María, de origen bizantino. Sus padres habían prometido consagrar a Dios a una hija si nacía después de la invasión de los mongoles.',
           'Hacia los cuatro años fue llevada al monasterio de las dominicas de Veszprém. Más tarde pasó al convento de Santa María, que su padre fundó en una pequeña isla del Danubio, junto a Buda. Esa isla lleva hoy su nombre: la isla Margarita, en Budapest.',
           'Hizo sus votos en 1254 y recibió el velo en 1261. Rechazó varios matrimonios por razones políticas, entre ellos con el rey Otakar II de Bohemia. En el convento hacía con gusto los trabajos más humildes: cocinar, lavar la ropa y cuidar a las hermanas enfermas. También ayudó a reconciliar a su padre con su hermano Esteban, que se habían enfrentado.',
           'Partió hacia Dios el 18 de enero de 1270 en el convento de la isla. Su culto empezó muy pronto, y en 1943 el papa Pío XII reconoció oficialmente su santidad.'],
  'facts': ['La isla del Danubio donde vivió, en Budapest, lleva hoy su nombre, según el Estado de la Ciudad del Vaticano.', 'Rechazó casarse con el rey Otakar II de Bohemia para seguir en el convento.', 'El papa Pío XII reconoció oficialmente su santidad en 1943.'],
  'book': {'title': 'Unitatis redintegratio', 'author': 'Concilio Vaticano II, 1964', 'quote': 'El verdadero ecumenismo no puede darse sin la conversión interior.', 'cite': 'Unitatis redintegratio, 7', 'note': 'El decreto del Concilio sobre la unidad de los cristianos, para empezar la semana de oración por la unidad.'},
  'sources': [VS, CE, EV],
  'nameNote': '«Margarita» viene del griego margarítes, «perla». En húngaro se dice Margit.'},
 'en': {'name': 'Saint Margaret of Hungary', 'title': 'Virgin, Dominican nun', 'prayer': PR_EN,
  'liturgy': 'Monday of the Second Week in Ordinary Time · Saint Margaret of Hungary is remembered · the Week of Prayer for Christian Unity begins',
  'virtue': 'Humility that makes peace',
  'gesture': 'Today pray the Our Father for Christian unity, or take the first step to make peace with someone.',
  'life': ['Margaret was born in 1242, probably at the castle of Turóc. She was the daughter of King Béla IV of Hungary and Queen Maria, of Byzantine origin. Her parents had promised to consecrate a daughter to God if one was born after the Mongol invasion.',
           'At about four she was taken to the Dominican convent of Veszprém. Later she moved to the convent of Saint Mary, which her father founded on a small island in the Danube near Buda. That island bears her name today: Margaret Island, in Budapest.',
           'She made her vows in 1254 and received the veil in 1261. She refused several political marriages, among them one with King Ottokar II of Bohemia. In the convent she gladly did the humblest work: cooking, washing clothes and caring for the sick sisters. She also helped reconcile her father with her brother Stephen after they had fought.',
           'She went home to God on January 18, 1270, in the island convent. Devotion to her began very early, and in 1943 Pope Pius XII officially recognized her sanctity.'],
  'facts': ['The Danube island where she lived, in Budapest, bears her name today, according to Vatican City State.', 'She refused to marry King Ottokar II of Bohemia in order to stay in the convent.', 'Pope Pius XII officially recognized her sanctity in 1943.'],
  'book': {'title': 'Unitatis redintegratio', 'author': 'Second Vatican Council, 1964', 'quote': '', 'cite': '', 'note': 'The Council’s decree on Christian unity, to begin the week of prayer for unity.'},
  'sources': [VS, CE],
  'nameNote': '“Margaret” comes from the Greek margarites, “pearl.” In Hungarian it is Margit.'},
 'short': {
  'it': ('Santa Margherita d’Ungheria', 'Vergine, monaca domenicana', 'Oggi prega per l’unità dei cristiani.', 'Santa Margherita, insegnaci a servire e a fare la pace. Amen.', 'Figlia del re Béla IV, scelse il convento sull’isola del Danubio che oggi porta il suo nome.', 'L’umiltà che fa la pace'),
  'pt': ('Santa Margarida da Hungria', 'Virgem, monja dominicana', 'Hoje reza pela unidade dos cristãos.', 'Santa Margarida, ensina-nos a servir e a fazer a paz. Amém.', 'Filha do rei Béla IV, escolheu o convento na ilha do Danúbio que hoje tem o seu nome.', 'A humildade que faz a paz'),
  'fr': ('Sainte Marguerite de Hongrie', 'Vierge, moniale dominicaine', 'Aujourd’hui, prie pour l’unité des chrétiens.', 'Sainte Marguerite, apprends-nous à servir et à faire la paix. Amen.', 'Fille du roi Béla IV, elle choisit le couvent sur l’île du Danube qui porte aujourd’hui son nom.', 'L’humilité qui fait la paix'),
  'de': ('Heilige Margareta von Ungarn', 'Jungfrau, Dominikanerin', 'Bete heute für die Einheit der Christen.', 'Heilige Margareta, lehre uns dienen und Frieden stiften. Amen.', 'Die Tochter König Bélas IV. wählte das Kloster auf der Donauinsel, die heute ihren Namen trägt.', 'Demut, die Frieden stiftet'),
  'la': ('Sancta Margarita Hungarica', 'Virgo, monialis Ordinis Praedicatorum', 'Hodie pro unitate christianorum ora.', 'Sancta Margarita, doce nos servire et pacem facere. Amen.', 'Filia regis Belae IV, in insula Danubii vixit.', 'Humilitas pacifica')},
 'bookShort': ('Unitatis redintegratio', 'Concilium Vaticanum II'),
 'names': {'la': 'Margarita', 'es': 'Margarita', 'it': 'Margherita', 'pt': 'Margarida', 'fr': 'Marguerite', 'en': 'Margaret', 'de': 'Margareta', 'pl': 'Małgorzata', 'tl': 'Margarita', 'sw': 'Margareta'},
 'feast': k('18 de enero', 'January 18', '18 gennaio', '18 de janeiro', '18 janvier', '18. Januar', 'Die XVIII Ianuarii'),
 'places': [
  {'lat': 47.0930, 'lon': 17.9110, 'year': '1246', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Veszprém', 'De niña vive con las dominicas.'), ('en', 'Veszprém', 'As a child she lives with the Dominican nuns.'), ('it', 'Veszprém', 'Bambina presso le domenicane.'), ('pt', 'Veszprém', 'Criança junto das dominicanas.'), ('fr', 'Veszprém', 'Enfant chez les dominicaines.'), ('de', 'Veszprém', 'Als Kind bei den Dominikanerinnen.'), ('la', 'Vesprimium', 'Puella apud moniales.')]}},
  {'lat': 47.5270, 'lon': 19.0470, 'year': '1270', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Isla Margarita, Budapest', 'Vive y parte hacia Dios en el convento de la isla.'), ('en', 'Margaret Island, Budapest', 'Lives and goes home to God in the island convent.'), ('it', 'Isola Margherita, Budapest', 'Vive nel convento dell’isola.'), ('pt', 'Ilha Margarida, Budapeste', 'Vive no convento da ilha.'), ('fr', 'Île Marguerite, Budapest', 'Vit au couvent de l’île.'), ('de', 'Margareteninsel, Budapest', 'Lebt im Inselkloster.'), ('la', 'Insula Margaritae', 'In monasterio insulae vivit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Margarita de Hungría', 'lead': 'La Salve de los dominicos, un antiguo canto húngaro a la Virgen y el canto de Taizé que reúne a cristianos de muchas iglesias.'},
                'en': {'title': 'Music for Saint Margaret of Hungary', 'lead': 'The Dominican Salve Regina, an old Hungarian hymn to the Virgin, and the Taizé chant that gathers Christians of many churches.'}},
 'hymns': [
  {'title': 'Salve Regina · canto dominico', 'lang': 'la', 'sub': k('Antífona mariana en la tradición dominica', 'Marian antiphon in the Dominican tradition', 'Antifona mariana domenicana', 'Antífona mariana dominicana', 'Antienne mariale dominicaine', 'Dominikanisches Salve Regina', 'Antiphona Ordinis Praedicatorum'),
   'note': k('La antífona que las comunidades dominicas cantan al final del día, como la cantaba Margarita con sus hermanas.', 'The antiphon Dominican communities sing at the end of the day, as Margaret would have with her sisters.', '', '', '', '', ''),
   'latin': ['Salve, Regina, mater misericordiae,\nvita, dulcedo et spes nostra, salve.'],
   'tr': k(['Dios te salve, Reina y Madre de misericordia,\nvida, dulzura y esperanza nuestra, Dios te salve.'], ['Hail, holy Queen, mother of mercy,\nour life, our sweetness and our hope.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Dominicana', 'chant', 'https://www.youtube.com/watch?v=PwM3C0_WpTw')]},
  {'title': 'Boldogasszony anyánk', 'lang': 'hu', 'sub': k('Antiguo himno húngaro a la Virgen', 'Old Hungarian hymn to the Virgin', 'Antico inno ungherese alla Vergine', 'Antigo hino húngaro à Virgem', 'Ancien hymne hongrois à la Vierge', 'Altes ungarisches Marienlied', 'Hymnus Hungaricus'),
   'note': k('«Señora nuestra, Madre nuestra»: un canto con que los húngaros encomiendan su tierra a María, en la voz de Márta Sebestyén.', '“Our Lady, our Mother”: a hymn with which Hungarians entrust their land to Mary, sung by Márta Sebestyén.', '', '', '', '', ''),
   'listen': [listen('Márta Sebestyén', 'voice', 'https://www.youtube.com/watch?v=fqhAEM4XAJw')]},
  {'title': 'Ubi caritas · Taizé', 'lang': 'la', 'sub': k('Canto de Jacques Berthier para Taizé', 'Chant by Jacques Berthier for Taizé', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Cantus Taizé'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: un canto sencillo que cantan juntos cristianos de muchas iglesias.', '“Where charity and love are, God is there”: a simple chant sung together by Christians of many churches.', '', '', '', '', ''),
   'listen': [listen('Notre Dame Newman Centre', 'choir', 'https://www.youtube.com/watch?v=4KtCBx3sTrs')]}],
 'playlistLabel': k('Santa Margarita: escucha las tres piezas seguidas', 'Saint Margaret: play all three pieces', 'Santa Margherita: ascolta tutti i brani', 'Santa Margarida: ouve todas as peças', 'Sainte Marguerite : écoute les trois pièces', 'Heilige Margareta: alle Stücke anhören', 'S. Margarita: omnia audi'),
 'bookDeep': {'links': [UR | {'lang': 'es'}, UREN | {'lang': 'en'}, LEO | {'lang': 'es'}],
  'es': {'title': 'Unitatis redintegratio', 'paras': [
   'El Concilio Vaticano II aprobó este decreto sobre el ecumenismo, y el papa Pablo VI lo promulgó el 21 de noviembre de 1964 en Roma. Su nombre, en latín, quiere decir «el restablecimiento de la unidad».',
   'Empieza diciendo que promover la unidad de todos los cristianos es uno de los fines principales del Concilio. La división, dice el texto, se opone abiertamente a la voluntad de Cristo y es un obstáculo para que el mundo crea en el Evangelio.',
   'El primer capítulo explica los principios católicos sobre el ecumenismo: la unidad de la Iglesia y la relación de los hermanos separados con la Iglesia católica. El segundo habla de la práctica: la renovación de la Iglesia, la conversión del corazón, la oración en común, conocerse mejor y trabajar juntos.',
   'Una frase resume el espíritu del documento: el verdadero ecumenismo no puede darse sin la conversión interior. El decreto pide humildad, mansedumbre y la capacidad de pedir perdón.',
   'Llama a la conversión del corazón, a la santidad de vida y a la oración por la unidad «el alma de todo el movimiento ecuménico». Por eso la semana de oración que empieza hoy no es un detalle: es el centro.',
   'El tercer capítulo habla con respeto de las Iglesias de Oriente y de las comunidades cristianas de Occidente, reconociendo lo que tienen de bueno.',
   'Para un cuarto de hora, lee los números 1, 7 y 8, gratis en la página del Vaticano. El papa León XIV dedicó a este decreto su catequesis del 2 de diciembre de 2026.']},
  'en': {'title': 'Unitatis redintegratio', 'paras': [
   'The Second Vatican Council approved this decree on ecumenism, and Pope Paul VI promulgated it on November 21, 1964, in Rome. Its Latin name means “the restoration of unity.”',
   'It begins by saying that promoting the unity of all Christians is one of the principal aims of the Council. Division, the text says, openly contradicts the will of Christ and is a stumbling block for the world’s belief in the Gospel.',
   'The first chapter sets out Catholic principles on ecumenism: the unity of the Church and the relation of separated brethren to the Catholic Church. The second is about practice: renewal of the Church, conversion of heart, common prayer, getting to know one another and working together.',
   'One sentence sums up its spirit: there can be no true ecumenism without interior conversion. The decree asks for humility, gentleness and the ability to ask forgiveness.',
   'It calls conversion of heart, holiness of life and prayer for unity “the soul of the whole ecumenical movement.” So the week of prayer that begins today is not a detail: it is the center.',
   'The third chapter speaks with respect of the Eastern Churches and the Christian communities of the West, recognizing what is good in them.',
   'For a quarter of an hour, read numbers 1, 7 and 8, free on the Vatican website.']}}}

if __name__ == '__main__':
    build(D)
