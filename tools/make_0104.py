import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 4 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-04'}
B16 = {'label': 'Benedicto XVI · Catequesis sobre Ángela de Foligno, 13 de octubre de 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20101013.html'}
B16EN = {'label': 'Benedict XVI · General Audience on Angela of Foligno, October 13, 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2010/documents/hf_ben-xvi_aud_20101013.html'}
EWTN = {'label': 'EWTN · Santa Ángela de Foligno', 'url': 'https://www.ewtn.com/es/catolicismo/santos/angela-de-foligno-14768'}
CAN = {'label': 'EWTN Noticias · El papa inscribe en el libro de los santos a la mística franciscana', 'url': 'https://www.ewtnnews.com/es/perfiles/el-papa-inscribe-en-el-libro-de-los-santos-a-mistica-franciscana?redirectedfrom=aci-prensa'}
GUT = {'label': 'Le livre des visions et instructions de la bienheureuse Angèle de Foligno (Project Gutenberg, en francés)', 'url': 'https://www.gutenberg.org/ebooks/66894'}

AM = ('Santa Ángela de Foligno, / tú viviste mucho tiempo lejos de Dios, / entre fiestas y vanidades. // '
      'Pero un día pediste ayuda / y empezaste de nuevo. / Confesaste tu vida entera / y te pusiste en camino. // '
      'Ruega por los que hoy quieren volver a Dios / y no saben por dónde empezar. / Que no les falte un confesor bueno / ni una mano amiga. // '
      'Acompaña a los que han perdido a los suyos / y sienten que se quedaron solos: / que encuentren consuelo en Dios. // '
      'Enséñanos a mirar a Cristo en la cruz / hasta entender cuánto nos ama. // '
      'Y que, como tú, / sirvamos a los pobres y a los enfermos / con las manos y con el corazón. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Ángela decía / que cuanto más perfectamente vemos a Dios, / más perfectamente lo amamos. // '
      'Antes de dormir, / mira un crucifijo un momento, / sin decir nada. / Deja que él te mire. // '
      'Si hoy algo te pesa, / entrégaselo. / Ángela vivió muchos años lejos de Dios / y él la esperó con paciencia. / Nunca es tarde para empezar de nuevo. // Piensa también en alguien que sufre / y ponlo en sus manos. // '
      'Santa Ángela, / ruega por nosotros / y cuida nuestro descanso. // Amén.')
PR_EN = ('Saint Angela of Foligno, you lived a long time far from God, among parties and vanities. But one day you asked for help and began again. You confessed your whole life and set out. '
         'Pray for those who want to return to God today and do not know where to begin. May they not lack a good confessor or a friendly hand. Stay with those who have lost their loved ones '
         'and feel they have been left alone: may they find comfort in God. Teach us to look at Christ on the cross until we understand how much he loves us. And may we, like you, serve the poor and the sick with our hands and our hearts. Amen.')

