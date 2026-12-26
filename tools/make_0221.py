import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 21 de febrero de 2027: II domingo de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-21'}
RVM = {'label': 'Juan Pablo II · Rosarium Virginis Mariae, carta apostólica sobre el santo rosario, 16 de octubre de 2002 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/2002/documents/hf_jp-ii_apl_20021016_rosarium-virginis-mariae.html'}
RVMEN = {'label': 'John Paul II · Rosarium Virginis Mariae, apostolic letter on the most holy rosary, October 16, 2002 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/2002/documents/hf_jp-ii_apl_20021016_rosarium-virginis-mariae.html'}
PD = {'label': 'Benedicto XVI · Audiencia general del 9 de septiembre de 2009: San Pedro Damián (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2009/documents/hf_ben-xvi_aud_20090909.html'}
PDEN = {'label': 'Benedict XVI · General audience of September 9, 2009: Saint Peter Damian (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2009/documents/hf_ben-xvi_aud_20090909.html'}

AM = ('Señor Jesús, / hoy el Evangelio cuenta / que subiste a un monte alto / con Pedro, Santiago y Juan, / y te transfiguraste delante de ellos. / Tus vestidos se volvieron de un blanco deslumbrante, / y aparecieron Elías y Moisés conversando contigo. // '
      'De la nube salió una voz: / este es mi Hijo amado, / escúchenlo. // '
      'En la primera lectura / Abrahán confía en Dios / hasta lo más difícil, / y Dios le promete una bendición sin medida. // '
      'Hoy recordamos también a San Pedro Damián, / monje y obispo, / que decía: / no ama a Cristo / quien no ama la cruz de Cristo. // '
      'Señor, / que en esta Cuaresma te escuchemos, / y que tu luz nos sostenga / cuando el camino se haga cuesta arriba. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Pablo escribe hoy: / si Dios está con nosotros, / ¿quién estará contra nosotros? // '
      'Esta noche, / antes de dormir, / guarda un minuto de silencio / para escuchar a Jesús, / como pidió el Padre desde la nube. / No hace falta decir nada: / basta con estar con él. // '
      'Y si algo te pesa, / recuerda que después del monte de la luz / Jesús siguió caminando con sus amigos. / Tampoco a ti te deja solo. // '
      'Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Gospel tells how you went up a high mountain with Peter, James and John, and were transfigured before them. Your clothes became dazzling white, and Elijah and Moses appeared, talking with you. From the cloud a voice said: this is my beloved Son, listen to him. '
         'In the first reading Abraham trusts God even in what is hardest, and God promises him a blessing beyond measure. Today we also remember Saint Peter Damian, monk and bishop, who said: whoever does not love the cross of Christ does not love Christ. '
         'Lord, in this Lent may we listen to you, and may your light sustain us when the road turns uphill. Amen.')

