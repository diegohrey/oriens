import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 3 de marzo de 2027: miércoles de la III semana de Cuaresma, con la conmemoración de Santa Catalina Drexel', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-03'}
BIO = {'label': 'Santa Sede · Biografía de Katharine Drexel, canonizada el 1 de octubre de 2000 (vatican.va, en inglés)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_20001001_katharine-drexel_en.html'}
BIOEN = {'label': 'Holy See · Biography of Katharine Drexel, canonized October 1, 2000 (vatican.va)', 'url': BIO['url']}
EE = {'label': 'Juan Pablo II · Ecclesia de Eucharistia, encíclica sobre la Eucaristía, 17 de abril de 2003 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_20030417_eccl-de-euch.html'}
EEEN = {'label': 'John Paul II · Ecclesia de Eucharistia, encyclical on the Eucharist, April 17, 2003 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_20030417_eccl-de-euch.html'}

AM = ('Santa Catalina Drexel, / hija de un banquero de Filadelfia, / tus padres te enseñaron / que la riqueza es un préstamo de Dios / para compartirla. // '
      'Ayudabas con tu dinero a las misiones / de los pueblos indígenas y de los afroamericanos, / y fuiste a Roma a pedir misioneros. / El papa León trece te respondió: / ¿y por qué no te haces tú misionera? // '
      'Lo diste todo a Dios, / fundaste las Hermanas del Santísimo Sacramento, / y abriste escuelas y misiones / para los que nadie quería educar. // '
      'Hoy Jesús nos dice: / no he venido a abolir la ley, / sino a darle plenitud. // '
      'Señor, / que lo que tenemos / sirva para tu Reino / y para los más olvidados. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / glorifica al Señor, Jerusalén, / alaba a tu Dios. / Él envía su palabra a la tierra, / y su palabra corre veloz. // '
      'Esta noche, / antes de dormir, / dale gracias a Dios por lo que tienes, / y pregúntate con sencillez / qué podrías compartir mañana, / y con quién. / Y si puedes, / visita esta semana a Jesús en el Sagrario, / como hacía Catalina. // '
      'Santa Catalina Drexel, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Katharine Drexel, daughter of a Philadelphia banker, your parents taught you that wealth is a loan from God, to be shared. You helped with your money the missions among Native Americans and African Americans, and went to Rome to ask for missionaries. Pope Leo the Thirteenth answered: why not become a missionary yourself? '
         'You gave everything to God, founded the Sisters of the Blessed Sacrament, and opened schools and missions for those no one else would teach. Today Jesus tells us: I have come not to abolish the law but to fulfill it. Lord, may what we have serve your Kingdom and the most forgotten. Amen.')

