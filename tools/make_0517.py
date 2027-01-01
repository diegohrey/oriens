import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 17 de mayo de 2027: Santísima Virgen María, Madre de la Iglesia', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-17'}
DE = {'label': 'Congregación para el Culto Divino · Decreto sobre la memoria de María, Madre de la Iglesia, 11 de febrero de 2018 (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20180211_commento-decreto-mater-ecclesiae_sp.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 963-975: María, Madre de Cristo, Madre de la Iglesia (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p123a9p6_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 963-975: Mary, Mother of Christ, Mother of the Church (vatican.va)', 'url': 'https://www.vatican.va/archive/ENG0015/__P2C.HTM'}

AM = ('Señor Jesús, / hoy, junto a tu cruz, / estaban tu madre, / la hermana de tu madre, / María, la de Cleofás, / y María Magdalena. / Al ver a tu madre / y cerca al discípulo que tanto querías, / le dijiste: / mujer, ahí tienes a tu hijo. / Luego dijiste al discípulo: / ahí tienes a tu madre. / Y desde aquella hora, / el discípulo la recibió en su casa. // '
      'Señor, / gracias por darnos a tu madre como madre nuestra. / Como el discípulo amado, / quiero recibirla hoy en mi casa. / María, madre de la Iglesia, / enséñanos a escuchar al Espíritu, / y ruega por nosotros / y por todos los que no conocen a tu Hijo, / para que encuentren en la Iglesia una casa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / qué pregón tan glorioso para ti, ciudad de Dios. // '
      'Hoy celebramos a la Virgen María, Madre de la Iglesia. / Jesús nos la dio como madre desde la cruz, / y ella estaba con los apóstoles / cuando bajó el Espíritu Santo en Pentecostés. // '
      'Esta noche, / antes de dormir, / reza un avemaría por la Iglesia, / por el papa y por tu parroquia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today, standing by your cross were your mother and your mother’s sister, Mary the wife of Clopas, and Mary of Magdala. When you saw your mother and the disciple there whom you loved, you said to your mother: Woman, behold, your son. Then you said to the disciple: Behold, your mother. And from that hour the disciple took her into his home. '
         'Lord, thank you for giving us your mother as our mother. Like the beloved disciple, I want to welcome her into my home today. Mary, Mother of the Church, teach us to listen to the Spirit, and pray for us and for all who do not yet know your Son, that they may find a home in the Church. Amen.')

