import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 22 de marzo de 2027: Lunes Santo', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-22'}
VN = {'label': 'Vatican News · Santos del 22 de marzo: San Pablo de Narbona y Santa Lea', 'url': 'https://www.vaticannews.va/es/santos/03/22.html'}
JER = {'label': 'San Jerónimo · Carta 23, a Marcela, sobre Lea (New Advent, en inglés)', 'url': 'https://www.newadvent.org/fathers/3001023.htm'}
JEREN = {'label': 'Saint Jerome · Letter 23, to Marcella, on Lea (New Advent)', 'url': JER['url']}
IS = {'label': 'Isaías 42, el primer canto del Siervo (Biblia de Navarra, EWTN)', 'url': 'https://www.ewtn.com/es/biblia/38-isaias/42'}
ISEN = {'label': 'Isaiah 42, the first Servant song (New Advent Bible)', 'url': 'https://www.newadvent.org/bible/isa042.htm'}

AM = ('Señor Jesús, / seis días antes de la Pascua / fuiste a Betania, / a casa de tus amigos Lázaro, Marta y María. // '
      'Mientras Marta servía la mesa, / María tomó un perfume de nardo puro, muy caro, / ungió tus pies / y los secó con sus cabellos. / Y la casa entera se llenó del olor del perfume. // '
      'Judas se quejó del gasto, / pero tú la defendiste: / déjala, / porque ella entendió / lo que los demás todavía no veían. // '
      'Hoy Isaías nos presenta al Siervo de Dios: / no gritará, / no quebrará la caña cascada, / ni apagará la mecha que todavía humea. // '
      'Señor, / que en esta Semana Santa / te demos lo mejor de nosotros, / sin medir el gasto. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / el Señor es mi luz y mi salvación, / ¿a quién temeré? // '
      'Esta noche, / antes de dormir, / piensa en alguien que está cansado o desanimado, / como una mecha que apenas humea, / y pide a Jesús que lo cuide con ternura, / que no se apague, / que vuelva a encenderse con su luz. // '
      'Santa Lea, / humilde servidora de todas, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, six days before the Passover you went to Bethany, to the house of your friends Lazarus, Martha and Mary. While Martha served at table, Mary took a very costly perfume of pure nard, anointed your feet and dried them with her hair. And the whole house was filled with the fragrance. '
         'Judas complained of the waste, but you defended her: leave her alone, for she understood what the others did not yet see. Today Isaiah presents the Servant of God: he will not cry out, he will not break the bruised reed, nor quench the smouldering wick. Lord, this Holy Week, may we give you the best of ourselves, without counting the cost. Amen.')

