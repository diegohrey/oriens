import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

US = {'label': 'USCCB · Lecturas del 28 de mayo de 2027', 'url': 'https://bible.usccb.org/es/bible/lecturas/052827.cfm'}
VN = {'label': 'Vatican News · Santos del 28 de mayo: San Germán, obispo de París', 'url': 'https://www.vaticannews.va/es/santos/05/28.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 2401-2463: El séptimo mandamiento y el amor a los pobres (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s2c2a7_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 2401-2463: The Seventh Commandment and love for the poor (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_three/section_two/chapter_two/article_7.html'}

AM = ('Señor Jesús, / hoy entraste en el templo / y echaste a los que vendían y compraban, / y les dijiste: / mi casa será casa de oración para todos los pueblos. / Y a tus discípulos les dijiste: / tened fe en Dios. / Todo lo que pidáis en la oración, / creed que ya lo habéis recibido, / y lo obtendréis. / Y cuando os pongáis a orar, / perdonad lo que tengáis contra otros, / para que también vuestro Padre del cielo / os perdone vuestras culpas. // '
      'Señor, / que mi corazón sea una casa de oración. / Dame una fe grande, / y un corazón que perdona. / Y como dice hoy la Palabra de los hombres buenos, / que sus obras no se olviden, / que mi vida también deje bondad / en los que vienen detrás. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor es amigo de su pueblo. // '
      'Hoy recordamos a San Germán, obispo de París. / Fue abad de un monasterio y consejero del rey. / Daba a los pobres todo lo que tenía, / y pagaba el rescate de los prisioneros. / Su iglesia en París lleva hoy su nombre. // '
      'Esta noche, / antes de dormir, / reza por los presos y por los secuestrados. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you entered the temple and drove out those selling and buying there, and you said to them: my house shall be called a house of prayer for all peoples. And you said to your disciples: have faith in God. All that you ask for in prayer, believe that you will receive it and it shall be yours. And when you stand to pray, forgive anyone against whom you have a grievance, so that your heavenly Father may in turn forgive you your transgressions. '
         'Lord, may my heart be a house of prayer. Give me a great faith, and a heart that forgives. And as the Word says today of good men, whose deeds are not forgotten, may my life too leave goodness to those who come after me. Amen.')

