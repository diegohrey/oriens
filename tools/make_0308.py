import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 8 de marzo de 2027: lunes de la IV semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-08'}
VN = {'label': 'Vatican News · San Juan de Dios, 8 de marzo', 'url': 'https://www.vaticannews.va/es/santos/03/08.html'}
CE = {'label': 'Catholic Encyclopedia · St. John of God (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/08472c.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. John of God (New Advent)', 'url': CE['url']}
FT = {'label': 'Francisco · Fratelli tutti, encíclica sobre la fraternidad y la amistad social, 3 de octubre de 2020 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20201003_enciclica-fratelli-tutti.html'}
FTEN = {'label': 'Francis · Fratelli tutti, encyclical on fraternity and social friendship, October 3, 2020 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/encyclicals/documents/papa-francesco_20201003_enciclica-fratelli-tutti.html'}

AM = ('San Juan de Dios, / fuiste pastor, soldado y vendedor de libros, / hasta que en Granada / un sermón de San Juan de Ávila / te cambió el corazón. // '
      'Lo diste todo, / y muchos te tomaron por loco. / Pero encontraste tu camino: / alquilaste una casa / y recibiste en ella a los enfermos y a los pobres / que nadie quería atender. // '
      'Hoy Jesús le dice a un padre angustiado: / vete, tu hijo está vivo. / Y el hombre creyó en su palabra. // '
      'Señor, / danos manos como las de Juan de Dios / para cuidar a los enfermos, / y un corazón que crea en tu palabra. // '
      'San Juan de Dios, / ruega por los enfermos / y por quienes los cuidan. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / has cambiado mi llanto en danza. / Señor, Dios mío, / te daré gracias por siempre. / Por la tarde nos visita el llanto, / por la mañana, la alegría. // '
      'Esta noche, / antes de dormir, / reza por un enfermo que conozcas, / por su nombre, / y por las enfermeras, los médicos / y las familias que velan esta noche / junto a una cama. / Que el Señor les dé descanso / y fuerzas para mañana. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Saint John of God, you were a shepherd, a soldier and a bookseller, until in Granada a sermon by Saint John of Avila changed your heart. You gave everything away, and many took you for a madman. But you found your path: you rented a house and took in the sick and the poor no one wanted to care for. '
         'Today Jesus tells an anxious father: go, your son will live. And the man believed his word. Lord, give us hands like John of God’s to care for the sick, and a heart that believes your word. Saint John of God, pray for the sick and for those who care for them. Amen.')