D = {'date': '2027-02-21', 'slug': 'ii-domingo-de-cuaresma', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'II Domingo de Cuaresma', 'title': 'La Transfiguración del Señor', 'am': AM, 'pm': PM,
  'liturgy': 'II Domingo de Cuaresma, ciclo B · Gn 22,1-2.9-13.15-18; Sal 116; Rom 8,31-34; Mc 9,2-10',
  'virtue': 'Escuchar a Jesús',
  'gesture': 'Hoy guarda cinco minutos de silencio para escuchar a Jesús.',
  'life': ['El segundo domingo de Cuaresma la Iglesia lee siempre la Transfiguración. Este año la cuenta San Marcos: Jesús sube a un monte alto con Pedro, Santiago y Juan, y se transfigura delante de ellos. Sus vestidos se vuelven de un blanco que ningún batanero podría lograr. Aparecen Elías y Moisés, y una voz desde la nube dice: «Este es mi Hijo amado; escúchenlo».',
           'La primera lectura cuenta la prueba de Abrahán: Dios le pide a su hijo Isaac, y en el último momento un ángel lo detiene y Dios provee un carnero. Los Padres de la Iglesia vieron en Isaac una figura de Cristo. San Pablo, en la segunda lectura, dice que Dios no se reservó a su propio Hijo, sino que lo entregó por todos nosotros.',
           'La tradición sitúa la Transfiguración en el monte Tabor, en Galilea, donde hoy hay una basílica. En 2002 San Juan Pablo II la incluyó entre los misterios luminosos del rosario y la llamó «misterio de luz por excelencia».',
           'El 21 de febrero se recuerda a San Pedro Damián, que nació en Rávena en 1007. Huérfano de niño, lo adoptó su hermano mayor Damián, y de él tomó el nombre. Fue monje en Fonte Avellana, luego cardenal obispo de Ostia, y trabajó por la reforma de la Iglesia. Partió al cielo en Faenza en 1072. Este año su memoria cede el lugar al domingo.'],
  'facts': ['San Marcos dice que los vestidos de Jesús brillaban más que lo que cualquier lavandero podría blanquear.', 'La Transfiguración es el cuarto misterio luminoso del rosario.', 'San Pedro Damián firmaba como «servidor de los servidores de la cruz de Cristo».'],
  'book': {'title': 'Rosarium Virginis Mariae', 'author': 'Juan Pablo II, 2002', 'quote': 'Misterio de luz por excelencia es la Transfiguración.', 'cite': 'Rosarium Virginis Mariae, 21', 'note': 'La carta de Juan Pablo II sobre el rosario, en la que añadió los misterios luminosos, entre ellos la Transfiguración.'},
  'sources': [EV, RVM, PD],
  'nameNote': '«Transfiguración» traduce el griego metamorfósis, «cambio de forma»: Jesús deja ver por un momento la gloria que llevaba dentro.'},
 'en': {'name': 'Second Sunday of Lent', 'title': 'The Transfiguration of the Lord', 'prayer': PR_EN,
  'liturgy': 'Second Sunday of Lent, Year B · Gn 22:1-2, 9-13, 15-18; Ps 116; Rom 8:31-34; Mk 9:2-10',
  'virtue': 'Listening to Jesus',
  'gesture': 'Today keep five minutes of silence to listen to Jesus.',
  'life': ['On the Second Sunday of Lent the Church always reads the Transfiguration. This year Saint Mark tells it: Jesus goes up a high mountain with Peter, James and John, and is transfigured before them. His clothes become whiter than any fuller on earth could bleach them. Elijah and Moses appear, and a voice from the cloud says: “This is my beloved Son; listen to him.”',
           'The first reading tells of Abraham’s test: God asks him for his son Isaac, and at the last moment an angel stops him and God provides a ram. The Fathers of the Church saw in Isaac a figure of Christ. Saint Paul, in the second reading, says that God did not spare his own Son but handed him over for us all.',
           'Tradition places the Transfiguration on Mount Tabor, in Galilee, where a basilica stands today. In 2002 Saint John Paul II included it among the luminous mysteries of the rosary and called it “the mystery of light par excellence.”',
           'February 21 recalls Saint Peter Damian, born in Ravenna in 1007. Orphaned as a child, he was adopted by his elder brother Damian, from whom he took his name. He was a monk at Fonte Avellana, then cardinal bishop of Ostia, and worked for the reform of the Church. He went to heaven at Faenza in 1072. This year his memorial gives way to the Sunday.'],
  'facts': ['Saint Mark says Jesus’ clothes shone whiter than any fuller could bleach them.', 'The Transfiguration is the fourth luminous mystery of the rosary.', 'Saint Peter Damian signed himself “servant of the servants of the cross of Christ.”'],
  'book': {'title': 'Rosarium Virginis Mariae', 'author': 'John Paul II, 2002', 'quote': '', 'cite': '', 'note': 'John Paul II’s letter on the rosary, in which he added the luminous mysteries, among them the Transfiguration.'},
  'sources': [RVMEN, PDEN],
  'nameNote': '“Transfiguration” translates the Greek metamorphosis, “change of form”: for a moment Jesus lets the glory within him be seen.'},
 'namesTitle': {'es': 'Qué significa «Transfiguración»', 'la': 'Quid significet «Transfiguratio»', 'en': 'What “Transfiguration” means', 'it': 'Che cosa significa «Trasfigurazione»', 'pt': 'O que significa «Transfiguração»', 'fr': 'Ce que signifie « Transfiguration »', 'de': 'Was „Verklärung“ bedeutet', 'pl': 'Co znaczy „Przemienienie”', 'tl': 'Ano ang kahulugan ng «Pagbabagong-anyo»', 'sw': 'Maana ya «Kugeuka sura»'},
 'short': {
  'it': ('II Domenica di Quaresima', 'La Trasfigurazione del Signore', 'Oggi resta cinque minuti in silenzio per ascoltare Gesù.', 'Signore, fa’ che ti ascoltiamo. Amen.', 'Gesù trasfigurato sul monte.', 'Ascoltare Gesù'),
  'pt': ('II Domingo da Quaresma', 'A Transfiguração do Senhor', 'Hoje faz cinco minutos de silêncio para escutar Jesus.', 'Senhor, que te escutemos. Amém.', 'Jesus transfigurado no monte.', 'Escutar Jesus'),
  'fr': ('IIe dimanche de Carême', 'La Transfiguration du Seigneur', 'Aujourd’hui, garde cinq minutes de silence pour écouter Jésus.', 'Seigneur, fais que nous t’écoutions. Amen.', 'Jésus transfiguré sur la montagne.', 'Écouter Jésus'),
  'de': ('Zweiter Fastensonntag', 'Die Verklärung des Herrn', 'Halte heute fünf Minuten Stille, um Jesus zu hören.', 'Herr, lass uns auf dich hören. Amen.', 'Jesus wird auf dem Berg verklärt.', 'Auf Jesus hören'),
  'la': ('Dominica II in Quadragesima', 'Transfiguratio Domini', 'Hodie quinque minuta tace ut Iesum audias.', 'Domine, fac ut te audiamus. Amen.', 'Iesus in monte transfiguratus.', 'Iesum audire')},
 'bookShort': ('Rosarium Virginis Mariae', 'Ioannes Paulus II'),
 'names': {'la': 'Transfiguratio', 'es': 'Transfiguración', 'it': 'Trasfigurazione', 'pt': 'Transfiguração', 'fr': 'Transfiguration', 'en': 'Transfiguration', 'de': 'Verklärung', 'pl': 'Przemienienie', 'tl': 'Pagbabagong-anyo', 'sw': 'Kugeuka sura'},
 'feast': k('II Domingo de Cuaresma, 21 de febrero de 2027', 'Second Sunday of Lent, February 21, 2027', 'II Domenica di Quaresima, 21 febbraio 2027', 'II Domingo da Quaresma, 21 de fevereiro de 2027', 'IIe dimanche de Carême, 21 février 2027', 'Zweiter Fastensonntag, 21. Februar 2027', 'Dominica II in Quadragesima'),
 'places': [
  {'lat': 32.6869, 'lon': 35.3906, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Monte Tabor', 'Según la tradición, el monte de la Transfiguración.'), ('en', 'Mount Tabor', 'By tradition, the mountain of the Transfiguration.'), ('it', 'Monte Tabor', 'Trasfigurazione.'), ('pt', 'Monte Tabor', 'Transfiguração.'), ('fr', 'Mont Thabor', 'Transfiguration.'), ('de', 'Berg Tabor', 'Verklärung.'), ('la', 'Mons Thabor', 'Transfiguratio.')]}},
  {'lat': 43.4719, 'lon': 12.7303, 'year': '1035', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Fonte Avellana, Italia', 'El monasterio de San Pedro Damián.'), ('en', 'Fonte Avellana, Italy', 'Saint Peter Damian’s monastery.'), ('it', 'Fonte Avellana', 'San Pier Damiani.'), ('pt', 'Fonte Avellana', 'São Pedro Damião.'), ('fr', 'Fonte Avellana', 'Saint Pierre Damien.'), ('de', 'Fonte Avellana', 'Hl. Petrus Damiani.'), ('la', 'Fons Avellanae', 'Sanctus Petrus Damiani.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del II domingo de Cuaresma', 'lead': 'La antífona gregoriana «Visionem quam vidistis», con las palabras de Jesús al bajar del monte, la misma antífona en la polifonía del español Ambrosio Cotes, y el «Christus factus est» de Bruckner, sobre el Hijo que el Padre entrega por nosotros.'},
                'en': {'title': 'Music for the Second Sunday of Lent', 'lead': 'The Gregorian antiphon “Visionem quam vidistis,” with Jesus’ words as he came down the mountain, the same antiphon in the polyphony of the Spaniard Ambrosio Cotes, and Bruckner’s “Christus factus est,” on the Son whom the Father gives up for us.'}},
 'hymns': [
  {'title': 'Visionem quam vidistis', 'lang': 'la', 'sub': k('Antífona gregoriana', 'Gregorian antiphon', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('«No cuenten a nadie la visión que han tenido, hasta que el Hijo del hombre resucite»: las palabras de Jesús al bajar del monte, cantadas en la comunión.', '“Tell no one the vision you have seen until the Son of Man has risen”: Jesus’ words as he came down the mountain, sung at communion.', '', '', '', '', ''),
   'listen': [listen('Veronica Brandt', 'chant', 'https://www.youtube.com/watch?v=KZTfq7rKlgU')]},
  {'title': 'Visionem quam vidistis · Ambrosio Cotes', 'lang': 'la', 'sub': k('Polifonía española del siglo XVI', 'Spanish polyphony, 16th century', 'Polifonia spagnola del Cinquecento', 'Polifonia espanhola do século XVI', 'Polyphonie espagnole du XVIe siècle', 'Spanische Polyphonie, 16. Jh.', 'Polyphonia Hispanica'),
   'note': k('La misma antífona en la música de Ambrosio Cotes, maestro de capilla en Granada, Valencia y Sevilla.', 'The same antiphon set by Ambrosio Cotes, chapel master in Granada, Valencia and Seville.', '', '', '', '', ''),
   'listen': [listen('sh4m69', 'polyphony', 'https://www.youtube.com/watch?v=DbEzAbW3-T0')]},
  {'title': 'Christus factus est · Bruckner', 'lang': 'la', 'sub': k('Gradual de la Semana Santa', 'Holy Week gradual', 'Graduale della Settimana Santa', 'Gradual da Semana Santa', 'Graduel de la Semaine sainte', 'Graduale der Karwoche', 'Graduale'),
   'note': k('«Cristo se hizo por nosotros obediente hasta la cruz; por eso Dios lo exaltó»: el canto del Hijo entregado que anuncia la Pascua, como San Pablo hoy.', '“Christ became obedient for us even to the cross; therefore God exalted him”: the song of the Son given up for us that points to Easter, as Saint Paul does today.', '', '', '', '', ''),
   'listen': [listen('S:t Jacobs Vokalensemble', 'choir', 'https://www.youtube.com/watch?v=_mVwruFeog0')]}],
 'playlistLabel': k('II domingo de Cuaresma: escucha las tres piezas seguidas', 'Second Sunday of Lent: play all three pieces', 'II Domenica di Quaresima: ascolta tutti i brani', 'II Domingo da Quaresma: ouve todas as peças', 'IIe dimanche de Carême : écoute les trois pièces', 'Zweiter Fastensonntag: alle Stücke anhören', 'Dominica II Quadragesimae: omnia audi'),
 'bookDeep': {'links': [RVM | {'lang': 'es'}, RVMEN | {'lang': 'en'}],
  'es': {'title': 'Rosarium Virginis Mariae', 'paras': [
   'El 16 de octubre de 2002, al comenzar el vigésimo quinto año de su pontificado, San Juan Pablo II publicó esta carta apostólica sobre el rosario, y proclamó un Año del Rosario, de octubre de 2002 a octubre de 2003.',
   'Su idea central es sencilla: el rosario es una oración centrada en Cristo. Rezarlo es contemplar el rostro de Cristo con los ojos de María, que guardaba todas las cosas en su corazón.',
   'El primer capítulo, «Contemplar a Cristo con María», presenta a la Virgen como maestra de oración. El segundo, «Misterios de Cristo, misterios de la Madre», recorre los misterios del rosario.',
   'Allí el Papa propuso algo nuevo: añadir los misterios luminosos, sobre la vida pública de Jesús. Son el Bautismo en el Jordán, las bodas de Caná, el anuncio del Reino, la Transfiguración y la institución de la Eucaristía. De la Transfiguración, el Evangelio de hoy, dice: «Misterio de luz por excelencia es la Transfiguración».',
   'El tercer capítulo, «Para mí la vida es Cristo», da consejos prácticos: anunciar cada misterio, leer un pasaje de la Biblia, guardar silencio, rezar el padrenuestro, las diez avemarías y el gloria. Y recomienda el rosario en familia, por la paz y por los niños.',
   'Leída hoy, después de la Transfiguración y del día de los pastorcitos de Fátima, la carta ayuda a rezar el rosario sin prisa, como una mirada a Jesús.',
   'La carta está gratis en la página del Vaticano. Sus tres capítulos se leen en una hora.']},
  'en': {'title': 'Rosarium Virginis Mariae', 'paras': [
   'On October 16, 2002, at the start of the twenty-fifth year of his pontificate, Saint John Paul II published this apostolic letter on the rosary, and proclaimed a Year of the Rosary, from October 2002 to October 2003.',
   'Its central idea is simple: the rosary is a prayer centered on Christ. To pray it is to contemplate the face of Christ with the eyes of Mary, who kept all things in her heart.',
   'The first chapter, “Contemplating Christ with Mary,” presents the Virgin as a teacher of prayer. The second, “Mysteries of Christ, mysteries of his Mother,” goes through the mysteries of the rosary.',
   'There the Pope proposed something new: adding the luminous mysteries, on Jesus’ public life. They are the Baptism in the Jordan, the wedding at Cana, the proclamation of the Kingdom, the Transfiguration and the institution of the Eucharist. Of the Transfiguration, today’s Gospel, he says it is the mystery of light par excellence.',
   'The third chapter, “For me, to live is Christ,” gives practical advice: announce each mystery, read a Bible passage, keep silence, pray the Our Father, the ten Hail Marys and the Glory Be. And it recommends the rosary in the family, for peace and for children.',
   'Read today, after the Transfiguration and the day of the little shepherds of Fatima, the letter helps us pray the rosary without hurry, as a gaze on Jesus.',
   'The letter is free on the Vatican website, in English and Spanish. Its three chapters can be read in an hour.']}}}

if __name__ == '__main__':
    build(D)
