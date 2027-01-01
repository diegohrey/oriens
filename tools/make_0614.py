import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 14 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-14'}
VN = {'label': 'Vatican News · Santos del 14 de junio: San Eliseo, profeta', 'url': 'https://www.vaticannews.va/es/santos/06/14.html'}
FR = {'label': 'Papa Francisco · Ángelus del 19 de febrero de 2017: amad a vuestros enemigos (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/angelus/2017/documents/papa-francesco_angelus_20170219.html'}
FREN = {'label': 'Pope Francis · Angelus, February 19, 2017: love your enemies (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/angelus/2017/documents/papa-francesco_angelus_20170219.html'}

AM = ('Señor Jesús, / hoy nos dices: / habéis oído que se dijo: / ojo por ojo, diente por diente. / Pero yo os digo: / no hagáis frente al que os agravia. / Al contrario, / si uno te abofetea en la mejilla derecha, / preséntale también la otra. / Al que quiera ponerte pleito para quitarte la túnica, / dale también el manto. / A quien te requiera para caminar una milla, / acompáñale dos. / A quien te pide, dale, / y al que te pide prestado, / no lo rehúyas. // '
      'Señor, / es difícil responder al mal con el bien. / Dame hoy un corazón grande y paciente, / como el tuyo, / que sabe perdonar y dar sin medida, / y que no guarda rencor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor da a conocer su victoria. // '
      'Hoy recordamos al profeta Eliseo, / el discípulo de Elías. / Estaba arando con sus bueyes / cuando Elías le echó encima su manto, / y lo dejó todo para seguirlo. / Con la fuerza de Dios curó al leproso Naamán, / que era extranjero, / y Jesús lo recordó en la sinagoga de Nazaret. // '
      'Esta noche, / antes de dormir, / reza por alguien que te ha hecho daño. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: you have heard that it was said: an eye for an eye and a tooth for a tooth. But I say to you: offer no resistance to one who is evil. When someone strikes you on your right cheek, turn the other one to him as well. If anyone wants to go to law with you over your tunic, hand him your cloak as well. Should anyone press you into service for one mile, go with him for two. Give to the one who asks of you, and do not turn your back on one who wants to borrow. '
         'Lord, it is hard to answer evil with good. Give me today a great and patient heart, like yours, that knows how to forgive and give without measure, and holds no grudge. Amen.')

