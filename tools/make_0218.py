import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 18 de febrero de 2027: jueves de la I semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-18'}
VN = {'label': 'Vatican News · Beato Juan de Fiesole, el Beato Angélico, sacerdote dominico', 'url': 'https://www.vaticannews.va/es/santos/02/18/b--juan-da-fiesole--b--angelico---sacerdote-dominico.html'}
LA = {'label': 'Juan Pablo II · Carta a los artistas, 4 de abril de 1999 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/letters/1999/documents/hf_jp-ii_let_23041999_artists.html'}
LAEN = {'label': 'John Paul II · Letter to Artists, April 4, 1999 (vatican.va, in Spanish)', 'url': LA['url']}

AM = ('Beato Angélico, / fraile dominico de Fiesole, / pintor de Florencia. / Tus manos llenaron de luz / las celdas del convento de San Marcos, / para que tus hermanos rezaran / mirando a Cristo y a su Madre. // '
      'Pintabas lo que contemplabas en la oración. / Decías: / quien hace las cosas de Cristo / debe vivir siempre con Cristo. // '
      'El Papa te llamó a pintar en Roma / y te ofreció ser obispo de Florencia, / pero tú preferiste seguir siendo un fraile sencillo. // '
      'Hoy Jesús nos dice: / pidan y se les dará, / busquen y encontrarán, / llamen y se les abrirá. // '
      'Señor, / bendice a los artistas / y a los que dibujan para ti. / Que en lo que hacemos / se vea tu belleza. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche busca una imagen de Jesús o de la Virgen, / quizá una pintura del Beato Angélico, / y mírala en silencio unos minutos. / Deja que la belleza te hable de Dios. // '
      'Y antes de dormir, / dale gracias por algo hermoso / que viste hoy: / un rostro, / un cielo, / un gesto de bondad. / Todo eso viene de él. // '
      'Beato Angélico, / ruega por los artistas / y por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Blessed Angelico, Dominican friar of Fiesole, painter of Florence, your hands filled with light the cells of the convent of San Marco, so that your brothers might pray looking at Christ and his Mother. You painted what you contemplated in prayer. You used to say: whoever does the things of Christ must always live with Christ. '
         'The Pope called you to paint in Rome and offered to make you bishop of Florence, but you preferred to remain a simple friar. Today Jesus tells us: ask and it will be given you, seek and you will find, knock and it will be opened to you. '
         'Lord, bless artists and those who draw for you. May your beauty be seen in what we make. Amen.')

