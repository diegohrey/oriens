import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del domingo 7 de febrero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-07'}
B16 = {'label': 'Benedicto XVI · Audiencia general del 30 de noviembre de 2011: la oración atraviesa toda la vida de Jesús (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2011/documents/hf_ben-xvi_aud_20111130.html'}
B16EN = {'label': 'Benedict XVI · General Audience of November 30, 2011: prayer runs through the whole life of Jesus (vatican.va, in Spanish)', 'url': B16['url']}
B16B = {'label': 'Benedicto XVI · Audiencia general del 14 de diciembre de 2011: la oración ante la obra sanadora de Dios (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2011/documents/hf_ben-xvi_aud_20111214.html'}

AM = ('Señor Jesús, / hoy el Evangelio cuenta / que de madrugada, / cuando todavía estaba oscuro, / te levantaste / y fuiste a un lugar solitario a orar. // '
      'Antes habías curado a la suegra de Pedro: / la tomaste de la mano, / la levantaste, / y ella se puso a servir. // '
      'Al caer la tarde / te trajeron a todos los enfermos de Cafarnaún, / y curaste a muchos. // '
      'Hoy, / al salir el sol, / queremos rezar contigo. / Enséñanos a buscar al Padre / antes que cualquier otra cosa. / Toma de la mano a los enfermos, / a los cansados / y a los que, como Job, / sienten que sus días no tienen sentido. // '
      'Levántanos, Señor, / y haznos servir a los demás / con alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor sana los corazones destrozados / y venda sus heridas. // '
      'Esta noche entrégale a Jesús / lo que hoy te pesa: / un cansancio, / una tristeza, / una noche larga como la de Job. // '
      'Él cuenta las estrellas / y llama a cada una por su nombre. / También a ti te conoce por tu nombre. // '
      'Mañana, / al despertar, / dale a Dios el primer momento del día. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Gospel tells how very early, while it was still dark, you got up and went to a lonely place to pray. Before that you had healed Peter’s mother-in-law: you took her by the hand, lifted her up, and she began to serve. '
         'At evening they brought you all the sick of Capernaum, and you healed many. Today, as the sun rises, we want to pray with you. Teach us to seek the Father before anything else. Take by the hand the sick, the weary and those who, like Job, feel their days have no meaning. '
         'Lift us up, Lord, and make us serve others with joy. Amen.')

