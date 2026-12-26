import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 24 de abril de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-24'}
VN = {'label': 'Vatican News · Santos del 24 de abril: San Fidel de Sigmaringa', 'url': 'https://www.vaticannews.va/es/santos/04/24.html'}
EG = {'label': 'Francisco · Evangelii gaudium, 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/apost_exhortations/documents/papa-francesco_esortazione-ap_20131124_evangelii-gaudium.html'}
EGEN = {'label': 'Pope Francis · Evangelii gaudium, 2013 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/apost_exhortations/documents/papa-francesco_esortazione-ap_20131124_evangelii-gaudium.html'}

AM = ('Señor Jesús, / Felipe te dijo: / Señor, muéstranos al Padre, y nos basta. / Y tú le respondiste: / hace tanto tiempo que estoy con vosotros, / ¿y todavía no me conoces, Felipe? / Quien me ha visto a mí / ha visto al Padre. // '
      'Y añadiste: / lo que pidáis en mi nombre, yo lo haré, / para que el Padre sea glorificado en el Hijo. // '
      'Hoy los Hechos cuentan / que Pablo y Bernabé dijeron: / el Señor nos mandó ser luz de las naciones. / Y los discípulos quedaban llenos de alegría / y de Espíritu Santo. // '
      'Señor, / que hoy vea en tu rostro / el rostro del Padre, / y que lleve tu luz / a todo el que la necesite. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / los confines de la tierra han contemplado / la salvación de nuestro Dios. // '
      'Hoy recordamos a San Fidel de Sigmaringa. / De joven fue abogado y lo llamaban / el abogado de los pobres. / Después se hizo capuchino, / predicó el Evangelio sin miedo / y dio su vida por la fe. // '
      'Esta noche, / antes de dormir, / reza por los que defienden a los pobres. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, Philip said to you: Lord, show us the Father, and that will be enough for us. And you answered him: have I been with you so long, and you still do not know me, Philip? Whoever has seen me has seen the Father. And you added: whatever you ask in my name, I will do, so that the Father may be glorified in the Son. '
         'Today the Acts tell us that Paul and Barnabas said: the Lord commanded us to be a light to the nations. And the disciples were filled with joy and the Holy Spirit. Lord, may I see in your face the face of the Father today, and carry your light to whoever needs it. Amen.')

