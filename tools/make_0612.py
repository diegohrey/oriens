import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 12 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-12'}
VN = {'label': 'Vatican News · Santos del 12 de junio: San Onofre, anacoreta', 'url': 'https://www.vaticannews.va/es/santos/06/12.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 2464-2513: El octavo mandamiento (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s2c2a8_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 2464-2513: The Eighth Commandment (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_three/section_two/chapter_two/article_8.html'}

AM = ('Señor Jesús, / hoy nos dices: / habéis oído que se dijo a los antiguos: / no jurarás en falso, / y cumplirás tus votos al Señor. / Pero yo os digo: / no juréis en absoluto, / ni por el cielo, que es el trono de Dios, / ni por la tierra, que es el estrado de sus pies, / ni por Jerusalén, que es la ciudad del gran Rey. / Ni jures por tu cabeza, / porque no puedes volver blanco o negro un solo pelo. / A vosotros os basta decir sí o no. / Lo que pasa de ahí viene del Maligno. // '
      'Señor, / que hoy mi palabra sea sencilla y verdadera, / como la tuya, / y que nunca engañe a nadie. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor es compasivo y misericordioso. // '
      'Hoy recordamos a San Onofre, / un ermitaño de Egipto / que vivió muchos años solo en el desierto, / rezando y haciendo penitencia. / Un monje llamado Pafnucio lo encontró ya anciano / y contó su historia. / En Colombia, un pueblo de Sucre lleva su nombre. // '
      'Esta noche, / antes de dormir, / quédate un momento en silencio con Dios. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: you have heard that it was said to your ancestors: do not take a false oath, but make good to the Lord all that you vow. But I say to you: do not swear at all, not by heaven, for it is God’s throne, nor by the earth, for it is his footstool, nor by Jerusalem, for it is the city of the great King. Do not swear by your head, for you cannot make a single hair white or black. Let your yes mean yes, and your no mean no. Anything more is from the Evil One. '
         'Lord, may my word today be simple and true, like yours, and may I never deceive anyone. Amen.')