D = {'date': '2027-02-07', 'slug': 'v-domingo-del-tiempo-ordinario', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'V Domingo del Tiempo Ordinario', 'title': 'Jesús ora de madrugada y cura a los enfermos', 'am': AM, 'pm': PM,
  'liturgy': 'V Domingo del tiempo ordinario, ciclo B · Job 7,1-4.6-7; Sal 147; 1 Cor 9,16-19.22-23; Mc 1,29-39',
  'virtue': 'La oración que empieza el día',
  'gesture': 'Hoy, al despertar, dale a Dios tus primeros cinco minutos.',
  'life': ['El Evangelio de este domingo sigue al del domingo pasado. Al salir de la sinagoga de Cafarnaún, Jesús va a casa de Simón y Andrés. La suegra de Simón está en cama con fiebre; Jesús se acerca, la toma de la mano y la levanta. La fiebre se le pasa, y ella se pone a servirles.',
           'Al anochecer, cuando termina el sábado, le llevan todos los enfermos y endemoniados, y la población entera se agolpa a la puerta. Jesús cura a muchos. Y de madrugada, cuando todavía está muy oscuro, se levanta, sale y se va a un lugar solitario a orar.',
           'Simón y los demás lo buscan y le dicen que todos lo están buscando. Jesús responde: «Vámonos a otra parte, a las aldeas cercanas, para predicar también allí; para eso he salido». Benedicto XVI recuerda que Jesús se retiraba muchas veces a lugares solitarios para orar, y que su oración no empieza en esos momentos: es la relación constante con el Padre.',
           'La primera lectura es de Job, que se queja de noches largas y días sin esperanza. El salmo 147 responde: el Señor sana los corazones destrozados. Y San Pablo dice en la segunda lectura: «¡Ay de mí si no anuncio el Evangelio!».'],
  'facts': ['El Evangelio de este domingo, ciclo B, es Marcos 1,29-39.', 'Jesús ora de madrugada en un lugar solitario, cuenta Marcos 1,35.', 'Benedicto XVI dedicó una catequesis a la oración en la vida de Jesús el 30 de noviembre de 2011.'],
  'book': {'title': 'La oración de Jesús', 'author': 'Benedicto XVI, catequesis de 2011', 'quote': 'Jesús aprendió a orar de su madre y de la tradición judía.', 'cite': 'Benedicto XVI, 30 de noviembre de 2011', 'note': 'La catequesis de Benedicto XVI sobre cómo la oración atraviesa toda la vida de Jesús, desde el bautismo hasta la cruz.'},
  'sources': [EV, B16, B16B],
  'nameNote': '«Orar» viene del latín orare, de os, oris, «boca»: orar es hablar con Dios.'},
 'en': {'name': 'Fifth Sunday in Ordinary Time', 'title': 'Jesus prays at dawn and heals the sick', 'prayer': PR_EN,
  'liturgy': 'Fifth Sunday in Ordinary Time, Year B · Job 7:1-4, 6-7; Ps 147; 1 Cor 9:16-19, 22-23; Mk 1:29-39',
  'virtue': 'Prayer that begins the day',
  'gesture': 'Today, when you wake up, give God your first five minutes.',
  'life': ['This Sunday’s Gospel follows last Sunday’s. On leaving the synagogue of Capernaum, Jesus goes to the house of Simon and Andrew. Simon’s mother-in-law is in bed with a fever; Jesus comes to her, takes her by the hand and lifts her up. The fever leaves her, and she begins to serve them.',
           'At evening, when the sabbath is over, they bring him all the sick and possessed, and the whole town crowds at the door. Jesus heals many. And very early, while it is still dark, he gets up, goes out and goes to a lonely place to pray.',
           'Simon and the others look for him and tell him that everyone is searching for him. Jesus answers: “Let us go on to the nearby villages, so that I may preach there also; for that is why I came out.” Benedict XVI recalls that Jesus often withdrew to lonely places to pray, and that his prayer does not begin at those moments: it is his constant relationship with the Father.',
           'The first reading is from Job, who complains of long nights and days without hope. Psalm 147 answers: the Lord heals the brokenhearted. And Saint Paul says in the second reading: “Woe to me if I do not preach the Gospel!”'],
  'facts': ['This Sunday’s Gospel, Year B, is Mark 1:29-39.', 'Jesus prays at dawn in a lonely place, Mark 1:35 tells us.', 'Benedict XVI devoted a catechesis to prayer in the life of Jesus on November 30, 2011.'],
  'book': {'title': 'The prayer of Jesus', 'author': 'Benedict XVI, catechesis of 2011', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on how prayer runs through the whole life of Jesus, from his baptism to the cross.'},
  'sources': [B16EN],
  'nameNote': '“Pray” in Spanish is orar, from the Latin orare, from os, oris, “mouth”: to pray is to speak with God.'},
 'short': {
  'it': ('V Domenica del Tempo Ordinario', 'Gesù prega all’alba e guarisce i malati', 'Oggi dona a Dio i primi minuti della giornata.', 'Signore Gesù, prendici per mano e rialzaci. Amen.', 'Gesù guarisce la suocera di Pietro e all’alba si ritira a pregare.', 'La preghiera che apre il giorno'),
  'pt': ('V Domingo do Tempo Comum', 'Jesus reza de madrugada e cura os doentes', 'Hoje dá a Deus os primeiros minutos do dia.', 'Senhor Jesus, toma-nos pela mão e levanta-nos. Amém.', 'Jesus cura a sogra de Pedro e de madrugada retira-se para rezar.', 'A oração que começa o dia'),
  'fr': ('Ve dimanche du Temps ordinaire', 'Jésus prie à l’aube et guérit les malades', 'Aujourd’hui, donne à Dieu les premières minutes de ta journée.', 'Seigneur Jésus, prends-nous par la main et relève-nous. Amen.', 'Jésus guérit la belle-mère de Pierre et, à l’aube, se retire pour prier.', 'La prière qui ouvre le jour'),
  'de': ('Fünfter Sonntag im Jahreskreis', 'Jesus betet am Morgen und heilt Kranke', 'Schenke Gott heute die ersten Minuten des Tages.', 'Herr Jesus, nimm uns bei der Hand und richte uns auf. Amen.', 'Jesus heilt die Schwiegermutter des Petrus und betet in der Frühe.', 'Gebet, das den Tag beginnt'),
  'la': ('Dominica V per annum', 'Diluculo valde surgens orabat', 'Hodie primas diei horas Deo da.', 'Domine Iesu, apprehende manum nostram. Amen.', '«Et diluculo valde surgens, egressus abiit in desertum locum, ibique orabat.»', 'Oratio quae diem incohat')},
 'bookShort': ('De oratione Iesu', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «orar»', 'la': 'Quid significet «orare»', 'en': 'What “to pray” means', 'it': 'Che cosa significa «pregare»', 'pt': 'O que significa «orar»', 'fr': 'Ce que signifie « prier »', 'de': 'Was „beten“ bedeutet', 'pl': 'Co znaczy „modlić się”', 'tl': 'Ano ang kahulugan ng «manalangin»', 'sw': 'Maana ya «kusali»'},
 'names': {'la': 'orare', 'es': 'orar', 'it': 'pregare', 'pt': 'orar', 'fr': 'prier', 'en': 'to pray', 'de': 'beten', 'pl': 'modlić się', 'tl': 'manalangin', 'sw': 'kusali'},
 'feast': k('Domingo 7 de febrero de 2027', 'Sunday, February 7, 2027', 'Domenica 7 febbraio 2027', 'Domingo, 7 de fevereiro de 2027', 'Dimanche 7 février 2027', 'Sonntag, 7. Februar 2027', 'Dominica VII Februarii MMXXVII'),
 'places': [
  {'lat': 32.8807, 'lon': 35.5750, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cafarnaún, casa de Pedro', 'Jesús cura a la suegra de Pedro.'), ('en', 'Capernaum, Peter’s house', 'Jesus heals Peter’s mother-in-law.'), ('it', 'Cafarnao, casa di Pietro', 'Gesù guarisce la suocera di Pietro.'), ('pt', 'Cafarnaum, casa de Pedro', 'Jesus cura a sogra de Pedro.'), ('fr', 'Capharnaüm, maison de Pierre', 'Jésus guérit la belle-mère de Pierre.'), ('de', 'Kafarnaum, Haus des Petrus', 'Jesus heilt die Schwiegermutter des Petrus.'), ('la', 'Capharnaum, domus Petri', 'Socrum Petri sanat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del V domingo', 'lead': 'El himno con que la Iglesia empieza el día, «Ya salió la estrella de la luz», en la versión de Bruckner; el salmo 147, «Alaba, Jerusalén», en las Vísperas de Monteverdi; y la esperanza de Job, «Yo sé que mi Redentor vive», en el Mesías de Händel.'},
                'en': {'title': 'Music for the Fifth Sunday', 'lead': 'The hymn with which the Church begins the day, “Now that the daylight fills the sky,” in Bruckner’s setting; Psalm 147, “Praise the Lord, O Jerusalem,” from Monteverdi’s Vespers; and Job’s hope, “I know that my Redeemer liveth,” from Handel’s Messiah.'}},
 'hymns': [
  {'title': 'Iam lucis orto sidere · Bruckner', 'lang': 'la', 'sub': k('Himno de la mañana', 'Morning hymn', 'Inno del mattino', 'Hino da manhã', 'Hymne du matin', 'Morgenhymnus', 'Hymnus matutinus'),
   'note': k('«Ya salió la estrella de la luz: pidamos a Dios con humildad que nos guarde hoy de todo mal», para el Jesús que ora de madrugada.', '“Now that the daylight fills the sky, we lift our hearts to God on high, that he may keep us from all harm,” for Jesus who prays at dawn.', '', '', '', '', ''),
   'latin': ['Iam lucis orto sidere\nDeum precemur supplices,\nut in diurnis actibus\nnos servet a nocentibus.'],
   'tr': k(['Ya salió la estrella de la luz:\npidamos a Dios con humildad\nque en las tareas del día\nnos guarde de todo mal.'], ['Now that the star of light has risen,\nlet us humbly pray to God\nthat in the deeds of this day\nhe keep us from all harm.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Wiener Madrigalchor', 'choir', 'https://www.youtube.com/watch?v=LjtHZBlN77w')]},
  {'title': 'Lauda Jerusalem · Monteverdi', 'lang': 'la', 'sub': k('Salmo 147, de las Vísperas de 1610', 'Psalm 147, from the 1610 Vespers', 'Salmo 147, Vespro 1610', 'Salmo 147, Vésperas de 1610', 'Psaume 147, Vêpres de 1610', 'Psalm 147, Marienvesper 1610', 'Psalmus CXLVII'),
   'note': k('El salmo de este domingo, que alaba al Señor que sana los corazones destrozados, en la gran música de Claudio Monteverdi.', 'This Sunday’s psalm, praising the Lord who heals the brokenhearted, in the great music of Claudio Monteverdi.', '', '', '', '', ''),
   'listen': [listen('Cappella Gabrieli', 'choir', 'https://www.youtube.com/watch?v=DShFiNsTJkQ')]},
  {'title': 'I know that my Redeemer liveth · Händel', 'lang': 'en', 'sub': k('Aria del Mesías sobre Job 19', 'Aria from Messiah on Job 19', 'Aria dal Messia', 'Ária do Messias', 'Air du Messie', 'Arie aus dem Messias', 'Aria'),
   'note': k('La esperanza de Job, el mismo que hoy se queja de sus noches largas: «Yo sé que mi Redentor vive», cantada por el coro del New College de Oxford.', 'The hope of Job, the same man who today complains of his long nights: “I know that my Redeemer liveth,” sung by the Choir of New College, Oxford.', '', '', '', '', ''),
   'listen': [listen('Coro del New College, Oxford', 'choir', 'https://www.youtube.com/watch?v=4Q0qho_hKEg')]}],
 'playlistLabel': k('V domingo: escucha las tres piezas seguidas', 'Fifth Sunday: play all three pieces', 'V domenica: ascolta tutti i brani', 'V domingo: ouve todas as peças', 'Ve dimanche : écoute les trois pièces', 'Fünfter Sonntag: alle Stücke anhören', 'Dominica V: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, B16B | {'lang': 'es'}],
  'es': {'title': 'La oración de Jesús', 'paras': [
   'Entre 2011 y 2012 Benedicto XVI dedicó sus audiencias de los miércoles a la oración. El 30 de noviembre de 2011 habló de cómo la oración atraviesa toda la vida de Jesús.',
   'Empieza por el bautismo en el Jordán. Allí Jesús ora, el cielo se abre y el Padre lo llama Hijo amado. Su oración le da sentido a su cercanía con los pecadores y anticipa ya la cruz.',
   'Después dice algo muy humano: Jesús aprendió a orar de su madre y de la tradición judía. Rezó los salmos en su casa de Nazaret y en la sinagoga. Pero la fuente más honda de su oración es su relación única con el Padre.',
   'Por eso, cuando se retira a un lugar solitario, como cuenta el Evangelio de hoy, no empieza a orar: continúa la relación constante y habitual que tiene con el Padre. Lo hace sobre todo en los momentos importantes, como antes de elegir a los doce.',
   'La conclusión es para nosotros: la oración no es un momento aislado, sino un hilo que atraviesa la vida, y se aprende con perseverancia, como se aprende a hablar con alguien que se ama.',
   'Para quien empieza el día con el sol, es una invitación clara: hacer como Jesús, que antes de todo, de madrugada, buscaba al Padre.',
   'La catequesis está gratis en la página del Vaticano y se lee en un cuarto de hora. La del 14 de diciembre de 2011 sigue con la oración de Jesús ante sus curaciones.']},
  'en': {'title': 'The prayer of Jesus', 'paras': [
   'Between 2011 and 2012 Benedict XVI devoted his Wednesday audiences to prayer. On November 30, 2011, he spoke of how prayer runs through the whole life of Jesus.',
   'He begins with the baptism in the Jordan. There Jesus prays, heaven opens and the Father calls him his beloved Son. His prayer gives meaning to his closeness to sinners and already anticipates the cross.',
   'Then he says something very human: Jesus learned to pray from his mother and from the Jewish tradition. He prayed the psalms at home in Nazareth and in the synagogue. But the deepest source of his prayer is his unique relationship with the Father.',
   'So when he withdraws to a lonely place, as today’s Gospel tells, he does not begin to pray: he continues the constant, habitual relationship he has with the Father. He does so above all at important moments, such as before choosing the Twelve.',
   'The conclusion is for us: prayer is not an isolated moment but a thread running through life, and it is learned with perseverance, as one learns to speak with someone one loves.',
   'For those who begin the day with the sun, it is a clear invitation: to do as Jesus did, who before anything else, at dawn, sought the Father.',
   'The catechesis is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
