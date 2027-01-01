import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 8 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-08'}
VN = {'label': 'Vatican News · Santos del 8 de junio: San Medardo, obispo', 'url': 'https://www.vaticannews.va/es/santos/06/08.html'}
FR = {'label': 'Papa Francisco · Ángelus del 5 de febrero de 2017: sal de la tierra y luz del mundo (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/angelus/2017/documents/papa-francesco_angelus_20170205.html'}
FREN = {'label': 'Pope Francis · Angelus, February 5, 2017: salt of the earth and light of the world (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/angelus/2017/documents/papa-francesco_angelus_20170205.html'}

AM = ('Señor Jesús, / hoy nos dices: / vosotros sois la sal de la tierra. / Pero si la sal se vuelve sosa, / ¿con qué se salará? / Vosotros sois la luz del mundo. / No se puede ocultar una ciudad puesta en lo alto de un monte, / ni se enciende una lámpara para meterla debajo de un cajón, / sino para ponerla en el candelero, / y que alumbre a todos los de casa. / Brille así vuestra luz delante de los hombres, / para que vean vuestras buenas obras / y den gloria a vuestro Padre que está en los cielos. // '
      'Señor, / que hoy mis obras alumbren a alguien / y le hablen de ti sin palabras, / con sencillez y alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / haz brillar tu rostro sobre tu siervo. // '
      'Hoy recordamos a San Medardo, / un obispo del norte de Francia / que vivió hace casi mil quinientos años. / Era generoso con los pobres / y, según la tradición, perdonaba incluso a los que le robaban. / En su pueblo natal, cuentan, / premiaba cada año con una corona de rosas / a la joven más buena. // '
      'Esta noche, / antes de dormir, / da gracias por la luz que Dios puso en tu día. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: you are the salt of the earth. But if salt loses its taste, with what can it be seasoned? You are the light of the world. A city set on a mountain cannot be hidden, nor do people light a lamp and put it under a bushel basket, but on a lampstand, where it gives light to all in the house. Just so, your light must shine before others, that they may see your good deeds and glorify your heavenly Father. '
         'Lord, may my deeds today give light to someone and speak to them of you without words, with simplicity and joy. Amen.')

