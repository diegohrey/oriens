import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 23 de mayo de 2027: Santísima Trinidad', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-23'}
VN = {'label': 'Vatican News · Santos del 23 de mayo: San Juan Bautista de Rossi', 'url': 'https://www.vaticannews.va/es/santos/05/23.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 232-267: El Padre y la Santísima Trinidad (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p1s2c1p2_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 232-267: The Father and the Holy Trinity (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_one/article_1/paragraph_2_the_father.html'}

AM = ('Señor Jesús, / hoy los once discípulos fueron a Galilea, / al monte que les habías indicado. / Al verte, te adoraron, / aunque algunos dudaban. / Te acercaste y les dijiste: / se me ha dado todo poder en el cielo y en la tierra. / Id y haced discípulos a todos los pueblos, / bautizándolos en el nombre del Padre / y del Hijo / y del Espíritu Santo. / Y sabed que yo estoy con vosotros todos los días, / hasta el fin del mundo. // '
      'Gloria al Padre, / que me creó por amor. / Gloria al Hijo, / que me salvó. / Gloria al Espíritu Santo, / que me hace clamar: / Abba, Padre. / Santísima Trinidad, / habita hoy en mi corazón / y en mi casa, / y enséñame a amar como tú amas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / dichoso el pueblo que el Señor se escogió como heredad. // '
      'Hoy celebramos a la Santísima Trinidad: / un solo Dios, / Padre, Hijo y Espíritu Santo. / En su nombre fuimos bautizados. / Recordamos también a San Juan Bautista de Rossi, / un sacerdote de Roma / que pasaba horas en el confesionario / y visitaba a los pobres y a los enfermos. // '
      'Esta noche, / antes de dormir, / haz despacio la señal de la cruz. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the eleven disciples went to Galilee, to the mountain to which you had ordered them. When they saw you, they worshiped, but they doubted. You approached and said to them: all power in heaven and on earth has been given to me. Go, therefore, and make disciples of all nations, baptizing them in the name of the Father, and of the Son, and of the Holy Spirit. And behold, I am with you always, until the end of the age. '
         'Glory to the Father, who created me out of love. Glory to the Son, who saved me. Glory to the Holy Spirit, who makes me cry out: Abba, Father. Most Holy Trinity, dwell today in my heart and in my home, and teach me to love as you love. Amen.')

