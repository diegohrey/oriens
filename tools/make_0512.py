import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 12 de mayo de 2027: miércoles de la VII semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-12'}
VN = {'label': 'Vatican News · Santos del 12 de mayo: Santos Nereo y Aquiles, y San Pancracio, mártires', 'url': 'https://www.vaticannews.va/es/santos/05/12.html'}
FR = {'label': 'Francisco · Audiencia general del 15 de abril de 2020: bienaventurados los que trabajan por la paz (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/audiences/2020/documents/papa-francesco_20200415_udienza-generale.html'}
FREN = {'label': 'Pope Francis · General Audience, April 15, 2020: blessed are the peacemakers (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/audiences/2020/documents/papa-francesco_20200415_udienza-generale.html'}

AM = ('Señor Jesús, / hoy rezaste al Padre por nosotros: / Padre santo, / guárdalos en tu nombre, / para que sean uno, como nosotros. / No te pido que los retires del mundo, / sino que los guardes del mal. / Ellos no son del mundo, / como tampoco yo soy del mundo. / Santifícalos en la verdad: / tu palabra es verdad. // '
      'Y Pablo, al despedirse de Éfeso, / recordó tus palabras: / hay más dicha en dar que en recibir. / Después se puso de rodillas / y rezó con todos ellos, / y todos lloraban y lo abrazaban. // '
      'Señor, / guárdame hoy del mal, / santifícame en tu verdad, / y enséñame la alegría de dar. / Haz de mí un constructor de paz / allí donde haya pelea. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / reyes de la tierra, cantad a Dios. // '
      'Hoy recordamos a los santos Nereo y Aquiles, / dos soldados de Roma / que, al conocer a Cristo, / dejaron las armas y dieron testimonio de él. / Y también a San Pancracio, / un muchacho que no quiso renegar de Jesús. // '
      'Esta noche, / antes de dormir, / pide a Dios la paz para tu casa / y para el mundo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you prayed to the Father for us: Holy Father, keep them in your name, so that they may be one just as we are. I do not ask that you take them out of the world but that you keep them from the evil one. They do not belong to the world any more than I belong to the world. Consecrate them in the truth; your word is truth. And Paul, as he took leave of Ephesus, recalled your words: it is more blessed to give than to receive. '
         'Then he knelt down and prayed with them all, and they were all weeping and embracing him. Lord, keep me from evil today, consecrate me in your truth, and teach me the joy of giving. Make me a builder of peace wherever there is strife. Amen.')