D = {'date': '2027-06-08', 'slug': 'san-medardo', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Medardo, obispo', 'title': 'El obispo generoso de Picardía', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la X semana del tiempo ordinario · 2 Cor 1,18-22; Sal 118; Mt 5,13-16',
  'virtue': 'Generosidad',
  'gesture': 'Hoy haz una obra buena sin que nadie lo sepa.',
  'life': ['Medardo nació en el siglo V en Salency, en Picardía, en el norte de la actual Francia, en una familia noble. Su padre era franco y su madre galorromana, y desde niño, según la tradición, compartía lo que tenía con los pobres.',
           'Fue ordenado sacerdote y después obispo de Vermand, y trasladó su sede a Noyon, una ciudad mejor protegida. Más tarde le confiaron también la diócesis de Tournai, y recorrió esos territorios predicando a los pueblos francos, muchos de ellos todavía paganos.',
           'Según la tradición, consagró a Santa Radegunda, la reina que dejó la corte para servir a Dios. Cuentan también que perdonaba a los ladrones que le robaban, y que en Salency instituyó un premio: una corona de rosas para la joven más virtuosa del pueblo.',
           'Partió a la casa del Padre en el siglo VI, muy anciano. En Francia su fiesta es tan popular que un refrán dice que, si llueve el día de San Medardo, lloverá cuarenta días.'],
  'facts': ['Fue obispo de Noyon y de Tournai, en el norte de Francia.', 'Según la tradición, consagró a Santa Radegunda.', 'Cuentan que premiaba a la joven más buena con una corona de rosas.'],
  'book': {'title': 'Ángelus sobre la sal y la luz', 'author': 'Papa Francisco, 2017', 'quote': 'Jesús nos invita a ser un reflejo de su luz, a través del testimonio de las buenas obras.', 'cite': 'Ángelus del 5 de febrero de 2017', 'note': 'El papa Francisco comenta el Evangelio de hoy: ser sal de la tierra y luz del mundo.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Medardo viene del germánico: «fuerte en el poder» o «valiente y firme».'},
 'en': {'name': 'Saint Medard, Bishop', 'title': 'The generous bishop of Picardy', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Tenth Week in Ordinary Time · 2 Cor 1:18-22; Ps 119; Mt 5:13-16',
  'virtue': 'Generosity',
  'gesture': 'Today do a good deed without anyone knowing.',
  'life': ['Medard was born in the fifth century at Salency, in Picardy, in the north of today’s France, into a noble family. His father was a Frank and his mother Gallo-Roman, and from childhood, according to tradition, he shared what he had with the poor.',
           'He was ordained a priest and then bishop of Vermand, and moved his see to Noyon, a better protected city. Later the diocese of Tournai was also entrusted to him, and he traveled through those lands preaching to the Frankish peoples, many of them still pagan.',
           'According to tradition, he consecrated Saint Radegund, the queen who left the court to serve God. It is also told that he forgave the thieves who robbed him, and that at Salency he founded a prize: a crown of roses for the most virtuous young woman of the village.',
           'He went home to the Father in the sixth century, at a great age. In France his feast is so popular that a saying goes that if it rains on Saint Medard’s day, it will rain for forty days.'],
  'facts': ['He was bishop of Noyon and Tournai, in northern France.', 'According to tradition, he consecrated Saint Radegund.', 'It is told that he crowned the best young woman with roses.'],
  'book': {'title': 'Angelus on salt and light', 'author': 'Pope Francis, 2017', 'quote': '', 'cite': '', 'note': 'Pope Francis comments on today’s Gospel: being salt of the earth and light of the world.'},
  'sources': [FREN],
  'nameNote': 'Medard comes from Germanic roots: “strong in power” or “brave and firm.”'},
 'short': {
  'it': ('San Medardo, vescovo', 'Il vescovo generoso della Piccardia', 'Oggi fa’ un’opera buona senza che nessuno lo sappia.', 'Signore, che le mie opere parlino di te. Amen.', 'Vescovo di Noyon.', 'Generosità'),
  'pt': ('São Medardo, bispo', 'O bispo generoso da Picardia', 'Hoje faz uma boa obra sem que ninguém saiba.', 'Senhor, que as minhas obras falem de ti. Amém.', 'Bispo de Noyon.', 'Generosidade'),
  'fr': ('Saint Médard, évêque', 'Le généreux évêque de Picardie', 'Aujourd’hui, fais une bonne action sans que personne le sache.', 'Seigneur, que mes œuvres parlent de toi. Amen.', 'Évêque de Noyon.', 'Générosité'),
  'de': ('Heiliger Medardus, Bischof', 'Der großherzige Bischof der Picardie', 'Tu heute Gutes, ohne dass es jemand weiß.', 'Herr, lass meine Werke von dir sprechen. Amen.', 'Bischof von Noyon.', 'Großherzigkeit'),
  'la': ('Sanctus Medardus, episcopus', 'Episcopus liberalis', 'Hodie bonum opus occulte fac.', 'Domine, opera mea de te loquantur. Amen.', 'Episcopus Noviomensis.', 'Liberalitas')},
 'bookShort': ('Angelus: sal et lux', 'Franciscus'),
 'names': {'la': 'Medardus', 'es': 'Medardo', 'it': 'Medardo', 'pt': 'Medardo', 'fr': 'Médard', 'en': 'Medard', 'de': 'Medardus', 'pl': 'Medard', 'tl': 'Medardo', 'sw': 'Medardo'},
 'feast': k('8 de junio', 'June 8', '8 giugno', '8 de junho', '8 juin', '8. Juni', 'VI Idus Iunias'),
 'places': [
  {'lat': 49.5817, 'lon': 2.9997, 'year': '530', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Noyon, Francia', 'Su sede episcopal.'), ('en', 'Noyon, France', 'His episcopal see.'), ('it', 'Noyon, Francia', 'Sede episcopale.'), ('pt', 'Noyon, França', 'Sede episcopal.'), ('fr', 'Noyon, France', 'Siège épiscopal.'), ('de', 'Noyon, Frankreich', 'Bischofssitz.'), ('la', 'Noviomagus', 'Sedes.')]}},
  {'lat': 49.7833, 'lon': 3.3333, 'year': '470', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Salency, Picardía', 'Su pueblo natal y la fiesta de las rosas.'), ('en', 'Salency, Picardy', 'His native village and the feast of roses.'), ('it', 'Salency', 'Paese natale.'), ('pt', 'Salency', 'Terra natal.'), ('fr', 'Salency', 'Village natal, la rosière.'), ('de', 'Salency', 'Geburtsort.'), ('la', 'Salenciacum', 'Patria.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Medardo', 'lead': '«Thy word is a lantern», de Purcell, «tu palabra es lámpara para mis pasos», con el salmo de hoy; «The Lord is my light», de John Rutter, y «Lumen ad revelationem gentium», «luz para alumbrar a las naciones».'},
                'en': {'title': 'Music for Saint Medard', 'lead': 'Purcell’s “Thy word is a lantern,” with today’s psalm; John Rutter’s “The Lord is my light”; and “Lumen ad revelationem gentium,” “a light to enlighten the nations.”'}},
 'hymns': [
  {'title': 'Thy word is a lantern · Purcell', 'lang': 'en', 'sub': k('Anthem inglés', 'English anthem', 'Anthem inglese', 'Anthem inglês', 'Anthem anglais', 'Englisches Anthem', 'Anthema'),
   'note': k('«Tu palabra es lámpara para mis pasos, luz en mi sendero»: del salmo 118, el de hoy.', '“Thy word is a lantern unto my feet, and a light unto my path”: from Psalm 119, today’s psalm.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral de Guildford, Barry Rose', 'choir', 'https://www.youtube.com/watch?v=vmAZ_WJ6DPc')]},
  {'title': 'The Lord is my light · Rutter', 'lang': 'en', 'sub': k('Salmo 26', 'Psalm 27', 'Salmo 26', 'Salmo 26', 'Psaume 26', 'Psalm 27', 'Psalmus XXVI'),
   'note': k('«El Señor es mi luz y mi salvación»: la luz que el cristiano refleja.', '“The Lord is my light and my salvation”: the light the Christian reflects.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=1KXsmd4a2Bs')]},
  {'title': 'Lumen ad revelationem gentium', 'lang': 'la', 'sub': k('Antífona', 'Antiphon', 'Antifona', 'Antífona', 'Antienne', 'Antiphon', 'Antiphona'),
   'note': k('«Luz para alumbrar a las naciones»: la luz de Cristo que ilumina a todos.', '“A light to enlighten the nations”: the light of Christ that shines on all.', '', '', '', '', ''),
   'listen': [listen('Margot Kalse', 'chant', 'https://www.youtube.com/watch?v=a59bGYOnD1w')]}],
 'playlistLabel': k('San Medardo: escucha las tres piezas seguidas', 'Saint Medard: play all three pieces', 'San Medardo: ascolta tutti i brani', 'São Medardo: ouve todas as peças', 'Saint Médard : écoute les trois pièces', 'Hl. Medardus: alle Stücke anhören', 'S. Medardus: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Ángelus sobre la sal y la luz', 'paras': [
   'El 5 de febrero de 2017, en el Ángelus de la plaza de San Pedro, el papa Francisco comentó el Evangelio en que Jesús dice a sus discípulos: vosotros sois la sal de la tierra y la luz del mundo.',
   'Empieza por la luz. Jesús es la luz del mundo, y nos invita a ser un reflejo de su luz a través del testimonio de las buenas obras, más que con palabras.',
   'Explica que la fe es un don que no podemos guardar solo para nosotros: una lámpara se enciende para alumbrar a los demás.',
   'Después habla de la sal, que da sabor a la comida y la preserva de corromperse. Así el cristiano da sabor a la vida y ayuda a cuidar a la comunidad.',
   'Advierte contra lo que le quita sabor a la sal: el egoísmo, la envidia y las habladurías, que dañan la vida de la parroquia y de la familia.',
   'Termina pidiendo comunidades acogedoras, solidarias y reconciliadas, y una conversión de cada día para no dejarse llevar por el espíritu del mundo.',
   'El texto está gratis en la página del Vaticano y se lee en cinco minutos.']},
  'en': {'title': 'Angelus on salt and light', 'paras': [
   'On February 5, 2017, at the Angelus in Saint Peter’s Square, Pope Francis commented on the Gospel in which Jesus tells his disciples: you are the salt of the earth and the light of the world.',
   'He begins with light. Jesus is the light of the world, and he invites us to be a reflection of his light through the witness of good works, more than with words.',
   'He explains that faith is a gift we cannot keep only for ourselves: a lamp is lit to give light to others.',
   'Then he speaks of salt, which gives flavor to food and keeps it from spoiling. In the same way the Christian gives flavor to life and helps care for the community.',
   'He warns against what makes salt lose its taste: selfishness, envy and gossip, which harm the life of the parish and the family.',
   'He ends by asking for welcoming, supportive and reconciled communities, and for a daily conversion so as not to be carried along by the spirit of the world.',
   'The text is free on the Vatican website and takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