D = {'date': '2027-05-23', 'slug': 'santisima-trinidad', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'La Santísima Trinidad', 'title': 'Padre, Hijo y Espíritu Santo', 'am': AM, 'pm': PM,
  'liturgy': 'Santísima Trinidad · Dt 4,32-34.39-40; Sal 32; Rom 8,14-17; Mt 28,16-20',
  'virtue': 'Adoración',
  'gesture': 'Hoy haz despacio la señal de la cruz al levantarte y al acostarte.',
  'life': ['El domingo después de Pentecostés la Iglesia celebra la solemnidad de la Santísima Trinidad: un solo Dios en tres personas, el Padre, el Hijo y el Espíritu Santo. Después de celebrar la Pascua y la venida del Espíritu, la Iglesia contempla el misterio de Dios mismo.',
           'En el Evangelio, Jesús resucitado envía a sus discípulos a bautizar en el nombre del Padre, del Hijo y del Espíritu Santo. San Pablo explica que el Espíritu nos hace hijos de Dios y nos hace llamarlo «Abba», Padre.',
           'El Catecismo enseña que la Trinidad es el misterio central de la fe y de la vida cristiana. No la entendemos del todo, pero la conocemos porque Jesús nos la reveló, y la vivimos cada vez que hacemos la señal de la cruz y rezamos el Gloria.',
           'Este año, el 23 de mayo recuerda también a San Juan Bautista de Rossi, sacerdote nacido en Voggi, en el norte de Italia, y ordenado en Roma en 1721. Pasaba largas horas confesando, y visitaba a los pobres, a los enfermos y a los presos de la ciudad.'],
  'facts': ['Jesús mandó bautizar en el nombre del Padre, del Hijo y del Espíritu Santo.', 'La Trinidad es el misterio central de la fe cristiana.', 'San Juan Bautista de Rossi fue confesor de los pobres de Roma.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: El Padre y la Santísima Trinidad', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'El misterio de la Santísima Trinidad es el misterio central de la fe y de la vida cristiana.', 'cite': 'Catecismo de la Iglesia Católica, 234', 'note': 'Las páginas del Catecismo sobre el Dios uno y trino, explicadas con sencillez.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Trinidad viene del latín «trinitas»: la unidad de tres.'},
 'en': {'name': 'The Most Holy Trinity', 'title': 'Father, Son and Holy Spirit', 'prayer': PR_EN,
  'liturgy': 'Most Holy Trinity · Dt 4:32-34, 39-40; Ps 33; Rom 8:14-17; Mt 28:16-20',
  'virtue': 'Adoration',
  'gesture': 'Today make the sign of the cross slowly when you rise and when you go to bed.',
  'life': ['On the Sunday after Pentecost the Church celebrates the solemnity of the Most Holy Trinity: one God in three persons, the Father, the Son and the Holy Spirit. After celebrating Easter and the coming of the Spirit, the Church contemplates the mystery of God himself.',
           'In the Gospel, the risen Jesus sends his disciples to baptize in the name of the Father, and of the Son, and of the Holy Spirit. Saint Paul explains that the Spirit makes us children of God and makes us call him “Abba,” Father.',
           'The Catechism teaches that the Trinity is the central mystery of Christian faith and life. We do not understand it fully, but we know it because Jesus revealed it to us, and we live it every time we make the sign of the cross and pray the Glory Be.',
           'This year May 23 also remembers Saint John Baptist de Rossi, a priest born in Voggi, in northern Italy, and ordained in Rome in 1721. He spent long hours hearing confessions, and visited the poor, the sick and the prisoners of the city.'],
  'facts': ['Jesus commanded baptism in the name of the Father, the Son and the Holy Spirit.', 'The Trinity is the central mystery of Christian faith.', 'Saint John Baptist de Rossi was confessor to the poor of Rome.'],
  'book': {'title': 'Catechism of the Catholic Church: The Father and the Holy Trinity', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s pages on the one and triune God, explained simply.'},
  'sources': [CCEN],
  'nameNote': 'Trinity comes from the Latin “trinitas”: the unity of three.'},
 'short': {
  'it': ('Santissima Trinità', 'Padre, Figlio e Spirito Santo', 'Oggi fa’ lentamente il segno della croce.', 'Gloria al Padre, al Figlio e allo Spirito Santo. Amen.', 'Il mistero centrale della fede.', 'Adorazione'),
  'pt': ('Santíssima Trindade', 'Pai, Filho e Espírito Santo', 'Hoje faz devagar o sinal da cruz.', 'Glória ao Pai, ao Filho e ao Espírito Santo. Amém.', 'O mistério central da fé.', 'Adoração'),
  'fr': ('Sainte Trinité', 'Père, Fils et Saint-Esprit', 'Aujourd’hui, fais lentement le signe de croix.', 'Gloire au Père, au Fils et au Saint-Esprit. Amen.', 'Le mystère central de la foi.', 'Adoration'),
  'de': ('Dreifaltigkeitssonntag', 'Vater, Sohn und Heiliger Geist', 'Mach heute langsam das Kreuzzeichen.', 'Ehre sei dem Vater und dem Sohn und dem Heiligen Geist. Amen.', 'Das zentrale Geheimnis des Glaubens.', 'Anbetung'),
  'la': ('Sanctissima Trinitas', 'Pater, Filius et Spiritus Sanctus', 'Hodie signum crucis lente fac.', 'Gloria Patri et Filio et Spiritui Sancto. Amen.', 'Mysterium fidei centrale.', 'Adoratio')},
 'bookShort': ('Catechismus: Sanctissima Trinitas', 'Catechismus Catholicae Ecclesiae'),
 'namesTitle': {'es': 'Qué significa «Trinidad»', 'la': 'Quid significet «Trinitas»', 'en': 'What “Trinity” means', 'it': 'Che cosa significa «Trinità»', 'pt': 'O que significa «Trindade»', 'fr': 'Ce que signifie « Trinité »', 'de': 'Was „Dreifaltigkeit“ bedeutet', 'pl': 'Co znaczy „Trójca”', 'tl': 'Ano ang kahulugan ng «Santatlo»', 'sw': 'Maana ya «Utatu»'},
 'names': {'la': 'Trinitas', 'es': 'Trinidad', 'it': 'Trinità', 'pt': 'Trindade', 'fr': 'Trinité', 'en': 'Trinity', 'de': 'Dreifaltigkeit', 'pl': 'Trójca', 'tl': 'Santatlo', 'sw': 'Utatu'},
 'feast': k('Domingo después de Pentecostés, 23 de mayo de 2027', 'Sunday after Pentecost, May 23, 2027', 'Domenica dopo Pentecoste, 23 maggio 2027', 'Domingo depois de Pentecostes, 23 de maio de 2027', 'Dimanche après la Pentecôte, 23 mai 2027', 'Sonntag nach Pfingsten, 23. Mai 2027', 'Dominica post Pentecosten'),
 'places': [
  {'lat': 32.6869, 'lon': 35.3915, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Galilea, el monte', 'Id y bautizad en el nombre del Padre, del Hijo y del Espíritu Santo.'), ('en', 'Galilee, the mountain', 'Go and baptize in the name of the Father, Son and Spirit.'), ('it', 'Galilea, il monte', 'Andate e battezzate.'), ('pt', 'Galileia, o monte', 'Ide e batizai.'), ('fr', 'Galilée, la montagne', 'Allez et baptisez.'), ('de', 'Galiläa, der Berg', 'Geht und tauft.'), ('la', 'Galilaea, mons', 'Euntes baptizate.')]}},
  {'lat': 41.8986, 'lon': 12.4768, 'year': '1764', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'San Juan Bautista de Rossi, confesor de los pobres.'), ('en', 'Rome', 'Saint John Baptist de Rossi, confessor of the poor.'), ('it', 'Roma', 'San Giovanni Battista de Rossi.'), ('pt', 'Roma', 'São João Batista de Rossi.'), ('fr', 'Rome', 'Saint Jean-Baptiste de Rossi.'), ('de', 'Rom', 'Hl. Johannes Baptist de Rossi.'), ('la', 'Roma', 'S. Ioannes Baptista de Rossi.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Santísima Trinidad', 'lead': 'El «Te Deum», el gran himno de alabanza que termina glorificando al Padre, al Hijo y al Espíritu; el «Trisagio», «Santo Dios, Santo fuerte, Santo inmortal», tres veces santo, y el «Laudate Dominum» de Mozart, que acaba con el «Gloria al Padre».'},
                'en': {'title': 'Music for the Most Holy Trinity', 'lead': 'The “Te Deum,” the great hymn of praise to the Father, the Son and the Spirit; the “Trisagion,” “Holy God, Holy Mighty, Holy Immortal,” three times holy; and Mozart’s “Laudate Dominum,” which ends with the “Glory be to the Father.”'}},
 'hymns': [
  {'title': 'Te Deum', 'lang': 'la', 'sub': k('Himno de acción de gracias', 'Hymn of thanksgiving', 'Inno di ringraziamento', 'Hino de ação de graças', 'Hymne d’action de grâce', 'Dankhymnus', 'Hymnus'),
   'note': k('«A ti, oh Dios, te alabamos»: la Iglesia alaba al Padre, al Hijo y al Espíritu Santo.', '“We praise you, O God”: the Church praises the Father, the Son and the Holy Spirit.', '', '', '', '', ''),
   'listen': [listen('Monjes de la Congregación de Solesmes', 'chant', 'https://www.youtube.com/watch?v=sqwV9l-U8ds')]},
  {'title': 'Agios o Theos · Trisagio', 'lang': 'grc', 'sub': k('Trisagio bizantino', 'Byzantine Trisagion', 'Trisagio bizantino', 'Trisagion bizantino', 'Trisagion byzantin', 'Byzantinisches Trishagion', 'Trisagion'),
   'note': k('«Santo Dios, Santo fuerte, Santo inmortal, ten piedad de nosotros»: tres veces santo.', '“Holy God, Holy Mighty, Holy Immortal, have mercy on us”: three times holy.', '', '', '', '', ''),
   'listen': [listen('Schola Albertinum', 'eastern', 'https://www.youtube.com/watch?v=rlOhYSbuly0')]},
  {'title': 'Laudate Dominum · Mozart', 'lang': 'la', 'sub': k('De las Vísperas solemnes de confesor', 'From the Solemn Vespers of a Confessor', 'Dai Vespri solenni', 'Das Vésperas solenes', 'Des Vêpres solennelles', 'Aus den Vesperae solennes', 'Psalmus CXVI'),
   'note': k('«Alabad al Señor, todas las naciones», y al final: «Gloria al Padre, y al Hijo, y al Espíritu Santo».', '“Praise the Lord, all nations,” and at the end: “Glory be to the Father, and to the Son, and to the Holy Spirit.”', '', '', '', '', ''),
   'listen': [listen('Emma Kirkby', 'voice', 'https://www.youtube.com/watch?v=sUrcLzk5oKE')]}],
 'playlistLabel': k('Santísima Trinidad: escucha las tres piezas seguidas', 'Most Holy Trinity: play all three pieces', 'Santissima Trinità: ascolta tutti i brani', 'Santíssima Trindade: ouve todas as peças', 'Sainte Trinité : écoute les trois pièces', 'Dreifaltigkeit: alle Stücke anhören', 'Sanctissima Trinitas: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: El Padre y la Santísima Trinidad', 'paras': [
   'Los números 232 a 267 del Catecismo explican el misterio de la Santísima Trinidad, al comentar las primeras palabras del Credo: «Creo en Dios Padre».',
   'Empiezan por el bautismo: los cristianos son bautizados en el nombre, no en los nombres, del Padre, del Hijo y del Espíritu Santo, porque hay un solo Dios.',
   'El número 234 dice que la Trinidad es el misterio central de la fe y de la vida cristiana, el misterio de Dios en sí mismo, que ilumina todos los demás.',
   'Después muestra cómo Dios se fue revelando: Jesús nos dio a conocer al Padre, y el Padre y el Hijo nos dieron a conocer al Espíritu Santo.',
   'Explica cómo la Iglesia, en los primeros concilios, encontró palabras para decir la fe: una sola naturaleza divina y tres personas distintas, iguales en dignidad.',
   'Termina diciendo que toda la vida cristiana es comunión con cada una de las tres personas, y que estamos llamados a vivir para siempre en la Trinidad.',
   'El texto está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'Catechism of the Catholic Church: The Father and the Holy Trinity', 'paras': [
   'Numbers 232 to 267 of the Catechism explain the mystery of the Most Holy Trinity, commenting on the first words of the Creed: “I believe in God the Father.”',
   'They begin with baptism: Christians are baptized in the name, not the names, of the Father, the Son and the Holy Spirit, because there is only one God.',
   'Number 234 says that the Trinity is the central mystery of Christian faith and life, the mystery of God in himself, which enlightens all the others.',
   'Then it shows how God revealed himself: Jesus made the Father known to us, and the Father and the Son made the Holy Spirit known to us.',
   'It explains how the Church, in the first councils, found words to express the faith: one divine nature and three distinct persons, equal in dignity.',
   'It ends by saying that the whole Christian life is communion with each of the three persons, and that we are called to live forever in the Trinity.',
   'The text is free on the Vatican website and takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
