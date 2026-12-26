import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 6 de febrero de 2027: San Pablo Miki y compañeros', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-06'}
CE = {'label': 'Catholic Encyclopedia · Japanese Martyrs (New Advent)', 'url': 'https://www.newadvent.org/cathen/09744a.htm'}
FR = {'label': 'Francisco · Homenaje a los santos mártires en el Monumento de Nishizaka, Nagasaki, 24 de noviembre de 2019 (vatican.va)', 'url': 'https://press.vatican.va/content/francesco/es/speeches/2019/november/documents/papa-francesco_20191124_omaggio-santimartiri-nagasaki.html'}
FREN = {'label': 'Francis · Homage to the holy martyrs at the Nishizaka Monument, Nagasaki, November 24, 2019 (press.vatican.va)', 'url': 'https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2019/11/24/191124c.html'}

AM = ('Santos Pablo Miki y compañeros, / mártires de Japón, / hace más de cuatrocientos años / fueron crucificados en una colina de Nagasaki. // '
      'Eran veintiséis: / misioneros franciscanos venidos de lejos / y cristianos japoneses, / catequistas, / jóvenes / y hasta dos muchachos casi niños. // '
      'Pablo Miki, / jesuita japonés, / predicó a Cristo desde la cruz / y perdonó a los que lo condenaban. // '
      'Hoy el Evangelio dice / que Jesús tuvo compasión de la gente, / porque andaban como ovejas sin pastor. // '
      'Señor, / buen pastor, / cuida a los cristianos que hoy son perseguidos. / Danos una fe que no se avergüence / y un corazón que sepa perdonar. / Bendice también a la Iglesia de Japón, / pequeña y fiel. // '
      'Santa María, / reina de los mártires, / ruega por nosotros. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Durante más de dos siglos, / en Japón, / muchos cristianos guardaron la fe en secreto, / sin sacerdotes, / rezando en voz baja en sus casas. // '
      'Esta noche reza por los cristianos / que hoy no pueden vivir su fe en libertad. // '
      'Y dile a Jesús, / el buen pastor, / que te lleve a descansar con él / en un lugar tranquilo. // '
      'Santos mártires de Japón, / rueguen por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saints Paul Miki and companions, martyrs of Japan, more than four hundred years ago you were crucified on a hill in Nagasaki. You were twenty-six: Franciscan missionaries from far away and Japanese Christians, catechists, young people and even two boys who were almost children. '
         'Paul Miki, a Japanese Jesuit, preached Christ from the cross and forgave those who condemned him. Today the Gospel says Jesus had compassion on the crowd, because they were like sheep without a shepherd. '
         'Lord, good shepherd, care for the Christians who are persecuted today. Give us a faith that is not ashamed and a heart that knows how to forgive. Bless also the Church in Japan, small and faithful. Holy Mary, queen of martyrs, pray for us. Amen.')

