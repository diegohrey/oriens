import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 10 de mayo de 2027: lunes de la VII semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-10'}
VN = {'label': 'Vatican News · Santos del 10 de mayo: San Juan de Ávila, presbítero', 'url': 'https://www.vaticannews.va/es/santos/05/10.html'}
CA = {'label': 'Benedicto XVI · Carta apostólica que proclama a San Juan de Ávila doctor de la Iglesia, 7 de octubre de 2012 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/apost_letters/documents/hf_ben-xvi_apl_20121007_giovanni-avila.html'}
CAEN = {'label': 'Benedict XVI · Apostolic Letter proclaiming Saint John of Avila a Doctor of the Church, October 7, 2012 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/apost_letters/documents/hf_ben-xvi_apl_20121007_giovanni-avila.html'}

AM = ('Señor Jesús, / hoy Pablo llegó a Éfeso / y encontró a unos discípulos. / Les preguntó: / ¿recibisteis el Espíritu Santo al abrazar la fe? / Ellos respondieron: / ni siquiera hemos oído hablar de un Espíritu Santo. / Pablo les impuso las manos, / y el Espíritu Santo bajó sobre ellos. // '
      'Y tú nos dices hoy: / os he hablado de esto / para que encontréis la paz en mí. / En el mundo tendréis luchas, / pero tened valor: / yo he vencido al mundo. // '
      'Señor, / en mis luchas de hoy, / dame tu paz. / Envíame tu Espíritu, / como a los discípulos de Éfeso, / y que mi fe no se quede en palabras, / sino que se haga vida / y amor a los demás. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / reyes de la tierra, cantad a Dios. // '
      'Hoy recordamos a San Juan de Ávila, / un sacerdote español / que predicó el amor de Dios por toda Andalucía, / formó a muchos sacerdotes / y ayudó a santos como Teresa de Jesús y Juan de Dios. / Es doctor de la Iglesia. // '
      'Esta noche, / antes de dormir, / reza por los sacerdotes de tu parroquia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today Paul came to Ephesus and found some disciples. He asked them: did you receive the Holy Spirit when you became believers? They answered: we have never even heard that there is a Holy Spirit. Paul laid his hands on them, and the Holy Spirit came upon them. And you tell us today: I have told you this so that you might have peace in me. '
         'In the world you will have trouble, but take courage, I have conquered the world. Lord, in today’s struggles, give me your peace. Send me your Spirit, as you did the disciples at Ephesus, and may my faith not stay in words but become life and love for others. Amen.')

