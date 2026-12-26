import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 27 de abril de 2027: martes de la V semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-27'}
VN = {'label': 'Vatican News · Santos del 27 de abril: Santa Zita', 'url': 'https://www.vaticannews.va/es/santos/04/27.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 2401-2463: el séptimo mandamiento y el trabajo humano (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s2c2a7_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 2426-2436: economic activity and social justice (vatican.va)', 'url': 'https://www.vatican.va/archive/ENG0015/__P8D.HTM'}

AM = ('Señor Jesús, / tú nos dices hoy: / la paz os dejo, / mi paz os doy. / No os la doy como la da el mundo. / Que no se turbe vuestro corazón / ni se acobarde. // '
      'Me habéis oído decir: / me voy y vuelvo a vuestro lado. / Si me amarais, os alegraríais / de que vaya al Padre, / porque el Padre es más que yo. // '
      'Hoy los Hechos cuentan / que Pablo y Bernabé animaban a los discípulos / y los exhortaban a permanecer en la fe, / diciéndoles que hay que pasar mucho / para entrar en el reino de Dios. // '
      'Señor, / dame hoy tu paz / en medio de mi trabajo y de mi cansancio, / y que nada ni nadie me la quite. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / que tus fieles, Señor, / proclamen la gloria de tu reinado. // '
      'Hoy recordamos a Santa Zita, / que trabajó toda su vida como empleada en una casa de Lucca. / Servía con alegría, / y compartía con los pobres / lo poco que tenía. // '
      'Esta noche, / antes de dormir, / reza con cariño por las personas que trabajan en las casas / y cuidan de otros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: peace I leave with you, my peace I give to you. Not as the world gives do I give it to you. Do not let your hearts be troubled or afraid. You heard me tell you: I am going away and I will come back to you. If you loved me, you would rejoice that I am going to the Father. '
         'Today the Acts tell us that Paul and Barnabas strengthened the disciples and exhorted them to persevere in the faith, telling them that we must undergo many hardships to enter the kingdom of God. Lord, give me your peace today in the midst of my work and my weariness, and let nothing and no one take it from me. Amen.')