D = {'date': '2027-06-12', 'slug': 'san-onofre', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Onofre, anacoreta', 'title': 'El ermitaño del desierto', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la X semana del tiempo ordinario · 2 Cor 5,14-21; Sal 102; Mt 5,33-37',
  'virtue': 'Sinceridad',
  'gesture': 'Hoy di siempre la verdad, también en lo pequeño.',
  'life': ['Onofre fue un ermitaño que vivió en el desierto de Egipto, probablemente en el siglo IV o V. Lo poco que sabemos de él viene del relato de un monje llamado Pafnucio, que recorrió el desierto para conocer a los solitarios que vivían allí.',
           'Según ese relato, Onofre había sido monje en un monasterio cerca de Hermópolis, y dejó la comunidad para vivir solo en el desierto, siguiendo el ejemplo de Elías y de Juan Bautista. Pasó allí muchísimos años en oración y penitencia.',
           'Cuentan que Pafnucio lo encontró ya muy anciano, cubierto solo por su larga barba y sus cabellos, y que Onofre le habló de la ayuda de Dios en su soledad. Según la tradición, un ángel le llevaba la comunión los domingos.',
           'Pafnucio estuvo con él cuando partió a la casa del Padre, y lo sepultó en el desierto. Su devoción se extendió por Oriente y Occidente, y en América Latina es muy querido: en Colombia, un municipio de Sucre lleva su nombre.'],
  'facts': ['Fue ermitaño en el desierto de Egipto.', 'Su historia la contó el monje Pafnucio.', 'Un municipio de Sucre, en Colombia, lleva su nombre.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: El octavo mandamiento', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'La verdad como rectitud de la acción y de la palabra humana, tiene por nombre veracidad, sinceridad o franqueza.', 'cite': 'Catecismo de la Iglesia Católica, 2468', 'note': 'Las páginas del Catecismo sobre el mandamiento de no mentir, que explican el Evangelio de hoy: que vuestro sí sea sí.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Onofre viene del egipcio, a través del griego «Onúphrios»: el que siempre es bueno.'},
 'en': {'name': 'Saint Onuphrius, Anchorite', 'title': 'The hermit of the desert', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Tenth Week in Ordinary Time · 2 Cor 5:14-21; Ps 103; Mt 5:33-37',
  'virtue': 'Sincerity',
  'gesture': 'Today always tell the truth, even in small things.',
  'life': ['Onuphrius was a hermit who lived in the desert of Egypt, probably in the fourth or fifth century. The little we know of him comes from the account of a monk named Paphnutius, who traveled the desert to meet the solitaries who lived there.',
           'According to that account, Onuphrius had been a monk in a monastery near Hermopolis, and left the community to live alone in the desert, following the example of Elijah and John the Baptist. He spent a great many years there in prayer and penance.',
           'It is told that Paphnutius found him very old, covered only by his long beard and hair, and that Onuphrius spoke to him of God’s help in his solitude. According to tradition, an angel brought him communion on Sundays.',
           'Paphnutius was with him when he went home to the Father, and buried him in the desert. His devotion spread through East and West, and in Latin America he is much loved: in Colombia, a municipality in Sucre bears his name.'],
  'facts': ['He was a hermit in the desert of Egypt.', 'His story was told by the monk Paphnutius.', 'A municipality in Sucre, Colombia, bears his name.'],
  'book': {'title': 'Catechism of the Catholic Church: The Eighth Commandment', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s pages on the commandment not to lie, which explain today’s Gospel: let your yes mean yes.'},
  'sources': [CCEN],
  'nameNote': 'Onuphrius comes from Egyptian, through the Greek “Onouphrios”: the one who is always good.'},
 'short': {
  'it': ('Sant’Onofrio, anacoreta', 'L’eremita del deserto', 'Oggi di’ sempre la verità, anche nelle piccole cose.', 'Signore, che la mia parola sia semplice e vera. Amen.', 'Eremita in Egitto.', 'Sincerità'),
  'pt': ('Santo Onofre, anacoreta', 'O eremita do deserto', 'Hoje diz sempre a verdade, também no pequeno.', 'Senhor, que a minha palavra seja simples e verdadeira. Amém.', 'Eremita no Egito.', 'Sinceridade'),
  'fr': ('Saint Onuphre, anachorète', 'L’ermite du désert', 'Aujourd’hui, dis toujours la vérité, même dans les petites choses.', 'Seigneur, que ma parole soit simple et vraie. Amen.', 'Ermite en Égypte.', 'Sincérité'),
  'de': ('Heiliger Onuphrius, Einsiedler', 'Der Einsiedler der Wüste', 'Sag heute immer die Wahrheit, auch im Kleinen.', 'Herr, lass mein Wort einfach und wahr sein. Amen.', 'Einsiedler in Ägypten.', 'Aufrichtigkeit'),
  'la': ('Sanctus Onuphrius, anachoreta', 'Eremita deserti', 'Hodie semper verum dic.', 'Domine, sit verbum meum simplex et verum. Amen.', 'Eremita in Aegypto.', 'Sinceritas')},
 'bookShort': ('Catechismus: octavum praeceptum', 'Catechismus Catholicae Ecclesiae'),
 'names': {'la': 'Onuphrius', 'es': 'Onofre', 'it': 'Onofrio', 'pt': 'Onofre', 'fr': 'Onuphre', 'en': 'Onuphrius', 'de': 'Onuphrius', 'pl': 'Onufry', 'tl': 'Onofre', 'sw': 'Onofri'},
 'feast': k('12 de junio', 'June 12', '12 giugno', '12 de junho', '12 juin', '12. Juni', 'Pridie Idus Iunias'),
 'places': [
  {'lat': 27.7800, 'lon': 30.8000, 'year': '400', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Desierto de Egipto, cerca de Hermópolis', 'Donde vivió como ermitaño.'), ('en', 'Desert of Egypt, near Hermopolis', 'Where he lived as a hermit.'), ('it', 'Deserto d’Egitto', 'Eremita.'), ('pt', 'Deserto do Egito', 'Eremita.'), ('fr', 'Désert d’Égypte', 'Ermite.'), ('de', 'Wüste Ägyptens', 'Einsiedler.'), ('la', 'Desertum Aegypti', 'Eremita.')]}},
  {'lat': 9.7372, 'lon': -75.5264, 'year': '1774', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'San Onofre, Sucre, Colombia', 'Municipio que lleva su nombre.'), ('en', 'San Onofre, Sucre, Colombia', 'A municipality that bears his name.'), ('it', 'San Onofre, Colombia', 'Porta il suo nome.'), ('pt', 'San Onofre, Colômbia', 'Leva o seu nome.'), ('fr', 'San Onofre, Colombie', 'Porte son nom.'), ('de', 'San Onofre, Kolumbien', 'Trägt seinen Namen.'), ('la', 'San Onofre', 'Nomen eius.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Onofre', 'lead': '«Bless the Lord, O my soul», de Ippolitov-Ivanov, «bendice, alma mía, al Señor», con el salmo de hoy; «Sicut cervus», de Palestrina, «como busca la cierva corrientes de agua», la sed de Dios del que vive en el desierto, y el «Miserere» de Allegri, el salmo de la penitencia.'},
                'en': {'title': 'Music for Saint Onuphrius', 'lead': 'Ippolitov-Ivanov’s “Bless the Lord, O my soul,” with today’s psalm; Palestrina’s “Sicut cervus,” “as the deer longs for running streams,” the thirst for God of one who lives in the desert; and Allegri’s “Miserere,” the psalm of repentance.'}},
 'hymns': [
  {'title': 'Bless the Lord, O my soul · Ippolitov-Ivanov', 'lang': 'en', 'sub': k('Salmo 102', 'Psalm 103', 'Salmo 102', 'Salmo 102', 'Psaume 102', 'Psalm 103', 'Psalmus CII'),
   'note': k('«Bendice, alma mía, al Señor»: el salmo de la misa de hoy.', '“Bless the Lord, O my soul”: the psalm of today’s Mass.', '', '', '', '', ''),
   'listen': [listen('Coro de la Basílica del Santuario Nacional', 'choir', 'https://www.youtube.com/watch?v=94lqclKKaCc')]},
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Como busca la cierva corrientes de agua, así mi alma te busca a ti, Dios mío».', '“As the deer longs for running streams, so my soul longs for you, O God.”', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=P7j1JEXWP3g')]},
  {'title': 'Miserere · Allegri', 'lang': 'la', 'sub': k('Salmo 50', 'Psalm 51', 'Salmo 50', 'Salmo 50', 'Psaume 50', 'Psalm 51', 'Psalmus L'),
   'note': k('«Misericordia, Dios mío, por tu bondad»: la oración de penitencia de los ermitaños.', '“Have mercy on me, O God, in your goodness”: the prayer of repentance of the hermits.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=Hm2x22I_CPE')]}],
 'playlistLabel': k('San Onofre: escucha las tres piezas seguidas', 'Saint Onuphrius: play all three pieces', 'Sant’Onofrio: ascolta tutti i brani', 'Santo Onofre: ouve todas as peças', 'Saint Onuphre : écoute les trois pièces', 'Hl. Onuphrius: alle Stücke anhören', 'S. Onuphrius: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: El octavo mandamiento', 'paras': [
   'Los números 2464 a 2513 del Catecismo explican el octavo mandamiento: no darás falso testimonio ni mentirás.',
   'Empiezan por Dios, que es la fuente de toda verdad. En Jesucristo la verdad de Dios se manifestó en plenitud, y él mismo dijo: yo soy la verdad.',
   'El número 2468 explica que la verdad en la acción y en la palabra se llama veracidad, sinceridad o franqueza. Es la virtud de mostrarse verdadero en lo que uno hace y dice.',
   'Después hablan del testimonio de la verdad, que llega hasta el martirio, y de las faltas contra ella: el falso testimonio, la calumnia, la maledicencia, la mentira y la adulación.',
   'Recuerdan que quien ha faltado contra la verdad debe reparar el daño, y que el derecho a conocer la verdad no es absoluto: hay secretos, como el de la confesión, que se deben guardar.',
   'Terminan con el uso de los medios de comunicación, y con la verdad, la belleza y el arte sagrado, que ayudan a acercarse a Dios.',
   'El texto está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'Catechism of the Catholic Church: The Eighth Commandment', 'paras': [
   'Paragraphs 2464 to 2513 of the Catechism explain the eighth commandment: you shall not bear false witness against your neighbor.',
   'They begin with God, the source of all truth. In Jesus Christ the whole of God’s truth has been made manifest, and he himself said: I am the truth.',
   'Paragraph 2468 explains that truth in action and speech is called truthfulness, sincerity or candor. It is the virtue of showing oneself true in what one does and says.',
   'Then they speak of bearing witness to the truth, even to martyrdom, and of the offenses against it: false witness, calumny, detraction, lying and flattery.',
   'They recall that whoever has offended against the truth must make reparation, and that the right to know the truth is not absolute: there are secrets, like that of confession, which must be kept.',
   'They end with the use of the media, and with truth, beauty and sacred art, which help us draw near to God.',
   'The text is free on the Vatican website and takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
