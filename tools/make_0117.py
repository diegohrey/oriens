import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del domingo 17 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-17'}
B16 = {'label': 'Benedicto XVI · Audiencia general del 14 de junio de 2006: Andrés, el protóclito (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20060614.html'}
B16EN = {'label': 'Benedict XVI · General Audience of June 14, 2006: Andrew, the Protoclete (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20060614.html'}
ANT = {'label': 'San Atanasio · Vida de San Antonio (New Advent, en inglés)', 'url': 'https://www.newadvent.org/fathers/2811.htm'}
ANTEN = {'label': 'Athanasius · Life of Antony (New Advent)', 'url': 'https://www.newadvent.org/fathers/2811.htm'}

AM = ('Señor Jesús, / hoy es domingo, / y en el Evangelio Juan Bautista te señala: / este es el Cordero de Dios. // '
      'Dos discípulos te siguieron, / y tú les preguntaste: / ¿qué buscan? / Ellos quisieron saber dónde vivías, / y tú les dijiste: / vengan y verán. // '
      'Esta mañana también te buscamos. / Muéstranos dónde vives, / en tu Palabra, / en la Eucaristía, / en los pobres. // '
      'Como el niño Samuel, / queremos decirte: / habla, Señor, / que tu siervo escucha. // '
      'Hoy la Iglesia recuerda a San Antonio abad, / que oyó tu Evangelio en la iglesia / y lo dejó todo para seguirte. // '
      'Danos un corazón disponible, / sin miedo a lo que nos pidas, / y, como Andrés, / ganas de llevar a otros hasta ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Andrés pasó una tarde con Jesús / y al día siguiente corrió a buscar a su hermano: / hemos encontrado al Mesías. // '
      'Esta noche piensa en alguien de tu familia / o en un amigo / a quien te gustaría acercar a Dios. / No hace falta hablar mucho. / Basta con quererlo / y rezar por él. // '
      'Que el domingo termine en paz, / y que la semana empiece con el Señor. // '
      'San Antonio abad, / ruega por nosotros. // Amén.')
PR_EN = ('Lord Jesus, today is Sunday, and in the Gospel John the Baptist points to you: behold the Lamb of God. Two disciples followed you, and you asked them, what are you looking for? They wanted to know where you lived, and you told them, come and see. '
         'This morning we are looking for you too. Show us where you live: in your Word, in the Eucharist, in the poor. Like the boy Samuel we want to say to you: speak, Lord, your servant is listening. '
         'Today the Church remembers Saint Antony the Abbot, who heard your Gospel in church and left everything to follow you. Give us a willing heart and, like Andrew, the desire to bring others to you. Amen.')