D = {'date': '2027-03-08', 'slug': 'san-juan-de-dios', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Juan de Dios', 'title': 'Patrono de los enfermos y de los hospitales', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la IV semana de Cuaresma · Conmemoración de San Juan de Dios, religioso · Is 65,17-21; Sal 30; Jn 4,43-54',
  'virtue': 'La caridad con los enfermos',
  'gesture': 'Hoy llama o visita a alguien que esté enfermo.',
  'life': ['Juan Ciudad nació en Montemor-o-Novo, en Portugal, en 1495. Muy joven llegó a España, y cerca de Oropesa trabajó como pastor. Para evitar un matrimonio que le querían imponer, se alistó en el ejército del emperador Carlos V.',
           'Después volvió a ser pastor cerca de Sevilla, quiso ir a África a ayudar a los cristianos cautivos, y en Gibraltar vendió libros y estampas religiosas casi sin ganar nada. Hacia 1537 se estableció en Granada.',
           'Allí lo conmovió la predicación de San Juan de Ávila. Repartió todo lo que tenía y lloraba en público sus pecados, tanto que muchos lo tomaron por loco. Descubrió entonces su vocación: alquiló una casa y empezó a recibir a enfermos y pobres. Según la tradición, el obispo de Tuy le dio el nombre de Juan de Dios y le hizo un hábito para que dejara de regalar su capa.',
           'Su última enfermedad empezó cuando intentó salvar a un joven que se ahogaba en el río. Partió al cielo en Granada el 8 de marzo de 1550. Fue canonizado en 1690, y León XIII lo nombró patrono de los hospitales y de los enfermos. Sus seguidores forman la Orden Hospitalaria de San Juan de Dios.'],
  'facts': ['Lo inspiró un sermón de San Juan de Ávila.', 'Fundó en Granada una casa para enfermos y pobres.', 'León XIII lo nombró patrono de los hospitales.'],
  'book': {'title': 'Fratelli tutti', 'author': 'Francisco, 2020', 'quote': 'La vida no es tiempo que pasa, sino tiempo de encuentro.', 'cite': 'Fratelli tutti, capítulo II', 'note': 'La encíclica del papa Francisco sobre la fraternidad, con un capítulo entero sobre el buen samaritano.'},
  'sources': [EV, VN, CE, FT],
  'nameNote': '«Juan» viene del hebreo y significa «Dios es misericordioso». A él lo llamaron «de Dios» por su caridad.'},
 'en': {'name': 'Saint John of God', 'title': 'Patron of the sick and of hospitals', 'prayer': PR_EN,
  'liturgy': 'Monday of the Fourth Week of Lent · Commemoration of Saint John of God, religious · Is 65:17-21; Ps 30; Jn 4:43-54',
  'virtue': 'Charity toward the sick',
  'gesture': 'Today call or visit someone who is ill.',
  'life': ['João Cidade was born in Montemor-o-Novo, in Portugal, in 1495. Very young he came to Spain, and near Oropesa he worked as a shepherd. To avoid a marriage that was being pressed on him, he enlisted in the army of Emperor Charles V.',
           'Later he went back to shepherding near Seville, wanted to go to Africa to help Christian captives, and in Gibraltar sold religious books and pictures for almost no profit. Around 1537 he settled in Granada.',
           'There he was moved by the preaching of Saint John of Avila. He gave away all he had and lamented his sins in public, so much that many took him for a madman. He then discovered his vocation: he rented a house and began to take in the sick and the poor. According to tradition, the bishop of Tuy gave him the name John of God and had a habit made for him so he would stop giving away his cloak.',
           'His last illness began when he tried to save a young man drowning in the river. He went to heaven in Granada on March 8, 1550. He was canonized in 1690, and Leo XIII named him patron of hospitals and the sick. His followers form the Hospitaller Order of Saint John of God.'],
  'facts': ['A sermon by Saint John of Avila inspired him.', 'He founded in Granada a house for the sick and the poor.', 'Leo XIII named him patron of hospitals.'],
  'book': {'title': 'Fratelli tutti', 'author': 'Francis, 2020', 'quote': '', 'cite': '', 'note': 'Pope Francis’s encyclical on fraternity, with a whole chapter on the Good Samaritan.'},
  'sources': [CEEN, FTEN],
  'nameNote': '“John” comes from Hebrew and means “God is merciful.” He was called “of God” for his charity.'},
 'short': {
  'it': ('San Giovanni di Dio', 'Patrono dei malati e degli ospedali', 'Oggi chiama o visita qualcuno che è malato.', 'San Giovanni di Dio, prega per i malati. Amen.', 'Accolse in casa i malati e i poveri.', 'La carità verso i malati'),
  'pt': ('São João de Deus', 'Padroeiro dos doentes e dos hospitais', 'Hoje telefona ou visita alguém doente.', 'São João de Deus, rogai pelos doentes. Amém.', 'Acolheu em casa os doentes e os pobres.', 'A caridade com os doentes'),
  'fr': ('Saint Jean de Dieu', 'Patron des malades et des hôpitaux', 'Aujourd’hui, appelle ou visite un malade.', 'Saint Jean de Dieu, prie pour les malades. Amen.', 'Il accueillit chez lui malades et pauvres.', 'La charité envers les malades'),
  'de': ('Heiliger Johannes von Gott', 'Patron der Kranken und der Krankenhäuser', 'Ruf heute einen Kranken an oder besuche ihn.', 'Heiliger Johannes von Gott, bitte für die Kranken. Amen.', 'Er nahm Kranke und Arme bei sich auf.', 'Liebe zu den Kranken'),
  'la': ('Sanctus Ioannes a Deo', 'Patronus aegrotorum et hospitalium', 'Hodie aegrotum voca aut visita.', 'Sancte Ioannes a Deo, ora pro aegrotis. Amen.', 'Aegrotos et pauperes domi recepit.', 'Caritas erga aegrotos')},
 'bookShort': ('Fratelli tutti', 'Franciscus'),
 'names': {'la': 'Ioannes', 'es': 'Juan', 'it': 'Giovanni', 'pt': 'João', 'fr': 'Jean', 'en': 'John', 'de': 'Johannes', 'pl': 'Jan', 'tl': 'Juan', 'sw': 'Yohane'},
 'feast': k('8 de marzo', 'March 8', '8 marzo', '8 de março', '8 mars', '8. März', 'VIII Idus Martias'),
 'places': [
  {'lat': 38.6450, 'lon': -8.2160, 'year': '1495', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Montemor-o-Novo', 'Allí nació.'), ('en', 'Montemor-o-Novo', 'He was born here.'), ('it', 'Montemor-o-Novo', 'Nascita.'), ('pt', 'Montemor-o-Novo', 'Nascimento.'), ('fr', 'Montemor-o-Novo', 'Naissance.'), ('de', 'Montemor-o-Novo', 'Geburtsort.'), ('la', 'Montemor-o-Novo', 'Natus.')]}},
  {'lat': 37.1773, 'lon': -3.5986, 'year': '1550', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Granada', 'Su casa para enfermos y pobres.'), ('en', 'Granada', 'His house for the sick and the poor.'), ('it', 'Granada', 'La casa per i malati.'), ('pt', 'Granada', 'A casa para os doentes.'), ('fr', 'Grenade', 'La maison des malades.'), ('de', 'Granada', 'Haus für Kranke.'), ('la', 'Granata', 'Domus aegrotorum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan de Dios', 'lead': 'El salmo 30 del día, «Exaltabo te, Domine», en la polifonía de Orlando di Lasso, el espiritual «There is a balm in Gilead», sobre el bálsamo que cura, y un motete mariano de Francisco Guerrero, el maestro andaluz de su tiempo.'},
                'en': {'title': 'Music for Saint John of God', 'lead': 'The day’s Psalm 30, “Exaltabo te, Domine,” in Orlando di Lasso’s polyphony, the spiritual “There is a balm in Gilead,” on the balm that heals, and a Marian motet by Francisco Guerrero, the Andalusian master of his time.'}},
 'hymns': [
  {'title': 'Exaltabo te, Domine · Lasso', 'lang': 'la', 'sub': k('Motete sobre el salmo 30', 'Motet on Psalm 30', 'Mottetto sul Salmo 30', 'Motete sobre o Salmo 30', 'Motet sur le psaume 30', 'Motette über Psalm 30', 'Motectum'),
   'note': k('«Te ensalzaré, Señor, porque me has librado»: el salmo responsorial de hoy, que canta el llanto cambiado en danza.', '“I will extol you, Lord, for you have raised me up”: today’s responsorial psalm, which sings of mourning turned into dancing.', '', '', '', '', ''),
   'listen': [listen('Vox Luminis', 'polyphony', 'https://www.youtube.com/watch?v=ZCkjofDqQs0')]},
  {'title': 'There is a balm in Gilead', 'lang': 'en', 'sub': k('Espiritual afroamericano', 'African American spiritual', 'Spiritual afroamericano', 'Espiritual afro-americano', 'Negro spiritual', 'Spiritual', 'Canticum spirituale'),
   'note': k('«Hay un bálsamo en Galaad que sana el alma herida»: un canto de consuelo para los enfermos que Juan de Dios recogía.', '“There is a balm in Gilead to make the wounded whole”: a song of comfort for the sick John of God took in.', '', '', '', '', ''),
   'listen': [listen('Houston Chamber Choir', 'choir', 'https://www.youtube.com/watch?v=P-43jV8mmLY')]},
  {'title': 'Ave virgo sanctissima · Guerrero', 'lang': 'la', 'sub': k('Motete mariano del Siglo de Oro español', 'Marian motet of the Spanish Golden Age', 'Mottetto mariano', 'Motete mariano', 'Motet marial', 'Marienmotette', 'Motectum Marianum'),
   'note': k('La música de Francisco Guerrero, sevillano, que creció en la Andalucía donde Juan de Dios cuidaba a los pobres.', 'The music of Francisco Guerrero of Seville, who grew up in the Andalusia where John of God cared for the poor.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=c4gVwWWq7Ok')]}],
 'playlistLabel': k('San Juan de Dios: escucha las tres piezas seguidas', 'Saint John of God: play all three pieces', 'San Giovanni di Dio: ascolta tutti i brani', 'São João de Deus: ouve todas as peças', 'Saint Jean de Dieu : écoute les trois pièces', 'Heiliger Johannes von Gott: alle Stücke anhören', 'Sanctus Ioannes a Deo: omnia audi'),
 'bookDeep': {'links': [FT | {'lang': 'es'}, FTEN | {'lang': 'en'}],
  'es': {'title': 'Fratelli tutti', 'paras': [
   'El 3 de octubre de 2020, en Asís, el papa Francisco firmó Fratelli tutti, una encíclica sobre la fraternidad y la amistad social. El título viene de San Francisco de Asís, que así se dirigía a todos los hermanos y hermanas.',
   'El primer capítulo, «Las sombras de un mundo cerrado», describe lo que nos separa: la indiferencia, el descarte de los más frágiles, la soledad de muchos.',
   'El segundo capítulo, «Un extraño en el camino», es una larga meditación sobre la parábola del buen samaritano. El Papa invita a no preguntarse quién está cerca de mí, sino a hacerse uno mismo cercano de quien sufre.',
   'Los capítulos siguientes hablan de un mundo abierto, de un corazón abierto a todos, de la política al servicio del bien común, del diálogo y de los caminos de reencuentro.',
   'El último capítulo habla de las religiones al servicio de la fraternidad, y la encíclica termina con dos oraciones.',
   'San Juan de Dios fue un buen samaritano de verdad: se detuvo ante los enfermos que todos dejaban al borde del camino y los llevó a su casa.',
   'El texto está gratis en la página del Vaticano. El capítulo del buen samaritano se lee en media hora.']},
  'en': {'title': 'Fratelli tutti', 'paras': [
   'On October 3, 2020, in Assisi, Pope Francis signed Fratelli tutti, an encyclical on fraternity and social friendship. The title comes from Saint Francis of Assisi, who addressed all his brothers and sisters this way.',
   'The first chapter, “Dark clouds over a closed world,” describes what divides us: indifference, the discarding of the most fragile, the loneliness of many.',
   'The second chapter, “A stranger on the road,” is a long meditation on the parable of the Good Samaritan. The Pope invites us not to ask who is near me, but to make ourselves neighbors to those who suffer.',
   'The following chapters speak of an open world, a heart open to all, politics at the service of the common good, dialogue and paths of renewed encounter.',
   'The last chapter speaks of religions at the service of fraternity, and the encyclical ends with two prayers.',
   'Saint John of God was a true Good Samaritan: he stopped before the sick everyone left by the roadside and took them into his house.',
   'The text is free on the Vatican website, in English and Spanish. The chapter on the Good Samaritan can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
