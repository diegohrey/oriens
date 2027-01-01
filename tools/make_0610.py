import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 10 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-10'}
VN = {'label': 'Vatican News · Santos del 10 de junio: San Landerico, obispo de París', 'url': 'https://www.vaticannews.va/es/santos/06/10.html'}
FR = {'label': 'Papa Francisco · Mensaje para la I Jornada Mundial de los Pobres, 2017: «No amemos de palabra sino con obras» (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/messages/poveri/documents/papa-francesco_20170613_messaggio-i-giornatamondiale-poveri-2017.html'}
FREN = {'label': 'Pope Francis · Message for the First World Day of the Poor, 2017: “Let us love, not with words but with deeds” (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/messages/poveri/documents/papa-francesco_20170613_messaggio-i-giornatamondiale-poveri-2017.html'}

AM = ('Señor Jesús, / hoy nos dices: / si vuestra justicia no es mayor que la de los escribas y fariseos, / no entraréis en el reino de los cielos. / Yo os digo: / todo el que se deja llevar por la ira contra su hermano / será llevado a juicio. / Por tanto, si cuando vas a presentar tu ofrenda ante el altar / te acuerdas de que tu hermano tiene algo contra ti, / deja allí tu ofrenda, / ve primero a reconciliarte con tu hermano, / y después vuelve a presentar tu ofrenda. // '
      'Señor, / dame un corazón que perdona / y que busca la paz con todos, / también con los que me han ofendido, / y que no deja para mañana la reconciliación. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / la misericordia y la fidelidad se encuentran, / la justicia y la paz se besan. // '
      'Hoy recordamos a San Landerico, / un obispo de París de hace casi mil cuatrocientos años. / En tiempo de hambre, / según la tradición, / vendió hasta los objetos de la iglesia / para dar de comer a los pobres, / y junto a la catedral abrió una casa / para cuidar a los enfermos sin hogar. // '
      'Esta noche, / antes de dormir, / reza por los que no tienen techo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: unless your righteousness surpasses that of the scribes and Pharisees, you will not enter into the kingdom of heaven. I say to you: whoever is angry with his brother will be liable to judgment. Therefore, if you bring your gift to the altar and there recall that your brother has anything against you, leave your gift there at the altar, go first and be reconciled with your brother, and then come and offer your gift. '
         'Lord, give me a heart that forgives and seeks peace with everyone, even with those who have offended me, and that does not leave reconciliation for tomorrow. Amen.')

