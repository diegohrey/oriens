import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 18 de abril de 2027: IV Domingo de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-18'}
VN = {'label': 'Vatican News · Santos del 18 de abril: San Galdino, arzobispo de Milán', 'url': 'https://www.vaticannews.va/es/santos/04/18.html'}
PDV = {'label': 'San Juan Pablo II · Pastores dabo vobis, 1992 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_exhortations/documents/hf_jp-ii_exh_25031992_pastores-dabo-vobis.html'}
PDVEN = {'label': 'Saint John Paul II · Pastores dabo vobis, 1992 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_exhortations/documents/hf_jp-ii_exh_25031992_pastores-dabo-vobis.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / yo soy el buen pastor. / El buen pastor da su vida por las ovejas. / Yo conozco a las mías, / y las mías me conocen, / igual que el Padre me conoce / y yo conozco al Padre. / Nadie me quita la vida, / sino que yo la doy por mí mismo. / Tengo poder para darla / y poder para recuperarla. // '
      'Tengo además otras ovejas / que no son de este redil; / también a esas las tengo que traer, / y escucharán mi voz, / y habrá un solo rebaño, / un solo pastor. // '
      'Señor, / tú me conoces por mi nombre. / Que hoy escuche tu voz, / y que no me pierda nunca de tu rebaño. / Y danos pastores según tu corazón. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Juan nos dice hoy: / mirad qué amor nos ha tenido el Padre / para llamarnos hijos de Dios, / pues lo somos. // '
      'Hoy la Iglesia reza en todo el mundo por las vocaciones. / Y recordamos a San Galdino, / el arzobispo que ayudó a reconstruir Milán, / su ciudad y su fe. // '
      'Esta noche, / antes de dormir, / reza por un sacerdote que conoces, / por su nombre. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: I am the good shepherd. The good shepherd lays down his life for the sheep. I know mine and mine know me, just as the Father knows me and I know the Father. No one takes my life from me, but I lay it down of my own accord. I have power to lay it down and power to take it up again. I have other sheep that do not belong to this fold; these also I must lead, and they will hear my voice, and there will be one flock, one shepherd. '
         'Lord, you know me by name. May I hear your voice today, and never be lost from your flock. And give us shepherds after your own heart. Amen.')