D = {'date': '2027-01-04', 'slug': 'santa-angela-de-foligno', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santa Ángela de Foligno', 'title': 'Laica franciscana y mística', 'am': AM, 'pm': PM,
  'liturgy': 'Feria del tiempo de Navidad · se recuerda a Santa Ángela de Foligno',
  'virtue': 'La conversión que empieza de nuevo',
  'gesture': 'Hoy mira un crucifijo en silencio durante un minuto y, si puedes, busca un momento para confesarte esta semana.',
  'life': ['Ángela nació hacia 1248 en Foligno, una ciudad de Umbria, en Italia, en una familia acomodada. Se casó a los veinte años y tuvo hijos. Durante años vivió entre comodidades y apariencias, y miraba con desprecio a los que lo dejaban todo para seguir a Cristo.',
           'Hacia 1285, después de pedir la ayuda de San Francisco de Asís, hizo una confesión general de toda su vida con un fraile franciscano. Fue el comienzo de una conversión lenta y profunda, que ella misma describió como un camino de muchos pasos.',
           'Pocos años después, en pocos meses, partieron su madre, su esposo y sus hijos. Ángela vendió sus bienes, se los dio a los pobres y en 1291 entró en la Tercera Orden de San Francisco. Se dedicó a la oración y al cuidado de los enfermos.',
           'Su confesor puso por escrito lo que ella le contaba de su experiencia de Dios, y así nació «El libro de la beata Ángela». Muchos la buscaban como maestra espiritual. Partió en Foligno el 4 de enero de 1309. El papa Francisco extendió su culto a toda la Iglesia en 2013.'],
  'facts': ['Ángela nació hacia 1248 en Foligno y partió allí el 4 de enero de 1309, según Benedicto XVI.', 'Entró en la Tercera Orden de San Francisco en 1291, después de perder a su madre, a su esposo y a sus hijos.', 'El 9 de octubre de 2013 el papa Francisco extendió su culto litúrgico a toda la Iglesia, sin el milagro que normalmente se pide.'],
  'book': {'title': 'El libro de la beata Ángela de Foligno', 'author': 'Santa Ángela de Foligno y su confesor, hacia 1300', 'quote': 'Cuánto más perfecta y puramente vemos, tanto más perfecta y puramente amamos.', 'cite': 'Instrucción III, citada por Benedicto XVI', 'note': 'Lo que Ángela contó de su conversión y de su experiencia de Dios, escrito por su confesor franciscano. Le valió el nombre de «maestra de teólogos».'},
  'sources': [B16, EWTN, CAN],
  'nameNote': '«Ángela» viene del griego ángelos, «mensajero».'},
 'en': {'name': 'Saint Angela of Foligno', 'title': 'Franciscan laywoman and mystic', 'prayer': PR_EN,
  'liturgy': 'Christmas weekday · Saint Angela of Foligno is remembered',
  'virtue': 'The conversion that begins again',
  'gesture': 'Today look at a crucifix in silence for a minute and, if you can, find a moment for confession this week.',
  'life': ['Angela was born around 1248 in Foligno, a town in Umbria, Italy, into a well-off family. She married at twenty and had children. For years she lived among comforts and appearances, and looked down on those who left everything to follow Christ.',
           'Around 1285, after asking Saint Francis of Assisi for help, she made a general confession of her whole life to a Franciscan friar. It was the start of a slow and deep conversion, which she herself described as a path of many steps.',
           'A few years later, within a few months, her mother, her husband and her children died. Angela sold her goods, gave them to the poor and in 1291 entered the Third Order of Saint Francis. She gave herself to prayer and to caring for the sick.',
           'Her confessor wrote down what she told him of her experience of God, and so “The Book of Blessed Angela” was born. Many sought her as a spiritual teacher. She went home to God in Foligno on January 4, 1309. Pope Francis extended her cult to the whole Church in 2013.'],
  'facts': ['Angela was born around 1248 in Foligno and died there on January 4, 1309, according to Benedict XVI.', 'She entered the Third Order of Saint Francis in 1291, after losing her mother, her husband and her children.', 'On October 9, 2013, Pope Francis extended her liturgical cult to the whole Church, without the miracle normally required.'],
  'book': {'title': 'The Book of Blessed Angela of Foligno', 'author': 'Saint Angela of Foligno and her confessor, around 1300', 'quote': 'The more perfectly and purely we see, the more perfectly and purely we love.', 'cite': 'Instruction III, quoted by Benedict XVI', 'note': 'What Angela told of her conversion and her experience of God, written down by her Franciscan confessor. It earned her the name “teacher of theologians.”'},
  'sources': [B16EN, CAN],
  'nameNote': '“Angela” comes from the Greek ángelos, “messenger.”'},
 'short': {
  'it': ('Sant’Angela da Foligno', 'Laica francescana e mistica', 'Oggi guarda un crocifisso in silenzio per un minuto.', 'Sant’Angela, prega per chi vuole tornare a Dio e non sa da dove cominciare. Insegnaci a guardare Cristo in croce. Amen.', 'Dopo una confessione generale, nel 1291 entrò nel Terz’Ordine di San Francesco.', 'La conversione che ricomincia'),
  'pt': ('Santa Ângela de Foligno', 'Leiga franciscana e mística', 'Hoje olha para um crucifixo em silêncio durante um minuto.', 'Santa Ângela, roga pelos que querem voltar a Deus e não sabem por onde começar. Ensina-nos a olhar para Cristo na cruz. Amém.', 'Depois de uma confissão geral, em 1291 entrou na Ordem Terceira de São Francisco.', 'A conversão que recomeça'),
  'fr': ('Sainte Angèle de Foligno', 'Laïque franciscaine et mystique', 'Aujourd’hui, regarde un crucifix en silence pendant une minute.', 'Sainte Angèle, prie pour ceux qui veulent revenir à Dieu et ne savent pas par où commencer. Apprends-nous à regarder le Christ en croix. Amen.', 'Après une confession générale, elle entra en 1291 dans le Tiers-Ordre de saint François.', 'La conversion qui recommence'),
  'de': ('Heilige Angela von Foligno', 'Franziskanische Laiin und Mystikerin', 'Schau heute eine Minute lang schweigend auf ein Kreuz.', 'Heilige Angela, bitte für alle, die zu Gott zurückkehren wollen und nicht wissen, wo sie anfangen sollen. Lehre uns, auf Christus am Kreuz zu schauen. Amen.', 'Nach einer Lebensbeichte trat sie 1291 in den Dritten Orden des heiligen Franziskus ein.', 'Die Umkehr, die neu beginnt'),
  'la': ('Sancta Angela Fulginatensis', 'Laica Franciscana et mystica', 'Hodie crucifixum in silentio aspice.', 'Sancta Angela, ora pro iis qui ad Deum redire volunt. Amen.', 'Anno 1291 in Tertium Ordinem Sancti Francisci ingressa est.', 'Conversio quae iterum incipit')},
 'bookShort': ('Liber Beatae Angelae', 'S. Angela Fulginatensis'),
 'names': {'la': 'Angela', 'es': 'Ángela', 'it': 'Angela', 'pt': 'Ângela', 'fr': 'Angèle', 'en': 'Angela', 'de': 'Angela', 'pl': 'Aniela', 'tl': 'Angela', 'sw': 'Angela'},
 'feast': k('4 de enero', 'January 4', '4 gennaio', '4 de janeiro', '4 janvier', '4. Januar', 'Die IV Ianuarii'),
 'places': [
  {'lat': 42.9561, 'lon': 12.7033, 'year': '1309', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Foligno', 'Nace, se convierte, sirve a los pobres y parte en 1309.'), ('en', 'Foligno', 'Born, converted, serves the poor and goes home to God in 1309.'), ('it', 'Foligno', 'Nasce, si converte e serve i poveri.'), ('pt', 'Foligno', 'Nasce, converte-se e serve os pobres.'), ('fr', 'Foligno', 'Elle naît, se convertit et sert les pauvres.'), ('de', 'Foligno', 'Geboren, bekehrt, im Dienst an den Armen.'), ('la', 'Fulginium', 'Nascitur et pauperibus servit.')]}},
  {'lat': 43.0707, 'lon': 12.6196, 'year': '', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Asís', 'Peregrina a la ciudad de San Francisco, a quien había pedido ayuda.'), ('en', 'Assisi', 'Pilgrimage to the town of Saint Francis, whose help she had asked.'), ('it', 'Assisi', 'Pellegrina alla città di San Francesco.'), ('pt', 'Assis', 'Peregrina à cidade de São Francisco.'), ('fr', 'Assise', 'Pèlerinage dans la ville de saint François.'), ('de', 'Assisi', 'Pilgerfahrt in die Stadt des heiligen Franziskus.'), ('la', 'Assisium', 'Peregrinatio ad urbem Sancti Francisci.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Ángela de Foligno', 'lead': 'El cántico de San Francisco y dos laudes del Laudario de Cortona, los cantos que los laicos franciscanos de Umbria cantaban en tiempos de Ángela.'},
                'en': {'title': 'Music for Saint Angela of Foligno', 'lead': 'Saint Francis’s canticle and two laude from the Cortona Laudario, songs Franciscan lay people in Umbria sang in Angela’s time.'}},
 'hymns': [
  {'title': 'Cántico de las criaturas', 'lang': 'it', 'sub': k('San Francisco de Asís, hacia 1225', 'Saint Francis of Assisi, around 1225', 'San Francesco d’Assisi, 1225 circa', 'São Francisco de Assis, c. 1225', 'Saint François d’Assise, vers 1225', 'Franz von Assisi, um 1225', 'S. Franciscus Assisiensis'),
   'note': k('«Alabado seas, mi Señor, con todas tus criaturas»: el canto de alabanza de Francisco, el santo a quien Ángela pidió ayuda para empezar de nuevo.', '“Praised be you, my Lord, with all your creatures”: the song of praise of Francis, the saint Angela asked for help to begin again.', '', '', '', '', ''),
   'listen': [listen('Maria Vision Italia', 'chant', 'https://www.youtube.com/watch?v=WdAjXNPFCo8')]},
  {'title': 'Amor dolce senza pare', 'lang': 'it', 'sub': k('Laudario de Cortona, siglo XIII', 'Cortona Laudario, 13th century', 'Laudario di Cortona, XIII secolo', 'Laudário de Cortona, século XIII', 'Laudario de Cortone, XIIIᵉ siècle', 'Laudario von Cortona, 13. Jahrhundert', 'Laudarium Cortonense'),
   'note': k('«Amor dulce sin igual»: una lauda en italiano antiguo dirigida a Cristo, como las que cantaban las cofradías de laicos en Umbria y Toscana.', '“Sweet love without equal”: a lauda in old Italian addressed to Christ, like those sung by lay confraternities in Umbria and Tuscany.', '', '', '', '', ''),
   'listen': [listen('Coro Dulcis Memoria', 'choir', 'https://www.youtube.com/watch?v=nbYYp2ZnL8o')]},
  {'title': 'Laudar vollio per amore', 'lang': 'it', 'sub': k('Laudario de Cortona, siglo XIII', 'Cortona Laudario, 13th century', 'Laudario di Cortona, XIII secolo', 'Laudário de Cortona, século XIII', 'Laudario de Cortone, XIIIᵉ siècle', 'Laudario von Cortona, 13. Jahrhundert', 'Laudarium Cortonense'),
   'note': k('«Quiero alabar por amor»: otra lauda del mismo cancionero, dedicada a San Francisco.', '“I want to praise out of love”: another lauda from the same songbook, in honor of Saint Francis.', '', '', '', '', ''),
   'listen': [listen('Eric Boulanger', 'chant', 'https://www.youtube.com/watch?v=KvVknIxmvZk')]}],
 'playlistLabel': k('Santa Ángela: escucha las tres piezas seguidas', 'Saint Angela: play all three pieces', 'Sant’Angela: ascolta tutti i brani', 'Santa Ângela: ouve todas as peças', 'Sainte Angèle : écoute les trois pièces', 'Heilige Angela: alle Stücke anhören', 'S. Angela: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, B16EN | {'lang': 'en'}, GUT | {'lang': 'fr'}],
  'es': {'title': 'El libro de la beata Ángela de Foligno', 'paras': [
   'El libro de Ángela de Foligno se escribió a finales del siglo XIII y comienzos del XIV. Ángela le contaba a su confesor, un fraile franciscano, lo que vivía en la oración, y él lo ponía por escrito en latín, a veces sin entenderlo del todo.',
   'Tiene dos partes. La primera, llamada «Memorial», cuenta su conversión y su camino hacia Dios en una serie de pasos. La segunda reúne «Instrucciones», enseñanzas y cartas para los discípulos que la buscaban como madre espiritual.',
   'La idea central es que la conversión es un camino largo y verdadero: empieza por reconocer el propio pecado, pasa por la confesión y el desprendimiento, y llega a contemplar a Cristo crucificado y a descubrir cuánto nos ama.',
   'Benedicto XVI dedicó a Ángela una catequesis en 2010 y destacó su frase de que «cuánto más perfecta y puramente vemos, tanto más perfecta y puramente amamos». Por la profundidad de su experiencia se la llamó «maestra de teólogos».',
   'Siguen sirviendo dos ideas: que nunca es tarde para volver a Dios, aunque uno haya vivido mucho tiempo lejos; y que mirar a Cristo en la cruz no es un ejercicio triste, sino la manera de entender el amor.',
   'Para un cuarto de hora, lee la catequesis de Benedicto XVI, que resume su vida y su libro en un texto breve y gratuito. Si lees francés, la traducción clásica de Ernest Hello está libre en Project Gutenberg.']},
  'en': {'title': 'The Book of Blessed Angela of Foligno', 'paras': [
   'Angela of Foligno’s book was written at the end of the 13th century and the start of the 14th. Angela told her confessor, a Franciscan friar, what she lived in prayer, and he wrote it down in Latin, sometimes without fully understanding it.',
   'It has two parts. The first, called the “Memorial,” tells of her conversion and her path to God in a series of steps. The second gathers “Instructions,” teachings and letters for the disciples who sought her as a spiritual mother.',
   'The central idea is that conversion is a long and real path: it begins by recognizing one’s own sin, passes through confession and detachment, and reaches the contemplation of Christ crucified and the discovery of how much he loves us.',
   'Benedict XVI devoted a catechesis to Angela in 2010 and highlighted her words: “The more perfectly and purely we see, the more perfectly and purely we love.” For the depth of her experience she was called “teacher of theologians.”',
   'Two ideas still help: that it is never too late to return to God, even after a long time far away; and that looking at Christ on the cross is not a sad exercise but the way to understand love.',
   'For a quarter of an hour, read Benedict XVI’s catechesis, which sums up her life and her book in a short, free text. If you read French, Ernest Hello’s classic translation is free on Project Gutenberg.']}}}

if __name__ == '__main__':
    build(D)
