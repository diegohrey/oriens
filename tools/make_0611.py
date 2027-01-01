import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 11 de junio de 2027: San Bernabé, apóstol', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-11'}
BX = {'label': 'Benedicto XVI · Audiencia general del 31 de enero de 2007: Bernabé, Silas y Apolo (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070131.html'}
BXEN = {'label': 'Benedict XVI · General Audience, January 31, 2007: Barnabas, Silas and Apollos (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070131.html'}

AM = ('Señor Jesús, / hoy envías a tus discípulos y les dices: / id y proclamad que el reino de los cielos está cerca. / Curad enfermos, / limpiad leprosos, / echad demonios. / Lo que habéis recibido gratis, / dadlo gratis. / No llevéis oro, ni plata, ni alforja para el camino. / Cuando entréis en una casa, / saludadla con la paz. / Si la casa lo merece, / vuestra paz vendrá sobre ella. // '
      'Y la Palabra nos cuenta que Bernabé fue a Antioquía, / vio la gracia de Dios y se alegró, / y animó a todos a seguir unidos al Señor. / Era un hombre bueno, / lleno de Espíritu Santo y de fe. // '
      'Señor, / haz que hoy, como Bernabé, / anime a los que están cansados o tristes. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor revela a las naciones su salvación. // '
      'Hoy celebramos a San Bernabé, apóstol. / Su nombre quiere decir hijo del consuelo. / Vendió un campo y entregó el dinero a los apóstoles. / Fue él quien presentó a Pablo a los apóstoles / cuando todos le tenían miedo, / y en Antioquía, donde trabajaron juntos, / a los discípulos los llamaron cristianos por primera vez. // '
      'Esta noche, / antes de dormir, / reza por alguien que necesita ánimo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you send your disciples and say to them: go and proclaim that the kingdom of heaven is at hand. Cure the sick, cleanse lepers, drive out demons. Without cost you have received; without cost you are to give. Do not take gold or silver or a sack for the journey. As you enter a house, wish it peace. If the house is worthy, let your peace come upon it. '
         'And the Word tells us that Barnabas went to Antioch, saw the grace of God and rejoiced, and encouraged them all to remain faithful to the Lord. He was a good man, filled with the Holy Spirit and faith. Lord, grant that today, like Barnabas, I may encourage those who are tired or sad. Amen.')

