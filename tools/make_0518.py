import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 18 de mayo de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-18'}
VN = {'label': 'Vatican News · Santos del 18 de mayo: San Juan I, papa y mártir', 'url': 'https://www.vaticannews.va/es/santos/05/18.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 12 de marzo de 2008: Boecio y Casiodoro (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080312.html'}
BXEN = {'label': 'Benedict XVI · General Audience, March 12, 2008: Boethius and Cassiodorus (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2008/documents/hf_ben-xvi_aud_20080312.html'}

AM = ('Señor Jesús, / hoy vuelve el tiempo ordinario, / y la Palabra nos dice: / hijo mío, si te acercas a servir al Señor, / prepárate para la prueba. / Mantén firme el corazón, sé valiente, / y no te asustes en el momento de la desgracia. / Pégate al Señor y no te separes de él. // '
      'Y tú, en el camino, / preguntaste a tus discípulos de qué discutían, / y ellos callaron, / porque habían discutido quién era el más importante. / Entonces te sentaste y les dijiste: / quien quiera ser el primero, / que sea el último de todos / y el servidor de todos. / Y abrazaste a un niño. // '
      'Señor, / hazme servidor de los demás, / y dame un corazón sencillo como el de un niño. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / encomienda tu camino al Señor, / y él actuará. // '
      'Hoy recordamos a San Juan primero, papa. / Viajó a Constantinopla para defender a los cristianos, / y al volver, el rey de los godos lo puso en prisión en Rávena. / Allí dio la vida por la Iglesia, / fiel hasta el final. // '
      'Esta noche, / antes de dormir, / reza por el papa y por los cristianos perseguidos. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today Ordinary Time returns, and the Word tells us: my child, when you come to serve the Lord, prepare yourself for trials. Be sincere of heart and steadfast, and do not be disturbed in time of adversity. Cling to him, do not leave him. '
         'And you, on the way, asked your disciples what they were arguing about, and they remained silent, for they had been discussing who was the greatest. Then you sat down and said to them: if anyone wishes to be first, he shall be the last of all and the servant of all. And you embraced a child. Lord, make me a servant of others, and give me a simple heart like a child’s. Amen.')