D = {'date': '2027-02-18', 'slug': 'beato-angelico', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Beato Angélico', 'title': 'Fraile dominico, patrono de los artistas', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la I semana de Cuaresma · Martirologio: Beato Juan de Fiesole, el Beato Angélico, presbítero · Est 4,17; Sal 138; Mt 7,7-12',
  'virtue': 'La contemplación que se hace belleza',
  'gesture': 'Hoy mira en silencio una imagen sagrada durante cinco minutos.',
  'life': ['Se llamaba Guido di Pietro y nació a finales del siglo catorce en Vicchio, en el Mugello, en Toscana. Con su hermano Benedetto entró en el convento dominico de Fiesole, junto a Florencia, y tomó el nombre de fray Juan de Fiesole.',
           'Entre 1438 y 1445 pintó los frescos del convento de San Marcos de Florencia, también en las celdas de los frailes, para que rezaran mirando los misterios de Cristo. Predicaba pintando lo que contemplaba en la oración. Repetía: «Quien hace las cosas de Cristo debe vivir siempre con Cristo». Vasari cuenta que nunca retocaba sus pinturas, porque las consideraba como Dios había querido que salieran.',
           'El papa Eugenio IV lo llamó a Roma, y para Nicolás V pintó los frescos de la capilla privada del Palacio Apostólico, con las historias de San Esteban y San Lorenzo. Trabajó también en la catedral de Orvieto. Fue prior del convento de Fiesole y rechazó ser obispo de Florencia, cuando el Papa se lo ofreció.',
           'Partió al cielo en Roma, en el convento de Santa María sopra Minerva, el 18 de febrero de 1455, y allí reposa. El nombre de «Angélico» se lo dieron después, por la belleza de su pintura y de su vida. San Juan Pablo II confirmó su culto como beato en 1982 y en 1984 lo proclamó patrono universal de los artistas.'],
  'facts': ['San Juan Pablo II lo proclamó patrono universal de los artistas en 1984.', 'Pintó frescos en las celdas de los frailes de San Marcos, en Florencia.', 'Rechazó ser obispo de Florencia para seguir siendo fraile.'],
  'book': {'title': 'Carta a los artistas', 'author': 'Juan Pablo II, 1999', 'quote': 'Para transmitir el mensaje que Cristo le ha confiado, la Iglesia tiene necesidad del arte.', 'cite': 'Carta a los artistas, 12', 'note': 'La carta de San Juan Pablo II a los artistas del mundo, que pone como modelo de contemplación las obras del Beato Angélico.'},
  'sources': [EV, VN, LA],
  'nameNote': '«Angélico» quiere decir «como un ángel». Le dieron ese nombre después de su vida, por la belleza de su pintura.'},
 'en': {'name': 'Blessed Fra Angelico', 'title': 'Dominican friar, patron of artists', 'prayer': PR_EN,
  'liturgy': 'Thursday of the First Week of Lent · Roman Martyrology: Blessed John of Fiesole, Fra Angelico, priest · Est 4:17; Ps 138; Mt 7:7-12',
  'virtue': 'Contemplation that becomes beauty',
  'gesture': 'Today look at a sacred image in silence for five minutes.',
  'life': ['His name was Guido di Pietro, and he was born at the end of the fourteenth century in Vicchio, in the Mugello, Tuscany. With his brother Benedetto he entered the Dominican convent of Fiesole, near Florence, and took the name Fra Giovanni da Fiesole.',
           'Between 1438 and 1445 he painted the frescoes of the convent of San Marco in Florence, including in the friars’ cells, so that they might pray looking at the mysteries of Christ. He preached by painting what he contemplated in prayer. He used to repeat: “Whoever does the things of Christ must always live with Christ.” Vasari says he never retouched his paintings, because he considered them as God had wished them to come out.',
           'Pope Eugene IV called him to Rome, and for Nicholas V he painted the frescoes of the private chapel of the Apostolic Palace, with the stories of Saint Stephen and Saint Lawrence. He also worked in Orvieto Cathedral. He was prior of the convent of Fiesole and declined to become bishop of Florence when the Pope offered it.',
           'He went to heaven in Rome, at the convent of Santa Maria sopra Minerva, on February 18, 1455, and rests there. The name “Angelico” was given to him later, for the beauty of his painting and his life. Saint John Paul II confirmed his cult as Blessed in 1982 and in 1984 proclaimed him universal patron of artists.'],
  'facts': ['Saint John Paul II proclaimed him universal patron of artists in 1984.', 'He painted frescoes in the friars’ cells at San Marco, Florence.', 'He declined to become bishop of Florence so as to remain a friar.'],
  'book': {'title': 'Letter to Artists', 'author': 'John Paul II, 1999', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s letter to the artists of the world, which holds up Fra Angelico’s works as a model of contemplation.'},
  'sources': [VN, LAEN],
  'nameNote': '“Angelico” means “angelic.” He was given the name after his lifetime, for the beauty of his painting.'},
 'short': {
  'it': ('Beato Angelico', 'Domenicano, patrono degli artisti', 'Oggi guarda in silenzio un’immagine sacra.', 'Beato Angelico, prega per noi. Amen.', 'Pittore di San Marco a Firenze.', 'Contemplazione e bellezza'),
  'pt': ('Beato Angélico', 'Dominicano, padroeiro dos artistas', 'Hoje olha em silêncio uma imagem sagrada.', 'Beato Angélico, roga por nós. Amém.', 'Pintor de São Marcos em Florença.', 'Contemplação e beleza'),
  'fr': ('Bienheureux Fra Angelico', 'Dominicain, patron des artistes', 'Aujourd’hui, regarde en silence une image sacrée.', 'Bienheureux Fra Angelico, prie pour nous. Amen.', 'Peintre de San Marco à Florence.', 'Contemplation et beauté'),
  'de': ('Seliger Fra Angelico', 'Dominikaner, Patron der Künstler', 'Betrachte heute still ein heiliges Bild.', 'Seliger Fra Angelico, bitte für uns. Amen.', 'Maler von San Marco in Florenz.', 'Betrachtung und Schönheit'),
  'la': ('Beatus Ioannes Faesulanus', 'Ordinis Praedicatorum, artificum patronus', 'Hodie imaginem sacram tacitus contemplare.', 'Beate Angelice, ora pro nobis. Amen.', 'Pictor Sancti Marci Florentiae.', 'Contemplatio et pulchritudo')},
 'bookShort': ('Epistula ad artifices', 'Ioannes Paulus II'),
 'names': {'la': 'Ioannes Faesulanus', 'es': 'Beato Angélico', 'it': 'Beato Angelico', 'pt': 'Beato Angélico', 'fr': 'Fra Angelico', 'en': 'Fra Angelico', 'de': 'Fra Angelico', 'pl': 'Fra Angelico', 'tl': 'Fra Angelico', 'sw': 'Fra Angelico'},
 'feast': k('18 de febrero', 'February 18', '18 febbraio', '18 de fevereiro', '18 février', '18. Februar', 'XII Kalendas Martias'),
 'places': [
  {'lat': 43.7781, 'lon': 11.2590, 'year': '1438', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Florencia, San Marcos', 'Frescos en las celdas de los frailes.'), ('en', 'Florence, San Marco', 'Frescoes in the friars’ cells.'), ('it', 'Firenze, San Marco', 'Affreschi nelle celle.'), ('pt', 'Florença, São Marcos', 'Afrescos nas celas.'), ('fr', 'Florence, San Marco', 'Fresques des cellules.'), ('de', 'Florenz, San Marco', 'Fresken in den Zellen.'), ('la', 'Florentia', 'Picturae in cellis fratrum.')]}},
  {'lat': 41.8980, 'lon': 12.4778, 'year': '1455', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Santa María sopra Minerva', 'Allí partió al cielo y reposa.'), ('en', 'Rome, Santa Maria sopra Minerva', 'He went to heaven and rests there.'), ('it', 'Roma, Santa Maria sopra Minerva', 'Vi riposa.'), ('pt', 'Roma, Santa Maria sopra Minerva', 'Ali repousa.'), ('fr', 'Rome, Santa Maria sopra Minerva', 'Il y repose.'), ('de', 'Rom, Santa Maria sopra Minerva', 'Dort ruht er.'), ('la', 'Roma', 'Ibi requiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Beato Angélico', 'lead': 'Una lauda del Laudario de Cortona, de la Toscana medieval, y dos veces el saludo del ángel a María, que pintó tantas veces: el «Ave María» de Josquin y el ofertorio gregoriano de la Anunciación.'},
                'en': {'title': 'Music for Fra Angelico', 'lead': 'A lauda from the Cortona Laudario, from medieval Tuscany, and twice the angel’s greeting to Mary, which he painted so many times: Josquin’s “Ave Maria” and the Gregorian offertory of the Annunciation.'}},
 'hymns': [
  {'title': 'Altissima luce col grande splendore', 'lang': 'it', 'sub': k('Lauda del Laudario de Cortona', 'Lauda from the Cortona Laudario', 'Lauda dal Laudario di Cortona', 'Lauda do Laudário de Cortona', 'Laude du Laudario de Cortone', 'Lauda aus dem Laudario von Cortona', 'Lauda'),
   'note': k('«Altísima luz de gran esplendor»: un canto de alabanza a la Virgen en italiano antiguo, de la Toscana medieval donde nació el Beato Angélico.', '“Highest light of great splendor”: a song of praise to the Virgin in old Italian, from the medieval Tuscany where Fra Angelico was born.', '', '', '', '', ''),
   'listen': [listen('Lorenzo D’Erasmo', 'voice', 'https://www.youtube.com/watch?v=l3gOcOAne8c')]},
  {'title': 'Ave Maria… virgo serena · Josquin', 'lang': 'la', 'sub': k('Motete a la Virgen', 'Motet to the Virgin', 'Mottetto alla Vergine', 'Moteto à Virgem', 'Motet à la Vierge', 'Motette an die Jungfrau', 'Motetum'),
   'note': k('El saludo del ángel a María, el tema que el Beato Angélico pintó en sus célebres Anunciaciones, en la polifonía de Josquin des Prez.', 'The angel’s greeting to Mary, the subject Fra Angelico painted in his famous Annunciations, in the polyphony of Josquin des Prez.', '', '', '', '', ''),
   'listen': [listen('Stile Antico', 'polyphony', 'https://www.youtube.com/watch?v=s-pVbpV4yuk')]},
  {'title': 'Ave Maria, ofertorio gregoriano', 'lang': 'la', 'sub': k('Ofertorio de la Anunciación', 'Offertory of the Annunciation', 'Offertorio dell’Annunciazione', 'Ofertório da Anunciação', 'Offertoire de l’Annonciation', 'Offertorium von Mariä Verkündigung', 'Offertorium'),
   'note': k('El mismo saludo del ángel en el canto gregoriano de la Misa de la Anunciación.', 'The same angelic greeting in the Gregorian chant of the Mass of the Annunciation.', '', '', '', '', ''),
   'listen': [listen('Catholic Chants TV', 'chant', 'https://www.youtube.com/watch?v=bhtgUzrU5A4')]}],
 'playlistLabel': k('Beato Angélico: escucha las tres piezas seguidas', 'Fra Angelico: play all three pieces', 'Beato Angelico: ascolta tutti i brani', 'Beato Angélico: ouve todas as peças', 'Fra Angelico : écoute les pièces', 'Fra Angelico: alle Stücke anhören', 'Beatus Angelicus: omnia audi'),
 'bookDeep': {'links': [LA | {'lang': 'es'}],
  'es': {'title': 'Carta a los artistas', 'paras': [
   'El 4 de abril de 1999, domingo de Pascua, San Juan Pablo II escribió una carta a los artistas de todo el mundo: poetas, escritores, pintores, escultores, arquitectos, músicos, cineastas. Quería renovar la amistad entre la Iglesia y el arte en el umbral del tercer milenio.',
   'Empieza con la mirada de Dios sobre la creación: «vio que era muy bueno». En la creación artística, dice, el hombre se revela más que nunca imagen de Dios, porque participa de su capacidad creadora.',
   'Explica que la belleza es en cierto sentido la expresión visible del bien, y que el talento del artista es un don que hay que poner al servicio de los demás, lejos de la vanidad y del afán de lucro.',
   'Al hablar de la alianza entre el Evangelio y el arte, propone un modelo: las obras del Beato Angélico, ejemplo de una contemplación de la belleza que se eleva hasta la fe.',
   'Recorre después la historia del arte cristiano, de las catacumbas a los iconos, del románico al Renacimiento, y afirma que, para transmitir el mensaje de Cristo, la Iglesia tiene necesidad del arte.',
   'Termina con la frase de Dostoievski, «la belleza salvará al mundo», y con una bendición para los artistas. Es una carta para todos los que dibujan, cantan o escriben para ayudar a otros a rezar.',
   'La carta está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'Letter to Artists', 'paras': [
   'On April 4, 1999, Easter Sunday, Saint John Paul II wrote a letter to artists throughout the world: poets, writers, painters, sculptors, architects, musicians, filmmakers. He wanted to renew the friendship between the Church and art on the threshold of the third millennium.',
   'He begins with God’s gaze on creation: “he saw that it was very good.” In artistic creation, he says, man reveals himself more than ever as the image of God, because he shares in his creative power.',
   'He explains that beauty is in a certain sense the visible expression of the good, and that the artist’s talent is a gift to be placed at the service of others, far from vanity and the desire for profit.',
   'Speaking of the alliance between the Gospel and art, he proposes a model: the works of Fra Angelico, an example of the contemplation of beauty rising to faith.',
   'Then he traces the history of Christian art, from the catacombs to icons, from the Romanesque to the Renaissance, and affirms that, to pass on Christ’s message, the Church needs art.',
   'He ends with Dostoevsky’s line, “beauty will save the world,” and with a blessing for artists.',
   'The letter is free on the Vatican website, in Spanish and other languages, and takes about half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