D = {'date': '2027-04-18', 'slug': 'cuarto-domingo-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'IV Domingo de Pascua', 'title': 'Yo soy el buen pastor', 'am': AM, 'pm': PM,
  'liturgy': 'IV Domingo de Pascua · Hch 4,8-12; Sal 117; 1 Jn 3,1-2; Jn 10,11-18',
  'virtue': 'Confianza',
  'gesture': 'Hoy reza por un sacerdote que conoces, llamándolo por su nombre.',
  'life': ['El cuarto domingo de Pascua se llama el domingo del Buen Pastor, porque cada año el Evangelio está tomado del capítulo diez de San Juan. Hoy Jesús dice: yo soy el buen pastor, que da su vida por las ovejas, las conoce y es conocido por ellas.',
           'Jesús no es como el asalariado que huye cuando viene el lobo. Él da su vida libremente, y tiene poder para darla y para recuperarla. Y quiere reunir también a las ovejas que todavía no están en el redil, para que haya un solo rebaño y un solo pastor.',
           'En la primera lectura, Pedro dice ante las autoridades que Jesús es la piedra que desecharon los constructores y que se ha convertido en piedra angular. En la segunda, San Juan escribe: mirad qué amor nos ha tenido el Padre para llamarnos hijos de Dios, pues lo somos. Este domingo la Iglesia celebra la Jornada Mundial de Oración por las Vocaciones.',
           'Hoy el Martirologio recuerda a San Galdino, arzobispo de Milán en el siglo XII. Vio la destrucción de su ciudad en 1162, se mantuvo fiel al papa Alejandro III, y como cardenal y arzobispo trabajó para reconstruir Milán, por fuera y por dentro, hasta que partió a la casa del Padre en 1176.'],
  'facts': ['El cuarto domingo de Pascua se llama el domingo del Buen Pastor.', 'Este domingo se celebra la Jornada Mundial de Oración por las Vocaciones.', 'San Galdino ayudó a reconstruir Milán después de 1162.'],
  'book': {'title': 'Pastores dabo vobis', 'author': 'San Juan Pablo II, 1992', 'quote': '«Os daré pastores según mi corazón» (Jer 3,15).', 'cite': 'Pastores dabo vobis, 1', 'note': 'La exhortación de San Juan Pablo II sobre la formación de los sacerdotes, para el domingo del Buen Pastor.'},
  'sources': [EV, VN, PDV],
  'nameNote': 'En el Evangelio, el buen pastor conoce a cada oveja por su nombre.'},
 'en': {'name': 'Fourth Sunday of Easter', 'title': 'I am the good shepherd', 'prayer': PR_EN,
  'liturgy': 'Fourth Sunday of Easter · Acts 4:8-12; Ps 118; 1 Jn 3:1-2; Jn 10:11-18',
  'virtue': 'Trust',
  'gesture': 'Today pray for a priest you know, by name.',
  'life': ['The Fourth Sunday of Easter is called Good Shepherd Sunday, because each year the Gospel comes from chapter ten of Saint John. Today Jesus says: I am the good shepherd, who lays down his life for the sheep, knows them and is known by them.',
           'Jesus is not like the hired man who runs away when the wolf comes. He lays down his life freely, and has power to lay it down and to take it up again. And he wants to gather the sheep not yet in the fold too, so that there may be one flock and one shepherd.',
           'In the first reading, Peter says before the authorities that Jesus is the stone the builders rejected, which has become the cornerstone. In the second, Saint John writes: see what love the Father has given us, that we should be called children of God, and so we are. This Sunday the Church celebrates the World Day of Prayer for Vocations.',
           'Today the Martyrology remembers Saint Galdinus, archbishop of Milan in the twelfth century. He saw his city destroyed in 1162, remained faithful to Pope Alexander III, and as cardinal and archbishop worked to rebuild Milan, outwardly and inwardly, until he went home to the Father in 1176.'],
  'facts': ['The Fourth Sunday of Easter is called Good Shepherd Sunday.', 'This Sunday the World Day of Prayer for Vocations is celebrated.', 'Saint Galdinus helped rebuild Milan after 1162.'],
  'book': {'title': 'Pastores dabo vobis', 'author': 'Saint John Paul II, 1992', 'quote': '“I will give you shepherds after my own heart” (Jer 3:15).', 'cite': 'Pastores dabo vobis, 1', 'note': 'Saint John Paul II’s exhortation on the formation of priests, for Good Shepherd Sunday.'},
  'sources': [PDVEN],
  'nameNote': 'In the Gospel, the good shepherd knows each sheep by name.'},
 'short': {
  'it': ('IV Domenica di Pasqua', 'Io sono il buon pastore', 'Oggi prega per un sacerdote che conosci, per nome.', 'Signore, fa’ che oggi ascolti la tua voce. Amen.', 'È la Giornata mondiale di preghiera per le vocazioni.', 'Fiducia'),
  'pt': ('IV Domingo da Páscoa', 'Eu sou o bom pastor', 'Hoje reza por um sacerdote que conheças, pelo nome.', 'Senhor, que hoje eu escute a tua voz. Amém.', 'É o Dia Mundial de Oração pelas Vocações.', 'Confiança'),
  'fr': ('IVe dimanche de Pâques', 'Je suis le bon pasteur', 'Aujourd’hui, prie pour un prêtre que tu connais, par son nom.', 'Seigneur, que j’écoute ta voix aujourd’hui. Amen.', 'C’est la Journée mondiale de prière pour les vocations.', 'Confiance'),
  'de': ('Vierter Sonntag der Osterzeit', 'Ich bin der gute Hirt', 'Bete heute für einen Priester, den du kennst, mit Namen.', 'Herr, lass mich heute deine Stimme hören. Amen.', 'Heute ist Weltgebetstag für geistliche Berufe.', 'Vertrauen'),
  'la': ('Dominica IV Paschae', 'Ego sum pastor bonus', 'Hodie pro sacerdote ora.', 'Domine, fac ut vocem tuam audiam. Amen.', 'Dies orationis pro vocationibus.', 'Fiducia')},
 'bookShort': ('Pastores dabo vobis', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «pastor»', 'la': 'Quid significet «pastor»', 'en': 'What “shepherd” means', 'it': 'Che cosa significa «pastore»', 'pt': 'O que significa «pastor»', 'fr': 'Ce que signifie « pasteur »', 'de': 'Was „Hirt“ bedeutet', 'pl': 'Co znaczy „pasterz”', 'tl': 'Ano ang kahulugan ng «pastol»', 'sw': 'Maana ya «mchungaji»'},
 'names': {'la': 'pastor', 'es': 'pastor', 'it': 'pastore', 'pt': 'pastor', 'fr': 'pasteur', 'en': 'shepherd', 'de': 'Hirt', 'pl': 'pasterz', 'tl': 'pastol', 'sw': 'mchungaji'},
 'feast': k('IV Domingo de Pascua, 18 de abril de 2027', 'Fourth Sunday of Easter, April 18, 2027', 'IV Domenica di Pasqua, 18 aprile 2027', 'IV Domingo da Páscoa, 18 de abril de 2027', 'IVe dimanche de Pâques, 18 avril 2027', 'Vierter Sonntag der Osterzeit, 18. April 2027', 'Dominica IV Paschae'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Templo', 'Jesús se presenta como el buen pastor.'), ('en', 'Jerusalem, the Temple', 'Jesus presents himself as the good shepherd.'), ('it', 'Gerusalemme', 'Il buon pastore.'), ('pt', 'Jerusalém', 'O bom pastor.'), ('fr', 'Jérusalem', 'Le bon pasteur.'), ('de', 'Jerusalem', 'Der gute Hirt.'), ('la', 'Hierosolyma', 'Pastor bonus.')]}},
  {'lat': 45.4641, 'lon': 9.1919, 'year': '1176', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Milán', 'San Galdino reconstruyó la ciudad y su fe.'), ('en', 'Milan', 'Saint Galdinus rebuilt the city and its faith.'), ('it', 'Milano', 'San Galdino.'), ('pt', 'Milão', 'São Galdino.'), ('fr', 'Milan', 'Saint Galdin.'), ('de', 'Mailand', 'Hl. Galdinus.'), ('la', 'Mediolanum', 'S. Galdinus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Buen Pastor', 'lead': '«Ego sum pastor bonus», la antífona de comunión de este domingo en canto gregoriano; «The Lord’s my shepherd», el salmo 22 con la melodía escocesa Crimond, y «The King of love my shepherd is», «el Rey de amor es mi pastor», un himno inglés sobre el mismo salmo.'},
                'en': {'title': 'Music of the Good Shepherd', 'lead': '“Ego sum pastor bonus,” this Sunday’s Gregorian communion antiphon; “The Lord’s my shepherd,” Psalm 23 to the Scottish tune Crimond; and “The King of love my shepherd is,” an English hymn on the same psalm.'}},
 'hymns': [
  {'title': 'Ego sum pastor bonus', 'lang': 'la', 'sub': k('Antífona de comunión del IV Domingo de Pascua', 'Communion antiphon, Fourth Sunday of Easter', 'Antifona di comunione', 'Antífona de comunhão', 'Antienne de communion', 'Kommunionvers', 'Communio'),
   'note': k('«Yo soy el buen pastor, aleluya, y conozco a mis ovejas»: el Evangelio de hoy, cantado en la comunión.', '“I am the good shepherd, alleluia, and I know my sheep”: today’s Gospel, sung at communion.', '', '', '', '', ''),
   'listen': [listen('Costantina S.A.', 'chant', 'https://www.youtube.com/watch?v=XY8Jjpr8bSY')]},
  {'title': 'The Lord’s my shepherd · Crimond', 'lang': 'en', 'sub': k('Salmo 22 en verso escocés', 'Psalm 23 in Scottish metre', 'Salmo 23', 'Salmo 23', 'Psaume 23', 'Psalm 23', 'Psalmus XXII'),
   'note': k('«El Señor es mi pastor, nada me falta»: el salmo del Buen Pastor.', '“The Lord’s my shepherd, I’ll not want”: the Good Shepherd’s psalm.', '', '', '', '', ''),
   'listen': [listen('York Minster Choir', 'choir', 'https://www.youtube.com/watch?v=syJFsLZmO8o')]},
  {'title': 'The King of love my shepherd is', 'lang': 'en', 'sub': k('Himno sobre el salmo 22', 'Hymn on Psalm 23', 'Inno sul salmo 23', 'Hino sobre o salmo 23', 'Hymne sur le psaume 23', 'Lied über Psalm 23', 'Hymnus'),
   'note': k('«Él me busca cuando me pierdo y me trae sobre sus hombros»: el pastor que va tras la oveja.', '“Perverse and foolish oft I strayed, but yet in love he sought me”: the shepherd who goes after the sheep.', '', '', '', '', ''),
   'listen': [listen('Coro de la Abadía de Westminster', 'choir', 'https://www.youtube.com/watch?v=iu83WQdQ7-Y')]}],
 'playlistLabel': k('Buen Pastor: escucha las tres piezas seguidas', 'Good Shepherd: play all three pieces', 'Buon Pastore: ascolta tutti i brani', 'Bom Pastor: ouve todas as peças', 'Bon Pasteur : écoute les trois pièces', 'Guter Hirt: alle Stücke anhören', 'Pastor bonus: omnia audi'),
 'bookDeep': {'links': [PDV | {'lang': 'es'}, PDVEN | {'lang': 'en'}],
  'es': {'title': 'Pastores dabo vobis', 'paras': [
   'San Juan Pablo II firmó esta exhortación el 25 de marzo de 1992, después de un sínodo de obispos dedicado a la formación de los sacerdotes.',
   'Su título viene del profeta Jeremías: «Os daré pastores según mi corazón». Es la promesa de Dios a su pueblo, que sigue cumpliéndose cada vez que un joven responde a su llamada.',
   'El primer capítulo mira el mundo de finales del segundo milenio, con sus luces y sombras, y pregunta cómo formar sacerdotes para ese mundo, sin miedo y con esperanza.',
   'El segundo explica quién es el sacerdote: un hombre ungido y enviado, que hace presente a Cristo, cabeza y pastor, en medio de su pueblo.',
   'El tercero habla de su vida espiritual: el sacerdote está llamado a la santidad como todos, pero por el camino de su servicio, de la oración y de la entrega diaria.',
   'Los capítulos siguientes hablan de las vocaciones y de la formación en el seminario y a lo largo de toda la vida. La vocación nace en la familia y en la comunidad que reza.',
   'El texto está gratis en la página del Vaticano. Se puede leer por capítulos, rezando por los sacerdotes que conocemos.']},
  'en': {'title': 'Pastores dabo vobis', 'paras': [
   'Saint John Paul II signed this exhortation on March 25, 1992, after a synod of bishops devoted to the formation of priests.',
   'Its title comes from the prophet Jeremiah: “I will give you shepherds after my own heart.” It is God’s promise to his people, fulfilled again each time a young man answers his call.',
   'The first chapter looks at the world at the end of the second millennium, with its lights and shadows, and asks how to form priests for that world, without fear and with hope.',
   'The second explains who the priest is: a man anointed and sent, who makes present Christ, head and shepherd, among his people.',
   'The third speaks of his spiritual life: the priest is called to holiness like everyone, but along the path of his service, of prayer and of daily self-giving.',
   'The following chapters speak of vocations and of formation in the seminary and throughout life. A vocation is born in the family and in the community that prays.',
   'The text is free on the Vatican website. It can be read chapter by chapter, praying for the priests we know.']}}}

if __name__ == '__main__':
    build(D)
