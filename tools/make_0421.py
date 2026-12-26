import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 21 de abril de 2027: miércoles de la IV semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-21'}
VN = {'label': 'Vatican News · Santos del 21 de abril: San Anselmo, doctor de la Iglesia', 'url': 'https://www.vaticannews.va/es/santos/04/21.html'}
AN = {'label': 'Benedicto XVI · Audiencia general del 23 de septiembre de 2009: San Anselmo (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2009/documents/hf_ben-xvi_aud_20090923.html'}
ANEN = {'label': 'Benedict XVI · General Audience, September 23, 2009: Saint Anselm (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2009/documents/hf_ben-xvi_aud_20090923.html'}

AM = ('Señor Jesús, / tú gritaste en medio de la gente: / el que cree en mí, / no cree en mí, / sino en el que me ha enviado; / y el que me ve a mí, / ve al que me ha enviado. // '
      'Yo he venido al mundo como luz, / y así, el que cree en mí / no quedará en tinieblas. / No he venido a condenar al mundo, / sino a salvarlo. // '
      'Hoy los Hechos cuentan / que el Espíritu Santo dijo en Antioquía: / apartadme a Bernabé y a Saulo / para la obra a la que los he llamado. // '
      'Señor, / ilumina hoy mi inteligencia y mi corazón, / y enséñame la obra / para la que tú me llamas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / oh Dios, que te alaben los pueblos, / que todos los pueblos te alaben. // '
      'Hoy recordamos a San Anselmo, / monje y arzobispo de Canterbury, / que rezaba así: / no busco entender para creer, / sino que creo para entender. // '
      'Esta noche, / antes de dormir, / dile a Dios con sencillez / lo que todavía no entiendes, / y confíale tu fe y tu corazón. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you cried out among the people: whoever believes in me believes not in me but in the one who sent me; and whoever sees me sees the one who sent me. I came into the world as light, so that whoever believes in me may not remain in darkness. I did not come to condemn the world but to save it. '
         'Today the Acts tell us that the Holy Spirit said in Antioch: set apart for me Barnabas and Saul for the work to which I have called them. Lord, enlighten my mind and heart today, and teach me the work to which you call me. Amen.')

