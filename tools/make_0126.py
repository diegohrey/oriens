import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 26 de enero de 2027: San Timoteo y San Tito', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-26'}
B16 = {'label': 'Benedicto XVI · Audiencia general del 13 de diciembre de 2006: Timoteo y Tito (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20061213.html'}
B16EN = {'label': 'Benedict XVI · General Audience of December 13, 2006: Timothy and Titus (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20061213.html'}
B16P = {'label': 'Benedicto XVI · Audiencia general del 28 de enero de 2009: la visión teológica de las cartas pastorales (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2009/documents/hf_ben-xvi_aud_20090128.html'}

AM = ('San Timoteo y San Tito, / amigos y compañeros de San Pablo, / hoy la Iglesia los recuerda juntos. // '
      'Timoteo era joven, / hijo de una madre creyente, / y Pablo lo llamaba su querido hijo. / Tito venía de los griegos, / y Pablo le confió la paz de la comunidad de Corinto / y después la Iglesia de Creta. // '
      'Pablo le escribió a Timoteo: / reaviva el don de Dios que hay en ti, / porque Dios no nos dio un espíritu de cobardía, / sino de fortaleza, / de amor / y de buen juicio. // '
      'Hoy pedimos por nuestros obispos y sacerdotes. / Que no se cansen, / que no tengan miedo / y que cuiden a su pueblo con ternura. // '
      'Y por las madres y abuelas / que transmiten la fe en casa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Timoteo aprendió la fe de su madre y de su abuela, / antes de conocer a Pablo. // '
      'Esta noche da gracias por quien te enseñó a rezar. / Si todavía vive, / mañana díselo. / Si ya partió, / ponlo en las manos de Dios. // '
      'Y pide que el don que recibiste en tu bautismo / no se apague, / sino que arda más. // '
      'San Timoteo y San Tito, / rueguen por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Timothy and Saint Titus, friends and companions of Saint Paul, today the Church remembers you together. Timothy was young, the son of a believing mother, and Paul called him his dear son. Titus came from the Greeks, and Paul entrusted to him the peace of the community at Corinth and later the Church of Crete. '
         'Paul wrote to Timothy: rekindle the gift of God that is in you, for God did not give us a spirit of cowardice, but of power, of love and of self-control. '
         'Today we pray for our bishops and priests. May they not grow weary, may they not be afraid, and may they care for their people tenderly. And for the mothers and grandmothers who hand on the faith at home. Amen.')