D = {'date': '2027-04-24', 'slug': 'san-fidel-de-sigmaringa', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Fidel de Sigmaringa', 'title': 'El abogado de los pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la IV semana de Pascua · Hch 13,44-52; Sal 97; Jn 14,7-14',
  'virtue': 'Justicia',
  'gesture': 'Hoy defiende a alguien que no puede defenderse solo.',
  'life': ['Marcos Roy nació en Sigmaringa, en el sur de Alemania, en 1578. Estudió derecho y filosofía en la universidad de Friburgo y fue doctor en leyes. Como abogado se ganó el nombre de abogado de los pobres, porque los defendía sin cobrarles.',
           'Al ver la injusticia de muchos pleitos, dejó la abogacía y en 1612 entró en los capuchinos, donde tomó el nombre de Fidel, que significa fiel. Fue sacerdote, guardián de varios conventos y un predicador muy querido.',
           'Durante una epidemia cuidó a los enfermos, entre ellos a muchos soldados. En 1622 fue enviado a la región de los Grisones, en Suiza, a predicar en un tiempo de guerra y de división entre los cristianos.',
           'El 24 de abril de 1622, después de predicar en la iglesia de Seewis, dio su vida por la fe. Fue el primer mártir de la Congregación de Propaganda Fide, encargada de las misiones. Benedicto XIV lo canonizó en 1746.'],
  'facts': ['San Fidel fue abogado y lo llamaban «el abogado de los pobres».', 'En 1612 entró en los capuchinos.', 'Fue el primer mártir de la Congregación de Propaganda Fide, en 1622.'],
  'book': {'title': 'Evangelii gaudium', 'author': 'Francisco, 2013', 'quote': 'En la Palabra de Dios aparece permanentemente este dinamismo de «salida» que Dios quiere provocar en los creyentes.', 'cite': 'Evangelii gaudium, 20', 'note': 'La exhortación del papa Francisco sobre el anuncio del Evangelio, para un predicador que salió a anunciarlo hasta el final.'},
  'sources': [EV, VN, EG],
  'nameNote': 'Fidel viene del latín «fidelis»: fiel.'},
 'en': {'name': 'Saint Fidelis of Sigmaringen', 'title': 'The advocate of the poor', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Fourth Week of Easter · Acts 13:44-52; Ps 98; Jn 14:7-14',
  'virtue': 'Justice',
  'gesture': 'Today stand up for someone who cannot defend themselves alone.',
  'life': ['Mark Roy was born in Sigmaringen, in southern Germany, in 1578. He studied law and philosophy at the university of Freiburg and became a doctor of laws. As a lawyer he earned the name advocate of the poor, because he defended them without charging.',
           'Seeing the injustice of many lawsuits, he left the law and in 1612 entered the Capuchins, where he took the name Fidelis, which means faithful. He was a priest, guardian of several friaries and a much-loved preacher.',
           'During an epidemic he cared for the sick, many soldiers among them. In 1622 he was sent to the region of the Grisons, in Switzerland, to preach in a time of war and division among Christians.',
           'On April 24, 1622, after preaching in the church of Seewis, he gave his life for the faith. He was the first martyr of the Congregation of Propaganda Fide, responsible for the missions. Benedict XIV canonized him in 1746.'],
  'facts': ['Saint Fidelis was a lawyer called “the advocate of the poor.”', 'In 1612 he entered the Capuchins.', 'He was the first martyr of the Congregation of Propaganda Fide, in 1622.'],
  'book': {'title': 'Evangelii gaudium', 'author': 'Pope Francis, 2013', 'quote': '', 'cite': '', 'note': 'Pope Francis’s exhortation on proclaiming the Gospel, for a preacher who went out to proclaim it to the end.'},
  'sources': [EGEN],
  'nameNote': 'Fidelis comes from the Latin “fidelis”: faithful.'},
 'short': {
  'it': ('San Fedele da Sigmaringen', 'L’avvocato dei poveri', 'Oggi difendi qualcuno che non può difendersi da solo.', 'Signore, mostraci il Padre. Amen.', 'Fu il primo martire di Propaganda Fide.', 'Giustizia'),
  'pt': ('São Fidélis de Sigmaringa', 'O advogado dos pobres', 'Hoje defende alguém que não se pode defender sozinho.', 'Senhor, mostra-nos o Pai. Amém.', 'Foi o primeiro mártir da Propaganda Fide.', 'Justiça'),
  'fr': ('Saint Fidèle de Sigmaringen', 'L’avocat des pauvres', 'Aujourd’hui, défends quelqu’un qui ne peut se défendre seul.', 'Seigneur, montre-nous le Père. Amen.', 'Premier martyr de la Propagande.', 'Justice'),
  'de': ('Heiliger Fidelis von Sigmaringen', 'Der Anwalt der Armen', 'Tritt heute für jemanden ein, der sich nicht allein wehren kann.', 'Herr, zeig uns den Vater. Amen.', 'Erster Märtyrer der Propaganda Fide.', 'Gerechtigkeit'),
  'la': ('Sanctus Fidelis a Sigmaringa', 'Advocatus pauperum', 'Hodie infirmum defende.', 'Domine, ostende nobis Patrem. Amen.', 'Primus martyr de Propaganda Fide.', 'Iustitia')},
 'bookShort': ('Evangelii gaudium', 'Franciscus'),
 'names': {'la': 'Fidelis', 'es': 'Fidel', 'it': 'Fedele', 'pt': 'Fidélis', 'fr': 'Fidèle', 'en': 'Fidelis', 'de': 'Fidelis', 'pl': 'Fidelis', 'tl': 'Fidel', 'sw': 'Fideli'},
 'feast': k('24 de abril', 'April 24', '24 aprile', '24 de abril', '24 avril', '24. April', 'VIII Kalendas Maias'),
 'places': [
  {'lat': 48.0866, 'lon': 9.2165, 'year': '1578', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sigmaringa', 'Su ciudad natal.'), ('en', 'Sigmaringen', 'His birthplace.'), ('it', 'Sigmaringen', 'Città natale.'), ('pt', 'Sigmaringa', 'Cidade natal.'), ('fr', 'Sigmaringen', 'Ville natale.'), ('de', 'Sigmaringen', 'Geburtsort.'), ('la', 'Sigmaringa', 'Patria.')]}},
  {'lat': 46.9837, 'lon': 9.6378, 'year': '1622', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Seewis, Grisones (Suiza)', 'Donde predicó por última vez.'), ('en', 'Seewis, Grisons (Switzerland)', 'Where he preached for the last time.'), ('it', 'Seewis, Grigioni', 'Ultima predica.'), ('pt', 'Seewis, Grisões', 'Última pregação.'), ('fr', 'Seewis, Grisons', 'Dernière prédication.'), ('de', 'Seewis, Graubünden', 'Letzte Predigt.'), ('la', 'Seewis', 'Ultima praedicatio.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Fidel', 'lead': '«Sanctorum meritis», el himno gregoriano de los mártires; «Cantate Domino», «cantad al Señor un cántico nuevo», en la polifonía de Hans Leo Hassler, para el salmo de hoy, y el «Pater noster» en canto gregoriano, para el Evangelio: Señor, muéstranos al Padre.'},
                'en': {'title': 'Music for Saint Fidelis', 'lead': '“Sanctorum meritis,” the Gregorian hymn of martyrs; “Cantate Domino,” “sing to the Lord a new song,” in Hans Leo Hassler’s polyphony, for today’s psalm; and the Gregorian “Pater noster,” for the Gospel: Lord, show us the Father.'}},
 'hymns': [
  {'title': 'Sanctorum meritis', 'lang': 'la', 'sub': k('Himno de los mártires', 'Hymn of martyrs', 'Inno dei martiri', 'Hino dos mártires', 'Hymne des martyrs', 'Märtyrerhymnus', 'Hymnus'),
   'note': k('«Cantemos la gloria de los santos»: para el primer mártir de las misiones de Roma.', '“Let us sing the glory of the saints”: for the first martyr of Rome’s missions.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=q27h0GZ_Xu0')]},
  {'title': 'Cantate Domino · Hassler', 'lang': 'la', 'sub': k('Motete sobre el salmo «Cantad al Señor»', 'Motet on the psalm “Sing to the Lord”', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Cantad al Señor un cántico nuevo»: así empieza también el salmo 97 de hoy.', '“Sing to the Lord a new song”: today’s Psalm 98 begins the same way.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'polyphony', 'https://www.youtube.com/watch?v=La18GUTn1PI')]},
  {'title': 'Pater noster', 'lang': 'la', 'sub': k('Padrenuestro gregoriano', 'Gregorian Our Father', 'Padre nostro gregoriano', 'Pai-nosso gregoriano', 'Notre Père grégorien', 'Gregorianisches Vaterunser', 'Oratio dominica'),
   'note': k('«Señor, muéstranos al Padre»: la oración que Jesús nos enseñó.', '“Lord, show us the Father”: the prayer Jesus taught us.', '', '', '', '', ''),
   'listen': [listen('EcclesiaeTube', 'chant', 'https://www.youtube.com/watch?v=7KGFwZAiFCw')]}],
 'playlistLabel': k('San Fidel: escucha las tres piezas seguidas', 'Saint Fidelis: play all three pieces', 'San Fedele: ascolta tutti i brani', 'São Fidélis: ouve todas as peças', 'Saint Fidèle : écoute les trois pièces', 'Hl. Fidelis: alle Stücke anhören', 'S. Fidelis: omnia audi'),
 'bookDeep': {'links': [EG | {'lang': 'es'}, EGEN | {'lang': 'en'}],
  'es': {'title': 'Evangelii gaudium', 'paras': [
   'El papa Francisco firmó esta exhortación el 24 de noviembre de 2013, después del sínodo sobre la nueva evangelización. Es como el programa de su pontificado.',
   'Empieza por la alegría: la alegría del Evangelio llena el corazón y la vida entera de los que se encuentran con Jesús. Quien ha recibido esa alegría no puede guardársela.',
   'En el número 20 el Papa explica que en toda la Biblia aparece un movimiento de salida: Abraham sale de su tierra, Moisés es enviado, Jesús envía a sus discípulos a todos los pueblos.',
   'Por eso habla de una Iglesia en salida, una comunidad de discípulos misioneros que se adelantan, se involucran, acompañan, dan fruto y festejan.',
   'El primer capítulo trata de esa transformación misionera de la Iglesia. Los siguientes hablan de las dificultades de hoy, del anuncio del Evangelio, de su dimensión social y de los evangelizadores con espíritu.',
   'San Fidel fue un evangelizador así: dejó la seguridad de su oficio, defendió a los pobres y salió a predicar a donde lo enviaron, aunque era peligroso.',
   'El texto está gratis en la página del Vaticano. Es largo, pero se puede leer por capítulos.']},
  'en': {'title': 'Evangelii gaudium', 'paras': [
   'Pope Francis signed this exhortation on November 24, 2013, after the synod on the new evangelization. It is like the program of his pontificate.',
   'It begins with joy: the joy of the Gospel fills the hearts and lives of all who encounter Jesus. Whoever has received that joy cannot keep it to himself.',
   'In number 20 the Pope explains that throughout the Bible there appears a movement of going forth: Abraham leaves his land, Moses is sent, Jesus sends his disciples to all peoples.',
   'That is why he speaks of a Church that goes forth, a community of missionary disciples who take the first step, get involved, accompany, bear fruit and rejoice.',
   'The first chapter deals with this missionary transformation of the Church. The following ones speak of today’s difficulties, the proclamation of the Gospel, its social dimension and Spirit-filled evangelizers.',
   'Saint Fidelis was such an evangelizer: he left the security of his profession, defended the poor and went out to preach wherever he was sent, even when it was dangerous.',
   'The text is free on the Vatican website. It is long, but can be read chapter by chapter.']}}}

if __name__ == '__main__':
    build(D)
