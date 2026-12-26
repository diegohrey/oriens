import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 25 de enero de 2027: Conversión de San Pablo', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-25'}
B16 = {'label': 'Benedicto XVI · Audiencia general del 3 de septiembre de 2008: San Pablo, la conversión (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080903.html'}
B16b = {'label': 'Benedicto XVI · Audiencia general del 27 de agosto de 2008: la vida de San Pablo antes y después de Damasco (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2008/documents/hf_ben-xvi_aud_20080827.html'}
B16EN = {'label': 'Benedict XVI · General Audience of August 27, 2008: Life of Saint Paul before and after Damascus (vatican.va)', 'url': 'https://w2.vatican.va/content/benedict-xvi/en/audiences/2008/documents/hf_ben-xvi_aud_20080827.html'}

AM = ('Señor Jesús, / hoy recordamos el día / en que saliste al encuentro de Saulo / en el camino de Damasco. // '
      'Él perseguía a tus discípulos, / y tú lo llamaste por su nombre: / Saulo, Saulo, / ¿por qué me persigues? // '
      'Una luz lo dejó ciego, / y después, / por las manos de Ananías, / volvió a ver / y recibió el bautismo. // '
      'Así el que perseguía / se volvió el gran apóstol de los pueblos. // '
      'Hoy termina la semana de oración / por la unidad de los cristianos. / Haz que todos los que creemos en ti / nos encontremos contigo / y entre nosotros. // '
      'Y a nosotros, / cambia lo que tengas que cambiar, / para que también llevemos tu Evangelio / al mundo entero. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Benedicto XVI decía / que Pablo no cambió por una idea, / sino por un encuentro / con Jesús vivo. // '
      'Esta noche piensa en el día / en que Jesús salió a tu encuentro: / una persona, / una palabra, / un momento difícil. / Dale gracias. // '
      'Y reza por alguien que hoy está lejos de Dios. / Nadie está perdido para él, / y su luz puede llegar / por el camino menos pensado. // '
      'San Pablo, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today we remember the day you came to meet Saul on the road to Damascus. He was persecuting your disciples, and you called him by name: Saul, Saul, why do you persecute me? A light left him blind, and then, through the hands of Ananias, he saw again and received baptism. '
         'So the persecutor became the great apostle of the nations. Today the week of prayer for Christian unity ends. Grant that all of us who believe in you may meet you and one another. '
         'And change in us whatever needs changing, so that we too may bring your Gospel to the whole world. Amen.')