D = {'date': '2027-02-06', 'slug': 'san-pablo-miki-y-companeros', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Pablo Miki y compañeros', 'title': 'Mártires de Japón', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de San Pablo Miki y compañeros, mártires · Heb 13,15-17.20-21; Sal 23; Mc 6,30-34',
  'virtue': 'El perdón hasta el final',
  'gesture': 'Hoy reza por los cristianos perseguidos y perdona una ofensa.',
  'life': ['El cristianismo llegó a Japón en 1549 con San Francisco Javier, y en pocos años miles de japoneses se bautizaron. Pero a fines del siglo XVI el poder cambió de actitud. En Miyako, la actual Kioto, y en Osaka se hicieron listas de cristianos, y un grupo fue llevado a pie hasta Nagasaki.',
           'El 5 de febrero de 1597, en una colina de Nagasaki, fueron crucificados veintiséis cristianos. Seis eran misioneros franciscanos, entre ellos San Pedro Bautista, y los otros veinte eran japoneses: catequistas, laicos y jóvenes, entre ellos un muchacho de trece años y otro de doce.',
           'Uno de ellos era Pablo Miki, un japonés de la Compañía de Jesús, gran predicador. Según el relato de un testigo que la Iglesia lee hoy en el Oficio, desde la cruz habló a la gente de Cristo y dijo que perdonaba de corazón a quienes los condenaban.',
           'Después vinieron más de dos siglos de persecución, y muchos cristianos japoneses guardaron la fe en secreto, sin sacerdotes. Pío IX canonizó a los veintiséis mártires en 1862. En 2019 el papa Francisco rezó en el monumento de Nishizaka, en la misma colina, y dijo que aquel lugar es ante todo un monumento que anuncia la Pascua.'],
  'facts': ['Fueron crucificados en Nagasaki el 5 de febrero de 1597.', 'Eran veintiséis: seis misioneros franciscanos y veinte japoneses, entre ellos dos muchachos.', 'El papa Francisco rezó en su monumento de Nishizaka en 2019.'],
  'book': {'title': 'Homenaje a los mártires en Nishizaka', 'author': 'Papa Francisco, Nagasaki, 2019', 'quote': 'Este lugar es ante todo un monumento que anuncia la Pascua.', 'cite': 'Francisco, Nagasaki, 24 de noviembre de 2019', 'note': 'Las palabras del papa Francisco en la colina donde dieron la vida los mártires, sobre la vida que nace de su testimonio.'},
  'sources': [EV, CE, FR],
  'nameNote': '«Pablo» viene del latín Paulus, «pequeño». Miki era su apellido japonés.'},
 'en': {'name': 'Saint Paul Miki and companions', 'title': 'Martyrs of Japan', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saint Paul Miki and companions, martyrs · Heb 13:15-17, 20-21; Ps 23; Mk 6:30-34',
  'virtue': 'Forgiveness to the end',
  'gesture': 'Today pray for persecuted Christians and forgive an offense from your heart.',
  'life': ['Christianity reached Japan in 1549 with Saint Francis Xavier, and within a few years thousands of Japanese were baptized. But at the end of the sixteenth century those in power changed course. In Miyako, today’s Kyoto, and in Osaka lists of Christians were drawn up, and a group was marched on foot to Nagasaki.',
           'On February 5, 1597, on a hill in Nagasaki, twenty-six Christians were crucified. Six were Franciscan missionaries, among them Saint Peter Baptist, and the other twenty were Japanese: catechists, lay people and young people, among them a boy of thirteen and another of twelve.',
           'One of them was Paul Miki, a Japanese member of the Society of Jesus and a great preacher. According to an eyewitness account the Church reads today in the Office, from the cross he spoke to the people about Christ and said he forgave from his heart those who condemned them.',
           'More than two centuries of persecution followed, and many Japanese Christians kept the faith in secret, without priests. Pius IX canonized the twenty-six martyrs in 1862. In 2019 Pope Francis prayed at the Nishizaka monument, on the same hill, and said that the place is above all a monument proclaiming Easter.'],
  'facts': ['They were crucified at Nagasaki on February 5, 1597.', 'They were twenty-six: six Franciscan missionaries and twenty Japanese, among them two boys.', 'Pope Francis prayed at their Nishizaka monument in 2019.'],
  'book': {'title': 'Homage to the martyrs at Nishizaka', 'author': 'Pope Francis, Nagasaki, 2019', 'quote': '', 'cite': '', 'note': 'Pope Francis’s words on the hill where the martyrs gave their lives, about the life that springs from their witness.'},
  'sources': [CE, FREN],
  'nameNote': '“Paul” comes from the Latin Paulus, “small.” Miki was his Japanese family name.'},
 'short': {
  'it': ('San Paolo Miki e compagni', 'Martiri del Giappone', 'Oggi prega per i cristiani perseguitati.', 'Santi martiri del Giappone, pregate per noi. Amen.', 'Ventisei cristiani crocifissi a Nagasaki nel 1597.', 'Il perdono fino alla fine'),
  'pt': ('São Paulo Miki e companheiros', 'Mártires do Japão', 'Hoje reza pelos cristãos perseguidos.', 'Santos mártires do Japão, rogai por nós. Amém.', 'Vinte e seis cristãos crucificados em Nagasáqui em 1597.', 'O perdão até ao fim'),
  'fr': ('Saint Paul Miki et ses compagnons', 'Martyrs du Japon', 'Aujourd’hui, prie pour les chrétiens persécutés.', 'Saints martyrs du Japon, priez pour nous. Amen.', 'Vingt-six chrétiens crucifiés à Nagasaki en 1597.', 'Le pardon jusqu’au bout'),
  'de': ('Heiliger Paul Miki und Gefährten', 'Märtyrer von Japan', 'Bete heute für verfolgte Christen.', 'Heilige Märtyrer Japans, bittet für uns. Amen.', 'Sechsundzwanzig Christen, 1597 in Nagasaki gekreuzigt.', 'Vergebung bis zuletzt'),
  'la': ('Sanctus Paulus Miki et socii', 'Martyres Iaponiae', 'Hodie ora pro Christianis qui persecutionem patiuntur.', 'Sancti martyres Iaponiae, orate pro nobis. Amen.', 'Viginti sex Christiani Nagasakii crucifixi.', 'Venia usque ad finem')},
 'bookShort': ('Allocutio Nagasakiensis', 'Franciscus'),
 'names': {'la': 'Paulus', 'es': 'Pablo', 'it': 'Paolo', 'pt': 'Paulo', 'fr': 'Paul', 'en': 'Paul', 'de': 'Paul', 'pl': 'Paweł', 'tl': 'Pablo', 'sw': 'Paulo'},
 'feast': k('6 de febrero', 'February 6', '6 febbraio', '6 de fevereiro', '6 février', '6. Februar', 'Die VI Februarii'),
 'places': [
  {'lat': 35.0116, 'lon': 135.7681, 'year': '1596', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Kioto (Miyako)', 'Comienza el camino hacia Nagasaki.'), ('en', 'Kyoto (Miyako)', 'The journey to Nagasaki begins.'), ('it', 'Kyoto (Miyako)', 'Inizia il cammino verso Nagasaki.'), ('pt', 'Quioto (Miyako)', 'Começa o caminho para Nagasáqui.'), ('fr', 'Kyoto (Miyako)', 'Début du chemin vers Nagasaki.'), ('de', 'Kyoto (Miyako)', 'Beginn des Weges nach Nagasaki.'), ('la', 'Meacum', 'Iter incipit.')]}},
  {'lat': 32.7528, 'lon': 129.8735, 'year': '1597', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nagasaki (colina de Nishizaka)', 'Veintiséis mártires crucificados.'), ('en', 'Nagasaki (Nishizaka hill)', 'Twenty-six martyrs crucified.'), ('it', 'Nagasaki (collina di Nishizaka)', 'Ventisei martiri crocifissi.'), ('pt', 'Nagasáqui (colina de Nishizaka)', 'Vinte e seis mártires crucificados.'), ('fr', 'Nagasaki (colline de Nishizaka)', 'Vingt-six martyrs crucifiés.'), ('de', 'Nagasaki (Nishizaka-Hügel)', 'Sechsundzwanzig Märtyrer gekreuzigt.'), ('la', 'Nagasakium', 'Martyres crucifixi.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los mártires de Japón', 'lead': 'Una «orashio», la oración cantada que los cristianos escondidos de la isla de Ikitsuki guardaron durante siglos; el himno de los mártires, «Por los méritos de los santos»; y el salmo 23 del día, «El Señor es mi pastor».'},
                'en': {'title': 'Music for the martyrs of Japan', 'lead': 'An “orashio,” the sung prayer the hidden Christians of Ikitsuki island kept for centuries; the hymn of martyrs, “Sanctorum meritis”; and the day’s Psalm 23, “The Lord’s my shepherd.”'}},
 'hymns': [
  {'title': 'Orashio de Ikitsuki', 'lang': 'ja', 'sub': k('Oración cantada de los cristianos escondidos de Japón', 'Sung prayer of Japan’s hidden Christians', 'Preghiera cantata dei cristiani nascosti', 'Oração cantada dos cristãos escondidos', 'Prière chantée des chrétiens cachés', 'Gesungenes Gebet der verborgenen Christen', 'Oratio cantata'),
   'note': k('«Orashio» viene del latín oratio, «oración». Los cristianos escondidos de Ikitsuki la transmitieron de padres a hijos, sin sacerdotes, durante más de dos siglos.', '“Orashio” comes from the Latin oratio, “prayer.” The hidden Christians of Ikitsuki passed it from parents to children, without priests, for more than two centuries.', '', '', '', '', ''),
   'listen': [listen('Cristianos de Ikitsuki, grabación de Hiroyasu Iwata', 'voice', 'https://www.youtube.com/watch?v=-oS9wR67mDE')]},
  {'title': 'Sanctorum meritis', 'lang': 'la', 'sub': k('Himno gregoriano de varios mártires', 'Gregorian hymn for several martyrs', 'Inno per più martiri', 'Hino de vários mártires', 'Hymne de plusieurs martyrs', 'Hymnus für mehrere Märtyrer', 'Hymnus'),
   'note': k('«Por los méritos de los santos cantemos sus alegrías»: el himno que la Iglesia canta en la fiesta de varios mártires.', '“Let us sing the joys of the saints for their merits”: the hymn the Church sings on the feast of several martyrs.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=q27h0GZ_Xu0')]},
  {'title': 'The Lord’s my shepherd (Crimond)', 'lang': 'en', 'sub': k('Salmo 23', 'Psalm 23', 'Salmo 23', 'Salmo 23', 'Psaume 23', 'Psalm 23', 'Psalmus XXII'),
   'note': k('El salmo responsorial de hoy, «El Señor es mi pastor, nada me falta», cantado por el coro de la catedral metropolitana de Liverpool.', 'Today’s responsorial psalm, “The Lord is my shepherd, I shall not want,” sung by the Choir of Liverpool Metropolitan Cathedral.', '', '', '', '', ''),
   'listen': [listen('Coro de la catedral metropolitana de Liverpool', 'choir', 'https://www.youtube.com/watch?v=6BL2cgLFtoM')]}],
 'playlistLabel': k('Mártires de Japón: escucha las tres piezas seguidas', 'Martyrs of Japan: play all three pieces', 'Martiri del Giappone: ascolta tutti i brani', 'Mártires do Japão: ouve todas as peças', 'Martyrs du Japon : écoute les trois pièces', 'Märtyrer Japans: alle Stücke anhören', 'Martyres Iaponiae: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Homenaje a los mártires en Nishizaka', 'paras': [
   'El 24 de noviembre de 2019, durante su viaje a Japón, el papa Francisco subió a la colina de Nishizaka, en Nagasaki, donde se levanta el monumento a San Pablo Miki y sus compañeros.',
   'Empieza recordando que llegó allí como peregrino, para rezar y confirmar en la fe a los cristianos de Japón. Y dice que aquel lugar, más que de muerte, habla de vida.',
   'Su frase central es esta: el lugar es ante todo un monumento que anuncia la Pascua. La sangre de los mártires se volvió semilla de vida nueva, y la fe que querían apagar siguió viva.',
   'Recuerda también que estos mártires inspiraron después a otros misioneros, y pide a la Iglesia de Japón que guarde viva su memoria como fuente de misión, no como un recuerdo del pasado.',
   'Al final pide por la libertad religiosa en todo el mundo y por los cristianos que hoy sufren persecución. Y añade una frase que vale para cualquiera: no estamos llamados a la muerte, sino a una vida en plenitud.',
   'Para nosotros queda una tarea sencilla: rezar por los cristianos perseguidos y aprender de Pablo Miki a perdonar.',
   'El texto es breve y está gratis en la página del Vaticano. Se lee en diez minutos.']},
  'en': {'title': 'Homage to the martyrs at Nishizaka', 'paras': [
   'On November 24, 2019, during his journey to Japan, Pope Francis climbed Nishizaka hill in Nagasaki, where the monument to Saint Paul Miki and his companions stands.',
   'He begins by recalling that he came as a pilgrim, to pray and to confirm the Christians of Japan in their faith. And he says the place speaks less of death than of life.',
   'His central sentence is this: the place is above all a monument proclaiming Easter. The blood of the martyrs became the seed of new life, and the faith they wanted to extinguish lived on.',
   'He also recalls that these martyrs later inspired other missionaries, and asks the Church in Japan to keep their memory alive as a source of mission, not as a memory of the past.',
   'At the end he prays for religious freedom throughout the world and for Christians who suffer persecution today. And he adds a sentence for everyone: we are not called to death, but to the fullness of life.',
   'For us there remains a simple task: to pray for persecuted Christians and to learn from Paul Miki how to forgive.',
   'The text is short and free on the Vatican press office website. It takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
