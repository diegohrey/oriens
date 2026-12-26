import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 19 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-19'}
CN = {'label': 'Catholic.net · San Macario el Viejo (Martirologio Romano, 19 de enero)', 'url': 'https://es.catholic.net/op/articulos/53027/macario-el-grande-santo.html'}
PAL = {'label': 'Palladius · The Lausiac History, cap. XVII, Macarius of Egypt (1918, tertullian.org)', 'url': 'https://www.tertullian.org/fathers/palladius_lausiac_02_text.htm'}
PALI = {'label': 'Palladius · The Lausiac History, introducción (1918, tertullian.org)', 'url': 'https://tertullian.org/fathers/palladius_lausiac_01_intro.htm'}

AM = ('San Macario, / hombre del desierto, / a los treinta años te fuiste a vivir solo / en la arena de Egipto, / para estar con Dios. // '
      'Allí pasaste sesenta años / de oración, / de trabajo con las manos / y de silencio. // '
      'Eras joven / y ya te llamaban el anciano, / porque sabías aconsejar con paciencia / a quien llegaba a tu puerta. // '
      'Enseñabas que para rezar / no hacen falta muchas palabras: / basta levantar las manos / y pedirle a Dios / que tenga piedad / y que haga su voluntad. // '
      'Hoy queremos rezar así, / sencillo, / de corazón. // '
      'Ayúdanos a encontrar un rato de silencio / en medio del ruido del día, / y a tratar con bondad / a los que nos piden ayuda. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Antes de dormir, / apaga un momento el ruido. / Respira despacio. // '
      'Y dile al Señor, / como los monjes del desierto: / Señor, / ten piedad de mí. / Tú sabes lo que necesito. // '
      'Pon en sus manos / lo que hoy te pesó / y lo que te alegró. / Pídele perdón por lo que no hiciste bien, / y dale gracias por la gente buena / que encontraste en el camino. // '
      'San Macario, / enséñanos la paz del corazón. / Ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Macarius, man of the desert, at thirty you went to live alone in the sands of Egypt, to be with God. There you spent sixty years of prayer, of work with your hands and of silence. '
         'You were young and they already called you the old man, because you knew how to counsel with patience whoever came to your door. You taught that to pray we do not need many words: it is enough to raise our hands and ask God to have mercy and to do his will. '
         'Today we want to pray like that, simply, from the heart. Help us find a moment of silence in the noise of the day, and to treat with kindness those who ask us for help. Amen.')