D = {'date': '2027-06-10', 'slug': 'san-landerico', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Landerico, obispo de París', 'title': 'El obispo que dio de comer a los pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la X semana del tiempo ordinario · 2 Cor 3,15–4,1.3-6; Sal 84; Mt 5,20-26',
  'virtue': 'Misericordia',
  'gesture': 'Hoy da el primer paso para hacer las paces con alguien.',
  'life': ['Landerico fue obispo de París a mediados del siglo VII, en tiempos de los reyes francos de Neustria. Fue el vigésimo octavo obispo de la ciudad, y se le recuerda sobre todo por su amor a los pobres.',
           'Según la tradición, durante una gran hambre vendió incluso los vasos sagrados y los objetos valiosos de la iglesia para comprar comida y repartirla entre los que no tenían qué comer.',
           'Cuentan también que hizo construir junto a la catedral una casa para recibir y cuidar a los pobres y a los enfermos. Muchos ven en ella el origen del Hôtel-Dieu de París, el hospital que sigue hoy al lado de Notre-Dame.',
           'Participó en la vida de la Iglesia de su tiempo y apoyó a los monasterios de la región. Partió a la casa del Padre hacia el año 657, y fue sepultado en París.'],
  'facts': ['Fue obispo de París en el siglo VII.', 'Según la tradición, vendió objetos de la iglesia para alimentar a los pobres.', 'Cuentan que fundó la casa que dio origen al Hôtel-Dieu de París.'],
  'book': {'title': 'No amemos de palabra sino con obras', 'author': 'Papa Francisco, 2017', 'quote': 'Los pobres no son un problema, sino un recurso al cual acudir para acoger y vivir la esencia del Evangelio.', 'cite': 'Mensaje para la I Jornada Mundial de los Pobres, 2017', 'note': 'El mensaje con el que el papa Francisco creó la Jornada Mundial de los Pobres.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Landerico viene del germánico: «poderoso en su tierra».'},
 'en': {'name': 'Saint Landry, Bishop of Paris', 'title': 'The bishop who fed the poor', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Tenth Week in Ordinary Time · 2 Cor 3:15–4:1, 3-6; Ps 85; Mt 5:20-26',
  'virtue': 'Mercy',
  'gesture': 'Today take the first step to make peace with someone.',
  'life': ['Landry was bishop of Paris in the middle of the seventh century, in the time of the Frankish kings of Neustria. He was the twenty-eighth bishop of the city, and he is remembered above all for his love of the poor.',
           'According to tradition, during a great famine he sold even the sacred vessels and valuable objects of the church to buy food and share it among those who had nothing to eat.',
           'It is also told that he had a house built beside the cathedral to receive and care for the poor and the sick. Many see in it the origin of the Hôtel-Dieu of Paris, the hospital that still stands today beside Notre-Dame.',
           'He took part in the life of the Church of his time and supported the monasteries of the region. He went home to the Father around 657, and was buried in Paris.'],
  'facts': ['He was bishop of Paris in the seventh century.', 'According to tradition, he sold church objects to feed the poor.', 'It is told that he founded the house that became the Hôtel-Dieu of Paris.'],
  'book': {'title': 'Let us love, not with words but with deeds', 'author': 'Pope Francis, 2017', 'quote': '', 'cite': '', 'note': 'The message with which Pope Francis created the World Day of the Poor.'},
  'sources': [FREN],
  'nameNote': 'Landry comes from Germanic roots: “powerful in his land.”'},
 'short': {
  'it': ('San Landerico, vescovo di Parigi', 'Il vescovo che sfamò i poveri', 'Oggi fa’ il primo passo per fare pace con qualcuno.', 'Signore, dammi un cuore che perdona. Amen.', 'Vescovo di Parigi.', 'Misericordia'),
  'pt': ('São Landerico, bispo de Paris', 'O bispo que alimentou os pobres', 'Hoje dá o primeiro passo para fazer as pazes com alguém.', 'Senhor, dá-me um coração que perdoa. Amém.', 'Bispo de Paris.', 'Misericórdia'),
  'fr': ('Saint Landry, évêque de Paris', 'L’évêque qui nourrit les pauvres', 'Aujourd’hui, fais le premier pas pour te réconcilier avec quelqu’un.', 'Seigneur, donne-moi un cœur qui pardonne. Amen.', 'Évêque de Paris.', 'Miséricorde'),
  'de': ('Heiliger Landerich, Bischof von Paris', 'Der Bischof, der die Armen speiste', 'Mach heute den ersten Schritt zur Versöhnung.', 'Herr, schenke mir ein Herz, das vergibt. Amen.', 'Bischof von Paris.', 'Barmherzigkeit'),
  'la': ('Sanctus Landericus, episcopus Parisiensis', 'Episcopus pauperum', 'Hodie primus ad reconciliationem accede.', 'Domine, da mihi cor quod ignoscit. Amen.', 'Episcopus Parisiensis.', 'Misericordia')},
 'bookShort': ('Non amemus verbo sed opere', 'Franciscus'),
 'names': {'la': 'Landericus', 'es': 'Landerico', 'it': 'Landerico', 'pt': 'Landerico', 'fr': 'Landry', 'en': 'Landry', 'de': 'Landerich', 'pl': 'Landeryk', 'tl': 'Landerico', 'sw': 'Landeriko'},
 'feast': k('10 de junio', 'June 10', '10 giugno', '10 de junho', '10 juin', '10. Juni', 'IV Idus Iunias'),
 'places': [
  {'lat': 48.8545, 'lon': 2.3488, 'year': '651', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'París, junto a Notre-Dame', 'La casa para los pobres y enfermos, origen del Hôtel-Dieu.'), ('en', 'Paris, beside Notre-Dame', 'The house for the poor and sick, origin of the Hôtel-Dieu.'), ('it', 'Parigi, accanto a Notre-Dame', 'L’Hôtel-Dieu.'), ('pt', 'Paris, junto a Notre-Dame', 'O Hôtel-Dieu.'), ('fr', 'Paris, près de Notre-Dame', 'L’Hôtel-Dieu.'), ('de', 'Paris, bei Notre-Dame', 'Das Hôtel-Dieu.'), ('la', 'Lutetia Parisiorum', 'Domus Dei.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Landerico', 'lead': '«Ubi caritas», «donde hay caridad y amor, allí está Dios»; «Caritas abundat», de Santa Hildegarda, «la caridad abunda en todo», y el «Panis angelicus» de César Franck, que canta al pan del cielo dado al pobre y al humilde.'},
                'en': {'title': 'Music for Saint Landry', 'lead': '“Ubi caritas,” “where charity and love are, God is there”; Saint Hildegard’s “Caritas abundat,” “charity abounds in all things”; and César Franck’s “Panis angelicus,” which sings of the bread of heaven given to the poor and humble.'}},
 'hymns': [
  {'title': 'Ubi caritas', 'lang': 'la', 'sub': k('Canto gregoriano', 'Gregorian chant', 'Canto gregoriano', 'Canto gregoriano', 'Chant grégorien', 'Gregorianischer Choral', 'Cantus Gregorianus'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: que cesen las peleas y las discordias.', '“Where charity and love are, God is there”: let quarrels and strife cease.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=Gf71iuLYfXw')]},
  {'title': 'Caritas abundat · Hildegarda', 'lang': 'la', 'sub': k('Antífona', 'Antiphon', 'Antifona', 'Antífona', 'Antienne', 'Antiphon', 'Antiphona'),
   'note': k('«La caridad abunda en todo»: Santa Hildegarda de Bingen canta el amor que todo lo llena.', '“Charity abounds in all things”: Saint Hildegard of Bingen sings of the love that fills all.', '', '', '', '', ''),
   'listen': [listen('Maris Stella', 'chant', 'https://www.youtube.com/watch?v=J8y58FD4wWY')]},
  {'title': 'Panis angelicus · Franck', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('«El pan de los ángeles se hace pan de los hombres», para el pobre, el siervo y el humilde.', '“The bread of angels becomes the bread of men,” for the poor, the servant and the humble.', '', '', '', '', ''),
   'listen': [listen('Luciano Pavarotti', 'voice', 'https://www.youtube.com/watch?v=Ss_4E90f-iM')]}],
 'playlistLabel': k('San Landerico: escucha las tres piezas seguidas', 'Saint Landry: play all three pieces', 'San Landerico: ascolta tutti i brani', 'São Landerico: ouve todas as peças', 'Saint Landry : écoute les trois pièces', 'Hl. Landerich: alle Stücke anhören', 'S. Landericus: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'No amemos de palabra sino con obras', 'paras': [
   'El 13 de junio de 2017, fiesta de San Antonio de Padua, el papa Francisco publicó el mensaje para la primera Jornada Mundial de los Pobres, que desde entonces se celebra cada año en noviembre.',
   'El título viene de la primera carta de San Juan: hijos míos, no amemos de palabra y de boca, sino de verdad y con obras.',
   'Recuerda que Dios nos amó primero, y que las primeras comunidades cristianas pusieron a los pobres en el centro: compartían sus bienes y elegían diáconos para servirlos.',
   'Presenta a muchos santos que sirvieron a los pobres, y sobre todo a San Francisco de Asís, que pasó de mirar de lejos a los leprosos a abrazarlos.',
   'Distingue la pobreza que Jesús bendice, la del corazón humilde, de la pobreza que es fruto de la injusticia, y enumera sus muchos rostros hoy. Dice que los pobres no son un problema, sino un recurso para vivir el Evangelio.',
   'Termina invitando a cada comunidad a encontrarse con los pobres, a compartir con ellos la mesa y la oración, y recuerda que el Padrenuestro es la oración de los pobres.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Let us love, not with words but with deeds', 'paras': [
   'On June 13, 2017, the feast of Saint Anthony of Padua, Pope Francis published the message for the first World Day of the Poor, which has been celebrated every year in November since then.',
   'The title comes from the first letter of Saint John: little children, let us love, not in word or speech, but in truth and action.',
   'He recalls that God loved us first, and that the first Christian communities put the poor at the center: they shared their goods and chose deacons to serve them.',
   'He presents many saints who served the poor, and above all Saint Francis of Assisi, who went from looking at lepers from afar to embracing them.',
   'He distinguishes the poverty Jesus blesses, that of the humble heart, from the poverty that is the fruit of injustice, and lists its many faces today. He says the poor are not a problem but a resource for living the Gospel.',
   'He ends by inviting every community to meet the poor, to share with them the table and prayer, and recalls that the Our Father is the prayer of the poor.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
