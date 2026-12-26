import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 9 de marzo de 2027: martes de la IV semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-09'}
VN = {'label': 'Vatican News · Santos del 9 de marzo: Santa Francisca Romana', 'url': 'https://www.vaticannews.va/es/santos/03/09.html'}
CE = {'label': 'Catholic Encyclopedia · St. Frances of Rome (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/06205c.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. Frances of Rome (New Advent)', 'url': CE['url']}
CL = {'label': 'Juan Pablo II · Christifideles laici, sobre la vocación y misión de los laicos, 30 de diciembre de 1988 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_exhortations/documents/hf_jp-ii_exh_30121988_christifideles-laici.html'}
CLEN = {'label': 'John Paul II · Christifideles laici, on the vocation and mission of the lay faithful, December 30, 1988 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_exhortations/documents/hf_jp-ii_exh_30121988_christifideles-laici.html'}

AM = ('Santa Francisca Romana, / rica y noble, / te casaste a los doce años, / aunque soñabas con el convento, / y fuiste esposa y madre / en medio de Roma. // '
      'Conociste el destierro de tu esposo, / la cautividad de un hijo, / la partida al cielo de otros dos, / y la pérdida de tus bienes. / Y no dejaste de servir / a los pobres de las calles más humildes de la ciudad. // '
      'Reuniste a otras mujeres / para rezar y servir, / y según cuentan, / veías a tu ángel de la guarda. // '
      'Hoy Jesús le pregunta a un enfermo: / ¿quieres curarte? / Y le dice: / levántate, toma tu camilla y anda. // '
      'Señor, / levántanos hoy, / y haz de nuestra casa / un lugar de oración y de servicio. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El profeta Ezequiel vio un río que salía del templo, / y a donde llegaba, / todo volvía a la vida. // '
      'Esta noche, / antes de dormir, / reza por tu familia, / uno por uno, / también por los que viven lejos, / y encomienda a cada uno a su ángel de la guarda. / Ángel de Dios, / que eres mi custodio, / ilumíname, guárdame, / rígeme y gobiérname. // '
      'Santa Francisca Romana, / ruega por las familias. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Frances of Rome, rich and noble, you married at twelve, though you dreamed of the convent, and you were a wife and mother in the heart of Rome. You knew your husband’s exile, the captivity of a son, two children going to heaven, and the loss of your goods. And you did not stop serving the poor of the city’s humblest streets. '
         'You gathered other women to pray and serve, and it is said that you saw your guardian angel. Today Jesus asks a sick man: do you want to be healed? And he tells him: rise, take up your mat and walk. Lord, raise us up today, and make our home a place of prayer and service. Amen.')

