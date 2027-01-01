import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 22 de mayo de 2027: Santa Rita de Casia', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-22'}
VN = {'label': 'Vatican News · Santos del 22 de mayo: Santa Rita de Casia', 'url': 'https://www.vaticannews.va/es/santos/05/22.html'}
VS = {'label': 'Estado de la Ciudad del Vaticano · Santo del día: Santa Rita de Casia', 'url': 'https://vaticanstate.va/en/state-and-government/general-informations/saint-of-the-day/2010-may-22-saint-rita-of-cascia.html'}
JP = {'label': 'Juan Pablo II · Discurso a los peregrinos de Santa Rita, 20 de mayo de 2000 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/speeches/2000/apr-jun/documents/hf_jp-ii_spe_20000520_santa-rita.html'}
JPEN = {'label': 'John Paul II · Address to the pilgrims of Saint Rita, May 20, 2000 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/speeches/2000/apr-jun/documents/hf_jp-ii_spe_20000520_santa-rita.html'}

AM = ('Señor Jesús, / hoy te presentaron unos niños para que los tocaras, / y los discípulos los regañaban. / Tú te enfadaste y les dijiste: / dejad que los niños se acerquen a mí, / no se lo impidáis, / porque de los que son como ellos es el reino de Dios. / El que no reciba el reino de Dios como un niño, / no entrará en él. / Y los abrazabas / y los bendecías imponiéndoles las manos. // '
      'Señor, / dame un corazón de niño, / que confía en ti aunque no entienda todo. / Como Santa Rita, / enséñame a perdonar a los que me hieren, / a poner paz donde hay rencor, / y a no perder la esperanza / en lo que parece imposible. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / la misericordia del Señor dura por siempre / para los que lo temen. // '
      'Hoy recordamos a Santa Rita de Casia. / Fue esposa, madre, viuda y monja. / Perdonó a los que le quitaron a su esposo / y puso paz entre familias enfrentadas. / La llaman la santa de los imposibles. // '
      'Esta noche, / antes de dormir, / pide a Dios por una familia que está dividida. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today people were bringing children to you that you might touch them, and the disciples rebuked them. You were indignant and said to them: let the children come to me; do not prevent them, for the kingdom of God belongs to such as these. Whoever does not accept the kingdom of God like a child will not enter it. And you embraced them and blessed them, placing your hands on them. '
         'Lord, give me a child’s heart, one that trusts you even without understanding everything. Like Saint Rita, teach me to forgive those who hurt me, to bring peace where there is resentment, and not to lose hope in what seems impossible. Amen.')

