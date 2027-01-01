import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 1 de junio de 2027: San Justino, mártir', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-01'}
BX = {'label': 'Benedicto XVI · Audiencia general del 21 de marzo de 2007: San Justino (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070321.html'}
BXEN = {'label': 'Benedict XVI · General Audience, March 21, 2007: Saint Justin (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070321.html'}

AM = ('Señor Jesús, / hoy te quisieron tender una trampa / y te preguntaron si era lícito pagar el impuesto al César. / Tú pediste una moneda y preguntaste: / ¿de quién es esta imagen y esta inscripción? / Del César, te dijeron. / Y tú, que conocías su hipocresía, respondiste: / dad al César lo que es del César, / y a Dios lo que es de Dios. // '
      'Señor, / yo llevo tu imagen, / porque tú me creaste. / Que hoy te dé lo que es tuyo: / mi corazón, mi tiempo y mi vida. / Como San Justino, / que buscó la verdad hasta encontrarte, / dame amor a la verdad, / y valor para decirla con respeto / a los que piensan distinto, / sin miedo y sin soberbia. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / dichoso el hombre que teme al Señor. // '
      'Hoy recordamos a San Justino, / un filósofo que buscó la verdad / hasta encontrar a Cristo. / Enseñaba gratis en Roma, / y escribió cómo celebraban los cristianos la misa / el día llamado del sol, el domingo. / Dio la vida por Cristo en Roma. // '
      'Esta noche, / antes de dormir, / da gracias a Dios por la verdad que te ha enseñado. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today they tried to trap you and asked whether it was lawful to pay the census tax to Caesar. You asked for a coin and said: whose image and inscription is this? Caesar’s, they told you. And you answered: repay to Caesar what belongs to Caesar and to God what belongs to God. '
         'Lord, I bear your image, because you created me. May I give you today what is yours: my heart, my time and my life. Like Saint Justin, who sought the truth until he found you, give me love for the truth, and courage to speak it respectfully to those who think differently, without fear and without pride. Amen.')

