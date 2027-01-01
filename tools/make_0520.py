import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 20 de mayo de 2027: San Bernardino de Siena', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-20'}
VN = {'label': 'Vatican News · Santos del 20 de mayo: San Bernardino de Siena', 'url': 'https://www.vaticannews.va/es/santos/05/20.html'}
VS = {'label': 'Estado de la Ciudad del Vaticano · Santo del día: San Bernardino de Siena', 'url': 'https://www.vaticanstate.va/en/state-and-government/general-informations/saint-of-the-day/1919-may-20-saint-bernardino-of-siena.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 2663-2682: El camino de la oración (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p4s1c2a2_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 2663-2682: The Way of Prayer (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_four/section_one/chapter_two/article_2.html'}

AM = ('Señor Jesús, / hoy nos dices: / el que os dé a beber un vaso de agua / porque sois de Cristo, / no se quedará sin recompensa. / Y también nos dices: / tened sal en vosotros / y vivid en paz unos con otros. // '
      'Y la Palabra nos advierte: / no demores en convertirte al Señor, / no lo dejes de un día para otro. // '
      'Señor Jesús, / San Bernardino llevaba tu nombre escrito en una tabla / y lo mostraba a la gente en las plazas. / Que tu nombre esté hoy en mis labios / y en mi corazón. / Jesús, / en ti confío. / Haz que no haga tropezar a nadie / y que sea sal de paz para los que me rodean. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / dichoso el hombre que ha puesto su confianza en el Señor. // '
      'Hoy recordamos a San Bernardino de Siena, / un fraile franciscano que predicaba en las plazas de Italia / y enseñaba a amar el nombre de Jesús. / Cuidó a los enfermos de la peste / y rechazó tres veces ser obispo. // '
      'Esta noche, / antes de dormir, / repite despacio el nombre de Jesús. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: anyone who gives you a cup of water to drink because you belong to Christ will surely not lose his reward. And you also tell us: keep salt in yourselves and you will have peace with one another. And the Word warns us: delay not your conversion to the Lord, put it not off from day to day. '
         'Lord Jesus, Saint Bernardine carried your name written on a tablet and showed it to people in the squares. May your name be on my lips and in my heart today. Jesus, I trust in you. Let me cause no one to stumble, and be salt of peace for those around me. Amen.')

