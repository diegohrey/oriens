import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 15 de mayo de 2027: sábado de la VII semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-15'}
VN = {'label': 'Vatican News · Santos del 15 de mayo: San Isidro Labrador', 'url': 'https://www.vaticannews.va/es/santos/05/15.html'}
LS = {'label': 'Francisco · Laudato si’, carta encíclica sobre el cuidado de la casa común, 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html'}
LSEN = {'label': 'Pope Francis · Laudato si’, encyclical on care for our common home, 2015 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html'}

AM = ('Señor Jesús, / hoy Pedro te preguntó por Juan: / Señor, ¿y este qué? / Y tú le respondiste: / si quiero que se quede hasta que yo vuelva, / ¿a ti qué? / Tú sígueme. // '
      'Y Pablo, en Roma, / vivió dos años en una casa alquilada, / recibía a todos los que iban a verlo, / y predicaba el reino de Dios / y enseñaba lo que se refiere al Señor Jesucristo / con toda libertad, / sin que nadie se lo impidiera. // '
      'Señor, / que no me compare con nadie / y que te siga hoy en lo sencillo: / en mi trabajo, / en mi casa, / con los que tienen menos que yo. / Bendice el trabajo del campo / y a los que nos dan el pan. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / los buenos verán tu rostro, Señor. // '
      'Hoy recordamos a San Isidro Labrador, / un campesino de Madrid / que trabajaba la tierra de otros, / rezaba mientras araba / y compartía lo poco que tenía con los pobres, / junto con su esposa, Santa María de la Cabeza. // '
      'Esta noche, / antes de dormir, / reza por los campesinos de Colombia, / que siembran la tierra y nos dan el pan. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today Peter asked you about John: Lord, what about him? And you answered him: what if I want him to remain until I come? What concern is it of yours? You follow me. And Paul, in Rome, remained for two full years in his lodgings. He received all who came to him, and with complete assurance and without hindrance he proclaimed the kingdom of God and taught about the Lord Jesus Christ. '
         'Lord, may I not compare myself with anyone, and may I follow you today in simple things: in my work, in my home, with those who have less than I do. Bless the work of the fields and those who give us our bread. Amen.')

