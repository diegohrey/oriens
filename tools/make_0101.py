import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

M = json.load(open(os.path.join(ROOT, 'content/music.json')))
EV = {'label': 'Vatican News · Evangelio del día (Lc 2,16-21)', 'url': 'https://www.vaticannews.va/es/evangelio-de-hoy/2027/01/01.html'}
LG_ES = 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_sp.html'
LG_EN = 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_en.html'

AM = ('Santa María, / Madre de Dios / y Madre nuestra, // hoy empieza un año nuevo / y lo ponemos en tus manos / antes de que lo llenemos de planes. // '
      'Tú guardabas todas las cosas / y las meditabas en tu corazón. // Enséñanos a guardar lo bueno / y a soltar lo que pesa. // '
      'Cuida a las familias que hoy empiezan el año con miedo, / a los enfermos / y a los que no tienen trabajo. // Pon tu mano sobre Colombia, / Madre, / y danos un corazón que construya la paz. // '
      'Bendice cada día que viene, / cada amanecer / y cada noche. // Ruega por la paz del mundo / y por la paz de nuestra casa. // '
      'Que el Señor nos bendiga / y nos haga brillar su rostro. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El Concilio Vaticano Segundo llamó a María / madre de la Iglesia / y signo de esperanza segura. // '
      'Termina el primer día del año. / Gracias por todo lo que trajo. // Si hoy hiciste propósitos, / ponlos en sus manos: / ella sabe acompañar lo que empieza. // '
      'Bajo tu amparo nos acogemos, / santa Madre de Dios: / no desprecies nuestras súplicas. // '
      'Que ella cuide cada noche / de los días que vienen. / Duerme tranquilo: / no estás solo. // Amén.')
PR_EN = ('Holy Mary, Mother of God and our Mother, today a new year begins and we place it in your hands before we fill it with plans. You kept all these things '
         'and pondered them in your heart. Teach us to keep what is good and to let go of what weighs us down. Look after the families who begin the year in fear, the sick and those without work. Place your hand on Colombia, Mother, and give us hearts that build peace. Bless each coming day, each sunrise and each night. '
         'Pray for peace in the world and for peace in our home. May the Lord bless us and make his face shine upon us. Amen.')

