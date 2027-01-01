import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 7 de mayo de 2027: viernes de la VI semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-07'}
VN = {'label': 'Vatican News · Santos del 7 de mayo: Santa Rosa Venerini', 'url': 'https://www.vaticannews.va/es/santos/05/07.html'}
HO = {'label': 'Benedicto XVI · Homilía de la misa de canonización, 15 de octubre de 2006 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2006/documents/hf_ben-xvi_hom_20061015_canonizzazioni.html'}
HOEN = {'label': 'Benedict XVI · Homily at the canonization Mass, October 15, 2006 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/homilies/2006/documents/hf_ben-xvi_hom_20061015_canonizzazioni.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / vosotros estaréis tristes, / pero vuestra tristeza se convertirá en alegría. / La mujer, cuando va a dar a luz, siente tristeza, / pero cuando ha nacido el niño, / ya no se acuerda del apuro, / por la alegría de que al mundo le ha nacido un hombre. // '
      'También vosotros ahora sentís tristeza; / pero volveré a veros, / y se alegrará vuestro corazón, / y nadie os quitará vuestra alegría. // '
      'Y a Pablo le dijiste en Corinto: / no temas, / sigue hablando y no te calles, / que yo estoy contigo. // '
      'Señor, / dame hoy esa alegría que nadie me puede quitar, / y la valentía de hablar de ti / a los que me encuentre en el camino. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / Dios es el rey del mundo. // '
      'Hoy recordamos a Santa Rosa Venerini, / una joven de Viterbo, en Italia, / que abrió escuelas para las niñas / cuando casi nadie les enseñaba, / para que aprendieran a leer, a trabajar / y a conocer a Dios. // '
      'Esta noche, / antes de dormir, / reza por tus maestros y por los niños que no pueden estudiar. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: you will grieve, but your grief will become joy. When a woman is in labor, she is in anguish, but when she has given birth to a child, she no longer remembers the pain because of her joy that a child has been born into the world. So you also are now in anguish. But I will see you again, and your hearts will rejoice, and no one will take your joy away from you. '
         'And to Paul you said in Corinth: do not be afraid, go on speaking and do not be silent, for I am with you. Lord, give me today the joy no one can take from me, and the courage to speak of you to those I meet along the way. Amen.')

