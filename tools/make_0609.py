import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 9 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-09'}
VN = {'label': 'Vatican News · Santos del 9 de junio: San Efrén, diácono y doctor de la Iglesia', 'url': 'https://www.vaticannews.va/es/santos/06/09.html'}
BX = {'label': 'Benedicto XVI · Audiencia general del 28 de noviembre de 2007: San Efrén (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20071128.html'}
BXEN = {'label': 'Benedict XVI · General Audience, November 28, 2007: Saint Ephrem (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20071128.html'}

AM = ('Señor Jesús, / hoy nos dices: / no creáis que he venido a abolir la ley o los profetas. / No he venido a abolir, / sino a dar plenitud. / Os aseguro que antes pasarán el cielo y la tierra / que deje de cumplirse una sola letra de la ley. / El que se salte uno solo de estos mandamientos más pequeños / y lo enseñe así a los hombres / será el menor en el reino de los cielos. / Pero quien los cumpla y los enseñe / será grande en el reino de los cielos. // '
      'Señor, / como San Efrén, / que cantó tu palabra con su vida y con sus himnos, / enséñame a cumplir tus mandamientos con amor / y a alabarte con alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / santo eres, Señor, Dios nuestro. // '
      'Hoy recordamos a San Efrén, / un diácono de Siria / que vivió hace más de mil seiscientos años. / Escribió cientos de himnos para enseñar la fe, / y lo llaman la cítara del Espíritu Santo. / Se contagió de la peste cuidando a los enfermos. // '
      'Esta noche, / antes de dormir, / canta o reza despacio un canto que te guste. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: do not think that I have come to abolish the law or the prophets. I have come not to abolish but to fulfill. Amen, I say to you, until heaven and earth pass away, not the smallest letter of the law will pass. Whoever breaks one of the least of these commandments and teaches others to do so will be called least in the kingdom of heaven. But whoever obeys and teaches these commandments will be called greatest in the kingdom of heaven. '
         'Lord, like Saint Ephrem, who sang your word with his life and his hymns, teach me to keep your commandments with love and to praise you with joy. Amen.')

