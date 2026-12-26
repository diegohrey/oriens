import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del domingo 31 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-31'}
IP = {'label': 'Juan Pablo II · Iuvenum Patris, carta en el centenario de la muerte de San Juan Bosco, 31 de enero de 1988 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/letters/1988/documents/hf_jp-ii_let_19880131_iuvenum-patris.html'}
IPEN = {'label': 'John Paul II · Iuvenum Patris, letter for the centenary of Saint John Bosco, January 31, 1988 (vatican.va, in Spanish)', 'url': IP['url']}
IPLA = {'label': 'Ioannes Paulus II · Iuvenum Patris (vatican.va, textus Latinus)', 'url': 'https://www.vatican.va/content/john-paul-ii/la/apost_letters/1988/documents/hf_jp-ii_apl_19880131_iuvenum-patris.html'}

AM = ('Señor Jesús, / hoy es domingo. // '
      'En la sinagoga de Cafarnaún / enseñabas con autoridad, / no como los maestros de la ley, / y la gente se admiraba. // '
      'Un hombre tenía un espíritu impuro, / y tú le dijiste: / cállate y sal de él. / Y el mal tuvo que obedecerte. // '
      'Hoy el salmo nos pide: / ojalá escuchen hoy su voz, / no endurezcan el corazón. // '
      'Hoy recordamos también a San Juan Bosco, / el padre de los jóvenes pobres de Turín. / Él enseñaba que la educación es cosa del corazón. // '
      'Señor, / libra a nuestros jóvenes de todo lo que los esclaviza / y de lo que les quita la alegría. / Danos padres y maestros / que eduquen con razón, / con fe / y con amor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Don Bosco les decía a sus muchachos: / me basta que sean jóvenes / para quererlos con toda mi alma. // '
      'Esta noche reza por un joven que conozcas: / un hijo, / un sobrino, / un alumno, / un vecino. / Ponlo en las manos de María Auxiliadora. // '
      'Y si algo en tu corazón se ha endurecido, / pídele a Jesús que hable / con su autoridad de amor. // '
      'San Juan Bosco, / ruega por los jóvenes. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today is Sunday. In the synagogue of Capernaum you taught with authority, not like the scribes, and the people were amazed. A man had an unclean spirit, and you said to it: be quiet and come out of him. And evil had to obey you. '
         'Today the psalm asks us: if today you hear his voice, harden not your hearts. Today we also remember Saint John Bosco, the father of the poor young people of Turin. He taught that education is a matter of the heart. '
         'Lord, free our young people from all that enslaves them and from what takes away their joy. Give us parents and teachers who educate with reason, with faith and with love. Amen.')