D = {'date': '2027-01-01', 'slug': 'santa-maria-madre-de-dios', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Santa María, Madre de Dios', 'title': 'Primer día del año', 'am': AM, 'pm': PM,
  'liturgy': 'Solemnidad de Santa María, Madre de Dios · Octava de Navidad · Jornada Mundial de la Paz',
  'virtue': 'La confianza de quien pone el año en manos de Dios',
  'gesture': 'Hoy bendice a los de tu casa con la bendición de Aarón: «El Señor te bendiga y te proteja».',
  'life': ['El primer día del año, la Iglesia cierra la Octava de Navidad mirando a María. La llama con el título más grande que tiene: Madre de Dios, porque el Niño que nació de ella es verdaderamente Dios.',
           'Ese título fue proclamado en el Concilio de Éfeso, en el año 431. Los fieles de la ciudad celebraron la noticia con antorchas por las calles. En griego se dice Theotokos, «la que dio a luz a Dios».',
           'El Evangelio de hoy (Lc 2,16-21) cuenta que los pastores encontraron a María, a José y al Niño, y que María conservaba todas estas cosas y las meditaba en su corazón. A los ocho días le pusieron el nombre de Jesús, «Dios salva».',
           'Desde 1968, por deseo de San Pablo VI, el 1 de enero es también la Jornada Mundial de la Paz. La primera lectura trae la bendición que Dios enseñó a Moisés: «El Señor te bendiga y te proteja» (Nm 6,24).'],
  'facts': ['El Concilio de Éfeso proclamó a María Theotokos, «Madre de Dios», en el año 431.', 'San Pablo VI instituyó la Jornada Mundial de la Paz, que se celebra cada 1 de enero desde 1968.', 'Es el octavo día después de la Navidad, el día en que, según San Lucas, el Niño recibió el nombre de Jesús (Lc 2,21).'],
  'book': {'title': 'Lumen gentium, capítulo VIII', 'author': 'Concilio Vaticano II, 1964', 'quote': '', 'cite': '', 'note': 'El último capítulo de la constitución del Concilio sobre la Iglesia está dedicado a María, Madre de Dios, en el misterio de Cristo y de la Iglesia.'},
  'sources': [EV],
  'nameNote': '«Madre de Dios» no es un nombre: es el título que la Iglesia da a María porque su Hijo es Dios.'},
 'en': {'name': 'Mary, the Holy Mother of God', 'title': 'First day of the year', 'prayer': PR_EN,
  'liturgy': 'Solemnity of Mary, the Holy Mother of God · Octave of Christmas · World Day of Peace',
  'virtue': 'The trust of one who places the year in God’s hands',
  'gesture': 'Today bless those at home with Aaron’s blessing: “The Lord bless you and keep you.”',
  'life': ['On the first day of the year the Church closes the Octave of Christmas by looking at Mary. It calls her by her greatest title: Mother of God, because the Child born of her is truly God.',
           'That title was proclaimed at the Council of Ephesus in 431. The faithful of the city celebrated the news with torches in the streets. In Greek it is Theotokos, “she who gave birth to God.”',
           'Today’s Gospel (Lk 2:16-21) tells that the shepherds found Mary, Joseph and the Child, and that Mary kept all these things, reflecting on them in her heart. After eight days he was given the name Jesus, “God saves.”',
           'Since 1968, at the wish of Saint Paul VI, January 1 is also the World Day of Peace. The first reading brings the blessing God taught Moses: “The Lord bless you and keep you” (Nm 6:24).'],
  'facts': ['The Council of Ephesus proclaimed Mary Theotokos, “Mother of God,” in 431.', 'Saint Paul VI instituted the World Day of Peace, held every January 1 since 1968.', 'It is the eighth day after Christmas, the day on which, according to Saint Luke, the Child received the name Jesus (Lk 2:21).'],
  'book': {'title': 'Lumen gentium, chapter VIII', 'author': 'Second Vatican Council, 1964', 'quote': '', 'cite': '', 'note': 'The last chapter of the Council’s constitution on the Church is devoted to Mary, Mother of God, in the mystery of Christ and the Church.'},
  'sources': [EV],
  'nameNote': '“Mother of God” is not a name: it is the title the Church gives Mary because her Son is God.'},
 'short': {
  'it': ('Maria Santissima Madre di Dio', 'Primo giorno dell’anno', 'Oggi benedici chi vive con te: «Ti benedica il Signore e ti custodisca».', 'Santa Maria, Madre di Dio e Madre nostra, oggi comincia un anno nuovo e lo mettiamo nelle tue mani. Prega per la pace del mondo. Amen.', 'Il Concilio di Efeso la proclamò Theotokos, Madre di Dio, nel 431.', 'La fiducia di chi affida l’anno a Dio'),
  'pt': ('Santa Maria, Mãe de Deus', 'Primeiro dia do ano', 'Hoje abençoa os de casa: «O Senhor te abençoe e te guarde».', 'Santa Maria, Mãe de Deus e Mãe nossa, hoje começa um ano novo e pomo-lo nas tuas mãos. Roga pela paz do mundo. Amém.', 'O Concílio de Éfeso proclamou-a Theotokos, Mãe de Deus, em 431.', 'A confiança de quem põe o ano nas mãos de Deus'),
  'fr': ('Sainte Marie, Mère de Dieu', 'Premier jour de l’année', 'Aujourd’hui, bénis les tiens : « Que le Seigneur te bénisse et te garde ».', 'Sainte Marie, Mère de Dieu et notre Mère, aujourd’hui commence une année nouvelle et nous la mettons entre tes mains. Prie pour la paix du monde. Amen.', 'Le concile d’Éphèse la proclama Theotokos, Mère de Dieu, en 431.', 'La confiance de celui qui confie l’année à Dieu'),
  'de': ('Hochfest der Gottesmutter Maria', 'Erster Tag des Jahres', 'Segne heute deine Familie: „Der Herr segne dich und behüte dich.“', 'Heilige Maria, Mutter Gottes und unsere Mutter, heute beginnt ein neues Jahr, und wir legen es in deine Hände. Bitte für den Frieden der Welt. Amen.', 'Das Konzil von Ephesus nannte sie 431 Theotokos, Gottesgebärerin.', 'Das Vertrauen dessen, der das Jahr in Gottes Hände legt'),
  'la': ('Sancta Dei Genetrix Maria', 'Primus dies anni', 'Hodie tuos benedic: «Benedicat tibi Dominus et custodiat te».', 'Sancta Maria, Mater Dei et Mater nostra, hodie novus annus incipit et in manus tuas eum ponimus. Ora pro pace mundi. Amen.', 'Concilium Ephesinum eam Theotokon anno CDXXXI proclamavit.', 'Fiducia annum Deo committentis')},
 'bookShort': ('Lumen gentium, VIII', 'Concilium Vaticanum II'),
 'namesTitle': {'es': 'Qué significa «Madre de Dios»', 'la': 'Quid significet «Dei Genetrix»', 'en': 'What “Mother of God” means', 'it': 'Che cosa significa «Madre di Dio»', 'pt': 'O que significa «Mãe de Deus»', 'fr': 'Ce que signifie « Mère de Dieu »', 'de': 'Was „Gottesmutter“ bedeutet', 'pl': 'Co znaczy „Boża Rodzicielka”', 'tl': 'Ano ang kahulugan ng «Ina ng Diyos»', 'sw': 'Maana ya «Mama wa Mungu»'},
 'names': {'la': 'Sancta Dei Genetrix · Theotokos', 'es': 'Santa María, Madre de Dios', 'it': 'Maria Santissima Madre di Dio', 'pt': 'Santa Maria, Mãe de Deus', 'fr': 'Sainte Marie, Mère de Dieu', 'en': 'Mary, Mother of God', 'de': 'Gottesmutter Maria', 'pl': 'Święta Boża Rodzicielka', 'tl': 'Santa Maria, Ina ng Diyos', 'sw': 'Maria Mama wa Mungu'},
 'feast': k('1 de enero', 'January 1', '1 gennaio', '1 de janeiro', '1ᵉʳ janvier', '1. Januar', 'Kalendis Ianuariis'),
 'hymnsIntro': {'es': {'title': 'La música de la Madre de Dios', 'lead': 'El himno a la Estrella del mar, el canto con que empieza la Misa de hoy y la oración a María más antigua que se conserva.'},
                'en': {'title': 'Music for the Mother of God', 'lead': 'The hymn to the Star of the Sea, the chant that opens today’s Mass and the oldest surviving prayer to Mary.'}},
 'hymns': [M['2027-01-01'][0],
  {'title': 'Salve, sancta parens', 'lang': 'la', 'sub': k('Introito de la Misa de Santa María', 'Introit of the Mass of Holy Mary', 'Introito della Messa di Santa Maria', 'Intróito da Missa de Santa Maria', 'Introït de la messe de Sainte Marie', 'Introitus der Marienmesse', 'Introitus Missae B.M.V.'),
   'note': k('«Salve, santa Madre, que diste a luz al Rey»: el saludo con que la Iglesia abre la Misa de la Madre de Dios.', '“Hail, holy Mother, who gave birth to the King”: the greeting with which the Church opens the Mass of the Mother of God.', '', '', '', '', ''),
   'latin': ['Salve, sancta parens,\nenixa puerpera Regem,\nqui caelum terramque regit\nin saecula saeculorum.'],
   'tr': k(['Salve, santa Madre,\nque diste a luz al Rey\nque gobierna el cielo y la tierra\npor los siglos de los siglos.'], ['Hail, holy Mother,\nwho gave birth to the King\nwho rules heaven and earth\nfor ever and ever.'], ['Salve, Madre santa,\nche hai dato alla luce il Re.'], ['Salve, santa Mãe,\nque deste à luz o Rei.'], ['Salut, sainte Mère,\nqui as enfanté le Roi.'], ['Sei gegrüßt, heilige Mutter,\ndie den König geboren hat.'], ['']),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=uN4yD3GziCg')]},
  {'title': 'Sub tuum praesidium', 'lang': 'la', 'sub': k('La oración a María más antigua que se conserva', 'The oldest surviving prayer to Mary', 'La più antica preghiera mariana conservata', 'A mais antiga oração mariana conservada', 'La plus ancienne prière mariale conservée', 'Das älteste erhaltene Mariengebet', 'Antiquissima oratio Mariana'),
   'note': k('«Bajo tu amparo nos acogemos, santa Madre de Dios»: los cristianos ya rezaban así siglos antes del Concilio de Éfeso.', '“We fly to your protection, holy Mother of God”: Christians were already praying this way centuries before the Council of Ephesus.', '', '', '', '', ''),
   'latin': ['Sub tuum praesidium confugimus,\nsancta Dei Genetrix.'],
   'tr': k(['Bajo tu amparo nos acogemos,\nsanta Madre de Dios.'], ['We fly to your protection,\nholy Mother of God.'], ['Sotto la tua protezione cerchiamo rifugio,\nsanta Madre di Dio.'], ['À vossa proteção recorremos,\nsanta Mãe de Deus.'], ['Sous l’abri de ta miséricorde nous nous réfugions,\nsainte Mère de Dieu.'], ['Unter deinen Schutz und Schirm fliehen wir,\nheilige Gottesmutter.'], ['']),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=n6bmfW9NZWk')]}],
 'playlistLabel': k('Madre de Dios: escucha las tres piezas seguidas', 'Mother of God: play all three pieces', 'Madre di Dio: ascolta tutti i brani', 'Mãe de Deus: ouve todas as peças', 'Mère de Dieu : écoute les trois pièces', 'Gottesmutter: alle Stücke anhören', 'Dei Genetrix: omnia audi'),
 'bookDeep': {'links': [
   {'label': 'Lumen gentium · texto completo en español (vatican.va)', 'lang': 'es', 'url': LG_ES},
   {'label': 'Lumen gentium · full text in English (vatican.va)', 'lang': 'en', 'url': LG_EN}],
  'es': {'title': 'Lumen gentium, capítulo VIII', 'paras': [
   'Lumen gentium, «Luz de los pueblos», es la constitución dogmática del Concilio Vaticano II sobre la Iglesia. Fue aprobada el 21 de noviembre de 1964 por los obispos de todo el mundo reunidos con San Pablo VI.',
   'Durante el Concilio se discutió si dedicar a María un documento aparte o incluirla en el texto sobre la Iglesia. Los obispos decidieron lo segundo, para mostrar que María no está fuera de la Iglesia, sino en su corazón, como su miembro más eminente y su madre.',
   'El capítulo VIII, el último, se titula «La bienaventurada Virgen María, Madre de Dios, en el misterio de Cristo y de la Iglesia». Su idea central es que todo lo que María es lo es por Cristo y para Cristo: es Madre de Dios porque dio a luz al Hijo de Dios hecho hombre.',
   'Está hecho en pocos números, del 52 al 69. Recorre la presencia de María en la Biblia, desde las promesas del Antiguo Testamento hasta Pentecostés; explica cómo coopera con la obra de su Hijo; habla de la devoción que le tiene la Iglesia y termina presentándola como signo de esperanza segura y de consuelo.',
   'Siguen sirviendo dos ideas: que María avanzó en la peregrinación de la fe, como nosotros, sin entenderlo todo de antemano; y que la verdadera devoción a ella no es un sentimiento pasajero, sino imitar sus virtudes.',
   'Encaja con el primer día del año porque la Iglesia celebra a María como Madre de Dios y la propone como compañera para el camino que empieza. Para un cuarto de hora, lee los números 68 y 69, el final del capítulo: son una oración de esperanza que cabe en una página.']},
  'en': {'title': 'Lumen gentium, chapter VIII', 'paras': [
   'Lumen gentium, “Light of the Nations,” is the Second Vatican Council’s dogmatic constitution on the Church. It was approved on November 21, 1964 by the bishops of the whole world gathered with Saint Paul VI.',
   'During the Council there was debate about whether to give Mary a separate document or to include her in the text on the Church. The bishops chose the latter, to show that Mary is not outside the Church but at its heart, as its pre-eminent member and its mother.',
   'Chapter VIII, the last, is titled “The Blessed Virgin Mary, Mother of God, in the Mystery of Christ and the Church.” Its central idea is that everything Mary is, she is through Christ and for Christ: she is Mother of God because she gave birth to the Son of God made man.',
   'It is written in a few numbers, 52 to 69. It traces Mary’s presence in Scripture, from the promises of the Old Testament to Pentecost; explains how she cooperates in her Son’s work; speaks of the Church’s devotion to her; and ends by presenting her as a sign of sure hope and comfort.',
   'Two ideas still help: that Mary advanced in the pilgrimage of faith, as we do, without understanding everything in advance; and that true devotion to her is not a passing feeling but the imitation of her virtues.',
   'It fits the first day of the year because the Church celebrates Mary as Mother of God and offers her as a companion for the road that begins. For a quarter of an hour, read numbers 68 and 69, the end of the chapter: a prayer of hope that fits on one page.']}}}

if __name__ == '__main__':
    build(D)
