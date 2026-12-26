import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 3 de mayo de 2027: San Felipe y Santiago, apóstoles', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-03'}
BF = {'label': 'Benedicto XVI · Audiencia general del 6 de septiembre de 2006: el apóstol Felipe (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20060906.html'}
BFEN = {'label': 'Benedict XVI · General Audience, September 6, 2006: the Apostle Philip (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20060906.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / yo soy el camino, / y la verdad, / y la vida. / Nadie va al Padre sino por mí. // '
      'Felipe te pidió: / Señor, muéstranos al Padre y nos basta. / Y tú le respondiste: / hace tanto que estoy con vosotros, / ¿y no me conoces, Felipe? / Quien me ha visto a mí / ha visto al Padre. / Creedme: / yo estoy en el Padre / y el Padre está en mí. // '
      'Señor, / como a Felipe y a Santiago, / muéstrame tu rostro, / y en tu rostro el rostro del Padre. / Que hoy camine contigo, / que diga la verdad, / y que tenga tu vida. / Lo que pida en tu nombre, / tú lo harás. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / a toda la tierra alcanza su pregón. // '
      'San Pablo nos cuenta hoy / que Jesús resucitado se apareció a Pedro, / a los Doce, / a más de quinientos hermanos, / y después a Santiago. // '
      'Hoy celebramos a los apóstoles Felipe y Santiago, / que vieron al Señor / y lo anunciaron hasta el final. // '
      'Esta noche, / antes de dormir, / dile a Jesús: / muéstrame al Padre. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: I am the way and the truth and the life. No one comes to the Father except through me. Philip asked you: Lord, show us the Father, and that will be enough for us. And you answered him: have I been with you for so long a time and you still do not know me, Philip? Whoever has seen me has seen the Father. '
         'Believe me that I am in the Father and the Father is in me. Lord, as you did for Philip and James, show me your face, and in your face the face of the Father. May I walk with you today, speak the truth and have your life. Whatever I ask in your name, you will do. Amen.')