D = {'date': '2027-01-17', 'slug': 'ii-domingo-del-tiempo-ordinario', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'II Domingo del Tiempo Ordinario', 'title': 'Con San Antonio abad', 'am': AM, 'pm': PM,
  'liturgy': 'II Domingo del tiempo ordinario, ciclo B · 1 Sam 3; Sal 40; 1 Cor 6; Jn 1,35-42 · se recuerda a San Antonio abad',
  'virtue': 'La disponibilidad',
  'gesture': 'Hoy invita a alguien a la misa del domingo, o cuéntale a alguien por qué sigues a Jesús.',
  'life': ['En el Evangelio de este domingo, Juan Bautista ve pasar a Jesús y dice a dos de sus discípulos: «Éste es el Cordero de Dios». Ellos lo siguen. Jesús se vuelve y les pregunta qué buscan; ellos le preguntan dónde vive, y él responde: «Venid y veréis». Uno de los dos era Andrés.',
           'Andrés va enseguida a buscar a su hermano Simón y le dice: «Hemos hallado al Mesías». Lo lleva a Jesús, que le da un nombre nuevo, Pedro. La primera lectura cuenta la vocación del niño Samuel, que aprende a responder: «Habla, Señor, que tu siervo escucha».',
           'Este domingo cae el 17 de enero, día de San Antonio abad. Según su biógrafo San Atanasio, Antonio tenía unos dieciocho o veinte años cuando fallecieron sus padres. Poco después oyó en la iglesia las palabras de Jesús: «Si quieres ser perfecto, ve, vende lo que tienes y dalo a los pobres». Repartió entre los vecinos las tierras de su familia y confió a su hermana a un grupo de vírgenes consagradas.',
           'Después se retiró al desierto de Egipto para vivir de oración y trabajo, y muchos fueron a buscarlo como padre espiritual. Por eso se le llama padre de los monjes. Su vida, escrita por San Atanasio, inspiró a generaciones de cristianos.'],
  'facts': ['El Evangelio de este domingo, ciclo B, es Juan 1,35-42: la llamada de los primeros discípulos.', 'Benedicto XVI recordó que la liturgia bizantina llama a Andrés «protóclito», el primer llamado.', 'Según San Atanasio, Antonio oyó en la iglesia el Evangelio de Mateo 19,21 y repartió sus tierras entre los vecinos.'],
  'book': {'title': 'Los apóstoles: Andrés, el protóclito', 'author': 'Benedicto XVI, catequesis de 2006', 'quote': 'Andrés, por tanto, fue el primero de los Apóstoles en ser llamado a seguir a Jesús.', 'cite': 'Benedicto XVI, 14 de junio de 2006', 'note': 'Una de las catequesis de Benedicto XVI sobre los apóstoles. Cuenta la historia de Andrés, el discípulo del Evangelio de hoy.'},
  'sources': [EV, B16, ANT],
  'nameNote': '«Cordero de Dios» traduce el latín Agnus Dei; Juan Bautista lo dice de Jesús en el Evangelio de hoy.'},
 'en': {'name': 'Second Sunday in Ordinary Time', 'title': 'With Saint Antony the Abbot', 'prayer': PR_EN,
  'liturgy': 'Second Sunday in Ordinary Time, Year B · 1 Sam 3; Ps 40; 1 Cor 6; Jn 1:35-42 · Saint Antony the Abbot is remembered',
  'virtue': 'Readiness',
  'gesture': 'Today invite someone to Sunday Mass, or tell someone why you follow Jesus.',
  'life': ['In this Sunday’s Gospel, John the Baptist sees Jesus pass by and says to two of his disciples, “Behold, the Lamb of God.” They follow him. Jesus turns and asks what they are looking for; they ask where he is staying, and he answers, “Come and see.” One of the two was Andrew.',
           'Andrew goes straight to find his brother Simon and tells him, “We have found the Messiah.” He brings him to Jesus, who gives him a new name, Peter. The first reading tells of the call of the boy Samuel, who learns to answer, “Speak, Lord, for your servant is listening.”',
           'This Sunday falls on January 17, the day of Saint Antony the Abbot. According to his biographer Saint Athanasius, Antony was about eighteen or twenty when his parents died. Soon after, he heard in church the words of Jesus, “If you would be perfect, go and sell what you have and give to the poor.” He gave his family’s land to the villagers and entrusted his sister to a group of consecrated virgins.',
           'Then he withdrew into the Egyptian desert to live by prayer and work, and many came to him as a spiritual father. That is why he is called the father of monks. His life, written by Saint Athanasius, inspired generations of Christians.'],
  'facts': ['This Sunday’s Gospel, Year B, is John 1:35-42: the call of the first disciples.', 'Benedict XVI recalled that the Byzantine liturgy calls Andrew “Protoclete,” the first called.', 'According to Saint Athanasius, Antony heard Matthew 19:21 read in church and gave his land to the villagers.'],
  'book': {'title': 'The Apostles: Andrew, the Protoclete', 'author': 'Benedict XVI, catechesis of 2006', 'quote': '', 'cite': '', 'note': 'One of Benedict XVI’s catecheses on the apostles. It tells the story of Andrew, the disciple in today’s Gospel.'},
  'sources': [B16EN, ANTEN],
  'nameNote': '“Lamb of God” translates the Latin Agnus Dei; John the Baptist says it of Jesus in today’s Gospel.'},
 'short': {
  'it': ('II Domenica del Tempo Ordinario', 'Con sant’Antonio abate', 'Oggi invita qualcuno alla Messa.', 'Signore Gesù, mostraci dove abiti. Parla, Signore, il tuo servo ti ascolta. Amen.', '«Ecco l’Agnello di Dio»: Andrea segue Gesù e porta a lui suo fratello Pietro.', 'La disponibilità'),
  'pt': ('II Domingo do Tempo Comum', 'Com Santo Antão abade', 'Hoje convida alguém para a Missa.', 'Senhor Jesus, mostra-nos onde moras. Fala, Senhor, que o teu servo escuta. Amém.', '«Eis o Cordeiro de Deus»: André segue Jesus e leva-lhe o irmão Pedro.', 'A disponibilidade'),
  'fr': ('IIe dimanche du Temps ordinaire', 'Avec saint Antoine le Grand', 'Aujourd’hui, invite quelqu’un à la messe.', 'Seigneur Jésus, montre-nous où tu demeures. Parle, Seigneur, ton serviteur écoute. Amen.', '« Voici l’Agneau de Dieu » : André suit Jésus et lui amène son frère Pierre.', 'La disponibilité'),
  'de': ('Zweiter Sonntag im Jahreskreis', 'Mit dem heiligen Antonius dem Großen', 'Lade heute jemanden zur Messe ein.', 'Herr Jesus, zeige uns, wo du wohnst. Rede, Herr, dein Diener hört. Amen.', '„Seht, das Lamm Gottes“: Andreas folgt Jesus und bringt seinen Bruder Petrus zu ihm.', 'Bereitschaft'),
  'la': ('Dominica II per annum', 'Cum S. Antonio abbate', 'Hodie aliquem ad Missam invita.', 'Domine Iesu, ostende nobis ubi manes. Loquere, Domine, quia audit servus tuus. Amen.', '«Ecce Agnus Dei»: Andreas Iesum sequitur.', 'Promptitudo')},
 'bookShort': ('De Andrea Apostolo', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «Cordero de Dios»', 'la': 'Quid significet «Agnus Dei»', 'en': 'What “Lamb of God” means', 'it': 'Che cosa significa «Agnello di Dio»', 'pt': 'O que significa «Cordeiro de Deus»', 'fr': 'Ce que signifie « Agneau de Dieu »', 'de': 'Was „Lamm Gottes“ bedeutet', 'pl': 'Co znaczy „Baranek Boży”', 'tl': 'Ano ang kahulugan ng «Kordero ng Diyos»', 'sw': 'Maana ya «Mwanakondoo wa Mungu»'},
 'names': {'la': 'Agnus Dei', 'es': 'Cordero de Dios', 'it': 'Agnello di Dio', 'pt': 'Cordeiro de Deus', 'fr': 'Agneau de Dieu', 'en': 'Lamb of God', 'de': 'Lamm Gottes', 'pl': 'Baranek Boży', 'tl': 'Kordero ng Diyos', 'sw': 'Mwanakondoo wa Mungu'},
 'feast': k('Domingo 17 de enero de 2027', 'Sunday, January 17, 2027', 'Domenica 17 gennaio 2027', 'Domingo, 17 de janeiro de 2027', 'Dimanche 17 janvier 2027', 'Sonntag, 17. Januar 2027', 'Dominica XVII Ianuarii MMXXVII'),
 'places': [
  {'lat': 31.8370, 'lon': 35.5500, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Río Jordán', 'Juan señala a Jesús: este es el Cordero de Dios.'), ('en', 'Jordan River', 'John points to Jesus: behold the Lamb of God.'), ('it', 'Fiume Giordano', 'Ecco l’Agnello di Dio.'), ('pt', 'Rio Jordão', 'Eis o Cordeiro de Deus.'), ('fr', 'Jourdain', 'Voici l’Agneau de Dieu.'), ('de', 'Jordan', 'Seht, das Lamm Gottes.'), ('la', 'Iordanes', 'Ecce Agnus Dei.')]}},
  {'lat': 28.9250, 'lon': 32.3480, 'year': 's. IV', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Desierto de Egipto', 'San Antonio vive de oración y trabajo.'), ('en', 'Egyptian desert', 'Saint Antony lives by prayer and work.'), ('it', 'Deserto d’Egitto', 'Sant’Antonio, padre dei monaci.'), ('pt', 'Deserto do Egito', 'Santo Antão, pai dos monges.'), ('fr', 'Désert d’Égypte', 'Saint Antoine, père des moines.'), ('de', 'Ägyptische Wüste', 'Antonius, Vater der Mönche.'), ('la', 'Desertum Aegypti', 'S. Antonius, pater monachorum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del II domingo', 'lead': 'El Agnus Dei gregoriano, el coral de Bach «Cristo, Cordero de Dios», y un himno copto de Egipto, la tierra de San Antonio abad.'},
                'en': {'title': 'Music for the Second Sunday', 'lead': 'The Gregorian Agnus Dei, Bach’s chorale “Christ, Lamb of God,” and a Coptic hymn from Egypt, the land of Saint Antony the Abbot.'}},
 'hymns': [
  {'title': 'Agnus Dei · Missa de Angelis', 'lang': 'la', 'sub': k('Canto gregoriano de la misa', 'Gregorian chant of the Mass', 'Canto gregoriano della Messa', 'Canto gregoriano da Missa', 'Chant grégorien de la messe', 'Gregorianischer Gesang der Messe', 'Cantus Missae'),
   'note': k('Las palabras de Juan Bautista en el Evangelio de hoy, que la Iglesia canta en cada misa antes de la comunión.', 'John the Baptist’s words in today’s Gospel, which the Church sings at every Mass before communion.', '', '', '', '', ''),
   'latin': ['Agnus Dei, qui tollis peccata mundi,\nmiserere nobis.\nAgnus Dei, qui tollis peccata mundi,\ndona nobis pacem.'],
   'tr': k(['Cordero de Dios, que quitas el pecado del mundo,\nten piedad de nosotros.\nCordero de Dios, que quitas el pecado del mundo,\ndanos la paz.'], ['Lamb of God, you take away the sins of the world,\nhave mercy on us.\nLamb of God, you take away the sins of the world,\ngrant us peace.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=Gv77Jtes9nY')]},
  {'title': 'Christe, du Lamm Gottes · Bach', 'lang': 'de', 'sub': k('Coral de la cantata BWV 23', 'Chorale from Cantata BWV 23', 'Corale della cantata BWV 23', 'Coral da cantata BWV 23', 'Choral de la cantate BWV 23', 'Choral aus der Kantate BWV 23', 'Choralis'),
   'note': k('«Cristo, Cordero de Dios, que quitas los pecados del mundo»: el Agnus Dei en el alemán de Lutero, en la música de Bach.', '“Christ, Lamb of God, who takes away the sins of the world”: the Agnus Dei in German, set by Bach.', '', '', '', '', ''),
   'listen': [listen('Kay Johannsen', 'choir', 'https://www.youtube.com/watch?v=ITijw0-ZIl0')]},
  {'title': 'Tai Shori', 'lang': 'cop', 'sub': k('Himno copto del incensario', 'Coptic Hymn of the Censer', 'Inno copto dell’incensiere', 'Hino copta do incensário', 'Hymne copte de l’encensoir', 'Koptischer Weihrauchhymnus', 'Hymnus Copticus'),
   'note': k('Un canto de la Iglesia copta de Egipto, la tierra de San Antonio, interpretado en una parroquia que lleva su nombre.', 'A chant of the Coptic Church of Egypt, Saint Antony’s land, sung in a parish that bears his name.', '', '', '', '', ''),
   'listen': [listen('Saint Anthony Coptic Orthodox Church', 'eastern', 'https://www.youtube.com/watch?v=XQUwnU-osuI')]}],
 'playlistLabel': k('II domingo: escucha las tres piezas seguidas', 'Second Sunday: play all three pieces', 'II domenica: ascolta tutti i brani', 'II domingo: ouve todas as peças', 'IIe dimanche : écoute les trois pièces', 'Zweiter Sonntag: alle Stücke anhören', 'Dominica II: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, B16EN | {'lang': 'en'}, EV | {'lang': 'es'}],
  'es': {'title': 'Los apóstoles: Andrés, el protóclito', 'paras': [
   'Entre 2006 y 2007, Benedicto XVI dedicó sus audiencias de los miércoles a los apóstoles y a los primeros discípulos de Jesús. La del 14 de junio de 2006 está dedicada a Andrés, el discípulo que aparece en el Evangelio de este domingo.',
   'El Papa recuerda que Andrés era hermano de Pedro, que los dos eran pescadores, y que antes había sido discípulo de Juan Bautista. Fue Juan quien le señaló a Jesús como el Cordero de Dios.',
   'Andrés fue el primero de los apóstoles en ser llamado a seguir a Jesús. Por eso la liturgia bizantina lo llama «protóclito», que quiere decir «el primer llamado».',
   'Lo primero que hace después de conocer a Jesús es ir a buscar a su hermano: «Hemos hallado al Mesías». El Papa ve en esto el corazón de la misión: quien encuentra a Cristo no se lo guarda.',
   'La catequesis cuenta también que Andrés y Felipe llevaron a Jesús a unos griegos que querían verlo, y que, según la tradición, Andrés fue crucificado en Patrás, en Grecia, en una cruz en forma de X. Recuerda que Roma y Constantinopla se llaman Iglesias hermanas por la hermandad de Pedro y Andrés.',
   'Siguen sirviendo dos ideas: que la fe se contagia de persona a persona, como de Andrés a Pedro; y que a veces nuestro trabajo es solo llevar a alguien hasta Jesús.',
   'Para un cuarto de hora, lee esta catequesis, gratis en la página del Vaticano, y después vuelve a leer el Evangelio de hoy.']},
  'en': {'title': 'The Apostles: Andrew, the Protoclete', 'paras': [
   'Between 2006 and 2007, Benedict XVI devoted his Wednesday audiences to the apostles and first disciples of Jesus. The one of June 14, 2006, is about Andrew, the disciple in this Sunday’s Gospel.',
   'The Pope recalls that Andrew was Peter’s brother, that both were fishermen, and that he had first been a disciple of John the Baptist. It was John who pointed Jesus out to him as the Lamb of God.',
   'Andrew was the first of the apostles to be called to follow Jesus. That is why the Byzantine liturgy calls him “Protoclete,” meaning “the first called.”',
   'The first thing he does after meeting Jesus is to go and find his brother: “We have found the Messiah.” The Pope sees here the heart of mission: whoever finds Christ does not keep him to himself.',
   'The catechesis also tells how Andrew and Philip brought some Greeks who wanted to see Jesus, and that, according to tradition, Andrew was crucified at Patras, in Greece, on an X-shaped cross. It recalls that Rome and Constantinople call each other sister Churches because of the brotherhood of Peter and Andrew.',
   'Two ideas still help: faith spreads from person to person, as from Andrew to Peter; and sometimes our task is simply to bring someone to Jesus.',
   'For a quarter of an hour, read this catechesis, free on the Vatican website, and then read today’s Gospel again.']}}}

if __name__ == '__main__':
    build(D)