D = {'date': '2027-05-07', 'slug': 'santa-rosa-venerini', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Rosa Venerini', 'title': 'La maestra de las niñas', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la VI semana de Pascua · Hch 18,9-18; Sal 46; Jn 16,20-23',
  'virtue': 'Abandono en Dios',
  'gesture': 'Hoy agradece a un maestro o maestra lo que te enseñó.',
  'life': ['Rosa Venerini nació en Viterbo, en Italia, en 1656. Su padre era médico. De joven pensó en la vida religiosa y pasó un tiempo en un monasterio, pero comprendió que Dios le pedía otra cosa.',
           'En su tiempo, muchas niñas y jóvenes pobres no sabían leer ni conocían bien la fe. Rosa empezó a reunir a las mujeres de su barrio para rezar el rosario, y descubrió cuánto necesitaban aprender.',
           'En 1685 abrió en Viterbo una escuela pública y gratuita para niñas, una de las primeras de Italia. Allí se enseñaba a leer, a trabajar y la doctrina cristiana. La obra se extendió a muchas ciudades, y el papa Clemente XI visitó su escuela de Roma.',
           'Así nacieron las Maestras Pías Venerini. Rosa partió a la casa del Padre en Roma en 1728. Benedicto XVI la canonizó el 15 de octubre de 2006.'],
  'facts': ['Rosa Venerini nació en Viterbo en 1656.', 'En 1685 abrió una escuela pública y gratuita para niñas.', 'Benedicto XVI la canonizó en 2006.'],
  'book': {'title': 'Homilía de la misa de canonización, 2006', 'author': 'Benedicto XVI, 2006', 'quote': 'Quiero vivir cuanto él quiera, y quiero servirlo cuanto le agrade y nada más.', 'cite': 'Palabras de Santa Rosa Venerini, citadas en la homilía del 15 de octubre de 2006', 'note': 'La homilía en la que Benedicto XVI canonizó a Rosa Venerini junto con otros tres santos.'},
  'sources': [EV, VN, HO],
  'nameNote': 'Rosa viene del latín «rosa», la flor: en la tradición, símbolo de la caridad.'},
 'en': {'name': 'Saint Rose Venerini', 'title': 'The teacher of girls', 'prayer': PR_EN,
  'liturgy': 'Friday of the Sixth Week of Easter · Acts 18:9-18; Ps 47; Jn 16:20-23',
  'virtue': 'Surrender to God',
  'gesture': 'Today thank a teacher for what they taught you.',
  'life': ['Rose Venerini was born in Viterbo, Italy, in 1656. Her father was a doctor. As a young woman she thought of religious life and spent some time in a monastery, but she understood that God was asking something else of her.',
           'In her time many poor girls and young women could not read and did not know the faith well. Rose began gathering the women of her neighborhood to pray the rosary, and discovered how much they needed to learn.',
           'In 1685 she opened in Viterbo a free public school for girls, one of the first in Italy. There they learned to read, to work and the Christian doctrine. The work spread to many cities, and Pope Clement XI visited her school in Rome.',
           'So the Venerini Religious Teachers were born. Rose went home to the Father in Rome in 1728. Benedict XVI canonized her on October 15, 2006.'],
  'facts': ['Rose Venerini was born in Viterbo in 1656.', 'In 1685 she opened a free public school for girls.', 'Benedict XVI canonized her in 2006.'],
  'book': {'title': 'Homily at the canonization Mass, 2006', 'author': 'Benedict XVI, 2006', 'quote': '', 'cite': '', 'note': 'The homily in which Benedict XVI canonized Rose Venerini together with three other saints.'},
  'sources': [HOEN],
  'nameNote': 'Rose comes from the Latin “rosa,” the flower: in tradition, a symbol of charity.'},
 'short': {
  'it': ('Santa Rosa Venerini', 'La maestra delle fanciulle', 'Oggi ringrazia un maestro per ciò che ti ha insegnato.', 'Signore, dammi la gioia che nessuno può togliere. Amen.', 'Nel 1685 aprì una scuola per fanciulle.', 'Abbandono in Dio'),
  'pt': ('Santa Rosa Venerini', 'A mestra das meninas', 'Hoje agradece a um professor o que te ensinou.', 'Senhor, dá-me a alegria que ninguém tira. Amém.', 'Em 1685 abriu uma escola para meninas.', 'Abandono em Deus'),
  'fr': ('Sainte Rose Venerini', 'L’institutrice des jeunes filles', 'Aujourd’hui, remercie un enseignant pour ce qu’il t’a appris.', 'Seigneur, donne-moi la joie que nul ne peut ravir. Amen.', 'En 1685, elle ouvrit une école pour filles.', 'Abandon en Dieu'),
  'de': ('Heilige Rosa Venerini', 'Die Lehrerin der Mädchen', 'Danke heute einem Lehrer für das, was er dich gelehrt hat.', 'Herr, gib mir die Freude, die niemand nimmt. Amen.', '1685 eröffnete sie eine Mädchenschule.', 'Hingabe an Gott'),
  'la': ('Sancta Rosa Venerini', 'Magistra puellarum', 'Hodie magistro tuo gratias age.', 'Domine, da mihi gaudium quod nemo tollit. Amen.', 'Scholam puellarum aperuit.', 'Abandonatio in Deum')},
 'bookShort': ('Homilia canonizationis', 'Benedictus XVI'),
 'names': {'la': 'Rosa', 'es': 'Rosa', 'it': 'Rosa', 'pt': 'Rosa', 'fr': 'Rose', 'en': 'Rose', 'de': 'Rosa', 'pl': 'Róża', 'tl': 'Rosa', 'sw': 'Rosa'},
 'feast': k('7 de mayo', 'May 7', '7 maggio', '7 de maio', '7 mai', '7. Mai', 'Nonis Maiis'),
 'places': [
  {'lat': 42.4207, 'lon': 12.1077, 'year': '1685', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Viterbo', 'Su primera escuela para niñas.'), ('en', 'Viterbo', 'Her first school for girls.'), ('it', 'Viterbo', 'La prima scuola.'), ('pt', 'Viterbo', 'A primeira escola.'), ('fr', 'Viterbe', 'La première école.'), ('de', 'Viterbo', 'Die erste Schule.'), ('la', 'Viterbium', 'Prima schola.')]}},
  {'lat': 41.9028, 'lon': 12.4964, 'year': '1728', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Donde partió a la casa del Padre.'), ('en', 'Rome', 'Where she went home to the Father.'), ('it', 'Roma', 'Vi tornò al Padre.'), ('pt', 'Roma', 'Ali voltou ao Pai.'), ('fr', 'Rome', 'Elle y rejoignit le Père.'), ('de', 'Rom', 'Hier ging sie heim zum Vater.'), ('la', 'Roma', 'Ad Patrem migravit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Rosa Venerini', 'lead': '«Ubi caritas», de Duruflé, por una mujer que enseñó por amor; «O filii et filiae», el canto de los hijos y las hijas en la alegría de la Pascua, y «Surrexit Christus», de Taizé, porque nadie nos quitará esa alegría.'},
                'en': {'title': 'Music for Saint Rose Venerini', 'lead': 'Duruflé’s “Ubi caritas,” for a woman who taught out of love; “O filii et filiae,” the song of sons and daughters in the joy of Easter; and Taizé’s “Surrexit Christus,” because no one will take that joy from us.'}},
 'hymns': [
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: la escuela de Rosa nació de la caridad.', '“Where charity and love are, God is there”: Rose’s school was born of charity.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]},
  {'title': 'O filii et filiae', 'lang': 'la', 'sub': k('Canto de Pascua', 'Easter chant', 'Canto pasquale', 'Canto pascal', 'Chant pascal', 'Osterlied', 'Cantus paschalis'),
   'note': k('«Hijos e hijas, aleluya»: la alegría de la Pascua, que nadie nos quita.', '“Sons and daughters, alleluia”: the joy of Easter no one takes from us.', '', '', '', '', ''),
   'listen': [listen('Neumes and Tunes', 'chant', 'https://www.youtube.com/watch?v=GMUDkNHZRvY')]},
  {'title': 'Surrexit Christus · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Cantus'),
   'note': k('«Cristo ha resucitado, cantad al Señor»: la tristeza se convierte en alegría.', '“Christ is risen, sing to the Lord”: grief turns into joy.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=ZywXuMyYnkw')]}],
 'playlistLabel': k('Santa Rosa Venerini: escucha las tres piezas seguidas', 'Saint Rose Venerini: play all three pieces', 'Santa Rosa Venerini: ascolta tutti i brani', 'Santa Rosa Venerini: ouve todas as peças', 'Sainte Rose Venerini : écoute les trois pièces', 'Hl. Rosa Venerini: alle Stücke anhören', 'S. Rosa Venerini: omnia audi'),
 'bookDeep': {'links': [HO | {'lang': 'es'}, HOEN | {'lang': 'en'}],
  'es': {'title': 'Homilía de la misa de canonización, 2006', 'paras': [
   'El 15 de octubre de 2006, en la plaza de San Pedro, Benedicto XVI canonizó a cuatro santos: Rafael Guízar y Valencia, Felipe Smaldone, Rosa Venerini y Teodora Guérin.',
   'La homilía comenta el Evangelio del joven rico. El Papa explica que la santidad es responder con alegría y generosidad a la llamada de Cristo, dejándolo todo para seguirlo.',
   'Las riquezas no son malas en sí mismas, dice, pero pueden cerrar el corazón a Dios si no se usan para ayudar a los pobres.',
   'La vida eterna es un don de la gracia y de la fe en Cristo; los mandamientos siguen siendo necesarios, pero son el camino, no la meta.',
   'De Rosa Venerini dice que fue una discípula fiel de Cristo, dispuesta a abandonarlo todo para cumplir la voluntad de Dios. Solía repetir: quiero vivir cuanto él quiera, y quiero servirlo cuanto le agrade y nada más.',
   'De ese abandono en Dios, explica el Papa, nacía su valentía para educar y promover a las mujeres de su tiempo.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Homily at the canonization Mass, 2006', 'paras': [
   'On October 15, 2006, in Saint Peter’s Square, Benedict XVI canonized four saints: Rafael Guízar y Valencia, Filippo Smaldone, Rose Venerini and Théodore Guérin.',
   'The homily comments on the Gospel of the rich young man. The Pope explains that holiness is answering Christ’s call with joy and generosity, leaving everything to follow him.',
   'Riches are not bad in themselves, he says, but they can close the heart to God if they are not used to help the poor.',
   'Eternal life is a gift of grace and of faith in Christ; the commandments remain necessary, but they are the way, not the goal.',
   'Of Rose Venerini he says she was a faithful disciple of Christ, ready to leave everything to do God’s will. She used to say: I want to live as long as he wants, and serve him as much as pleases him, and nothing more.',
   'From that surrender to God, the Pope explains, came her courage in educating and raising up the women of her time.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