D = {'date': '2027-05-18', 'slug': 'san-juan-i-papa', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Juan I, papa y mártir', 'title': 'El papa que viajó a Constantinopla', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la VII semana del tiempo ordinario · Eclo 2,1-11; Sal 36; Mc 9,30-37',
  'virtue': 'Fortaleza',
  'gesture': 'Hoy sirve a alguien sin esperar nada a cambio.',
  'life': ['Juan nació en la Toscana, en Italia, a finales del siglo V. Fue elegido papa en el año 523, cuando Italia estaba gobernada por Teodorico, rey de los ostrogodos, que era cristiano arriano.',
           'En Constantinopla, el emperador Justino había tomado medidas duras contra los arrianos. Teodorico obligó al papa a viajar a Oriente para pedir al emperador que las suavizara. Juan fue el primer papa que visitó Constantinopla, donde lo recibieron con grandes honores.',
           'El papa no consiguió todo lo que el rey quería. Al volver a Italia, en el año 526, Teodorico lo hizo encarcelar en Rávena, y allí, agotado por los malos tratos, entregó su vida. Dos años antes, el mismo rey había hecho ejecutar al filósofo cristiano Boecio.',
           'Su cuerpo fue llevado a Roma y sepultado en la basílica de San Pedro. La Iglesia lo venera como mártir, fiel a Cristo y a su misión de pastor hasta el final.'],
  'facts': ['Fue papa entre los años 523 y 526.', 'Fue el primer papa que visitó Constantinopla.', 'El rey Teodorico lo encarceló en Rávena.'],
  'book': {'title': 'Boecio y Casiodoro', 'author': 'Benedicto XVI, 2008', 'quote': 'Nos enseña que no gobierna el hado, sino la Providencia, la cual tiene un rostro.', 'cite': 'Audiencia general del 12 de marzo de 2008', 'note': 'La catequesis de Benedicto XVI sobre dos cristianos de los tiempos de Teodorico, como San Juan I: Boecio, que escribió en la cárcel, y Casiodoro.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Juan viene del hebreo «Yohanán»: Dios es misericordioso.'},
 'en': {'name': 'Saint John I, Pope and Martyr', 'title': 'The pope who traveled to Constantinople', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Seventh Week in Ordinary Time · Sir 2:1-11; Ps 37; Mk 9:30-37',
  'virtue': 'Fortitude',
  'gesture': 'Today serve someone without expecting anything in return.',
  'life': ['John was born in Tuscany, in Italy, at the end of the fifth century. He was elected pope in 523, when Italy was ruled by Theodoric, king of the Ostrogoths, an Arian Christian.',
           'In Constantinople, the emperor Justin had taken harsh measures against the Arians. Theodoric forced the pope to travel East to ask the emperor to soften them. John was the first pope to visit Constantinople, where he was received with great honors.',
           'The pope did not obtain everything the king wanted. On returning to Italy in 526, Theodoric had him imprisoned in Ravenna, and there, worn out by ill-treatment, he gave his life. Two years earlier the same king had had the Christian philosopher Boethius executed.',
           'His body was brought to Rome and buried in Saint Peter’s Basilica. The Church venerates him as a martyr, faithful to Christ and to his mission as shepherd to the end.'],
  'facts': ['He was pope from 523 to 526.', 'He was the first pope to visit Constantinople.', 'King Theodoric imprisoned him in Ravenna.'],
  'book': {'title': 'Boethius and Cassiodorus', 'author': 'Benedict XVI, 2008', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on two Christians of Theodoric’s time, like Saint John I: Boethius, who wrote in prison, and Cassiodorus.'},
  'sources': [BXEN],
  'nameNote': 'John comes from the Hebrew “Yohanan”: God is merciful.'},
 'short': {
  'it': ('San Giovanni I, papa e martire', 'Il papa che andò a Costantinopoli', 'Oggi servi qualcuno senza aspettarti nulla.', 'Signore, fammi servo di tutti. Amen.', 'Primo papa a visitare Costantinopoli.', 'Fortezza'),
  'pt': ('São João I, papa e mártir', 'O papa que foi a Constantinopla', 'Hoje serve alguém sem esperar nada.', 'Senhor, faz-me servo de todos. Amém.', 'Primeiro papa a visitar Constantinopla.', 'Fortaleza'),
  'fr': ('Saint Jean Ier, pape et martyr', 'Le pape qui alla à Constantinople', 'Aujourd’hui, sers quelqu’un sans rien attendre.', 'Seigneur, fais de moi le serviteur de tous. Amen.', 'Premier pape à visiter Constantinople.', 'Force'),
  'de': ('Heiliger Johannes I., Papst und Märtyrer', 'Der Papst, der nach Konstantinopel reiste', 'Diene heute jemandem, ohne etwas zu erwarten.', 'Herr, mach mich zum Diener aller. Amen.', 'Erster Papst in Konstantinopel.', 'Tapferkeit'),
  'la': ('Sanctus Ioannes I, papa et martyr', 'Papa qui Constantinopolim ivit', 'Hodie alicui gratis servi.', 'Domine, fac me omnium servum. Amen.', 'Primus papa Constantinopoli.', 'Fortitudo')},
 'bookShort': ('Boethius et Cassiodorus', 'Benedictus XVI'),
 'names': {'la': 'Ioannes', 'es': 'Juan', 'it': 'Giovanni', 'pt': 'João', 'fr': 'Jean', 'en': 'John', 'de': 'Johannes', 'pl': 'Jan', 'tl': 'Juan', 'sw': 'Yohane'},
 'feast': k('18 de mayo', 'May 18', '18 maggio', '18 de maio', '18 mai', '18. Mai', 'XV Kalendas Iunias'),
 'places': [
  {'lat': 41.0086, 'lon': 28.9802, 'year': '526', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Constantinopla (Estambul)', 'Primer papa que la visitó.'), ('en', 'Constantinople (Istanbul)', 'First pope to visit it.'), ('it', 'Costantinopoli', 'Primo papa in visita.'), ('pt', 'Constantinopla', 'Primeiro papa em visita.'), ('fr', 'Constantinople', 'Premier pape en visite.'), ('de', 'Konstantinopel', 'Erster Papstbesuch.'), ('la', 'Constantinopolis', 'Primus papa.')]}},
  {'lat': 44.4184, 'lon': 12.2035, 'year': '526', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Rávena', 'Donde fue encarcelado.'), ('en', 'Ravenna', 'Where he was imprisoned.'), ('it', 'Ravenna', 'Vi fu imprigionato.'), ('pt', 'Ravena', 'Ali foi preso.'), ('fr', 'Ravenne', 'Il y fut emprisonné.'), ('de', 'Ravenna', 'Hier eingekerkert.'), ('la', 'Ravenna', 'In carcere.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan I', 'lead': '«Tu es pastor ovium», de Palestrina, «tú eres el pastor de las ovejas», para un papa fiel; «Christus factus est», de Bruckner, «Cristo se hizo obediente hasta la cruz», y «Ubi caritas», de Taizé, porque el primero debe ser servidor de todos.'},
                'en': {'title': 'Music for Saint John I', 'lead': 'Palestrina’s “Tu es pastor ovium,” “you are the shepherd of the sheep,” for a faithful pope; Bruckner’s “Christus factus est,” “Christ became obedient unto the cross”; and Taizé’s “Ubi caritas,” because the first must be servant of all.'}},
 'hymns': [
  {'title': 'Tu es pastor ovium · Palestrina', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Tú eres el pastor de las ovejas, príncipe de los apóstoles»: para un sucesor de Pedro.', '“You are the shepherd of the sheep, prince of the apostles”: for a successor of Peter.', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=uGByXr88Mqc')]},
  {'title': 'Christus factus est · Bruckner', 'lang': 'la', 'sub': k('Gradual', 'Gradual', 'Graduale', 'Gradual', 'Graduel', 'Graduale', 'Graduale'),
   'note': k('«Cristo se hizo obediente por nosotros»: como el papa que fue fiel hasta la prisión.', '“Christ became obedient for us”: like the pope who was faithful even to prison.', '', '', '', '', ''),
   'listen': [listen('S:t Jacobs Vokalensemble', 'choir', 'https://www.youtube.com/watch?v=_mVwruFeog0')]},
  {'title': 'Ubi caritas · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Cantus'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: quien quiera ser el primero, que sea el servidor de todos.', '“Where charity and love are, God is there”: whoever wishes to be first must be the servant of all.', '', '', '', '', ''),
   'listen': [listen('Notre Dame Newman Centre', 'choir', 'https://www.youtube.com/watch?v=4KtCBx3sTrs')]}],
 'playlistLabel': k('San Juan I: escucha las tres piezas seguidas', 'Saint John I: play all three pieces', 'San Giovanni I: ascolta tutti i brani', 'São João I: ouve todas as peças', 'Saint Jean Ier : écoute les trois pièces', 'Hl. Johannes I.: alle Stücke anhören', 'S. Ioannes I: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Boecio y Casiodoro', 'paras': [
   'El 12 de marzo de 2008, Benedicto XVI habló de dos escritores cristianos que vivieron en Italia en los mismos años que el papa San Juan I, bajo el gobierno de Teodorico, rey de los ostrogodos.',
   'Describe aquel tiempo difícil: el Imperio romano de Occidente había caído en el año 476, y los pueblos godos dominaban Italia. Hacía falta unir la cultura romana y cristiana con los pueblos nuevos.',
   'Boecio fue un senador romano que trabajó por esa unión. Teodorico lo estimó al principio, pero después, por defender a un amigo acusado injustamente, fue encarcelado y ejecutado en el año 524.',
   'En la cárcel escribió La consolación de la filosofía. El Papa explica que Boecio distingue los bienes que pasan de los que permanecen, como la verdadera amistad, y que nos enseña que no gobierna el hado, sino la Providencia, que tiene un rostro.',
   'Casiodoro, en cambio, dejó la política y fundó el monasterio de Vivarium, donde los monjes copiaban los libros antiguos para salvar la cultura. Insistía en la oración y en los salmos.',
   'Para el Papa, los dos son un ejemplo de cómo la fe ilumina los tiempos de crisis, y de cómo se puede ser fiel a Dios aun en la injusticia. Así vivió también San Juan I.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Boethius and Cassiodorus', 'paras': [
   'On March 12, 2008, Benedict XVI spoke of two Christian writers who lived in Italy in the same years as Pope Saint John I, under the rule of Theodoric, king of the Ostrogoths.',
   'He describes that difficult time: the Western Roman Empire had fallen in 476, and the Gothic peoples ruled Italy. Roman and Christian culture needed to be joined with the new peoples.',
   'Boethius was a Roman senator who worked for that union. Theodoric esteemed him at first, but later, for defending a friend unjustly accused, he was imprisoned and executed in 524.',
   'In prison he wrote The Consolation of Philosophy. The Pope explains that Boethius distinguishes passing goods from lasting ones, like true friendship, and teaches us that it is not fate that rules, but Providence, which has a face.',
   'Cassiodorus, instead, left politics and founded the monastery of Vivarium, where the monks copied ancient books to save culture. He insisted on prayer and the psalms.',
   'For the Pope, both are an example of how faith enlightens times of crisis, and of how one can be faithful to God even amid injustice. So too lived Saint John I.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