D = {'date': '2027-06-11', 'slug': 'san-bernabe', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San Bernabé, apóstol', 'title': 'El hijo del consuelo', 'am': AM, 'pm': PM,
  'liturgy': 'San Bernabé, apóstol · Hch 11,21b-26; 13,1-3; Sal 97; Mt 10,7-13',
  'virtue': 'Ánimo para los demás',
  'gesture': 'Hoy di una palabra de ánimo a alguien que lo necesite.',
  'life': ['Bernabé se llamaba José. Era un levita nacido en Chipre, y los apóstoles le pusieron el nombre de Bernabé, que quiere decir hijo del consuelo. Los Hechos de los Apóstoles cuentan que vendió un campo suyo y entregó el dinero a los apóstoles para las necesidades de la comunidad.',
           'Cuando Saulo, el antiguo perseguidor, llegó a Jerusalén después de su conversión, todos le tenían miedo. Fue Bernabé quien lo tomó consigo y lo presentó a los apóstoles, contando cómo había encontrado al Señor en el camino de Damasco.',
           'La Iglesia de Jerusalén lo envió a Antioquía, donde muchos paganos habían creído. Bernabé se alegró al ver la gracia de Dios y fue a Tarso a buscar a Pablo. Trabajaron juntos un año entero, y en Antioquía a los discípulos los llamaron cristianos por primera vez.',
           'Con Pablo hizo el primer viaje misionero, a Chipre y a Asia Menor, y estuvo en el concilio de Jerusalén. Después se separaron, y Bernabé volvió a Chipre con su primo Marcos. Según la tradición, dio la vida por Cristo en Salamina, en Chipre.'],
  'facts': ['Su nombre quiere decir hijo del consuelo.', 'Presentó a Pablo a los apóstoles.', 'En Antioquía los discípulos fueron llamados cristianos por primera vez.'],
  'book': {'title': 'Bernabé, Silas y Apolo', 'author': 'Benedicto XVI, 2007', 'quote': 'Con gran generosidad vendió un campo de su propiedad y entregó el dinero a los Apóstoles para las necesidades de la Iglesia.', 'cite': 'Audiencia general del 31 de enero de 2007', 'note': 'Benedicto XVI presenta a tres colaboradores de San Pablo, empezando por Bernabé.'},
  'sources': [EV, BX],
  'nameNote': 'Bernabé viene del arameo «bar», hijo, y se explica en los Hechos como «hijo del consuelo».'},
 'en': {'name': 'Saint Barnabas, Apostle', 'title': 'The son of encouragement', 'prayer': PR_EN,
  'liturgy': 'Saint Barnabas, Apostle · Acts 11:21b-26; 13:1-3; Ps 98; Mt 10:7-13',
  'virtue': 'Encouraging others',
  'gesture': 'Today say a word of encouragement to someone who needs it.',
  'life': ['Barnabas was called Joseph. He was a Levite born in Cyprus, and the apostles gave him the name Barnabas, which means son of encouragement. The Acts of the Apostles tell that he sold a field of his and gave the money to the apostles for the needs of the community.',
           'When Saul, the former persecutor, came to Jerusalem after his conversion, everyone was afraid of him. It was Barnabas who took him and brought him to the apostles, telling how he had met the Lord on the road to Damascus.',
           'The Church of Jerusalem sent him to Antioch, where many pagans had believed. Barnabas rejoiced to see the grace of God and went to Tarsus to look for Paul. They worked together for a whole year, and it was in Antioch that the disciples were first called Christians.',
           'With Paul he made the first missionary journey, to Cyprus and Asia Minor, and he was at the Council of Jerusalem. Later they parted, and Barnabas went back to Cyprus with his cousin Mark. According to tradition, he gave his life for Christ at Salamis, in Cyprus.'],
  'facts': ['His name means son of encouragement.', 'He brought Paul to the apostles.', 'In Antioch the disciples were first called Christians.'],
  'book': {'title': 'Barnabas, Silas and Apollos', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI presents three collaborators of Saint Paul, starting with Barnabas.'},
  'sources': [BXEN],
  'nameNote': 'Barnabas comes from the Aramaic “bar,” son, and Acts explains it as “son of encouragement.”'},
 'short': {
  'it': ('San Barnaba, apostolo', 'Il figlio della consolazione', 'Oggi di’ una parola di incoraggiamento.', 'Signore, fa’ che oggi incoraggi gli altri. Amen.', 'Presentò Paolo agli apostoli.', 'Incoraggiamento'),
  'pt': ('São Barnabé, apóstolo', 'O filho da consolação', 'Hoje diz uma palavra de ânimo a alguém.', 'Senhor, faz que hoje anime os outros. Amém.', 'Apresentou Paulo aos apóstolos.', 'Ânimo'),
  'fr': ('Saint Barnabé, apôtre', 'Le fils de la consolation', 'Aujourd’hui, dis une parole d’encouragement.', 'Seigneur, fais que j’encourage les autres aujourd’hui. Amen.', 'Il présenta Paul aux apôtres.', 'Encouragement'),
  'de': ('Heiliger Barnabas, Apostel', 'Der Sohn des Trostes', 'Sag heute jemandem ein ermutigendes Wort.', 'Herr, lass mich heute andere ermutigen. Amen.', 'Er führte Paulus zu den Aposteln.', 'Ermutigung'),
  'la': ('Sanctus Barnabas, apostolus', 'Filius consolationis', 'Hodie verbum hortationis dic.', 'Domine, fac ut hodie alios hortar. Amen.', 'Paulum apostolis adduxit.', 'Consolatio')},
 'bookShort': ('De Barnaba, Sila et Apollo', 'Benedictus XVI'),
 'names': {'la': 'Barnabas', 'es': 'Bernabé', 'it': 'Barnaba', 'pt': 'Barnabé', 'fr': 'Barnabé', 'en': 'Barnabas', 'de': 'Barnabas', 'pl': 'Barnaba', 'tl': 'Bernabe', 'sw': 'Barnaba'},
 'feast': k('11 de junio', 'June 11', '11 giugno', '11 de junho', '11 juin', '11. Juni', 'III Idus Iunias'),
 'places': [
  {'lat': 36.2021, 'lon': 36.1600, 'year': '43', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Antioquía (hoy Antakya, Turquía)', 'Donde los discípulos fueron llamados cristianos por primera vez.'), ('en', 'Antioch (today Antakya, Turkey)', 'Where the disciples were first called Christians.'), ('it', 'Antiochia', 'Cristiani per la prima volta.'), ('pt', 'Antioquia', 'Cristãos pela primeira vez.'), ('fr', 'Antioche', 'Chrétiens pour la première fois.'), ('de', 'Antiochia', 'Zum ersten Mal Christen genannt.'), ('la', 'Antiochia', 'Christiani primum.')]}},
  {'lat': 35.1856, 'lon': 33.9003, 'year': '61', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Salamina, Chipre', 'Según la tradición, lugar de su martirio y sepulcro.'), ('en', 'Salamis, Cyprus', 'According to tradition, place of his martyrdom and tomb.'), ('it', 'Salamina, Cipro', 'Sepolcro.'), ('pt', 'Salamina, Chipre', 'Sepulcro.'), ('fr', 'Salamine, Chypre', 'Tombeau.'), ('de', 'Salamis, Zypern', 'Grab.'), ('la', 'Salamis', 'Sepulcrum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Bernabé', 'lead': '«Cantate Domino», de Hassler, «cantad al Señor un cántico nuevo», con el salmo de hoy; «Non vos me elegistis», «no me elegisteis vosotros a mí, yo os elegí», el aleluya de los apóstoles, y «Loquebantur variis linguis», de Tallis, por el Espíritu que envió a Bernabé y a Pablo.'},
                'en': {'title': 'Music for Saint Barnabas', 'lead': 'Hassler’s “Cantate Domino,” “sing to the Lord a new song,” with today’s psalm; “Non vos me elegistis,” “you did not choose me, I chose you,” the Alleluia of the apostles; and Tallis’s “Loquebantur variis linguis,” for the Spirit who sent Barnabas and Paul.'}},
 'hymns': [
  {'title': 'Cantate Domino · Hassler', 'lang': 'la', 'sub': k('Salmo 97', 'Psalm 98', 'Salmo 97', 'Salmo 97', 'Psaume 97', 'Psalm 98', 'Psalmus XCVII'),
   'note': k('«Cantad al Señor un cántico nuevo»: el salmo de la misa de hoy.', '“Sing to the Lord a new song”: the psalm of today’s Mass.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'choir', 'https://www.youtube.com/watch?v=La18GUTn1PI')]},
  {'title': 'Alleluia, Non vos me elegistis', 'lang': 'la', 'sub': k('Aleluya de los apóstoles', 'Alleluia of the apostles', 'Alleluia degli apostoli', 'Aleluia dos apóstolos', 'Alléluia des apôtres', 'Halleluja der Apostel', 'Alleluia'),
   'note': k('«No me elegisteis vosotros a mí, yo os elegí para que vayáis y deis fruto».', '“You did not choose me, I chose you, to go and bear fruit.”', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=B_3QEkEr7L4')]},
  {'title': 'Loquebantur variis linguis · Tallis', 'lang': 'la', 'sub': k('Responsorio', 'Responsory', 'Responsorio', 'Responsório', 'Répons', 'Responsorium', 'Responsorium'),
   'note': k('«Los apóstoles hablaban en varias lenguas»: el Espíritu que dijo en Antioquía: separadme a Bernabé y a Saulo.', '“The apostles spoke in many tongues”: the Spirit who said in Antioch: set apart for me Barnabas and Saul.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=nXvw43uakXw')]}],
 'playlistLabel': k('San Bernabé: escucha las tres piezas seguidas', 'Saint Barnabas: play all three pieces', 'San Barnaba: ascolta tutti i brani', 'São Barnabé: ouve todas as peças', 'Saint Barnabé : écoute les trois pièces', 'Hl. Barnabas: alle Stücke anhören', 'S. Barnabas: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Bernabé, Silas y Apolo', 'paras': [
   'El 31 de enero de 2007, en sus catequesis sobre los colaboradores de los apóstoles, Benedicto XVI habló de tres hombres que acompañaron a San Pablo: Bernabé, Silas y Apolo.',
   'De Bernabé recuerda su origen chipriota, su nombre, hijo del consuelo, y la generosidad con que vendió un campo y entregó el dinero a los apóstoles para las necesidades de la Iglesia.',
   'Cuenta cómo Bernabé fue el garante de Pablo ante la comunidad de Jerusalén, que desconfiaba de él, y cómo después lo buscó en Tarso para llevarlo a Antioquía.',
   'Habla también de la discusión entre Pablo y Bernabé sobre Marcos, y dice que también entre los santos hay contrastes, pero que la reconciliación llega, porque Pablo vuelve a hablar bien de Marcos.',
   'Después presenta a Silas, que acompañó a Pablo en el segundo viaje, y a Apolo, un predicador elocuente de Alejandría, y recuerda la enseñanza de Pablo: uno planta, otro riega, pero es Dios quien hace crecer.',
   'Termina diciendo que los tres nos enseñan a servir a Cristo con humildad, sin buscar la propia gloria.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Barnabas, Silas and Apollos', 'paras': [
   'On January 31, 2007, in his catecheses on the collaborators of the apostles, Benedict XVI spoke of three men who accompanied Saint Paul: Barnabas, Silas and Apollos.',
   'Of Barnabas he recalls his Cypriot origin, his name, son of encouragement, and the generosity with which he sold a field and gave the money to the apostles for the needs of the Church.',
   'He tells how Barnabas vouched for Paul before the community of Jerusalem, which distrusted him, and how he later looked for him in Tarsus to bring him to Antioch.',
   'He also speaks of the dispute between Paul and Barnabas over Mark, and says that even among saints there are disagreements, but reconciliation comes, because Paul later speaks well of Mark again.',
   'Then he presents Silas, who accompanied Paul on the second journey, and Apollos, an eloquent preacher from Alexandria, and recalls Paul’s teaching: one plants, another waters, but it is God who gives the growth.',
   'He ends by saying that the three teach us to serve Christ with humility, without seeking our own glory.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