D = {'date': '2027-01-26', 'slug': 'san-timoteo-y-san-tito', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San Timoteo y San Tito', 'title': 'Obispos, compañeros de San Pablo', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de San Timoteo y San Tito, obispos · 2 Tim 1,1-8 o Tit 1,1-5; Sal 96; Mc 3,31-35',
  'virtue': 'La fidelidad en el servicio',
  'gesture': 'Hoy da gracias a quien te enseñó a rezar, y si puedes, díselo.',
  'life': ['Timoteo nació en Listra, en la actual Turquía, de madre judía y padre pagano. Pablo lo conoció en su segundo viaje y lo tomó como compañero de misión. Lo acompañó en ciudades como Filipos, Tesalónica, Atenas, Corinto y Éfeso, y Pablo lo consideraba uno de sus colaboradores más cercanos.',
           'En la segunda carta a Timoteo, Pablo recuerda la fe sincera de su abuela Loida y de su madre Eunice, y le pide reavivar el don de Dios que recibió por la imposición de sus manos. Según el historiador Eusebio, Timoteo fue el primer obispo de Éfeso.',
           'Tito era de origen griego, es decir, no judío. Pablo lo llevó consigo al llamado Concilio de Jerusalén. Más tarde lo envió a Corinto para restablecer la paz con aquella comunidad y le encargó organizar la colecta para los cristianos pobres de Jerusalén.',
           'Las cartas pastorales presentan a Tito como responsable de la Iglesia de Creta, encargado de nombrar presbíteros en cada ciudad. Benedicto XVI dice que estos dos colaboradores de Pablo nos enseñan a servir al Evangelio con generosidad.'],
  'facts': ['Timoteo nació en Listra, de madre judía y padre pagano, recuerda Benedicto XVI.', 'Según Eusebio, Timoteo fue el primer obispo de Éfeso.', 'Pablo envió a Tito a Corinto para restablecer la paz con aquella comunidad.'],
  'book': {'title': 'Timoteo y Tito', 'author': 'Benedicto XVI, catequesis de 2006', 'quote': 'Nos enseñan a servir al Evangelio con generosidad.', 'cite': 'Benedicto XVI, 13 de diciembre de 2006', 'note': 'La catequesis de Benedicto XVI sobre los dos colaboradores de Pablo, con lo que sabemos de cada uno por las cartas y los Hechos.'},
  'sources': [EV, B16, B16P],
  'nameNote': '«Timoteo» viene del griego Timótheos, «el que honra a Dios». «Tito» es un nombre latino, Titus.'},
 'en': {'name': 'Saint Timothy and Saint Titus', 'title': 'Bishops, companions of Saint Paul', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saints Timothy and Titus, bishops · 2 Tim 1:1-8 or Titus 1:1-5; Ps 96; Mk 3:31-35',
  'virtue': 'Faithfulness in service',
  'gesture': 'Today give thanks for whoever taught you to pray, and if you can, tell them.',
  'life': ['Timothy was born in Lystra, in today’s Turkey, of a Jewish mother and a pagan father. Paul met him on his second journey and took him as a companion in mission. He went with Paul to cities such as Philippi, Thessalonica, Athens, Corinth and Ephesus, and Paul considered him one of his closest co-workers.',
           'In the second letter to Timothy, Paul recalls the sincere faith of his grandmother Lois and his mother Eunice, and asks him to rekindle the gift of God he received through the laying on of hands. According to the historian Eusebius, Timothy was the first bishop of Ephesus.',
           'Titus was of Greek origin, that is, not Jewish. Paul took him to the so-called Council of Jerusalem. Later he sent him to Corinth to restore peace with that community and entrusted him with organizing the collection for the poor Christians of Jerusalem.',
           'The pastoral letters present Titus as responsible for the Church of Crete, charged with appointing presbyters in every town. Benedict XVI says these two co-workers of Paul teach us to serve the Gospel generously.'],
  'facts': ['Timothy was born in Lystra, of a Jewish mother and a pagan father, as Benedict XVI recalls.', 'According to Eusebius, Timothy was the first bishop of Ephesus.', 'Paul sent Titus to Corinth to restore peace with that community.'],
  'book': {'title': 'Timothy and Titus', 'author': 'Benedict XVI, catechesis of 2006', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Paul’s two co-workers, with what we know of each from the letters and Acts.'},
  'sources': [B16EN],
  'nameNote': '“Timothy” comes from the Greek Timotheos, “one who honors God.” “Titus” is a Latin name.'},
 'short': {
  'it': ('Santi Timoteo e Tito', 'Vescovi, compagni di San Paolo', 'Oggi ringrazia chi ti ha insegnato a pregare.', 'Santi Timoteo e Tito, pregate per i nostri pastori. Amen.', 'Collaboratori di Paolo: Timoteo a Efeso, Tito a Creta.', 'La fedeltà nel servizio'),
  'pt': ('Santos Timóteo e Tito', 'Bispos, companheiros de São Paulo', 'Hoje agradece a quem te ensinou a rezar.', 'Santos Timóteo e Tito, rogai pelos nossos pastores. Amém.', 'Colaboradores de Paulo: Timóteo em Éfeso, Tito em Creta.', 'A fidelidade no serviço'),
  'fr': ('Saints Timothée et Tite', 'Évêques, compagnons de saint Paul', 'Aujourd’hui, remercie celui qui t’a appris à prier.', 'Saints Timothée et Tite, priez pour nos pasteurs. Amen.', 'Collaborateurs de Paul : Timothée à Éphèse, Tite en Crète.', 'La fidélité dans le service'),
  'de': ('Heilige Timotheus und Titus', 'Bischöfe, Gefährten des Paulus', 'Danke heute dem, der dich beten gelehrt hat.', 'Heilige Timotheus und Titus, bittet für unsere Hirten. Amen.', 'Mitarbeiter des Paulus: Timotheus in Ephesus, Titus auf Kreta.', 'Treue im Dienst'),
  'la': ('Sancti Timotheus et Titus', 'Episcopi', 'Hodie gratias age ei qui te orare docuit.', 'Sancti Timothee et Tite, orate pro pastoribus nostris. Amen.', 'Pauli adiutores: Timotheus Ephesi, Titus in Creta.', 'Fidelitas in ministerio')},
 'bookShort': ('De Timotheo et Tito', 'Benedictus XVI'),
 'names': {'la': 'Timotheus · Titus', 'es': 'Timoteo · Tito', 'it': 'Timoteo · Tito', 'pt': 'Timóteo · Tito', 'fr': 'Timothée · Tite', 'en': 'Timothy · Titus', 'de': 'Timotheus · Titus', 'pl': 'Tymoteusz · Tytus', 'tl': 'Timoteo · Tito', 'sw': 'Timotheo · Tito'},
 'feast': k('26 de enero', 'January 26', '26 gennaio', '26 de janeiro', '26 janvier', '26. Januar', 'Die XXVI Ianuarii'),
 'places': [
  {'lat': 37.9497, 'lon': 27.3639, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Éfeso', 'Timoteo, según Eusebio primer obispo.'), ('en', 'Ephesus', 'Timothy, first bishop according to Eusebius.'), ('it', 'Efeso', 'Timoteo, primo vescovo.'), ('pt', 'Éfeso', 'Timóteo, primeiro bispo.'), ('fr', 'Éphèse', 'Timothée, premier évêque.'), ('de', 'Ephesus', 'Timotheus, erster Bischof.'), ('la', 'Ephesus', 'Timotheus episcopus.')]}},
  {'lat': 35.2401, 'lon': 24.8093, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Creta', 'Tito organiza la Iglesia de la isla.'), ('en', 'Crete', 'Titus organizes the Church of the island.'), ('it', 'Creta', 'Tito guida la Chiesa.'), ('pt', 'Creta', 'Tito guia a Igreja.'), ('fr', 'Crète', 'Tite guide l’Église.'), ('de', 'Kreta', 'Titus leitet die Kirche.'), ('la', 'Creta', 'Titus Ecclesiam regit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Timoteo y San Tito', 'lead': 'El canto a los obispos de Bruckner, «He aquí el gran sacerdote», y el salmo 96 del día, «Cantad al Señor un cántico nuevo», en la música de Hassler.'},
                'en': {'title': 'Music for Saints Timothy and Titus', 'lead': 'Bruckner’s hymn for bishops, “Behold the great priest,” and the day’s Psalm 96, “Sing to the Lord a new song,” set by Hassler.'}},
 'hymns': [
  {'title': 'Ecce sacerdos magnus · Bruckner', 'lang': 'la', 'sub': k('Antífona para la llegada del obispo', 'Antiphon for the bishop’s arrival', 'Antifona per il vescovo', 'Antífona para o bispo', 'Antienne pour l’évêque', 'Antiphon zum Empfang des Bischofs', 'Antiphona'),
   'note': k('«He aquí el gran sacerdote, que en sus días agradó a Dios»: el canto con que se recibe a un obispo, en la versión solemne de Anton Bruckner.', '“Behold the great priest, who in his days pleased God”: the chant for welcoming a bishop, in Anton Bruckner’s solemn setting.', '', '', '', '', ''),
   'latin': ['Ecce sacerdos magnus,\nqui in diebus suis placuit Deo.'],
   'tr': k(['He aquí el gran sacerdote,\nque en sus días agradó a Dios.'], ['Behold the great priest,\nwho in his days pleased God.'], [''], [''], [''], [''], ['']),
   'listen': [listen('John Eliot Gardiner', 'choir', 'https://www.youtube.com/watch?v=3cnO7FdWicc')]},
  {'title': 'Cantate Domino · Hassler', 'lang': 'la', 'sub': k('Motete sobre el salmo 96', 'Motet on Psalm 96', 'Mottetto sul salmo 96', 'Moteto sobre o salmo 96', 'Motet sur le psaume 96', 'Motette über Psalm 96', 'Motetum'),
   'note': k('El salmo responsorial de hoy, «Cantad al Señor un cántico nuevo», cantado por los dominicos de Toulouse.', 'Today’s responsorial psalm, “Sing to the Lord a new song,” sung by the Dominicans of Toulouse.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'choir', 'https://www.youtube.com/watch?v=La18GUTn1PI')]},
  {'title': 'Sancte Paule Apostole', 'lang': 'la', 'sub': k('Antífona gregoriana a San Pablo', 'Gregorian antiphon to Saint Paul', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('Al día siguiente de su conversión, la antífona al maestro de Timoteo y de Tito.', 'The day after his conversion, the antiphon to the teacher of Timothy and Titus.', '', '', '', '', ''),
   'listen': [listen('Polyphonia', 'chant', 'https://www.youtube.com/watch?v=2h4Hj25sLuE')]}],
 'playlistLabel': k('Timoteo y Tito: escucha las tres piezas seguidas', 'Timothy and Titus: play all three pieces', 'Timoteo e Tito: ascolta tutti i brani', 'Timóteo e Tito: ouve todas as peças', 'Timothée et Tite : écoute les trois pièces', 'Timotheus und Titus: alle Stücke anhören', 'Timotheus et Titus: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, B16EN | {'lang': 'en'}, B16P | {'lang': 'es'}],
  'es': {'title': 'Timoteo y Tito', 'paras': [
   'En su serie de catequesis sobre los apóstoles y los primeros discípulos, Benedicto XVI dedicó la audiencia del 13 de diciembre de 2006 a Timoteo y Tito, los dos colaboradores más cercanos de Pablo.',
   'De Timoteo cuenta que nació en Listra, de madre judía y padre pagano, y que acompañó a Pablo en varias ciudades. Destaca como un pastor de gran importancia, y según Eusebio fue el primer obispo de Éfeso. Algunas reliquias suyas se conservan desde 1239 en Térmoli, en Italia.',
   'De Tito dice que era griego, que Pablo lo llevó al encuentro de los apóstoles en Jerusalén y que lo envió a Corinto para restablecer la paz. Después le encargó la colecta para los cristianos de Jerusalén, y las cartas pastorales lo presentan como obispo de Creta.',
   'El Papa no se queda en los datos: ve en ellos dos hombres que se pusieron a disposición de otro, que viajaron, mediaron y cuidaron comunidades sin buscar protagonismo.',
   'Por eso concluye que nos enseñan a servir al Evangelio con generosidad.',
   'Siguen sirviendo dos ideas: que la fe se aprende muchas veces en casa, como Timoteo de su madre y su abuela; y que hay un lugar para cada uno en la misión, aunque sea al lado de otro.',
   'Para un cuarto de hora, lee esta catequesis, gratis en la página del Vaticano. Si quieres más, la del 28 de enero de 2009 explica las cartas a Timoteo y a Tito.']},
  'en': {'title': 'Timothy and Titus', 'paras': [
   'In his series of catecheses on the apostles and first disciples, Benedict XVI devoted the audience of December 13, 2006, to Timothy and Titus, Paul’s two closest co-workers.',
   'Of Timothy he says he was born in Lystra, of a Jewish mother and a pagan father, and went with Paul to several cities. He stands out as a pastor of great importance, and according to Eusebius he was the first bishop of Ephesus. Some of his relics have been kept since 1239 at Termoli, in Italy.',
   'Of Titus he says he was Greek, that Paul took him to the meeting of the apostles in Jerusalem and sent him to Corinth to restore peace. Later he entrusted him with the collection for the Christians of Jerusalem, and the pastoral letters present him as bishop of Crete.',
   'The Pope does not stop at the facts: he sees two men who put themselves at the service of another, who travelled, mediated and cared for communities without seeking the limelight.',
   'So he concludes that they teach us to serve the Gospel generously.',
   'Two ideas still help: faith is often learned at home, as Timothy learned it from his mother and grandmother; and there is a place for everyone in mission, even if it is beside someone else.',
   'For a quarter of an hour, read this catechesis, free on the Vatican website.']}}}

if __name__ == '__main__':
    build(D)