D = {'date': '2027-04-27', 'slug': 'santa-zita', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santa Zita', 'title': 'La santa de los que trabajan en casa', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la V semana de Pascua · Hch 14,19-28; Sal 144; Jn 14,27-31a',
  'virtue': 'Servicio alegre',
  'gesture': 'Hoy da las gracias a alguien que hace un trabajo que casi nadie ve.',
  'life': ['Zita nació en una familia muy pobre en Monsagrati, cerca de Lucca, en Italia, a comienzos del siglo XIII. A los doce años entró a trabajar como empleada en la casa de la familia Fatinelli, en Lucca, y allí se quedó el resto de su vida.',
           'Los primeros años fueron duros: otros empleados la trataban mal y se burlaban de su piedad. Zita respondía con paciencia, trabajaba con cuidado y empezaba el día con la misa.',
           'Compartía con los pobres su comida y lo poco que tenía. Cuentan que, una vez, el pan que llevaba escondido en el delantal para los pobres se convirtió en flores. Con los años, la familia confió en ella y le encargó el gobierno de toda la casa.',
           'Partió a la casa del Padre en Lucca a finales del siglo XIII, y su cuerpo se venera en la basílica de San Frediano. Fue canonizada en 1696, y es patrona de las empleadas domésticas y de quienes trabajan en las casas.'],
  'facts': ['Santa Zita trabajó desde los doce años en la casa de la familia Fatinelli, en Lucca.', 'Su cuerpo se venera en la basílica de San Frediano de Lucca.', 'Es patrona de las empleadas domésticas.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: el trabajo humano', 'author': 'Catecismo, 2426-2436', 'quote': 'En el trabajo, la persona ejerce y aplica una parte de las capacidades inscritas en su naturaleza.', 'cite': 'Catecismo de la Iglesia Católica, 2428', 'note': 'Lo que el Catecismo enseña sobre el trabajo y su dignidad, para el día de una santa que se santificó trabajando.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Zita es un nombre toscano antiguo; en el habla de Lucca significaba muchacha.'},
 'en': {'name': 'Saint Zita', 'title': 'The saint of those who work in homes', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Fifth Week of Easter · Acts 14:19-28; Ps 145; Jn 14:27-31a',
  'virtue': 'Joyful service',
  'gesture': 'Today thank someone who does work that almost nobody sees.',
  'life': ['Zita was born into a very poor family at Monsagrati, near Lucca, in Italy, at the beginning of the thirteenth century. At twelve she went to work as a servant in the house of the Fatinelli family, in Lucca, and stayed there for the rest of her life.',
           'The first years were hard: other servants treated her badly and mocked her piety. Zita answered with patience, worked carefully and began each day with Mass.',
           'She shared her food and the little she had with the poor. It is said that once the bread she carried hidden in her apron for the poor turned into flowers. Over the years the family came to trust her and gave her charge of the whole household.',
           'She went home to the Father in Lucca at the end of the thirteenth century, and her body is venerated in the basilica of San Frediano. She was canonized in 1696, and is patron of domestic workers and all who work in homes.'],
  'facts': ['Saint Zita worked from the age of twelve in the house of the Fatinelli family in Lucca.', 'Her body is venerated in the basilica of San Frediano in Lucca.', 'She is patron of domestic workers.'],
  'book': {'title': 'Catechism of the Catholic Church: human work', 'author': 'Catechism, 2426-2436', 'quote': 'In work, the person exercises and fulfills in part the potential inscribed in his nature.', 'cite': 'Catechism of the Catholic Church, 2428', 'note': 'What the Catechism teaches about work and its dignity, for the day of a saint who became holy by working.'},
  'sources': [CCEN],
  'nameNote': 'Zita is an old Tuscan name; in the speech of Lucca it meant girl.'},
 'short': {
  'it': ('Santa Zita', 'La santa di chi lavora nelle case', 'Oggi ringrazia chi fa un lavoro che quasi nessuno vede.', 'Signore, dammi la tua pace nel lavoro. Amen.', 'È patrona delle collaboratrici domestiche.', 'Servizio gioioso'),
  'pt': ('Santa Zita', 'A santa de quem trabalha nas casas', 'Hoje agradece a quem faz um trabalho que quase ninguém vê.', 'Senhor, dá-me a tua paz no trabalho. Amém.', 'É padroeira das empregadas domésticas.', 'Serviço alegre'),
  'fr': ('Sainte Zite', 'La sainte de ceux qui travaillent dans les maisons', 'Aujourd’hui, remercie quelqu’un dont le travail se voit peu.', 'Seigneur, donne-moi ta paix dans mon travail. Amen.', 'Patronne des employés de maison.', 'Service joyeux'),
  'de': ('Heilige Zita', 'Die Heilige der Hausangestellten', 'Danke heute jemandem, dessen Arbeit kaum einer sieht.', 'Herr, schenke mir deinen Frieden bei der Arbeit. Amen.', 'Patronin der Hausangestellten.', 'Freudiges Dienen'),
  'la': ('Sancta Zita', 'Patrona famularum', 'Hodie gratias age laboranti.', 'Domine, da mihi pacem tuam. Amen.', 'Patrona ancillarum.', 'Servitium laetum')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', 'De labore'),
 'names': {'la': 'Zita', 'es': 'Zita', 'it': 'Zita', 'pt': 'Zita', 'fr': 'Zite', 'en': 'Zita', 'de': 'Zita', 'pl': 'Zyta', 'tl': 'Zita', 'sw': 'Zita'},
 'feast': k('27 de abril', 'April 27', '27 aprile', '27 de abril', '27 avril', '27. April', 'V Kalendas Maias'),
 'places': [
  {'lat': 43.8443, 'lon': 10.5046, 'year': '1230', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lucca, basílica de San Frediano', 'Donde se venera su cuerpo.'), ('en', 'Lucca, basilica of San Frediano', 'Where her body is venerated.'), ('it', 'Lucca, San Frediano', 'Vi si venera il suo corpo.'), ('pt', 'Lucca, São Frediano', 'Venera-se o seu corpo.'), ('fr', 'Lucques, San Frediano', 'On y vénère son corps.'), ('de', 'Lucca, San Frediano', 'Hier wird ihr Leib verehrt.'), ('la', 'Luca, S. Fridianus', 'Corpus eius colitur.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Zita', 'lead': '«Da pacem, Domine», «danos la paz, Señor», en la música de Arvo Pärt, para el Evangelio de hoy: la paz os dejo; «Ave verum corpus» de William Byrd, para la misa con la que Zita empezaba cada día, y «Ave maris stella», el himno a la Virgen que cantan los sencillos.'},
                'en': {'title': 'Music for Saint Zita', 'lead': '“Da pacem, Domine,” “give us peace, Lord,” in Arvo Pärt’s music, for today’s Gospel: peace I leave with you; William Byrd’s “Ave verum corpus,” for the Mass with which Zita began each day; and “Ave maris stella,” the hymn to Our Lady sung by the simple.'}},
 'hymns': [
  {'title': 'Da pacem, Domine · Pärt', 'lang': 'la', 'sub': k('Antífona por la paz', 'Antiphon for peace', 'Antifona per la pace', 'Antífona pela paz', 'Antienne pour la paix', 'Friedensantiphon', 'Antiphona pro pace'),
   'note': k('«Danos la paz, Señor, en nuestros días»: la paz que Jesús deja a los suyos.', '“Give peace, Lord, in our days”: the peace Jesus leaves to his own.', '', '', '', '', ''),
   'listen': [listen('Coro de Cámara de la Filarmónica de Estonia, Paul Hillier', 'choir', 'https://www.youtube.com/watch?v=YOpa5Ec3i4s')]},
  {'title': 'Ave verum corpus · Byrd', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('Zita empezaba el día con la misa: «Salve, cuerpo verdadero».', 'Zita began each day with Mass: “Hail, true body.”', '', '', '', '', ''),
   'listen': [listen('St. Martin’s Chamber Choir', 'choir', 'https://www.youtube.com/watch?v=M2GdQFJBDRY')]},
  {'title': 'Ave maris stella', 'lang': 'la', 'sub': k('Himno mariano', 'Marian hymn', 'Inno mariano', 'Hino mariano', 'Hymne mariale', 'Marienhymnus', 'Hymnus'),
   'note': k('«Salve, estrella del mar»: la Virgen, guía de los que trabajan sin descanso.', '“Hail, star of the sea”: Our Lady, guide of those who work without rest.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=83VCRk8nMkw')]}],
 'playlistLabel': k('Santa Zita: escucha las tres piezas seguidas', 'Saint Zita: play all three pieces', 'Santa Zita: ascolta tutti i brani', 'Santa Zita: ouve todas as peças', 'Sainte Zite : écoute les trois pièces', 'Hl. Zita: alle Stücke anhören', 'S. Zita: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: el trabajo humano', 'paras': [
   'El Catecismo habla del trabajo dentro del séptimo mandamiento, en los números 2426 a 2436, bajo el título de la actividad económica y la justicia social.',
   'Enseña que el trabajo humano procede directamente de personas creadas a imagen de Dios, llamadas a prolongar la obra de la creación. Por eso el trabajo es a la vez un deber y una dignidad.',
   'En el número 2428 dice que en el trabajo la persona ejerce y aplica una parte de las capacidades inscritas en su naturaleza. El valor primero del trabajo está en la persona que lo hace, no solo en lo que produce.',
   'El trabajo, unido a Jesús, el carpintero de Nazaret, puede ser un camino de santificación. Hasta las tareas más sencillas de una casa pueden ofrecerse a Dios.',
   'El Catecismo pide también justicia para los que trabajan: un salario que permita vivir con dignidad, condiciones justas y respeto a su descanso.',
   'Santa Zita vivió así: no tuvo un trabajo importante a los ojos del mundo, pero lo hizo con amor y lo convirtió en oración y en caridad para los pobres.',
   'El texto está gratis en la página del Vaticano. Estos números se leen en diez minutos.']},
  'en': {'title': 'Catechism of the Catholic Church: human work', 'paras': [
   'The Catechism speaks of work within the seventh commandment, in numbers 2426 to 2436, under the heading of economic activity and social justice.',
   'It teaches that human work proceeds directly from persons created in the image of God, called to prolong the work of creation. That is why work is both a duty and a dignity.',
   'In number 2428 it says that in work the person exercises and fulfills in part the potential inscribed in his nature. The first value of work lies in the person who does it, not only in what it produces.',
   'Work, joined to Jesus, the carpenter of Nazareth, can be a path of sanctification. Even the simplest household tasks can be offered to God.',
   'The Catechism also asks for justice for those who work: a wage that allows a dignified life, fair conditions and respect for their rest.',
   'Saint Zita lived this way: she did not have important work in the eyes of the world, but she did it with love and turned it into prayer and charity for the poor.',
   'The text is free on the Vatican website. These numbers take ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
