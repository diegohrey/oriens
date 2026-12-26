import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 13 de febrero de 2027: sábado después de Ceniza', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-13'}
VN = {'label': 'Vatican News · Beato Jordán de Sajonia, sacerdote dominico', 'url': 'https://www.vaticannews.va/es/santos/02/13/b--jordan-de-saxonia--sacerdote-dominico.html'}
VNEN = {'label': 'Vatican News · Blessed Jordan of Saxony, Dominican', 'url': 'https://www.vaticannews.va/en/saints/02/13/b--jordan-of-saxony--dominican-.html'}
B10 = {'label': 'Benedicto XVI · Audiencia general del 3 de febrero de 2010: Santo Domingo de Guzmán (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20100203.html'}
B10EN = {'label': 'Benedict XVI · General audience of February 3, 2010: Saint Dominic (vatican.va, in Spanish)', 'url': B10['url']}

AM = ('Beato Jordán de Sajonia, / eras estudiante en París / cuando conociste a Santo Domingo. / Al año siguiente te hiciste fraile predicador. // '
      'Después guiaste la Orden de Domingo, / y tu palabra encendía a los jóvenes: / bajo tu cuidado, / los frailes pasaron de unos trescientos / a cuatro mil. // '
      'Tu regla de vida era sencilla: / vivir honestamente, / amar / y enseñar. / Y la viviste con alegría hasta el final. // '
      'Hoy el Evangelio cuenta / que Jesús llamó a Leví, / un cobrador de impuestos, / y le dijo: sígueme. / Y Leví lo dejó todo / y lo siguió. // '
      'Señor, / llama hoy a muchos jóvenes a seguirte. / Y a nosotros danos un corazón disponible, / para responder sin miedo / cuando nos llames. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Jesús dijo hoy: / no necesitan médico los sanos, / sino los enfermos. / No he venido a llamar a justos, / sino a pecadores. // '
      'Esta noche no tengas miedo de presentarte ante él / tal como eres, / con tus heridas y tus cansancios. / Él no se cansa de llamarte. // '
      'Y antes de dormir, / reza con los frailes dominicos / la Salve a la Virgen María. // '
      'Beato Jordán, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Blessed Jordan of Saxony, you were a student in Paris when you met Saint Dominic. The following year you became a friar preacher. Later you led Dominic’s Order, and your words set young people on fire: under your care, the friars grew from about three hundred to four thousand. '
         'Your rule of life was simple: live honestly, love and teach. And you lived it joyfully to the end. Today the Gospel tells how Jesus called Levi, a tax collector, and said to him: follow me. And Levi left everything and followed him. '
         'Lord, call many young people to follow you today. And give us a willing heart, to answer without fear when you call. Amen.')