D = {'date': '2027-05-03', 'slug': 'san-felipe-y-santiago-apostoles', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San Felipe y Santiago, apóstoles', 'title': 'Muéstranos al Padre', 'am': AM, 'pm': PM,
  'liturgy': 'San Felipe y Santiago, apóstoles · 1 Cor 15,1-8; Sal 18; Jn 14,6-14',
  'virtue': 'Fidelidad',
  'gesture': 'Hoy invita a alguien a conocer a Jesús, como hizo Felipe.',
  'life': ['Hoy la Iglesia celebra juntos a dos de los doce apóstoles: Felipe y Santiago, llamado el Menor, hijo de Alfeo. Sus cuerpos descansan juntos en la basílica de los Santos Apóstoles, en Roma.',
           'Felipe era de Betsaida, en Galilea, como Pedro y Andrés. Jesús lo llamó con dos palabras: sígueme. Enseguida Felipe buscó a Natanael y le dijo: ven y verás. En la Última Cena le pidió a Jesús: Señor, muéstranos al Padre.',
           'Santiago el Menor es, según la tradición, el mismo Santiago a quien Jesús resucitado se apareció, como cuenta San Pablo en la primera lectura de hoy. Fue el primer responsable de la Iglesia de Jerusalén y habló en el concilio de los apóstoles.',
           'La tradición le atribuye la Carta de Santiago, que pide una fe que se vea en las obras. Los dos apóstoles dieron testimonio de Cristo hasta el final de su vida, y según la tradición los dos entregaron la vida como mártires.'],
  'facts': ['Felipe era de Betsaida, como Pedro y Andrés.', 'Felipe le pidió a Jesús: muéstranos al Padre.', 'Santiago fue el primer responsable de la Iglesia de Jerusalén.'],
  'book': {'title': 'El apóstol Felipe', 'author': 'Benedicto XVI, 2006', 'quote': 'En su rostro vemos realmente quién es Dios y cómo es Dios.', 'cite': 'Audiencia general del 6 de septiembre de 2006', 'note': 'Una de las catequesis de Benedicto XVI sobre los doce apóstoles, dedicada a Felipe.'},
  'sources': [EV, BF],
  'nameNote': 'Felipe viene del griego «Phílippos»: amigo de los caballos. Santiago viene de «Sant Iacob», San Jacobo.'},
 'en': {'name': 'Saints Philip and James, Apostles', 'title': 'Show us the Father', 'prayer': PR_EN,
  'liturgy': 'Saints Philip and James, Apostles · 1 Cor 15:1-8; Ps 19; Jn 14:6-14',
  'virtue': 'Faithfulness',
  'gesture': 'Today invite someone to know Jesus, as Philip did.',
  'life': ['Today the Church celebrates together two of the twelve apostles: Philip, and James called the Less, son of Alphaeus. Their bodies rest together in the basilica of the Holy Apostles in Rome.',
           'Philip came from Bethsaida in Galilee, like Peter and Andrew. Jesus called him with two words: follow me. At once Philip looked for Nathanael and told him: come and see. At the Last Supper he asked Jesus: Lord, show us the Father.',
           'James the Less is, according to tradition, the same James to whom the risen Jesus appeared, as Saint Paul says in today’s first reading. He was the first leader of the Church of Jerusalem and spoke at the council of the apostles.',
           'Tradition attributes to him the Letter of James, which asks for a faith that shows itself in works. Both apostles bore witness to Christ to the end of their lives, and according to tradition both gave their lives as martyrs.'],
  'facts': ['Philip came from Bethsaida, like Peter and Andrew.', 'Philip asked Jesus: show us the Father.', 'James was the first leader of the Church of Jerusalem.'],
  'book': {'title': 'The Apostle Philip', 'author': 'Benedict XVI, 2006', 'quote': '', 'cite': '', 'note': 'One of Benedict XVI’s catecheses on the twelve apostles, devoted to Philip.'},
  'sources': [BFEN],
  'nameNote': 'Philip comes from the Greek “Philippos”: lover of horses. James comes from Jacob.'},
 'short': {
  'it': ('Santi Filippo e Giacomo, apostoli', 'Mostraci il Padre', 'Oggi invita qualcuno a conoscere Gesù, come Filippo.', 'Signore, mostrami il tuo volto. Amen.', 'Filippo era di Betsaida.', 'Fedeltà'),
  'pt': ('São Filipe e São Tiago, apóstolos', 'Mostra-nos o Pai', 'Hoje convida alguém a conhecer Jesus, como Filipe.', 'Senhor, mostra-me o teu rosto. Amém.', 'Filipe era de Betsaida.', 'Fidelidade'),
  'fr': ('Saints Philippe et Jacques, apôtres', 'Montre-nous le Père', 'Aujourd’hui, invite quelqu’un à connaître Jésus, comme Philippe.', 'Seigneur, montre-moi ton visage. Amen.', 'Philippe était de Bethsaïde.', 'Fidélité'),
  'de': ('Heilige Philippus und Jakobus, Apostel', 'Zeig uns den Vater', 'Lade heute jemanden ein, Jesus kennenzulernen, wie Philippus.', 'Herr, zeig mir dein Angesicht. Amen.', 'Philippus stammte aus Betsaida.', 'Treue'),
  'la': ('Sancti Philippus et Iacobus, apostoli', 'Ostende nobis Patrem', 'Hodie aliquem ad Iesum voca.', 'Domine, ostende mihi faciem tuam. Amen.', 'Philippus a Bethsaida.', 'Fidelitas')},
 'bookShort': ('Apostolus Philippus', 'Benedictus XVI'),
 'names': {'la': 'Philippus', 'es': 'Felipe', 'it': 'Filippo', 'pt': 'Filipe', 'fr': 'Philippe', 'en': 'Philip', 'de': 'Philipp', 'pl': 'Filip', 'tl': 'Felipe', 'sw': 'Filipo'},
 'feast': k('3 de mayo', 'May 3', '3 maggio', '3 de maio', '3 mai', '3. Mai', 'V Nonas Maias'),
 'places': [
  {'lat': 32.9097, 'lon': 35.6311, 'year': '28', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Betsaida', 'El pueblo de Felipe.'), ('en', 'Bethsaida', 'Philip’s town.'), ('it', 'Betsaida', 'Patria di Filippo.'), ('pt', 'Betsaida', 'Terra de Filipe.'), ('fr', 'Bethsaïde', 'Village de Philippe.'), ('de', 'Betsaida', 'Heimat des Philippus.'), ('la', 'Bethsaida', 'Patria Philippi.')]}},
  {'lat': 31.7767, 'lon': 35.2345, 'year': '50', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Donde Santiago guió a la Iglesia.'), ('en', 'Jerusalem', 'Where James led the Church.'), ('it', 'Gerusalemme', 'Giacomo guida la Chiesa.'), ('pt', 'Jerusalém', 'Tiago guia a Igreja.'), ('fr', 'Jérusalem', 'Jacques guide l’Église.'), ('de', 'Jerusalem', 'Jakobus leitet die Kirche.'), ('la', 'Hierusalem', 'Iacobus Ecclesiam regit.')]}},
  {'lat': 41.8985, 'lon': 12.4833, 'year': '570', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Santos Apóstoles', 'Donde descansan los dos.'), ('en', 'Rome, Holy Apostles', 'Where both rest.'), ('it', 'Roma, Santi Apostoli', 'Vi riposano.'), ('pt', 'Roma, Santos Apóstolos', 'Ali repousam.'), ('fr', 'Rome, Saints-Apôtres', 'Ils y reposent.'), ('de', 'Rom, Santi Apostoli', 'Hier ruhen sie.'), ('la', 'Roma, Ss. Apostoli', 'Hic quiescunt.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Felipe y Santiago', 'lead': '«Exsultet orbis gaudiis», el himno de los apóstoles; «In omnem terram», «a toda la tierra alcanza su pregón», de Palestrina, sobre el salmo de hoy, y «The Call», de Vaughan Williams, que canta a Jesús «mi camino, mi verdad, mi vida», como en el Evangelio.'},
                'en': {'title': 'Music for Philip and James', 'lead': '“Exsultet orbis gaudiis,” the hymn of the apostles; Palestrina’s “In omnem terram,” “their sound has gone out into all the earth,” on today’s psalm; and Vaughan Williams’s “The Call,” “Come, my Way, my Truth, my Life,” as in the Gospel.'}},
 'hymns': [
  {'title': 'Exsultet orbis gaudiis', 'lang': 'la', 'sub': k('Himno de los apóstoles', 'Hymn of the apostles', 'Inno degli apostoli', 'Hino dos apóstolos', 'Hymne des apôtres', 'Apostelhymnus', 'Hymnus de Apostolis'),
   'note': k('«Que el mundo se alegre»: el himno de las vísperas de los apóstoles.', '“Let the world rejoice”: the Vespers hymn of the apostles.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=xYrbhAytHwQ')]},
  {'title': 'In omnem terram · Palestrina', 'lang': 'la', 'sub': k('Ofertorio de los apóstoles', 'Offertory of the apostles', 'Offertorio degli apostoli', 'Ofertório dos apóstolos', 'Offertoire des apôtres', 'Offertorium der Apostel', 'Offertorium'),
   'note': k('«A toda la tierra alcanza su pregón»: el salmo de hoy, en la voz de Palestrina.', '“Their sound has gone out into all the earth”: today’s psalm, in Palestrina’s voice.', '', '', '', '', ''),
   'listen': [listen('manuelspcool', 'polyphony', 'https://www.youtube.com/watch?v=_h3FEhcs428')]},
  {'title': 'The Call · Vaughan Williams', 'lang': 'en', 'sub': k('De las «Cinco canciones místicas»', 'From Five Mystical Songs', 'Dalle Cinque canzoni mistiche', 'Das Cinco canções místicas', 'Des Cinq chants mystiques', 'Aus Fünf mystische Lieder', 'Cantus'),
   'note': k('«Ven, mi camino, mi verdad, mi vida», sobre el poema de George Herbert: el Evangelio de hoy.', '“Come, my Way, my Truth, my Life,” on George Herbert’s poem: today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('Orphean Sodality', 'choir', 'https://www.youtube.com/watch?v=jg9QZ_Jeqqo')]}],
 'playlistLabel': k('Felipe y Santiago: escucha las tres piezas seguidas', 'Philip and James: play all three pieces', 'Filippo e Giacomo: ascolta tutti i brani', 'Filipe e Tiago: ouve todas as peças', 'Philippe et Jacques : écoute les trois pièces', 'Philippus und Jakobus: alle Stücke anhören', 'Philippus et Iacobus: omnia audi'),
 'bookDeep': {'links': [BF | {'lang': 'es'}, BFEN | {'lang': 'en'}],
  'es': {'title': 'El apóstol Felipe', 'paras': [
   'El 6 de septiembre de 2006, Benedicto XVI dedicó su audiencia general al apóstol Felipe, dentro de su serie de catequesis sobre los doce.',
   'Recuerda que Felipe tenía un nombre griego y era de Betsaida. Cuando encontró a Jesús, no le dio a Natanael una idea, sino una invitación: ven y verás. Hay que conocer a Jesús de cerca.',
   'El Papa explica que Jesús eligió a los doce, ante todo, para que estuvieran con él y lo conocieran de verdad.',
   'En la multiplicación de los panes, Jesús le pregunta a Felipe dónde comprar pan para tanta gente, y Felipe responde con realismo. Más tarde, unos griegos le piden a Felipe ver a Jesús, y él los lleva al Señor.',
   'En la Última Cena, Felipe pide ver al Padre. Jesús responde que quien lo ha visto a él ha visto al Padre. En su rostro vemos quién es Dios y cómo es Dios.',
   'Por eso, dice el Papa, Jesús no es sólo un maestro: es un amigo, y más aún, un hermano. Nos invita a conocerlo con el corazón, para poder llevar a otros hacia él.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'The Apostle Philip', 'paras': [
   'On September 6, 2006, Benedict XVI devoted his general audience to the apostle Philip, in his series of catecheses on the Twelve.',
   'He recalls that Philip had a Greek name and came from Bethsaida. When he found Jesus, he gave Nathanael not an idea but an invitation: come and see. Jesus must be known up close.',
   'The Pope explains that Jesus chose the Twelve above all to be with him and truly come to know him.',
   'At the multiplication of the loaves, Jesus asks Philip where to buy bread for so many, and Philip answers realistically. Later some Greeks ask Philip to see Jesus, and he brings them to the Lord.',
   'At the Last Supper, Philip asks to see the Father. Jesus answers that whoever has seen him has seen the Father. In his face we see who God is and what God is like.',
   'That is why, the Pope says, Jesus is not only a teacher: he is a friend, and even more, a brother. He invites us to know him with the heart, so we can lead others to him.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
