import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 28 de abril de 2027: miércoles de la V semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-28'}
VN = {'label': 'Vatican News · Santos del 28 de abril: San Pedro Chanel y San Luis María Grignion de Montfort', 'url': 'https://www.vaticannews.va/es/santos/04/28.html'}
FM = {'label': 'San Juan Pablo II · Carta a la Familia monfortana, 8 de diciembre de 2003 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/letters/2004/documents/hf_jp-ii_let_20040113_famiglie-monfortane.html'}
FMEN = {'label': 'Saint John Paul II · Letter to the Montfort Religious Family, December 8, 2003 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/letters/2004/documents/hf_jp-ii_let_20040113_famiglie-monfortane.html'}

AM = ('Señor Jesús, / tú nos dices hoy otra vez, como el domingo: / yo soy la vid, vosotros los sarmientos. / Si permanecéis en mí / y mis palabras permanecen en vosotros, / pedid lo que deseéis, / y se realizará. // '
      'Con esto recibe gloria mi Padre: / con que deis fruto abundante; / así seréis discípulos míos. // '
      'Hoy los Hechos cuentan / que, cuando surgió una discusión en Antioquía, / Pablo y Bernabé subieron a Jerusalén / para consultar a los apóstoles y a los presbíteros, / y la Iglesia buscó unida la voluntad de Dios. // '
      'Señor, / que hoy permanezca en ti, / de la mano de María, tu madre y nuestra madre, / y que mi vida dé fruto abundante para el Padre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / vamos alegres a la casa del Señor. // '
      'Hoy recordamos a San Luis María Grignion de Montfort, / el misionero que recorrió los caminos de Francia / y enseñó a ir a Jesús por María. / San Juan Pablo II tomó de él su lema: / todo tuyo. // '
      'Esta noche, / antes de dormir, / reza un avemaría / y ponte en manos de la Virgen. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us again today: I am the vine, you are the branches. If you remain in me and my words remain in you, ask for whatever you want and it will be done for you. By this is my Father glorified, that you bear much fruit and become my disciples. '
         'Today the Acts tell us that when a dispute arose in Antioch, Paul and Barnabas went up to Jerusalem to consult the apostles and the presbyters, and the Church sought God’s will together. Lord, may I remain in you today, holding the hand of Mary, your mother, and may my life bear fruit for the Father. Amen.')

