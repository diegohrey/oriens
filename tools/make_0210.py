import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 10 de febrero de 2027: Miércoles de Ceniza', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-10'}
B13 = {'label': 'Benedicto XVI · Homilía del Miércoles de Ceniza, 13 de febrero de 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2013/documents/hf_ben-xvi_hom_20130213_ceneri.html'}
B13EN = {'label': 'Benedict XVI · Ash Wednesday homily, February 13, 2013 (vatican.va, in Spanish)', 'url': B13['url']}

AM = ('Señor, / hoy empieza la Cuaresma. / Hoy nos marcan la frente con ceniza / y nos dicen: / conviértete y cree en el Evangelio. // '
      'El profeta Joel nos llama: / vuelvan a mí de todo corazón. / Rasguen el corazón / y no los vestidos, / porque el Señor es compasivo y misericordioso, / lento a la ira / y rico en amor. // '
      'Jesús nos enseña tres caminos / para estos cuarenta días: / la limosna, / la oración / y el ayuno. / Y nos pide vivirlos en secreto, / sin buscar aplausos, / porque el Padre ve en lo escondido. // '
      'Señor, / dame un corazón nuevo / y un espíritu firme. / Que esta Cuaresma no sea una costumbre más, / sino un regreso a casa, / a tus brazos de Padre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy muchos llevamos una cruz de ceniza en la frente. / Polvo somos, / y en las manos de Dios / ese polvo se vuelve vida. // '
      'Esta noche, / en silencio, / piensa con calma / qué quieres dejar en esta Cuaresma / y qué quieres empezar. / Elige una sola cosa, / pequeña y concreta. // '
      'El salmo de hoy reza: / oh Dios, / crea en mí un corazón puro. / Repítelo despacio antes de dormir. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Lord, today Lent begins. Today they mark our foreheads with ashes and tell us: repent and believe in the Gospel. The prophet Joel calls us: return to me with all your heart. Rend your hearts and not your garments, for the Lord is gracious and merciful, slow to anger and rich in love. '
         'Jesus teaches us three paths for these forty days: almsgiving, prayer and fasting. And he asks us to live them in secret, without seeking applause, because the Father sees in secret. '
         'Lord, give me a new heart and a steadfast spirit. May this Lent not be one more habit, but a return home, to your arms as Father. Amen.')