D = {'date': '2027-01-25', 'slug': 'conversion-de-san-pablo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Conversión de San Pablo', 'title': 'Fiesta del apóstol', 'am': AM, 'pm': PM,
  'liturgy': 'Fiesta de la Conversión de San Pablo, apóstol · Hch 22,3-16 o Hch 9,1-22; Sal 117; Mc 16,15-18 · termina la Semana de oración por la unidad de los cristianos',
  'virtue': 'La conversión del corazón',
  'gesture': 'Hoy da gracias por la persona que te acercó a Jesús, y si puedes, díselo.',
  'life': ['Saulo era un judío de Tarso, formado en Jerusalén, celoso de la ley de sus padres. Al principio persiguió a los cristianos, porque veía en ellos una amenaza para su fe.',
           'Cuando iba camino de Damasco para llevar presos a los discípulos, una luz del cielo lo envolvió, cayó a tierra y oyó una voz: «Saulo, Saulo, ¿por qué me persigues?». Era Jesús. Quedó ciego tres días, hasta que un discípulo llamado Ananías le impuso las manos; recuperó la vista y fue bautizado.',
           'El libro de los Hechos cuenta este encuentro tres veces, en los capítulos 9, 22 y 26. Pablo mismo habla de él en sus cartas, aunque con pocas palabras: dice que Cristo se le apareció también a él y que, desde entonces, todo lo que antes le parecía ganancia lo consideró pérdida.',
           'Benedicto XVI explica que Pablo no fue transformado por un pensamiento sino por un acontecimiento: el encuentro con Cristo resucitado. Desde ese día fue el apóstol de los pueblos que no eran judíos, y la fiesta de hoy cierra cada año la semana de oración por la unidad de los cristianos.'],
  'facts': ['Los Hechos de los Apóstoles narran la conversión de Pablo tres veces: en los capítulos 9, 22 y 26.', 'Benedicto XVI dijo que Pablo no fue transformado por un pensamiento sino por un acontecimiento.', 'La fiesta de la Conversión de San Pablo cierra la semana de oración por la unidad de los cristianos, que empieza el 18 de enero.'],
  'book': {'title': 'San Pablo: la conversión', 'author': 'Benedicto XVI, catequesis de 2008', 'quote': 'San Pablo, por tanto, no fue transformado por un pensamiento sino por un acontecimiento.', 'cite': 'Benedicto XVI, 3 de septiembre de 2008', 'note': 'Una de las catequesis que Benedicto XVI dedicó a San Pablo en el año paulino. Explica qué pasó en el camino de Damasco.'},
  'sources': [EV, B16, B16b],
  'nameNote': '«Pablo» viene del latín Paulus, «pequeño». Su nombre hebreo era Saulo, como el primer rey de Israel.'},
 'en': {'name': 'Conversion of Saint Paul', 'title': 'Feast of the apostle', 'prayer': PR_EN,
  'liturgy': 'Feast of the Conversion of Saint Paul, apostle · Acts 22:3-16 or Acts 9:1-22; Ps 117; Mk 16:15-18 · the Week of Prayer for Christian Unity ends',
  'virtue': 'Conversion of heart',
  'gesture': 'Today give thanks for the person who brought you closer to Jesus, and if you can, tell them.',
  'life': ['Saul was a Jew from Tarsus, trained in Jerusalem, zealous for the law of his fathers. At first he persecuted the Christians, because he saw them as a threat to his faith.',
           'As he was on the road to Damascus to arrest the disciples, a light from heaven surrounded him, he fell to the ground and heard a voice: “Saul, Saul, why do you persecute me?” It was Jesus. He was blind for three days, until a disciple named Ananias laid hands on him; he regained his sight and was baptized.',
           'The Acts of the Apostles tells of this encounter three times, in chapters 9, 22 and 26. Paul himself speaks of it in his letters, though in few words: he says Christ appeared to him too and that from then on he counted as loss all he had once thought gain.',
           'Benedict XVI explains that Paul was not transformed by a thought but by an event: the encounter with the risen Christ. From that day he was the apostle to the nations, and today’s feast closes each year the week of prayer for Christian unity.'],
  'facts': ['The Acts of the Apostles tells of Paul’s conversion three times: in chapters 9, 22 and 26.', 'Benedict XVI said Paul was transformed not by a thought but by an event.', 'The feast of the Conversion of Saint Paul closes the week of prayer for Christian unity, which begins on January 18.'],
  'book': {'title': 'Saint Paul: the conversion', 'author': 'Benedict XVI, catechesis of 2008', 'quote': '', 'cite': '', 'note': 'One of the catecheses Benedict XVI devoted to Saint Paul in the Pauline Year. It explains what happened on the road to Damascus.'},
  'sources': [B16EN],
  'nameNote': '“Paul” comes from the Latin Paulus, “small.” His Hebrew name was Saul, like the first king of Israel.'},
 'short': {
  'it': ('Conversione di San Paolo', 'Festa dell’apostolo', 'Oggi ringrazia chi ti ha avvicinato a Gesù.', 'Signore Gesù, cambia il nostro cuore come quello di Paolo. Amen.', '«Saulo, Saulo, perché mi perseguiti?»: sulla via di Damasco il persecutore diventa apostolo.', 'La conversione del cuore'),
  'pt': ('Conversão de São Paulo', 'Festa do apóstolo', 'Hoje agradece a quem te aproximou de Jesus.', 'Senhor Jesus, muda o nosso coração como o de Paulo. Amém.', '«Saulo, Saulo, por que me persegues?»: no caminho de Damasco o perseguidor torna-se apóstolo.', 'A conversão do coração'),
  'fr': ('Conversion de saint Paul', 'Fête de l’apôtre', 'Aujourd’hui, remercie celui qui t’a rapproché de Jésus.', 'Seigneur Jésus, change notre cœur comme celui de Paul. Amen.', '« Saul, Saul, pourquoi me persécutes-tu ? » : sur le chemin de Damas, le persécuteur devient apôtre.', 'La conversion du cœur'),
  'de': ('Bekehrung des heiligen Paulus', 'Fest des Apostels', 'Danke heute dem, der dich zu Jesus geführt hat.', 'Herr Jesus, verwandle unser Herz wie das des Paulus. Amen.', '„Saul, Saul, warum verfolgst du mich?“: vor Damaskus wird der Verfolger zum Apostel.', 'Umkehr des Herzens'),
  'la': ('Conversio Sancti Pauli', 'Festum Apostoli', 'Hodie gratias age ei qui te ad Iesum duxit.', 'Domine Iesu, converte cor nostrum sicut Pauli. Amen.', '«Saule, Saule, quid me persequeris?»', 'Conversio cordis')},
 'bookShort': ('De conversione S. Pauli', 'Benedictus XVI'),
 'names': {'la': 'Paulus', 'es': 'Pablo', 'it': 'Paolo', 'pt': 'Paulo', 'fr': 'Paul', 'en': 'Paul', 'de': 'Paulus', 'pl': 'Paweł', 'tl': 'Pablo', 'sw': 'Paulo'},
 'feast': k('25 de enero', 'January 25', '25 gennaio', '25 de janeiro', '25 janvier', '25. Januar', 'Die XXV Ianuarii'),
 'places': [
  {'lat': 36.9177, 'lon': 34.8916, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Tarso', 'Nace Saulo.'), ('en', 'Tarsus', 'Saul is born.'), ('it', 'Tarso', 'Nasce Saulo.'), ('pt', 'Tarso', 'Nasce Saulo.'), ('fr', 'Tarse', 'Naissance de Saul.'), ('de', 'Tarsus', 'Saulus wird geboren.'), ('la', 'Tarsus', 'Saulus nascitur.')]}},
  {'lat': 33.5138, 'lon': 36.2765, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Damasco', 'Jesús sale al encuentro de Saulo.'), ('en', 'Damascus', 'Jesus comes to meet Saul.'), ('it', 'Damasco', 'Gesù incontra Saulo.'), ('pt', 'Damasco', 'Jesus encontra Saulo.'), ('fr', 'Damas', 'Jésus rencontre Saul.'), ('de', 'Damaskus', 'Jesus begegnet Saulus.'), ('la', 'Damascus', 'Iesus Saulo occurrit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Conversión de San Pablo', 'lead': 'La escena del camino de Damasco en dos músicas alemanas, de Schütz y de Mendelssohn, y la antífona gregoriana al apóstol de los pueblos.'},
                'en': {'title': 'Music for the Conversion of Saint Paul', 'lead': 'The Damascus road scene in two German settings, by Schütz and Mendelssohn, and the Gregorian antiphon to the apostle of the nations.'}},
 'hymns': [
  {'title': 'Saul, Saul, was verfolgst du mich? · Schütz', 'lang': 'de', 'sub': k('Concierto sacro, SWV 415', 'Sacred concerto, SWV 415', 'Concerto sacro, SWV 415', 'Concerto sacro, SWV 415', 'Concert sacré, SWV 415', 'Geistliches Konzert, SWV 415', 'Concentus sacer'),
   'note': k('«Saulo, Saulo, ¿por qué me persigues?»: las voces de Jesús que llaman desde todos lados, en la música de Heinrich Schütz.', '“Saul, Saul, why do you persecute me?”: Jesus’ voice calling from every side, in Heinrich Schütz’s music.', '', '', '', '', ''),
   'listen': [listen('John Eliot Gardiner · English Baroque Soloists', 'orchestra', 'https://www.youtube.com/watch?v=vTiMOsMsv2I')]},
  {'title': 'Paulus · Mendelssohn', 'lang': 'de', 'sub': k('Oratorio, la persecución de Pablo', 'Oratorio, the persecution of Paul', 'Oratorio', 'Oratório', 'Oratorio', 'Oratorium', 'Oratorium'),
   'note': k('El oratorio de Felix Mendelssohn sobre la vida de San Pablo, en la parte de la persecución y el camino de Damasco.', 'Felix Mendelssohn’s oratorio on the life of Saint Paul, in the part on the persecution and the Damascus road.', '', '', '', '', ''),
   'listen': [listen('UniversitätsChor München', 'orchestra', 'https://www.youtube.com/watch?v=3svsD-idgmA')]},
  {'title': 'Sancte Paule Apostole', 'lang': 'la', 'sub': k('Antífona gregoriana a San Pablo', 'Gregorian antiphon to Saint Paul', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('«San Pablo apóstol, predicador de la verdad y maestro de los pueblos, intercede por nosotros».', '“Saint Paul the apostle, preacher of truth and teacher of the nations, intercede for us.”', '', '', '', '', ''),
   'latin': ['Sancte Paule Apostole,\npraedicator veritatis et doctor gentium,\nintercede pro nobis.'],
   'tr': k(['San Pablo apóstol,\npredicador de la verdad y maestro de los pueblos,\nintercede por nosotros.'], ['Saint Paul the apostle,\npreacher of truth and teacher of the nations,\nintercede for us.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Polyphonia', 'chant', 'https://www.youtube.com/watch?v=2h4Hj25sLuE')]}],
 'playlistLabel': k('San Pablo: escucha las tres piezas seguidas', 'Saint Paul: play all three pieces', 'San Paolo: ascolta tutti i brani', 'São Paulo: ouve todas as peças', 'Saint Paul : écoute les trois pièces', 'Paulus: alle Stücke anhören', 'S. Paulus: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, B16b | {'lang': 'es'}, B16EN | {'lang': 'en'}],
  'es': {'title': 'San Pablo: la conversión', 'paras': [
   'Entre 2008 y 2009, en el año dedicado a San Pablo, Benedicto XVI le dedicó una serie de catequesis de los miércoles. La del 3 de septiembre de 2008 trata de lo que pasó en el camino de Damasco.',
   'Empieza recordando que San Lucas cuenta el episodio tres veces en los Hechos, en los capítulos 9, 22 y 26, mientras que Pablo, en sus cartas, se refiere a él con pocas palabras.',
   'En la carta a los Gálatas, Pablo dice que Dios le reveló a su Hijo para que lo anunciara entre los paganos. En la primera carta a los Corintios dice que Cristo se le apareció también a él, como a un abortivo. En la carta a los Filipenses, que todo lo que antes era ganancia lo considera pérdida por Cristo.',
   'La idea central de la catequesis es que Pablo no fue transformado por un pensamiento sino por un acontecimiento: el encuentro con Cristo resucitado. No fue el fruto de un razonamiento ni de un proceso psicológico.',
   'De ahí saca el Papa una conclusión para nosotros: el cristianismo no es una filosofía ni una moral; solo somos cristianos si nos encontramos con Cristo.',
   'Sigue sirviendo una pregunta sencilla: ¿cuándo y cómo me encontré yo con Jesús? Y otra: ¿le estoy dando ocasión de encontrarme hoy?',
   'Para un cuarto de hora, lee esta catequesis, gratis en la página del Vaticano. La de la semana anterior, del 27 de agosto, cuenta la vida de Pablo antes y después de Damasco.']},
  'en': {'title': 'Saint Paul: the conversion', 'paras': [
   'Between 2008 and 2009, in the year dedicated to Saint Paul, Benedict XVI devoted a series of Wednesday catecheses to him. The one of September 3, 2008, is about what happened on the road to Damascus.',
   'It begins by recalling that Saint Luke tells the episode three times in Acts, in chapters 9, 22 and 26, while Paul, in his letters, refers to it in few words.',
   'In the letter to the Galatians, Paul says God revealed his Son to him so that he might proclaim him among the Gentiles. In the first letter to the Corinthians he says Christ appeared also to him, as to one untimely born. In the letter to the Philippians, that all he once counted gain he now counts loss for Christ.',
   'The central idea is that Paul was not transformed by a thought but by an event: the encounter with the risen Christ. It was not the fruit of reasoning or of a psychological process.',
   'From this the Pope draws a conclusion for us: Christianity is not a philosophy or a moral code; we are Christians only if we encounter Christ.',
   'One simple question still helps: when and how did I meet Jesus? And another: am I giving him the chance to meet me today?',
   'For a quarter of an hour, read the catechesis of the week before, August 27, on Paul’s life before and after Damascus, free on the Vatican website; the September 3 catechesis is linked in Spanish.']}}}

if __name__ == '__main__':
    build(D)