D = {'date': '2027-04-28', 'slug': 'san-luis-maria-grignion-de-montfort', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Luis María Grignion de Montfort', 'title': 'El misionero que enseñó a ir a Jesús por María', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la V semana de Pascua · Hch 15,1-6; Sal 121; Jn 15,1-8',
  'virtue': 'Entrega total',
  'gesture': 'Hoy reza despacio un misterio del rosario.',
  'life': ['Luis María Grignion nació en Montfort-sur-Meu, en Bretaña, Francia, en 1673. Era el mayor de ocho hermanos y desde niño amó mucho a la Virgen. Fue ordenado sacerdote en París en 1700.',
           'Quería ir a las misiones lejanas, pero el papa Clemente XI le pidió que fuera misionero en su propia tierra. Durante años recorrió a pie los pueblos del oeste de Francia predicando, confesando, cantando y animando a rezar el rosario.',
           'Fundó las Hijas de la Sabiduría, junto con la beata María Luisa Trichet, y la Compañía de María, los misioneros monfortianos. Tuvo muchas incomprensiones, pero nunca dejó de servir a los pobres y a los enfermos.',
           'Escribió el Tratado de la verdadera devoción a la Santísima Virgen, que enseña a entregarse a Jesús por medio de María. Partió a la casa del Padre en Saint-Laurent-sur-Sèvre en 1716 y fue canonizado en 1947. Su libro inspiró el lema de San Juan Pablo II: Totus tuus, todo tuyo.'],
  'facts': ['San Luis María nació en Montfort-sur-Meu, en Bretaña, en 1673.', 'Escribió el Tratado de la verdadera devoción a la Santísima Virgen.', 'Su enseñanza inspiró el lema de San Juan Pablo II, Totus tuus.'],
  'book': {'title': 'Carta a la Familia monfortana', 'author': 'San Juan Pablo II, 2003', 'quote': 'Soy todo vuestro, y todo lo que tengo os pertenece, ¡oh mi amable Jesús!, por María vuestra santísima Madre.', 'cite': 'San Luis María Grignion de Montfort, citado en la Carta a la Familia monfortana', 'note': 'La carta de San Juan Pablo II por los 160 años de la publicación del Tratado, en la que cuenta cómo este libro lo ayudó en su juventud.'},
  'sources': [EV, VN, FM],
  'nameNote': 'Luis viene del germánico «hlod» y «wig»: glorioso en la batalla.'},
 'en': {'name': 'Saint Louis Marie Grignion de Montfort', 'title': 'The missionary who taught us to go to Jesus through Mary', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Fifth Week of Easter · Acts 15:1-6; Ps 122; Jn 15:1-8',
  'virtue': 'Total self-giving',
  'gesture': 'Today pray one mystery of the rosary slowly.',
  'life': ['Louis Marie Grignion was born at Montfort-sur-Meu, in Brittany, France, in 1673. He was the eldest of eight children and from childhood loved Our Lady very much. He was ordained a priest in Paris in 1700.',
           'He wanted to go to distant missions, but Pope Clement XI asked him to be a missionary in his own land. For years he walked through the villages of western France preaching, hearing confessions, singing and encouraging people to pray the rosary.',
           'He founded the Daughters of Wisdom, together with Blessed Marie-Louise Trichet, and the Company of Mary, the Montfort missionaries. He met much misunderstanding, but never stopped serving the poor and the sick.',
           'He wrote the Treatise on True Devotion to the Blessed Virgin, which teaches us to give ourselves to Jesus through Mary. He went home to the Father at Saint-Laurent-sur-Sèvre in 1716 and was canonized in 1947. His book inspired Saint John Paul II’s motto: Totus tuus, all yours.'],
  'facts': ['Saint Louis Marie was born at Montfort-sur-Meu, in Brittany, in 1673.', 'He wrote the Treatise on True Devotion to the Blessed Virgin.', 'His teaching inspired Saint John Paul II’s motto, Totus tuus.'],
  'book': {'title': 'Letter to the Montfort Religious Family', 'author': 'Saint John Paul II, 2003', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s letter for the 160th anniversary of the publication of the Treatise, in which he tells how this book helped him in his youth.'},
  'sources': [FMEN],
  'nameNote': 'Louis comes from the Germanic “hlod” and “wig”: glorious in battle.'},
 'short': {
  'it': ('San Luigi Maria Grignion de Montfort', 'Il missionario che insegnò ad andare a Gesù per Maria', 'Oggi prega con calma un mistero del rosario.', 'Signore, che io rimanga in te, per mano di Maria. Amen.', 'Il suo Trattato ispirò il motto Totus tuus.', 'Dono totale'),
  'pt': ('São Luís Maria Grignion de Montfort', 'O missionário que ensinou a ir a Jesus por Maria', 'Hoje reza devagar um mistério do terço.', 'Senhor, que eu permaneça em ti, pela mão de Maria. Amém.', 'O seu Tratado inspirou o lema Totus tuus.', 'Entrega total'),
  'fr': ('Saint Louis-Marie Grignion de Montfort', 'Le missionnaire qui enseigna à aller à Jésus par Marie', 'Aujourd’hui, prie lentement une dizaine du chapelet.', 'Seigneur, que je demeure en toi, par la main de Marie. Amen.', 'Son Traité inspira la devise Totus tuus.', 'Don total'),
  'de': ('Heiliger Ludwig Maria Grignion von Montfort', 'Der Missionar, der lehrte, durch Maria zu Jesus zu gehen', 'Bete heute in Ruhe ein Gesätz des Rosenkranzes.', 'Herr, lass mich in dir bleiben, an Marias Hand. Amen.', 'Sein Traktat inspirierte das Motto Totus tuus.', 'Ganzhingabe'),
  'la': ('Sanctus Ludovicus Maria Grignion de Montfort', 'Ad Iesum per Mariam', 'Hodie mysterium rosarii ora.', 'Domine, fac ut maneam in te per Mariam. Amen.', 'Totus tuus.', 'Plena deditio')},
 'bookShort': ('Epistula ad Familiam Montfortanam', 'Ioannes Paulus II'),
 'names': {'la': 'Ludovicus Maria', 'es': 'Luis María', 'it': 'Luigi Maria', 'pt': 'Luís Maria', 'fr': 'Louis-Marie', 'en': 'Louis Marie', 'de': 'Ludwig Maria', 'pl': 'Ludwik Maria', 'tl': 'Luis Maria', 'sw': 'Luis Maria'},
 'feast': k('28 de abril', 'April 28', '28 aprile', '28 de abril', '28 avril', '28. April', 'IV Kalendas Maias'),
 'places': [
  {'lat': 48.1381, 'lon': -1.9558, 'year': '1673', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Montfort-sur-Meu, Bretaña', 'Su ciudad natal.'), ('en', 'Montfort-sur-Meu, Brittany', 'His birthplace.'), ('it', 'Montfort-sur-Meu', 'Città natale.'), ('pt', 'Montfort-sur-Meu', 'Cidade natal.'), ('fr', 'Montfort-sur-Meu', 'Ville natale.'), ('de', 'Montfort-sur-Meu', 'Geburtsort.'), ('la', 'Mons Fortis', 'Patria.')]}},
  {'lat': 46.9561, 'lon': -0.9497, 'year': '1716', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Saint-Laurent-sur-Sèvre', 'Donde partió a la casa del Padre y descansa.'), ('en', 'Saint-Laurent-sur-Sèvre', 'Where he went home to the Father and rests.'), ('it', 'Saint-Laurent-sur-Sèvre', 'Vi riposa.'), ('pt', 'Saint-Laurent-sur-Sèvre', 'Ali repousa.'), ('fr', 'Saint-Laurent-sur-Sèvre', 'Il y repose.'), ('de', 'Saint-Laurent-sur-Sèvre', 'Hier ruht er.'), ('la', 'S. Laurentius ad Separim', 'Hic quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Luis María', 'lead': '«Totus tuus», «todo tuyo», de Henryk Górecki, escrito para la visita de San Juan Pablo II a Polonia en 1987; «Salve Regina» de Tomás Luis de Victoria, y «Laetatus sum», «qué alegría cuando me dijeron: vamos a la casa del Señor», el salmo de hoy en las Vísperas de Monteverdi.'},
                'en': {'title': 'Music for Saint Louis Marie', 'lead': 'Henryk Górecki’s “Totus tuus,” “all yours,” written for Saint John Paul II’s visit to Poland in 1987; Tomás Luis de Victoria’s “Salve Regina”; and “Laetatus sum,” “I rejoiced when they said to me: let us go to the house of the Lord,” today’s psalm in Monteverdi’s Vespers.'}},
 'hymns': [
  {'title': 'Totus tuus · Górecki', 'lang': 'la', 'sub': k('Motete mariano, 1987', 'Marian motet, 1987', 'Mottetto mariano', 'Moteto mariano', 'Motet marial', 'Marienmotette', 'Motettum Marianum'),
   'note': k('«Todo tuyo, María»: el lema que San Juan Pablo II tomó de San Luis María.', '“All yours, Mary”: the motto Saint John Paul II took from Saint Louis Marie.', '', '', '', '', ''),
   'listen': [listen('Choir of New College, Oxford', 'choir', 'https://www.youtube.com/watch?v=UpYRrRxHWws')]},
  {'title': 'Salve Regina · Victoria', 'lang': 'la', 'sub': k('Antífona mariana', 'Marian antiphon', 'Antifona mariana', 'Antífona mariana', 'Antienne mariale', 'Marianische Antiphon', 'Antiphona Mariana'),
   'note': k('«Dios te salve, Reina y Madre»: para el santo que vivió todo por María.', '“Hail, holy Queen, Mother”: for the saint who lived everything through Mary.', '', '', '', '', ''),
   'listen': [listen('Ensemble Plus Ultra', 'polyphony', 'https://www.youtube.com/watch?v=UgFtpeqVaNY')]},
  {'title': 'Laetatus sum · Monteverdi', 'lang': 'la', 'sub': k('Salmo 121, de las Vísperas de 1610', 'Psalm 122, from the 1610 Vespers', 'Salmo 122', 'Salmo 122', 'Psaume 122', 'Psalm 122', 'Psalmus CXXI'),
   'note': k('El salmo de hoy: vamos alegres a la casa del Señor.', 'Today’s psalm: let us go rejoicing to the house of the Lord.', '', '', '', '', ''),
   'listen': [listen('Tenet Vocal Artists, The Green Mountain Project', 'choir', 'https://www.youtube.com/watch?v=GrVumyiZhuk')]}],
 'playlistLabel': k('San Luis María: escucha las tres piezas seguidas', 'Saint Louis Marie: play all three pieces', 'San Luigi Maria: ascolta tutti i brani', 'São Luís Maria: ouve todas as peças', 'Saint Louis-Marie : écoute les trois pièces', 'Hl. Ludwig Maria: alle Stücke anhören', 'S. Ludovicus Maria: omnia audi'),
 'bookDeep': {'links': [FM | {'lang': 'es'}, FMEN | {'lang': 'en'}],
  'es': {'title': 'Carta a la Familia monfortana', 'paras': [
   'San Juan Pablo II firmó esta carta el 8 de diciembre de 2003, dirigida a los religiosos y religiosas de la familia monfortiana, al cumplirse ciento sesenta años de la publicación del Tratado de la verdadera devoción.',
   'Cuenta que San Luis María escribió el Tratado hacia 1700, que el manuscrito estuvo olvidado durante más de un siglo, y que solo se publicó en 1843.',
   'El Papa recuerda que este libro lo ayudó mucho en su juventud, y que de él tomó su lema episcopal: Totus tuus, todo tuyo.',
   'Explica que la devoción que propone Montfort está centrada en Cristo: María no detiene a nadie en sí misma, sino que lleva a Jesús y, por él, a la Santísima Trinidad.',
   'Habla también de la consagración que propone el santo: una entrega libre y por amor, como la de María, que no disminuye a la persona sino que la hace verdaderamente libre.',
   'Cita la oración del santo: soy todo vuestro, y todo lo que tengo os pertenece, oh mi amable Jesús, por María vuestra santísima Madre.',
   'El texto está gratis en la página del Vaticano y se lee en quince minutos.']},
  'en': {'title': 'Letter to the Montfort Religious Family', 'paras': [
   'Saint John Paul II signed this letter on December 8, 2003, addressed to the men and women religious of the Montfort family, on the 160th anniversary of the publication of the Treatise on True Devotion.',
   'He recounts that Saint Louis Marie wrote the Treatise around 1700, that the manuscript lay forgotten for more than a century, and that it was only published in 1843.',
   'The Pope recalls that this book helped him greatly in his youth, and that from it he took his episcopal motto: Totus tuus, all yours.',
   'He explains that the devotion Montfort proposes is centered on Christ: Mary keeps no one for herself, but leads to Jesus and, through him, to the Most Holy Trinity.',
   'He also speaks of the consecration the saint proposes: a free gift of self out of love, like Mary’s, which does not diminish the person but makes them truly free.',
   'He quotes the saint’s prayer: I am all yours, and all that I have is yours, O my loving Jesus, through Mary your most holy Mother.',
   'The text is free on the Vatican website and takes fifteen minutes to read.']}}}

if __name__ == '__main__':
    build(D)
