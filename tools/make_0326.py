import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 26 de marzo de 2027: Viernes Santo de la Pasión del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-26'}
VC = {'label': 'EWTN · Vía Crucis, oración tradicional de las catorce estaciones', 'url': 'https://www.ewtn.com/es/oracion/via-crucis'}
VCEN = {'label': 'St. Alphonsus Liguori’s Way of the Cross (National Shrine of the Divine Mercy)', 'url': 'https://www.shrineofdivinemercy.org/node/77'}

AM = ('Señor Jesús, / hoy es Viernes Santo. / Te arrestaron en el huerto, / te llevaron ante Anás y Caifás, / y Pedro, junto al fuego, / dijo tres veces que no te conocía. // '
      'Pilato te preguntó: / ¿eres tú el rey de los judíos? / Y tú respondiste: / mi reino no es de este mundo. / Te coronaron de espinas, / cargaste con la cruz / y te crucificaron en el Calvario. // '
      'Junto a la cruz estaba tu madre. / Le dijiste: mujer, ahí tienes a tu hijo. / Y al discípulo: ahí tienes a tu madre. / Después dijiste: todo está cumplido, / e inclinando la cabeza, / entregaste el espíritu. // '
      'Te adoramos, oh Cristo, y te bendecimos, / porque por tu santa cruz redimiste al mundo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy reza con Jesús en la cruz: / Padre, en tus manos encomiendo mi espíritu. // '
      'Esta noche, / antes de dormir, / mira despacio una cruz, / dale un beso, / y entrégale tus dolores y los de quienes sufren. / Hoy no hay misa en ninguna iglesia del mundo: / la Iglesia acompaña a Jesús en silencio. // '
      'María, madre dolorosa, / quédate con nosotros / en esta noche de silencio. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today is Good Friday. They arrested you in the garden, took you before Annas and Caiaphas, and Peter, by the fire, said three times that he did not know you. Pilate asked you: are you the king of the Jews? And you answered: my kingdom is not of this world. They crowned you with thorns, you carried the cross, and they crucified you on Calvary. '
         'Beside the cross stood your mother. You said to her: woman, behold your son. And to the disciple: behold your mother. Then you said: it is finished, and bowing your head, you gave up your spirit. We adore you, O Christ, and we bless you, because by your holy cross you have redeemed the world. Amen.')

