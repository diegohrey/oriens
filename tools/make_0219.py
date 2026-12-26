import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 19 de febrero de 2027: viernes de la I semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-19'}
VN = {'label': 'Vatican News · Santos del 19 de febrero: San Corrado Confalonieri, ermitaño franciscano', 'url': 'https://www.vaticannews.va/es/santos/02/19.html'}
CE = {'label': 'Catholic Encyclopedia · St. Conrad of Piacenza (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/04260b.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Conrad of Piacenza (New Advent)', 'url': CE['url']}
RP = {'label': 'Juan Pablo II · Reconciliatio et paenitentia, exhortación apostólica sobre la reconciliación y la penitencia, 2 de diciembre de 1984 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_exhortations/documents/hf_jp-ii_exh_02121984_reconciliatio-et-paenitentia.html'}
RPEN = {'label': 'John Paul II · Reconciliatio et paenitentia, on reconciliation and penance, December 2, 1984 (vatican.va, in Spanish)', 'url': RP['url']}

AM = ('San Conrado de Piacenza, / eras un noble rico / y te gustaba la vida de la corte. // '
      'Un día, de cacería, / mandaste prender fuego a unos matorrales, / y el viento extendió las llamas / por campos y bosques. / Culparon a un pobre / que estaba cerca, / y lo condenaron. // '
      'Tú no pudiste callar: / confesaste la verdad, / vendiste todo para reparar el daño, / y con tu esposa / se consagraron a Dios. // '
      'Viviste como ermitaño en Sicilia, / rezando y cuidando enfermos. // '
      'Hoy Jesús dice: / si tu hermano tiene algo contra ti, / ve primero a reconciliarte con él. // '
      'Señor, / danos la valentía de decir la verdad, / aunque nos cueste, / y de reparar el mal que hacemos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza: / desde lo hondo a ti grito, Señor; / Señor, escucha mi voz. / Si llevas cuenta de los pecados, / ¿quién podrá resistir? / Pero de ti procede el perdón. // '
      'Esta noche repasa tu día con calma, / sin miedo, / porque Dios te mira con amor. / Si ofendiste a alguien, / pídele perdón a Dios / y piensa cómo reparar mañana. // '
      'San Conrado, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Conrad of Piacenza, you were a rich nobleman and loved the life of the court. One day, out hunting, you ordered some brushwood set on fire, and the wind spread the flames over fields and woods. A poor man found nearby was blamed and condemned. '
         'You could not stay silent: you confessed the truth, sold everything to repair the damage, and with your wife you consecrated yourselves to God. You lived as a hermit in Sicily, praying and caring for the sick. '
         'Today Jesus says: if your brother has something against you, go first and be reconciled with him. Lord, give us the courage to tell the truth, even when it costs us, and to repair the harm we do. Amen.')

