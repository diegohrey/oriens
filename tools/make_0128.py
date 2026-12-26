import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 28 de enero de 2027: Santo Tomás de Aquino', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-28'}
B1 = {'label': 'Benedicto XVI · Audiencia general del 2 de junio de 2010: Santo Tomás de Aquino, 1 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20100602.html'}
B2 = {'label': 'Benedicto XVI · Audiencia general del 16 de junio de 2010: Santo Tomás de Aquino, 2 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20100616.html'}
B3 = {'label': 'Benedicto XVI · Audiencia general del 23 de junio de 2010: Santo Tomás de Aquino, 3 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20100623.html'}
B1EN = {'label': 'Benedict XVI · General Audience of June 2, 2010: Saint Thomas Aquinas (vatican.va)', 'url': 'https://w2.vatican.va/content/benedict-xvi/en/audiences/2010/documents/hf_ben-xvi_aud_20100602.html'}
CE = {'label': 'Catholic Encyclopedia · St. Thomas Aquinas (New Advent)', 'url': 'https://www.newadvent.org/cathen/14663b.htm'}

AM = ('Santo Tomás de Aquino, / tu familia no quería que fueras fraile, / y tú elegiste seguir a Cristo / con los dominicos. // '
      'Tus compañeros te llamaban el buey mudo, / porque hablabas poco. / Tu maestro San Alberto dijo / que un día tu voz se oiría en todo el mundo. // '
      'Estudiaste, / enseñaste / y escribiste mucho, / siempre buscando la verdad. / Enseñaste que la fe y la razón / no son enemigas. // '
      'Un día Jesús te preguntó / qué recompensa querías, / y le respondiste: / nada más que tú, Señor. // '
      'Hoy el Evangelio dice / que la lámpara no se esconde, / sino que se pone en lo alto para que alumbre. // '
      'Señor, / ilumina a los estudiantes, / a los maestros / y a los que buscan la verdad. / Que nuestra fe sea luz para otros. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Santo Tomás amaba a Jesús en la Eucaristía / y escribió cantos que todavía se cantan / delante del Santísimo. // '
      'Esta noche, / aunque sea desde tu casa, / haz una visita breve a Jesús. / Dile solo esto: / te adoro con devoción. // '
      'Y antes de dormir, / pídele luz para lo que estudias, / para tu trabajo / y para lo que todavía no entiendes. // '
      'Santo Tomás, / ruega por nosotros / y por los que enseñan. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Thomas Aquinas, your family did not want you to become a friar, and you chose to follow Christ with the Dominicans. Your companions called you the dumb ox, because you spoke little. Your teacher Saint Albert said that one day your voice would be heard throughout the world. '
         'You studied, taught and wrote a great deal, always seeking the truth. You taught that faith and reason are not enemies. One day Jesus asked you what reward you wanted, and you answered: nothing but you, Lord. '
         'Today the Gospel says the lamp is not hidden, but placed on high to give light. Lord, enlighten students, teachers and all who seek the truth. May our faith be a light for others. Amen.')