D = {'date': '2027-05-15', 'slug': 'san-isidro-labrador', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Isidro Labrador', 'title': 'El campesino que rezaba mientras araba', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la VII semana de Pascua · Hch 28,16-20.30-31; Sal 10; Jn 21,20-25',
  'virtue': 'Sencillez',
  'gesture': 'Hoy da gracias por tu comida y por quienes la cultivaron.',
  'life': ['Isidro nació en Madrid hacia el año 1080, cuando Madrid era apenas una villa. Fue toda su vida un jornalero del campo: trabajaba las tierras de un señor de la ciudad, Juan de Vargas.',
           'Se casó con María Toribia, venerada después como Santa María de la Cabeza, y tuvieron un hijo. Juntos vivían con sencillez, iban a misa cada mañana y compartían lo poco que tenían con los pobres.',
           'Según la tradición, algunos compañeros lo acusaron de llegar tarde por ir a rezar. Cuentan que su patrón fue a vigilarlo y vio a unos ángeles arando junto a él. Son leyendas que expresan lo que todos veían: que Isidro trabajaba y rezaba a la vez.',
           'Partió a la casa del Padre en Madrid hacia 1130. El papa Gregorio XV lo canonizó en 1622, el mismo día que a Ignacio de Loyola, Francisco Javier, Teresa de Jesús y Felipe Neri. Es patrono de Madrid y de los campesinos.'],
  'facts': ['Isidro fue jornalero del campo en Madrid.', 'Su esposa es venerada como Santa María de la Cabeza.', 'Gregorio XV lo canonizó en 1622.'],
  'book': {'title': 'Laudato si’', 'author': 'Francisco, 2015', 'quote': 'Así santificó el trabajo y le otorgó un peculiar valor para nuestra maduración.', 'cite': 'Laudato si’, 98', 'note': 'La encíclica del papa Francisco sobre el cuidado de la casa común, para el día del patrono de los que trabajan la tierra.'},
  'sources': [EV, VN, LS],
  'nameNote': 'Isidro viene del griego «Isídoros»: regalo de Isis; los cristianos lo leyeron como regalo recibido.'},
 'en': {'name': 'Saint Isidore the Farmer', 'title': 'The farmer who prayed while he plowed', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Seventh Week of Easter · Acts 28:16-20, 30-31; Ps 11; Jn 21:20-25',
  'virtue': 'Simplicity',
  'gesture': 'Today give thanks for your food and for those who grew it.',
  'life': ['Isidore was born in Madrid around the year 1080, when Madrid was only a small town. All his life he was a farm laborer: he worked the lands of a gentleman of the city, Juan de Vargas.',
           'He married María Toribia, later venerated as Saint Mary de la Cabeza, and they had a son. Together they lived simply, went to Mass each morning and shared the little they had with the poor.',
           'According to tradition, some fellow workers accused him of arriving late because he went to pray. It is said that his master went to watch him and saw angels plowing beside him. These legends express what everyone saw: that Isidore worked and prayed at the same time.',
           'He went home to the Father in Madrid around 1130. Pope Gregory XV canonized him in 1622, on the same day as Ignatius of Loyola, Francis Xavier, Teresa of Jesus and Philip Neri. He is patron of Madrid and of farmers.'],
  'facts': ['Isidore was a farm laborer in Madrid.', 'His wife is venerated as Saint Mary de la Cabeza.', 'Gregory XV canonized him in 1622.'],
  'book': {'title': 'Laudato si’', 'author': 'Pope Francis, 2015', 'quote': '', 'cite': '', 'note': 'Pope Francis’s encyclical on care for our common home, for the day of the patron of those who work the land.'},
  'sources': [LSEN],
  'nameNote': 'Isidore comes from the Greek “Isidoros”: gift of Isis; Christians read it as a gift received.'},
 'short': {
  'it': ('Sant’Isidoro agricoltore', 'Il contadino che pregava arando', 'Oggi ringrazia per il cibo e per chi lo ha coltivato.', 'Signore, benedici il lavoro dei campi. Amen.', 'Canonizzato nel 1622.', 'Semplicità'),
  'pt': ('Santo Isidro Lavrador', 'O camponês que rezava enquanto arava', 'Hoje agradece pela comida e por quem a cultivou.', 'Senhor, abençoa o trabalho do campo. Amém.', 'Canonizado em 1622.', 'Simplicidade'),
  'fr': ('Saint Isidore le laboureur', 'Le paysan qui priait en labourant', 'Aujourd’hui, rends grâce pour ta nourriture et ceux qui l’ont cultivée.', 'Seigneur, bénis le travail des champs. Amen.', 'Canonisé en 1622.', 'Simplicité'),
  'de': ('Heiliger Isidor der Bauer', 'Der Bauer, der beim Pflügen betete', 'Danke heute für dein Essen und für die, die es angebaut haben.', 'Herr, segne die Arbeit auf dem Feld. Amen.', 'Heiliggesprochen 1622.', 'Einfachheit'),
  'la': ('Sanctus Isidorus agricola', 'Agricola qui arando orabat', 'Hodie pro cibo tuo gratias age.', 'Domine, benedic labori agrorum. Amen.', 'Canonizatus MDCXXII.', 'Simplicitas')},
 'bookShort': ('Laudato si’', 'Franciscus'),
 'names': {'la': 'Isidorus', 'es': 'Isidro', 'it': 'Isidoro', 'pt': 'Isidro', 'fr': 'Isidore', 'en': 'Isidore', 'de': 'Isidor', 'pl': 'Izydor', 'tl': 'Isidro', 'sw': 'Isidori'},
 'feast': k('15 de mayo', 'May 15', '15 maggio', '15 de maio', '15 mai', '15. Mai', 'Idibus Maiis'),
 'places': [
  {'lat': 40.4125, 'lon': -3.7113, 'year': '1130', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Madrid', 'Donde vivió, trabajó y descansa.'), ('en', 'Madrid', 'Where he lived, worked and rests.'), ('it', 'Madrid', 'Vi visse e riposa.'), ('pt', 'Madrid', 'Ali viveu e repousa.'), ('fr', 'Madrid', 'Il y vécut et repose.'), ('de', 'Madrid', 'Hier lebte und ruht er.'), ('la', 'Matritum', 'Hic vixit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Isidro Labrador', 'lead': 'El «Cántico de las criaturas», de Marco Frisina, sobre el himno de San Francisco a la hermana tierra; «Beatus vir», de Monteverdi, «dichoso el que reparte a los pobres», y «Be Thou My Vision», un himno irlandés que pide a Dios ser la luz de cada día.'},
                'en': {'title': 'Music for Saint Isidore the Farmer', 'lead': 'Marco Frisina’s “Canticle of the Creatures,” on Saint Francis’s hymn to sister earth; Monteverdi’s “Beatus vir,” “blessed is the one who gives to the poor”; and “Be Thou My Vision,” an Irish hymn asking God to be the light of each day.'}},
 'hymns': [
  {'title': 'Cantico delle creature · Frisina', 'lang': 'it', 'sub': k('Cántico de San Francisco', 'Canticle of Saint Francis', 'Cantico di san Francesco', 'Cântico de São Francisco', 'Cantique de saint François', 'Sonnengesang', 'Canticum'),
   'note': k('«Alabado seas, mi Señor, por la hermana nuestra madre tierra, que nos sustenta».', '“Praised be you, my Lord, for our sister mother earth, who sustains us.”', '', '', '', '', ''),
   'listen': [listen('Sulla via di Emmaus', 'choir', 'https://www.youtube.com/watch?v=H5MbL8NDk08')]},
  {'title': 'Beatus vir · Monteverdi', 'lang': 'la', 'sub': k('Salmo 112', 'Psalm 112', 'Salmo 112', 'Salmo 112', 'Psaume 112', 'Psalm 112', 'Psalmus'),
   'note': k('«Dichoso el que teme al Señor… reparte limosna a los pobres»: así vivían Isidro y María.', '“Blessed is the one who fears the Lord… who gives to the poor”: so Isidore and Mary lived.', '', '', '', '', ''),
   'listen': [listen('Capriccio Stravagante y Vox Luminis, Skip Sempé', 'polyphony', 'https://www.youtube.com/watch?v=Sa8LvdlIDyI')]},
  {'title': 'Be Thou My Vision', 'lang': 'en', 'sub': k('Himno irlandés', 'Irish hymn', 'Inno irlandese', 'Hino irlandês', 'Hymne irlandais', 'Irischer Hymnus', 'Hymnus'),
   'note': k('«Sé tú mi visión, oh Señor de mi corazón»: la oración de quien reza mientras trabaja.', '“Be thou my vision, O Lord of my heart”: the prayer of one who prays while working.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Salisbury', 'choir', 'https://www.youtube.com/watch?v=8v8FnoHbDgY')]}],
 'playlistLabel': k('San Isidro: escucha las tres piezas seguidas', 'Saint Isidore: play all three pieces', 'Sant’Isidoro: ascolta tutti i brani', 'Santo Isidro: ouve todas as peças', 'Saint Isidore : écoute les trois pièces', 'Hl. Isidor: alle Stücke anhören', 'S. Isidorus: omnia audi'),
 'bookDeep': {'links': [LS | {'lang': 'es'}, LSEN | {'lang': 'en'}],
  'es': {'title': 'Laudato si’', 'paras': [
   'Laudato si’ es la encíclica del papa Francisco sobre el cuidado de la casa común, firmada el 24 de mayo de 2015. Su título viene del Cántico de las criaturas de San Francisco de Asís: alabado seas, mi Señor.',
   'El Papa empieza mirando lo que le pasa a la tierra: la contaminación, el cambio climático, el problema del agua, la pérdida de biodiversidad y la desigualdad, que hace sufrir sobre todo a los pobres.',
   'Después ofrece la mirada de la fe: el mundo es una creación, un don de Dios, y no una propiedad que podamos usar sin medida. Todo está conectado: Dios, los seres humanos y la tierra.',
   'En el número 98 recuerda que Jesús trabajó con sus manos en Nazaret, en contacto con la materia creada por Dios. Así santificó el trabajo y le dio un valor especial para nuestra maduración.',
   'La encíclica propone una ecología integral, que une el cuidado de la naturaleza con la justicia para los pobres, y pide conversión ecológica: cambiar hábitos, consumir con sobriedad y agradecer.',
   'Termina con dos oraciones, una por nuestra tierra y otra cristiana con la creación. Es una lectura muy adecuada para el día de un campesino que rezaba mientras trabajaba la tierra.',
   'El texto está gratis en la página del Vaticano. El capítulo segundo, sobre el Evangelio de la creación, se lee en media hora.']},
  'en': {'title': 'Laudato si’', 'paras': [
   'Laudato si’ is Pope Francis’s encyclical on care for our common home, signed on May 24, 2015. Its title comes from Saint Francis of Assisi’s Canticle of the Creatures: praised be you, my Lord.',
   'The Pope begins by looking at what is happening to the earth: pollution, climate change, the water problem, the loss of biodiversity and inequality, which makes the poor suffer most of all.',
   'Then he offers the gaze of faith: the world is a creation, a gift of God, and not a property we can use without limit. Everything is connected: God, human beings and the earth.',
   'In number 98 he recalls that Jesus worked with his hands in Nazareth, in contact with the matter God created. In this way he sanctified work and gave it a special value for our growth.',
   'The encyclical proposes an integral ecology, which joins care for nature with justice for the poor, and asks for ecological conversion: changing habits, consuming soberly and giving thanks.',
   'It ends with two prayers, one for our earth and a Christian prayer in union with creation. It is fitting reading for the day of a farmer who prayed while he worked the land.',
   'The text is free on the Vatican website. Chapter two, on the Gospel of creation, takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
