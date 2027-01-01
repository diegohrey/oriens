import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

US = {'label': 'USCCB · Lecturas del 27 de mayo de 2027', 'url': 'https://bible.usccb.org/es/bible/lecturas/052727.cfm'}
VN = {'label': 'Vatican News · Santos del 27 de mayo: San Agustín de Canterbury', 'url': 'https://www.vaticannews.va/es/santos/05/27.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 28 de mayo de 2008: San Gregorio Magno (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080528.html'}
BXEN = {'label': 'Benedict XVI · General Audience, May 28, 2008: Saint Gregory the Great (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2008/documents/hf_ben-xvi_aud_20080528.html'}

AM = ('Señor Jesús, / hoy, al salir de Jericó, / un ciego llamado Bartimeo, / sentado junto al camino, / empezó a gritar: / Jesús, hijo de David, / ten compasión de mí. / Muchos lo regañaban para que se callara, / pero él gritaba más fuerte. / Tú te detuviste y dijiste: / llamadlo. / Y le dijeron: / ánimo, levántate, que te llama. / Él soltó su manto, / dio un salto y se acercó a ti. / ¿Qué quieres que haga por ti? / Maestro, que pueda ver. // '
      'Señor, / yo también te grito hoy: / ten compasión de mí. / Abre mis ojos para ver tu camino, / y dame valor para seguirte, / como los monjes que llevaron tu Evangelio a Inglaterra, / aunque tenían miedo. / Que hoy no me calle tu nombre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / la palabra de Dios hizo los cielos. // '
      'Hoy recordamos a San Agustín de Canterbury, / un monje de Roma / que el papa San Gregorio Magno envió a Inglaterra / con cuarenta compañeros. / Bautizó al rey de Kent y a muchos de su pueblo, / y fue el primer arzobispo de Canterbury. // '
      'Esta noche, / antes de dormir, / reza por los misioneros / que hoy anuncian el Evangelio lejos de su tierra. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today as you were leaving Jericho, a blind man named Bartimaeus, sitting by the roadside, began to cry out: Jesus, son of David, have pity on me. Many rebuked him, telling him to be silent, but he kept calling out all the more. You stopped and said: call him. And they said to him: take courage; get up, he is calling you. He threw aside his cloak, sprang up and came to you. What do you want me to do for you? Master, I want to see. '
         'Lord, I too cry out to you today: have pity on me. Open my eyes to see your way, and give me courage to follow you, like the monks who brought your Gospel to England, even though they were afraid. May I not keep silent about your name today. Amen.')