D = {'date': '2027-01-19', 'slug': 'san-macario-el-grande', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Macario el Grande', 'title': 'Abad, padre del desierto', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la II semana del tiempo ordinario · Heb 6,10-20; Sal 111; Mc 2,23-28 · el Martirologio Romano recuerda a San Macario',
  'virtue': 'El silencio que escucha',
  'gesture': 'Hoy guarda cinco minutos de silencio, sin pantalla, y reza solo: «Señor, ten piedad de mí».',
  'life': ['Macario nació en Egipto hacia el año 300. Según la tradición, de joven trabajó como camellero y vivió en un pueblo del valle del Nilo, donde ya lo buscaban por su vida de oración.',
           'Hacia los treinta años se retiró al desierto de Escete, al oeste del delta del Nilo. Allí vivió unos sesenta años en oración, ayuno y trabajo manual, y se fueron reuniendo a su alrededor muchos discípulos. El obispo lo ordenó sacerdote para que celebrara la misa para ellos.',
           'Paladio, que conoció el desierto pocos años después, cuenta que lo llamaban «el joven anciano», porque desde joven tenía la sabiduría de un viejo. Los dichos de los Padres del desierto recogen sus consejos: rezar con pocas palabras, no dejarse llevar por las críticas ni por los elogios, y tratar con mansedumbre a todos.',
           'En tiempos de la herejía arriana fue desterrado con otros monjes a una isla del Nilo, y después pudo volver a su monasterio. Partió hacia Dios hacia el año 390, con unos noventa años. El monasterio que lleva su nombre, en el valle de Wadi Natrun, sigue vivo hasta hoy.'],
  'facts': ['Según Paladio, vivió noventa años, sesenta de ellos en el desierto.', 'Lo llamaban «el joven anciano» por la sabiduría que tenía desde joven.', 'El Martirologio Romano lo recuerda el 19 de enero como abad de Escete, en Egipto.'],
  'book': {'title': 'Historia lausíaca', 'author': 'Paladio de Galacia, hacia el año 420', 'quote': '', 'cite': '', 'note': 'El relato de un monje que recorrió los desiertos de Egipto y escribió lo que vio de los grandes padres, entre ellos Macario.'},
  'sources': [CN, PAL, EV],
  'nameNote': '«Macario» viene del griego makários, «dichoso, bienaventurado»: la misma palabra de las bienaventuranzas.'},
 'en': {'name': 'Saint Macarius the Great', 'title': 'Abbot, desert father', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Second Week in Ordinary Time · Heb 6:10-20; Ps 111; Mk 2:23-28 · the Roman Martyrology remembers Saint Macarius',
  'virtue': 'Silence that listens',
  'gesture': 'Today keep five minutes of silence, with no screen, and simply pray: “Lord, have mercy on me.”',
  'life': ['Macarius was born in Egypt around the year 300. According to tradition, as a young man he worked as a camel driver and lived in a village of the Nile valley, where people already sought him out for his life of prayer.',
           'At about thirty he withdrew to the desert of Scetis, west of the Nile delta. There he lived some sixty years in prayer, fasting and manual work, and many disciples gathered around him. The bishop ordained him a priest so that he could celebrate Mass for them.',
           'Palladius, who knew the desert a few years later, says he was called “the aged youth,” because even when young he had the wisdom of an old man. The sayings of the Desert Fathers keep his counsel: pray with few words, do not be moved by criticism or praise, and treat everyone gently.',
           'During the Arian heresy he was exiled with other monks to an island in the Nile, and later he was able to return to his monastery. He went home to God around the year 390, at about ninety. The monastery that bears his name, in the Wadi Natrun valley, is still alive today.'],
  'facts': ['According to Palladius, he lived ninety years, sixty of them in the desert.', 'He was called “the aged youth” for the wisdom he had from his youth.', 'The Roman Martyrology remembers him on January 19 as abbot of Scetis in Egypt.'],
  'book': {'title': 'The Lausiac History', 'author': 'Palladius of Galatia, c. 420', 'quote': '', 'cite': '', 'note': 'The account of a monk who traveled the deserts of Egypt and wrote down what he saw of the great fathers, Macarius among them.'},
  'sources': [PAL, PALI],
  'nameNote': '“Macarius” comes from the Greek makarios, “blessed”: the same word as in the Beatitudes.'},
 'short': {
  'it': ('San Macario il Grande', 'Abate, padre del deserto', 'Oggi custodisci cinque minuti di silenzio e prega: «Signore, abbi pietà di me».', 'San Macario, insegnaci a pregare con il cuore. Amen.', 'Visse sessant’anni nel deserto di Scete, in Egitto, maestro di preghiera e di mitezza.', 'Il silenzio che ascolta'),
  'pt': ('São Macário, o Grande', 'Abade, padre do deserto', 'Hoje guarda cinco minutos de silêncio e reza: «Senhor, tem piedade de mim».', 'São Macário, ensina-nos a rezar com o coração. Amém.', 'Viveu sessenta anos no deserto de Escete, no Egito, mestre de oração e de mansidão.', 'O silêncio que escuta'),
  'fr': ('Saint Macaire le Grand', 'Abbé, père du désert', 'Aujourd’hui, garde cinq minutes de silence et prie : « Seigneur, prends pitié de moi. »', 'Saint Macaire, apprends-nous à prier avec le cœur. Amen.', 'Il vécut soixante ans au désert de Scété, en Égypte, maître de prière et de douceur.', 'Le silence qui écoute'),
  'de': ('Heiliger Makarius der Große', 'Abt, Wüstenvater', 'Halte heute fünf Minuten Stille und bete: „Herr, erbarme dich meiner.“', 'Heiliger Makarius, lehre uns, mit dem Herzen zu beten. Amen.', 'Er lebte sechzig Jahre in der Wüste Sketis in Ägypten, ein Lehrer des Gebets und der Sanftmut.', 'Stille, die hört'),
  'la': ('Sanctus Macarius Magnus', 'Abbas, pater eremi', 'Hodie quinque minuta silentii serva et ora: «Domine, miserere mei».', 'Sancte Macari, doce nos corde orare. Amen.', 'Sexaginta annos in eremo Scetis in Aegypto vixit.', 'Silentium quod audit')},
 'bookShort': ('Historia Lausiaca', 'Palladius'),
 'names': {'la': 'Macarius', 'es': 'Macario', 'it': 'Macario', 'pt': 'Macário', 'fr': 'Macaire', 'en': 'Macarius', 'de': 'Makarius', 'pl': 'Makary', 'tl': 'Macario', 'sw': 'Makario'},
 'feast': k('19 de enero', 'January 19', '19 gennaio', '19 de janeiro', '19 janvier', '19. Januar', 'Die XIX Ianuarii'),
 'places': [
  {'lat': 30.3170, 'lon': 30.3670, 'year': '330', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Escete (Wadi Natrun), Egipto', 'Vive sesenta años en el desierto; allí sigue su monasterio.'), ('en', 'Scetis (Wadi Natrun), Egypt', 'Lives sixty years in the desert; his monastery is still there.'), ('it', 'Scete (Wadi Natrun), Egitto', 'Vive sessant’anni nel deserto.'), ('pt', 'Escete (Wadi Natrun), Egito', 'Vive sessenta anos no deserto.'), ('fr', 'Scété (Wadi Natroun), Égypte', 'Vit soixante ans au désert.'), ('de', 'Sketis (Wadi Natrun), Ägypten', 'Lebt sechzig Jahre in der Wüste.'), ('la', 'Scetis, Aegyptus', 'Sexaginta annos in eremo vivit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Macario', 'lead': 'Los monjes del monasterio de San Macario, en Egipto, que siguen cantando de noche como en tiempos del santo, y el trisagio antiguo de las Iglesias de Oriente.'},
                'en': {'title': 'Music for Saint Macarius', 'lead': 'The monks of the monastery of Saint Macarius in Egypt, who still sing through the night as in the saint’s time, and the ancient Trisagion of the Eastern Churches.'}},
 'hymns': [
  {'title': 'Primera oda · Cántico de Moisés', 'lang': 'cop', 'sub': k('Salmodia copta del monasterio de San Macario', 'Coptic psalmody of the monastery of Saint Macarius', 'Salmodia copta', 'Salmodia copta', 'Psalmodie copte', 'Koptische Psalmodie', 'Psalmodia Coptica'),
   'note': k('El cántico de Éxodo 15, que los monjes coptos cantan cada noche en la alabanza de medianoche.', 'The canticle of Exodus 15, which Coptic monks sing every night in the midnight praise.', '', '', '', '', ''),
   'listen': [listen('Coro del monasterio de San Macario', 'eastern', 'https://www.youtube.com/watch?v=t2VHiN_uv5M')]},
  {'title': 'Alabanza de medianoche · Tasbeha', 'lang': 'cop', 'sub': k('Grabación de 1977 en el monasterio de San Macario', '1977 recording at the monastery of Saint Macarius', 'Registrazione del 1977', 'Gravação de 1977', 'Enregistrement de 1977', 'Aufnahme von 1977', 'Anno 1977'),
   'note': k('Los monjes del desierto de Escete rezan cantando mientras el mundo duerme.', 'The monks of the desert of Scetis pray in song while the world sleeps.', '', '', '', '', ''),
   'listen': [listen('Monjes del monasterio de San Macario', 'eastern', 'https://www.youtube.com/watch?v=zzdMp1hdsU4')]},
  {'title': 'Agios o Theos · Trisagio', 'lang': 'grc', 'sub': k('Antiguo himno de las Iglesias de Oriente', 'Ancient hymn of the Eastern Churches', 'Antico inno orientale', 'Antigo hino oriental', 'Ancien hymne oriental', 'Alter Hymnus des Ostens', 'Hymnus antiquus'),
   'note': k('«Santo Dios, Santo fuerte, Santo inmortal, ten piedad de nosotros»: la oración breve que tanto amaban los padres del desierto.', '“Holy God, Holy Mighty, Holy Immortal, have mercy on us”: the short prayer the desert fathers loved.', '', '', '', '', ''),
   'tr': k(['Santo Dios, Santo fuerte, Santo inmortal, ten piedad de nosotros.'], ['Holy God, Holy Mighty, Holy Immortal, have mercy on us.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Schola Albertinum', 'choir', 'https://www.youtube.com/watch?v=rlOhYSbuly0')]}],
 'playlistLabel': k('San Macario: escucha las tres piezas seguidas', 'Saint Macarius: play all three pieces', 'San Macario: ascolta tutti i brani', 'São Macário: ouve todas as peças', 'Saint Macaire : écoute les trois pièces', 'Heiliger Makarius: alle Stücke anhören', 'S. Macarius: omnia audi'),
 'bookDeep': {'links': [PAL | {'lang': 'en'}, PALI | {'lang': 'en'}, CN | {'lang': 'es'}],
  'es': {'title': 'Historia lausíaca', 'paras': [
   'Paladio nació en Galacia, en la actual Turquía, hacia el año 363. De joven se fue a Egipto y vivió varios años con los monjes del desierto, entre ellos Evagrio. Después fue obispo de Helenópolis.',
   'Hacia el año 420 escribió este libro para Lauso, un alto funcionario de la corte de Constantinopla. Por eso se llama «lausíaca»: es la historia escrita para Lauso.',
   'El libro no es un tratado. Es una galería de retratos: hombres y mujeres que dejaron todo para vivir con Dios en el desierto, contados por alguien que los vio o habló con sus discípulos.',
   'El capítulo diecisiete está dedicado a Macario de Egipto. Paladio cuenta que vivió noventa años, sesenta en el desierto, y que lo llamaban «el joven anciano». Narra cómo aconsejaba, cómo corregía con mansedumbre y cómo Dios obraba por medio de su oración.',
   'Al lado de Macario aparecen otros padres y también madres del desierto, como Melania la anciana. Así se ve que la vida monástica no era cosa de unos pocos héroes, sino una comunidad grande que buscaba a Dios.',
   'Paladio escribe con sencillez y con humor. No idealiza: también cuenta las tentaciones y las caídas de los monjes, y cómo se levantaban.',
   'La traducción inglesa de 1918 se lee gratis en tertullian.org. Para un cuarto de hora, lee solo el capítulo diecisiete, sobre Macario de Egipto.']},
  'en': {'title': 'The Lausiac History', 'paras': [
   'Palladius was born in Galatia, in present-day Turkey, around 363. As a young man he went to Egypt and lived several years with the desert monks, among them Evagrius. Later he became bishop of Helenopolis.',
   'Around 420 he wrote this book for Lausus, a high official at the court of Constantinople. That is why it is called “Lausiac”: the history written for Lausus.',
   'The book is not a treatise. It is a gallery of portraits: men and women who left everything to live with God in the desert, told by someone who saw them or spoke with their disciples.',
   'Chapter seventeen is devoted to Macarius of Egypt. Palladius says he lived ninety years, sixty in the desert, and was called “the aged youth.” He tells how he counseled, how he corrected gently and how God worked through his prayer.',
   'Beside Macarius appear other desert fathers and mothers, such as Melania the Elder. One sees that monastic life was not for a few heroes, but a large community seeking God.',
   'Palladius writes simply and with humor. He does not idealize: he also tells of the monks’ temptations and falls, and how they rose again.',
   'The 1918 English translation is free to read at tertullian.org. For a quarter of an hour, read just chapter seventeen, on Macarius of Egypt.']}}}

if __name__ == '__main__':
    build(D)