D = {'date': '2027-01-31', 'slug': 'iv-domingo-del-tiempo-ordinario', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'IV Domingo del Tiempo Ordinario', 'title': 'Jesús enseña con autoridad · con San Juan Bosco', 'am': AM, 'pm': PM,
  'liturgy': 'IV Domingo del tiempo ordinario, ciclo B · Dt 18,15-20; Sal 95; 1 Cor 7,32-35; Mc 1,21-28 · se recuerda a San Juan Bosco',
  'virtue': 'La escucha que no endurece el corazón',
  'gesture': 'Hoy reza por un joven que conozcas y dile una palabra de ánimo.',
  'life': ['En el Evangelio de este domingo, Jesús entra un sábado en la sinagoga de Cafarnaún y se pone a enseñar. La gente se asombra, porque enseña con autoridad, no como los escribas. Un hombre con un espíritu impuro grita, y Jesús le manda: «Cállate y sal de él». Todos se preguntan qué es esa doctrina nueva, que hasta los espíritus impuros obedecen.',
           'En la primera lectura, Moisés anuncia que Dios suscitará un profeta como él, y que a ese profeta habrá que escucharlo. El salmo 95 lo repite: «Ojalá escuchéis hoy su voz: no endurezcáis el corazón». La Iglesia ve en Jesús ese profeta definitivo.',
           'Este domingo cae el 31 de enero, día de San Juan Bosco, que partió al cielo en Turín en esa misma fecha de 1888, con casi setenta y tres años. Perdió a su padre siendo niño y lo educó su madre. Ya sacerdote en Turín, visitaba a los jóvenes en las cárceles, y en 1841 empezó su obra con una sencilla catequesis.',
           'De aquella catequesis nació el oratorio, con escuela, talleres y juegos para los muchachos pobres. Fundó la Sociedad de San Francisco de Sales, los salesianos, y con Santa María Dominica Mazzarello la rama femenina. Su método, que llamaba sistema preventivo, se apoyaba en la razón, la religión y el amor. Pío XI lo canonizó en 1934.'],
  'facts': ['El Evangelio de este domingo, ciclo B, es Marcos 1,21-28: Jesús enseña con autoridad en Cafarnaún.', 'Don Bosco empezó su obra en Turín en 1841 con una sencilla catequesis, recuerda Juan Pablo II.', 'Pío XI canonizó a Don Bosco en 1934.'],
  'book': {'title': 'Iuvenum Patris', 'author': 'Juan Pablo II, 1988', 'quote': 'La educación es cosa de corazón.', 'cite': 'Iuvenum Patris, citando a San Juan Bosco', 'note': 'La carta de Juan Pablo II en el centenario de Don Bosco: su vida, su sistema preventivo y lo que pide hoy a padres y educadores.'},
  'sources': [EV, IP],
  'nameNote': '«Autoridad» viene del latín auctoritas, y esta de augere, «hacer crecer». La autoridad de Jesús hace crecer a quien lo escucha.'},
 'en': {'name': 'Fourth Sunday in Ordinary Time', 'title': 'Jesus teaches with authority · with Saint John Bosco', 'prayer': PR_EN,
  'liturgy': 'Fourth Sunday in Ordinary Time, Year B · Deut 18:15-20; Ps 95; 1 Cor 7:32-35; Mk 1:21-28 · Saint John Bosco is remembered',
  'virtue': 'Listening that does not harden the heart',
  'gesture': 'Today pray for a young person you know and give them a word of encouragement.',
  'life': ['In this Sunday’s Gospel, Jesus enters the synagogue of Capernaum on the sabbath and begins to teach. The people are astonished, because he teaches with authority, not like the scribes. A man with an unclean spirit cries out, and Jesus commands: “Be quiet, and come out of him.” Everyone asks what this new teaching is, that even unclean spirits obey.',
           'In the first reading, Moses announces that God will raise up a prophet like him, and that this prophet must be heard. Psalm 95 repeats it: “If today you hear his voice, harden not your hearts.” The Church sees Jesus as that definitive prophet.',
           'This Sunday falls on January 31, the day of Saint John Bosco, who went to heaven in Turin on that same date in 1888, at almost seventy-three. He lost his father as a child and was raised by his mother. As a priest in Turin he visited young people in prison, and in 1841 he began his work with a simple catechism class.',
           'From that class grew the oratory, with school, workshops and games for poor boys. He founded the Society of Saint Francis de Sales, the Salesians, and with Saint Mary Domenica Mazzarello the women’s branch. His method, which he called the preventive system, rested on reason, religion and loving kindness. Pius XI canonized him in 1934.'],
  'facts': ['This Sunday’s Gospel, Year B, is Mark 1:21-28: Jesus teaches with authority in Capernaum.', 'Don Bosco began his work in Turin in 1841 with a simple catechism class, as John Paul II recalls.', 'Pius XI canonized Don Bosco in 1934.'],
  'book': {'title': 'Iuvenum Patris', 'author': 'John Paul II, 1988', 'quote': 'Education is a matter of the heart.', 'cite': 'Iuvenum Patris, quoting Saint John Bosco', 'note': 'John Paul II’s letter for the centenary of Don Bosco: his life, his preventive system and what it asks of parents and educators today.'},
  'sources': [IPEN, IPLA],
  'nameNote': '“Authority” comes from the Latin auctoritas, from augere, “to make grow.” Jesus’ authority makes those who listen to him grow.'},
 'short': {
  'it': ('IV Domenica del Tempo Ordinario', 'Gesù insegna con autorità', 'Oggi prega per un giovane che conosci.', 'Signore Gesù, libera i nostri giovani da ciò che li rende schiavi. Amen.', 'A Cafarnao Gesù insegna con autorità; oggi si ricorda anche san Giovanni Bosco.', 'L’ascolto che non indurisce il cuore'),
  'pt': ('IV Domingo do Tempo Comum', 'Jesus ensina com autoridade', 'Hoje reza por um jovem que conheces.', 'Senhor Jesus, liberta os nossos jovens do que os escraviza. Amém.', 'Em Cafarnaum Jesus ensina com autoridade; hoje recorda-se também São João Bosco.', 'A escuta que não endurece o coração'),
  'fr': ('IVe dimanche du Temps ordinaire', 'Jésus enseigne avec autorité', 'Aujourd’hui, prie pour un jeune que tu connais.', 'Seigneur Jésus, libère nos jeunes de ce qui les asservit. Amen.', 'À Capharnaüm, Jésus enseigne avec autorité ; on fait aussi mémoire de saint Jean Bosco.', 'L’écoute qui n’endurcit pas le cœur'),
  'de': ('Vierter Sonntag im Jahreskreis', 'Jesus lehrt mit Vollmacht', 'Bete heute für einen jungen Menschen, den du kennst.', 'Herr Jesus, befreie unsere Jugend von allem, was sie versklavt. Amen.', 'In Kafarnaum lehrt Jesus mit Vollmacht; heute ist auch der Tag des hl. Johannes Bosco.', 'Hören, das das Herz nicht verhärtet'),
  'la': ('Dominica IV per annum', 'Docebat quasi potestatem habens', 'Hodie ora pro iuvene quem nosti.', 'Domine Iesu, libera iuvenes nostros. Amen.', '«Erat docens eos quasi potestatem habens.»', 'Auditio quae cor non obdurat')},
 'bookShort': ('Iuvenum Patris', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «autoridad»', 'la': 'Quid significet «auctoritas»', 'en': 'What “authority” means', 'it': 'Che cosa significa «autorità»', 'pt': 'O que significa «autoridade»', 'fr': 'Ce que signifie « autorité »', 'de': 'Was „Vollmacht“ bedeutet', 'pl': 'Co znaczy „władza”', 'tl': 'Ano ang kahulugan ng «kapangyarihan»', 'sw': 'Maana ya «mamlaka»'},
 'names': {'la': 'auctoritas', 'es': 'autoridad', 'it': 'autorità', 'pt': 'autoridade', 'fr': 'autorité', 'en': 'authority', 'de': 'Vollmacht', 'pl': 'władza', 'tl': 'kapangyarihan', 'sw': 'mamlaka'},
 'feast': k('Domingo 31 de enero de 2027', 'Sunday, January 31, 2027', 'Domenica 31 gennaio 2027', 'Domingo, 31 de janeiro de 2027', 'Dimanche 31 janvier 2027', 'Sonntag, 31. Januar 2027', 'Dominica XXXI Ianuarii MMXXVII'),
 'places': [
  {'lat': 32.8803, 'lon': 35.5733, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cafarnaún', 'Jesús enseña con autoridad en la sinagoga.'), ('en', 'Capernaum', 'Jesus teaches with authority in the synagogue.'), ('it', 'Cafarnao', 'Gesù insegna con autorità.'), ('pt', 'Cafarnaum', 'Jesus ensina com autoridade.'), ('fr', 'Capharnaüm', 'Jésus enseigne avec autorité.'), ('de', 'Kafarnaum', 'Jesus lehrt mit Vollmacht.'), ('la', 'Capharnaum', 'Docet cum potestate.')]}},
  {'lat': 45.0703, 'lon': 7.6869, 'year': '1841', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Turín', 'Don Bosco empieza su oratorio.'), ('en', 'Turin', 'Don Bosco begins his oratory.'), ('it', 'Torino', 'Don Bosco inizia l’oratorio.'), ('pt', 'Turim', 'Dom Bosco começa o oratório.'), ('fr', 'Turin', 'Don Bosco commence son oratoire.'), ('de', 'Turin', 'Don Bosco beginnt sein Oratorium.'), ('la', 'Augusta Taurinorum', 'Oratorium incipit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del IV domingo', 'lead': 'El salmo 95 del día, «Venid, aclamemos al Señor», como la Iglesia lo canta cada mañana; la oración más antigua a la Virgen, «Bajo tu amparo», tan querida por Don Bosco y su devoción a María Auxiliadora; y el «Cristo vence», para el Señor que manda incluso sobre el mal.'},
                'en': {'title': 'Music for the Fourth Sunday', 'lead': 'The day’s Psalm 95, “Come, let us sing to the Lord,” as the Church sings it every morning; the oldest prayer to Our Lady, “We fly to thy protection,” dear to Don Bosco and his devotion to Mary Help of Christians; and “Christ conquers,” for the Lord whom even evil obeys.'}},
 'hymns': [
  {'title': 'Venite, exsultemus Domino', 'lang': 'la', 'sub': k('Invitatorio: salmo 95 en canto gregoriano', 'Invitatory: Psalm 95 in Gregorian chant', 'Invitatorio, salmo 95', 'Invitatório, salmo 95', 'Invitatoire, psaume 95', 'Invitatorium, Psalm 95', 'Invitatorium'),
   'note': k('El salmo responsorial de hoy, con que la Iglesia empieza cada día su oración: «Ojalá escuchéis hoy su voz».', 'Today’s responsorial psalm, with which the Church begins her prayer each day: “If today you hear his voice.”', '', '', '', '', ''),
   'latin': ['Venite, exsultemus Domino,\niubilemus Deo salutari nostro.'],
   'tr': k(['Venid, aclamemos al Señor,\ndemos vítores a la Roca que nos salva.'], ['Come, let us sing to the Lord,\nlet us shout for joy to the Rock who saves us.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Schola liturgiczna WSD Paulinów', 'chant', 'https://www.youtube.com/watch?v=v8j2jfunun4')]},
  {'title': 'Sub tuum praesidium', 'lang': 'la', 'sub': k('La oración más antigua a la Virgen', 'The oldest prayer to Our Lady', 'La più antica preghiera alla Vergine', 'A mais antiga oração à Virgem', 'La plus ancienne prière à la Vierge', 'Das älteste Mariengebet', 'Antiphona'),
   'note': k('«Bajo tu amparo nos acogemos, santa Madre de Dios», cantada en la apertura del Sínodo de los Obispos sobre los jóvenes, en 2018.', '“We fly to thy protection, O holy Mother of God,” sung at the opening of the Synod of Bishops on young people in 2018.', '', '', '', '', ''),
   'latin': ['Sub tuum praesidium confugimus,\nsancta Dei Genetrix.'],
   'tr': k(['Bajo tu amparo nos acogemos,\nsanta Madre de Dios.'], ['We fly to thy protection,\nO holy Mother of God.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Apertura del Sínodo de 2018, Catholic Sat', 'choir', 'https://www.youtube.com/watch?v=IolGSP2thHo')]},
  {'title': 'Christus vincit', 'lang': 'la', 'sub': k('Laudes regiae, aclamaciones a Cristo Rey', 'Laudes regiae, acclamations to Christ the King', 'Laudes regiae', 'Laudes regiae', 'Laudes regiae', 'Laudes regiae', 'Laudes regiae'),
   'note': k('«Cristo vence, Cristo reina, Cristo impera»: para el Señor que, en el Evangelio de hoy, manda sobre el mal.', '“Christ conquers, Christ reigns, Christ commands”: for the Lord who, in today’s Gospel, has power over evil.', '', '', '', '', ''),
   'listen': [listen('TradOrganist', 'chant', 'https://www.youtube.com/watch?v=k2iexF0JfIw')]}],
 'playlistLabel': k('IV domingo: escucha las tres piezas seguidas', 'Fourth Sunday: play all three pieces', 'IV domenica: ascolta tutti i brani', 'IV domingo: ouve todas as peças', 'IVe dimanche : écoute les trois pièces', 'Vierter Sonntag: alle Stücke anhören', 'Dominica IV: omnia audi'),
 'bookDeep': {'links': [IP | {'lang': 'es'}, IPLA | {'lang': 'la'}],
  'es': {'title': 'Iuvenum Patris', 'paras': [
   'El 31 de enero de 1988, cien años después de la partida de Don Bosco, Juan Pablo II escribió una carta al superior de los salesianos. La tituló Iuvenum Patris, «padre de los jóvenes».',
   'La primera parte presenta a Don Bosco como amigo de los jóvenes. Recuerda el Turín de su tiempo, con ciudades que crecían y muchachos explotados en el trabajo. Cuenta cómo de una simple catequesis en 1841 nació el oratorio, con escuela, talleres y juegos, y cómo en su vida la santidad y la educación fueron una misma cosa.',
   'La segunda parte explica el sistema preventivo. No es un método para vigilar, sino para promover el bien desde dentro, confiando en lo que cada joven lleva en sí. Se apoya en tres pilares: la razón, la religión y el amor. Y pide cercanía: estar con los jóvenes, hablar con ellos, compartir su alegría.',
   'De ahí sale la frase de Don Bosco que el Papa recuerda: la educación es cosa de corazón. Y aquella otra que él dirigía a sus muchachos: me basta que seáis jóvenes para que os quiera con toda mi alma.',
   'La tercera parte habla de hoy. Pide a los educadores salir al encuentro de los jóvenes, sobre todo de los más pobres, y recuerda el papel de la familia, la escuela, el trabajo y las asociaciones. También pide acompañarlos personalmente en su vida espiritual.',
   'Al final nombra los peligros que acechan a los jóvenes, como la droga y la violencia, y confía a los educadores al Espíritu Santo y a María.',
   'La carta está gratis en la página del Vaticano. Se lee en una media hora, y sirve a cualquier padre, maestro o catequista.']},
  'en': {'title': 'Iuvenum Patris', 'paras': [
   'On January 31, 1988, a hundred years after Don Bosco went to heaven, John Paul II wrote a letter to the superior of the Salesians. He called it Iuvenum Patris, “father of the young.”',
   'The first part presents Don Bosco as a friend of youth. It recalls the Turin of his day, with growing cities and boys exploited at work. It tells how the oratory, with school, workshops and games, was born in 1841 from a simple catechism class, and how holiness and education were one and the same in his life.',
   'The second part explains the preventive system. It is not a method for watching over the young, but for fostering good from within, trusting what each young person carries inside. It rests on three pillars: reason, religion and loving kindness. And it asks for closeness: being with the young, talking with them, sharing their joy.',
   'From this comes the saying of Don Bosco the Pope recalls: education is a matter of the heart. And the other one he addressed to his boys: it is enough for me that you are young for me to love you with all my soul.',
   'The third part speaks of today. It asks educators to go out to meet the young, especially the poorest, and recalls the role of the family, school, work and associations. It also asks that they be accompanied personally in their spiritual life.',
   'At the end it names the dangers that threaten young people, such as drugs and violence, and entrusts educators to the Holy Spirit and to Mary.',
   'The letter is free on the Vatican website, in Spanish and Latin among other languages. It takes about half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