D = {'date': '2027-06-01', 'slug': 'san-justino', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Justino, mártir', 'title': 'El filósofo que encontró la verdad', 'am': AM, 'pm': PM,
  'liturgy': 'San Justino · Tob 2,9-14; Sal 111; Mc 12,13-17',
  'virtue': 'Amor a la verdad',
  'gesture': 'Hoy responde con respeto a alguien que piensa distinto de ti.',
  'life': ['Justino nació hacia el año 100 en Flavia Neápolis, la antigua Siquem, en Samaría. De familia pagana, pasó muchos años buscando la verdad en las escuelas de los filósofos griegos, sin quedar satisfecho.',
           'Cuenta él mismo que un día, paseando junto al mar, un anciano le habló de los profetas de Israel y de Cristo, y le dijo que la razón sola no basta para llegar a Dios. Justino leyó las Escrituras y se hizo cristiano, convencido de haber encontrado la verdadera filosofía.',
           'Abrió una escuela en Roma, donde enseñaba la fe gratis. Escribió dos «Apologías» para defender a los cristianos ante el emperador, y el «Diálogo con Trifón», una conversación con un judío. En la primera Apología describe cómo se reunían los cristianos para la Eucaristía «el día llamado del sol», el domingo.',
           'Hacia el año 165, bajo el emperador Marco Aurelio, fue denunciado y juzgado en Roma junto con otros cristianos. Se negó a ofrecer sacrificios a los ídolos y dio la vida por Cristo. Enseñó que en todo hombre hay una semilla del Verbo, del Logos de Dios.'],
  'facts': ['Nació hacia el año 100 en Samaría.', 'Enseñaba la fe gratis en una escuela de Roma.', 'Describió la misa del domingo, «el día llamado del sol».'],
  'book': {'title': 'San Justino', 'author': 'Benedicto XVI, 2007', 'quote': 'Todo hombre, como criatura racional, participa del Logos, lleva en sí una «semilla» y puede vislumbrar la verdad.', 'cite': 'Audiencia general del 21 de marzo de 2007', 'note': 'La catequesis de Benedicto XVI sobre el filósofo que unió la razón y la fe.'},
  'sources': [EV, BX],
  'nameNote': 'Justino viene del latín «iustus»: justo.'},
 'en': {'name': 'Saint Justin, Martyr', 'title': 'The philosopher who found the truth', 'prayer': PR_EN,
  'liturgy': 'Saint Justin · Tb 2:9-14; Ps 112; Mk 12:13-17',
  'virtue': 'Love of truth',
  'gesture': 'Today answer respectfully someone who thinks differently from you.',
  'life': ['Justin was born around 100 in Flavia Neapolis, ancient Shechem, in Samaria. From a pagan family, he spent many years seeking the truth in the schools of the Greek philosophers, without being satisfied.',
           'He himself tells that one day, walking by the sea, an old man spoke to him of the prophets of Israel and of Christ, and told him that reason alone is not enough to reach God. Justin read the Scriptures and became a Christian, convinced he had found the true philosophy.',
           'He opened a school in Rome, where he taught the faith for free. He wrote two “Apologies” to defend Christians before the emperor, and the “Dialogue with Trypho,” a conversation with a Jew. In the First Apology he describes how Christians gathered for the Eucharist “on the day called of the sun,” Sunday.',
           'Around 165, under the emperor Marcus Aurelius, he was denounced and tried in Rome with other Christians. He refused to offer sacrifice to idols and gave his life for Christ. He taught that in every person there is a seed of the Word, the Logos of God.'],
  'facts': ['He was born around 100 in Samaria.', 'He taught the faith for free in a school in Rome.', 'He described Sunday Mass, “the day called of the sun.”'],
  'book': {'title': 'Saint Justin', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on the philosopher who united reason and faith.'},
  'sources': [BXEN],
  'nameNote': 'Justin comes from the Latin “iustus”: just.'},
 'short': {
  'it': ('San Giustino, martire', 'Il filosofo che trovò la verità', 'Oggi rispondi con rispetto a chi la pensa diversamente.', 'Signore, dammi amore per la verità. Amen.', 'Descrisse la messa della domenica.', 'Amore per la verità'),
  'pt': ('São Justino, mártir', 'O filósofo que encontrou a verdade', 'Hoje responde com respeito a quem pensa diferente.', 'Senhor, dá-me amor à verdade. Amém.', 'Descreveu a missa do domingo.', 'Amor à verdade'),
  'fr': ('Saint Justin, martyr', 'Le philosophe qui trouva la vérité', 'Aujourd’hui, réponds avec respect à quelqu’un qui pense autrement.', 'Seigneur, donne-moi l’amour de la vérité. Amen.', 'Il décrivit la messe du dimanche.', 'Amour de la vérité'),
  'de': ('Heiliger Justin, Märtyrer', 'Der Philosoph, der die Wahrheit fand', 'Antworte heute respektvoll jemandem, der anders denkt.', 'Herr, schenke mir Liebe zur Wahrheit. Amen.', 'Er beschrieb die Sonntagsmesse.', 'Liebe zur Wahrheit'),
  'la': ('Sanctus Iustinus, martyr', 'Philosophus qui veritatem invenit', 'Hodie aliter sentienti cum reverentia responde.', 'Domine, da mihi amorem veritatis. Amen.', 'Missam dominicalem descripsit.', 'Amor veritatis')},
 'bookShort': ('De S. Iustino', 'Benedictus XVI'),
 'names': {'la': 'Iustinus', 'es': 'Justino', 'it': 'Giustino', 'pt': 'Justino', 'fr': 'Justin', 'en': 'Justin', 'de': 'Justin', 'pl': 'Justyn', 'tl': 'Justino', 'sw': 'Yustino'},
 'feast': k('1 de junio', 'June 1', '1 giugno', '1 de junho', '1er juin', '1. Juni', 'Kalendis Iuniis'),
 'places': [
  {'lat': 32.2211, 'lon': 35.2544, 'year': '100', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nablus, la antigua Siquem', 'Donde nació.'), ('en', 'Nablus, ancient Shechem', 'Where he was born.'), ('it', 'Nablus, antica Sichem', 'Vi nacque.'), ('pt', 'Nablus, antiga Siquém', 'Ali nasceu.'), ('fr', 'Naplouse, l’antique Sichem', 'Il y naquit.'), ('de', 'Nablus, das alte Sichem', 'Geburtsort.'), ('la', 'Flavia Neapolis', 'Natus est.')]}},
  {'lat': 41.8902, 'lon': 12.4922, 'year': '165', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Su escuela y su martirio.'), ('en', 'Rome', 'His school and his martyrdom.'), ('it', 'Roma', 'Scuola e martirio.'), ('pt', 'Roma', 'Escola e martírio.'), ('fr', 'Rome', 'Son école et son martyre.'), ('de', 'Rom', 'Schule und Martyrium.'), ('la', 'Roma', 'Schola et martyrium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Justino', 'lead': '«Phôs hilarón», «luz gozosa», uno de los himnos cristianos más antiguos, en griego, como la lengua en que escribió Justino; «Aeterne rerum conditor», el himno de San Ambrosio al Creador que trae el día, y «Gustate et videte», «gustad y ved qué bueno es el Señor», por la Eucaristía que él describió.'},
                'en': {'title': 'Music for Saint Justin', 'lead': '“Phos hilaron,” “joyful light,” one of the oldest Christian hymns, in Greek, the language Justin wrote in; “Aeterne rerum conditor,” Saint Ambrose’s hymn to the Creator who brings the day; and “Gustate et videte,” “taste and see that the Lord is good,” for the Eucharist he described.'}},
 'hymns': [
  {'title': 'Phôs hilarón · Luz gozosa', 'lang': 'grc', 'sub': k('Himno cristiano griego de los primeros siglos', 'Early Christian Greek hymn', 'Inno cristiano greco dei primi secoli', 'Hino cristão grego dos primeiros séculos', 'Hymne chrétienne grecque des premiers siècles', 'Frühchristlicher griechischer Hymnus', 'Hymnus Graecus antiquus'),
   'note': k('«Luz gozosa de la santa gloria del Padre»: un canto de los cristianos de los primeros siglos.', '“Joyful light of the holy glory of the Father”: a song of the Christians of the first centuries.', '', '', '', '', ''),
   'listen': [listen('Miraculum Rosarum', 'eastern', 'https://www.youtube.com/watch?v=vLUEDtsshY0')]},
  {'title': 'Aeterne rerum conditor', 'lang': 'la', 'sub': k('Himno de San Ambrosio', 'Hymn of Saint Ambrose', 'Inno di sant’Ambrogio', 'Hino de Santo Ambrósio', 'Hymne de saint Ambroise', 'Hymnus des hl. Ambrosius', 'Hymnus'),
   'note': k('«Eterno Creador del mundo, que gobiernas la noche y el día»: el himno del amanecer de la Iglesia antigua.', '“Eternal Creator of the world, who rule night and day”: the dawn hymn of the ancient Church.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=UMxSmR1GM18')]},
  {'title': 'Gustate et videte', 'lang': 'la', 'sub': k('Antífona de comunión', 'Communion antiphon', 'Antifona di comunione', 'Antífona de comunhão', 'Antienne de communion', 'Kommunionantiphon', 'Communio'),
   'note': k('«Gustad y ved qué bueno es el Señor»: por la Eucaristía del domingo que Justino describió.', '“Taste and see that the Lord is good”: for the Sunday Eucharist Justin described.', '', '', '', '', ''),
   'listen': [listen('Euterpe', 'choir', 'https://www.youtube.com/watch?v=CcmHDUwD9Jc')]}],
 'playlistLabel': k('San Justino: escucha las tres piezas seguidas', 'Saint Justin: play all three pieces', 'San Giustino: ascolta tutti i brani', 'São Justino: ouve todas as peças', 'Saint Justin : écoute les trois pièces', 'Hl. Justin: alle Stücke anhören', 'S. Iustinus: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'San Justino', 'paras': [
   'El 21 de marzo de 2007, Benedicto XVI dedicó su catequesis a San Justino, filósofo y mártir, el más importante de los apologistas del siglo II, los escritores que defendían la fe ante la cultura de su tiempo.',
   'Cuenta que nació hacia el año 100 en Samaría y que buscó la verdad durante mucho tiempo en las escuelas filosóficas griegas.',
   'Relata su conversión: un anciano que encontró junto al mar le mostró que el esfuerzo humano solo no basta para llegar a Dios, y lo llevó a los profetas. Así se hizo cristiano.',
   'Explica que fundó en Roma una escuela donde enseñaba gratis la fe como la verdadera filosofía, y que de sus obras nos quedan las dos Apologías y el Diálogo con Trifón.',
   'Presenta su gran idea: el Logos, la Razón eterna de Dios, está presente en todos los hombres como una semilla, y por eso en la filosofía griega hay destellos de verdad que Cristo lleva a su plenitud.',
   'Termina aplicando su enseñanza a hoy: Cristo es la verdad, no la costumbre, y eso vale también ante el relativismo de nuestro tiempo.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Justin', 'paras': [
   'On March 21, 2007, Benedict XVI devoted his catechesis to Saint Justin, philosopher and martyr, the most important of the second-century apologists, the writers who defended the faith before the culture of their time.',
   'He tells that he was born around 100 in Samaria and that he sought the truth for a long time in the Greek philosophical schools.',
   'He recounts his conversion: an old man he met by the sea showed him that human effort alone is not enough to reach God, and led him to the prophets. So he became a Christian.',
   'He explains that he founded a school in Rome where he taught the faith for free as the true philosophy, and that of his works we have the two Apologies and the Dialogue with Trypho.',
   'He presents his great idea: the Logos, the eternal Reason of God, is present in all people as a seed, and so in Greek philosophy there are glimmers of truth that Christ brings to fullness.',
   'He ends by applying his teaching to today: Christ is the truth, not custom, and this holds also before the relativism of our time.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
