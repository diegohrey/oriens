import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 27 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-27'}
VN = {'label': 'Vatican News · Santa Ángela Merici, virgen, fundadora de las Ursulinas', 'url': 'https://www.vaticannews.va/es/santos/01/27/s--angela-merici--virgen--fundadora-de-las-ursulinas.html'}
CE = {'label': 'Catholic Encyclopedia · St. Angela Merici (New Advent)', 'url': 'https://www.newadvent.org/cathen/01481a.htm'}
WR = {'label': 'Unión Romana de las Ursulinas · Escritos de Santa Ángela: Regla, Recuerdos y Testamento (en inglés y en italiano)', 'url': 'https://ursulines-roman-union.org/en/writings-angela-merici'}
WREN = {'label': 'Roman Union of Ursulines · The Writings of St. Angela Merici: Rule, Counsels and Testament', 'url': WR['url']}

AM = ('Santa Ángela de Mérici, / quedaste huérfana muy joven / y encontraste en Dios a tu Padre. // '
      'Abriste tu casa a las niñas de tu pueblo / para enseñarles la fe. // '
      'En un viaje a Tierra Santa perdiste la vista, / y no te quejaste: / dijiste que esa ceguera era para el bien de tu alma. // '
      'En Brescia reuniste a doce jóvenes / bajo la protección de Santa Úrsula, / para vivir consagradas a Cristo / en medio del mundo. // '
      'A las que guiaban a otras les pedías / que llevaran a cada una en el corazón, / una por una, / y que corrigieran con dulzura. // '
      'Señor, / bendice hoy a los maestros y a las maestras, / a los catequistas / y a los padres que enseñan a sus hijos. // '
      'Que siembren tu Palabra con paciencia, / como el sembrador del Evangelio. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Santa Ángela decía / que se logra más con la dulzura / que con la aspereza. // '
      'Esta noche piensa en alguien / a quien hoy le hablaste con dureza. / Pídele perdón a Dios, / y mañana trátalo con cariño. // '
      'Piensa también en quien te enseñó algo bueno, / un maestro, / una catequista, / y da gracias a Dios por esa persona. // '
      'Santa Ángela, / ruega por las familias / y por las escuelas. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Angela Merici, you were orphaned very young and found in God your Father. You opened your home to the girls of your town to teach them the faith. On a journey to the Holy Land you lost your sight, and you did not complain: you said that blindness was for the good of your soul. '
         'In Brescia you gathered twelve young women under the protection of Saint Ursula, to live consecrated to Christ in the midst of the world. You asked those who guided others to carry each one in their heart, one by one, and to correct with gentleness. '
         'Lord, bless teachers today, catechists and parents who teach their children. May they sow your Word with patience, like the sower in the Gospel. Amen.')