D = {'date': '2027-06-14', 'slug': 'san-eliseo-profeta', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San Eliseo, profeta', 'title': 'El discípulo de Elías', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la XI semana del tiempo ordinario · 2 Cor 6,1-10; Sal 97; Mt 5,38-42',
  'virtue': 'Mansedumbre',
  'gesture': 'Hoy responde con bondad a alguien que te trate mal.',
  'life': ['Eliseo vivió en el reino de Israel en el siglo IX antes de Cristo. Era hijo de Safat, de Abel Mejolá, y trabajaba en el campo de su familia. El primer libro de los Reyes cuenta que estaba arando con doce yuntas de bueyes cuando el profeta Elías pasó y le echó encima su manto.',
           'Eliseo entendió la llamada. Se despidió de sus padres, ofreció sus bueyes y dio de comer a la gente, y siguió a Elías como su servidor. Cuando Elías fue arrebatado al cielo, Eliseo recogió su manto y recibió una doble parte de su espíritu.',
           'Los libros de los Reyes cuentan muchos signos de Eliseo: sanó las aguas de Jericó, multiplicó el aceite de una viuda pobre, devolvió la vida al hijo de una mujer de Sunán, alimentó a cien hombres con veinte panes y curó de la lepra a Naamán, un general sirio.',
           'Jesús lo recordó en la sinagoga de Nazaret: había muchos leprosos en Israel en tiempos de Eliseo, y ninguno fue curado sino Naamán el sirio. Según la tradición, fue sepultado en Samaria.'],
  'facts': ['Elías lo llamó echándole encima su manto.', 'Curó de la lepra a Naamán el sirio.', 'Jesús lo recordó en la sinagoga de Nazaret.'],
  'book': {'title': 'Ángelus sobre el amor a los enemigos', 'author': 'Papa Francisco, 2017', 'quote': 'La venganza nunca es justa.', 'cite': 'Ángelus del 19 de febrero de 2017', 'note': 'El papa Francisco comenta el Evangelio de hoy: poner la otra mejilla y amar a los enemigos.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Eliseo viene del hebreo «Elishá»: Dios es salvación.'},
 'en': {'name': 'Saint Elisha, Prophet', 'title': 'The disciple of Elijah', 'prayer': PR_EN,
  'liturgy': 'Monday of the Eleventh Week in Ordinary Time · 2 Cor 6:1-10; Ps 98; Mt 5:38-42',
  'virtue': 'Meekness',
  'gesture': 'Today answer with kindness someone who treats you badly.',
  'life': ['Elisha lived in the kingdom of Israel in the ninth century before Christ. He was the son of Shaphat, from Abel-meholah, and worked on his family’s land. The first book of Kings tells that he was plowing with twelve yoke of oxen when the prophet Elijah passed by and threw his cloak over him.',
           'Elisha understood the call. He said goodbye to his parents, offered up his oxen and fed the people, and followed Elijah as his servant. When Elijah was taken up to heaven, Elisha picked up his cloak and received a double share of his spirit.',
           'The books of Kings tell of many signs of Elisha: he healed the waters of Jericho, multiplied the oil of a poor widow, restored to life the son of a woman of Shunem, fed a hundred men with twenty loaves, and cured Naaman, a Syrian general, of leprosy.',
           'Jesus recalled him in the synagogue of Nazareth: there were many lepers in Israel in the time of Elisha, and none was cleansed except Naaman the Syrian. According to tradition, he was buried in Samaria.'],
  'facts': ['Elijah called him by throwing his cloak over him.', 'He cured Naaman the Syrian of leprosy.', 'Jesus recalled him in the synagogue of Nazareth.'],
  'book': {'title': 'Angelus on love of enemies', 'author': 'Pope Francis, 2017', 'quote': '', 'cite': '', 'note': 'Pope Francis comments on today’s Gospel: turning the other cheek and loving enemies.'},
  'sources': [FREN],
  'nameNote': 'Elisha comes from the Hebrew “Elisha”: God is salvation.'},
 'short': {
  'it': ('Sant’Eliseo, profeta', 'Il discepolo di Elia', 'Oggi rispondi con bontà a chi ti tratta male.', 'Signore, dammi un cuore grande e paziente. Amen.', 'Guarì Naaman il siro.', 'Mitezza'),
  'pt': ('Santo Eliseu, profeta', 'O discípulo de Elias', 'Hoje responde com bondade a quem te trata mal.', 'Senhor, dá-me um coração grande e paciente. Amém.', 'Curou Naamã, o sírio.', 'Mansidão'),
  'fr': ('Saint Élisée, prophète', 'Le disciple d’Élie', 'Aujourd’hui, réponds avec bonté à qui te traite mal.', 'Seigneur, donne-moi un cœur grand et patient. Amen.', 'Il guérit Naaman le Syrien.', 'Douceur'),
  'de': ('Heiliger Elischa, Prophet', 'Der Jünger des Elija', 'Antworte heute mit Güte dem, der dich schlecht behandelt.', 'Herr, schenke mir ein großes, geduldiges Herz. Amen.', 'Er heilte Naaman den Syrer.', 'Sanftmut'),
  'la': ('Sanctus Eliseus, propheta', 'Discipulus Eliae', 'Hodie benigne responde ei qui te male tractat.', 'Domine, da mihi cor magnum et patiens. Amen.', 'Naaman Syrum sanavit.', 'Mansuetudo')},
 'bookShort': ('Angelus: diligite inimicos', 'Franciscus'),
 'names': {'la': 'Eliseus', 'es': 'Eliseo', 'it': 'Eliseo', 'pt': 'Eliseu', 'fr': 'Élisée', 'en': 'Elisha', 'de': 'Elischa', 'pl': 'Elizeusz', 'tl': 'Eliseo', 'sw': 'Elisha'},
 'feast': k('14 de junio', 'June 14', '14 giugno', '14 de junho', '14 juin', '14. Juni', 'XVIII Kalendas Iulias'),
 'places': [
  {'lat': 32.3500, 'lon': 35.5500, 'year': '-850', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Abel Mejolá, valle del Jordán', 'Donde Elías lo llamó mientras araba.'), ('en', 'Abel-meholah, Jordan valley', 'Where Elijah called him while he was plowing.'), ('it', 'Abel-Mecola', 'La chiamata.'), ('pt', 'Abel-Meolá', 'O chamado.'), ('fr', 'Abel-Mehola', 'L’appel.'), ('de', 'Abel-Mehola', 'Die Berufung.'), ('la', 'Abelmeula', 'Vocatio.')]}},
  {'lat': 32.2800, 'lon': 35.1950, 'year': '-790', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Samaria (Sebastia)', 'Según la tradición, lugar de su sepulcro.'), ('en', 'Samaria (Sebastia)', 'According to tradition, place of his tomb.'), ('it', 'Samaria', 'Sepolcro.'), ('pt', 'Samaria', 'Sepulcro.'), ('fr', 'Samarie', 'Tombeau.'), ('de', 'Samaria', 'Grab.'), ('la', 'Samaria', 'Sepulcrum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Eliseo', 'lead': '«Diliges Dominum», de William Byrd, «amarás al Señor tu Dios y a tu prójimo como a ti mismo»; «God so loved the world», de John Stainer, «tanto amó Dios al mundo», y «Ubi caritas» de Taizé, «donde hay caridad y amor, allí está Dios».'},
                'en': {'title': 'Music for Saint Elisha', 'lead': 'William Byrd’s “Diliges Dominum,” “you shall love the Lord your God and your neighbor as yourself”; John Stainer’s “God so loved the world”; and Taizé’s “Ubi caritas,” “where charity and love are, God is there.”'}},
 'hymns': [
  {'title': 'Diliges Dominum · Byrd', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Amarás al Señor tu Dios y a tu prójimo como a ti mismo»: el centro de la ley.', '“You shall love the Lord your God and your neighbor as yourself”: the heart of the law.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=LMnRccu31Xw')]},
  {'title': 'God so loved the world · Stainer', 'lang': 'en', 'sub': k('De «La Crucifixión»', 'From “The Crucifixion”', 'Da «La Crocifissione»', 'De «A Crucificação»', 'De « La Crucifixion »', 'Aus „The Crucifixion“', 'Ex «Crucifixione»'),
   'note': k('«Tanto amó Dios al mundo que entregó a su Hijo»: el amor que responde al mal con el bien.', '“God so loved the world that he gave his only Son”: the love that answers evil with good.', '', '', '', '', ''),
   'listen': [listen('Coro de la Basílica del Santuario Nacional', 'choir', 'https://www.youtube.com/watch?v=0RkDG11kOU8')]},
  {'title': 'Ubi caritas · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Canticum'),
   'note': k('«Donde hay caridad y amor, allí está Dios».', '“Where charity and love are, God is there.”', '', '', '', '', ''),
   'listen': [listen('Notre Dame Newman Centre', 'choir', 'https://www.youtube.com/watch?v=4KtCBx3sTrs')]}],
 'playlistLabel': k('San Eliseo: escucha las tres piezas seguidas', 'Saint Elisha: play all three pieces', 'Sant’Eliseo: ascolta tutti i brani', 'Santo Eliseu: ouve todas as peças', 'Saint Élisée : écoute les trois pièces', 'Hl. Elischa: alle Stücke anhören', 'S. Eliseus: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Ángelus sobre el amor a los enemigos', 'paras': [
   'El 19 de febrero de 2017, en el Ángelus, el papa Francisco comentó el Evangelio en que Jesús enseña a no responder al mal con el mal y a amar a los enemigos.',
   'Explica que Jesús cambia la vieja ley del ojo por ojo, que buscaba limitar la venganza, por una ley nueva: responder al mal con el bien, y así romper la cadena de la violencia.',
   'Distingue entre justicia y venganza. Buscar la justicia es un deber, pero la venganza nunca es justa, y la represalia nunca resuelve los conflictos.',
   'Dice que amar a los enemigos no significa aprobar el mal que hacen, sino mirarlos con la mirada del Padre, que hace salir su sol sobre buenos y malos.',
   'Recuerda que los enemigos no están solo lejos: a veces son personas de la propia familia o del trabajo que nos hieren, y también por ellas hay que rezar.',
   'Después del Ángelus, rezó por las víctimas de la violencia en el Congo, sobre todo por los niños obligados a ser soldados, y por las víctimas del terrorismo.',
   'El texto está gratis en la página del Vaticano y se lee en cinco minutos.']},
  'en': {'title': 'Angelus on love of enemies', 'paras': [
   'On February 19, 2017, at the Angelus, Pope Francis commented on the Gospel in which Jesus teaches not to answer evil with evil and to love one’s enemies.',
   'He explains that Jesus replaces the old law of an eye for an eye, which sought to limit revenge, with a new law: to answer evil with good, and so break the chain of violence.',
   'He distinguishes between justice and revenge. Seeking justice is a duty, but revenge is never just, and retaliation never resolves conflicts.',
   'He says that loving enemies does not mean approving the evil they do, but looking at them with the eyes of the Father, who makes his sun rise on the good and the bad.',
   'He recalls that enemies are not only far away: sometimes they are people in our own family or at work who hurt us, and we must pray for them too.',
   'After the Angelus, he prayed for the victims of violence in the Congo, especially children forced to be soldiers, and for the victims of terrorism.',
   'The text is free on the Vatican website and takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