D = {'date': '2027-02-19', 'slug': 'san-conrado-de-piacenza', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Conrado de Piacenza', 'title': 'Ermitaño franciscano', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la I semana de Cuaresma · Martirologio: San Conrado Confalonieri, ermitaño · Ez 18,21-28; Sal 130; Mt 5,20-26',
  'virtue': 'La verdad que repara',
  'gesture': 'Hoy pide perdón a alguien a quien ofendiste.',
  'life': ['Conrado Confalonieri nació en 1290 en Piacenza, en el norte de Italia, en una de las familias más nobles de la ciudad. Se casó joven y le gustaba la vida de la corte y la caza.',
           'Un día de cacería mandó prender fuego a unos matorrales para hacer salir a los animales. El viento extendió el incendio por campos y bosques. Culparon a un mendigo que encontraron cerca, lo encarcelaron y lo condenaron a la pena capital. Cuando lo llevaban al lugar de la condena, Conrado confesó que el culpable era él, y vendió todos sus bienes para reparar el daño.',
           'Su esposa entró en las clarisas, y él se hizo terciario franciscano. Vivió primero como ermitaño cerca de Piacenza, peregrinó a Roma y después se fue a Sicilia. Durante unos treinta años vivió en penitencia y oración en las cercanías de Noto, y cuidaba a los enfermos.',
           'Partió al cielo en Noto el 19 de febrero de 1351. En 1515 el papa León X permitió a Noto celebrar su fiesta, y Urbano VIII la extendió a toda la Orden franciscana. Aunque nunca fue canonizado formalmente, la Iglesia lo venera como santo.'],
  'facts': ['Confesó un incendio que había causado para salvar a un inocente condenado.', 'Vendió todos sus bienes para reparar el daño.', 'Vivió unos treinta años como ermitaño cerca de Noto, en Sicilia.'],
  'book': {'title': 'Reconciliatio et paenitentia', 'author': 'Juan Pablo II, 1984', 'quote': 'La reconciliación es principalmente un don del Padre celestial.', 'cite': 'Reconciliatio et paenitentia, 5', 'note': 'La exhortación de Juan Pablo II sobre la reconciliación con Dios y con los hermanos, que empieza con la parábola del hijo pródigo.'},
  'sources': [EV, VN, CE],
  'nameNote': '«Conrado» viene del germánico y significa «consejo valiente». En italiano se dice Corrado.'},
 'en': {'name': 'Saint Conrad of Piacenza', 'title': 'Franciscan hermit', 'prayer': PR_EN,
  'liturgy': 'Friday of the First Week of Lent · Roman Martyrology: Saint Conrad Confalonieri, hermit · Ez 18:21-28; Ps 130; Mt 5:20-26',
  'virtue': 'Truth that makes amends',
  'gesture': 'Today ask forgiveness of someone you have hurt.',
  'life': ['Conrad Confalonieri was born in 1290 in Piacenza, in northern Italy, into one of the noblest families of the city. He married young and loved court life and hunting.',
           'One day out hunting he ordered some brushwood set on fire to drive out the game. The wind spread the fire over fields and woods. A beggar found nearby was blamed, imprisoned and sentenced. As he was being led away, Conrad confessed that he was the one to blame, and he sold all his goods to repair the damage.',
           'His wife entered the Poor Clares, and he became a Franciscan tertiary. He lived first as a hermit near Piacenza, went on pilgrimage to Rome and then to Sicily. For some thirty years he lived in penance and prayer near Noto, caring for the sick.',
           'He went to heaven at Noto on February 19, 1351. In 1515 Pope Leo X allowed Noto to celebrate his feast, and Urban VIII extended it to the whole Franciscan Order. Though never formally canonized, he is honored by the Church as a saint.'],
  'facts': ['He confessed to a fire he had caused, to save an innocent man.', 'He sold all his goods to repair the damage.', 'He lived some thirty years as a hermit near Noto, in Sicily.'],
  'book': {'title': 'Reconciliatio et paenitentia', 'author': 'John Paul II, 1984', 'quote': '', 'cite': '', 'note': 'John Paul II’s exhortation on reconciliation with God and with our brothers and sisters, which opens with the parable of the prodigal son.'},
  'sources': [CEEN, RPEN],
  'nameNote': '“Conrad” comes from Germanic and means “bold counsel.”'},
 'short': {
  'it': ('San Corrado Confalonieri', 'Eremita francescano', 'Oggi chiedi perdono a chi hai offeso.', 'San Corrado, prega per noi. Amen.', 'Nobile di Piacenza, eremita a Noto.', 'La verità che ripara'),
  'pt': ('São Conrado de Piacenza', 'Eremita franciscano', 'Hoje pede perdão a quem ofendeste.', 'São Conrado, roga por nós. Amém.', 'Nobre de Piacenza, eremita em Noto.', 'A verdade que repara'),
  'fr': ('Saint Conrad de Plaisance', 'Ermite franciscain', 'Aujourd’hui, demande pardon à qui tu as blessé.', 'Saint Conrad, prie pour nous. Amen.', 'Noble de Plaisance, ermite à Noto.', 'La vérité qui répare'),
  'de': ('Heiliger Konrad von Piacenza', 'Franziskanischer Einsiedler', 'Bitte heute jemanden um Verzeihung.', 'Heiliger Konrad, bitte für uns. Amen.', 'Adliger aus Piacenza, Einsiedler in Noto.', 'Wahrheit, die wiedergutmacht'),
  'la': ('Sanctus Conradus Placentinus', 'Eremita franciscanus', 'Hodie veniam pete ab eo quem offendisti.', 'Sancte Conrade, ora pro nobis. Amen.', 'Nobilis Placentinus, eremita Neti.', 'Veritas quae reparat')},
 'bookShort': ('Reconciliatio et paenitentia', 'Ioannes Paulus II'),
 'names': {'la': 'Conradus', 'es': 'Conrado', 'it': 'Corrado', 'pt': 'Conrado', 'fr': 'Conrad', 'en': 'Conrad', 'de': 'Konrad', 'pl': 'Konrad', 'tl': 'Conrado', 'sw': 'Konradi'},
 'feast': k('19 de febrero', 'February 19', '19 febbraio', '19 de fevereiro', '19 février', '19. Februar', 'XI Kalendas Martias'),
 'places': [
  {'lat': 36.8915, 'lon': 15.0700, 'year': '1351', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Noto, Sicilia', 'Ermitaño; allí partió al cielo.'), ('en', 'Noto, Sicily', 'Hermit; he went to heaven there.'), ('it', 'Noto', 'Eremita.'), ('pt', 'Noto', 'Eremita.'), ('fr', 'Noto', 'Ermite.'), ('de', 'Noto', 'Einsiedler.'), ('la', 'Netum', 'Eremita.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Conrado', 'lead': 'El salmo 130 del día, «Desde lo hondo a ti grito, Señor», en gregoriano y en la música de Arvo Pärt, y el Cántico de las criaturas de San Francisco, padre de los terciarios franciscanos, en la música de Marco Frisina.'},
                'en': {'title': 'Music for Saint Conrad', 'lead': 'The day’s Psalm 130, “Out of the depths I cry to you, O Lord,” in Gregorian chant and in the music of Arvo Pärt, and Saint Francis’s Canticle of the Creatures, father of the Franciscan tertiaries, set by Marco Frisina.'}},
 'hymns': [
  {'title': 'De profundis', 'lang': 'la', 'sub': k('Salmo 130, canto gregoriano', 'Psalm 130, Gregorian chant', 'Salmo 130, canto gregoriano', 'Salmo 130, canto gregoriano', 'Psaume 130, chant grégorien', 'Psalm 130, gregorianisch', 'Psalmus CXXIX'),
   'note': k('El salmo responsorial de hoy: «Desde lo hondo a ti grito, Señor». Es el salmo del que reconoce su culpa y espera el perdón.', 'Today’s responsorial psalm: “Out of the depths I cry to you, O Lord.” It is the psalm of one who acknowledges guilt and hopes for forgiveness.', '', '', '', '', ''),
   'listen': [listen('Matheus P', 'chant', 'https://www.youtube.com/watch?v=G2px9IhnPA8')]},
  {'title': 'De profundis · Pärt', 'lang': 'la', 'sub': k('Salmo 130, música contemporánea', 'Psalm 130, contemporary music', 'Salmo 130, musica contemporanea', 'Salmo 130, música contemporânea', 'Psaume 130, musique contemporaine', 'Psalm 130, zeitgenössisch', 'Psalmus CXXIX'),
   'note': k('El mismo salmo en la música del compositor estonio Arvo Pärt, sobria y llena de silencio.', 'The same psalm set by the Estonian composer Arvo Pärt, spare and full of silence.', '', '', '', '', ''),
   'listen': [listen('The Hilliard Ensemble', 'choir', 'https://www.youtube.com/watch?v=3OWbJ17NuyE')]},
  {'title': 'Cantico delle creature · Frisina', 'lang': 'it', 'sub': k('Cántico de San Francisco', 'Canticle of Saint Francis', 'Cantico di san Francesco', 'Cântico de São Francisco', 'Cantique de saint François', 'Sonnengesang des heiligen Franziskus', 'Canticum'),
   'note': k('«Altísimo, omnipotente, buen Señor»: el cántico de San Francisco, padre espiritual de Conrado, que se hizo terciario franciscano.', '“Most High, all-powerful, good Lord”: the canticle of Saint Francis, spiritual father of Conrad, who became a Franciscan tertiary.', '', '', '', '', ''),
   'listen': [listen('Sulla via di Emmaus', 'choir', 'https://www.youtube.com/watch?v=H5MbL8NDk08')]}],
 'playlistLabel': k('San Conrado: escucha las tres piezas seguidas', 'Saint Conrad: play all three pieces', 'San Corrado: ascolta tutti i brani', 'São Conrado: ouve todas as peças', 'Saint Conrad : écoute les trois pièces', 'Heiliger Konrad: alle Stücke anhören', 'Sanctus Conradus: omnia audi'),
 'bookDeep': {'links': [RP | {'lang': 'es'}],
  'es': {'title': 'Reconciliatio et paenitentia', 'paras': [
   'El 2 de diciembre de 1984 San Juan Pablo II publicó esta exhortación apostólica, fruto del Sínodo de los Obispos dedicado a la reconciliación y la penitencia en la misión de la Iglesia.',
   'Empieza con la parábola del hijo pródigo. El Papa se fija en el hijo que vuelve, en el padre que lo abraza y también en el hermano mayor, que no quiere reconciliarse ni con el padre ni con el hermano. Y concluye que la reconciliación es ante todo un don del Padre del cielo.',
   'La primera parte presenta la conversión y la reconciliación como tarea de la Iglesia: una conversión que pasa del corazón a las obras.',
   'La segunda parte, «El amor más grande que el pecado», habla con claridad del misterio del pecado: personal y social, mortal y venial, y de la pérdida del sentido del pecado en nuestro tiempo. Frente a él pone el misterio de la piedad, el amor de Dios que vence al mal.',
   'La tercera parte trata de los medios para vivir la reconciliación: la catequesis, el diálogo y, sobre todo, el sacramento de la reconciliación o de la penitencia.',
   'La historia de San Conrado ilumina este texto: la verdadera conversión no se queda en palabras, sino que confiesa la verdad y repara el daño, como pide el Evangelio de hoy.',
   'La exhortación está gratis en la página del Vaticano. Los primeros capítulos, sobre el hijo pródigo, se leen en veinte minutos.']},
  'en': {'title': 'Reconciliatio et paenitentia', 'paras': [
   'On December 2, 1984, Saint John Paul II published this apostolic exhortation, the fruit of the Synod of Bishops on reconciliation and penance in the mission of the Church.',
   'It begins with the parable of the prodigal son. The Pope looks at the son who returns, the father who embraces him, and also the elder brother, who will not be reconciled with his father or his brother. And he concludes that reconciliation is above all a gift of the heavenly Father.',
   'The first part presents conversion and reconciliation as the Church’s task: a conversion that passes from the heart to deeds.',
   'The second part, “Love greater than sin,” speaks clearly of the mystery of sin, personal and social, mortal and venial, and of the loss of the sense of sin in our time. Against it he sets the mystery of godliness, God’s love that overcomes evil.',
   'The third part deals with the means for living reconciliation: catechesis, dialogue and, above all, the sacrament of reconciliation or penance.',
   'Saint Conrad’s story lights up this text: true conversion does not stay in words; it confesses the truth and repairs the harm, as today’s Gospel asks.',
   'The exhortation is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