D = {'date': '2027-06-09', 'slug': 'san-efren', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Efrén, diácono y doctor de la Iglesia', 'title': 'La cítara del Espíritu Santo', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la X semana del tiempo ordinario · 2 Cor 3,4-11; Sal 98; Mt 5,17-19',
  'virtue': 'Alabanza',
  'gesture': 'Hoy canta o reza un himno a Dios.',
  'life': ['Efrén nació hacia el año 306 en Nísibis, en la antigua Mesopotamia, en la actual frontera entre Turquía y Siria, en una familia cristiana. Creció junto al obispo Santiago de Nísibis y ayudó a fundar la escuela teológica de la ciudad.',
           'Fue diácono toda su vida y vivió en pobreza y virginidad. Según la tradición, no quiso ser ordenado sacerdote, y se dedicó a predicar y a enseñar la fe. Cuando Nísibis pasó a manos de los persas, en el año 363, se trasladó a Edesa.',
           'Escribió en siríaco, una lengua hermana del arameo que hablaba Jesús, cientos de himnos y poemas para explicar la fe y defenderla de los errores. Los hacía cantar a coros de mujeres en la liturgia. Por eso lo llaman la cítara del Espíritu Santo.',
           'En el año 373, mientras cuidaba a los enfermos de una epidemia de peste en Edesa, se contagió y partió a la casa del Padre. El papa Benedicto XV lo declaró doctor de la Iglesia en 1920.'],
  'facts': ['Escribió en siríaco, lengua hermana del arameo de Jesús.', 'Lo llaman la cítara del Espíritu Santo.', 'Benedicto XV lo declaró doctor de la Iglesia en 1920.'],
  'book': {'title': 'Catequesis sobre San Efrén', 'author': 'Benedicto XVI, 2007', 'quote': 'Lo específico de su trabajo consiste en que unió teología y poesía.', 'cite': 'Audiencia general del 28 de noviembre de 2007', 'note': 'Benedicto XVI presenta la vida y los himnos de San Efrén, y cita algunos de sus versos.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Efrén viene del hebreo «Efraín»: fecundo, el que da fruto.'},
 'en': {'name': 'Saint Ephrem, Deacon and Doctor of the Church', 'title': 'The harp of the Holy Spirit', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Tenth Week in Ordinary Time · 2 Cor 3:4-11; Ps 99; Mt 5:17-19',
  'virtue': 'Praise',
  'gesture': 'Today sing or pray a hymn to God.',
  'life': ['Ephrem was born around 306 in Nisibis, in ancient Mesopotamia, on today’s border between Turkey and Syria, into a Christian family. He grew up beside Bishop James of Nisibis and helped found the city’s theological school.',
           'He was a deacon all his life and lived in poverty and virginity. According to tradition, he did not want to be ordained a priest, and dedicated himself to preaching and teaching the faith. When Nisibis passed to the Persians in 363, he moved to Edessa.',
           'He wrote in Syriac, a sister language of the Aramaic Jesus spoke, hundreds of hymns and poems to explain the faith and defend it from error. He had them sung by choirs of women in the liturgy. That is why he is called the harp of the Holy Spirit.',
           'In 373, while caring for the sick during a plague in Edessa, he caught the illness and went home to the Father. Pope Benedict XV declared him a Doctor of the Church in 1920.'],
  'facts': ['He wrote in Syriac, a sister language of Jesus’ Aramaic.', 'He is called the harp of the Holy Spirit.', 'Benedict XV declared him a Doctor of the Church in 1920.'],
  'book': {'title': 'Catechesis on Saint Ephrem', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI presents the life and hymns of Saint Ephrem, and quotes some of his verses.'},
  'sources': [BXEN],
  'nameNote': 'Ephrem comes from the Hebrew “Ephraim”: fruitful.'},
 'short': {
  'it': ('Sant’Efrem, diacono e dottore della Chiesa', 'La cetra dello Spirito Santo', 'Oggi canta o prega un inno a Dio.', 'Signore, insegnami a lodarti con gioia. Amen.', 'Dottore della Chiesa dal 1920.', 'Lode'),
  'pt': ('Santo Efrém, diácono e doutor da Igreja', 'A cítara do Espírito Santo', 'Hoje canta ou reza um hino a Deus.', 'Senhor, ensina-me a louvar-te com alegria. Amém.', 'Doutor da Igreja desde 1920.', 'Louvor'),
  'fr': ('Saint Éphrem, diacre et docteur de l’Église', 'La harpe de l’Esprit Saint', 'Aujourd’hui, chante ou prie un hymne à Dieu.', 'Seigneur, apprends-moi à te louer avec joie. Amen.', 'Docteur de l’Église depuis 1920.', 'Louange'),
  'de': ('Heiliger Ephräm, Diakon und Kirchenlehrer', 'Die Harfe des Heiligen Geistes', 'Sing oder bete heute einen Hymnus.', 'Herr, lehre mich, dich mit Freude zu loben. Amen.', 'Kirchenlehrer seit 1920.', 'Lobpreis'),
  'la': ('Sanctus Ephraem, diaconus et Ecclesiae doctor', 'Cithara Spiritus Sancti', 'Hodie hymnum Deo cane.', 'Domine, doce me te cum gaudio laudare. Amen.', 'Ecclesiae doctor.', 'Laus')},
 'bookShort': ('De sancto Ephraem', 'Benedictus XVI'),
 'names': {'la': 'Ephraem', 'es': 'Efrén', 'it': 'Efrem', 'pt': 'Efrém', 'fr': 'Éphrem', 'en': 'Ephrem', 'de': 'Ephräm', 'pl': 'Efrem', 'tl': 'Efren', 'sw': 'Efremu'},
 'feast': k('9 de junio', 'June 9', '9 giugno', '9 de junho', '9 juin', '9. Juni', 'V Idus Iunias'),
 'places': [
  {'lat': 37.0700, 'lon': 41.2150, 'year': '306', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nísibis (hoy Nusaybin, Turquía)', 'Donde nació y enseñó.'), ('en', 'Nisibis (today Nusaybin, Turkey)', 'Where he was born and taught.'), ('it', 'Nisibi', 'Nascita e scuola.'), ('pt', 'Nísibis', 'Nascimento e escola.'), ('fr', 'Nisibe', 'Naissance et école.'), ('de', 'Nisibis', 'Geburt und Schule.'), ('la', 'Nisibis', 'Patria.')]}},
  {'lat': 37.1591, 'lon': 38.7969, 'year': '373', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Edesa (hoy Şanlıurfa, Turquía)', 'Donde cuidó a los enfermos de la peste.'), ('en', 'Edessa (today Şanlıurfa, Turkey)', 'Where he cared for the plague-stricken.'), ('it', 'Edessa', 'Cura degli appestati.'), ('pt', 'Edessa', 'Cuidou dos doentes.'), ('fr', 'Édesse', 'Soin des malades.'), ('de', 'Edessa', 'Pflege der Kranken.'), ('la', 'Edessa', 'Aegrotis servivit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Efrén', 'lead': '«Kefneth kmo zabnin», un himno siríaco atribuido a San Efrén que se canta en su memoria; «Šubḥo lhaw qolo», de sus himnos de la Natividad, en la liturgia maronita, y «Havun havun», de San Gregorio de Narek, otro gran poeta cristiano de Oriente.'},
                'en': {'title': 'Music for Saint Ephrem', 'lead': '“Kefneth kmo zabnin,” a Syriac hymn attributed to Saint Ephrem and sung on his commemoration; “Šubḥo lhaw qolo,” from his Hymns on the Nativity, in the Maronite liturgy; and “Havun havun,” by Saint Gregory of Narek, another great Christian poet of the East.'}},
 'hymns': [
  {'title': 'Kefneth kmo zabnin', 'lang': 'syr', 'sub': k('Himno siríaco', 'Syriac hymn', 'Inno siriaco', 'Hino siríaco', 'Hymne syriaque', 'Syrischer Hymnus', 'Hymnus Syriacus'),
   'note': k('«Cuántas veces he tenido hambre»: un himno de la tradición de San Efrén.', '“Many times I have been hungry”: a hymn from the tradition of Saint Ephrem.', '', '', '', '', ''),
   'listen': [listen('ProjectSyriac', 'eastern', 'https://www.youtube.com/watch?v=XAT9V-Qp-k0')]},
  {'title': 'Šubḥo lhaw qolo', 'lang': 'syr', 'sub': k('Himno de la Natividad', 'Hymn on the Nativity', 'Inno della Natività', 'Hino da Natividade', 'Hymne de la Nativité', 'Hymnus auf die Geburt', 'Hymnus de Nativitate'),
   'note': k('«Gloria a esa voz»: de los himnos de San Efrén sobre el nacimiento de Cristo.', '“Glory to that voice”: from Saint Ephrem’s hymns on the birth of Christ.', '', '', '', '', ''),
   'listen': [listen('Mario Haber', 'eastern', 'https://www.youtube.com/watch?v=J3bqUDijadE')]},
  {'title': 'Havun havun · Grigor Narekatsi', 'lang': 'hy', 'sub': k('Canto de San Gregorio de Narek', 'Song by Saint Gregory of Narek', 'Canto di san Gregorio di Narek', 'Canto de São Gregório de Narek', 'Chant de saint Grégoire de Narek', 'Gesang des heiligen Gregor von Narek', 'Canticum'),
   'note': k('Otro doctor de la Iglesia que rezó con poesía, en armenio.', 'Another Doctor of the Church who prayed in poetry, in Armenian.', '', '', '', '', ''),
   'listen': [listen('Coro Nacional de Cámara de Armenia', 'eastern', 'https://www.youtube.com/watch?v=0CCKqohToZo')]}],
 'playlistLabel': k('San Efrén: escucha las tres piezas seguidas', 'Saint Ephrem: play all three pieces', 'Sant’Efrem: ascolta tutti i brani', 'Santo Efrém: ouve todas as peças', 'Saint Éphrem : écoute les trois pièces', 'Hl. Ephräm: alle Stücke anhören', 'S. Ephraem: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Catequesis sobre San Efrén', 'paras': [
   'El 28 de noviembre de 2007, en su serie de catequesis sobre los Padres de la Iglesia, Benedicto XVI habló de San Efrén, el más grande de los Padres que escribieron en siríaco.',
   'Recuerda su vida: nacido en Nísibis hacia el año 306, diácono toda su vida, maestro en la escuela teológica de su ciudad y después en Edesa.',
   'Explica que lo específico de su obra es que unió teología y poesía. No hizo tratados, sino himnos, con imágenes tomadas de la naturaleza, de la vida diaria y de la Biblia.',
   'Cita algunos de sus versos sobre el misterio de Cristo, verdadero Dios y verdadero hombre, y sobre la Virgen María, que llevó en su seno al que sostiene el universo.',
   'Destaca también que Efrén valoraba a la mujer: hizo cantar sus himnos a coros de mujeres, y habló de María con una ternura y una profundidad únicas.',
   'Termina presentándolo como diácono, es decir, servidor, que unió la contemplación del misterio con el servicio a los pobres y a los enfermos.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Catechesis on Saint Ephrem', 'paras': [
   'On November 28, 2007, in his series of catecheses on the Fathers of the Church, Benedict XVI spoke of Saint Ephrem, the greatest of the Fathers who wrote in Syriac.',
   'He recalls his life: born in Nisibis around 306, a deacon all his life, a teacher in his city’s theological school and later in Edessa.',
   'He explains that what is special about his work is that he united theology and poetry. He wrote not treatises but hymns, with images taken from nature, daily life and the Bible.',
   'He quotes some of his verses on the mystery of Christ, true God and true man, and on the Virgin Mary, who carried in her womb the one who holds up the universe.',
   'He also stresses that Ephrem valued women: he had his hymns sung by choirs of women, and spoke of Mary with unique tenderness and depth.',
   'He ends by presenting him as a deacon, that is, a servant, who united contemplation of the mystery with service to the poor and the sick.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