D = {'date': '2027-02-10', 'slug': 'miercoles-de-ceniza', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Miércoles de Ceniza', 'title': 'Comienza la Cuaresma', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de Ceniza · Día de ayuno y abstinencia · Jl 2,12-18; Sal 51; 2 Cor 5,20–6,2; Mt 6,1-6.16-18',
  'virtue': 'La conversión del corazón',
  'gesture': 'Hoy elige una sola cosa concreta para esta Cuaresma y empiézala.',
  'life': ['El Miércoles de Ceniza abre la Cuaresma, los cuarenta días con que la Iglesia se prepara para la Pascua. En 2027 la Pascua cae el 28 de marzo. Los cuarenta días recuerdan los cuarenta días de Jesús en el desierto, y también los cuarenta años del pueblo de Israel camino de la tierra prometida.',
           'En la Biblia, cubrirse de ceniza es un signo de penitencia y de humildad: así lo hicieron los habitantes de Nínive cuando escucharon a Jonás, y así habla Job ante Dios. En los primeros siglos, los cristianos que se preparaban para reconciliarse con la Iglesia recibían la ceniza al empezar la Cuaresma; con el tiempo, todos los fieles quisieron recibirla.',
           'La ceniza se hace quemando los ramos bendecidos del Domingo de Ramos del año anterior. El sacerdote la pone en la frente diciendo «Conviértete y cree en el Evangelio» o «Acuérdate de que eres polvo y al polvo volverás». No es un sacramento, sino un sacramental, y cualquiera puede recibirla.',
           'Hoy es día de ayuno y abstinencia, según las normas de la Iglesia. Las lecturas marcan el camino: Joel llama a volver a Dios de todo corazón, San Pablo dice que «ahora es el tiempo favorable», y Jesús enseña la limosna, la oración y el ayuno vividos en secreto. En el Miércoles de Ceniza de 2013, dos días después de anunciar su renuncia, Benedicto XVI predicó sobre estas mismas lecturas.'],
  'facts': ['La ceniza se hace quemando los ramos del Domingo de Ramos del año anterior.', 'Los cuarenta días recuerdan los cuarenta días de Jesús en el desierto.', 'En 2013 Benedicto XVI celebró el Miércoles de Ceniza dos días después de anunciar su renuncia.'],
  'book': {'title': 'Homilía del Miércoles de Ceniza de 2013', 'author': 'Benedicto XVI', 'quote': 'Rasgad los corazones y no las vestiduras.', 'cite': 'Benedicto XVI, 13 de febrero de 2013, citando a Joel 2,13', 'note': 'La homilía de Benedicto XVI en la basílica de San Pedro, dos días después de anunciar su renuncia, sobre la conversión, la unidad de la Iglesia y las obras hechas en secreto.'},
  'sources': [EV, B13],
  'nameNote': 'La palabra «ceniza» viene del latín cinis. «Cuaresma» viene de quadragesima, «el día cuadragésimo».'},
 'en': {'name': 'Ash Wednesday', 'title': 'Lent begins', 'prayer': PR_EN,
  'liturgy': 'Ash Wednesday · Day of fasting and abstinence · Jl 2:12-18; Ps 51; 2 Cor 5:20–6:2; Mt 6:1-6, 16-18',
  'virtue': 'Conversion of heart',
  'gesture': 'Today choose one concrete thing for this Lent and begin it.',
  'life': ['Ash Wednesday opens Lent, the forty days in which the Church prepares for Easter. In 2027 Easter falls on March 28. The forty days recall Jesus’ forty days in the desert, and also Israel’s forty years on the way to the promised land.',
           'In the Bible, covering oneself with ashes is a sign of penance and humility: so did the people of Nineveh when they heard Jonah, and so Job speaks before God. In the first centuries, Christians preparing to be reconciled with the Church received ashes at the start of Lent; in time, all the faithful wished to receive them.',
           'The ashes are made by burning the blessed palms of the previous year’s Palm Sunday. The priest places them on the forehead, saying “Repent and believe in the Gospel” or “Remember that you are dust, and to dust you shall return.” It is not a sacrament but a sacramental, and anyone may receive it.',
           'Today is a day of fasting and abstinence, according to the Church’s norms. The readings show the way: Joel calls us to return to God with all our heart, Saint Paul says that “now is the acceptable time,” and Jesus teaches almsgiving, prayer and fasting lived in secret. On Ash Wednesday 2013, two days after announcing his resignation, Benedict XVI preached on these same readings.'],
  'facts': ['The ashes are made by burning the previous year’s Palm Sunday palms.', 'The forty days recall Jesus’ forty days in the desert.', 'In 2013 Benedict XVI celebrated Ash Wednesday two days after announcing his resignation.'],
  'book': {'title': 'Ash Wednesday homily, 2013', 'author': 'Benedict XVI', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s homily in Saint Peter’s Basilica, two days after announcing his resignation, on conversion, the unity of the Church and works done in secret.'},
  'sources': [B13EN],
  'nameNote': '“Lent” comes from the Old English word for spring. In Latin it is Quadragesima, “the fortieth day.”'},
 'namesTitle': {'es': 'Qué significa «ceniza»', 'la': 'Quid significet «cinis»', 'en': 'What “ash” means', 'it': 'Che cosa significa «cenere»', 'pt': 'O que significa «cinza»', 'fr': 'Ce que signifie « cendre »', 'de': 'Was „Asche“ bedeutet', 'pl': 'Co znaczy „popiół”', 'tl': 'Ano ang kahulugan ng «abo»', 'sw': 'Maana ya «majivu»'},
 'short': {
  'it': ('Mercoledì delle Ceneri', 'Inizia la Quaresima', 'Oggi scegli una cosa concreta per questa Quaresima.', 'Signore, dammi un cuore nuovo. Amen.', 'Inizio dei quaranta giorni verso la Pasqua.', 'La conversione del cuore'),
  'pt': ('Quarta-feira de Cinzas', 'Começa a Quaresma', 'Hoje escolhe uma coisa concreta para esta Quaresma.', 'Senhor, dá-me um coração novo. Amém.', 'Início dos quarenta dias rumo à Páscoa.', 'A conversão do coração'),
  'fr': ('Mercredi des Cendres', 'Le Carême commence', 'Aujourd’hui, choisis une chose concrète pour ce Carême.', 'Seigneur, donne-moi un cœur nouveau. Amen.', 'Début des quarante jours vers Pâques.', 'La conversion du cœur'),
  'de': ('Aschermittwoch', 'Die Fastenzeit beginnt', 'Wähle heute eine konkrete Sache für diese Fastenzeit.', 'Herr, schenke mir ein neues Herz. Amen.', 'Beginn der vierzig Tage auf Ostern hin.', 'Umkehr des Herzens'),
  'la': ('Feria IV Cinerum', 'Initium Quadragesimae', 'Hodie unam rem pro Quadragesima elige.', 'Cor mundum crea in me, Deus. Amen.', 'Initium quadraginta dierum ad Pascha.', 'Conversio cordis')},
 'bookShort': ('Homilia Feriae IV Cinerum MMXIII', 'Benedictus XVI'),
 'names': {'la': 'Cinis', 'es': 'Ceniza', 'it': 'Cenere', 'pt': 'Cinza', 'fr': 'Cendre', 'en': 'Ash', 'de': 'Asche', 'pl': 'Popiół', 'tl': 'Abo', 'sw': 'Majivu'},
 'feast': k('Miércoles de Ceniza, 10 de febrero de 2027', 'Ash Wednesday, February 10, 2027', 'Mercoledì delle Ceneri, 10 febbraio 2027', 'Quarta-feira de Cinzas, 10 de fevereiro de 2027', 'Mercredi des Cendres, 10 février 2027', 'Aschermittwoch, 10. Februar 2027', 'Feria IV Cinerum'),
 'hymnsIntro': {'es': {'title': 'La música del Miércoles de Ceniza', 'lead': 'El salmo 51 del día, «Miserere», en la música de Gregorio Allegri, y dos cantos gregorianos de la Cuaresma: «Attende Domine», «Escucha, Señor», y «Parce Domine», «Perdona, Señor, a tu pueblo».'},
                'en': {'title': 'Music for Ash Wednesday', 'lead': 'The day’s Psalm 51, the “Miserere,” set by Gregorio Allegri, and two Gregorian chants of Lent: “Attende Domine,” “Hear us, Lord,” and “Parce Domine,” “Spare your people, Lord.”'}},
 'hymns': [
  {'title': 'Miserere · Allegri', 'lang': 'la', 'sub': k('Salmo 51', 'Psalm 51', 'Salmo 51', 'Salmo 51', 'Psaume 51', 'Psalm 51', 'Psalmus L'),
   'note': k('El salmo responsorial de hoy, «Misericordia, Dios mío, por tu bondad», en la célebre polifonía que durante siglos se cantó en la Capilla Sixtina.', 'Today’s responsorial psalm, “Have mercy on me, O God,” in the famous polyphony sung for centuries in the Sistine Chapel.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=Hm2x22I_CPE')]},
  {'title': 'Attende Domine', 'lang': 'la', 'sub': k('Himno gregoriano de Cuaresma', 'Gregorian hymn for Lent', 'Inno gregoriano di Quaresima', 'Hino gregoriano da Quaresma', 'Hymne grégorienne du Carême', 'Gregorianischer Fastenhymnus', 'Hymnus Quadragesimae'),
   'note': k('«Escucha, Señor, y ten piedad, porque hemos pecado contra ti»: el canto de súplica de los domingos de Cuaresma.', '“Hear us, Lord, and have mercy, for we have sinned against you”: the chant of supplication for the Sundays of Lent.', '', '', '', '', ''),
   'listen': [listen('Catholic Hymn', 'chant', 'https://www.youtube.com/watch?v=NY4b49A5xJ8')]},
  {'title': 'Parce Domine', 'lang': 'la', 'sub': k('Antífona de Cuaresma, de Joel 2', 'Lenten antiphon, from Joel 2', 'Antifona di Quaresima, da Gioele 2', 'Antífona da Quaresma, de Joel 2', 'Antienne du Carême, de Joël 2', 'Fastenantiphon nach Joel 2', 'Antiphona'),
   'note': k('«Perdona, Señor, perdona a tu pueblo»: las palabras de la primera lectura de hoy, del profeta Joel, hechas canto.', '“Spare, Lord, spare your people”: the words of today’s first reading, from the prophet Joel, made into song.', '', '', '', '', ''),
   'listen': [listen('Tu Es Petrus', 'chant', 'https://www.youtube.com/watch?v=XzMTjjMNt9c')]}],
 'playlistLabel': k('Miércoles de Ceniza: escucha las tres piezas seguidas', 'Ash Wednesday: play all three pieces', 'Mercoledì delle Ceneri: ascolta tutti i brani', 'Quarta-feira de Cinzas: ouve todas as peças', 'Mercredi des Cendres : écoute les trois pièces', 'Aschermittwoch: alle Stücke anhören', 'Feria IV Cinerum: omnia audi'),
 'bookDeep': {'links': [B13 | {'lang': 'es'}],
  'es': {'title': 'Homilía del Miércoles de Ceniza de 2013', 'paras': [
   'El 11 de febrero de 2013 Benedicto XVI anunció que dejaba el ministerio de Pedro. Dos días después, el Miércoles de Ceniza, celebró la Misa en la basílica de San Pedro, y no en Santa Sabina, donde los papas suelen empezar la Cuaresma, por las circunstancias de aquellos días.',
   'Empieza agradeciendo a los fieles de Roma su cariño y pidiendo sus oraciones. Y enseguida va a la primera lectura, el profeta Joel: «convertíos a mí de todo corazón». Volver a Dios, dice, solo es posible porque Dios es misericordioso y nos espera.',
   'Comenta la frase «rasgad los corazones y no las vestiduras». Señala que somos rápidos para escandalizarnos de los pecados de los demás y lentos para examinar los propios.',
   'Joel llama a reunir a todo el pueblo, y el Papa saca de ahí una enseñanza: la fe no se vive a solas, «la fe es necesariamente eclesial». Las divisiones y las rivalidades dentro de la Iglesia desfiguran su rostro, y la unidad es un testimonio para los que están lejos.',
   'Con San Pablo recuerda que «ahora es el tiempo favorable» y que en la cruz Cristo cargó con nuestro pecado para reconciliarnos con Dios. Pide escuchar más la Palabra de Dios en esta Cuaresma.',
   'Por último explica el Evangelio: la limosna, la oración y el ayuno. Jesús denuncia la hipocresía religiosa, la que busca aparentar y recibir aplausos. La verdadera recompensa es estar con Dios, y por eso «tu Padre, que ve en lo escondido, te recompensará».',
   'La homilía está gratis en la página del Vaticano y se lee en un cuarto de hora. Termina confiando la Cuaresma a la Virgen María.']},
  'en': {'title': 'Ash Wednesday homily, 2013', 'paras': [
   'On February 11, 2013, Benedict XVI announced that he was laying down the ministry of Peter. Two days later, on Ash Wednesday, he celebrated Mass in Saint Peter’s Basilica, not in Santa Sabina, where popes usually begin Lent, because of the circumstances of those days.',
   'He begins by thanking the faithful of Rome for their affection and asking for their prayers. Then he turns to the first reading, the prophet Joel: “return to me with all your heart.” Returning to God, he says, is possible only because God is merciful and waits for us.',
   'He comments on the line “rend your hearts and not your garments.” He notes that we are quick to be scandalized by the sins of others and slow to examine our own.',
   'Joel calls the whole people to gather, and the Pope draws a lesson from it: faith is not lived alone; faith is necessarily ecclesial. Divisions and rivalries within the Church disfigure her face, and unity is a witness to those who are far away.',
   'With Saint Paul he recalls that “now is the acceptable time” and that on the Cross Christ bore our sin to reconcile us with God. He asks us to listen more to the Word of God this Lent.',
   'Finally he explains the Gospel: almsgiving, prayer and fasting. Jesus denounces religious hypocrisy, the kind that seeks appearances and applause. The true reward is to be with God, and so “your Father, who sees in secret, will reward you.”',
   'The homily is free on the Vatican website, in Spanish and other languages, and takes about fifteen minutes to read. It ends by entrusting Lent to the Virgin Mary.']}}}

if __name__ == '__main__':
    build(D)
