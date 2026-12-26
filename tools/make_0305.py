import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 5 de marzo de 2027: viernes de la III semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-05'}
VN = {'label': 'Vatican News · Santos del 5 de marzo: San Juan José de la Cruz', 'url': 'https://www.vaticannews.va/es/santos/03/05.html'}
CE = {'label': 'Catholic Encyclopedia · St. John Joseph of the Cross (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/08466a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. John Joseph of the Cross (New Advent)', 'url': CE['url']}
ET = {'label': 'Pablo VI · Evangelica testificatio, sobre la renovación de la vida religiosa, 29 de junio de 1971 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/es/apost_exhortations/documents/hf_p-vi_exh_19710629_evangelica-testificatio.html'}
ETEN = {'label': 'Paul VI · Evangelica testificatio, on the renewal of religious life, June 29, 1971 (vatican.va)', 'url': 'https://www.vatican.va/content/paul-vi/en/apost_exhortations/documents/hf_p-vi_exh_19710629_evangelica-testificatio.html'}

AM = ('San Juan José de la Cruz, / naciste en la isla de Ischia, / en una familia noble, / y a los dieciséis años / lo dejaste todo para ser fraile pobre. // '
      'Fuiste superior de tu convento, / pero pedías para ti / los trabajos más humildes de la casa. / Amabas a la Virgen María / y querías vivir una pobreza total. / Ayudaste a construir con tus manos / un convento nuevo, / y trabajaste por la unidad / de tu familia religiosa. // '
      'Hoy Jesús nos recuerda / el primer mandamiento: / amarás al Señor tu Dios / con todo tu corazón, / y a tu prójimo / como a ti mismo. // '
      'Señor, / enséñanos a amarte con todo el corazón, / y a servir a los demás / sin buscar el primer puesto. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El profeta Oseas nos dijo hoy: / vuelve, Israel, al Señor tu Dios. / Yo curaré tu infidelidad, / y te amaré de todo corazón. // '
      'Esta noche, / antes de dormir, / repasa tu día con calma. / Agradece un servicio pequeño que hiciste, / y pide perdón / por lo que faltó de amor. / Y mañana, / haz con alegría un servicio / que nadie te haya pedido. // '
      'San Juan José de la Cruz, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint John Joseph of the Cross, you were born on the island of Ischia, into a noble family, and at sixteen you left everything to become a poor friar. You were superior of your friary, yet you asked for the humblest work of the house. You loved the Virgin Mary and wanted to live complete poverty. You helped build a new friary with your own hands, and worked for the unity of your religious family. '
         'Today Jesus reminds us of the first commandment: you shall love the Lord your God with all your heart, and your neighbor as yourself. Lord, teach us to love you with all our heart, and to serve others without seeking the first place. Amen.')

