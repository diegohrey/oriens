import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 30 de abril de 2027: viernes de la V semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-30'}
VN = {'label': 'Vatican News · Santos del 30 de abril: San Pío V, papa', 'url': 'https://www.vaticannews.va/es/santos/04/30.html'}
SC = {'label': 'Concilio Vaticano II · Sacrosanctum Concilium, constitución sobre la sagrada liturgia, 1963 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19631204_sacrosanctum-concilium_sp.html'}
SCEN = {'label': 'Second Vatican Council · Sacrosanctum Concilium, Constitution on the Sacred Liturgy, 1963 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19631204_sacrosanctum-concilium_en.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / este es mi mandamiento: / que os améis unos a otros como yo os he amado. / Nadie tiene amor más grande / que el que da la vida por sus amigos. / Vosotros sois mis amigos / si hacéis lo que yo os mando. // '
      'Ya no os llamo siervos, / porque el siervo no sabe lo que hace su señor. / A vosotros os llamo amigos, / porque os he dado a conocer todo lo que he oído a mi Padre. / No sois vosotros los que me habéis elegido, / soy yo quien os he elegido / y os he destinado para que vayáis y deis fruto. // '
      'Señor, / gracias por llamarme amigo. / Que hoy ame como tú me amas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / te daré gracias ante los pueblos, Señor. // '
      'Hoy recordamos al papa San Pío V, / un fraile dominico que, siendo papa, / siguió viviendo con sencillez, / cuidó la liturgia y la fe de la Iglesia, / y pidió a todos rezar el rosario. // '
      'Esta noche, / antes de dormir, / reza con calma un misterio del rosario / por la paz del mundo y de tu casa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: this is my commandment, that you love one another as I have loved you. No one has greater love than this, to lay down one’s life for one’s friends. You are my friends if you do what I command you. I no longer call you slaves, because a slave does not know what his master is doing. '
         'I have called you friends, because I have told you everything I have heard from my Father. It was not you who chose me, but I who chose you and appointed you to go and bear fruit. Lord, thank you for calling me friend. May I love today as you love me. Amen.')