D = {'date': '2027-04-21', 'slug': 'san-anselmo', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Anselmo', 'title': 'El monje que creía para entender', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la IV semana de Pascua · Hch 12,24–13,5a; Sal 66; Jn 12,44-50',
  'virtue': 'Fe que busca entender',
  'gesture': 'Hoy dedica diez minutos a leer algo que te ayude a entender tu fe.',
  'life': ['Anselmo nació en Aosta, en el norte de Italia, hacia el año 1033. Su madre, muy creyente, le enseñó a rezar. Tras una juventud inquieta, cruzó los Alpes y entró en la abadía benedictina de Bec, en Normandía, atraído por el maestro Lanfranco.',
           'En Bec fue prior, maestro de la escuela y después abad. Allí escribió obras como el Proslogion, donde reza y piensa a la vez. Su método se resume en una frase suya: no busco entender para creer, sino que creo para entender.',
           'En 1093 sucedió a Lanfranco como arzobispo de Canterbury, en Inglaterra. Defendió la libertad de la Iglesia frente a los reyes, y por eso tuvo que vivir en el destierro. Pudo volver a su sede en 1106.',
           'Partió a la casa del Padre en Canterbury el 21 de abril de 1109. En 1720 fue proclamado doctor de la Iglesia. Benedicto XVI lo llamó un doctor magnífico por la profundidad con que unió la oración y la inteligencia.'],
  'facts': ['San Anselmo nació en Aosta hacia el año 1033.', 'Fue abad de Bec y arzobispo de Canterbury.', 'Fue proclamado doctor de la Iglesia en 1720.'],
  'book': {'title': 'San Anselmo', 'author': 'Benedicto XVI, 2009', 'quote': 'No busco entender para creer, sino que creo para entender.', 'cite': 'San Anselmo, Proslogion 1, citado en la audiencia general del 23 de septiembre de 2009', 'note': 'La catequesis de Benedicto XVI sobre San Anselmo, el monje que enseñó a pensar la fe rezando.'},
  'sources': [EV, VN, AN],
  'nameNote': 'Anselmo viene del germánico «ans» y «helm»: protegido por Dios.'},
 'en': {'name': 'Saint Anselm', 'title': 'The monk who believed in order to understand', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Fourth Week of Easter · Acts 12:24–13:5a; Ps 67; Jn 12:44-50',
  'virtue': 'Faith seeking understanding',
  'gesture': 'Today spend ten minutes reading something that helps you understand your faith.',
  'life': ['Anselm was born in Aosta, in northern Italy, around 1033. His mother, a woman of deep faith, taught him to pray. After a restless youth, he crossed the Alps and entered the Benedictine abbey of Bec, in Normandy, drawn by the teacher Lanfranc.',
           'At Bec he was prior, head of the school and then abbot. There he wrote works such as the Proslogion, where he prays and thinks at the same time. His method is summed up in a sentence of his: I do not seek to understand in order to believe, but I believe in order to understand.',
           'In 1093 he succeeded Lanfranc as archbishop of Canterbury, in England. He defended the freedom of the Church before the kings, and for that he had to live in exile. He was able to return to his see in 1106.',
           'He went home to the Father in Canterbury on April 21, 1109. In 1720 he was proclaimed a doctor of the Church. Benedict XVI called him a magnificent doctor for the depth with which he joined prayer and understanding.'],
  'facts': ['Saint Anselm was born in Aosta around 1033.', 'He was abbot of Bec and archbishop of Canterbury.', 'He was proclaimed a doctor of the Church in 1720.'],
  'book': {'title': 'Saint Anselm', 'author': 'Benedict XVI, 2009', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Anselm, the monk who taught us to think the faith in prayer.'},
  'sources': [ANEN],
  'nameNote': 'Anselm comes from the Germanic “ans” and “helm”: protected by God.'},
 'short': {
  'it': ('Sant’Anselmo', 'Il monaco che credeva per capire', 'Oggi dedica dieci minuti a leggere qualcosa sulla tua fede.', 'Signore, illumina la mia mente e il mio cuore. Amen.', 'Fu arcivescovo di Canterbury.', 'Fede che cerca di capire'),
  'pt': ('Santo Anselmo', 'O monge que cria para compreender', 'Hoje dedica dez minutos a ler algo sobre a tua fé.', 'Senhor, ilumina a minha mente e o meu coração. Amém.', 'Foi arcebispo de Cantuária.', 'Fé que procura compreender'),
  'fr': ('Saint Anselme', 'Le moine qui croyait pour comprendre', 'Aujourd’hui, prends dix minutes pour lire quelque chose sur ta foi.', 'Seigneur, éclaire mon intelligence et mon cœur. Amen.', 'Il fut archevêque de Cantorbéry.', 'Foi qui cherche à comprendre'),
  'de': ('Heiliger Anselm', 'Der Mönch, der glaubte, um zu verstehen', 'Lies heute zehn Minuten etwas über deinen Glauben.', 'Herr, erleuchte meinen Verstand und mein Herz. Amen.', 'Er war Erzbischof von Canterbury.', 'Glaube, der verstehen will'),
  'la': ('Sanctus Anselmus', 'Credo ut intellegam', 'Hodie de fide tua aliquid lege.', 'Domine, illumina mentem meam. Amen.', 'Archiepiscopus Cantuariensis.', 'Fides quaerens intellectum')},
 'bookShort': ('Sanctus Anselmus', 'Benedictus XVI'),
 'names': {'la': 'Anselmus', 'es': 'Anselmo', 'it': 'Anselmo', 'pt': 'Anselmo', 'fr': 'Anselme', 'en': 'Anselm', 'de': 'Anselm', 'pl': 'Anzelm', 'tl': 'Anselmo', 'sw': 'Anselmo'},
 'feast': k('21 de abril', 'April 21', '21 aprile', '21 de abril', '21 avril', '21. April', 'XI Kalendas Maias'),
 'places': [
  {'lat': 45.7376, 'lon': 7.3172, 'year': '1033', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Aosta', 'Su ciudad natal.'), ('en', 'Aosta', 'His birthplace.'), ('it', 'Aosta', 'Città natale.'), ('pt', 'Aosta', 'Cidade natal.'), ('fr', 'Aoste', 'Ville natale.'), ('de', 'Aosta', 'Geburtsort.'), ('la', 'Augusta Praetoria', 'Patria.')]}},
  {'lat': 49.2302, 'lon': 0.7208, 'year': '1060', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Abadía de Bec, Normandía', 'Monje, prior y abad.'), ('en', 'Bec Abbey, Normandy', 'Monk, prior and abbot.'), ('it', 'Abbazia di Bec', 'Monaco e abate.'), ('pt', 'Abadia de Bec', 'Monge e abade.'), ('fr', 'Abbaye du Bec', 'Moine et abbé.'), ('de', 'Abtei Bec', 'Mönch und Abt.'), ('la', 'Beccum', 'Monachus et abbas.')]}},
  {'lat': 51.2798, 'lon': 1.0828, 'year': '1109', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Catedral de Canterbury', 'Arzobispo desde 1093.'), ('en', 'Canterbury Cathedral', 'Archbishop from 1093.'), ('it', 'Canterbury', 'Arcivescovo.'), ('pt', 'Cantuária', 'Arcebispo.'), ('fr', 'Cantorbéry', 'Archevêque.'), ('de', 'Canterbury', 'Erzbischof.'), ('la', 'Cantuaria', 'Archiepiscopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Anselmo', 'lead': '«Os iusti», «la boca del justo medita la sabiduría», la antífona gregoriana de los doctores; el «Credo III», la fe de la Iglesia cantada, la que Anselmo creía para entender, y «Phôs hilarón», «luz gozosa», el antiguo himno a Cristo luz, para el Evangelio de hoy: yo he venido al mundo como luz.'},
                'en': {'title': 'Music for Saint Anselm', 'lead': '“Os iusti,” “the mouth of the just shall meditate wisdom,” the Gregorian antiphon for doctors; “Credo III,” the faith of the Church sung, the faith Anselm believed in order to understand; and “Phos hilaron,” “gladsome light,” the ancient hymn to Christ the light, for today’s Gospel: I came into the world as light.'}},
 'hymns': [
  {'title': 'Os iusti', 'lang': 'la', 'sub': k('Introito de los doctores', 'Introit for doctors', 'Introito dei dottori', 'Intróito dos doutores', 'Introït des docteurs', 'Introitus der Kirchenlehrer', 'Introitus'),
   'note': k('«La boca del justo medita la sabiduría»: para un doctor de la Iglesia.', '“The mouth of the just shall meditate wisdom”: for a doctor of the Church.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=rm1f0bxPAnA')]},
  {'title': 'Credo III', 'lang': 'la', 'sub': k('Símbolo de la fe, en gregoriano', 'Creed, in Gregorian chant', 'Credo gregoriano', 'Credo gregoriano', 'Credo grégorien', 'Gregorianisches Credo', 'Symbolum'),
   'note': k('Anselmo empezaba siempre por la fe de la Iglesia: creo para entender.', 'Anselm always began from the faith of the Church: I believe in order to understand.', '', '', '', '', ''),
   'listen': [listen('Schola Cantorum Sancti Blasii', 'chant', 'https://www.youtube.com/watch?v=Sz85AGGUfm8')]},
  {'title': 'Phôs hilarón · Luz gozosa', 'lang': 'grc', 'sub': k('Himno antiguo a Cristo luz', 'Ancient hymn to Christ the light', 'Inno antico', 'Hino antigo', 'Hymne ancienne', 'Alter Hymnus', 'Hymnus'),
   'note': k('«Luz gozosa de la santa gloria del Padre»: Cristo, la luz que vino al mundo.', '“O gladsome light of the holy glory of the Father”: Christ, the light who came into the world.', '', '', '', '', ''),
   'listen': [listen('Miraculum Rosarum', 'chant', 'https://www.youtube.com/watch?v=vLUEDtsshY0')]}],
 'playlistLabel': k('San Anselmo: escucha las tres piezas seguidas', 'Saint Anselm: play all three pieces', 'Sant’Anselmo: ascolta tutti i brani', 'Santo Anselmo: ouve todas as peças', 'Saint Anselme : écoute les trois pièces', 'Hl. Anselm: alle Stücke anhören', 'S. Anselmus: omnia audi'),
 'bookDeep': {'links': [AN | {'lang': 'es'}, ANEN | {'lang': 'en'}],
  'es': {'title': 'San Anselmo', 'paras': [
   'El 23 de septiembre de 2009, Benedicto XVI dedicó su audiencia general a San Anselmo, al cumplirse novecientos años de su partida.',
   'El Papa cuenta que su madre le dio una formación cristiana profunda, y que después de una juventud inquieta encontró en la abadía de Bec, junto a Lanfranco, el lugar de su vocación.',
   'En Bec, Anselmo fue prior, maestro y abad. El Papa lo describe como un hombre de oración, que guiaba a los monjes con dulzura y firmeza.',
   'Como arzobispo de Canterbury defendió la libertad de la Iglesia ante los reyes de Inglaterra, y por eso fue desterrado. Volvió en 1106, cuando el rey renunció a nombrar él mismo a los obispos.',
   'El centro de la catequesis es su manera de pensar la fe. Anselmo no razona contra Dios ni lejos de él, sino rezando. El Papa cita su oración del Proslogion: desea conocer a Dios, amarlo y gozar de él.',
   'De ahí su famosa frase: no busco entender para creer, sino que creo para entender. La fe no apaga la inteligencia; la enciende.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Anselm', 'paras': [
   'On September 23, 2009, Benedict XVI devoted his general audience to Saint Anselm, nine hundred years after he went home to the Father.',
   'The Pope tells how his mother gave him a deep Christian formation, and how after a restless youth he found at the abbey of Bec, beside Lanfranc, the place of his vocation.',
   'At Bec, Anselm was prior, teacher and abbot. The Pope describes him as a man of prayer, who guided the monks with gentleness and firmness.',
   'As archbishop of Canterbury he defended the freedom of the Church before the kings of England, and for that he was exiled. He returned in 1106, when the king gave up appointing bishops himself.',
   'The heart of the catechesis is his way of thinking the faith. Anselm does not reason against God or far from him, but in prayer. The Pope quotes his prayer from the Proslogion: he longs to know God, to love him and to rejoice in him.',
   'Hence his famous sentence: I do not seek to understand in order to believe, but I believe in order to understand. Faith does not dim the mind; it sets it alight.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
