import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 15 de febrero de 2027: lunes de la I semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-15'}
VA = {'label': 'Santa Sede · San Claudio de la Colombière, biografía para la canonización, 31 de mayo de 1992 (vatican.va)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_19920531_la-colombiere_sp.html'}
VAEN = {'label': 'Holy See · Saint Claude La Colombière, biography for the canonization, May 31, 1992 (vatican.va, in Spanish)', 'url': VA['url']}
DN = {'label': 'Francisco · Dilexit nos, encíclica sobre el amor humano y divino del Corazón de Jesucristo, 24 de octubre de 2024 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/20241024-enciclica-dilexit-nos.html'}
DNEN = {'label': 'Francis · Dilexit nos, on the human and divine love of the Heart of Jesus Christ, October 24, 2024 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/encyclicals/documents/20241024-enciclica-dilexit-nos.html'}

AM = ('San Claudio de la Colombière, / jesuita francés, / te enviaron a Paray-le-Monial, / y allí conociste a una monja humilde, / Santa Margarita María. // '
      'Ella te contó que Jesús le mostraba su Corazón, / lleno de amor por los hombres. / Tú la escuchaste, / la defendiste / y la animaste a seguir adelante. // '
      'Después predicaste en Londres, / en tiempos difíciles para los católicos. / Te encarcelaron por una acusación falsa / y te expulsaron de Inglaterra, / ya enfermo. // '
      'Hoy el Evangelio dice: / lo que hicieron a uno de estos más pequeños, / a mí me lo hicieron. // '
      'Corazón de Jesús, / haz nuestro corazón semejante al tuyo. / Que te reconozcamos en el pobre, / en el enfermo, / en el preso / y en el que está solo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Claudio escribió una oración de confianza que empieza así: / estoy tan convencido, Dios mío, / de que velas sobre todos los que esperan en ti. // '
      'Esta noche repítela con él / y deja en el Corazón de Jesús / lo que te preocupa. // '
      'Mañana da de comer, / visita / o consuela a alguien, / porque en él te espera Jesús. // '
      'San Claudio de la Colombière, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Claude de la Colombière, French Jesuit, you were sent to Paray-le-Monial, and there you met a humble nun, Saint Margaret Mary. She told you that Jesus was showing her his Heart, full of love for humanity. You listened to her, defended her and encouraged her to go on. '
         'Then you preached in London, in hard times for Catholics. You were imprisoned on a false charge and expelled from England, already ill. Today the Gospel says: whatever you did for one of these least ones, you did for me. '
         'Heart of Jesus, make our hearts like yours. May we recognize you in the poor, the sick, the prisoner and the lonely. Amen.')