D = {'date': '2027-05-28', 'slug': 'san-german-de-paris', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Germán, obispo de París', 'title': 'El obispo de los pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la VIII semana del tiempo ordinario · Eclo 44,1.9-13; Sal 149; Mc 11,11-26',
  'virtue': 'Generosidad',
  'gesture': 'Hoy da algo tuyo a alguien que lo necesita.',
  'life': ['Germán nació a finales del siglo V cerca de Autun, en la Galia, la actual Francia. Se hizo sacerdote y le confiaron el monasterio de San Sinforiano de Autun, que estaba en decadencia y que él renovó hasta hacerlo un modelo.',
           'Hacia el año 555 el rey Childeberto lo llamó a París, y allí fue elegido obispo. Fue consejero del rey, y con su ayuda se fundó una iglesia y un monasterio en honor de la Santa Cruz y de San Vicente, a las afueras de la ciudad.',
           'Su caridad era famosa: daba a los pobres todo lo que recibía y usaba su dinero para pagar el rescate de los prisioneros y de los esclavos. Trató también de poner paz entre los reyes francos, que se hacían la guerra entre hermanos.',
           'Partió a la casa del Padre el 28 de mayo del año 576. Fue sepultado en la iglesia de San Vicente, que desde entonces se llama Saint-Germain-des-Prés, una de las iglesias más antiguas de París.'],
  'facts': ['Renovó el monasterio de San Sinforiano de Autun.', 'Fue obispo de París desde hacia el año 555.', 'Pagaba el rescate de prisioneros y esclavos.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: El amor a los pobres', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Las obras de misericordia son acciones caritativas mediante las cuales ayudamos a nuestro prójimo en sus necesidades corporales y espirituales.', 'cite': 'Catecismo de la Iglesia Católica, 2447', 'note': 'Lo que el Catecismo enseña sobre los bienes, la justicia y el amor a los pobres, que San Germán vivió como obispo.'},
  'sources': [US, VN, CC],
  'nameNote': 'Germán viene del latín «germanus»: hermano, del mismo linaje.'},
 'en': {'name': 'Saint Germanus, Bishop of Paris', 'title': 'The bishop of the poor', 'prayer': PR_EN,
  'liturgy': 'Friday of the Eighth Week in Ordinary Time · Sir 44:1, 9-13; Ps 149; Mk 11:11-26',
  'virtue': 'Generosity',
  'gesture': 'Today give something of yours to someone who needs it.',
  'life': ['Germanus was born at the end of the fifth century near Autun, in Gaul, today’s France. He became a priest and was entrusted with the monastery of Saint Symphorian in Autun, which was in decline and which he renewed until it became a model.',
           'Around 555 King Childebert called him to Paris, and there he was elected bishop. He was the king’s counselor, and with his help a church and a monastery were founded in honor of the Holy Cross and Saint Vincent, outside the city.',
           'His charity was famous: he gave the poor everything he received and used his money to pay the ransom of prisoners and slaves. He also tried to make peace between the Frankish kings, who waged war on one another as brothers.',
           'He went home to the Father on May 28, 576. He was buried in the church of Saint Vincent, which has since been called Saint-Germain-des-Prés, one of the oldest churches in Paris.'],
  'facts': ['He renewed the monastery of Saint Symphorian in Autun.', 'He was bishop of Paris from around 555.', 'He paid the ransom of prisoners and slaves.'],
  'book': {'title': 'Catechism of the Catholic Church: Love for the poor', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'What the Catechism teaches about goods, justice and love for the poor, which Saint Germanus lived as bishop.'},
  'sources': [CCEN],
  'nameNote': 'Germanus comes from the Latin “germanus”: brother, of the same stock.'},
 'short': {
  'it': ('San Germano, vescovo di Parigi', 'Il vescovo dei poveri', 'Oggi dona qualcosa di tuo a chi ne ha bisogno.', 'Signore, dammi un cuore generoso. Amen.', 'Riscattava i prigionieri.', 'Generosità'),
  'pt': ('São Germano, bispo de Paris', 'O bispo dos pobres', 'Hoje dá algo teu a quem precisa.', 'Senhor, dá-me um coração generoso. Amém.', 'Resgatava os prisioneiros.', 'Generosidade'),
  'fr': ('Saint Germain, évêque de Paris', 'L’évêque des pauvres', 'Aujourd’hui, donne quelque chose à quelqu’un qui en a besoin.', 'Seigneur, donne-moi un cœur généreux. Amen.', 'Il rachetait les captifs.', 'Générosité'),
  'de': ('Heiliger Germanus, Bischof von Paris', 'Der Bischof der Armen', 'Gib heute etwas von dir jemandem, der es braucht.', 'Herr, schenke mir ein großzügiges Herz. Amen.', 'Er kaufte Gefangene frei.', 'Großzügigkeit'),
  'la': ('Sanctus Germanus, episcopus Parisiensis', 'Episcopus pauperum', 'Hodie aliquid tuum egenti da.', 'Domine, da mihi cor largum. Amen.', 'Captivos redemit.', 'Liberalitas')},
 'bookShort': ('Catechismus: amor pauperum', 'Catechismus Catholicae Ecclesiae'),
 'names': {'la': 'Germanus', 'es': 'Germán', 'it': 'Germano', 'pt': 'Germano', 'fr': 'Germain', 'en': 'Germanus', 'de': 'Germanus', 'pl': 'German', 'tl': 'German', 'sw': 'Germano'},
 'feast': k('28 de mayo', 'May 28', '28 maggio', '28 de maio', '28 mai', '28. Mai', 'V Kalendas Iunias'),
 'places': [
  {'lat': 46.9510, 'lon': 4.2986, 'year': '540', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Autun, Francia', 'Su monasterio de San Sinforiano.'), ('en', 'Autun, France', 'His monastery of Saint Symphorian.'), ('it', 'Autun', 'Il suo monastero.'), ('pt', 'Autun', 'O seu mosteiro.'), ('fr', 'Autun', 'Son monastère.'), ('de', 'Autun', 'Sein Kloster.'), ('la', 'Augustodunum', 'Monasterium.')]}},
  {'lat': 48.8540, 'lon': 2.3338, 'year': '576', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'París, Saint-Germain-des-Prés', 'La iglesia que lleva su nombre.'), ('en', 'Paris, Saint-Germain-des-Prés', 'The church that bears his name.'), ('it', 'Parigi, Saint-Germain-des-Prés', 'Porta il suo nome.'), ('pt', 'Paris, Saint-Germain-des-Prés', 'Leva o seu nome.'), ('fr', 'Paris, Saint-Germain-des-Prés', 'L’église qui porte son nom.'), ('de', 'Paris, Saint-Germain-des-Prés', 'Trägt seinen Namen.'), ('la', 'Lutetia', 'S. Germanus a Pratis.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Germán', 'lead': '«Beatus vir», de Monteverdi, el salmo del hombre justo que «reparte a los pobres»; «Ubi caritas», «donde hay caridad y amor, allí está Dios», e «Iustus ut palma florebit», «el justo florecerá como la palmera».'},
                'en': {'title': 'Music for Saint Germanus', 'lead': 'Monteverdi’s “Beatus vir,” the psalm of the just man who “gives to the poor”; “Ubi caritas,” “where charity and love are, God is there”; and “Iustus ut palma florebit,” “the just will flourish like the palm tree.”'}},
 'hymns': [
  {'title': 'Beatus vir · Monteverdi', 'lang': 'la', 'sub': k('Salmo 111', 'Psalm 112', 'Salmo 111', 'Salmo 111', 'Psaume 111', 'Psalm 112', 'Psalmus CXI'),
   'note': k('«Dichoso el hombre que teme al Señor; reparte limosna a los pobres»: la vida del obispo de París.', '“Blessed the man who fears the Lord; he gives freely to the poor”: the life of the bishop of Paris.', '', '', '', '', ''),
   'listen': [listen('La Cetra Barockorchester Basel', 'orchestra', 'https://www.youtube.com/watch?v=rDHIu5vdLd4')]},
  {'title': 'Ubi caritas', 'lang': 'la', 'sub': k('Antífona del Jueves Santo', 'Holy Thursday antiphon', 'Antifona del Giovedì Santo', 'Antífona da Quinta-feira Santa', 'Antienne du Jeudi saint', 'Antiphon zum Gründonnerstag', 'Antiphona'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: la caridad que lo hizo famoso.', '“Where charity and love are, God is there”: the charity that made him famous.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=Gf71iuLYfXw')]},
  {'title': 'Iustus ut palma florebit', 'lang': 'la', 'sub': k('Gradual gregoriano', 'Gregorian gradual', 'Graduale gregoriano', 'Gradual gregoriano', 'Graduel grégorien', 'Gregorianisches Graduale', 'Graduale'),
   'note': k('«El justo florecerá como la palmera, crecerá como un cedro del Líbano»: para un santo pastor.', '“The just will flourish like the palm tree, grow like a cedar of Lebanon”: for a holy pastor.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=tGhxrpDFpjM')]}],
 'playlistLabel': k('San Germán: escucha las tres piezas seguidas', 'Saint Germanus: play all three pieces', 'San Germano: ascolta tutti i brani', 'São Germano: ouve todas as peças', 'Saint Germain : écoute les trois pièces', 'Hl. Germanus: alle Stücke anhören', 'S. Germanus: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: El amor a los pobres', 'paras': [
   'Los números 2401 a 2463 del Catecismo explican el séptimo mandamiento, «no robarás», y lo que significa usar los bienes con justicia y con amor.',
   'Empieza recordando que los bienes de la tierra están destinados a todos, y que la propiedad privada es legítima, pero quien la tiene debe hacer que sirva también a los demás.',
   'Habla del respeto a las personas y a sus bienes: del robo y del fraude, de los salarios justos, de cumplir las promesas y de reparar el daño causado.',
   'Explica la doctrina social de la Iglesia: el trabajo tiene dignidad, la economía debe servir a las personas, y los pueblos ricos tienen deberes con los pueblos pobres.',
   'La sección sobre el amor a los pobres enseña que dar limosna es obra de justicia y de caridad, y el número 2447 recuerda las obras de misericordia, como dar de comer al hambriento y visitar a los enfermos y a los presos.',
   'Dice que el amor de la Iglesia por los pobres forma parte de su tradición desde siempre, como lo vivió San Germán al rescatar a los cautivos.',
   'El texto está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'Catechism of the Catholic Church: Love for the poor', 'paras': [
   'Numbers 2401 to 2463 of the Catechism explain the seventh commandment, “you shall not steal,” and what it means to use goods with justice and love.',
   'It begins by recalling that the goods of the earth are destined for all, and that private property is legitimate, but those who own it must make it serve others too.',
   'It speaks of respect for persons and their goods: of theft and fraud, of just wages, of keeping promises and of repairing harm done.',
   'It explains the Church’s social doctrine: work has dignity, the economy must serve people, and rich nations have duties toward poor nations.',
   'The section on love for the poor teaches that almsgiving is a work of justice and charity, and number 2447 recalls the works of mercy, such as feeding the hungry and visiting the sick and prisoners.',
   'It says that the Church’s love for the poor has been part of her tradition from the beginning, as Saint Germanus lived it by ransoming captives.',
   'The text is free on the Vatican website and takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