D = {'date': '2027-03-05', 'slug': 'san-juan-jose-de-la-cruz', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Juan José de la Cruz', 'title': 'Fraile franciscano de la reforma alcantarina', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la III semana de Cuaresma · Martirologio: San Juan José de la Cruz, presbítero · Os 14,2-10; Sal 81; Mc 12,28-34',
  'virtue': 'Servir desde abajo',
  'gesture': 'Hoy haz en casa el trabajo que nadie quiere hacer.',
  'life': ['Carlos Gaetano Calosirto nació en 1654 en la isla de Ischia, frente a Nápoles, en una familia noble. Desde niño fue piadoso y amigo de la soledad y de la oración.',
           'A los dieciséis años entró en Nápoles en la reforma alcantarina de los franciscanos, una rama muy austera nacida en España con San Pedro de Alcántara. Fue el primer italiano en unirse a ella y tomó el nombre de Juan José de la Cruz. Lo ordenaron sacerdote contra su propio deseo, por humildad.',
           'En 1674 lo enviaron a fundar un nuevo convento, y él mismo trabajó en la obra. Como superior insistía en hacer los oficios más humildes de la casa. Animado por el amor a la Virgen María y por una pobreza total, trabajó por la unidad de su familia religiosa, y en 1702 fue nombrado vicario provincial de la reforma alcantarina en Italia.',
           'Era muy buscado como consejero y confesor. Partió al cielo el 5 de marzo de 1739. Fue beatificado en 1789 y canonizado en 1839.'],
  'facts': ['Fue el primer italiano en entrar en la reforma alcantarina.', 'Ayudó con sus manos a construir el convento que fundó.', 'Fue canonizado en 1839.'],
  'book': {'title': 'Evangelica testificatio', 'author': 'Pablo VI, 1971', 'quote': 'Una conversión de la mentalidad y de los comportamientos.', 'cite': 'Evangelica testificatio, 17', 'note': 'La carta de Pablo VI a los religiosos sobre la pobreza, la castidad, la obediencia y el grito de los pobres.'},
  'sources': [EV, VN, CE, ET],
  'nameNote': '«Juan» viene del hebreo y significa «Dios es misericordioso»; «José», «Dios añadirá».'},
 'en': {'name': 'Saint John Joseph of the Cross', 'title': 'Franciscan friar of the Alcantarine reform', 'prayer': PR_EN,
  'liturgy': 'Friday of the Third Week of Lent · Roman Martyrology: Saint John Joseph of the Cross, priest · Hos 14:2-10; Ps 81; Mk 12:28-34',
  'virtue': 'Serving from below',
  'gesture': 'Today do the chore at home that no one wants to do.',
  'life': ['Carlo Gaetano Calosirto was born in 1654 on the island of Ischia, off Naples, into a noble family. From childhood he was devout and loved solitude and prayer.',
           'At sixteen he entered, in Naples, the Alcantarine reform of the Franciscans, a very austere branch born in Spain with Saint Peter of Alcántara. He was the first Italian to join it and took the name John Joseph of the Cross. He was ordained a priest against his own wish, out of humility.',
           'In 1674 he was sent to found a new friary, and he worked on the building himself. As superior he insisted on doing the humblest tasks of the house. Moved by love for the Virgin Mary and by complete poverty, he worked for the unity of his religious family, and in 1702 he was named vicar provincial of the Alcantarine reform in Italy.',
           'He was much sought after as a counselor and confessor. He went to heaven on March 5, 1739. He was beatified in 1789 and canonized in 1839.'],
  'facts': ['He was the first Italian to enter the Alcantarine reform.', 'He helped build with his own hands the friary he founded.', 'He was canonized in 1839.'],
  'book': {'title': 'Evangelica testificatio', 'author': 'Paul VI, 1971', 'quote': '', 'cite': '', 'note': 'Paul VI’s letter to religious on poverty, chastity, obedience and the cry of the poor.'},
  'sources': [CEEN, ETEN],
  'nameNote': '“John” comes from Hebrew and means “God is merciful”; “Joseph,” “God will add.”'},
 'short': {
  'it': ('San Giovanni Giuseppe della Croce', 'Frate francescano alcantarino', 'Oggi fai in casa il lavoro che nessuno vuole fare.', 'San Giovanni Giuseppe, prega per noi. Amen.', 'Superiore, faceva i lavori più umili.', 'Servire dal basso'),
  'pt': ('São João José da Cruz', 'Frade franciscano alcantarino', 'Hoje faz em casa o trabalho que ninguém quer.', 'São João José da Cruz, rogai por nós. Amém.', 'Superior, fazia os trabalhos mais humildes.', 'Servir a partir de baixo'),
  'fr': ('Saint Jean-Joseph de la Croix', 'Frère franciscain alcantarin', 'Aujourd’hui, fais à la maison la tâche que personne ne veut.', 'Saint Jean-Joseph de la Croix, prie pour nous. Amen.', 'Supérieur, il faisait les tâches les plus humbles.', 'Servir d’en bas'),
  'de': ('Heiliger Johannes Joseph vom Kreuz', 'Franziskaner der alkantarinischen Reform', 'Übernimm heute zu Hause die Arbeit, die keiner tun will.', 'Heiliger Johannes Joseph, bitte für uns. Amen.', 'Als Oberer tat er die niedrigsten Arbeiten.', 'Von unten dienen'),
  'la': ('Sanctus Ioannes Ioseph a Cruce', 'Frater Franciscanus Alcantarinus', 'Hodie opus domi fac quod nemo vult.', 'Sancte Ioannes Ioseph, ora pro nobis. Amen.', 'Superior, humillima opera faciebat.', 'Servire ab imo')},
 'bookShort': ('Evangelica testificatio', 'Paulus VI'),
 'names': {'la': 'Ioannes Ioseph', 'es': 'Juan José', 'it': 'Giovanni Giuseppe', 'pt': 'João José', 'fr': 'Jean-Joseph', 'en': 'John Joseph', 'de': 'Johannes Joseph', 'pl': 'Jan Józef', 'tl': 'Juan Jose', 'sw': 'Yohane Yosefu'},
 'feast': k('5 de marzo', 'March 5', '5 marzo', '5 de março', '5 mars', '5. März', 'III Nonas Martias'),
 'places': [
  {'lat': 40.7369, 'lon': 13.9497, 'year': '1654', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Isla de Ischia', 'Allí nació.'), ('en', 'Island of Ischia', 'He was born here.'), ('it', 'Isola d’Ischia', 'Nascita.'), ('pt', 'Ilha de Ischia', 'Nascimento.'), ('fr', 'Île d’Ischia', 'Naissance.'), ('de', 'Insel Ischia', 'Geburtsort.'), ('la', 'Aenaria', 'Natus.')]}},
  {'lat': 40.8518, 'lon': 14.2681, 'year': '1670', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nápoles', 'Entró en la reforma alcantarina.'), ('en', 'Naples', 'He entered the Alcantarine reform.'), ('it', 'Napoli', 'Ingresso tra gli Alcantarini.'), ('pt', 'Nápoles', 'Entrada nos Alcantarinos.'), ('fr', 'Naples', 'Entrée chez les Alcantarins.'), ('de', 'Neapel', 'Eintritt in den Orden.'), ('la', 'Neapolis', 'Ordinem ingressus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan José de la Cruz', 'lead': 'El evangelio del día, «Amarás al Señor tu Dios», en la polifonía de William Byrd, el «Ubi caritas» de Duruflé, sobre el amor fraterno, y el canto de Cuaresma «Attende Domine».'},
                'en': {'title': 'Music for Saint John Joseph of the Cross', 'lead': 'The day’s Gospel, “You shall love the Lord your God,” in William Byrd’s polyphony, Duruflé’s “Ubi caritas,” on brotherly love, and the Lenten chant “Attende Domine.”'}},
 'hymns': [
  {'title': 'Diliges Dominum · Byrd', 'lang': 'la', 'sub': k('Motete sobre el primer mandamiento', 'Motet on the first commandment', 'Mottetto sul primo comandamento', 'Motete sobre o primeiro mandamento', 'Motet sur le premier commandement', 'Motette über das erste Gebot', 'Motectum'),
   'note': k('«Amarás al Señor tu Dios con todo tu corazón, y a tu prójimo como a ti mismo»: el evangelio de hoy en la música de William Byrd.', '“You shall love the Lord your God with all your heart, and your neighbor as yourself”: today’s Gospel set by William Byrd.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=LMnRccu31Xw')]},
  {'title': 'Ubi caritas · Duruflé', 'lang': 'la', 'sub': k('Motete sobre el amor fraterno', 'Motet on brotherly love', 'Mottetto sulla carità', 'Motete sobre a caridade', 'Motet sur la charité', 'Motette über die Liebe', 'Motectum'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: el canto de la vida en comunidad, por la que trabajó Juan José.', '“Where charity and love are, God is there”: the song of community life, for which John Joseph worked.', '', '', '', '', ''),
   'listen': [listen('Maîtrise Notre-Dame de Paris', 'choir', 'https://www.youtube.com/watch?v=qJDH186eGZg')]},
  {'title': 'Attende Domine', 'lang': 'la', 'sub': k('Canto de Cuaresma', 'Lenten chant', 'Canto di Quaresima', 'Canto da Quaresma', 'Chant de Carême', 'Fastengesang', 'Cantus Quadragesimae'),
   'note': k('«Escucha, Señor, y ten piedad»: la súplica de la Cuaresma, que acompaña la llamada de Oseas a volver a Dios.', '“Hear us, Lord, and have mercy”: the plea of Lent, which goes with Hosea’s call to return to God.', '', '', '', '', ''),
   'listen': [listen('Catholic Hymn', 'chant', 'https://www.youtube.com/watch?v=NY4b49A5xJ8')]}],
 'playlistLabel': k('San Juan José de la Cruz: escucha las tres piezas seguidas', 'Saint John Joseph of the Cross: play all three pieces', 'San Giovanni Giuseppe: ascolta tutti i brani', 'São João José: ouve todas as peças', 'Saint Jean-Joseph : écoute les trois pièces', 'Heiliger Johannes Joseph: alle Stücke anhören', 'Sanctus Ioannes Ioseph: omnia audi'),
 'bookDeep': {'links': [ET | {'lang': 'es'}, ETEN | {'lang': 'en'}],
  'es': {'title': 'Evangelica testificatio', 'paras': [
   'El 29 de junio de 1971, fiesta de San Pedro y San Pablo, Pablo VI publicó Evangelica testificatio, una exhortación a los religiosos y religiosas sobre la renovación de su vida según el Concilio Vaticano II.',
   'En la introducción el Papa reconoce las dudas de aquellos años y anima a los religiosos a discernir bien, para renovar su vida sin perder lo esencial.',
   'La primera parte recuerda la enseñanza del Concilio sobre los consejos evangélicos, las formas de vida contemplativa y apostólica, y la fidelidad al carisma de cada fundador.',
   'Después habla de la castidad, la pobreza y la obediencia. Sobre la pobreza dice que debe ser real y no solo aparente, y que el grito de los pobres pide una conversión de la mentalidad y de los comportamientos.',
   'Las últimas partes tratan de la oración, del silencio, de la liturgia y de la Eucaristía, y terminan encomendando a los religiosos a la Virgen María.',
   'San Juan José de la Cruz vivió esta pobreza real dos siglos antes: superior de su convento, hacía los trabajos que nadie quería hacer.',
   'El texto está gratis en la página del Vaticano. Los párrafos sobre la pobreza se leen en diez minutos.']},
  'en': {'title': 'Evangelica testificatio', 'paras': [
   'On June 29, 1971, the feast of Saints Peter and Paul, Paul VI published Evangelica testificatio, an exhortation to men and women religious on the renewal of their life according to the Second Vatican Council.',
   'In the introduction the Pope acknowledges the doubts of those years and encourages religious to discern well, so as to renew their life without losing what is essential.',
   'The first part recalls the Council’s teaching on the evangelical counsels, the contemplative and apostolic forms of life, and fidelity to each founder’s charism.',
   'Then it speaks of chastity, poverty and obedience. On poverty it says that it must be real and not only apparent, and that the cry of the poor calls for a conversion of mentality and behavior.',
   'The last parts treat prayer, silence, liturgy and the Eucharist, and end by entrusting religious to the Virgin Mary.',
   'Saint John Joseph of the Cross lived this real poverty two centuries earlier: as superior of his friary, he did the work no one wanted to do.',
   'The text is free on the Vatican website, in English and Spanish. The paragraphs on poverty can be read in ten minutes.']}}}

if __name__ == '__main__':
    build(D)