D = {'date': '2027-02-15', 'slug': 'san-claudio-de-la-colombiere', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Claudio de la Colombière', 'title': 'Presbítero jesuita, apóstol del Sagrado Corazón', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la I semana de Cuaresma · Martirologio: San Claudio de la Colombière, presbítero · Lv 19,1-2.11-18; Sal 19; Mt 25,31-46',
  'virtue': 'La confianza en el Corazón de Jesús',
  'gesture': 'Hoy haz una obra de misericordia sin esperar nada.',
  'life': ['Claudio nació el 2 de febrero de 1641 en Saint-Symphorien, en el Delfinado, en Francia. A los diecisiete años entró en el noviciado de los jesuitas en Aviñón. Él mismo confesó que al principio sentía una enorme aversión a esa vida, pero la abrazó por amor a Dios.',
           'El 2 de febrero de 1675, después de su profesión solemne, lo nombraron rector del colegio de Paray-le-Monial. En el monasterio de la Visitación de esa ciudad vivía Santa Margarita María Alacoque, que decía recibir revelaciones del Corazón de Jesús. Claudio fue su director espiritual, la defendió, aprobó lo que ella vivía y la animó a escribirlo.',
           'En 1676 lo enviaron a Londres como predicador de la duquesa de York. A finales de 1678, durante una persecución contra los católicos, lo arrestaron con una acusación falsa de conspiración. Pasó unas tres semanas en la cárcel y un decreto real lo expulsó de Inglaterra. Volvió a Francia muy enfermo.',
           'Partió al cielo en Paray-le-Monial el 15 de febrero de 1682. Pío XI lo beatificó en 1929 y San Juan Pablo II lo canonizó el 31 de mayo de 1992. En 2024 el papa Francisco le dedicó varios números de su encíclica sobre el Corazón de Jesús, Dilexit nos.'],
  'facts': ['Fue el director espiritual de Santa Margarita María Alacoque.', 'Estuvo preso en Londres por una acusación falsa y fue expulsado de Inglaterra.', 'El papa Francisco habla de él en la encíclica Dilexit nos, de 2024.'],
  'book': {'title': 'Dilexit nos', 'author': 'Francisco, 2024', 'quote': 'Estoy tan convencido, Dios mío, de que velas sobre todos los que esperan en ti.', 'cite': 'Oración de San Claudio, citada en Dilexit nos, 126', 'note': 'La encíclica del papa Francisco sobre el amor del Corazón de Jesús, que dedica varios números a San Claudio de la Colombière.'},
  'sources': [EV, VA, DN],
  'nameNote': '«Claudio» viene del latín Claudius, nombre de una antigua familia romana. En francés se dice Claude.'},
 'en': {'name': 'Saint Claude de la Colombière', 'title': 'Jesuit priest, apostle of the Sacred Heart', 'prayer': PR_EN,
  'liturgy': 'Monday of the First Week of Lent · Roman Martyrology: Saint Claude de la Colombière, priest · Lv 19:1-2, 11-18; Ps 19; Mt 25:31-46',
  'virtue': 'Trust in the Heart of Jesus',
  'gesture': 'Today do a work of mercy expecting nothing back.',
  'life': ['Claude was born on February 2, 1641, in Saint-Symphorien, in the Dauphiné, France. At seventeen he entered the Jesuit novitiate in Avignon. He himself admitted that at first he felt a great aversion to that life, but he embraced it out of love for God.',
           'On February 2, 1675, after his solemn profession, he was made rector of the college at Paray-le-Monial. In the town’s Visitation monastery lived Saint Margaret Mary Alacoque, who said she received revelations of the Heart of Jesus. Claude became her spiritual director, defended her, approved what she was living and encouraged her to write it down.',
           'In 1676 he was sent to London as preacher to the Duchess of York. At the end of 1678, during a persecution of Catholics, he was arrested on a false charge of conspiracy. He spent about three weeks in prison, and a royal decree expelled him from England. He returned to France very ill.',
           'He went to heaven at Paray-le-Monial on February 15, 1682. Pius XI beatified him in 1929, and Saint John Paul II canonized him on May 31, 1992. In 2024 Pope Francis devoted several sections of his encyclical on the Heart of Jesus, Dilexit nos, to him.'],
  'facts': ['He was the spiritual director of Saint Margaret Mary Alacoque.', 'He was imprisoned in London on a false charge and expelled from England.', 'Pope Francis writes about him in the 2024 encyclical Dilexit nos.'],
  'book': {'title': 'Dilexit nos', 'author': 'Francis, 2024', 'quote': 'When Saint Claude de La Colombière learned of the experiences of Saint Margaret Mary, he immediately undertook her defence.', 'cite': 'Dilexit nos, 125', 'note': 'Pope Francis’s encyclical on the love of the Heart of Jesus, which devotes several sections to Saint Claude de la Colombière.'},
  'sources': [VAEN, DNEN],
  'nameNote': '“Claude” comes from the Latin Claudius, the name of an ancient Roman family.'},
 'short': {
  'it': ('San Claudio de la Colombière', 'Gesuita', 'Oggi fai un’opera di misericordia.', 'San Claudio, prega per noi. Amen.', 'Direttore spirituale di santa Margherita Maria.', 'Fiducia nel Cuore di Gesù'),
  'pt': ('São Cláudio de la Colombière', 'Jesuíta', 'Hoje faz uma obra de misericórdia.', 'São Cláudio, roga por nós. Amém.', 'Diretor espiritual de santa Margarida Maria.', 'Confiança no Coração de Jesus'),
  'fr': ('Saint Claude La Colombière', 'Jésuite', 'Aujourd’hui, fais une œuvre de miséricorde.', 'Saint Claude, prie pour nous. Amen.', 'Directeur spirituel de sainte Marguerite-Marie.', 'Confiance au Cœur de Jésus'),
  'de': ('Heiliger Claude de la Colombière', 'Jesuit', 'Tu heute ein Werk der Barmherzigkeit.', 'Heiliger Claude, bitte für uns. Amen.', 'Seelenführer der heiligen Margareta Maria.', 'Vertrauen auf das Herz Jesu'),
  'la': ('Sanctus Claudius de la Colombière', 'Societatis Iesu', 'Hodie opus misericordiae fac.', 'Sancte Claudi, ora pro nobis. Amen.', 'Moderator spiritualis sanctae Margaritae Mariae.', 'Fiducia in Corde Iesu')},
 'bookShort': ('Dilexit nos', 'Franciscus'),
 'names': {'la': 'Claudius', 'es': 'Claudio', 'it': 'Claudio', 'pt': 'Cláudio', 'fr': 'Claude', 'en': 'Claude', 'de': 'Claudius', 'pl': 'Klaudiusz', 'tl': 'Claudio', 'sw': 'Klaudio'},
 'feast': k('15 de febrero', 'February 15', '15 febbraio', '15 de fevereiro', '15 février', '15. Februar', 'XV Kalendas Martias'),
 'places': [
  {'lat': 46.4497, 'lon': 4.1197, 'year': '1682', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Paray-le-Monial', 'Rector, director de Santa Margarita María; allí partió al cielo.'), ('en', 'Paray-le-Monial', 'Rector, director of Saint Margaret Mary; he went to heaven there.'), ('it', 'Paray-le-Monial', 'Santa Margherita Maria.'), ('pt', 'Paray-le-Monial', 'Santa Margarida Maria.'), ('fr', 'Paray-le-Monial', 'Sainte Marguerite-Marie.'), ('de', 'Paray-le-Monial', 'Heilige Margareta Maria.'), ('la', 'Paredum Monialium', 'Sancta Margarita Maria.')]}},
  {'lat': 51.5049, 'lon': -0.1371, 'year': '1678', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Londres', 'Predicador; encarcelado y expulsado.'), ('en', 'London', 'Preacher; imprisoned and expelled.'), ('it', 'Londra', 'Predicatore, imprigionato.'), ('pt', 'Londres', 'Pregador, preso.'), ('fr', 'Londres', 'Prédicateur, emprisonné.'), ('de', 'London', 'Prediger, eingekerkert.'), ('la', 'Londinium', 'Praedicator, in carcerem coniectus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Claudio de la Colombière', 'lead': 'Un himno al Sagrado Corazón, «Cor arca legem continens», el «Ubi caritas» de Duruflé para el Evangelio de las obras de misericordia, y el salmo 19 del día en «Los cielos proclaman», de La Creación de Haydn.'},
                'en': {'title': 'Music for Saint Claude de la Colombière', 'lead': 'A hymn to the Sacred Heart, “Cor arca legem continens,” Duruflé’s “Ubi caritas” for the Gospel of the works of mercy, and the day’s Psalm 19 in “The heavens are telling” from Haydn’s Creation.'}},
 'hymns': [
  {'title': 'Cor arca legem continens', 'lang': 'la', 'sub': k('Himno del Sagrado Corazón', 'Hymn of the Sacred Heart', 'Inno del Sacro Cuore', 'Hino do Sagrado Coração', 'Hymne du Sacré-Cœur', 'Hymnus vom Heiligsten Herzen', 'Hymnus'),
   'note': k('«Corazón, arca que guardas la ley»: el himno de la solemnidad del Sagrado Corazón, la devoción que San Claudio ayudó a difundir.', '“Heart, ark that holds the law”: the hymn of the solemnity of the Sacred Heart, the devotion Saint Claude helped to spread.', '', '', '', '', ''),
   'listen': [listen('Isabella Costelloe', 'voice', 'https://www.youtube.com/watch?v=HBoUSBwAOuY')]},
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Antífona del Jueves Santo', 'Holy Thursday antiphon', 'Antifona del Giovedì Santo', 'Antífona de Quinta-feira Santa', 'Antienne du Jeudi saint', 'Antiphon vom Gründonnerstag', 'Antiphona'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: para el Evangelio de hoy, que nos pide reconocer a Cristo en los más pequeños.', '“Where charity and love are, God is there”: for today’s Gospel, which asks us to recognize Christ in the least.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]},
  {'title': 'The heavens are telling · Haydn', 'lang': 'en', 'sub': k('Salmo 19, de La Creación', 'Psalm 19, from The Creation', 'Salmo 19, dalla Creazione', 'Salmo 19, da Criação', 'Psaume 19, de La Création', 'Psalm 19, aus der Schöpfung', 'Psalmus XVIII'),
   'note': k('El salmo de hoy es el diecinueve, que empieza: «los cielos proclaman la gloria de Dios». Haydn lo convirtió en uno de los coros más alegres de La Creación.', 'Today’s psalm is Psalm 19, which begins: “The heavens are telling the glory of God.” Haydn made it one of the most joyful choruses of The Creation.', '', '', '', '', ''),
   'listen': [listen('Bel Canto Company, Greensboro', 'choir', 'https://www.youtube.com/watch?v=fGTl5jFZNUk')]}],
 'playlistLabel': k('San Claudio de la Colombière: escucha las tres piezas seguidas', 'Saint Claude de la Colombière: play all three pieces', 'San Claudio: ascolta tutti i brani', 'São Cláudio: ouve todas as peças', 'Saint Claude : écoute les trois pièces', 'Heiliger Claude: alle Stücke anhören', 'Sanctus Claudius: omnia audi'),
 'bookDeep': {'links': [DN | {'lang': 'es'}, DNEN | {'lang': 'en'}],
  'es': {'title': 'Dilexit nos', 'paras': [
   'El 24 de octubre de 2024 el papa Francisco publicó Dilexit nos, «nos amó», una encíclica sobre el amor humano y divino del Corazón de Jesucristo.',
   'Empieza hablando de la importancia del corazón: en un mundo que corre y se dispersa, el corazón es el centro de la persona, el lugar donde decidimos y amamos de verdad.',
   'Después recorre los gestos y las palabras de amor de Jesús en el Evangelio, y explica qué significa adorar su Corazón: no un órgano aislado, sino a la persona entera del Hijo de Dios que nos ama.',
   'Un capítulo cuenta la historia de esta devoción, de los Padres de la Iglesia a Santa Margarita María. Allí aparece San Claudio de la Colombière: el Papa dice que, al conocer las experiencias de Margarita María, enseguida salió en su defensa.',
   'Francisco destaca que, para San Claudio, contemplar el Corazón de Jesús no lleva a encerrarse en uno mismo, sino a un abandono confiado en Cristo que llena la vida de paz, de seguridad y de decisión. Cita su oración: «Estoy tan convencido, Dios mío, de que velas sobre todos los que esperan en ti».',
   'La encíclica termina pidiendo un amor que responda al amor: servir a los hermanos, consolar a Cristo en los que sufren y llevar su ternura al mundo, como pide el Evangelio de hoy.',
   'La encíclica está gratis en la página del Vaticano. Los números dedicados a San Claudio, del ciento veinticinco al ciento veintiocho, se leen en diez minutos.']},
  'en': {'title': 'Dilexit nos', 'paras': [
   'On October 24, 2024, Pope Francis published Dilexit nos, “he loved us,” an encyclical on the human and divine love of the Heart of Jesus Christ.',
   'It begins with the importance of the heart: in a world that rushes and scatters, the heart is the center of the person, the place where we truly decide and love.',
   'Then it goes through Jesus’ gestures and words of love in the Gospel, and explains what it means to adore his Heart: not an isolated organ, but the whole person of the Son of God who loves us.',
   'One chapter tells the history of this devotion, from the Fathers of the Church to Saint Margaret Mary. Saint Claude de la Colombière appears there: “When Saint Claude de La Colombière learned of the experiences of Saint Margaret Mary, he immediately undertook her defence.”',
   'Francis stresses that for Saint Claude, contemplating the Heart of Jesus does not lead to self-absorption but to a trusting abandonment in Christ that fills life with peace, security and decision. He quotes his prayer of trust.',
   'The encyclical ends by asking for a love that answers love: serving our brothers and sisters, consoling Christ in those who suffer, and bringing his tenderness to the world, as today’s Gospel asks.',
   'The encyclical is free on the Vatican website. The sections on Saint Claude, 125 to 128, take about ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