D = {'date': '2027-05-12', 'slug': 'santos-nereo-y-aquiles', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santos Nereo y Aquiles, mártires', 'title': 'Los soldados que dejaron las armas', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la VII semana de Pascua · Hch 20,28-38; Sal 67; Jn 17,11-19',
  'virtue': 'Mansedumbre',
  'gesture': 'Hoy da el primer paso para hacer las paces.',
  'life': ['Nereo y Aquiles fueron dos mártires de Roma. El papa San Dámaso, en el siglo IV, escribió para su sepulcro unos versos que cuentan su historia: eran soldados, y al convertirse a Cristo dejaron las armas.',
           'Según esos versos, tiraron sus escudos y sus lanzas y se alegraron de llevar el triunfo de Cristo. Dieron la vida por su fe, probablemente en la persecución de Diocleciano.',
           'Fueron sepultados en el cementerio de Domitila, en la Vía Ardeatina, donde después se construyó una basílica en su honor. También se les venera en una iglesia de Roma cerca de las termas de Caracalla.',
           'El mismo día la Iglesia recuerda a San Pancracio, un muchacho de Roma que se hizo cristiano y no quiso renegar de Cristo en el año 304. Es patrono de los jóvenes de la Acción Católica.'],
  'facts': ['El papa San Dámaso escribió versos para su sepulcro.', 'Eran soldados que dejaron las armas al convertirse.', 'Fueron sepultados en el cementerio de Domitila, en la Vía Ardeatina.'],
  'book': {'title': 'Bienaventurados los que trabajan por la paz', 'author': 'Francisco, 2020', 'quote': 'El amor, por su naturaleza, es creativo.', 'cite': 'Audiencia general del 15 de abril de 2020', 'note': 'Una de las catequesis del papa Francisco sobre las bienaventuranzas, dedicada a los que construyen la paz.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Nereo viene del griego «Nereus», un nombre del mar. Aquiles viene del griego «Achilleús».'},
 'en': {'name': 'Saints Nereus and Achilleus, Martyrs', 'title': 'The soldiers who laid down their arms', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Seventh Week of Easter · Acts 20:28-38; Ps 68; Jn 17:11-19',
  'virtue': 'Meekness',
  'gesture': 'Today take the first step to make peace.',
  'life': ['Nereus and Achilleus were two martyrs of Rome. Pope Saint Damasus, in the fourth century, wrote verses for their tomb that tell their story: they were soldiers, and when they turned to Christ they laid down their arms.',
           'According to those verses, they threw away their shields and spears and rejoiced to bear the triumph of Christ. They gave their lives for their faith, probably in the persecution of Diocletian.',
           'They were buried in the cemetery of Domitilla on the Via Ardeatina, where a basilica was later built in their honor. They are also venerated in a Roman church near the Baths of Caracalla.',
           'On the same day the Church remembers Saint Pancras, a Roman boy who became a Christian and would not deny Christ in the year 304. He is patron of the young people of Catholic Action.'],
  'facts': ['Pope Saint Damasus wrote verses for their tomb.', 'They were soldiers who laid down their arms when they converted.', 'They were buried in the cemetery of Domitilla on the Via Ardeatina.'],
  'book': {'title': 'Blessed are the peacemakers', 'author': 'Pope Francis, 2020', 'quote': '', 'cite': '', 'note': 'One of Pope Francis’s catecheses on the Beatitudes, devoted to those who build peace.'},
  'sources': [FREN],
  'nameNote': 'Nereus comes from the Greek “Nereus,” a name of the sea. Achilleus comes from the Greek “Achilleus.”'},
 'short': {
  'it': ('Santi Nereo e Achilleo, martiri', 'I soldati che deposero le armi', 'Oggi fai il primo passo per fare pace.', 'Signore, fammi costruttore di pace. Amen.', 'Sepolti nelle catacombe di Domitilla.', 'Mitezza'),
  'pt': ('Santos Nereu e Aquiles, mártires', 'Os soldados que depuseram as armas', 'Hoje dá o primeiro passo para fazer as pazes.', 'Senhor, faz de mim construtor de paz. Amém.', 'Sepultados nas catacumbas de Domitila.', 'Mansidão'),
  'fr': ('Saints Nérée et Achille, martyrs', 'Les soldats qui déposèrent les armes', 'Aujourd’hui, fais le premier pas pour faire la paix.', 'Seigneur, fais de moi un artisan de paix. Amen.', 'Ensevelis aux catacombes de Domitille.', 'Douceur'),
  'de': ('Heilige Nereus und Achilleus, Märtyrer', 'Die Soldaten, die die Waffen niederlegten', 'Mach heute den ersten Schritt zur Versöhnung.', 'Herr, mach mich zum Werkzeug des Friedens. Amen.', 'Begraben in der Domitilla-Katakombe.', 'Sanftmut'),
  'la': ('Sancti Nereus et Achilleus, martyres', 'Milites qui arma deposuerunt', 'Hodie primum gradum ad pacem fac.', 'Domine, fac me pacis artificem. Amen.', 'In coemeterio Domitillae.', 'Mansuetudo')},
 'bookShort': ('Beati pacifici', 'Franciscus'),
 'names': {'la': 'Nereus', 'es': 'Nereo', 'it': 'Nereo', 'pt': 'Nereu', 'fr': 'Nérée', 'en': 'Nereus', 'de': 'Nereus', 'pl': 'Nereusz', 'tl': 'Nereo', 'sw': 'Nereo'},
 'feast': k('12 de mayo', 'May 12', '12 maggio', '12 de maio', '12 mai', '12. Mai', 'IV Idus Maias'),
 'places': [
  {'lat': 41.8590, 'lon': 12.5080, 'year': '304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, catacumbas de Domitila', 'Donde fueron sepultados.'), ('en', 'Rome, catacombs of Domitilla', 'Where they were buried.'), ('it', 'Roma, catacombe di Domitilla', 'Vi furono sepolti.'), ('pt', 'Roma, catacumbas de Domitila', 'Ali sepultados.'), ('fr', 'Rome, catacombes de Domitille', 'Ils y furent ensevelis.'), ('de', 'Rom, Domitilla-Katakombe', 'Hier begraben.'), ('la', 'Roma, coemeterium Domitillae', 'Hic sepulti.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los santos Nereo y Aquiles', 'lead': '«Da pacem, Domine», de Arvo Pärt, por dos soldados que dejaron las armas; el «Agnus Dei» gregoriano, que termina pidiendo «danos la paz», y «Iustus ut palma florebit», «el justo florecerá como la palmera», por los mártires.'},
                'en': {'title': 'Music for Saints Nereus and Achilleus', 'lead': 'Arvo Pärt’s “Da pacem, Domine,” for two soldiers who laid down their arms; the Gregorian “Agnus Dei,” which ends asking “grant us peace”; and “Iustus ut palma florebit,” “the just will flourish like the palm,” for the martyrs.'}},
 'hymns': [
  {'title': 'Da pacem Domine · Pärt', 'lang': 'la', 'sub': k('Antífona por la paz', 'Antiphon for peace', 'Antifona per la pace', 'Antífona pela paz', 'Antienne pour la paix', 'Antiphon um Frieden', 'Antiphona'),
   'note': k('«Danos la paz, Señor, en nuestros días»: por dos soldados que eligieron la paz de Cristo.', '“Grant peace, Lord, in our days”: for two soldiers who chose the peace of Christ.', '', '', '', '', ''),
   'listen': [listen('Coro de Cámara de la Filarmónica de Estonia, Paul Hillier', 'choir', 'https://www.youtube.com/watch?v=YOpa5Ec3i4s')]},
  {'title': 'Agnus Dei · Missa de Angelis', 'lang': 'la', 'sub': k('Canto gregoriano', 'Gregorian chant', 'Canto gregoriano', 'Canto gregoriano', 'Chant grégorien', 'Gregorianischer Gesang', 'Cantus'),
   'note': k('«Cordero de Dios, danos la paz»: la paz que viene de Cristo.', '“Lamb of God, grant us peace”: the peace that comes from Christ.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=Gv77Jtes9nY')]},
  {'title': 'Iustus ut palma florebit', 'lang': 'la', 'sub': k('Gradual gregoriano', 'Gregorian gradual', 'Graduale gregoriano', 'Gradual gregoriano', 'Graduel grégorien', 'Gregorianisches Graduale', 'Graduale'),
   'note': k('«El justo florecerá como la palmera»: la palma es el signo de los mártires.', '“The just will flourish like the palm”: the palm is the sign of the martyrs.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=tGhxrpDFpjM')]}],
 'playlistLabel': k('Nereo y Aquiles: escucha las tres piezas seguidas', 'Nereus and Achilleus: play all three pieces', 'Nereo e Achilleo: ascolta tutti i brani', 'Nereu e Aquiles: ouve todas as peças', 'Nérée et Achille : écoute les trois pièces', 'Nereus und Achilleus: alle Stücke anhören', 'Nereus et Achilleus: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Bienaventurados los que trabajan por la paz', 'paras': [
   'El 15 de abril de 2020, pocos días después de la Pascua, el papa Francisco dedicó su audiencia general a la séptima bienaventuranza: bienaventurados los que trabajan por la paz, porque ellos serán llamados hijos de Dios.',
   'Explica que es la bienaventuranza más activa: quienes construyen la paz toman la iniciativa, practican el arte de la paz, y por eso son llamados hijos de Dios.',
   'La paz de la Biblia, el shalom, es más que la calma interior. Es bienestar, justicia y verdad para todos, y una relación reconciliada con Dios y con los demás.',
   'El Papa distingue la paz de Cristo de la paz del mundo: hay paces que llegan después de una guerra o por intereses económicos y que esconden nuevos conflictos. La paz de Cristo, en cambio, reconcilia.',
   'Esa reconciliación pasa por la cruz: no hay reconciliación sin el don de la propia vida. Por eso quien trabaja por la paz se entrega, en todo tiempo y en toda circunstancia.',
   'El amor, por su naturaleza, es creativo, dice el Papa: busca caminos nuevos para la paz allí donde parece imposible.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Blessed are the peacemakers', 'paras': [
   'On April 15, 2020, a few days after Easter, Pope Francis devoted his general audience to the seventh Beatitude: blessed are the peacemakers, for they will be called children of God.',
   'He explains that it is the most active Beatitude: those who build peace take the initiative, practice the art of peace, and so are called children of God.',
   'The peace of the Bible, shalom, is more than inner calm. It is well-being, justice and truth for all, and a reconciled relationship with God and with others.',
   'The Pope distinguishes Christ’s peace from the world’s: there are kinds of peace that come after a war or out of economic interest and that hide new conflicts. Christ’s peace, instead, reconciles.',
   'That reconciliation passes through the cross: there is no reconciliation without the gift of one’s life. That is why whoever works for peace gives themselves, at all times and in every circumstance.',
   'Love, by its nature, is creative, the Pope says: it seeks new ways to peace where it seems impossible.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
