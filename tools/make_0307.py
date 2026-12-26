import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 7 de marzo de 2027: IV domingo de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-07'}
VN = {'label': 'Vatican News · Santos del 7 de marzo: Santas Perpetua y Felicidad, mártires', 'url': 'https://www.vaticannews.va/es/santos/03/07.html'}
PP = {'label': 'La pasión de las santas Perpetua y Felicidad (New Advent, traducción inglesa)', 'url': 'https://www.newadvent.org/fathers/0324.htm'}
PPEN = {'label': 'The Passion of the Holy Martyrs Perpetua and Felicity (New Advent)', 'url': PP['url']}

AM = ('Señor Jesús, / hoy es el domingo Laetare, / el domingo de la alegría, / a mitad del camino hacia la Pascua. / La Iglesia canta: / alégrate, Jerusalén. // '
      'En el evangelio le dices a Nicodemo: / tanto amó Dios al mundo, / que entregó a su Hijo único, / para que todo el que cree en él / tenga vida eterna. / Dios no te envió para condenar al mundo, / sino para salvarlo. // '
      'San Pablo nos recuerda / que Dios es rico en misericordia, / y que hemos sido salvados por gracia. // '
      'Hoy recordamos también / a Santa Perpetua y a Santa Felicidad, / dos jóvenes madres de Cartago / que dieron la vida por ti. // '
      'Señor, / que hoy vivamos alegres / porque nos amas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy recuerda al pueblo desterrado, / junto a los ríos de Babilonia, / que lloraba al acordarse de Sión. / Pero Dios no olvidó a su pueblo, / y lo hizo volver a casa. // '
      'Esta noche, / antes de dormir, / mira hacia la cruz, / como el pueblo miraba la serpiente en el desierto, / y dile a Jesús con confianza: / creo que me amas, / y quiero amarte también. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today is Laetare Sunday, the Sunday of joy, halfway along the road to Easter. The Church sings: rejoice, Jerusalem. In the Gospel you tell Nicodemus: God so loved the world that he gave his only Son, so that everyone who believes in him may have eternal life. God did not send you to condemn the world, but to save it. '
         'Saint Paul reminds us that God is rich in mercy, and that we have been saved by grace. Today we also remember Saints Perpetua and Felicity, two young mothers of Carthage who gave their lives for you. Lord, may we live joyfully today because you love us. Amen.')