D = {'date': '2027-05-22', 'slug': 'santa-rita-de-casia', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santa Rita de Casia, religiosa', 'title': 'La santa de los imposibles', 'am': AM, 'pm': PM,
  'liturgy': 'Santa Rita de Casia · Eclo 17,1-15; Sal 102; Mc 10,13-16',
  'virtue': 'Perdón',
  'gesture': 'Hoy da el primer paso para hacer las paces con alguien.',
  'life': ['Rita nació en 1381 en Roccaporena, un pueblito cerca de Casia, en la región italiana de Umbría. Hacia los dieciséis años se casó con Paolo Mancini, y tuvieron dos hijos.',
           'Eran tiempos de venganzas entre familias. Hacia 1406 su esposo perdió la vida en una emboscada. Rita perdonó a los responsables y rezó para que sus hijos no buscaran venganza. Poco después, los dos muchachos partieron también a la casa del Padre por una enfermedad.',
           'Rita quiso entrar en el monasterio agustino de Santa María Magdalena, en Casia. La rechazaron tres veces, hasta que la aceptaron hacia 1407, después de que ella ayudó a reconciliar a las familias enfrentadas. Allí vivió cuarenta años de oración y penitencia.',
           'En 1432, mientras rezaba ante un crucifijo, le apareció en la frente una herida como de espina, que llevó el resto de su vida. Cuenta la tradición que en enero de 1457, en pleno invierno, pidió una rosa del huerto de su casa, y la encontraron florecida. Partió en la noche del 21 al 22 de mayo de 1457, y León XIII la canonizó en 1900.'],
  'facts': ['Fue esposa, madre, viuda y monja agustina.', 'Perdonó a quienes le quitaron a su esposo.', 'León XIII la canonizó en 1900.'],
  'book': {'title': 'Discurso a los peregrinos de Santa Rita', 'author': 'San Juan Pablo II, 2000', 'quote': 'El estigma que brilla en su frente es la autenticación de su madurez cristiana.', 'cite': 'Discurso del 20 de mayo de 2000', 'note': 'San Juan Pablo II habló a los devotos de Santa Rita en el centenario de su canonización, cuando sus restos fueron llevados a Roma.'},
  'sources': [EV, VN, VS, JP],
  'nameNote': 'Rita es el diminutivo italiano de Margarita, del griego «margarítes»: perla.'},
 'en': {'name': 'Saint Rita of Cascia, Religious', 'title': 'The saint of the impossible', 'prayer': PR_EN,
  'liturgy': 'Saint Rita of Cascia · Sir 17:1-15; Ps 103; Mk 10:13-16',
  'virtue': 'Forgiveness',
  'gesture': 'Today take the first step to make peace with someone.',
  'life': ['Rita was born in 1381 in Roccaporena, a village near Cascia, in the Italian region of Umbria. At about sixteen she married Paolo Mancini, and they had two sons.',
           'Those were times of feuds between families. Around 1406 her husband lost his life in an ambush. Rita forgave those responsible and prayed that her sons would not seek revenge. Soon after, both young men also went home to the Father because of an illness.',
           'Rita wished to enter the Augustinian monastery of Saint Mary Magdalene in Cascia. She was refused three times, until she was accepted around 1407, after she helped reconcile the feuding families. There she lived forty years of prayer and penance.',
           'In 1432, while praying before a crucifix, a wound like that of a thorn appeared on her forehead, and she bore it for the rest of her life. Tradition says that in January 1457, in the middle of winter, she asked for a rose from her home garden, and it was found in bloom. She went home to God on the night of May 21 to 22, 1457, and Leo XIII canonized her in 1900.'],
  'facts': ['She was a wife, mother, widow and Augustinian nun.', 'She forgave those who took her husband from her.', 'Leo XIII canonized her in 1900.'],
  'book': {'title': 'Address to the pilgrims of Saint Rita', 'author': 'Saint John Paul II, 2000', 'quote': '', 'cite': '', 'note': 'Saint John Paul II spoke to Saint Rita’s devotees on the centenary of her canonization, when her remains were brought to Rome.'},
  'sources': [VS, JPEN],
  'nameNote': 'Rita is the Italian diminutive of Margaret, from the Greek “margarites”: pearl.'},
 'short': {
  'it': ('Santa Rita da Cascia, religiosa', 'La santa degli impossibili', 'Oggi fa’ il primo passo per fare pace con qualcuno.', 'Signore, insegnami a perdonare. Amen.', 'Canonizzata da Leone XIII nel 1900.', 'Perdono'),
  'pt': ('Santa Rita de Cássia, religiosa', 'A santa dos impossíveis', 'Hoje dá o primeiro passo para fazer as pazes com alguém.', 'Senhor, ensina-me a perdoar. Amém.', 'Canonizada por Leão XIII em 1900.', 'Perdão'),
  'fr': ('Sainte Rita de Cascia, religieuse', 'La sainte des causes impossibles', 'Aujourd’hui, fais le premier pas pour te réconcilier avec quelqu’un.', 'Seigneur, apprends-moi à pardonner. Amen.', 'Canonisée par Léon XIII en 1900.', 'Pardon'),
  'de': ('Heilige Rita von Cascia, Ordensfrau', 'Die Heilige der unmöglichen Fälle', 'Mach heute den ersten Schritt zur Versöhnung.', 'Herr, lehre mich vergeben. Amen.', 'Von Leo XIII. 1900 heiliggesprochen.', 'Vergebung'),
  'la': ('Sancta Rita de Cassia, religiosa', 'Sancta rerum impossibilium', 'Hodie primum gradum ad pacem fac.', 'Domine, doce me ignoscere. Amen.', 'A Leone XIII canonizata.', 'Venia')},
 'bookShort': ('Allocutio ad peregrinos S. Ritae', 'Ioannes Paulus II'),
 'names': {'la': 'Rita', 'es': 'Rita', 'it': 'Rita', 'pt': 'Rita', 'fr': 'Rita', 'en': 'Rita', 'de': 'Rita', 'pl': 'Rita', 'tl': 'Rita', 'sw': 'Rita'},
 'feast': k('22 de mayo', 'May 22', '22 maggio', '22 de maio', '22 mai', '22. Mai', 'XI Kalendas Iunias'),
 'places': [
  {'lat': 42.7567, 'lon': 13.0283, 'year': '1381', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roccaporena', 'Su pueblo natal y su huerto.'), ('en', 'Roccaporena', 'Her birthplace and garden.'), ('it', 'Roccaporena', 'Paese natale.'), ('pt', 'Roccaporena', 'Terra natal.'), ('fr', 'Roccaporena', 'Village natal.'), ('de', 'Roccaporena', 'Geburtsort.'), ('la', 'Roccaporena', 'Patria eius.')]}},
  {'lat': 42.7184, 'lon': 13.0137, 'year': '1457', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Casia, monasterio de Santa María Magdalena', 'Cuarenta años de oración.'), ('en', 'Cascia, monastery of Saint Mary Magdalene', 'Forty years of prayer.'), ('it', 'Cascia, monastero', 'Quarant’anni di preghiera.'), ('pt', 'Cássia, mosteiro', 'Quarenta anos de oração.'), ('fr', 'Cascia, monastère', 'Quarante ans de prière.'), ('de', 'Cascia, Kloster', 'Vierzig Jahre Gebet.'), ('la', 'Cassia, monasterium', 'Oratio.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Rita', 'lead': '«Da pacem, Domine», de Arvo Pärt, «danos la paz, Señor», para la mujer que puso paz entre familias; «Veni sponsa Christi», de Palestrina, para la monja agustina, e «In pace in idipsum», de Tallis, «en paz me acuesto y me duermo».'},
                'en': {'title': 'Music for Saint Rita', 'lead': 'Arvo Pärt’s “Da pacem, Domine,” “give us peace, Lord,” for the woman who made peace between families; Palestrina’s “Veni sponsa Christi,” for the Augustinian nun; and Tallis’s “In pace in idipsum,” “in peace I will lie down and sleep.”'}},
 'hymns': [
  {'title': 'Da pacem Domine · Pärt', 'lang': 'la', 'sub': k('Antífona por la paz', 'Antiphon for peace', 'Antifona per la pace', 'Antífona pela paz', 'Antienne pour la paix', 'Antiphon um Frieden', 'Antiphona'),
   'note': k('«Danos la paz, Señor, en nuestros días»: la oración de quien perdonó en medio de la venganza.', '“Give peace, Lord, in our days”: the prayer of one who forgave amid revenge.', '', '', '', '', ''),
   'listen': [listen('Coro de Cámara de la Filarmónica de Estonia, Paul Hillier', 'choir', 'https://www.youtube.com/watch?v=YOpa5Ec3i4s')]},
  {'title': 'Veni sponsa Christi · Palestrina', 'lang': 'la', 'sub': k('Motete para vírgenes y religiosas', 'Motet for virgins and religious', 'Mottetto per le vergini', 'Moteto para virgens', 'Motet pour les vierges', 'Motette für Jungfrauen', 'Motettum'),
   'note': k('«Ven, esposa de Cristo, recibe la corona»: para la viuda que se consagró a Dios.', '“Come, bride of Christ, receive the crown”: for the widow who consecrated herself to God.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=Gxp61-ugquc')]},
  {'title': 'In pace in idipsum · Tallis', 'lang': 'la', 'sub': k('Responsorio de Completas', 'Compline responsory', 'Responsorio di Compieta', 'Responsório das Completas', 'Répons des Complies', 'Responsorium der Komplet', 'Responsorium'),
   'note': k('«En paz me acuesto y en seguida me duermo»: la paz de quien confía en Dios.', '“In peace I will lie down and sleep at once”: the peace of one who trusts in God.', '', '', '', '', ''),
   'listen': [listen('Andrew Carwood', 'polyphony', 'https://www.youtube.com/watch?v=Igkl4mU6ArA')]}],
 'playlistLabel': k('Santa Rita: escucha las tres piezas seguidas', 'Saint Rita: play all three pieces', 'Santa Rita: ascolta tutti i brani', 'Santa Rita: ouve todas as peças', 'Sainte Rita : écoute les trois pièces', 'Hl. Rita: alle Stücke anhören', 'S. Rita: omnia audi'),
 'bookDeep': {'links': [JP | {'lang': 'es'}, JPEN | {'lang': 'en'}],
  'es': {'title': 'Discurso a los peregrinos de Santa Rita', 'paras': [
   'El 20 de mayo de 2000, en el centenario de su canonización, los restos de Santa Rita fueron llevados a Roma, y San Juan Pablo II recibió a miles de sus devotos en la plaza de San Pedro.',
   'El Papa dijo que era como si el santuario de Casia se hubiera trasladado ese día a la plaza de San Pedro.',
   'Presenta a Rita como esposa, madre, viuda y monja, y explica que su fe en Cristo le dio fuerza para ser mujer de paz en todas las circunstancias de su vida.',
   'Habla de su humildad y su obediencia, que la hicieron cada vez más parecida a Cristo crucificado. El estigma de su frente, dice, es la señal de su madurez cristiana.',
   'Explica que Rita no aceptó el sufrimiento con resignación, sino con amor, y que su perdón nació de su unión con Cristo. Su espiritualidad, formada por San Agustín, la hizo abogada de los pobres y de los que han perdido la esperanza.',
   'Usa la imagen de la rosa y la espina: pide a los devotos que respondan a las espinas de la vida con perdón y entrega, y que sean testigos de esperanza, sobre todo en las familias.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Address to the pilgrims of Saint Rita', 'paras': [
   'On May 20, 2000, the centenary of her canonization, Saint Rita’s remains were brought to Rome, and Saint John Paul II received thousands of her devotees in Saint Peter’s Square.',
   'The Pope said it was as if the shrine of Cascia had moved that day to Saint Peter’s Square.',
   'He presents Rita as wife, mother, widow and nun, and explains that her faith in Christ gave her strength to be a woman of peace in every circumstance of her life.',
   'He speaks of her humility and obedience, which made her ever more like Christ crucified. The stigma on her forehead, he says, is the sign of her Christian maturity.',
   'He explains that Rita did not accept suffering with resignation, but with love, and that her forgiveness was born of her union with Christ. Her spirituality, shaped by Saint Augustine, made her an advocate of the poor and of those who have lost hope.',
   'He uses the image of the rose and the thorn: he asks devotees to answer life’s thorns with forgiveness and self-giving, and to be witnesses of hope, above all in families.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
