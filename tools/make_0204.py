import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 4 de febrero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-04'}
CE = {'label': 'Catholic Encyclopedia · St. Joseph of Leonessa (New Advent)', 'url': 'https://www.newadvent.org/cathen/08521b.htm'}
EN = {'label': 'Pablo VI · Evangelii nuntiandi, exhortación apostólica sobre la evangelización, 8 de diciembre de 1975 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/es/apost_exhortations/documents/hf_p-vi_exh_19751208_evangelii-nuntiandi.html'}
ENEN = {'label': 'Paul VI · Evangelii nuntiandi, on evangelization, December 8, 1975 (vatican.va, in Spanish)', 'url': EN['url']}

AM = ('San José de Leonisa, / de joven dejaste un matrimonio arreglado / y entraste en los capuchinos, / los hijos pobres de San Francisco. // '
      'Tus superiores te enviaron a Constantinopla / a acompañar a los cristianos cautivos, / encadenados en las galeras. / Los consolabas, / los confesabas / y compartías su pan. // '
      'Tuviste el valor de querer anunciar a Cristo / ante el mismo sultán, / y por eso te hicieron sufrir mucho. // '
      'De vuelta en Italia / predicaste en los pueblos, / lavaste los pies a los peregrinos pobres / y sembraste una huerta para los que no tenían qué comer. // '
      'Hoy el Evangelio dice / que Jesús envió a los doce de dos en dos. // '
      'Señor, / envíanos también a nosotros, / sin miedo y con alegría, / a los que están solos y presos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San José de Leonisa visitaba a los presos / y les llevaba consuelo / y la palabra de Dios. // '
      'Esta noche reza por los que están en la cárcel, / por sus familias / y por los que trabajan con ellos. // '
      'Y piensa en alguien que vive encerrado de otra manera: / en la tristeza, / en una enfermedad, / en la soledad. / Mañana, / si puedes, / búscalo. // '
      'San José de Leonisa, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Joseph of Leonessa, as a young man you left an arranged marriage and joined the Capuchins, the poor sons of Saint Francis. Your superiors sent you to Constantinople to stay with the Christian captives chained in the galleys. You comforted them, heard their confessions and shared their bread. '
         'You had the courage to want to proclaim Christ before the sultan himself, and for that they made you suffer greatly. Back in Italy you preached in the villages, washed the feet of poor pilgrims and planted a garden for those who had nothing to eat. '
         'Today the Gospel says Jesus sent out the Twelve two by two. Lord, send us too, without fear and with joy, to those who are alone and imprisoned. Amen.')