D = {'date': '2027-01-28', 'slug': 'santo-tomas-de-aquino', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santo Tomás de Aquino', 'title': 'Presbítero y doctor de la Iglesia', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de Santo Tomás de Aquino, presbítero y doctor de la Iglesia · Heb 10,19-25; Sal 24; Mc 4,21-25',
  'virtue': 'El amor a la verdad',
  'gesture': 'Hoy dedica un rato a aprender algo de tu fe, y pídele luz a Dios antes de empezar.',
  'life': ['Tomás nació entre 1224 y 1225 en el castillo de Roccasecca, cerca de Aquino, en el sur de Italia, en una familia noble. De niño estudió con los benedictinos de Montecasino. Más tarde, en Nápoles, conoció a los frailes dominicos y quiso entrar en la orden.',
           'Su familia se opuso y lo tuvo un tiempo en casa, pero Tomás no cambió de idea. En 1245 lo enviaron a París a estudiar teología con San Alberto Magno, y entre los dos nació una gran amistad. Sus compañeros lo llamaban el buey mudo, y Alberto les respondió que un día sus mugidos se oirían en el mundo entero.',
           'Enseñó en París y en Italia y escribió obras enormes, como la Suma de Teología, que dejó sin terminar. Benedicto XVI recuerda que enseñó la armonía natural entre la fe cristiana y la razón. En diciembre de 1273, después de una experiencia muy honda durante la Misa, dijo que todo lo que había escrito le parecía paja.',
           'Partió al cielo el 7 de marzo de 1274 en la abadía de Fossanova, de camino al concilio de Lyon. Juan XXII lo canonizó en 1323 y San Pío V lo declaró doctor de la Iglesia en 1567. Su fiesta es hoy porque el 28 de enero de 1369 su cuerpo fue llevado a Toulouse, en Francia.'],
  'facts': ['Nació entre 1224 y 1225 en Roccasecca, cerca de Aquino.', 'En 1245 fue a París a estudiar con San Alberto Magno.', 'Su cuerpo llegó a Toulouse el 28 de enero de 1369, y por eso hoy es su fiesta.'],
  'book': {'title': 'Santo Tomás de Aquino', 'author': 'Benedicto XVI, tres catequesis de 2010', 'quote': 'Entre fe cristiana y razón subsiste una armonía natural.', 'cite': 'Benedicto XVI, 2 de junio de 2010', 'note': 'Tres audiencias en las que el Papa cuenta la vida de Tomás, explica la relación entre fe y razón y presenta la Suma de Teología.'},
  'sources': [EV, B1, CE],
  'nameNote': '«Tomás» viene del arameo y quiere decir «gemelo», como el apóstol. «De Aquino» es por la ciudad cercana a su castillo.'},
 'en': {'name': 'Saint Thomas Aquinas', 'title': 'Priest and Doctor of the Church', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saint Thomas Aquinas, priest and doctor of the Church · Heb 10:19-25; Ps 24; Mk 4:21-25',
  'virtue': 'Love of truth',
  'gesture': 'Today spend a while learning something about your faith, and ask God for light before you begin.',
  'life': ['Thomas was born between 1224 and 1225 in the castle of Roccasecca, near Aquino in southern Italy, into a noble family. As a boy he studied with the Benedictines of Monte Cassino. Later, in Naples, he met the Dominican friars and wanted to join the order.',
           'His family opposed it and kept him at home for a time, but Thomas did not change his mind. In 1245 he was sent to Paris to study theology under Saint Albert the Great, and a great friendship grew between them. His classmates called him the dumb ox, and Albert answered that one day his bellowing would be heard throughout the world.',
           'He taught in Paris and in Italy and wrote vast works, such as the Summa Theologiae, which he left unfinished. Benedict XVI recalls that he taught the natural harmony between Christian faith and reason. In December 1273, after a very deep experience during Mass, he said that everything he had written seemed like straw to him.',
           'He went to heaven on March 7, 1274, at the abbey of Fossanova, on his way to the Council of Lyon. John XXII canonized him in 1323 and Saint Pius V declared him a Doctor of the Church in 1567. His feast is today because on January 28, 1369, his body was brought to Toulouse, in France.'],
  'facts': ['He was born between 1224 and 1225 at Roccasecca, near Aquino.', 'In 1245 he went to Paris to study under Saint Albert the Great.', 'His body reached Toulouse on January 28, 1369, which is why his feast is today.'],
  'book': {'title': 'Saint Thomas Aquinas', 'author': 'Benedict XVI, three catecheses of 2010', 'quote': '', 'cite': '', 'note': 'Three audiences in which the Pope tells Thomas’s life, explains the relationship between faith and reason and presents the Summa Theologiae.'},
  'sources': [B1EN, CE],
  'nameNote': '“Thomas” comes from the Aramaic for “twin,” like the apostle. “Aquinas” refers to Aquino, the town near his family’s castle.'},
 'short': {
  'it': ('San Tommaso d’Aquino', 'Presbitero e dottore della Chiesa', 'Oggi impara qualcosa della tua fede.', 'San Tommaso, prega per chi cerca la verità. Amen.', 'Domenicano, maestro a Parigi, autore della Somma Teologica.', 'L’amore per la verità'),
  'pt': ('São Tomás de Aquino', 'Presbítero e doutor da Igreja', 'Hoje aprende algo da tua fé.', 'São Tomás, roga por quem busca a verdade. Amém.', 'Dominicano, mestre em Paris, autor da Suma Teológica.', 'O amor à verdade'),
  'fr': ('Saint Thomas d’Aquin', 'Prêtre et docteur de l’Église', 'Aujourd’hui, apprends quelque chose de ta foi.', 'Saint Thomas, prie pour ceux qui cherchent la vérité. Amen.', 'Dominicain, maître à Paris, auteur de la Somme théologique.', 'L’amour de la vérité'),
  'de': ('Heiliger Thomas von Aquin', 'Priester und Kirchenlehrer', 'Lerne heute etwas über deinen Glauben.', 'Heiliger Thomas, bitte für alle, die die Wahrheit suchen. Amen.', 'Dominikaner, Lehrer in Paris, Verfasser der Summa theologiae.', 'Liebe zur Wahrheit'),
  'la': ('Sanctus Thomas de Aquino', 'Presbyter et Ecclesiae doctor', 'Hodie aliquid de fide tua disce.', 'Sancte Thoma, ora pro quaerentibus veritatem. Amen.', 'Dominicanus, magister Parisiensis, Summae Theologiae auctor.', 'Amor veritatis')},
 'bookShort': ('De Sancto Thoma', 'Benedictus XVI'),
 'names': {'la': 'Thomas', 'es': 'Tomás', 'it': 'Tommaso', 'pt': 'Tomás', 'fr': 'Thomas', 'en': 'Thomas', 'de': 'Thomas', 'pl': 'Tomasz', 'tl': 'Tomas', 'sw': 'Tomaso'},
 'feast': k('28 de enero', 'January 28', '28 gennaio', '28 de janeiro', '28 janvier', '28. Januar', 'Die XXVIII Ianuarii'),
 'places': [
  {'lat': 41.5526, 'lon': 13.6681, 'year': '1225', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roccasecca', 'Nace en el castillo de su familia.'), ('en', 'Roccasecca', 'Born in his family’s castle.'), ('it', 'Roccasecca', 'Nasce nel castello di famiglia.'), ('pt', 'Roccasecca', 'Nasce no castelo da família.'), ('fr', 'Roccasecca', 'Naît au château familial.'), ('de', 'Roccasecca', 'Geboren auf der Familienburg.'), ('la', 'Roccasicca', 'Nascitur.')]}},
  {'lat': 48.8566, 'lon': 2.3522, 'year': '1245', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'París', 'Estudia con San Alberto y enseña.'), ('en', 'Paris', 'Studies under Saint Albert and teaches.'), ('it', 'Parigi', 'Studia con Alberto e insegna.'), ('pt', 'Paris', 'Estuda com Alberto e ensina.'), ('fr', 'Paris', 'Étudie avec Albert et enseigne.'), ('de', 'Paris', 'Studiert bei Albert und lehrt.'), ('la', 'Lutetia', 'Discit et docet.')]}},
  {'lat': 41.4386, 'lon': 13.1956, 'year': '1274', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Fossanova', 'Parte al cielo camino de Lyon.'), ('en', 'Fossanova', 'Goes to heaven on the way to Lyon.'), ('it', 'Fossanova', 'Parte per il cielo verso Lione.'), ('pt', 'Fossanova', 'Parte para o céu a caminho de Lyon.'), ('fr', 'Fossanova', 'Part vers le ciel en route pour Lyon.'), ('de', 'Fossanova', 'Heimgang auf dem Weg nach Lyon.'), ('la', 'Fossa Nova', 'Ad caelum transit.')]}},
  {'lat': 43.6045, 'lon': 1.4440, 'year': '1369', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Toulouse', 'Su cuerpo llega un 28 de enero.'), ('en', 'Toulouse', 'His body arrives on a January 28.'), ('it', 'Tolosa', 'Il suo corpo vi giunge il 28 gennaio.'), ('pt', 'Toulouse', 'O seu corpo chega a 28 de janeiro.'), ('fr', 'Toulouse', 'Son corps y arrive un 28 janvier.'), ('de', 'Toulouse', 'Sein Leib kommt am 28. Januar an.'), ('la', 'Tolosa', 'Corpus translatum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santo Tomás', 'lead': 'Tres cantos a la Eucaristía que la tradición une a Santo Tomás: el «Adoro te devote», el «Pange lingua» y el «Panis angelicus».'},
                'en': {'title': 'Music for Saint Thomas', 'lead': 'Three Eucharistic hymns tradition links to Saint Thomas: “Adoro te devote,” “Pange lingua” and “Panis angelicus.”'}},
 'hymns': [
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno eucarístico atribuido a Santo Tomás', 'Eucharistic hymn attributed to Saint Thomas', 'Inno eucaristico attribuito a san Tommaso', 'Hino eucarístico atribuído a São Tomás', 'Hymne eucharistique attribuée à saint Thomas', 'Eucharistischer Hymnus, Thomas zugeschrieben', 'Hymnus'),
   'note': k('«Te adoro con devoción, Dios escondido»: el himno que se reza delante del Santísimo, en canto gregoriano.', '“I adore you devoutly, hidden God”: the hymn prayed before the Blessed Sacrament, in Gregorian chant.', '', '', '', '', ''),
   'latin': ['Adoro te devote, latens Deitas,\nquae sub his figuris vere latitas.'],
   'tr': k(['Te adoro con devoción, Dios escondido,\nque bajo estas apariencias verdaderamente te ocultas.'], ['I adore you devoutly, hidden Godhead,\nwho truly hide beneath these forms.'], [''], [''], [''], [''], ['']),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]},
  {'title': 'Pange lingua', 'lang': 'la', 'sub': k('Himno de Santo Tomás para el Corpus Christi', 'Saint Thomas’s hymn for Corpus Christi', 'Inno di san Tommaso per il Corpus Domini', 'Hino de São Tomás para o Corpo de Deus', 'Hymne de saint Thomas pour la Fête-Dieu', 'Hymnus des hl. Thomas zu Fronleichnam', 'Hymnus'),
   'note': k('«Canta, lengua, el misterio del cuerpo glorioso»: sus dos últimas estrofas son el «Tantum ergo» de la bendición con el Santísimo.', '“Sing, my tongue, the mystery of the glorious body”: its last two verses are the “Tantum ergo” of Benediction.', '', '', '', '', ''),
   'listen': [listen('Voces para la Paz', 'chant', 'https://www.youtube.com/watch?v=7AFr720M4dU')]},
  {'title': 'Panis angelicus · Franck', 'lang': 'la', 'sub': k('Estrofa del himno «Sacris solemniis»', 'Verse of the hymn “Sacris solemniis”', 'Strofa del «Sacris solemniis»', 'Estrofe do «Sacris solemniis»', 'Strophe du «Sacris solemniis»', 'Strophe aus «Sacris solemniis»', 'Stropha'),
   'note': k('«El pan de los ángeles se hace pan de los hombres»: una estrofa de Santo Tomás en la música de César Franck, cantada por Luciano Pavarotti.', '“The bread of angels becomes the bread of men”: a verse by Saint Thomas set by César Franck, sung by Luciano Pavarotti.', '', '', '', '', ''),
   'listen': [listen('Luciano Pavarotti', 'voice', 'https://www.youtube.com/watch?v=Ss_4E90f-iM')]}],
 'playlistLabel': k('Santo Tomás: escucha las tres piezas seguidas', 'Saint Thomas: play all three pieces', 'San Tommaso: ascolta tutti i brani', 'São Tomás: ouve todas as peças', 'Saint Thomas : écoute les trois pièces', 'Heiliger Thomas: alle Stücke anhören', 'Sanctus Thomas: omnia audi'),
 'bookDeep': {'links': [B1 | {'lang': 'es'}, B2 | {'lang': 'es'}, B3 | {'lang': 'es'}, B1EN | {'lang': 'en'}],
  'es': {'title': 'Santo Tomás de Aquino', 'paras': [
   'En junio de 2010 Benedicto XVI dedicó tres audiencias seguidas a Santo Tomás de Aquino, dentro de su serie sobre los grandes maestros de la Iglesia.',
   'En la primera cuenta su vida: el nacimiento en Roccasecca, la oposición de la familia a su vocación dominicana, los estudios en París con San Alberto Magno y la amistad entre los dos. Termina con dos escenas. En una, Tomás dice que lo escrito le parece un montón de paja. En otra, Jesús crucificado le pregunta cuál será su recompensa, y él responde: nada más que tú, Señor.',
   'En esa misma catequesis el Papa resume su gran aporte: entre la fe cristiana y la razón hay una armonía natural. La razón no tiene que callar para que hable la fe, y la fe no apaga la razón, sino que la ensancha.',
   'La segunda audiencia explica cómo Tomás distingue y une la fe y la razón, y cómo habla de Dios a partir de la creación.',
   'La tercera presenta la Suma de Teología: una obra inmensa, sin terminar, con tres partes que van de Dios y la creación al camino del hombre hacia Dios y a Cristo con sus sacramentos. También recuerda sus explicaciones sencillas del Credo, del Padrenuestro y del Avemaría, y su amor por la Eucaristía.',
   'El Papa cierra invitando a aprender de Santo Tomás y de su obra maestra. Y recuerda que solo quien vive con Dios puede comprender lo que dicen los misterios de la fe.',
   'Las tres catequesis están gratis en la página del Vaticano. Cada una se lee en un cuarto de hora.']},
  'en': {'title': 'Saint Thomas Aquinas', 'paras': [
   'In June 2010 Benedict XVI devoted three audiences in a row to Saint Thomas Aquinas, within his series on the great teachers of the Church.',
   'In the first he tells his life: his birth at Roccasecca, his family’s opposition to his Dominican vocation, his studies in Paris under Saint Albert the Great and the friendship between them. He ends with two scenes. In one, Thomas says what he has written seems like a heap of straw. In another, the crucified Jesus asks what his reward will be, and he answers: nothing but you, Lord.',
   'In the same catechesis the Pope sums up his great contribution: between Christian faith and reason there is a natural harmony. Reason need not fall silent for faith to speak, and faith does not extinguish reason but widens it.',
   'The second audience explains how Thomas distinguishes and unites faith and reason, and how he speaks of God starting from creation.',
   'The third presents the Summa Theologiae: an immense, unfinished work in three parts, from God and creation to the human journey toward God and to Christ with his sacraments. It also recalls his simple explanations of the Creed, the Our Father and the Hail Mary, and his love for the Eucharist.',
   'The Pope closes by inviting us to learn from Saint Thomas and his masterpiece. And he recalls that only those who live with God can understand what the mysteries of faith say.',
   'The catecheses are free on the Vatican website. Each takes about a quarter of an hour to read.']}}}

if __name__ == '__main__':
    build(D)