D = {'date': '2027-05-10', 'slug': 'san-juan-de-avila', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Juan de Ávila, presbítero y doctor de la Iglesia', 'title': 'El maestro de santos', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la VII semana de Pascua · Hch 19,1-8; Sal 67; Jn 16,29-33',
  'virtue': 'Celo apostólico',
  'gesture': 'Hoy da gracias por un sacerdote que te ayudó.',
  'life': ['Juan de Ávila nació hacia el año 1500 en Almodóvar del Campo, en España. Estudió en Salamanca y en Alcalá de Henares, y fue ordenado sacerdote en 1526. Repartió entre los pobres la herencia de sus padres.',
           'Quería ir como misionero a América, pero el arzobispo de Sevilla le pidió que se quedara a predicar en Andalucía. Predicó en Sevilla, Córdoba, Granada y muchos pueblos, y por eso lo llamaron el Apóstol de Andalucía.',
           'Fue acusado ante la Inquisición y pasó un tiempo en la cárcel, donde empezó a escribir su obra más conocida, el Audi, filia. Salió libre y siguió predicando. Fundó colegios que fueron semillas de seminarios, y la Universidad de Baeza.',
           'Aconsejó a San Ignacio de Loyola y a Santa Teresa de Jesús, y su predicación llevó a la conversión a San Juan de Dios. Partió a la casa del Padre en Montilla el 10 de mayo de 1569. San Pablo VI lo canonizó en 1970, y Benedicto XVI lo declaró doctor de la Iglesia en 2012.'],
  'facts': ['Fue ordenado sacerdote en 1526.', 'Empezó a escribir el Audi, filia en la cárcel.', 'Benedicto XVI lo declaró doctor de la Iglesia en 2012.'],
  'book': {'title': 'Carta apostólica sobre San Juan de Ávila, doctor de la Iglesia', 'author': 'Benedicto XVI, 2012', 'quote': 'El tono es de suma confianza en el amor de Dios, llamando a la persona a la perfección de la caridad.', 'cite': 'Carta apostólica del 7 de octubre de 2012', 'note': 'La carta con la que Benedicto XVI declaró a San Juan de Ávila doctor de la Iglesia universal.'},
  'sources': [EV, VN, CA],
  'nameNote': 'Juan viene del hebreo «Yohanán»: Dios es misericordioso.'},
 'en': {'name': 'Saint John of Avila, Priest and Doctor of the Church', 'title': 'The teacher of saints', 'prayer': PR_EN,
  'liturgy': 'Monday of the Seventh Week of Easter · Acts 19:1-8; Ps 68; Jn 16:29-33',
  'virtue': 'Apostolic zeal',
  'gesture': 'Today give thanks for a priest who helped you.',
  'life': ['John of Avila was born around 1500 at Almodóvar del Campo, in Spain. He studied at Salamanca and Alcalá de Henares and was ordained a priest in 1526. He shared his parents’ inheritance among the poor.',
           'He wanted to go as a missionary to America, but the archbishop of Seville asked him to stay and preach in Andalusia. He preached in Seville, Córdoba, Granada and many towns, and so was called the Apostle of Andalusia.',
           'He was accused before the Inquisition and spent time in prison, where he began writing his best-known work, Audi, filia. He was set free and went on preaching. He founded colleges that were the seeds of seminaries, and the University of Baeza.',
           'He advised Saint Ignatius of Loyola and Saint Teresa of Jesus, and his preaching led Saint John of God to conversion. He went home to the Father in Montilla on May 10, 1569. Saint Paul VI canonized him in 1970, and Benedict XVI declared him a doctor of the Church in 2012.'],
  'facts': ['He was ordained a priest in 1526.', 'He began writing Audi, filia in prison.', 'Benedict XVI declared him a doctor of the Church in 2012.'],
  'book': {'title': 'Apostolic Letter on Saint John of Avila, Doctor of the Church', 'author': 'Benedict XVI, 2012', 'quote': '', 'cite': '', 'note': 'The letter by which Benedict XVI declared Saint John of Avila a doctor of the universal Church.'},
  'sources': [CAEN],
  'nameNote': 'John comes from the Hebrew “Yohanan”: God is merciful.'},
 'short': {
  'it': ('San Giovanni d’Avila, sacerdote e dottore della Chiesa', 'Il maestro dei santi', 'Oggi ringrazia per un sacerdote che ti ha aiutato.', 'Signore, dammi la tua pace. Amen.', 'Dottore della Chiesa dal 2012.', 'Zelo apostolico'),
  'pt': ('São João de Ávila, presbítero e doutor da Igreja', 'O mestre de santos', 'Hoje agradece por um sacerdote que te ajudou.', 'Senhor, dá-me a tua paz. Amém.', 'Doutor da Igreja desde 2012.', 'Zelo apostólico'),
  'fr': ('Saint Jean d’Avila, prêtre et docteur de l’Église', 'Le maître des saints', 'Aujourd’hui, rends grâce pour un prêtre qui t’a aidé.', 'Seigneur, donne-moi ta paix. Amen.', 'Docteur de l’Église depuis 2012.', 'Zèle apostolique'),
  'de': ('Heiliger Johannes von Ávila, Priester und Kirchenlehrer', 'Der Lehrer der Heiligen', 'Danke heute für einen Priester, der dir geholfen hat.', 'Herr, gib mir deinen Frieden. Amen.', 'Kirchenlehrer seit 2012.', 'Apostolischer Eifer'),
  'la': ('Sanctus Ioannes de Avila, presbyter et doctor', 'Magister sanctorum', 'Hodie pro sacerdote gratias age.', 'Domine, da mihi pacem tuam. Amen.', 'Audi, filia scripsit.', 'Zelus apostolicus')},
 'bookShort': ('Epistula apostolica de S. Ioanne de Avila', 'Benedictus XVI'),
 'names': {'la': 'Ioannes', 'es': 'Juan', 'it': 'Giovanni', 'pt': 'João', 'fr': 'Jean', 'en': 'John', 'de': 'Johannes', 'pl': 'Jan', 'tl': 'Juan', 'sw': 'Yohane'},
 'feast': k('10 de mayo', 'May 10', '10 maggio', '10 de maio', '10 mai', '10. Mai', 'VI Idus Maias'),
 'places': [
  {'lat': 38.7297, 'lon': -4.1771, 'year': '1500', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Almodóvar del Campo', 'Su pueblo natal.'), ('en', 'Almodóvar del Campo', 'His birthplace.'), ('it', 'Almodóvar del Campo', 'Paese natale.'), ('pt', 'Almodóvar del Campo', 'Terra natal.'), ('fr', 'Almodóvar del Campo', 'Village natal.'), ('de', 'Almodóvar del Campo', 'Geburtsort.'), ('la', 'Almodovarium', 'Patria.')]}},
  {'lat': 37.9929, 'lon': -3.4700, 'year': '1538', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Baeza', 'La universidad que fundó.'), ('en', 'Baeza', 'The university he founded.'), ('it', 'Baeza', 'L’università fondata.'), ('pt', 'Baeza', 'A universidade fundada.'), ('fr', 'Baeza', 'L’université fondée.'), ('de', 'Baeza', 'Die gegründete Universität.'), ('la', 'Baetia', 'Universitas.')]}},
  {'lat': 37.5869, 'lon': -4.6383, 'year': '1569', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Montilla', 'Donde partió a la casa del Padre y descansa.'), ('en', 'Montilla', 'Where he went home to the Father and rests.'), ('it', 'Montilla', 'Vi riposa.'), ('pt', 'Montilla', 'Ali repousa.'), ('fr', 'Montilla', 'Il y repose.'), ('de', 'Montilla', 'Hier ruht er.'), ('la', 'Montilla', 'Hic quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan de Ávila', 'lead': '«Pange lingua», el himno de la Eucaristía, que él amaba y predicaba; «Ecce sacerdos magnus», de Bruckner, por el patrono del clero español, y «Veni Creator Spiritus», porque hoy el Espíritu Santo baja sobre los discípulos de Éfeso.'},
                'en': {'title': 'Music for Saint John of Avila', 'lead': '“Pange lingua,” the Eucharistic hymn, which he loved and preached; Bruckner’s “Ecce sacerdos magnus,” for the patron of the Spanish clergy; and “Veni Creator Spiritus,” because today the Holy Spirit comes upon the disciples at Ephesus.'}},
 'hymns': [
  {'title': 'Pange lingua', 'lang': 'la', 'sub': k('Himno eucarístico', 'Eucharistic hymn', 'Inno eucaristico', 'Hino eucarístico', 'Hymne eucharistique', 'Eucharistischer Hymnus', 'Hymnus'),
   'note': k('«Canta, lengua, el misterio del cuerpo glorioso»: Juan de Ávila pasaba horas ante el Santísimo.', '“Sing, my tongue, the mystery of the glorious body”: John of Avila spent hours before the Blessed Sacrament.', '', '', '', '', ''),
   'listen': [listen('Voces para la Paz', 'chant', 'https://www.youtube.com/watch?v=7AFr720M4dU')]},
  {'title': 'Ecce sacerdos magnus · Bruckner', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«He aquí el gran sacerdote»: para el patrono del clero secular de España.', '“Behold the great priest”: for the patron of the Spanish secular clergy.', '', '', '', '', ''),
   'listen': [listen('John Eliot Gardiner', 'choir', 'https://www.youtube.com/watch?v=3cnO7FdWicc')]},
  {'title': 'Veni Creator Spiritus', 'lang': 'la', 'sub': k('Himno al Espíritu Santo', 'Hymn to the Holy Spirit', 'Inno allo Spirito Santo', 'Hino ao Espírito Santo', 'Hymne à l’Esprit Saint', 'Hymnus an den Heiligen Geist', 'Hymnus'),
   'note': k('«Ven, Espíritu Creador»: la Iglesia empieza a prepararse para Pentecostés.', '“Come, Creator Spirit”: the Church begins to prepare for Pentecost.', '', '', '', '', ''),
   'listen': [listen('Sacra Musica', 'chant', 'https://www.youtube.com/watch?v=zsPo3lNAZsY')]}],
 'playlistLabel': k('San Juan de Ávila: escucha las tres piezas seguidas', 'Saint John of Avila: play all three pieces', 'San Giovanni d’Avila: ascolta tutti i brani', 'São João de Ávila: ouve todas as peças', 'Saint Jean d’Avila : écoute les trois pièces', 'Hl. Johannes von Ávila: alle Stücke anhören', 'S. Ioannes de Avila: omnia audi'),
 'bookDeep': {'links': [CA | {'lang': 'es'}, CAEN | {'lang': 'en'}],
  'es': {'title': 'Carta apostólica sobre San Juan de Ávila, doctor de la Iglesia', 'paras': [
   'El 7 de octubre de 2012, al abrir el Sínodo sobre la nueva evangelización, Benedicto XVI declaró a San Juan de Ávila doctor de la Iglesia universal. Esta carta explica por qué.',
   'Cuenta su vida: nació hacia 1500 en Almodóvar del Campo, estudió en Salamanca y en Alcalá, fue ordenado sacerdote en 1526 y vivió en Sevilla, Córdoba, Granada y Montilla, donde partió al Padre en 1569.',
   'Recuerda que no fue profesor de universidad, sino predicador, director de almas y maestro de sacerdotes. Fundó colegios que prepararon los seminarios diocesanos, y la Universidad de Baeza.',
   'Su obra más sistemática es el Audi, filia, que empezó a escribir en la cárcel de la Inquisición. Escribió también una Doctrina cristiana, un Tratado del amor de Dios y escritos sobre el sacerdocio.',
   'La carta dice que en sus escritos el tono es de suma confianza en el amor de Dios, llamando a la persona a la perfección de la caridad.',
   'Influyó en muchos santos de su tiempo, como San Ignacio de Loyola y Santa Teresa de Jesús. Pío XII lo nombró patrono del clero secular español en 1946.',
   'El texto está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'Apostolic Letter on Saint John of Avila, Doctor of the Church', 'paras': [
   'On October 7, 2012, opening the Synod on the new evangelization, Benedict XVI declared Saint John of Avila a doctor of the universal Church. This letter explains why.',
   'It tells his life: born around 1500 at Almodóvar del Campo, he studied at Salamanca and Alcalá, was ordained a priest in 1526 and lived in Seville, Córdoba, Granada and Montilla, where he went home to the Father in 1569.',
   'It recalls that he was not a university professor but a preacher, a spiritual director and a teacher of priests. He founded colleges that prepared the diocesan seminaries, and the University of Baeza.',
   'His most systematic work is Audi, filia, which he began writing in the prison of the Inquisition. He also wrote a Christian Doctrine, a Treatise on the Love of God and writings on the priesthood.',
   'The letter says that the tone of his writings is one of supreme trust in God’s love, calling the person to the perfection of charity.',
   'He influenced many saints of his time, such as Saint Ignatius of Loyola and Saint Teresa of Jesus. Pius XII named him patron of the Spanish secular clergy in 1946.',
   'The text is free on the Vatican website and takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