D = {'date': '2027-02-04', 'slug': 'san-jose-de-leonisa', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San José de Leonisa', 'title': 'Presbítero capuchino, misionero de los cautivos', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la IV semana del tiempo ordinario · el Martirologio recuerda a San José de Leonisa, presbítero capuchino, memoria en la familia franciscana · Heb 12,18-19.21-24; Sal 48; Mc 6,7-13',
  'virtue': 'El celo que no tiene miedo',
  'gesture': 'Hoy reza por los presos y por sus familias.',
  'life': ['José nació en 1556 en Leonisa, en el centro de Italia, y lo bautizaron con el nombre de Eufranio Desiderio. De niño ya le gustaba rezar y hacer pequeños altares. Su tío le había arreglado un matrimonio, pero después de una fiebre, hacia los dieciséis años, entró en los capuchinos, la reforma franciscana, y tomó el nombre de José.',
           'En 1587 sus superiores lo enviaron a Constantinopla, la actual Estambul, para atender a los cristianos cautivos. Trabajó sobre todo con los que estaban presos en las galeras, y él mismo estuvo un tiempo en la cárcel hasta que el representante de Venecia consiguió liberarlo.',
           'Después intentó entrar en el palacio para anunciar a Cristo ante el sultán. Lo detuvieron y lo condenaron, y sus biógrafos cuentan que fue liberado de manera inesperada. Volvió a Italia trayendo consigo a un arzobispo griego que se reconcilió con la Iglesia en Roma.',
           'En Italia predicó sin descanso por su tierra. En el Jubileo del año 1600, en Otricoli, dio de comer a los peregrinos pobres y les lavó los pies, y en Todi cultivó una huerta para los necesitados. Partió al cielo el 4 de febrero de 1612, y el papa Benedicto XIV lo canonizó.'],
  'facts': ['Su nombre de bautismo era Eufranio Desiderio.', 'Desde 1587 atendió en Constantinopla a los cristianos presos en las galeras.', 'En el Jubileo de 1600 sirvió a los peregrinos pobres en Otricoli.'],
  'book': {'title': 'Evangelii nuntiandi', 'author': 'Pablo VI, 1975', 'quote': 'Evangelizar constituye la dicha y vocación propia de la Iglesia.', 'cite': 'Evangelii nuntiandi, 14', 'note': 'La exhortación de Pablo VI sobre el anuncio del Evangelio en el mundo de hoy, con su idea más famosa: el mundo escucha más a los testigos que a los maestros.'},
  'sources': [EV, CE, EN],
  'nameNote': '«José» viene del hebreo Yosef, «Dios añadirá». «De Leonisa» es por el pueblo donde nació.'},
 'en': {'name': 'Saint Joseph of Leonessa', 'title': 'Capuchin priest, missionary to captives', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Fourth Week in Ordinary Time · the Martyrology remembers Saint Joseph of Leonessa, Capuchin priest, a memorial in the Franciscan family · Heb 12:18-19, 21-24; Ps 48; Mk 6:7-13',
  'virtue': 'Zeal without fear',
  'gesture': 'Today pray for prisoners and their families, and if you can, help someone who visits them.',
  'life': ['Joseph was born in 1556 at Leonessa, in central Italy, and was baptized Eufranio Desiderio. As a child he loved to pray and build little altars. His uncle had arranged a marriage for him, but after a fever, at about sixteen, he joined the Capuchins, the Franciscan reform, and took the name Joseph.',
           'In 1587 his superiors sent him to Constantinople, today’s Istanbul, to care for Christian captives. He worked above all with those held in the galleys, and he himself was imprisoned for a time until the Venetian representative obtained his release.',
           'Then he tried to enter the palace to proclaim Christ before the sultan. He was seized and condemned, and his biographers say he was set free unexpectedly. He returned to Italy bringing with him a Greek archbishop who was reconciled with the Church in Rome.',
           'In Italy he preached tirelessly in his homeland. During the Jubilee of 1600, at Otricoli, he fed poor pilgrims and washed their feet, and at Todi he grew a garden for the needy. He went to heaven on February 4, 1612, and Pope Benedict XIV canonized him.'],
  'facts': ['His baptismal name was Eufranio Desiderio.', 'From 1587 he cared for Christians held in the galleys of Constantinople.', 'During the Jubilee of 1600 he served poor pilgrims at Otricoli.'],
  'book': {'title': 'Evangelii nuntiandi', 'author': 'Paul VI, 1975', 'quote': '', 'cite': '', 'note': 'Paul VI’s exhortation on proclaiming the Gospel in today’s world, with its most famous idea: the world listens more to witnesses than to teachers.'},
  'sources': [CE, ENEN],
  'nameNote': '“Joseph” comes from the Hebrew Yosef, “God will add.” “Of Leonessa” is for the town where he was born.'},
 'short': {
  'it': ('San Giuseppe da Leonessa', 'Sacerdote cappuccino', 'Oggi prega per i carcerati e le loro famiglie.', 'San Giuseppe, prega per i prigionieri. Amen.', 'Cappuccino, servì i cristiani schiavi nelle galee di Costantinopoli.', 'Lo zelo senza paura'),
  'pt': ('São José de Leonessa', 'Presbítero capuchinho', 'Hoje reza pelos presos e suas famílias.', 'São José, roga pelos presos. Amém.', 'Capuchinho, serviu os cristãos cativos nas galés de Constantinopla.', 'O zelo sem medo'),
  'fr': ('Saint Joseph de Léonessa', 'Prêtre capucin', 'Aujourd’hui, prie pour les prisonniers et leurs familles.', 'Saint Joseph, prie pour les prisonniers. Amen.', 'Capucin, il servit les chrétiens captifs sur les galères de Constantinople.', 'Le zèle sans peur'),
  'de': ('Heiliger Josef von Leonessa', 'Kapuzinerpriester', 'Bete heute für Gefangene und ihre Familien.', 'Heiliger Josef, bitte für die Gefangenen. Amen.', 'Als Kapuziner diente er den gefangenen Christen auf den Galeeren von Konstantinopel.', 'Eifer ohne Furcht'),
  'la': ('Sanctus Iosephus a Leonissa', 'Presbyter Capuccinus', 'Hodie ora pro captivis.', 'Sancte Ioseph, ora pro captivis. Amen.', 'Captivis Christianis Constantinopoli servivit.', 'Zelus sine timore')},
 'bookShort': ('Evangelii nuntiandi', 'Paulus VI'),
 'names': {'la': 'Iosephus', 'es': 'José', 'it': 'Giuseppe', 'pt': 'José', 'fr': 'Joseph', 'en': 'Joseph', 'de': 'Josef', 'pl': 'Józef', 'tl': 'Jose', 'sw': 'Yosefu'},
 'feast': k('4 de febrero', 'February 4', '4 febbraio', '4 de fevereiro', '4 février', '4. Februar', 'Die IV Februarii'),
 'places': [
  {'lat': 42.5653, 'lon': 12.9614, 'year': '1556', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Leonisa', 'Nace Eufranio Desiderio.'), ('en', 'Leonessa', 'Eufranio Desiderio is born.'), ('it', 'Leonessa', 'Nasce Eufranio Desiderio.'), ('pt', 'Leonessa', 'Nasce Eufranio Desiderio.'), ('fr', 'Leonessa', 'Naissance d’Eufranio Desiderio.'), ('de', 'Leonessa', 'Eufranio Desiderio wird geboren.'), ('la', 'Leonissa', 'Nascitur.')]}},
  {'lat': 41.0082, 'lon': 28.9784, 'year': '1587', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Constantinopla (Estambul)', 'Sirve a los cristianos cautivos.'), ('en', 'Constantinople (Istanbul)', 'Serves Christian captives.'), ('it', 'Costantinopoli (Istanbul)', 'Serve i cristiani prigionieri.'), ('pt', 'Constantinopla (Istambul)', 'Serve os cristãos cativos.'), ('fr', 'Constantinople (Istanbul)', 'Sert les chrétiens captifs.'), ('de', 'Konstantinopel (Istanbul)', 'Dient gefangenen Christen.'), ('la', 'Constantinopolis', 'Captivis servit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San José de Leonisa', 'lead': 'El himno de los santos confesores, «Este confesor del Señor»; el Cántico de las criaturas de San Francisco, cantado por el obispo de Asís; y el salmo «Qué bueno y qué dulce es que los hermanos vivan unidos», para los enviados de dos en dos.'},
                'en': {'title': 'Music for Saint Joseph of Leonessa', 'lead': 'The hymn of holy confessors, “This confessor of the Lord”; Saint Francis’s Canticle of the Creatures, sung by the bishop of Assisi; and the psalm “How good and pleasant it is when brothers live in unity,” for those sent two by two.'}},
 'hymns': [
  {'title': 'Iste confessor', 'lang': 'la', 'sub': k('Himno gregoriano de los santos confesores', 'Gregorian hymn of holy confessors', 'Inno dei santi confessori', 'Hino dos santos confessores', 'Hymne des saints confesseurs', 'Hymnus der heiligen Bekenner', 'Hymnus'),
   'note': k('El himno que la Iglesia canta para los santos pastores que dieron testimonio de Cristo con su vida.', 'The hymn the Church sings for holy pastors who bore witness to Christ with their lives.', '', '', '', '', ''),
   'listen': [listen('Pieter Stevens', 'chant', 'https://www.youtube.com/watch?v=bfMy8JDl6Hg')]},
  {'title': 'Cantico di Frate Sole', 'lang': 'it', 'sub': k('El Cántico de las criaturas de San Francisco', 'Saint Francis’s Canticle of the Creatures', 'Il Cantico delle creature', 'O Cântico das criaturas', 'Le Cantique des créatures', 'Der Sonnengesang', 'Canticum creaturarum'),
   'note': k('«Alabado seas, mi Señor, con todas tus criaturas, especialmente el hermano sol»: la oración de San Francisco, padre de los capuchinos, cantada por el obispo de Asís, Domenico Sorrentino.', '“Praised be you, my Lord, with all your creatures, especially brother sun”: the prayer of Saint Francis, father of the Capuchins, sung by the bishop of Assisi, Domenico Sorrentino.', '', '', '', '', ''),
   'listen': [listen('Domenico Sorrentino, obispo de Asís', 'voice', 'https://www.youtube.com/watch?v=hN-gQJHBv98')]},
  {'title': 'Ecce quam bonum', 'lang': 'la', 'sub': k('Salmo 133 en canto gregoriano', 'Psalm 133 in Gregorian chant', 'Salmo 133', 'Salmo 133', 'Psaume 133', 'Psalm 133', 'Psalmus CXXXII'),
   'note': k('«Qué bueno y qué dulce es que los hermanos vivan unidos»: para los discípulos que Jesús envía de dos en dos en el Evangelio de hoy.', '“How good and pleasant it is when brothers live in unity”: for the disciples Jesus sends out two by two in today’s Gospel.', '', '', '', '', ''),
   'latin': ['Ecce quam bonum et quam iucundum\nhabitare fratres in unum.'],
   'tr': k(['Qué bueno y qué dulce\nes que los hermanos vivan unidos.'], ['How good and how pleasant it is\nwhen brothers live in unity.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=jdp3LnXEoy0')]}],
 'playlistLabel': k('San José de Leonisa: escucha las tres piezas seguidas', 'Saint Joseph of Leonessa: play all three pieces', 'San Giuseppe da Leonessa: ascolta tutti i brani', 'São José de Leonessa: ouve todas as peças', 'Saint Joseph de Léonessa : écoute les trois pièces', 'Heiliger Josef von Leonessa: alle Stücke anhören', 'Sanctus Iosephus: omnia audi'),
 'bookDeep': {'links': [EN | {'lang': 'es'}, CE | {'lang': 'en'}],
  'es': {'title': 'Evangelii nuntiandi', 'paras': [
   'El 8 de diciembre de 1975, al cerrar el Año Santo y diez años después del Concilio, Pablo VI publicó una exhortación sobre la evangelización en el mundo de hoy. La escribió recogiendo el trabajo del Sínodo de los Obispos de 1974.',
   'Empieza por Jesús, el primer evangelizador, y de ahí pasa a la Iglesia, que existe para evangelizar. Pablo VI lo dice así: evangelizar es la dicha y la vocación propia de la Iglesia. Y añade que la Iglesia misma necesita ser evangelizada siempre.',
   'Después explica qué es evangelizar. No es solo hablar: es un camino que incluye el testimonio, el anuncio claro de Jesucristo, la conversión, la entrada en la comunidad y los sacramentos.',
   'En la parte sobre los medios está su frase más conocida: el hombre de hoy escucha más a gusto a los que dan testimonio que a los que enseñan, y si escucha a los que enseñan, es porque dan testimonio.',
   'También habla de a quién se anuncia el Evangelio: a los que no conocen a Cristo, a los que se han alejado, a los que creen pero no practican. Y de quién lo anuncia: toda la Iglesia, el papa, los obispos, los sacerdotes, los religiosos, las familias, los laicos y los jóvenes.',
   'San José de Leonisa lo vivió así, con más obras que palabras: se fue a vivir entre los presos de las galeras para que supieran que Dios no los había olvidado.',
   'La exhortación está gratis en la página del Vaticano. Se lee en una hora y media, y el número 41 solo, en un minuto.']},
  'en': {'title': 'Evangelii nuntiandi', 'paras': [
   'On December 8, 1975, closing the Holy Year and ten years after the Council, Paul VI published an exhortation on evangelization in today’s world, gathering the work of the 1974 Synod of Bishops.',
   'It begins with Jesus, the first evangelizer, and then turns to the Church, which exists to evangelize. Paul VI puts it this way: evangelizing is the proper joy and vocation of the Church. And he adds that the Church herself always needs to be evangelized.',
   'Then he explains what evangelizing is. It is not only speaking: it is a path that includes witness, the clear proclamation of Jesus Christ, conversion, entry into the community and the sacraments.',
   'In the section on means comes its best-known sentence: people today listen more willingly to witnesses than to teachers, and if they listen to teachers, it is because they are witnesses.',
   'It also speaks of to whom the Gospel is proclaimed: those who do not know Christ, those who have drifted away, those who believe but do not practice. And of who proclaims it: the whole Church, the pope, bishops, priests, religious, families, lay people and the young.',
   'Saint Joseph of Leonessa lived it that way, with more deeds than words: he went to live among the galley prisoners so they would know God had not forgotten them.',
   'The exhortation is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