D = {'date': '2027-02-13', 'slug': 'beato-jordan-de-sajonia', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Beato Jordán de Sajonia', 'title': 'Sacerdote dominico, sucesor de Santo Domingo', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado después de Ceniza · Martirologio: Beato Jordán de Sajonia, presbítero · Is 58,9b-14; Sal 86; Lc 5,27-32',
  'virtue': 'La alegría de llamar a otros a Cristo',
  'gesture': 'Hoy dile a un joven que Dios cuenta con él.',
  'life': ['Jordán nació en Westfalia, en Alemania, a finales del siglo doce. Poco se sabe de sus primeros años. Estudiaba en París cuando, en 1219, conoció a Santo Domingo de Guzmán, que lo eligió como confesor. Al año siguiente, en 1220, tomó el hábito de los frailes predicadores.',
           'Fue provincial de Lombardía y, tras la partida de Santo Domingo al cielo en 1221, quedó al frente de la Orden como su sucesor. Trabajó en las primeras Constituciones de los dominicos y escribió un librito sobre los comienzos de la Orden, que hoy es la fuente principal para conocer a Santo Domingo.',
           'Fue un gran predicador, sobre todo entre los estudiantes de las universidades, y durante unos veinte años recorrió Europa predicando. Bajo su guía, los frailes pasaron de unos trescientos a cuatro mil, y los conventos de treinta a trescientos. Se conservan sus cartas a la beata Diana de Andaló, una monja dominica de Bolonia. Según la tradición dominicana, fue él quien introdujo el canto de la Salve después de Completas.',
           'Su lema era «vivir honestamente, amar, enseñar». Volviendo de una peregrinación a Tierra Santa, partió al cielo en un naufragio cerca de Acre, en 1237. Los frailes encontraron su cuerpo y lo sepultaron en su iglesia. La Iglesia lo venera como beato.'],
  'facts': ['Santo Domingo lo eligió como confesor en París, en 1219.', 'Bajo su guía los dominicos pasaron de unos trescientos a cuatro mil frailes.', 'Escribió el primer relato de los comienzos de la Orden de Predicadores.'],
  'book': {'title': 'Santo Domingo de Guzmán', 'author': 'Benedicto XVI, catequesis de 2010', 'quote': 'Hablaba siempre con Dios y de Dios.', 'cite': 'Benedicto XVI, 3 de febrero de 2010, recordando las palabras de Jordán sobre Domingo', 'note': 'La catequesis de Benedicto XVI sobre Santo Domingo, que se apoya en lo que escribió de él el beato Jordán.'},
  'sources': [EV, VN, B10],
  'nameNote': '«Jordán» viene del río Jordán, donde Jesús fue bautizado. En alemán se dice Jordan.'},
 'en': {'name': 'Blessed Jordan of Saxony', 'title': 'Dominican priest, successor of Saint Dominic', 'prayer': PR_EN,
  'liturgy': 'Saturday after Ash Wednesday · Roman Martyrology: Blessed Jordan of Saxony, priest · Is 58:9b-14; Ps 86; Lk 5:27-32',
  'virtue': 'The joy of calling others to Christ',
  'gesture': 'Today tell a young person that God is counting on them.',
  'life': ['Jordan was born in Westphalia, Germany, at the end of the twelfth century. Little is known of his early years. He was studying in Paris when, in 1219, he met Saint Dominic, who chose him as his confessor. The following year, 1220, he took the habit of the Friars Preachers.',
           'He was provincial of Lombardy and, after Saint Dominic went to heaven in 1221, he led the Order as his successor. He worked on the first Dominican Constitutions and wrote a small book on the beginnings of the Order, which today is the main source for knowing Saint Dominic.',
           'He was a great preacher, above all among university students, and for some twenty years he travelled Europe preaching. Under his guidance the friars grew from about three hundred to four thousand, and the houses from thirty to three hundred. His letters to Blessed Diana d’Andalò, a Dominican nun of Bologna, survive. According to Dominican tradition, he introduced the singing of the Salve Regina after Compline.',
           'His motto was “live honestly, love, teach.” Returning from a pilgrimage to the Holy Land, he went to heaven in a shipwreck near Acre in 1237. The friars found his body and buried it in their church. The Church honors him as Blessed.'],
  'facts': ['Saint Dominic chose him as his confessor in Paris in 1219.', 'Under his guidance the Dominicans grew from about three hundred to four thousand friars.', 'He wrote the first account of the beginnings of the Order of Preachers.'],
  'book': {'title': 'Saint Dominic', 'author': 'Benedict XVI, catechesis of 2010', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Dominic, which draws on what Blessed Jordan wrote about him.'},
  'sources': [VNEN, B10EN],
  'nameNote': '“Jordan” comes from the river Jordan, where Jesus was baptized.'},
 'short': {
  'it': ('Beato Giordano di Sassonia', 'Domenicano', 'Oggi di’ a un giovane che Dio conta su di lui.', 'Beato Giordano, prega per noi. Amen.', 'Successore di san Domenico, salito al cielo nel 1237.', 'Gioia di chiamare a Cristo'),
  'pt': ('Beato Jordão da Saxónia', 'Dominicano', 'Hoje diz a um jovem que Deus conta com ele.', 'Beato Jordão, roga por nós. Amém.', 'Sucessor de São Domingos.', 'Alegria de chamar a Cristo'),
  'fr': ('Bienheureux Jourdain de Saxe', 'Dominicain', 'Aujourd’hui, dis à un jeune que Dieu compte sur lui.', 'Bienheureux Jourdain, prie pour nous. Amen.', 'Successeur de saint Dominique.', 'La joie d’appeler au Christ'),
  'de': ('Seliger Jordan von Sachsen', 'Dominikaner', 'Sage heute einem jungen Menschen, dass Gott auf ihn zählt.', 'Seliger Jordan, bitte für uns. Amen.', 'Nachfolger des heiligen Dominikus.', 'Freude, zu Christus zu rufen'),
  'la': ('Beatus Iordanus de Saxonia', 'Ordinis Praedicatorum', 'Hodie iuveni dic Deum in eo confidere.', 'Beate Iordane, ora pro nobis. Amen.', 'Successor sancti Dominici.', 'Gaudium vocandi ad Christum')},
 'bookShort': ('De sancto Dominico, MMX', 'Benedictus XVI'),
 'names': {'la': 'Iordanus', 'es': 'Jordán', 'it': 'Giordano', 'pt': 'Jordão', 'fr': 'Jourdain', 'en': 'Jordan', 'de': 'Jordan', 'pl': 'Jordan', 'tl': 'Jordan', 'sw': 'Yordani'},
 'feast': k('13 de febrero', 'February 13', '13 febbraio', '13 de fevereiro', '13 février', '13. Februar', 'Idibus Februariis'),
 'places': [
  {'lat': 48.8530, 'lon': 2.3499, 'year': '1219', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'París', 'Conoce a Santo Domingo.'), ('en', 'Paris', 'Meets Saint Dominic.'), ('it', 'Parigi', 'Incontra san Domenico.'), ('pt', 'Paris', 'Conhece São Domingos.'), ('fr', 'Paris', 'Rencontre saint Dominique.'), ('de', 'Paris', 'Begegnung mit Dominikus.'), ('la', 'Lutetia', 'Sanctum Dominicum convenit.')]}},
  {'lat': 32.9271, 'lon': 35.0818, 'year': '1237', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Acre', 'Parte al cielo en un naufragio.'), ('en', 'Acre', 'Goes to heaven in a shipwreck.'), ('it', 'Acri', 'Naufragio.'), ('pt', 'Acre', 'Naufrágio.'), ('fr', 'Saint-Jean-d’Acre', 'Naufrage.'), ('de', 'Akko', 'Schiffbruch.'), ('la', 'Ptolemais', 'Naufragium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del beato Jordán de Sajonia', 'lead': 'La Salve dominicana, que según la tradición él hizo cantar cada noche, la antífona «O lumen Ecclesiae» a Santo Domingo, y el salmo 86 del día, «Inclina, Señor, tu oído», en el canto propio de los dominicos.'},
                'en': {'title': 'Music for Blessed Jordan of Saxony', 'lead': 'The Dominican Salve Regina, which tradition says he had sung each night, the antiphon “O lumen Ecclesiae” to Saint Dominic, and the day’s Psalm 86, “Incline your ear, O Lord,” in the Dominicans’ own chant.'}},
 'hymns': [
  {'title': 'Salve Regina, canto dominicano', 'lang': 'la', 'sub': k('Antífona mariana de la noche', 'Marian antiphon of the night', 'Antifona mariana della notte', 'Antífona mariana da noite', 'Antienne mariale du soir', 'Marianische Nachtantiphon', 'Antiphona'),
   'note': k('Los dominicos la cantan cada noche en procesión al final de Completas, una costumbre que la tradición atribuye al beato Jordán.', 'The Dominicans sing it each night in procession at the end of Compline, a custom tradition attributes to Blessed Jordan.', '', '', '', '', ''),
   'listen': [listen('DominicanaVideo', 'chant', 'https://www.youtube.com/watch?v=PwM3C0_WpTw')]},
  {'title': 'O lumen Ecclesiae', 'lang': 'la', 'sub': k('Antífona a Santo Domingo', 'Antiphon to Saint Dominic', 'Antifona a san Domenico', 'Antífona a São Domingos', 'Antienne à saint Dominique', 'Antiphon an den heiligen Dominikus', 'Antiphona'),
   'note': k('«Oh luz de la Iglesia, doctor de la verdad»: el canto de los dominicos a su fundador, el padre a quien Jordán sucedió.', '“O light of the Church, teacher of truth”: the Dominicans’ song to their founder, the father Jordan succeeded.', '', '', '', '', ''),
   'listen': [listen('Frailes dominicos de Inglaterra (Godzdogz)', 'chant', 'https://www.youtube.com/watch?v=Ic2SFS1LbrM')]},
  {'title': 'Inclina, Domine', 'lang': 'la', 'sub': k('Salmo 86, canto dominicano', 'Psalm 86, Dominican chant', 'Salmo 86, canto domenicano', 'Salmo 86, canto dominicano', 'Psaume 86, chant dominicain', 'Psalm 86, dominikanischer Choral', 'Psalmus LXXXV'),
   'note': k('El salmo responsorial de hoy, «Inclina tu oído, Señor, y respóndeme», en el canto propio de la Orden de Predicadores.', 'Today’s responsorial psalm, “Incline your ear, O Lord, and answer me,” in the chant of the Order of Preachers.', '', '', '', '', ''),
   'listen': [listen('OPChant', 'chant', 'https://www.youtube.com/watch?v=onOyRR_Z644')]}],
 'playlistLabel': k('Beato Jordán de Sajonia: escucha las tres piezas seguidas', 'Blessed Jordan of Saxony: play all three pieces', 'Beato Giordano: ascolta tutti i brani', 'Beato Jordão: ouve todas as peças', 'Bienheureux Jourdain : écoute les trois pièces', 'Seliger Jordan: alle Stücke anhören', 'Beatus Iordanus: omnia audi'),
 'bookDeep': {'links': [B10 | {'lang': 'es'}, VNEN | {'lang': 'en'}],
  'es': {'title': 'Santo Domingo de Guzmán', 'paras': [
   'El 3 de febrero de 2010 Benedicto XVI dedicó su catequesis de los miércoles a Santo Domingo de Guzmán, dentro de una serie sobre las órdenes que renovaron la Iglesia en la Edad Media.',
   'Empieza con una oración del beato Jordán de Sajonia, su sucesor, que decía de Domingo que hablaba siempre con Dios y de Dios. En los santos, comenta el Papa, el amor a Dios y el amor al prójimo van siempre juntos.',
   'Cuenta su vida: nació en Caleruega, en Castilla, hacia 1170; estudió en Palencia, y en un tiempo de hambre vendió sus libros, que eran valiosísimos, para dar de comer a los pobres. Como canónigo de Osma vivió su cargo como servicio y no como ocasión de prestigio.',
   'Acompañando a su obispo, Diego de Osma, descubrió dos necesidades: pueblos que no conocían a Cristo y cristianos divididos en el sur de Francia. Respondió con una vida pobre y sencilla, con la predicación y con el diálogo.',
   'Así nació la Orden de Predicadores: frailes sin grandes propiedades, libres para estudiar y predicar, con una vida de comunidad y de oración. Domingo envió a sus frailes a las universidades, y el Papa cita de nuevo el libro de Jordán para mostrar cómo Domingo acogía a todos con caridad.',
   'El lema de la Orden resume su espíritu: contemplar y dar a otros lo contemplado. Domingo partió al cielo en Bolonia en 1221, y sus hijos difundieron el rezo del rosario.',
   'La catequesis está gratis en la página del Vaticano y se lee en un cuarto de hora. Es la mejor puerta para conocer a Domingo a través de los ojos de Jordán.']},
  'en': {'title': 'Saint Dominic', 'paras': [
   'On February 3, 2010, Benedict XVI devoted his Wednesday catechesis to Saint Dominic, within a series on the orders that renewed the Church in the Middle Ages.',
   'He begins with a prayer by Blessed Jordan of Saxony, Dominic’s successor, who said that Dominic always spoke with God and about God. In the saints, the Pope comments, love of God and love of neighbor always go together.',
   'He tells his life: born in Caleruega, in Castile, around 1170; he studied in Palencia, and in a time of famine he sold his very valuable books to feed the poor. As a canon of Osma he lived his post as service, not as a chance for prestige.',
   'Travelling with his bishop, Diego of Osma, he discovered two needs: peoples who did not know Christ, and Christians divided in southern France. He answered with a poor and simple life, with preaching and with dialogue.',
   'So the Order of Preachers was born: friars without large properties, free to study and preach, with a life of community and prayer. Dominic sent his friars to the universities, and the Pope again cites Jordan’s book to show how Dominic welcomed everyone with charity.',
   'The Order’s motto sums up its spirit: to contemplate and to give to others what has been contemplated. Dominic went to heaven in Bologna in 1221, and his sons spread the prayer of the rosary.',
   'The catechesis is free on the Vatican website and takes about fifteen minutes to read. It is the best door for meeting Dominic through Jordan’s eyes.']}}}

if __name__ == '__main__':
    build(D)