D = {'date': '2027-05-17', 'slug': 'maria-madre-de-la-iglesia', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Santísima Virgen María, Madre de la Iglesia', 'title': 'Ahí tienes a tu madre', 'am': AM, 'pm': PM,
  'liturgy': 'María, Madre de la Iglesia · Gn 3,9-15.20 o Hch 1,12-14; Sal 86; Jn 19,25-34',
  'virtue': 'Confianza filial',
  'gesture': 'Hoy reza un avemaría por la Iglesia y por el papa.',
  'life': ['El lunes después de Pentecostés la Iglesia celebra a la Virgen María, Madre de la Iglesia. El papa Francisco pidió en 2018 que esta memoria se celebrara en todo el mundo, para unir a Pentecostés la presencia de María.',
           'El título tiene una historia larga, pero fue San Pablo VI quien lo proclamó solemnemente el 21 de noviembre de 1964, al clausurar la tercera sesión del Concilio Vaticano II: María es madre de todo el pueblo de Dios.',
           'El Evangelio de hoy muestra el fundamento: desde la cruz, Jesús le dice a María, ahí tienes a tu hijo, y al discípulo, ahí tienes a tu madre. En el discípulo amado estamos todos.',
           'Los Hechos de los Apóstoles cuentan que, antes de Pentecostés, los apóstoles perseveraban en la oración con María, la madre de Jesús. Por eso la Iglesia la reconoce como madre y modelo de su fe.'],
  'facts': ['Pablo VI proclamó a María Madre de la Iglesia en 1964.', 'Francisco extendió esta memoria a toda la Iglesia en 2018.', 'Los apóstoles rezaban con María antes de Pentecostés.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: María, Madre de la Iglesia', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'El papel de María con relación a la Iglesia es inseparable de su unión con Cristo, deriva directamente de ella.', 'cite': 'Catecismo de la Iglesia Católica, 964', 'note': 'El párrafo del Catecismo sobre María, Madre de Cristo y Madre de la Iglesia.'},
  'sources': [EV, DE, CC],
  'nameNote': 'Iglesia viene del griego «ekklesía»: la asamblea de los convocados.'},
 'en': {'name': 'The Blessed Virgin Mary, Mother of the Church', 'title': 'Behold, your mother', 'prayer': PR_EN,
  'liturgy': 'Mary, Mother of the Church · Gn 3:9-15, 20 or Acts 1:12-14; Ps 87; Jn 19:25-34',
  'virtue': 'Filial trust',
  'gesture': 'Today pray a Hail Mary for the Church and for the pope.',
  'life': ['On the Monday after Pentecost the Church celebrates the Virgin Mary, Mother of the Church. Pope Francis asked in 2018 that this memorial be celebrated throughout the world, to join Mary’s presence to Pentecost.',
           'The title has a long history, but it was Saint Paul VI who solemnly proclaimed it on November 21, 1964, closing the third session of the Second Vatican Council: Mary is mother of the whole people of God.',
           'Today’s Gospel shows its foundation: from the cross Jesus says to Mary, behold, your son, and to the disciple, behold, your mother. In the beloved disciple we are all present.',
           'The Acts of the Apostles tell that before Pentecost the apostles devoted themselves to prayer with Mary, the mother of Jesus. That is why the Church recognizes her as mother and model of its faith.'],
  'facts': ['Paul VI proclaimed Mary Mother of the Church in 1964.', 'Francis extended this memorial to the whole Church in 2018.', 'The apostles prayed with Mary before Pentecost.'],
  'book': {'title': 'Catechism of the Catholic Church: Mary, Mother of the Church', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The paragraph of the Catechism on Mary, Mother of Christ and Mother of the Church.'},
  'sources': [CCEN],
  'nameNote': 'Church comes, through Latin, from the Greek “ekklesia”: the assembly of those called together.'},
 'short': {
  'it': ('Beata Vergine Maria, Madre della Chiesa', 'Ecco tua madre', 'Oggi prega un’Ave Maria per la Chiesa e per il papa.', 'Maria, Madre della Chiesa, prega per noi. Amen.', 'Proclamata da Paolo VI nel 1964.', 'Fiducia filiale'),
  'pt': ('Bem-aventurada Virgem Maria, Mãe da Igreja', 'Eis a tua mãe', 'Hoje reza uma ave-maria pela Igreja e pelo papa.', 'Maria, Mãe da Igreja, rogai por nós. Amém.', 'Proclamada por Paulo VI em 1964.', 'Confiança filial'),
  'fr': ('Bienheureuse Vierge Marie, Mère de l’Église', 'Voici ta mère', 'Aujourd’hui, prie un Je vous salue Marie pour l’Église et le pape.', 'Marie, Mère de l’Église, priez pour nous. Amen.', 'Proclamée par Paul VI en 1964.', 'Confiance filiale'),
  'de': ('Selige Jungfrau Maria, Mutter der Kirche', 'Siehe, deine Mutter', 'Bete heute ein Ave Maria für die Kirche und den Papst.', 'Maria, Mutter der Kirche, bitte für uns. Amen.', 'Von Paul VI. 1964 verkündet.', 'Kindliches Vertrauen'),
  'la': ('Beata Maria Virgo, Ecclesiae Mater', 'Ecce mater tua', 'Hodie Ave Maria pro Ecclesia ora.', 'Maria, Mater Ecclesiae, ora pro nobis. Amen.', 'A Paulo VI proclamata.', 'Fiducia filialis')},
 'bookShort': ('Catechismus: Mater Ecclesiae', 'Catechismus Catholicae Ecclesiae'),
 'namesTitle': {'es': 'Qué significa «Madre de la Iglesia»', 'la': 'Quid significet «Mater Ecclesiae»', 'en': 'What “Mother of the Church” means', 'it': 'Che cosa significa «Madre della Chiesa»', 'pt': 'O que significa «Mãe da Igreja»', 'fr': 'Ce que signifie « Mère de l’Église »', 'de': 'Was „Mutter der Kirche“ bedeutet', 'pl': 'Co znaczy „Matka Kościoła”', 'tl': 'Ano ang kahulugan ng «Ina ng Simbahan»', 'sw': 'Maana ya «Mama wa Kanisa»'},
 'names': {'la': 'Mater Ecclesiae', 'es': 'Madre de la Iglesia', 'it': 'Madre della Chiesa', 'pt': 'Mãe da Igreja', 'fr': 'Mère de l’Église', 'en': 'Mother of the Church', 'de': 'Mutter der Kirche', 'pl': 'Matka Kościoła', 'tl': 'Ina ng Simbahan', 'sw': 'Mama wa Kanisa'},
 'feast': k('Lunes después de Pentecostés, 17 de mayo de 2027', 'Monday after Pentecost, May 17, 2027', 'Lunedì dopo Pentecoste, 17 maggio 2027', 'Segunda-feira depois de Pentecostes, 17 de maio de 2027', 'Lundi de Pentecôte, 17 mai 2027', 'Pfingstmontag, 17. Mai 2027', 'Feria II post Pentecosten'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2298, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Calvario', 'Donde Jesús nos dio a su madre.'), ('en', 'Jerusalem, Calvary', 'Where Jesus gave us his mother.'), ('it', 'Gerusalemme, Calvario', 'Ecco tua madre.'), ('pt', 'Jerusalém, Calvário', 'Eis a tua mãe.'), ('fr', 'Jérusalem, Calvaire', 'Voici ta mère.'), ('de', 'Jerusalem, Golgota', 'Siehe, deine Mutter.'), ('la', 'Hierusalem, Calvaria', 'Ecce mater tua.')]}},
  {'lat': 41.9022, 'lon': 12.4539, 'year': '1964', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, San Pedro', 'Pablo VI proclama el título en el Concilio.'), ('en', 'Rome, Saint Peter’s', 'Paul VI proclaims the title at the Council.'), ('it', 'Roma, San Pietro', 'Paolo VI proclama il titolo.'), ('pt', 'Roma, São Pedro', 'Paulo VI proclama o título.'), ('fr', 'Rome, Saint-Pierre', 'Paul VI proclame le titre.'), ('de', 'Rom, Petersdom', 'Paul VI. verkündet den Titel.'), ('la', 'Roma, S. Petrus', 'Paulus VI titulum proclamat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de María, Madre de la Iglesia', 'lead': 'El «Stabat Mater» de Pergolesi, «estaba la madre dolorosa junto a la cruz», el Evangelio de hoy; «Sub tuum praesidium», «bajo tu amparo nos acogemos», la oración a María más antigua que se conoce, y el «Ave Maria» gregoriano.'},
                'en': {'title': 'Music for Mary, Mother of the Church', 'lead': 'Pergolesi’s “Stabat Mater,” “the sorrowful mother stood by the cross,” today’s Gospel; “Sub tuum praesidium,” “we fly to your protection,” the oldest known prayer to Mary; and the Gregorian “Ave Maria.”'}},
 'hymns': [
  {'title': 'Stabat Mater · Pergolesi', 'lang': 'la', 'sub': k('Secuencia de los Dolores', 'Sequence of the Sorrows', 'Sequenza dell’Addolorata', 'Sequência das Dores', 'Séquence des Douleurs', 'Sequenz der Schmerzen Mariens', 'Sequentia'),
   'note': k('«Estaba la madre dolorosa junto a la cruz»: allí Jesús nos la dio como madre.', '“The sorrowful mother stood by the cross”: there Jesus gave her to us as mother.', '', '', '', '', ''),
   'listen': [listen('Margaret Marshall', 'voice', 'https://www.youtube.com/watch?v=2MR63GfUnMw')]},
  {'title': 'Sub tuum praesidium', 'lang': 'la', 'sub': k('Antífona mariana antigua', 'Ancient Marian antiphon', 'Antica antifona mariana', 'Antiga antífona mariana', 'Antique antienne mariale', 'Alte Marienantiphon', 'Antiphona'),
   'note': k('«Bajo tu amparo nos acogemos, santa Madre de Dios»: la oración de los primeros cristianos a María.', '“We fly to your protection, holy Mother of God”: the early Christians’ prayer to Mary.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=n6bmfW9NZWk')]},
  {'title': 'Ave Maria, ofertorio gregoriano', 'lang': 'la', 'sub': k('Ofertorio mariano', 'Marian offertory', 'Offertorio mariano', 'Ofertório mariano', 'Offertoire marial', 'Marianisches Offertorium', 'Offertorium'),
   'note': k('«Dios te salve, María, llena de gracia»: el saludo del ángel, que la Iglesia repite cada día.', '“Hail Mary, full of grace”: the angel’s greeting, which the Church repeats every day.', '', '', '', '', ''),
   'listen': [listen('Catholic Chants TV', 'chant', 'https://www.youtube.com/watch?v=bhtgUzrU5A4')]}],
 'playlistLabel': k('María, Madre de la Iglesia: escucha las tres piezas seguidas', 'Mary, Mother of the Church: play all three pieces', 'Maria, Madre della Chiesa: ascolta tutti i brani', 'Maria, Mãe da Igreja: ouve todas as peças', 'Marie, Mère de l’Église : écoute les trois pièces', 'Maria, Mutter der Kirche: alle Stücke anhören', 'Mater Ecclesiae: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: María, Madre de la Iglesia', 'paras': [
   'El Catecismo dedica los números 963 a 975 a María, Madre de Cristo, Madre de la Iglesia, al terminar su explicación del artículo del Credo sobre la Iglesia.',
   'Empieza diciendo que, después de hablar del papel de María en el misterio de Cristo y del Espíritu, conviene mirar su lugar en el misterio de la Iglesia.',
   'El número 964 explica que el papel de María en la Iglesia es inseparable de su unión con Cristo y deriva directamente de ella. Esa unión se manifiesta desde la concepción virginal hasta la cruz.',
   'Recuerda que María estuvo con los apóstoles en oración antes de Pentecostés, y que fue llevada en cuerpo y alma a la gloria del cielo, como anticipo de la resurrección de los cristianos.',
   'Explica que María es nuestra madre en el orden de la gracia: no reemplaza a Cristo, el único mediador, sino que nos lleva a él con su intercesión.',
   'Termina hablando del culto a la Virgen, que la Iglesia honra de modo especial, y de María como imagen de lo que la Iglesia será al final de los tiempos.',
   'El texto está gratis en la página del Vaticano y se lee en quince minutos.']},
  'en': {'title': 'Catechism of the Catholic Church: Mary, Mother of the Church', 'paras': [
   'The Catechism devotes numbers 963 to 975 to Mary, Mother of Christ, Mother of the Church, at the end of its explanation of the article of the Creed on the Church.',
   'It begins by saying that, having spoken of Mary’s role in the mystery of Christ and of the Spirit, we should now consider her place in the mystery of the Church.',
   'Number 964 explains that Mary’s role in the Church is inseparable from her union with Christ and flows directly from it. That union is shown from the virginal conception to the cross.',
   'It recalls that Mary was with the apostles in prayer before Pentecost, and that she was taken up body and soul into heavenly glory, as an anticipation of the resurrection of Christians.',
   'It explains that Mary is our mother in the order of grace: she does not replace Christ, the one mediator, but leads us to him by her intercession.',
   'It ends by speaking of devotion to the Blessed Virgin, whom the Church honors in a special way, and of Mary as the image of what the Church will be at the end of time.',
   'The text is free on the Vatican website and takes fifteen minutes to read.']}}}

if __name__ == '__main__':
    build(D)