D = {'date': '2027-01-27', 'slug': 'santa-angela-de-merici', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Ángela de Mérici', 'title': 'Virgen, fundadora de las Ursulinas', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la III semana del tiempo ordinario · memoria libre de Santa Ángela de Mérici · Heb 10,11-18; Sal 110; Mc 4,1-20',
  'virtue': 'La dulzura que educa',
  'gesture': 'Hoy corrige o aconseja a alguien con dulzura, sin levantar la voz.',
  'life': ['Ángela nació el 21 de marzo de 1474 en Desenzano, a orillas del lago de Garda, en el norte de Italia. En su casa se leían vidas de santos, y de ahí nació su cariño por Santa Úrsula. Quedó huérfana muy joven y fue a vivir con un tío en Salò.',
           'Se hizo terciaria franciscana y se dedicó a las obras de misericordia. De vuelta en Desenzano convirtió su casa en una pequeña escuela para enseñar la fe a las niñas. Hacia 1516 la enviaron a Brescia a acompañar a una viuda que estaba de luto, y allí se quedó.',
           'En 1524, en un viaje a Tierra Santa, perdió la vista en la isla de Creta. Siguió el camino y, a la vuelta, recobró la vista rezando ante un crucifijo en el mismo lugar. Vio aquella ceguera como un regalo: conocer los lugares santos con los ojos del espíritu.',
           'El 25 de noviembre de 1535 reunió en Brescia a doce jóvenes y fundó la Compañía de Santa Úrsula: mujeres consagradas a Cristo que vivían en sus casas, sin hábito ni clausura, y se dedicaban a educar. Partió al cielo el 27 de enero de 1540, y Pío VII la canonizó en 1807.'],
  'facts': ['Nació en Desenzano, junto al lago de Garda, el 21 de marzo de 1474.', 'Fundó la Compañía de Santa Úrsula en Brescia el 25 de noviembre de 1535, con doce compañeras.', 'Pío VII la canonizó en 1807.'],
  'book': {'title': 'Recuerdos', 'author': 'Santa Ángela de Mérici', 'quote': 'Lograrán más con la amabilidad y la dulzura que con la aspereza.', 'cite': 'Recuerdos, segundo precepto (traducción del inglés)', 'note': 'Los consejos que Ángela dejó a las que guiaban a sus hermanas: cuidar a cada una por su nombre y corregir con dulzura.'},
  'sources': [EV, VN, CE],
  'nameNote': '«Ángela» viene del griego ángelos, «mensajero». Mérici era el apellido de su familia.'},
 'en': {'name': 'Saint Angela Merici', 'title': 'Virgin, foundress of the Ursulines', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Third Week in Ordinary Time · optional memorial of Saint Angela Merici · Heb 10:11-18; Ps 110; Mk 4:1-20',
  'virtue': 'Gentleness that educates',
  'gesture': 'Today correct or advise someone gently, without raising your voice.',
  'life': ['Angela was born on March 21, 1474, in Desenzano, on the shore of Lake Garda in northern Italy. Lives of the saints were read at home, and from them grew her love for Saint Ursula. She was orphaned very young and went to live with an uncle in Salò.',
           'She became a Franciscan tertiary and gave herself to works of mercy. Back in Desenzano she turned her home into a little school to teach the faith to girls. Around 1516 she was sent to Brescia to comfort a grieving widow, and there she stayed.',
           'In 1524, on a pilgrimage to the Holy Land, she lost her sight on the island of Crete. She went on, and on her return she regained her sight while praying before a crucifix in the same place. She saw that blindness as a gift: to know the holy places with the eyes of the spirit.',
           'On November 25, 1535, she gathered twelve young women in Brescia and founded the Company of Saint Ursula: women consecrated to Christ who lived in their own homes, without habit or cloister, and gave themselves to education. She went to heaven on January 27, 1540, and Pius VII canonized her in 1807.'],
  'facts': ['She was born in Desenzano, by Lake Garda, on March 21, 1474.', 'She founded the Company of Saint Ursula in Brescia on November 25, 1535, with twelve companions.', 'Pius VII canonized her in 1807.'],
  'book': {'title': 'Counsels', 'author': 'Saint Angela Merici', 'quote': 'You will achieve more with kindness and gentleness than with harshness.', 'cite': 'Counsels, Second Precept', 'note': 'The advice Angela left to those who guided her sisters: care for each one by name and correct with gentleness.'},
  'sources': [CE, WREN],
  'nameNote': '“Angela” comes from the Greek angelos, “messenger.” Merici was her family name.'},
 'short': {
  'it': ('Sant’Angela Merici', 'Vergine, fondatrice delle Orsoline', 'Oggi correggi qualcuno con dolcezza.', 'Sant’Angela, prega per chi educa. Amen.', 'Nata a Desenzano, fondò la Compagnia di Sant’Orsola a Brescia.', 'La dolcezza che educa'),
  'pt': ('Santa Ângela Merici', 'Virgem, fundadora das Ursulinas', 'Hoje corrige alguém com doçura.', 'Santa Ângela, roga pelos que educam. Amém.', 'Nascida em Desenzano, fundou em Bréscia a Companhia de Santa Úrsula.', 'A doçura que educa'),
  'fr': ('Sainte Angèle Merici', 'Vierge, fondatrice des Ursulines', 'Aujourd’hui, corrige quelqu’un avec douceur.', 'Sainte Angèle, prie pour ceux qui éduquent. Amen.', 'Née à Desenzano, elle fonda à Brescia la Compagnie de Sainte-Ursule.', 'La douceur qui éduque'),
  'de': ('Heilige Angela Merici', 'Jungfrau, Gründerin der Ursulinen', 'Weise heute jemanden mit Sanftmut zurecht.', 'Heilige Angela, bitte für alle, die erziehen. Amen.', 'Geboren in Desenzano, gründete sie in Brescia die Gesellschaft der heiligen Ursula.', 'Sanftmut, die erzieht'),
  'la': ('Sancta Angela Merici', 'Virgo', 'Hodie aliquem cum dulcedine corrige.', 'Sancta Angela, ora pro educatoribus. Amen.', 'Societatem Sanctae Ursulae Brixiae condidit.', 'Dulcedo quae educat')},
 'bookShort': ('Ricordi', 'Sancta Angela Merici'),
 'names': {'la': 'Angela', 'es': 'Ángela', 'it': 'Angela', 'pt': 'Ângela', 'fr': 'Angèle', 'en': 'Angela', 'de': 'Angela', 'pl': 'Aniela', 'tl': 'Angela', 'sw': 'Angela'},
 'feast': k('27 de enero', 'January 27', '27 gennaio', '27 de janeiro', '27 janvier', '27. Januar', 'Die XXVII Ianuarii'),
 'places': [
  {'lat': 45.4711, 'lon': 10.5386, 'year': '1474', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Desenzano del Garda', 'Nace junto al lago.'), ('en', 'Desenzano del Garda', 'Born by the lake.'), ('it', 'Desenzano del Garda', 'Nasce sul lago.'), ('pt', 'Desenzano del Garda', 'Nasce junto ao lago.'), ('fr', 'Desenzano del Garda', 'Naît au bord du lac.'), ('de', 'Desenzano del Garda', 'Geboren am See.'), ('la', 'Desentianum', 'Nascitur.')]}},
  {'lat': 45.5416, 'lon': 10.2118, 'year': '1535', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Brescia', 'Funda la Compañía de Santa Úrsula.'), ('en', 'Brescia', 'Founds the Company of Saint Ursula.'), ('it', 'Brescia', 'Fonda la Compagnia di Sant’Orsola.'), ('pt', 'Bréscia', 'Funda a Companhia de Santa Úrsula.'), ('fr', 'Brescia', 'Fonde la Compagnie de Sainte-Ursule.'), ('de', 'Brescia', 'Gründet die Gesellschaft der heiligen Ursula.'), ('la', 'Brixia', 'Societatem condit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Ángela', 'lead': 'El himno de las vírgenes, «Jesús, corona de las vírgenes», el «Ven, esposa de Cristo» de Palestrina y el «Donde hay caridad y amor» de Duruflé, para una mujer que pidió a sus hijas vivir de un solo corazón.'},
                'en': {'title': 'Music for Saint Angela', 'lead': 'The hymn of virgins, “Jesus, crown of virgins,” Palestrina’s “Come, bride of Christ” and Duruflé’s “Where charity and love are,” for a woman who asked her daughters to live with one heart.'}},
 'hymns': [
  {'title': 'Iesu, corona virginum', 'lang': 'la', 'sub': k('Himno gregoriano de las vírgenes', 'Gregorian hymn of virgins', 'Inno gregoriano delle vergini', 'Hino gregoriano das virgens', 'Hymne grégorienne des vierges', 'Gregorianischer Hymnus der Jungfrauen', 'Hymnus'),
   'note': k('El himno que la Iglesia canta en la fiesta de las santas vírgenes: Jesús, corona de las vírgenes.', 'The hymn the Church sings on the feasts of holy virgins: Jesus, crown of virgins.', '', '', '', '', ''),
   'latin': ['Iesu, corona virginum,\nquem Mater illa concipit\nquae sola Virgo parturit,\nhaec vota clemens accipe.'],
   'tr': k(['Jesús, corona de las vírgenes,\na quien concibió aquella Madre\nque, sola, dio a luz siendo virgen,\nrecibe con bondad estos ruegos.'], ['Jesus, crown of virgins,\nwhom that Mother conceived\nwho alone bore a child as a virgin,\nkindly receive these prayers.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=7st3Qthm3HI')]},
  {'title': 'Veni sponsa Christi · Palestrina', 'lang': 'la', 'sub': k('Motete para las vírgenes', 'Motet for virgins', 'Mottetto per le vergini', 'Moteto para as virgens', 'Motet pour les vierges', 'Motette für Jungfrauen', 'Motetum'),
   'note': k('«Ven, esposa de Cristo, recibe la corona que el Señor te preparó para siempre», en la polifonía de Palestrina, cantada por The Sixteen.', '“Come, bride of Christ, receive the crown the Lord has prepared for you for ever,” in Palestrina’s polyphony, sung by The Sixteen.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=Gxp61-ugquc')]},
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Motete sobre la antífona del Jueves Santo', 'Motet on the Holy Thursday antiphon', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motetum'),
   'note': k('«Donde hay caridad y amor, allí está Dios.» Ángela pidió a sus hijas vivir unidas, de un solo corazón y una sola voluntad.', '“Where charity and love are, there is God.” Angela asked her daughters to live united, of one heart and one will.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]}],
 'playlistLabel': k('Santa Ángela: escucha las tres piezas seguidas', 'Saint Angela: play all three pieces', 'Sant’Angela: ascolta tutti i brani', 'Santa Ângela: ouve todas as peças', 'Sainte Angèle : écoute les trois pièces', 'Heilige Angela: alle Stücke anhören', 'Sancta Angela: omnia audi'),
 'bookDeep': {'links': [WR | {'lang': 'en'}, VN | {'lang': 'es'}],
  'es': {'title': 'Recuerdos', 'paras': [
   'Ángela de Mérici dejó tres escritos breves para su Compañía: la Regla, los Recuerdos y el Testamento. Los Recuerdos, que en italiano se llaman Ricordi, están dirigidos a las mujeres que debían guiar a las demás.',
   'Empiezan con un prólogo y siguen con nueve partes, unas llamadas consejos y otras preceptos. No son un reglamento: son las palabras de una madre que sabe que va a partir y quiere que sus hijas estén bien cuidadas.',
   'Lo primero que pide es humildad. Las que guían no deben creerse dignas de mandar, sino verse como servidoras de las demás.',
   'Después pide llevar a cada hermana en el corazón, una por una, como si estuviera grabada allí. Y en el segundo precepto da su consejo más conocido: se logra más con la amabilidad y la dulzura que con la aspereza, y la severidad queda para cuando sea de verdad necesaria.',
   'En otro consejo pide amar a todas por igual, sin preferir a una más que a otra. Y en el último pide a las que guían que vivan en armonía, unidas, de un solo corazón y una sola voluntad.',
   'Son consejos que sirven a cualquiera que tenga a otros a su cargo: padres, maestros, catequistas, jefes. Conocer a cada uno por su nombre, corregir sin humillar, no tener preferidos.',
   'La Unión Romana de las Ursulinas ofrece gratis los tres escritos en su página, en inglés y con el texto italiano original. Se leen en menos de media hora.']},
  'en': {'title': 'Counsels', 'paras': [
   'Angela Merici left three short writings for her Company: the Rule, the Counsels and the Testament. The Counsels, Ricordi in Italian, are addressed to the women who were to guide the others.',
   'They open with a prologue followed by nine parts, some called counsels and some precepts. They are not a rulebook: they are the words of a mother who knows she will soon depart and wants her daughters well cared for.',
   'The first thing she asks for is humility. Those who guide must not think themselves worthy to command, but see themselves as servants of the others.',
   'Then she asks them to carry each sister in their heart, one by one, as if engraved there. And in the second precept she gives her best-known advice: you will achieve more with kindness and gentleness than with harshness, keeping severity for when it is truly needed.',
   'In another counsel she asks them to love all equally, without preferring one over another. In the last she asks those who guide to live in harmony, united, of one heart and one will.',
   'This advice serves anyone who has others in their care: parents, teachers, catechists, bosses. Know each one by name, correct without humiliating, have no favorites.',
   'The Roman Union of Ursulines offers all three writings free on its website, in English and with the original Italian. They take less than half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