D = {'date': '2027-03-03', 'slug': 'santa-catalina-drexel', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'Santa Catalina Drexel', 'title': 'Fundadora de las Hermanas del Santísimo Sacramento', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la III semana de Cuaresma · Martirologio: Santa Catalina Drexel, virgen · Dt 4,1.5-9; Sal 147; Mt 5,17-19',
  'virtue': 'Compartir lo que se tiene',
  'gesture': 'Hoy comparte algo tuyo con quien tiene menos.',
  'life': ['Katharine Drexel nació en Filadelfia, en Estados Unidos, el 26 de noviembre de 1858. Era la segunda hija del banquero Francis Anthony Drexel y de Hannah Langstroth. Sus padres le enseñaron que la riqueza que tenían era un préstamo de Dios y que había que compartirla con los demás.',
           'Con su herencia empezó a sostener misiones entre los pueblos indígenas de Estados Unidos. En un viaje a Roma pidió al papa León XIII misioneros para esas misiones, y el Papa, para su sorpresa, le sugirió que se hiciera ella misma misionera. Después de hablar con su director espiritual, el obispo James O’Connor, se entregó a Dios con todos sus bienes.',
           'El 12 de febrero de 1891 hizo sus primeros votos y fundó las Hermanas del Santísimo Sacramento, dedicadas a los pueblos indígenas y a los afroamericanos. Abrió, atendió o sostuvo cerca de sesenta escuelas y misiones. En 1925 fundó en Nueva Orleans la Universidad Xavier de Luisiana.',
           'Pasó sus últimos dieciocho años casi inmóvil por la enfermedad, entregada a la oración ante el Santísimo. Partió al cielo el 3 de marzo de 1955. San Juan Pablo II la canonizó el 1 de octubre de 2000.'],
  'facts': ['Renunció a una gran fortuna para servir a los más pobres.', 'Fundó la Universidad Xavier de Luisiana en 1925.', 'Pasó sus últimos años en oración ante el Santísimo.'],
  'book': {'title': 'Ecclesia de Eucharistia', 'author': 'Juan Pablo II, 2003', 'quote': 'La Iglesia vive de la Eucaristía.', 'cite': 'Ecclesia de Eucharistia, 1', 'note': 'La última encíclica de Juan Pablo II, sobre la Eucaristía, el misterio al que Catalina consagró su congregación.'},
  'sources': [EV, BIO, EE],
  'nameNote': '«Catalina» viene del griego y se relaciona con katharós, «puro». En inglés se dice Katharine.'},
 'en': {'name': 'Saint Katharine Drexel', 'title': 'Foundress of the Sisters of the Blessed Sacrament', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Third Week of Lent · Roman Martyrology: Saint Katharine Drexel, virgin · Dt 4:1, 5-9; Ps 147; Mt 5:17-19',
  'virtue': 'Sharing what we have',
  'gesture': 'Today share something of yours with someone who has less.',
  'life': ['Katharine Drexel was born in Philadelphia, in the United States, on November 26, 1858. She was the second daughter of the banker Francis Anthony Drexel and Hannah Langstroth. Her parents taught her that their wealth was a loan from God and should be shared with others.',
           'With her inheritance she began to support missions among the Native peoples of the United States. On a journey to Rome she asked Pope Leo XIII for missionaries for those missions, and the Pope, to her surprise, suggested she become a missionary herself. After speaking with her spiritual director, Bishop James O’Connor, she gave herself to God with all her goods.',
           'On February 12, 1891, she made her first vows and founded the Sisters of the Blessed Sacrament, devoted to Native Americans and African Americans. She opened, staffed or supported nearly sixty schools and missions. In 1925 she founded Xavier University of Louisiana in New Orleans.',
           'She spent her last eighteen years almost immobile through illness, given to prayer before the Blessed Sacrament. She went to heaven on March 3, 1955. Saint John Paul II canonized her on October 1, 2000.'],
  'facts': ['She gave up a great fortune to serve the poorest.', 'She founded Xavier University of Louisiana in 1925.', 'She spent her last years in prayer before the Blessed Sacrament.'],
  'book': {'title': 'Ecclesia de Eucharistia', 'author': 'John Paul II, 2003', 'quote': '', 'cite': '', 'note': 'John Paul II’s last encyclical, on the Eucharist, the mystery to which Katharine consecrated her congregation.'},
  'sources': [BIOEN, EEEN],
  'nameNote': '“Katharine” comes from Greek and is linked to katharos, “pure.”'},
 'short': {
  'it': ('Santa Caterina Drexel', 'Fondatrice delle Suore del Santissimo Sacramento', 'Oggi condividi qualcosa con chi ha meno.', 'Santa Caterina Drexel, prega per noi. Amen.', 'Diede la sua fortuna ai più poveri.', 'Condividere ciò che si ha'),
  'pt': ('Santa Catarina Drexel', 'Fundadora das Irmãs do Santíssimo Sacramento', 'Hoje partilha algo com quem tem menos.', 'Santa Catarina Drexel, rogai por nós. Amém.', 'Deu a sua fortuna aos mais pobres.', 'Partilhar o que se tem'),
  'fr': ('Sainte Catherine Drexel', 'Fondatrice des Sœurs du Saint-Sacrement', 'Aujourd’hui, partage quelque chose avec qui a moins.', 'Sainte Catherine Drexel, prie pour nous. Amen.', 'Elle donna sa fortune aux plus pauvres.', 'Partager ce que l’on a'),
  'de': ('Heilige Katharine Drexel', 'Gründerin der Schwestern vom Allerheiligsten Sakrament', 'Teile heute etwas mit jemandem, der weniger hat.', 'Heilige Katharine Drexel, bitte für uns. Amen.', 'Sie gab ihr Vermögen den Ärmsten.', 'Teilen, was man hat'),
  'la': ('Sancta Catharina Drexel', 'Fundatrix Sororum a Sanctissimo Sacramento', 'Hodie aliquid cum minus habente partire.', 'Sancta Catharina, ora pro nobis. Amen.', 'Divitias suas pauperibus dedit.', 'Partiri quod habemus')},
 'bookShort': ('Ecclesia de Eucharistia', 'Ioannes Paulus II'),
 'names': {'la': 'Catharina', 'es': 'Catalina', 'it': 'Caterina', 'pt': 'Catarina', 'fr': 'Catherine', 'en': 'Katharine', 'de': 'Katharina', 'pl': 'Katarzyna', 'tl': 'Katalina', 'sw': 'Katarina'},
 'feast': k('3 de marzo', 'March 3', '3 marzo', '3 de março', '3 mars', '3. März', 'V Nonas Martias'),
 'places': [
  {'lat': 39.9526, 'lon': -75.1652, 'year': '1858', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Filadelfia', 'Allí nació.'), ('en', 'Philadelphia', 'She was born here.'), ('it', 'Filadelfia', 'Nascita.'), ('pt', 'Filadélfia', 'Nascimento.'), ('fr', 'Philadelphie', 'Naissance.'), ('de', 'Philadelphia', 'Geburtsort.'), ('la', 'Philadelphia', 'Nata.')]}},
  {'lat': 29.9638, 'lon': -90.1067, 'year': '1925', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nueva Orleans', 'La Universidad Xavier de Luisiana.'), ('en', 'New Orleans', 'Xavier University of Louisiana.'), ('it', 'New Orleans', 'Xavier University.'), ('pt', 'Nova Orleães', 'Xavier University.'), ('fr', 'La Nouvelle-Orléans', 'Xavier University.'), ('de', 'New Orleans', 'Xavier University.'), ('la', 'Nova Aurelia', 'Universitas Xaveriana.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Catalina Drexel', 'lead': 'El salmo 147 del día, «Lauda Jerusalem», en las Vísperas de Monteverdi, y dos cantos al Santísimo Sacramento, al que Catalina consagró su vida: el «Ave verum corpus» de William Byrd y el «Panis angelicus» de César Franck.'},
                'en': {'title': 'Music for Saint Katharine Drexel', 'lead': 'The day’s Psalm 147, “Lauda Jerusalem,” in Monteverdi’s Vespers, and two songs to the Blessed Sacrament, to which Katharine consecrated her life: William Byrd’s “Ave verum corpus” and César Franck’s “Panis angelicus.”'}},
 'hymns': [
  {'title': 'Lauda Jerusalem · Monteverdi', 'lang': 'la', 'sub': k('Salmo 147, Vísperas de 1610', 'Psalm 147, Vespers of 1610', 'Salmo 147, Vespro del 1610', 'Salmo 147, Vésperas de 1610', 'Psaume 147, Vêpres de 1610', 'Psalm 147, Marienvesper 1610', 'Psalmus CXLVII'),
   'note': k('«Glorifica al Señor, Jerusalén»: el salmo responsorial de hoy, en la música de Claudio Monteverdi.', '“Praise the Lord, Jerusalem”: today’s responsorial psalm, set by Claudio Monteverdi.', '', '', '', '', ''),
   'listen': [listen('CappellaGabrieli', 'polyphony', 'https://www.youtube.com/watch?v=DShFiNsTJkQ')]},
  {'title': 'Ave verum corpus · Byrd', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus eucharisticus'),
   'note': k('«Salve, verdadero cuerpo nacido de María Virgen»: el canto al Santísimo Sacramento, centro de la vida de Catalina y de sus hermanas.', '“Hail, true body born of the Virgin Mary”: the song to the Blessed Sacrament, center of the life of Katharine and her sisters.', '', '', '', '', ''),
   'listen': [listen('St. Martin’s Chamber Choir', 'choir', 'https://www.youtube.com/watch?v=M2GdQFJBDRY')]},
  {'title': 'Panis angelicus · Franck', 'lang': 'la', 'sub': k('Himno eucarístico de Santo Tomás de Aquino', 'Eucharistic hymn of Saint Thomas Aquinas', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('«El pan de los ángeles se hace pan de los hombres»: el himno de Santo Tomás en la música de César Franck, sobre el pan que se da a los pobres y a los pequeños.', '“The bread of angels becomes the bread of men”: Saint Thomas’s hymn set by César Franck, on the bread given to the poor and the lowly.', '', '', '', '', ''),
   'listen': [listen('Luciano Pavarotti', 'voice', 'https://www.youtube.com/watch?v=Ss_4E90f-iM')]}],
 'playlistLabel': k('Santa Catalina Drexel: escucha las tres piezas seguidas', 'Saint Katharine Drexel: play all three pieces', 'Santa Caterina Drexel: ascolta tutti i brani', 'Santa Catarina Drexel: ouve todas as peças', 'Sainte Catherine Drexel : écoute les trois pièces', 'Heilige Katharine Drexel: alle Stücke anhören', 'Sancta Catharina Drexel: omnia audi'),
 'bookDeep': {'links': [EE | {'lang': 'es'}, EEEN | {'lang': 'en'}],
  'es': {'title': 'Ecclesia de Eucharistia', 'paras': [
   'El 17 de abril de 2003, Jueves Santo, San Juan Pablo II publicó su última encíclica, dedicada a la Eucaristía y a su relación con la Iglesia. Empieza con una frase breve: «La Iglesia vive de la Eucaristía».',
   'En la introducción el Papa recuerda su propia vida de sacerdote: las misas celebradas en capillas de montaña, en las orillas de los lagos, en las grandes basílicas, y dice que en todas ha sentido el carácter universal de la Eucaristía.',
   'El primer capítulo, «Misterio de la fe», explica que la Eucaristía hace presente el sacrificio de Cristo en la cruz y su resurrección. El segundo, «La Eucaristía edifica la Iglesia», muestra cómo la Iglesia nace y crece de este sacramento.',
   'Los capítulos siguientes hablan de la apostolicidad de la Eucaristía, de la comunión eclesial y del decoro de la celebración, con una defensa de la belleza en el arte y la música sagrada.',
   'El último capítulo, «En la escuela de María, mujer eucarística», presenta a la Virgen como modelo para recibir a Jesús.',
   'Santa Catalina Drexel consagró su congregación al Santísimo Sacramento y pasó sus últimos años en oración ante él: esta encíclica ayuda a entender por qué.',
   'El texto está gratis en la página del Vaticano. La introducción se lee en diez minutos.']},
  'en': {'title': 'Ecclesia de Eucharistia', 'paras': [
   'On April 17, 2003, Holy Thursday, Saint John Paul II published his last encyclical, devoted to the Eucharist and its relationship to the Church. It begins with a short sentence: “The Church draws her life from the Eucharist.”',
   'In the introduction the Pope recalls his own life as a priest: Masses celebrated in mountain chapels, on lake shores, in great basilicas, and says that in all of them he felt the universal character of the Eucharist.',
   'The first chapter, “The mystery of faith,” explains that the Eucharist makes present Christ’s sacrifice on the cross and his resurrection. The second, “The Eucharist builds the Church,” shows how the Church is born and grows from this sacrament.',
   'The following chapters speak of the apostolicity of the Eucharist, of ecclesial communion and of the dignity of the celebration, with a defense of beauty in sacred art and music.',
   'The last chapter, “At the school of Mary, woman of the Eucharist,” presents the Virgin as the model for receiving Jesus.',
   'Saint Katharine Drexel consecrated her congregation to the Blessed Sacrament and spent her last years in prayer before it: this encyclical helps us understand why.',
   'The text is free on the Vatican website, in English and Spanish. The introduction can be read in ten minutes.']}}}

if __name__ == '__main__':
    build(D)