D = {'date': '2027-03-26', 'slug': 'viernes-santo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Viernes Santo', 'title': 'La Pasión del Señor', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes Santo de la Pasión del Señor · Is 52,13–53,12; Sal 31; Heb 4,14-16; 5,7-9; Jn 18,1–19,42 · Día de ayuno y abstinencia',
  'virtue': 'Permanecer junto a la cruz',
  'gesture': 'Hoy reza el Vía Crucis, en tu parroquia o en tu casa.',
  'life': ['El Viernes Santo es el segundo día del Triduo pascual. Es el único día del año en que no se celebra la misa en ninguna parte del mundo. Por la tarde, a la hora en que Jesús fue crucificado, la Iglesia se reúne para la celebración de la Pasión del Señor. Es día de ayuno y abstinencia.',
           'La celebración empieza en silencio: el sacerdote se postra en el suelo ante el altar desnudo. Se lee el cuarto canto del Siervo de Isaías, varón de dolores que cargó con nuestros sufrimientos, y la pasión según San Juan, desde el arresto en el huerto hasta la sepultura en un sepulcro nuevo.',
           'Después vienen la gran oración universal, por la Iglesia, el papa, los que no creen, los gobernantes y los que sufren, y la adoración de la cruz: se presenta la cruz al pueblo con las palabras «mirad el árbol de la cruz, donde estuvo clavada la salvación del mundo», y cada fiel se acerca a besarla. Al final se comulga con las hostias consagradas el Jueves Santo.',
           'En la pasión de Juan, Jesús es rey: responde a Pilato que su reino no es de este mundo, entrega a su madre al discípulo amado, dice «todo está cumplido» y, inclinando la cabeza, entrega el espíritu. Un soldado le atraviesa el costado, y brota sangre y agua.'],
  'facts': ['Es el único día del año sin misa en todo el mundo.', 'Se lee la pasión según San Juan.', 'Los fieles adoran y besan la cruz.'],
  'book': {'title': 'El Vía Crucis', 'author': 'Oración tradicional de la Iglesia', 'quote': 'Te adoramos, oh Cristo, y te bendecimos, porque por tu santa cruz redimiste al mundo.', 'cite': 'Versículo de cada estación', 'note': 'El camino de la cruz en catorce estaciones, desde la condena de Jesús hasta su sepultura, que los cristianos rezan sobre todo en Cuaresma y el Viernes Santo.'},
  'sources': [EV, VC],
  'nameNote': '«Calvario» viene del latín calvaria, «calavera», traducción del arameo Gólgota, el nombre del lugar.'},
 'en': {'name': 'Good Friday', 'title': 'The Passion of the Lord', 'prayer': PR_EN,
  'liturgy': 'Good Friday of the Passion of the Lord · Is 52:13–53:12; Ps 31; Heb 4:14-16; 5:7-9; Jn 18:1–19:42 · Day of fasting and abstinence',
  'virtue': 'Standing by the cross',
  'gesture': 'Today pray the Way of the Cross, in your parish or at home.',
  'life': ['Good Friday is the second day of the Easter Triduum. It is the only day of the year on which Mass is not celebrated anywhere in the world. In the afternoon, at the hour Jesus was crucified, the Church gathers for the celebration of the Passion of the Lord. It is a day of fasting and abstinence.',
           'The celebration begins in silence: the priest lies prostrate before the bare altar. The fourth Servant song of Isaiah is read, the man of sorrows who bore our sufferings, and the passion according to Saint John, from the arrest in the garden to the burial in a new tomb.',
           'Then come the great universal prayer, for the Church, the Pope, those who do not believe, those in government and those who suffer, and the adoration of the cross: the cross is shown to the people with the words “behold the wood of the cross, on which hung the salvation of the world,” and each of the faithful comes forward to kiss it. At the end, communion is given with hosts consecrated on Holy Thursday.',
           'In John’s passion, Jesus is king: he answers Pilate that his kingdom is not of this world, entrusts his mother to the beloved disciple, says “it is finished” and, bowing his head, gives up his spirit. A soldier pierces his side, and blood and water flow out.'],
  'facts': ['It is the only day of the year without Mass anywhere in the world.', 'The passion according to Saint John is read.', 'The faithful adore and kiss the cross.'],
  'book': {'title': 'The Way of the Cross', 'author': 'Traditional prayer of the Church; the English text linked is Saint Alphonsus Liguori’s', 'quote': '', 'cite': '', 'note': 'The way of the cross in fourteen stations, from Jesus’ condemnation to his burial, prayed by Christians above all in Lent and on Good Friday.'},
  'sources': [VCEN],
  'nameNote': '“Calvary” comes from the Latin calvaria, “skull,” translating the Aramaic Golgotha, the name of the place.'},
 'short': {
  'it': ('Venerdì Santo', 'La Passione del Signore', 'Oggi prega la Via Crucis, in parrocchia o a casa.', 'Ti adoriamo, o Cristo, e ti benediciamo. Amen.', 'Gesù sulla croce: tutto è compiuto.', 'Restare accanto alla croce'),
  'pt': ('Sexta-feira Santa', 'A Paixão do Senhor', 'Hoje reza a Via-Sacra, na paróquia ou em casa.', 'Nós vos adoramos, Senhor Jesus Cristo, e vos bendizemos. Amém.', 'Jesus na cruz: tudo está consumado.', 'Ficar junto à cruz'),
  'fr': ('Vendredi saint', 'La Passion du Seigneur', 'Aujourd’hui, prie le chemin de croix, à la paroisse ou chez toi.', 'Nous t’adorons, ô Christ, et nous te bénissons. Amen.', 'Jésus en croix : tout est accompli.', 'Rester près de la croix'),
  'de': ('Karfreitag', 'Vom Leiden des Herrn', 'Bete heute den Kreuzweg, in der Pfarrei oder zu Hause.', 'Wir beten dich an, Herr Jesus Christus, und preisen dich. Amen.', 'Jesus am Kreuz: Es ist vollbracht.', 'Beim Kreuz bleiben'),
  'la': ('Feria VI in Passione Domini', 'Passio Domini', 'Hodie Viam Crucis ora.', 'Adoramus te, Christe, et benedicimus tibi. Amen.', 'Consummatum est.', 'Iuxta crucem stare')},
 'bookShort': ('Via Crucis', 'Traditio Ecclesiae'),
 'namesTitle': {'es': 'Qué significa «Calvario»', 'la': 'Quid significet «Calvaria»', 'en': 'What “Calvary” means', 'it': 'Che cosa significa «Calvario»', 'pt': 'O que significa «Calvário»', 'fr': 'Ce que signifie « Calvaire »', 'de': 'Was „Kalvarienberg“ bedeutet', 'pl': 'Co znaczy „Kalwaria”', 'tl': 'Ano ang kahulugan ng «Kalbaryo»', 'sw': 'Maana ya «Kalvari»'},
 'names': {'la': 'Calvaria', 'es': 'Calvario', 'it': 'Calvario', 'pt': 'Calvário', 'fr': 'Calvaire', 'en': 'Calvary', 'de': 'Kalvarienberg', 'pl': 'Kalwaria', 'tl': 'Kalbaryo', 'sw': 'Kalvari'},
 'feast': k('Viernes Santo, 26 de marzo de 2027', 'Good Friday, March 26, 2027', 'Venerdì Santo, 26 marzo 2027', 'Sexta-feira Santa, 26 de março de 2027', 'Vendredi saint, 26 mars 2027', 'Karfreitag, 26. März 2027', 'Feria VI in Passione Domini'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2296, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Calvario', 'Donde Jesús fue crucificado.'), ('en', 'Jerusalem, Calvary', 'Where Jesus was crucified.'), ('it', 'Gerusalemme, Calvario', 'La crocifissione.'), ('pt', 'Jerusalém, Calvário', 'A crucificação.'), ('fr', 'Jérusalem, Calvaire', 'La crucifixion.'), ('de', 'Jerusalem, Golgota', 'Die Kreuzigung.'), ('la', 'Hierosolyma, Calvaria', 'Crucifixio.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Viernes Santo', 'lead': 'Los Improperios, «Popule meus», que se cantan durante la adoración de la cruz, en la música de Tomás Luis de Victoria; «Crux fidelis», el himno a la cruz atribuido al rey Juan IV de Portugal, y el «Stabat Mater» de Pergolesi, María al pie de la cruz.'},
                'en': {'title': 'Music for Good Friday', 'lead': 'The Reproaches, “Popule meus,” sung during the adoration of the cross, set by Tomás Luis de Victoria; “Crux fidelis,” the hymn to the cross attributed to King John IV of Portugal; and Pergolesi’s “Stabat Mater,” Mary at the foot of the cross.'}},
 'hymns': [
  {'title': 'Popule meus · Victoria', 'lang': 'la', 'sub': k('Improperios de la adoración de la cruz', 'Reproaches for the adoration of the cross', 'Improperi', 'Impropérios', 'Impropères', 'Improperien', 'Improperia'),
   'note': k('«Pueblo mío, ¿qué te he hecho? ¿En qué te he ofendido? Respóndeme»: el lamento de Cristo desde la cruz.', '“My people, what have I done to you? How have I offended you? Answer me”: Christ’s lament from the cross.', '', '', '', '', ''),
   'listen': [listen('St Peter’s Singers of Leeds', 'polyphony', 'https://www.youtube.com/watch?v=86WTygPS3Hw')]},
  {'title': 'Crux fidelis', 'lang': 'la', 'sub': k('Himno a la cruz, atribuido a Juan IV de Portugal', 'Hymn to the cross, attributed to John IV of Portugal', 'Inno alla croce', 'Hino à cruz', 'Hymne à la croix', 'Hymnus an das Kreuz', 'Hymnus ad crucem'),
   'note': k('«Cruz fiel, el más noble de los árboles; ningún bosque da otro igual en hojas, flores y frutos».', '“Faithful cross, above all other, one and only noble tree; none in foliage, none in blossom, none in fruit thy peer may be.”', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=PXGKd7-G84Q')]},
  {'title': 'Stabat Mater · Pergolesi', 'lang': 'la', 'sub': k('Secuencia de la Virgen dolorosa', 'Sequence of Our Lady of Sorrows', 'Sequenza dell’Addolorata', 'Sequência de Nossa Senhora das Dores', 'Séquence de Notre-Dame des Douleurs', 'Sequenz der Schmerzensmutter', 'Sequentia'),
   'note': k('«Estaba la madre dolorosa junto a la cruz, llorando, mientras su Hijo colgaba de ella».', '“At the cross her station keeping stood the mournful mother weeping, close to Jesus to the last.”', '', '', '', '', ''),
   'listen': [listen('Margaret Marshall', 'voice', 'https://www.youtube.com/watch?v=2MR63GfUnMw')]}],
 'playlistLabel': k('Viernes Santo: escucha las tres piezas seguidas', 'Good Friday: play all three pieces', 'Venerdì Santo: ascolta tutti i brani', 'Sexta-feira Santa: ouve todas as peças', 'Vendredi saint : écoute les trois pièces', 'Karfreitag: alle Stücke anhören', 'Feria VI: omnia audi'),
 'bookDeep': {'links': [VC | {'lang': 'es'}, VCEN | {'lang': 'en'}],
  'es': {'title': 'El Vía Crucis', 'paras': [
   'El Vía Crucis, el «camino de la cruz», es una de las devociones más queridas del pueblo cristiano. Recorre en catorce estaciones el camino de Jesús desde la condena ante Pilato hasta la sepultura.',
   'Nació del deseo de los peregrinos de Jerusalén de seguir los pasos de Jesús por las calles de la ciudad. Quien no podía viajar a Tierra Santa podía hacer el mismo camino en su iglesia, delante de catorce cruces o imágenes.',
   'Cada estación empieza con el mismo versículo: «Te adoramos, oh Cristo, y te bendecimos, porque por tu santa cruz redimiste al mundo». Luego se medita la escena, se reza y se pasa a la siguiente.',
   'Las estaciones recuerdan momentos del evangelio y de la tradición: Jesús carga con la cruz, cae tres veces, encuentra a su madre, Simón de Cirene lo ayuda, la Verónica le enjuga el rostro, habla a las mujeres de Jerusalén, es despojado de sus vestiduras, clavado en la cruz, bajado de ella y puesto en el sepulcro.',
   'Hay muchos textos para rezarlo. En inglés es muy conocido el de San Alfonso María de Ligorio, que une cada escena con una oración muy personal de arrepentimiento y de amor.',
   'Rezarlo el Viernes Santo, en la parroquia o en casa, es una manera sencilla de acompañar a Jesús en su pasión. No hace falta saber mucho: basta con caminar con Él y mirarlo.',
   'El texto está gratis en la página de EWTN en español, y la versión de San Alfonso, en inglés, en la del santuario de la Divina Misericordia.']},
  'en': {'title': 'The Way of the Cross', 'paras': [
   'The Way of the Cross, the “Via Crucis,” is one of the best-loved devotions of the Christian people. In fourteen stations it follows Jesus’ way from his condemnation before Pilate to his burial.',
   'It was born of the desire of pilgrims in Jerusalem to follow Jesus’ steps through the city’s streets. Those who could not travel to the Holy Land could make the same journey in their church, before fourteen crosses or images.',
   'Each station begins with the same versicle: “We adore you, O Christ, and we bless you, because by your holy cross you have redeemed the world.” Then the scene is meditated, a prayer is said, and one moves to the next.',
   'The stations recall moments from the Gospel and from tradition: Jesus carries the cross, falls three times, meets his mother, Simon of Cyrene helps him, Veronica wipes his face, he speaks to the women of Jerusalem, is stripped of his garments, nailed to the cross, taken down from it and laid in the tomb.',
   'There are many texts for praying it. In English the best known is Saint Alphonsus Liguori’s, which joins each scene to a very personal prayer of repentance and love.',
   'Praying it on Good Friday, in the parish or at home, is a simple way to accompany Jesus in his passion. No great knowledge is needed: it is enough to walk with him and look at him.',
   'The text is free on EWTN’s Spanish website, and Saint Alphonsus’s version, in English, on the website of the Divine Mercy shrine.']}}}

if __name__ == '__main__':
    build(D)