D = {'date': '2027-03-07', 'slug': 'iv-domingo-de-cuaresma', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'IV Domingo de Cuaresma', 'title': 'Tanto amó Dios al mundo', 'am': AM, 'pm': PM,
  'liturgy': 'IV Domingo de Cuaresma «Laetare» · Martirologio: Santas Perpetua y Felicidad, mártires · 2 Cr 36,14-16.19-23; Sal 137; Ef 2,4-10; Jn 3,14-21',
  'virtue': 'La alegría de sabernos amados',
  'gesture': 'Hoy dale una alegría pequeña a alguien de tu casa.',
  'life': ['El cuarto domingo de Cuaresma se llama «Laetare», por la primera palabra de su canto de entrada: «Alégrate, Jerusalén». A mitad del camino hacia la Pascua, la Iglesia hace una pausa de alegría, y el sacerdote puede vestir de color rosa.',
           'La primera lectura cuenta cómo el pueblo de Israel se apartó de Dios, cómo Jerusalén fue destruida y el pueblo llevado a Babilonia, y cómo Ciro, rey de Persia, permitió volver y reconstruir el templo. El salmo 137 es el canto de los desterrados junto a los ríos de Babilonia.',
           'En el evangelio Jesús habla de noche con Nicodemo. Le recuerda la serpiente de bronce que Moisés levantó en el desierto, y le dice: así tiene que ser levantado el Hijo del hombre. Y añade una de las frases más conocidas de la Biblia: tanto amó Dios al mundo, que entregó a su Hijo único.',
           'Este domingo cae el día de Santa Perpetua y Santa Felicidad. Perpetua era una joven noble de Cartago, de unos veintidós años, con un hijo pequeño; Felicidad, una esclava que dio a luz en la cárcel. En el año 203, bajo el emperador Septimio Severo, entregaron la vida por Cristo en el anfiteatro de la ciudad.'],
  'facts': ['«Laetare» significa «alégrate» en latín.', 'Juan 3,16 es uno de los versículos más citados de la Biblia.', 'Perpetua escribió en la cárcel un diario de su prisión.'],
  'book': {'title': 'La pasión de Perpetua y Felicidad', 'author': 'Santa Perpetua y otros autores, hacia 203', 'quote': 'No puedo llamarme con otro nombre que el que soy: cristiana.', 'cite': 'Pasión de Perpetua y Felicidad, 3 (en paráfrasis)', 'note': 'El relato de las mártires de Cartago, con el diario que la propia Perpetua escribió en la cárcel.'},
  'sources': [EV, VN, PP],
  'nameNote': '«Laetare» es una palabra latina que significa «alégrate». Es la primera palabra del canto de entrada de este domingo.'},
 'en': {'name': 'Fourth Sunday of Lent', 'title': 'God so loved the world', 'prayer': PR_EN,
  'liturgy': 'Fourth Sunday of Lent “Laetare” · Roman Martyrology: Saints Perpetua and Felicity, martyrs · 2 Chr 36:14-16, 19-23; Ps 137; Eph 2:4-10; Jn 3:14-21',
  'virtue': 'The joy of knowing we are loved',
  'gesture': 'Today give a small joy to someone at home.',
  'life': ['The Fourth Sunday of Lent is called “Laetare,” from the first word of its entrance chant: “Rejoice, Jerusalem.” Halfway along the road to Easter, the Church pauses for joy, and the priest may wear rose.',
           'The first reading tells how the people of Israel turned away from God, how Jerusalem was destroyed and the people taken to Babylon, and how Cyrus, king of Persia, let them return and rebuild the temple. Psalm 137 is the song of the exiles by the rivers of Babylon.',
           'In the Gospel Jesus speaks at night with Nicodemus. He recalls the bronze serpent that Moses lifted up in the desert, and says: so must the Son of Man be lifted up. And he adds one of the best-known sentences in the Bible: God so loved the world that he gave his only Son.',
           'This Sunday falls on the day of Saints Perpetua and Felicity. Perpetua was a young noblewoman of Carthage, about twenty-two, with a small son; Felicity, a slave who gave birth in prison. In the year 203, under Emperor Septimius Severus, they gave their lives for Christ in the city’s amphitheater.'],
  'facts': ['“Laetare” means “rejoice” in Latin.', 'John 3:16 is one of the most quoted verses in the Bible.', 'Perpetua kept a diary of her imprisonment.'],
  'book': {'title': 'The Passion of Perpetua and Felicity', 'author': 'Saint Perpetua and other writers, about 203', 'quote': '', 'cite': '', 'note': 'The account of the martyrs of Carthage, with the diary Perpetua herself wrote in prison.'},
  'sources': [PPEN],
  'nameNote': '“Laetare” is a Latin word meaning “rejoice.” It is the first word of this Sunday’s entrance chant.'},
 'namesTitle': {'es': 'Qué significa «Laetare»', 'la': 'Quid significet «Laetare»', 'en': 'What “Laetare” means', 'it': 'Che cosa significa «Laetare»', 'pt': 'O que significa «Laetare»', 'fr': 'Ce que signifie « Laetare »', 'de': 'Was „Laetare“ bedeutet', 'pl': 'Co znaczy „Laetare”', 'tl': 'Ano ang kahulugan ng «Laetare»', 'sw': 'Maana ya «Laetare»'},
 'short': {
  'it': ('IV Domenica di Quaresima', 'Dio ha tanto amato il mondo', 'Oggi dona una piccola gioia a qualcuno di casa.', 'Signore, fa’ che viviamo nella gioia del tuo amore. Amen.', 'La domenica Laetare, della gioia.', 'La gioia di sentirsi amati'),
  'pt': ('IV Domingo da Quaresma', 'Deus amou tanto o mundo', 'Hoje dá uma pequena alegria a alguém de casa.', 'Senhor, que vivamos na alegria do teu amor. Amém.', 'O domingo Laetare, da alegria.', 'A alegria de nos sabermos amados'),
  'fr': ('IVe dimanche de Carême', 'Dieu a tant aimé le monde', 'Aujourd’hui, offre une petite joie à quelqu’un de la maison.', 'Seigneur, fais-nous vivre dans la joie de ton amour. Amen.', 'Le dimanche Laetare, de la joie.', 'La joie de se savoir aimés'),
  'de': ('Vierter Fastensonntag', 'So sehr hat Gott die Welt geliebt', 'Mach heute jemandem zu Hause eine kleine Freude.', 'Herr, lass uns in der Freude deiner Liebe leben. Amen.', 'Der Sonntag Laetare, der Freude.', 'Die Freude, geliebt zu sein'),
  'la': ('Dominica IV in Quadragesima', 'Sic Deus dilexit mundum', 'Hodie parvum gaudium domestico da.', 'Domine, da nobis in gaudio amoris tui vivere. Amen.', 'Dominica Laetare.', 'Gaudium amoris')},
 'bookShort': ('Passio Perpetuae et Felicitatis', 'Perpetua'),
 'names': {'la': 'Laetare', 'es': 'Alégrate', 'it': 'Rallegrati', 'pt': 'Alegra-te', 'fr': 'Réjouis-toi', 'en': 'Rejoice', 'de': 'Freue dich', 'pl': 'Raduj się', 'tl': 'Magalak ka', 'sw': 'Furahi'},
 'feast': k('IV Domingo de Cuaresma, 7 de marzo de 2027', 'Fourth Sunday of Lent, March 7, 2027', 'IV Domenica di Quaresima, 7 marzo 2027', 'IV Domingo da Quaresma, 7 de março de 2027', 'IVe dimanche de Carême, 7 mars 2027', 'Vierter Fastensonntag, 7. März 2027', 'Dominica IV in Quadragesima'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Jesús habla de noche con Nicodemo.'), ('en', 'Jerusalem', 'Jesus speaks at night with Nicodemus.'), ('it', 'Gerusalemme', 'Gesù e Nicodemo.'), ('pt', 'Jerusalém', 'Jesus e Nicodemos.'), ('fr', 'Jérusalem', 'Jésus et Nicodème.'), ('de', 'Jerusalem', 'Jesus und Nikodemus.'), ('la', 'Hierosolyma', 'Iesus et Nicodemus.')]}},
  {'lat': 36.8528, 'lon': 10.3233, 'year': '203', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cartago', 'Santas Perpetua y Felicidad.'), ('en', 'Carthage', 'Saints Perpetua and Felicity.'), ('it', 'Cartagine', 'Sante Perpetua e Felicita.'), ('pt', 'Cartago', 'Santas Perpétua e Felicidade.'), ('fr', 'Carthage', 'Saintes Perpétue et Félicité.'), ('de', 'Karthago', 'Perpetua und Felicitas.'), ('la', 'Carthago', 'Perpetua et Felicitas.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del domingo Laetare', 'lead': 'El canto de entrada que da nombre a este domingo, «Laetare Jerusalem», el salmo 137 del día, «Junto a los ríos de Babilonia», en la polifonía de Palestrina, y el evangelio, «Tanto amó Dios al mundo», en la música de John Stainer.'},
                'en': {'title': 'Music for Laetare Sunday', 'lead': 'The entrance chant that gives this Sunday its name, “Laetare Jerusalem,” the day’s Psalm 137, “By the rivers of Babylon,” in Palestrina’s polyphony, and the Gospel, “God so loved the world,” set by John Stainer.'}},
 'hymns': [
  {'title': 'Laetare Jerusalem', 'lang': 'la', 'sub': k('Introito gregoriano del IV domingo de Cuaresma', 'Gregorian introit, Fourth Sunday of Lent', 'Introito gregoriano', 'Intróito gregoriano', 'Introït grégorien', 'Gregorianischer Introitus', 'Introitus'),
   'note': k('«Alégrate, Jerusalén»: el canto de entrada que da nombre al domingo de la alegría.', '“Rejoice, Jerusalem”: the entrance chant that names the Sunday of joy.', '', '', '', '', ''),
   'listen': [listen('Cathedral Choir of St Gregory the Great, Singapore', 'chant', 'https://www.youtube.com/watch?v=RED0jpKYrww')]},
  {'title': 'Super flumina Babylonis · Palestrina', 'lang': 'la', 'sub': k('Motete sobre el salmo 137', 'Motet on Psalm 137', 'Mottetto sul Salmo 137', 'Motete sobre o Salmo 137', 'Motet sur le psaume 137', 'Motette über Psalm 137', 'Motectum'),
   'note': k('«Junto a los ríos de Babilonia nos sentábamos a llorar»: el salmo responsorial de hoy en la música de Palestrina.', '“By the rivers of Babylon we sat and wept”: today’s responsorial psalm set by Palestrina.', '', '', '', '', ''),
   'listen': [listen('UNT A Cappella Choir', 'polyphony', 'https://www.youtube.com/watch?v=_19wqEm8zs8')]},
  {'title': 'God so loved the world · Stainer', 'lang': 'en', 'sub': k('De la cantata The Crucifixion, sobre Juan 3,16', 'From the cantata The Crucifixion, on John 3:16', 'Dalla cantata The Crucifixion', 'Da cantata The Crucifixion', 'De la cantate The Crucifixion', 'Aus der Kantate The Crucifixion', 'Ex cantata'),
   'note': k('«Tanto amó Dios al mundo»: el evangelio de hoy en la música de John Stainer.', '“God so loved the world”: today’s Gospel set by John Stainer.', '', '', '', '', ''),
   'listen': [listen('Choir of the Basilica of the National Shrine', 'choir', 'https://www.youtube.com/watch?v=0RkDG11kOU8')]}],
 'playlistLabel': k('IV domingo de Cuaresma: escucha las tres piezas seguidas', 'Fourth Sunday of Lent: play all three pieces', 'IV Domenica di Quaresima: ascolta tutti i brani', 'IV Domingo da Quaresma: ouve todas as peças', 'IVe dimanche de Carême : écoute les trois pièces', 'Vierter Fastensonntag: alle Stücke anhören', 'Dominica IV in Quadragesima: omnia audi'),
 'bookDeep': {'links': [PP | {'lang': 'en'}],
  'es': {'title': 'La pasión de las santas Perpetua y Felicidad', 'paras': [
   'La pasión de Perpetua y Felicidad es uno de los textos cristianos más antiguos que conservamos. Cuenta la prisión y el martirio de un grupo de catecúmenos de Cartago, en el norte de África, a comienzos del siglo III.',
   'El grupo lo formaban Perpetua, una joven noble de unos veintidós años, casada y con un hijo de pecho; Felicidad, una esclava embarazada; Revocato, Saturnino, Secúndulo y su catequista, Sáturo.',
   'Lo más sorprendente es que buena parte del texto la escribió la propia Perpetua, en la cárcel. Cuenta en primera persona la oscuridad de la prisión, la preocupación por su hijo y las súplicas de su padre, que le pedía que renunciara a la fe.',
   'Perpetua narra también sus sueños. En uno ve una escalera estrecha de oro que sube al cielo, con un dragón al pie. Ella pisa la cabeza del dragón, sube y llega a un jardín donde un pastor de cabellos blancos la recibe.',
   'Sáturo escribe después su propia visión, y un autor posterior completa el relato: Felicidad da a luz a una niña pocos días antes de los juegos, y una hermana de la comunidad la cría como hija.',
   'Este domingo Laetare cae en su día, y su relato ayuda a entender la alegría cristiana: no la que niega el dolor, sino la que nace de saberse amado por Dios.',
   'La traducción inglesa está gratis en New Advent, y hay ediciones en español en muchas bibliotecas. El diario de Perpetua se lee en media hora.']},
  'en': {'title': 'The Passion of Saints Perpetua and Felicity', 'paras': [
   'The Passion of Perpetua and Felicity is one of the oldest Christian texts we have. It tells of the imprisonment and martyrdom of a group of catechumens of Carthage, in North Africa, at the beginning of the third century.',
   'The group was made up of Perpetua, a young noblewoman of about twenty-two, married and with a nursing son; Felicity, a pregnant slave; Revocatus, Saturninus, Secundulus and their catechist, Saturus.',
   'Most striking is that much of the text was written by Perpetua herself, in prison. She tells in the first person of the darkness of the prison, her worry for her son and the pleas of her father, who begged her to give up the faith.',
   'Perpetua also recounts her dreams. In one she sees a narrow golden ladder rising to heaven, with a dragon at its foot. She treads on the dragon’s head, climbs and reaches a garden where a white-haired shepherd welcomes her.',
   'Saturus then writes his own vision, and a later writer completes the account: Felicity gives birth to a daughter a few days before the games, and a sister of the community raises her as her own.',
   'This Laetare Sunday falls on their day, and their story helps us understand Christian joy: not the joy that denies pain, but the joy that comes from knowing we are loved by God.',
   'The English translation is free on New Advent. Perpetua’s diary can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