D = {'date': '2027-03-09', 'slug': 'santa-francisca-romana', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santa Francisca Romana', 'title': 'Esposa, madre y fundadora de las Oblatas de Tor de’ Specchi', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la IV semana de Cuaresma · Conmemoración de Santa Francisca Romana, religiosa · Ez 47,1-9.12; Sal 46; Jn 5,1-16',
  'virtue': 'La santidad en la vida de familia',
  'gesture': 'Hoy reza por cada persona de tu familia, por su nombre.',
  'life': ['Francesca Bussa de’ Leoni nació en Roma en 1384, en una familia noble. Aunque deseaba entrar en un convento, a los doce años la casaron con Lorenzo de’ Ponziani. Vivió como esposa y madre, y con el tiempo, de acuerdo con su esposo, llevaron una vida de mayor entrega a Dios.',
           'Tuvo hijos: Battista, que continuó la familia; Evangelista, que partió al cielo en 1411, y Agnese, que partió en 1413. Conoció también el destierro de su esposo, la cautividad de Battista y la pérdida de todos sus bienes en años difíciles para Roma.',
           'Rica y noble, iluminó con su caridad las calles más pobres de la ciudad, y animó a muchas señoras romanas a dejar la frivolidad. Las reunió en una asociación unida al monasterio benedictino de Santa María Nova, que el 25 de marzo de 1433 se convirtió en la congregación de las Oblatas de Tor de’ Specchi, aprobada por el papa Eugenio IV. Según la tradición, veía a su ángel de la guarda.',
           'Partió al cielo en Roma el 9 de marzo de 1440, el día que ella misma había anunciado. El papa Pablo V la canonizó el 9 de mayo de 1608.'],
  'facts': ['La casaron a los doce años con Lorenzo de’ Ponziani.', 'Fundó en 1433 las Oblatas de Tor de’ Specchi, en Roma.', 'La tradición la recuerda acompañada por su ángel de la guarda.'],
  'book': {'title': 'Christifideles laici', 'author': 'Juan Pablo II, 1988', 'quote': 'Yo soy la vid, vosotros los sarmientos.', 'cite': 'Christifideles laici, capítulo I', 'note': 'La carta de Juan Pablo II sobre la vocación de los laicos, que se santifican en la familia, el trabajo y la vida de cada día.'},
  'sources': [EV, VN, CE, CL],
  'nameNote': '«Francisca» viene de Francisco, «el franco», el hombre libre. En Roma la llaman con cariño Santa Francesca Romana.'},
 'en': {'name': 'Saint Frances of Rome', 'title': 'Wife, mother and foundress of the Oblates of Tor de’ Specchi', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Fourth Week of Lent · Commemoration of Saint Frances of Rome, religious · Ez 47:1-9, 12; Ps 46; Jn 5:1-16',
  'virtue': 'Holiness in family life',
  'gesture': 'Today pray for each person in your family, by name.',
  'life': ['Francesca Bussa de’ Leoni was born in Rome in 1384, into a noble family. Though she wished to enter a convent, at twelve she was married to Lorenzo de’ Ponziani. She lived as a wife and mother, and in time, with her husband’s agreement, they led a life of greater dedication to God.',
           'She had children: Battista, who carried on the family; Evangelista, who went to heaven in 1411; and Agnese, who went in 1413. She also knew her husband’s exile, Battista’s captivity and the loss of all her goods in hard years for Rome.',
           'Rich and noble, she lit up the city’s poorest streets with her charity, and encouraged many Roman ladies to leave frivolity behind. She gathered them into an association linked to the Benedictine monastery of Santa Maria Nova, which on March 25, 1433, became the congregation of the Oblates of Tor de’ Specchi, approved by Pope Eugene IV. According to tradition, she saw her guardian angel.',
           'She went to heaven in Rome on March 9, 1440, the day she herself had foretold. Pope Paul V canonized her on May 9, 1608.'],
  'facts': ['She was married at twelve to Lorenzo de’ Ponziani.', 'In 1433 she founded the Oblates of Tor de’ Specchi, in Rome.', 'Tradition remembers her accompanied by her guardian angel.'],
  'book': {'title': 'Christifideles laici', 'author': 'John Paul II, 1988', 'quote': '', 'cite': '', 'note': 'John Paul II’s letter on the vocation of lay people, who grow in holiness in family, work and everyday life.'},
  'sources': [CEEN, CLEN],
  'nameNote': '“Frances” comes from Francis, “the Frank,” the free man. In Rome she is fondly called Santa Francesca Romana.'},
 'short': {
  'it': ('Santa Francesca Romana', 'Sposa, madre e fondatrice delle Oblate di Tor de’ Specchi', 'Oggi prega per ciascuno della tua famiglia, per nome.', 'Santa Francesca Romana, prega per le famiglie. Amen.', 'Servì i poveri di Roma.', 'La santità in famiglia'),
  'pt': ('Santa Francisca Romana', 'Esposa, mãe e fundadora das Oblatas de Tor de’ Specchi', 'Hoje reza por cada pessoa da tua família, pelo nome.', 'Santa Francisca Romana, rogai pelas famílias. Amém.', 'Serviu os pobres de Roma.', 'A santidade em família'),
  'fr': ('Sainte Françoise Romaine', 'Épouse, mère et fondatrice des Oblates de Tor de’ Specchi', 'Aujourd’hui, prie pour chacun de ta famille, par son nom.', 'Sainte Françoise Romaine, prie pour les familles. Amen.', 'Elle servit les pauvres de Rome.', 'La sainteté en famille'),
  'de': ('Heilige Franziska von Rom', 'Ehefrau, Mutter und Gründerin der Oblatinnen von Tor de’ Specchi', 'Bete heute für jeden in deiner Familie, mit Namen.', 'Heilige Franziska, bitte für die Familien. Amen.', 'Sie diente den Armen Roms.', 'Heiligkeit in der Familie'),
  'la': ('Sancta Francisca Romana', 'Uxor, mater et fundatrix Oblatarum Turris Speculorum', 'Hodie pro singulis familiae tuae ora.', 'Sancta Francisca, ora pro familiis. Amen.', 'Pauperibus Romae servivit.', 'Sanctitas in familia')},
 'bookShort': ('Christifideles laici', 'Ioannes Paulus II'),
 'names': {'la': 'Francisca', 'es': 'Francisca', 'it': 'Francesca', 'pt': 'Francisca', 'fr': 'Françoise', 'en': 'Frances', 'de': 'Franziska', 'pl': 'Franciszka', 'tl': 'Francisca', 'sw': 'Fransiska'},
 'feast': k('9 de marzo', 'March 9', '9 marzo', '9 de março', '9 mars', '9. März', 'VII Idus Martias'),
 'places': [
  {'lat': 41.8930, 'lon': 12.4823, 'year': '1433', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Tor de’ Specchi', 'La casa de sus oblatas.'), ('en', 'Rome, Tor de’ Specchi', 'The house of her oblates.'), ('it', 'Roma, Tor de’ Specchi', 'La casa delle Oblate.'), ('pt', 'Roma, Tor de’ Specchi', 'A casa das Oblatas.'), ('fr', 'Rome, Tor de’ Specchi', 'La maison des Oblates.'), ('de', 'Rom, Tor de’ Specchi', 'Haus der Oblatinnen.'), ('la', 'Roma, Turris Speculorum', 'Domus Oblatarum.')]}},
  {'lat': 41.8913, 'lon': 12.4878, 'year': '1440', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Santa Francesca Romana', 'Su sepulcro, en la antigua Santa María Nova, junto al Foro.'), ('en', 'Rome, Santa Francesca Romana', 'Her tomb, in the old Santa Maria Nova, by the Forum.'), ('it', 'Roma, Santa Francesca Romana', 'Il sepolcro.'), ('pt', 'Roma, Santa Francesca Romana', 'Sepulcro.'), ('fr', 'Rome, Santa Francesca Romana', 'Tombeau.'), ('de', 'Rom, Santa Francesca Romana', 'Grab.'), ('la', 'Roma, S. Franciscae Romanae', 'Sepulcrum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Francisca Romana', 'lead': 'El «Vidi aquam», sobre el agua que sale del templo como en la visión de Ezequiel de hoy, la oración al ángel de la guarda, «Angele Dei», y la «Salve Regina» de los monjes benedictinos, la familia espiritual de sus oblatas.'},
                'en': {'title': 'Music for Saint Frances of Rome', 'lead': 'The “Vidi aquam,” on the water flowing from the temple as in today’s vision of Ezekiel, the prayer to the guardian angel, “Angele Dei,” and the “Salve Regina” of Benedictine monks, the spiritual family of her oblates.'}},
 'hymns': [
  {'title': 'Vidi aquam', 'lang': 'la', 'sub': k('Antífona gregoriana, Ezequiel 47', 'Gregorian antiphon, Ezekiel 47', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('«Vi el agua que brotaba del lado derecho del templo»: la visión de Ezequiel de la primera lectura de hoy.', '“I saw water flowing from the right side of the temple”: Ezekiel’s vision from today’s first reading.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=s2wYUuzqPqk')]},
  {'title': 'Angele Dei', 'lang': 'la', 'sub': k('Oración al ángel de la guarda', 'Prayer to the guardian angel', 'Preghiera all’angelo custode', 'Oração ao anjo da guarda', 'Prière à l’ange gardien', 'Gebet zum Schutzengel', 'Oratio ad angelum custodem'),
   'note': k('«Ángel de Dios, que eres mi custodio»: la oración al ángel de la guarda, que según la tradición acompañaba a Francisca.', '“Angel of God, my guardian dear”: the prayer to the guardian angel who, by tradition, accompanied Frances.', '', '', '', '', ''),
   'listen': [listen('amor aeternus', 'chant', 'https://www.youtube.com/watch?v=oKuAnzxxJf0')]},
  {'title': 'Salve Regina', 'lang': 'la', 'sub': k('Antífona mariana, canto de los monjes', 'Marian antiphon, sung by monks', 'Antifona mariana', 'Antífona mariana', 'Antienne mariale', 'Marianische Antiphon', 'Antiphona Mariana'),
   'note': k('El canto con que los benedictinos terminan el día, la familia monástica a la que Francisca unió a sus oblatas.', 'The chant with which Benedictines end the day, the monastic family to which Frances joined her oblates.', '', '', '', '', ''),
   'listen': [listen('Monjes de Santo Domingo de Silos', 'chant', 'https://www.youtube.com/watch?v=hwYDY3kifng')]}],
 'playlistLabel': k('Santa Francisca Romana: escucha las tres piezas seguidas', 'Saint Frances of Rome: play all three pieces', 'Santa Francesca Romana: ascolta tutti i brani', 'Santa Francisca Romana: ouve todas as peças', 'Sainte Françoise Romaine : écoute les trois pièces', 'Heilige Franziska von Rom: alle Stücke anhören', 'Sancta Francisca Romana: omnia audi'),
 'bookDeep': {'links': [CL | {'lang': 'es'}, CLEN | {'lang': 'en'}],
  'es': {'title': 'Christifideles laici', 'paras': [
   'El 30 de diciembre de 1988 San Juan Pablo II publicó Christifideles laici, después del Sínodo de los obispos sobre la vocación y la misión de los laicos en la Iglesia y en el mundo.',
   'El hilo de todo el texto es la parábola de los obreros de la viña: el dueño sale a distintas horas y llama a todos a trabajar. Nadie sobra en la viña del Señor.',
   'El primer capítulo, «Yo soy la vid, vosotros los sarmientos», habla de la dignidad de los fieles laicos, que por el bautismo están llamados a la santidad en medio del mundo.',
   'El segundo trata de la comunión en la Iglesia, y el tercero de la misión: anunciar el Evangelio en la familia, el trabajo, la cultura y la vida pública.',
   'El cuarto habla de los distintos obreros de la viña, jóvenes y ancianos, enfermos, mujeres y hombres, y el quinto de la formación de los laicos.',
   'Santa Francisca Romana es un ejemplo luminoso de esta vocación: esposa y madre, santa en su casa y en las calles de Roma, antes de reunir a sus oblatas.',
   'El texto está gratis en la página del Vaticano. Los párrafos sobre la familia y sobre las mujeres se leen en veinte minutos.']},
  'en': {'title': 'Christifideles laici', 'paras': [
   'On December 30, 1988, Saint John Paul II published Christifideles laici, after the Synod of Bishops on the vocation and mission of the lay faithful in the Church and in the world.',
   'The thread running through the whole text is the parable of the laborers in the vineyard: the owner goes out at different hours and calls everyone to work. No one is left out of the Lord’s vineyard.',
   'The first chapter, “I am the vine, you are the branches,” speaks of the dignity of the lay faithful, called by baptism to holiness in the midst of the world.',
   'The second treats communion in the Church, and the third mission: proclaiming the Gospel in the family, at work, in culture and in public life.',
   'The fourth speaks of the different laborers in the vineyard, young and old, the sick, women and men, and the fifth of the formation of the laity.',
   'Saint Frances of Rome is a shining example of this vocation: wife and mother, holy in her home and on the streets of Rome, before she gathered her oblates.',
   'The text is free on the Vatican website, in English and Spanish. The paragraphs on the family and on women can be read in twenty minutes.']}}}

if __name__ == '__main__':
    build(D)