D = {'date': '2027-05-20', 'slug': 'san-bernardino-de-siena', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Bernardino de Siena, presbítero', 'title': 'El predicador del nombre de Jesús', 'am': AM, 'pm': PM,
  'liturgy': 'San Bernardino de Siena · Eclo 5,1-8; Sal 1; Mc 9,41-50',
  'virtue': 'Celo apostólico',
  'gesture': 'Hoy di con cariño el nombre de Jesús cada vez que empieces algo.',
  'life': ['Bernardino nació el 8 de septiembre de 1380 en Massa Marittima, en la Toscana, en la familia Albizzeschi. Quedó huérfano muy pequeño y lo criaron dos tías en Siena.',
           'En 1400, durante una epidemia de peste en Siena, cuidó a los enfermos y quedó a cargo del gran hospital de Santa María de la Escala. Dos años después entró en la Orden de San Francisco, en la rama de la Observancia, y en 1404 fue ordenado sacerdote.',
           'Recorrió Italia predicando la conversión y la paz, con palabras sencillas que entendía hasta la gente que no sabía leer. Reunía a miles de personas en las plazas, ayudaba a reconciliar familias enfrentadas y difundió la devoción al nombre de Jesús, con el monograma «IHS» rodeado de un sol de doce rayos.',
           'Rechazó tres veces ser obispo, de Siena, de Ferrara y de Urbino. Como vicario general de la Observancia, los conventos pasaron de veinte a doscientos. Partió a la casa del Padre el 20 de mayo de 1444 en L’Aquila, y el papa Nicolás V lo canonizó seis años después.'],
  'facts': ['Cuidó a los enfermos de la peste en Siena en 1400.', 'Difundió el monograma «IHS» del nombre de Jesús.', 'Rechazó tres veces ser obispo.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: El camino de la oración', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'La invocación del santo Nombre de Jesús es el camino más sencillo de la oración continua.', 'cite': 'Catecismo de la Iglesia Católica, 2668', 'note': 'Lo que el Catecismo enseña sobre rezar en el nombre de Jesús, la devoción que San Bernardino predicó por toda Italia.'},
  'sources': [EV, VN, VS, CC],
  'nameNote': 'Bernardino es diminutivo de Bernardo, del germánico «bern» y «hard»: fuerte como un oso.'},
 'en': {'name': 'Saint Bernardine of Siena, Priest', 'title': 'The preacher of the name of Jesus', 'prayer': PR_EN,
  'liturgy': 'Saint Bernardine of Siena · Sir 5:1-8; Ps 1; Mk 9:41-50',
  'virtue': 'Apostolic zeal',
  'gesture': 'Today say the name of Jesus lovingly each time you begin something.',
  'life': ['Bernardine was born on September 8, 1380, in Massa Marittima, in Tuscany, into the Albizzeschi family. He was orphaned very young and raised by two aunts in Siena.',
           'In 1400, during a plague epidemic in Siena, he cared for the sick and was put in charge of the great hospital of Santa Maria della Scala. Two years later he entered the Order of Saint Francis, in its Observant branch, and in 1404 he was ordained a priest.',
           'He traveled across Italy preaching conversion and peace, in simple words that even people who could not read understood. He gathered thousands in the squares, helped reconcile feuding families and spread devotion to the name of Jesus, with the monogram “IHS” surrounded by a sun of twelve rays.',
           'He refused three times to become a bishop, of Siena, Ferrara and Urbino. As vicar general of the Observants, the friaries grew from twenty to two hundred. He went home to the Father on May 20, 1444, in L’Aquila, and Pope Nicholas V canonized him six years later.'],
  'facts': ['He cared for plague victims in Siena in 1400.', 'He spread the “IHS” monogram of the name of Jesus.', 'He refused three times to become a bishop.'],
  'book': {'title': 'Catechism of the Catholic Church: The Way of Prayer', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'What the Catechism teaches about praying in the name of Jesus, the devotion Saint Bernardine preached all over Italy.'},
  'sources': [VS, CCEN],
  'nameNote': 'Bernardine is a diminutive of Bernard, from the Germanic “bern” and “hard”: strong as a bear.'},
 'short': {
  'it': ('San Bernardino da Siena, presbitero', 'Il predicatore del nome di Gesù', 'Oggi pronuncia con amore il nome di Gesù.', 'Gesù, il tuo nome sia nel mio cuore. Amen.', 'Diffuse il monogramma IHS.', 'Zelo apostolico'),
  'pt': ('São Bernardino de Sena, presbítero', 'O pregador do nome de Jesus', 'Hoje diz com carinho o nome de Jesus.', 'Jesus, que o teu nome esteja no meu coração. Amém.', 'Difundiu o monograma IHS.', 'Zelo apostólico'),
  'fr': ('Saint Bernardin de Sienne, prêtre', 'Le prédicateur du nom de Jésus', 'Aujourd’hui, dis avec amour le nom de Jésus.', 'Jésus, que ton nom soit dans mon cœur. Amen.', 'Il répandit le monogramme IHS.', 'Zèle apostolique'),
  'de': ('Heiliger Bernhardin von Siena, Priester', 'Der Prediger des Namens Jesu', 'Sprich heute liebevoll den Namen Jesu.', 'Jesus, dein Name sei in meinem Herzen. Amen.', 'Er verbreitete das Monogramm IHS.', 'Apostolischer Eifer'),
  'la': ('Sanctus Bernardinus Senensis, presbyter', 'Praedicator nominis Iesu', 'Hodie nomen Iesu cum amore dic.', 'Iesu, nomen tuum sit in corde meo. Amen.', 'Monogramma IHS divulgavit.', 'Zelus apostolicus')},
 'bookShort': ('Catechismus: via orationis', 'Catechismus Catholicae Ecclesiae'),
 'names': {'la': 'Bernardinus', 'es': 'Bernardino', 'it': 'Bernardino', 'pt': 'Bernardino', 'fr': 'Bernardin', 'en': 'Bernardine', 'de': 'Bernhardin', 'pl': 'Bernardyn', 'tl': 'Bernardino', 'sw': 'Bernardino'},
 'feast': k('20 de mayo', 'May 20', '20 maggio', '20 de maio', '20 mai', '20. Mai', 'XIII Kalendas Iunias'),
 'places': [
  {'lat': 43.3188, 'lon': 11.3308, 'year': '1400', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Siena, hospital de Santa María de la Escala', 'Cuidó a los enfermos de la peste.'), ('en', 'Siena, hospital of Santa Maria della Scala', 'He cared for plague victims.'), ('it', 'Siena, Santa Maria della Scala', 'Curò gli appestati.'), ('pt', 'Siena, Santa Maria della Scala', 'Cuidou dos doentes.'), ('fr', 'Sienne, Santa Maria della Scala', 'Il soigna les malades.'), ('de', 'Siena, Santa Maria della Scala', 'Pflege der Kranken.'), ('la', 'Sena, Sancta Maria de Scala', 'Aegrotos curavit.')]}},
  {'lat': 42.3498, 'lon': 13.4010, 'year': '1444', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'L’Aquila', 'Donde partió y reposa.'), ('en', 'L’Aquila', 'Where he went home to God and rests.'), ('it', 'L’Aquila', 'Vi riposa.'), ('pt', 'L’Aquila', 'Ali repousa.'), ('fr', 'L’Aquila', 'Il y repose.'), ('de', 'L’Aquila', 'Hier ruht er.'), ('la', 'Aquila', 'Ibi requiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Bernardino', 'lead': 'Dos laudas franciscanas italianas, como las que cantaba el pueblo cuando él predicaba: «Laudar vollio per amore» y «Altissima luce», y «O bone Jesu», de Carver, una oración al nombre de Jesús.'},
                'en': {'title': 'Music for Saint Bernardine', 'lead': 'Two Italian Franciscan laude, like those the people sang when he preached: “Laudar vollio per amore” and “Altissima luce,” and Carver’s “O bone Jesu,” a prayer to the name of Jesus.'}},
 'hymns': [
  {'title': 'Laudar vollio per amore', 'lang': 'it', 'sub': k('Lauda franciscana', 'Franciscan lauda', 'Lauda francescana', 'Lauda franciscana', 'Laude franciscaine', 'Franziskanische Lauda', 'Lauda'),
   'note': k('«Quiero alabar por amor»: el canto popular de los franciscanos en las plazas de Italia.', '“I want to praise out of love”: the popular song of the Franciscans in the squares of Italy.', '', '', '', '', ''),
   'listen': [listen('Eric Boulanger', 'voice', 'https://www.youtube.com/watch?v=KvVknIxmvZk')]},
  {'title': 'Altissima luce col grande splendore', 'lang': 'it', 'sub': k('Lauda del Laudario de Cortona', 'Lauda from the Cortona Laudario', 'Lauda del Laudario di Cortona', 'Lauda do Laudário de Cortona', 'Laude du Laudario de Cortone', 'Lauda aus dem Laudario von Cortona', 'Lauda'),
   'note': k('«Altísima luz con gran esplendor»: como el sol que rodeaba el nombre de Jesús en la tabla de San Bernardino.', '“Highest light with great splendor”: like the sun that surrounded the name of Jesus on Saint Bernardine’s tablet.', '', '', '', '', ''),
   'listen': [listen('Lorenzo D’Erasmo', 'voice', 'https://www.youtube.com/watch?v=l3gOcOAne8c')]},
  {'title': 'O bone Jesu · Carver', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Oh buen Jesús»: una súplica que repite con amor su nombre.', '“O good Jesus”: a plea that lovingly repeats his name.', '', '', '', '', ''),
   'listen': [listen('Symphony DSCH', 'polyphony', 'https://www.youtube.com/watch?v=vvIq0rlVpfc')]}],
 'playlistLabel': k('San Bernardino: escucha las tres piezas seguidas', 'Saint Bernardine: play all three pieces', 'San Bernardino: ascolta tutti i brani', 'São Bernardino: ouve todas as peças', 'Saint Bernardin : écoute les trois pièces', 'Hl. Bernhardin: alle Stücke anhören', 'S. Bernardinus: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: El camino de la oración', 'paras': [
   'Los números 2663 a 2682 del Catecismo explican cómo reza la Iglesia: al Padre, a Jesús, al Espíritu Santo y en comunión con la Virgen María.',
   'Empieza diciendo que la tradición viva de la oración se transmite en la Iglesia, y que los pastores y catequistas tienen la tarea de enseñar a rezar.',
   'Explica que rezamos al Padre en el nombre de Jesús, porque él es el camino de toda oración cristiana.',
   'El número 2666 dice que el nombre que todo lo contiene es el que el Hijo de Dios recibió al encarnarse: Jesús. Pronunciarlo con fe es ya una oración.',
   'El número 2668 enseña que invocar el santo nombre de Jesús es el camino más sencillo de la oración continua, y que se puede repetir en medio del trabajo de cada día.',
   'Después habla de la oración al Espíritu Santo, «Ven, Espíritu Santo», y del avemaría, que comenta frase por frase.',
   'Son pocas páginas, gratis en la página del Vaticano, y se leen en veinte minutos.']},
  'en': {'title': 'Catechism of the Catholic Church: The Way of Prayer', 'paras': [
   'Numbers 2663 to 2682 of the Catechism explain how the Church prays: to the Father, to Jesus, to the Holy Spirit and in communion with the Virgin Mary.',
   'It begins by saying that the living tradition of prayer is handed on in the Church, and that pastors and catechists have the task of teaching people to pray.',
   'It explains that we pray to the Father in the name of Jesus, because he is the way of all Christian prayer.',
   'Number 2666 says that the name that contains everything is the one the Son of God received in his incarnation: Jesus. To say it with faith is already a prayer.',
   'Number 2668 teaches that invoking the holy name of Jesus is the simplest way of praying always, and that it can be repeated amid the work of each day.',
   'Then it speaks of prayer to the Holy Spirit, “Come, Holy Spirit,” and of the Hail Mary, which it comments phrase by phrase.',
   'They are a few pages, free on the Vatican website, and take twenty minutes to read.']}}}

if __name__ == '__main__':
    build(D)