D = {'date': '2027-04-30', 'slug': 'san-pio-v', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Pío V, papa', 'title': 'El papa que cuidó la liturgia y el rosario', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la V semana de Pascua · Hch 15,22-31; Sal 56; Jn 15,12-17',
  'virtue': 'Austeridad',
  'gesture': 'Hoy reza un misterio del rosario por la paz.',
  'life': ['Antonio Ghislieri nació en Bosco, en el norte de Italia, en 1504, en una familia humilde. A los catorce años entró en los dominicos y tomó el nombre de Miguel. Fue profesor de teología, obispo y cardenal.',
           'En 1566 fue elegido papa y tomó el nombre de Pío V. Siguió viviendo con la sencillez de un fraile, rezaba mucho y cuidaba a los pobres y a los enfermos de Roma.',
           'Su gran tarea fue poner en práctica el Concilio de Trento: publicó el Catecismo Romano, el Breviario y el Misal Romano de 1570, que la Iglesia usó durante cuatro siglos. También declaró doctor de la Iglesia a Santo Tomás de Aquino.',
           'En 1571, en un tiempo de guerra en el Mediterráneo, pidió a los cristianos rezar el rosario, y después de la batalla de Lepanto instituyó la fiesta que hoy celebramos como Nuestra Señora del Rosario. Partió a la casa del Padre en Roma en 1572.'],
  'facts': ['San Pío V fue un fraile dominico, elegido papa en 1566.', 'Publicó el Catecismo Romano y el Misal Romano de 1570.', 'Instituyó la fiesta que hoy es Nuestra Señora del Rosario.'],
  'book': {'title': 'Sacrosanctum Concilium', 'author': 'Concilio Vaticano II, 1963', 'quote': 'La liturgia es la cumbre a la cual tiende la actividad de la Iglesia y al mismo tiempo la fuente de donde mana toda su fuerza.', 'cite': 'Sacrosanctum Concilium, 10', 'note': 'La constitución del Concilio sobre la liturgia, para el día del papa que dio a la Iglesia el Misal que se usó durante cuatro siglos.'},
  'sources': [EV, VN, SC],
  'nameNote': 'Pío viene del latín «pius»: piadoso, el que ama a Dios y a los suyos.'},
 'en': {'name': 'Saint Pius V, Pope', 'title': 'The pope who cared for the liturgy and the rosary', 'prayer': PR_EN,
  'liturgy': 'Friday of the Fifth Week of Easter · Acts 15:22-31; Ps 57; Jn 15:12-17',
  'virtue': 'Austerity',
  'gesture': 'Today pray one mystery of the rosary for peace.',
  'life': ['Antonio Ghislieri was born at Bosco, in northern Italy, in 1504, into a humble family. At fourteen he entered the Dominicans and took the name Michael. He was a professor of theology, a bishop and a cardinal.',
           'In 1566 he was elected pope and took the name Pius V. He went on living with the simplicity of a friar, prayed much and cared for the poor and the sick of Rome.',
           'His great task was putting the Council of Trent into practice: he published the Roman Catechism, the Breviary and the Roman Missal of 1570, which the Church used for four centuries. He also declared Saint Thomas Aquinas a doctor of the Church.',
           'In 1571, in a time of war in the Mediterranean, he asked Christians to pray the rosary, and after the battle of Lepanto he instituted the feast we celebrate today as Our Lady of the Rosary. He went home to the Father in Rome in 1572.'],
  'facts': ['Saint Pius V was a Dominican friar, elected pope in 1566.', 'He published the Roman Catechism and the Roman Missal of 1570.', 'He instituted the feast that is today Our Lady of the Rosary.'],
  'book': {'title': 'Sacrosanctum Concilium', 'author': 'Second Vatican Council, 1963', 'quote': '', 'cite': '', 'note': 'The Council’s constitution on the liturgy, for the day of the pope who gave the Church the Missal it used for four centuries.'},
  'sources': [SCEN],
  'nameNote': 'Pius comes from the Latin “pius”: devout, one who loves God and his own.'},
 'short': {
  'it': ('San Pio V, papa', 'Il papa della liturgia e del rosario', 'Oggi prega un mistero del rosario per la pace.', 'Signore, grazie di chiamarmi amico. Amen.', 'Pubblicò il Messale romano del 1570.', 'Austerità'),
  'pt': ('São Pio V, papa', 'O papa da liturgia e do terço', 'Hoje reza um mistério do terço pela paz.', 'Senhor, obrigado por me chamares amigo. Amém.', 'Publicou o Missal romano de 1570.', 'Austeridade'),
  'fr': ('Saint Pie V, pape', 'Le pape de la liturgie et du rosaire', 'Aujourd’hui, prie une dizaine du chapelet pour la paix.', 'Seigneur, merci de m’appeler ami. Amen.', 'Il publia le Missel romain de 1570.', 'Austérité'),
  'de': ('Heiliger Pius V., Papst', 'Der Papst der Liturgie und des Rosenkranzes', 'Bete heute ein Gesätz des Rosenkranzes für den Frieden.', 'Herr, danke, dass du mich Freund nennst. Amen.', 'Er gab das Römische Messbuch von 1570 heraus.', 'Einfachheit'),
  'la': ('Sanctus Pius V, papa', 'Papa liturgiae et rosarii', 'Hodie pro pace rosarium ora.', 'Domine, gratias quod me amicum vocas. Amen.', 'Missale Romanum edidit.', 'Austeritas')},
 'bookShort': ('Sacrosanctum Concilium', 'Concilium Vaticanum II'),
 'names': {'la': 'Pius', 'es': 'Pío', 'it': 'Pio', 'pt': 'Pio', 'fr': 'Pie', 'en': 'Pius', 'de': 'Pius', 'pl': 'Pius', 'tl': 'Pio', 'sw': 'Pio'},
 'feast': k('30 de abril', 'April 30', '30 aprile', '30 de abril', '30 avril', '30. April', 'Pridie Kalendas Maias'),
 'places': [
  {'lat': 44.7662, 'lon': 8.7004, 'year': '1504', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Bosco Marengo', 'Su pueblo natal.'), ('en', 'Bosco Marengo', 'His birthplace.'), ('it', 'Bosco Marengo', 'Paese natale.'), ('pt', 'Bosco Marengo', 'Terra natal.'), ('fr', 'Bosco Marengo', 'Village natal.'), ('de', 'Bosco Marengo', 'Geburtsort.'), ('la', 'Boscum', 'Patria.')]}},
  {'lat': 41.8976, 'lon': 12.4984, 'year': '1572', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Santa María la Mayor', 'Donde descansa su cuerpo.'), ('en', 'Rome, Saint Mary Major', 'Where his body rests.'), ('it', 'Roma, Santa Maria Maggiore', 'Vi riposa.'), ('pt', 'Roma, Santa Maria Maior', 'Ali repousa.'), ('fr', 'Rome, Sainte-Marie-Majeure', 'Il y repose.'), ('de', 'Rom, Santa Maria Maggiore', 'Hier ruht er.'), ('la', 'Roma, S. Maria Maior', 'Hic quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Pío V', 'lead': '«Greater love hath no man», «nadie tiene amor más grande», de John Ireland, sobre el Evangelio de hoy; la «Salve Regina» con la melodía de los dominicos, la orden de San Pío V, y el «Ave Maria» de Tomás Luis de Victoria, por el papa del rosario.'},
                'en': {'title': 'Music for Saint Pius V', 'lead': 'John Ireland’s “Greater love hath no man,” on today’s Gospel; the “Salve Regina” in the Dominican chant, the order of Saint Pius V; and Tomás Luis de Victoria’s “Ave Maria,” for the pope of the rosary.'}},
 'hymns': [
  {'title': 'Greater love hath no man · Ireland', 'lang': 'en', 'sub': k('Motete sobre Juan 15', 'Motet on John 15', 'Mottetto su Giovanni 15', 'Moteto sobre João 15', 'Motet sur Jean 15', 'Motette über Johannes 15', 'Motettum'),
   'note': k('«Nadie tiene amor más grande que el que da la vida por sus amigos»: el Evangelio de hoy.', '“Greater love hath no man than this, that a man lay down his life for his friends”: today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Guildford, Barry Rose', 'choir', 'https://www.youtube.com/watch?v=hFbwNLkCsb8')]},
  {'title': 'Salve Regina, canto dominicano', 'lang': 'la', 'sub': k('Antífona mariana de los dominicos', 'Dominican Marian antiphon', 'Antifona mariana domenicana', 'Antífona mariana dominicana', 'Antienne mariale dominicaine', 'Dominikanische Marienantiphon', 'Antiphona Mariana'),
   'note': k('Los dominicos la cantan cada noche en procesión: la canción de la orden de San Pío V.', 'The Dominicans sing it every night in procession: the song of Saint Pius V’s order.', '', '', '', '', ''),
   'listen': [listen('DominicanaVideo', 'chant', 'https://www.youtube.com/watch?v=PwM3C0_WpTw')]},
  {'title': 'Ave Maria · Tomás Luis de Victoria', 'lang': 'la', 'sub': k('Motete mariano', 'Marian motet', 'Mottetto mariano', 'Moteto mariano', 'Motet marial', 'Marienmotette', 'Motettum'),
   'note': k('El avemaría, la oración del rosario, en la polifonía española de aquel mismo siglo.', 'The Hail Mary, the prayer of the rosary, in Spanish polyphony of that same century.', '', '', '', '', ''),
   'listen': [listen('Coro de niños Dagilėlis', 'choir', 'https://www.youtube.com/watch?v=GpSksEZ6Exs')]}],
 'playlistLabel': k('San Pío V: escucha las tres piezas seguidas', 'Saint Pius V: play all three pieces', 'San Pio V: ascolta tutti i brani', 'São Pio V: ouve todas as peças', 'Saint Pie V : écoute les trois pièces', 'Hl. Pius V.: alle Stücke anhören', 'S. Pius V: omnia audi'),
 'bookDeep': {'links': [SC | {'lang': 'es'}, SCEN | {'lang': 'en'}],
  'es': {'title': 'Sacrosanctum Concilium', 'paras': [
   'Sacrosanctum Concilium fue el primer documento aprobado por el Concilio Vaticano II, el 4 de diciembre de 1963, exactamente cuatrocientos años después de la clausura del Concilio de Trento.',
   'Explica que la liturgia es la obra de Cristo sacerdote y de su Iglesia. En ella Cristo está presente: en la misa, en los sacramentos, en su Palabra y cuando la Iglesia ora y canta.',
   'El número 10 tiene una frase muy conocida: la liturgia es la cumbre a la cual tiende la actividad de la Iglesia y al mismo tiempo la fuente de donde mana toda su fuerza.',
   'El Concilio pide que los fieles participen en la liturgia de manera plena, consciente y activa, porque es la fuente primera e indispensable del espíritu cristiano.',
   'Los capítulos siguientes hablan de la Eucaristía, de los demás sacramentos, del oficio divino, del año litúrgico, de la música sagrada y del arte sagrado.',
   'San Pío V, cuatro siglos antes, también había querido cuidar la liturgia de la Iglesia después de un concilio. En los dos casos, la meta es la misma: que el pueblo de Dios rece con dignidad y con fe.',
   'El texto está gratis en la página del Vaticano. El primer capítulo se lee en media hora.']},
  'en': {'title': 'Sacrosanctum Concilium', 'paras': [
   'Sacrosanctum Concilium was the first document approved by the Second Vatican Council, on December 4, 1963, exactly four hundred years after the close of the Council of Trent.',
   'It explains that the liturgy is the work of Christ the priest and of his Church. In it Christ is present: in the Mass, in the sacraments, in his Word and when the Church prays and sings.',
   'Number 10 has a well-known sentence: the liturgy is the summit toward which the activity of the Church is directed and at the same time the font from which all her power flows.',
   'The Council asks that the faithful take part in the liturgy fully, consciously and actively, because it is the primary and indispensable source of the Christian spirit.',
   'The following chapters speak of the Eucharist, the other sacraments, the divine office, the liturgical year, sacred music and sacred art.',
   'Saint Pius V, four centuries earlier, had also wanted to care for the Church’s liturgy after a council. In both cases the goal is the same: that the people of God pray with dignity and faith.',
   'The text is free on the Vatican website. The first chapter takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