D = {'date': '2027-03-22', 'slug': 'lunes-santo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Lunes Santo', 'title': 'La unción en Betania', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes Santo · Is 42,1-7; Sal 27; Jn 12,1-11 · El Martirologio recuerda a Santa Lea, viuda romana, y a San Pablo, primer obispo de Narbona',
  'virtue': 'El amor que no mide',
  'gesture': 'Hoy regala a Dios un rato de tu tiempo, sin mirar el reloj.',
  'life': ['El Lunes Santo la Iglesia lee el evangelio de la unción en Betania. Seis días antes de la Pascua, Jesús fue a casa de Lázaro, al que había resucitado. Le ofrecieron una cena; Marta servía, y Lázaro estaba a la mesa con él.',
           'María tomó una libra de perfume de nardo puro, muy caro, ungió los pies de Jesús y se los secó con sus cabellos, y la casa se llenó del olor del perfume. Judas protestó: ese perfume se podía haber vendido para dar el dinero a los pobres. El evangelista añade que no lo decía porque le importaran los pobres. Jesús respondió: déjala, lo guardaba para el día de mi sepultura.',
           'La primera lectura es el primer canto del Siervo del libro de Isaías: el elegido de Dios, sobre quien está su Espíritu, que no grita, que no quiebra la caña cascada ni apaga la mecha que humea, y que es luz de las naciones. Durante esta semana la Iglesia lee los cuatro cantos del Siervo.',
           'El Martirologio recuerda hoy a Santa Lea, una dama romana del siglo IV. San Jerónimo cuenta en una carta del año 384 que dejó una vida de lujo, se vistió con ropa sencilla, pasaba noches en oración y dirigía una comunidad de mujeres consagradas, a las que enseñaba más con el ejemplo que con palabras, considerándose servidora de todas.'],
  'facts': ['María ungió los pies de Jesús con perfume de nardo.', 'Esta semana se leen los cuatro cantos del Siervo de Isaías.', 'San Jerónimo escribió sobre Santa Lea en el año 384.'],
  'book': {'title': 'Los cantos del Siervo', 'author': 'Libro de Isaías, capítulos 42 a 53', 'quote': 'Mira a mi siervo, a quien sostengo, mi elegido, en quien se complace mi alma…', 'cite': 'Isaías 42,1', 'note': 'Los cuatro poemas de Isaías sobre el Siervo de Dios, que la Iglesia lee en la Semana Santa y que los cristianos reconocen cumplidos en Jesús.'},
  'sources': [EV, VN, JER, IS],
  'nameNote': '«Nardo» es una planta de las montañas del Himalaya; de su raíz se sacaba un perfume carísimo, que llegaba a Israel desde muy lejos.'},
 'en': {'name': 'Monday of Holy Week', 'title': 'The anointing at Bethany', 'prayer': PR_EN,
  'liturgy': 'Monday of Holy Week · Is 42:1-7; Ps 27; Jn 12:1-11 · The Martyrology remembers Saint Lea, Roman widow, and Saint Paul, first bishop of Narbonne',
  'virtue': 'Love that does not count the cost',
  'gesture': 'Today give God some of your time, without looking at the clock.',
  'life': ['On Monday of Holy Week the Church reads the Gospel of the anointing at Bethany. Six days before the Passover, Jesus went to the house of Lazarus, whom he had raised. They gave a dinner for him; Martha served, and Lazarus was at table with him.',
           'Mary took a pound of costly perfume of pure nard, anointed Jesus’ feet and dried them with her hair, and the house was filled with the fragrance. Judas protested that the perfume could have been sold and the money given to the poor. The evangelist adds that he did not say this because he cared for the poor. Jesus answered: leave her alone, she kept it for the day of my burial.',
           'The first reading is the first Servant song of the book of Isaiah: God’s chosen one, on whom his Spirit rests, who does not cry out, who does not break the bruised reed nor quench the smouldering wick, and who is a light to the nations. During this week the Church reads the four Servant songs.',
           'The Martyrology today remembers Saint Lea, a Roman lady of the fourth century. Saint Jerome tells in a letter of 384 that she left a life of luxury, dressed in plain clothes, spent nights in prayer and led a community of consecrated women, whom she taught more by example than by words, regarding herself as the servant of all.'],
  'facts': ['Mary anointed Jesus’ feet with perfume of nard.', 'This week the four Servant songs of Isaiah are read.', 'Saint Jerome wrote about Saint Lea in 384.'],
  'book': {'title': 'The Servant Songs', 'author': 'Book of Isaiah, chapters 42 to 53', 'quote': '', 'cite': '', 'note': 'Isaiah’s four poems about the Servant of God, read by the Church in Holy Week, which Christians recognize as fulfilled in Jesus.'},
  'sources': [JEREN, ISEN],
  'nameNote': '“Nard” is a plant of the Himalayan mountains; from its root a very costly perfume was made, which reached Israel from far away.'},
 'short': {
  'it': ('Lunedì Santo', 'L’unzione a Betania', 'Oggi regala a Dio un po’ del tuo tempo, senza guardare l’orologio.', 'Signore, insegnaci ad amare senza misura. Amen.', 'Maria unge i piedi di Gesù con il nardo.', 'L’amore che non misura'),
  'pt': ('Segunda-feira Santa', 'A unção em Betânia', 'Hoje oferece a Deus um pouco do teu tempo, sem olhar o relógio.', 'Senhor, ensina-nos a amar sem medida. Amém.', 'Maria unge os pés de Jesus com nardo.', 'O amor que não mede'),
  'fr': ('Lundi saint', 'L’onction à Béthanie', 'Aujourd’hui, offre à Dieu un peu de ton temps, sans regarder l’heure.', 'Seigneur, apprends-nous à aimer sans mesure. Amen.', 'Marie oint les pieds de Jésus avec du nard.', 'L’amour qui ne compte pas'),
  'de': ('Montag der Karwoche', 'Die Salbung in Betanien', 'Schenke Gott heute Zeit, ohne auf die Uhr zu sehen.', 'Herr, lehre uns lieben ohne Maß. Amen.', 'Maria salbt die Füße Jesu mit Narde.', 'Liebe ohne Maß'),
  'la': ('Feria II Hebdomadae Sanctae', 'Unctio in Bethania', 'Hodie Deo tempus dona.', 'Domine, doce nos amare sine mensura. Amen.', 'Maria pedes Iesu nardo unxit.', 'Amor sine mensura')},
 'bookShort': ('Carmina Servi', 'Isaias'),
 'namesTitle': {'es': 'Qué significa «nardo»', 'la': 'Quid significet «nardus»', 'en': 'What “nard” means', 'it': 'Che cosa significa «nardo»', 'pt': 'O que significa «nardo»', 'fr': 'Ce que signifie « nard »', 'de': 'Was „Narde“ bedeutet', 'pl': 'Co znaczy „nard”', 'tl': 'Ano ang kahulugan ng «nardo»', 'sw': 'Maana ya «nardo»'},
 'names': {'la': 'Nardus', 'es': 'Nardo', 'it': 'Nardo', 'pt': 'Nardo', 'fr': 'Nard', 'en': 'Nard', 'de': 'Narde', 'pl': 'Nard', 'tl': 'Nardo', 'sw': 'Nardo'},
 'feast': k('Lunes Santo, 22 de marzo de 2027', 'Monday of Holy Week, March 22, 2027', 'Lunedì Santo, 22 marzo 2027', 'Segunda-feira Santa, 22 de março de 2027', 'Lundi saint, 22 mars 2027', 'Montag der Karwoche, 22. März 2027', 'Feria II Hebdomadae Sanctae'),
 'places': [
  {'lat': 31.7710, 'lon': 35.2610, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Betania', 'La casa de Lázaro, Marta y María.'), ('en', 'Bethany', 'The house of Lazarus, Martha and Mary.'), ('it', 'Betania', 'La casa di Lazzaro, Marta e Maria.'), ('pt', 'Betânia', 'A casa de Lázaro, Marta e Maria.'), ('fr', 'Béthanie', 'La maison de Lazare, Marthe et Marie.'), ('de', 'Betanien', 'Das Haus von Lazarus, Marta und Maria.'), ('la', 'Bethania', 'Domus Lazari.')]}},
  {'lat': 41.9028, 'lon': 12.4964, 'year': '384', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Santa Lea, según San Jerónimo.'), ('en', 'Rome', 'Saint Lea, according to Saint Jerome.'), ('it', 'Roma', 'Santa Lea.'), ('pt', 'Roma', 'Santa Lea.'), ('fr', 'Rome', 'Sainte Léa.'), ('de', 'Rom', 'Heilige Lea.'), ('la', 'Roma', 'Sancta Lea.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Lunes Santo', 'lead': 'El aria «Buß und Reu», que Bach escribió en su Pasión según San Mateo justo después de la unción en Betania; el salmo de hoy, «El Señor es mi luz», en la música de John Rutter, y «He was despised», del Mesías de Händel, sobre el último canto del Siervo de Isaías.'},
                'en': {'title': 'Music for Monday of Holy Week', 'lead': 'The aria “Buß und Reu,” which Bach wrote in his Saint Matthew Passion right after the anointing at Bethany; today’s psalm, “The Lord is my light,” set by John Rutter; and “He was despised,” from Handel’s Messiah, on Isaiah’s last Servant song.'}},
 'hymns': [
  {'title': 'Buß und Reu · Bach', 'lang': 'de', 'sub': k('Pasión según San Mateo, BWV 244', 'Saint Matthew Passion, BWV 244', 'Passione secondo Matteo', 'Paixão segundo São Mateus', 'Passion selon saint Matthieu', 'Matthäus-Passion', 'Passio secundum Matthaeum'),
   'note': k('«Arrepentimiento y dolor desgarran el corazón»: las lágrimas que quieren ser perfume para Jesús, como el de la mujer de Betania.', '“Penitence and sorrow tear the sinful heart in two”: tears that wish to be perfume for Jesus, like that of the woman at Bethany.', '', '', '', '', ''),
   'listen': [listen('Gustav Leonhardt', 'orchestra', 'https://www.youtube.com/watch?v=EQuy0NQVgKQ')]},
  {'title': 'The Lord is my light · Rutter', 'lang': 'en', 'sub': k('Salmo 27', 'Psalm 27', 'Salmo 27', 'Salmo 27', 'Psaume 27', 'Psalm 27', 'Psalmus XXVI'),
   'note': k('«El Señor es mi luz y mi salvación, ¿a quién temeré?»: el salmo responsorial de hoy.', '“The Lord is my light and my salvation; whom then shall I fear?”: today’s responsorial psalm.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=1KXsmd4a2Bs')]},
  {'title': 'He was despised · Händel', 'lang': 'en', 'sub': k('El Mesías: Isaías 53', 'Messiah: Isaiah 53', 'Il Messia: Isaia 53', 'O Messias: Isaías 53', 'Le Messie : Isaïe 53', 'Der Messias: Jesaja 53', 'Messias'),
   'note': k('«Fue despreciado y rechazado, varón de dolores»: el Siervo de Isaías que los cristianos reconocen en Jesús.', '“He was despised and rejected, a man of sorrows”: Isaiah’s Servant, whom Christians recognize in Jesus.', '', '', '', '', ''),
   'listen': [listen('Jakub Józef Orliński', 'voice', 'https://www.youtube.com/watch?v=pzeZsDfoLXU')]}],
 'playlistLabel': k('Lunes Santo: escucha las tres piezas seguidas', 'Monday of Holy Week: play all three pieces', 'Lunedì Santo: ascolta tutti i brani', 'Segunda-feira Santa: ouve todas as peças', 'Lundi saint : écoute les trois pièces', 'Montag der Karwoche: alle Stücke anhören', 'Feria II: omnia audi'),
 'bookDeep': {'links': [IS | {'lang': 'es'}, ISEN | {'lang': 'en'}],
  'es': {'title': 'Los cuatro cantos del Siervo de Isaías', 'paras': [
   'En la segunda parte del libro de Isaías hay cuatro poemas sobre un misterioso «Siervo del Señor». La Iglesia los lee en la Semana Santa, porque los cristianos, desde el principio, reconocieron en ese Siervo a Jesús.',
   'El primer canto, en el capítulo 42, se lee hoy. Dios presenta a su elegido: ha puesto sobre él su Espíritu, no gritará ni alzará la voz por las calles, no quebrará la caña cascada ni apagará la mecha que todavía humea, y será luz de las naciones.',
   'El segundo canto, en el capítulo 49, se lee mañana. Es el mismo Siervo quien habla: el Señor lo llamó desde el seno materno, hizo de su boca una espada afilada, y lo convirtió en luz de las naciones para que la salvación llegue hasta los confines de la tierra.',
   'El tercer canto, en el capítulo 50, se lee el Domingo de Ramos y el Miércoles Santo. El Siervo escucha cada mañana como un discípulo, y no se resiste: ofrece la espalda a los que lo golpean y no esconde el rostro, porque sabe que el Señor lo ayuda.',
   'El cuarto canto, que va del final del capítulo 52 al capítulo 53, se lee el Viernes Santo. Es el más conocido: el Siervo, despreciado y rechazado, varón de dolores, cargó con nuestros sufrimientos, y por sus heridas hemos sido curados.',
   'Leídos juntos, los cuatro cantos son como un retrato de Jesús escrito siglos antes. Son una buena lectura para esta semana, un canto cada día.',
   'Los cuatro están en la Biblia, gratis en internet; el enlace lleva al primero, en la Biblia de Navarra.']},
  'en': {'title': 'The four Servant songs of Isaiah', 'paras': [
   'In the second part of the book of Isaiah there are four poems about a mysterious “Servant of the Lord.” The Church reads them in Holy Week, because Christians, from the beginning, recognized Jesus in that Servant.',
   'The first song, in chapter 42, is read today. God presents his chosen one: he has put his Spirit upon him, he will not cry out or raise his voice in the streets, he will not break the bruised reed nor quench the smouldering wick, and he will be a light to the nations.',
   'The second song, in chapter 49, is read tomorrow. The Servant himself speaks: the Lord called him from his mother’s womb, made his mouth like a sharp sword, and made him a light to the nations so that salvation may reach the ends of the earth.',
   'The third song, in chapter 50, is read on Palm Sunday and Wednesday of Holy Week. The Servant listens every morning like a disciple and does not resist: he offers his back to those who strike him and does not hide his face, because he knows the Lord helps him.',
   'The fourth song, from the end of chapter 52 to chapter 53, is read on Good Friday. It is the best known: the Servant, despised and rejected, a man of sorrows, bore our sufferings, and by his wounds we are healed.',
   'Read together, the four songs are like a portrait of Jesus written centuries before. They make good reading for this week, one song a day.',
   'All four are in the Bible, free online; the link leads to the first, in the New Advent Bible.']}}}

if __name__ == '__main__':
    build(D)