D = {'date': '2027-05-27', 'slug': 'san-agustin-de-canterbury', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Agustín de Canterbury, obispo', 'title': 'El apóstol de Inglaterra', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la VIII semana del tiempo ordinario · Eclo 42,15-26; Sal 32; Mc 10,46-52',
  'virtue': 'Valentía apostólica',
  'gesture': 'Hoy cuéntale a alguien algo bueno de Jesús.',
  'life': ['Agustín era prior del monasterio de San Andrés, en Roma, que el papa San Gregorio Magno había fundado en la casa de su familia. En el año 596, Gregorio lo puso al frente de un grupo de unos cuarenta monjes y lo envió a anunciar el Evangelio a los anglosajones de Inglaterra.',
           'Cuentan que en el camino, en Francia, los monjes oyeron hablar de la dureza de aquellos pueblos y tuvieron miedo, y Agustín volvió a Roma a pedir que los dispensaran. Gregorio lo animó a seguir, y en el año 597 desembarcaron en Kent.',
           'El rey Etelberto, cuya esposa, Berta, era cristiana, los recibió bien y les dio una iglesia en Canterbury. Poco después el rey pidió el bautismo, y con él se bautizaron miles de personas. Agustín fue ordenado obispo y Gregorio lo nombró el primer arzobispo de Canterbury.',
           'Siguiendo los consejos de Gregorio, fundó iglesias y un monasterio, y trató de no destruir las costumbres del pueblo, sino de purificarlas con el Evangelio. Partió a la casa del Padre hacia el año 604, y es llamado el apóstol de los ingleses.'],
  'facts': ['San Gregorio Magno lo envió a Inglaterra con unos cuarenta monjes.', 'Desembarcó en Kent en el año 597.', 'Fue el primer arzobispo de Canterbury.'],
  'book': {'title': 'San Gregorio Magno', 'author': 'Benedicto XVI, 2008', 'quote': 'Era un hombre inmerso en Dios.', 'cite': 'Audiencia general del 28 de mayo de 2008', 'note': 'Benedicto XVI habló del papa que envió a San Agustín a Inglaterra, un día después de su fiesta.'},
  'sources': [US, VN, BX],
  'nameNote': 'Agustín viene del latín «Augustinus», derivado de «augustus»: venerable, majestuoso.'},
 'en': {'name': 'Saint Augustine of Canterbury, Bishop', 'title': 'The apostle of England', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Eighth Week in Ordinary Time · Sir 42:15-25; Ps 33; Mk 10:46-52',
  'virtue': 'Apostolic courage',
  'gesture': 'Today tell someone something good about Jesus.',
  'life': ['Augustine was prior of the monastery of Saint Andrew in Rome, which Pope Saint Gregory the Great had founded in his family home. In 596, Gregory put him at the head of a group of about forty monks and sent him to proclaim the Gospel to the Anglo-Saxons of England.',
           'It is said that on the way, in France, the monks heard of the harshness of those peoples and were afraid, and Augustine went back to Rome to ask that they be excused. Gregory encouraged him to go on, and in 597 they landed in Kent.',
           'King Ethelbert, whose wife, Bertha, was a Christian, welcomed them and gave them a church in Canterbury. Soon after, the king asked for baptism, and thousands were baptized with him. Augustine was ordained bishop and Gregory named him the first archbishop of Canterbury.',
           'Following Gregory’s advice, he founded churches and a monastery, and tried not to destroy the people’s customs, but to purify them with the Gospel. He went home to the Father around 604, and is called the apostle of the English.'],
  'facts': ['Saint Gregory the Great sent him to England with about forty monks.', 'He landed in Kent in 597.', 'He was the first archbishop of Canterbury.'],
  'book': {'title': 'Saint Gregory the Great', 'author': 'Benedict XVI, 2008', 'quote': '', 'cite': '', 'note': 'Benedict XVI spoke of the pope who sent Saint Augustine to England, one day after his feast.'},
  'sources': [BXEN],
  'nameNote': 'Augustine comes from the Latin “Augustinus,” from “augustus”: venerable, majestic.'},
 'short': {
  'it': ('Sant’Agostino di Canterbury, vescovo', 'L’apostolo dell’Inghilterra', 'Oggi racconta a qualcuno qualcosa di bello su Gesù.', 'Signore, apri i miei occhi. Amen.', 'Primo arcivescovo di Canterbury.', 'Coraggio apostolico'),
  'pt': ('Santo Agostinho de Cantuária, bispo', 'O apóstolo da Inglaterra', 'Hoje conta a alguém algo bom de Jesus.', 'Senhor, abre os meus olhos. Amém.', 'Primeiro arcebispo de Cantuária.', 'Coragem apostólica'),
  'fr': ('Saint Augustin de Cantorbéry, évêque', 'L’apôtre de l’Angleterre', 'Aujourd’hui, raconte à quelqu’un quelque chose de beau sur Jésus.', 'Seigneur, ouvre mes yeux. Amen.', 'Premier archevêque de Cantorbéry.', 'Courage apostolique'),
  'de': ('Heiliger Augustinus von Canterbury, Bischof', 'Der Apostel Englands', 'Erzähle heute jemandem etwas Gutes von Jesus.', 'Herr, öffne meine Augen. Amen.', 'Erster Erzbischof von Canterbury.', 'Apostolischer Mut'),
  'la': ('Sanctus Augustinus Cantuariensis, episcopus', 'Apostolus Anglorum', 'Hodie de Iesu bonum narra.', 'Domine, aperi oculos meos. Amen.', 'Primus archiepiscopus Cantuariensis.', 'Fortitudo apostolica')},
 'bookShort': ('De S. Gregorio Magno', 'Benedictus XVI'),
 'names': {'la': 'Augustinus', 'es': 'Agustín', 'it': 'Agostino', 'pt': 'Agostinho', 'fr': 'Augustin', 'en': 'Augustine', 'de': 'Augustinus', 'pl': 'Augustyn', 'tl': 'Agustin', 'sw': 'Augustino'},
 'feast': k('27 de mayo', 'May 27', '27 maggio', '27 de maio', '27 mai', '27. Mai', 'VI Kalendas Iunias'),
 'places': [
  {'lat': 41.8847, 'lon': 12.4897, 'year': '596', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, monasterio de San Andrés en el Celio', 'De donde partió con sus monjes.'), ('en', 'Rome, monastery of Saint Andrew on the Caelian', 'Where he set out with his monks.'), ('it', 'Roma, Sant’Andrea al Celio', 'Partenza della missione.'), ('pt', 'Roma, Santo André no Célio', 'Partida da missão.'), ('fr', 'Rome, Saint-André au Célius', 'Départ de la mission.'), ('de', 'Rom, Sant’Andrea al Celio', 'Aufbruch der Mission.'), ('la', 'Roma, S. Andreas in Caelio', 'Profectio.')]}},
  {'lat': 51.2798, 'lon': 1.0828, 'year': '597', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Canterbury, Inglaterra', 'Su sede de primer arzobispo.'), ('en', 'Canterbury, England', 'His see as first archbishop.'), ('it', 'Canterbury', 'Primo arcivescovo.'), ('pt', 'Cantuária', 'Primeiro arcebispo.'), ('fr', 'Cantorbéry', 'Premier archevêque.'), ('de', 'Canterbury', 'Erster Erzbischof.'), ('la', 'Cantuaria', 'Primus archiepiscopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Agustín de Canterbury', 'lead': '«Ecce sacerdos magnus», «he aquí el gran sacerdote», para un obispo misionero; «Iste confessor», el himno de los santos pastores, y «Venite exultemus Domino», de William Byrd, el gran compositor católico de Inglaterra.'},
                'en': {'title': 'Music for Saint Augustine of Canterbury', 'lead': '“Ecce sacerdos magnus,” “behold the great priest,” for a missionary bishop; “Iste confessor,” the hymn of holy pastors; and “Venite exultemus Domino,” by William Byrd, the great Catholic composer of England.'}},
 'hymns': [
  {'title': 'Ecce sacerdos magnus', 'lang': 'la', 'sub': k('Antífona de los obispos', 'Antiphon for bishops', 'Antifona dei vescovi', 'Antífona dos bispos', 'Antienne des évêques', 'Antiphon für Bischöfe', 'Antiphona'),
   'note': k('«He aquí el gran sacerdote, que en sus días agradó a Dios»: para el primer arzobispo de Canterbury.', '“Behold the great priest, who in his days pleased God”: for the first archbishop of Canterbury.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=0jXrDZvgTLM')]},
  {'title': 'Iste confessor', 'lang': 'la', 'sub': k('Himno de los pastores', 'Hymn for pastors', 'Inno dei pastori', 'Hino dos pastores', 'Hymne des pasteurs', 'Hymnus für Hirten', 'Hymnus'),
   'note': k('«Este confesor del Señor»: el himno con el que la Iglesia celebra a sus santos obispos.', '“This confessor of the Lord”: the hymn with which the Church celebrates her holy bishops.', '', '', '', '', ''),
   'listen': [listen('Pieter Stevens', 'chant', 'https://www.youtube.com/watch?v=bfMy8JDl6Hg')]},
  {'title': 'Venite exultemus Domino · Byrd', 'lang': 'la', 'sub': k('Motete sobre el salmo 94', 'Motet on Psalm 95', 'Mottetto sul salmo 94', 'Moteto sobre o salmo 94', 'Motet sur le psaume 94', 'Motette über Psalm 95', 'Motettum'),
   'note': k('«Venid, aclamemos al Señor»: la fe que Agustín sembró, cantada siglos después en Inglaterra.', '“Come, let us sing to the Lord”: the faith Augustine sowed, sung centuries later in England.', '', '', '', '', ''),
   'listen': [listen('QuireCleveland', 'polyphony', 'https://www.youtube.com/watch?v=4V0ryMdQFIQ')]}],
 'playlistLabel': k('San Agustín de Canterbury: escucha las tres piezas seguidas', 'Saint Augustine of Canterbury: play all three pieces', 'Sant’Agostino di Canterbury: ascolta tutti i brani', 'Santo Agostinho de Cantuária: ouve todas as peças', 'Saint Augustin de Cantorbéry : écoute les trois pièces', 'Hl. Augustinus von Canterbury: alle Stücke anhören', 'S. Augustinus Cantuariensis: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'San Gregorio Magno', 'paras': [
   'El 28 de mayo de 2008, un día después de la fiesta de San Agustín de Canterbury, Benedicto XVI habló del papa que lo envió a Inglaterra: San Gregorio Magno, papa del año 590 al 604.',
   'Cuenta que Gregorio nació en Roma hacia el año 540 en una familia rica, que fue prefecto de la ciudad y que luego lo dejó todo para hacerse monje y convirtió su casa en monasterio.',
   'Explica que fue enviado como representante del papa a Constantinopla, y que a la vuelta el clero, el pueblo y el senado de Roma lo eligieron papa, aunque él quería rechazarlo.',
   'Habla de su trabajo por la paz con los lombardos y de su caridad: compraba y repartía trigo, ayudaba a los necesitados y pagaba el rescate de los prisioneros.',
   'Recuerda que Gregorio se preocupó por la conversión de los pueblos jóvenes de Europa, y que envió a Agustín con un grupo de monjes a evangelizar Inglaterra.',
   'Dice que, a pesar de su salud frágil, era un hombre inmerso en Dios, y que el pueblo confiaba en él como guía en tiempos muy difíciles.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Gregory the Great', 'paras': [
   'On May 28, 2008, one day after the feast of Saint Augustine of Canterbury, Benedict XVI spoke of the pope who sent him to England: Saint Gregory the Great, pope from 590 to 604.',
   'He tells that Gregory was born in Rome around 540 into a wealthy family, that he was prefect of the city and then left everything to become a monk and turned his home into a monastery.',
   'He explains that he was sent as the pope’s representative to Constantinople, and that on his return the clergy, people and senate of Rome elected him pope, though he wanted to refuse.',
   'He speaks of his work for peace with the Lombards and of his charity: he bought and distributed grain, helped the needy and paid the ransom of prisoners.',
   'He recalls that Gregory cared for the conversion of the young peoples of Europe, and that he sent Augustine with a group of monks to evangelize England.',
   'He says that, despite his frail health, he was a man immersed in God, and that the people trusted him as a guide in very difficult times.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
