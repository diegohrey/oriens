import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 7 de abril de 2027: San Juan Bautista de La Salle', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-07'}
GE = {'label': 'Concilio Vaticano II · Gravissimum educationis, declaración sobre la educación cristiana, 28 de octubre de 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651028_gravissimum-educationis_sp.html'}
GEEN = {'label': 'Second Vatican Council · Gravissimum educationis, Declaration on Christian Education, October 28, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651028_gravissimum-educationis_en.html'}

AM = ('Señor Jesús, / tanto amó Dios al mundo, / que entregó a su Hijo único, / para que todo el que crea en él / no se pierda, / sino que tenga vida eterna. / Dios no mandó a su Hijo al mundo para juzgar al mundo, / sino para que el mundo se salve por él. // '
      'La luz vino al mundo, / y quien obra la verdad / se acerca a la luz. // '
      'Hoy San Juan Bautista de La Salle / nos recuerda a los niños que aprenden / y a los maestros que enseñan / con paciencia y con amor. / Él dejó su comodidad / para abrir escuelas a los niños pobres. // '
      'Señor, / bendice hoy a nuestros maestros, / a los niños y jóvenes de nuestras escuelas, / y haz que todos caminemos en tu luz. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / si el afligido invoca al Señor, / él lo escucha. // '
      'Hoy los apóstoles estaban en la cárcel, / y de noche un ángel del Señor abrió las puertas / y les dijo: / id al templo / y anunciad al pueblo las palabras de esta vida. // '
      'Esta noche, / antes de dormir, / da gracias a Dios por un maestro / que te enseñó a vivir, / y reza por él. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, God so loved the world that he gave his only Son, so that everyone who believes in him might not perish but have eternal life. God did not send his Son into the world to condemn the world, but that the world might be saved through him. The light came into the world, and whoever lives the truth comes to the light. '
         'Today Saint John Baptist de La Salle reminds us of the children who learn and the teachers who teach with patience and love. He left his comfort to open schools for poor children. Lord, bless our teachers today, the children and young people of our schools, and make us all walk in your light. Amen.')

D = {'date': '2027-04-07', 'slug': 'san-juan-bautista-de-la-salle', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Juan Bautista de La Salle', 'title': 'Escuelas para los niños pobres', 'am': AM, 'pm': PM,
  'liturgy': 'Memoria de San Juan Bautista de La Salle, presbítero · Hch 5,17-26; Sal 33; Jn 3,16-21',
  'virtue': 'Paciencia',
  'gesture': 'Hoy da las gracias a un maestro que te enseñó algo importante.',
  'life': ['Juan Bautista de La Salle nació en Reims, en Francia, en 1651, en una familia acomodada. Fue ordenado sacerdote y era canónigo de la catedral, con una vida cómoda y asegurada.',
           'Un encuentro con un laico que quería abrir escuelas para niños pobres cambió su vida. Empezó a ayudar a unos maestros, los recibió en su casa y poco a poco renunció a su cargo y a su fortuna para vivir como ellos.',
           'Con ellos fundó los Hermanos de las Escuelas Cristianas, religiosos laicos dedicados a enseñar gratis a los niños pobres. Enseñaban en francés, no en latín, agrupaban a los alumnos por niveles y preparaban a los maestros para su tarea.',
           'Pasó muchas dificultades y oposiciones, pero su obra se extendió por Francia y después por todo el mundo. Partió a la casa del Padre en Ruan el 7 de abril de 1719, Viernes Santo. León XIII lo canonizó en 1900, y Pío XII lo declaró en 1950 patrono de los educadores.'],
  'facts': ['San Juan Bautista de La Salle fundó los Hermanos de las Escuelas Cristianas.', 'En sus escuelas se enseñaba en francés y no en latín.', 'Pío XII lo declaró en 1950 patrono de los educadores.'],
  'book': {'title': 'Gravissimum educationis', 'author': 'Concilio Vaticano II, 1965', 'quote': 'La presencia de la Iglesia en la tarea de la enseñanza se manifiesta, sobre todo, por la escuela católica.', 'cite': 'Gravissimum educationis, 8', 'note': 'La declaración del Concilio sobre la educación cristiana, el gran tema de la vida de San Juan Bautista de La Salle.'},
  'sources': [EV, GE],
  'nameNote': 'Juan viene del hebreo Yohanán, «Dios es misericordioso»; Bautista recuerda a San Juan el Bautista. La Salle es su apellido familiar.'},
 'en': {'name': 'Saint John Baptist de La Salle', 'title': 'Schools for poor children', 'prayer': PR_EN,
  'liturgy': 'Memorial of Saint John Baptist de La Salle, priest · Acts 5:17-26; Ps 34; Jn 3:16-21',
  'virtue': 'Patience',
  'gesture': 'Today thank a teacher who taught you something important.',
  'life': ['John Baptist de La Salle was born in Reims, France, in 1651, into a well-off family. He was ordained a priest and was a canon of the cathedral, with a comfortable, secure life.',
           'A meeting with a layman who wanted to open schools for poor children changed his life. He began to help some teachers, took them into his house, and little by little gave up his position and his fortune to live as they did.',
           'With them he founded the Brothers of the Christian Schools, lay religious devoted to teaching poor children free of charge. They taught in French, not Latin, grouped pupils by level and trained teachers for their work.',
           'He went through many difficulties and much opposition, but his work spread through France and then the whole world. He went home to the Father in Rouen on April 7, 1719, Good Friday. Leo XIII canonized him in 1900, and Pius XII declared him patron of teachers in 1950.'],
  'facts': ['Saint John Baptist de La Salle founded the Brothers of the Christian Schools.', 'His schools taught in French, not Latin.', 'Pius XII declared him patron of teachers in 1950.'],
  'book': {'title': 'Gravissimum educationis', 'author': 'Second Vatican Council, 1965', 'quote': 'The influence of the Church in the field of education is shown in a special manner by the Catholic school.', 'cite': 'Gravissimum educationis, 8', 'note': 'The Council’s declaration on Christian education, the great theme of Saint John Baptist de La Salle’s life.'},
  'sources': [GEEN],
  'nameNote': 'John comes from the Hebrew Yohanan, “God is merciful”; Baptist recalls Saint John the Baptist. La Salle is his family name.'},
 'short': {
  'it': ('San Giovanni Battista de La Salle', 'Scuole per i bambini poveri', 'Oggi ringrazia un maestro che ti ha insegnato qualcosa di importante.', 'Signore, benedici i nostri maestri e i bambini delle nostre scuole. Amen.', 'Fondò i Fratelli delle Scuole Cristiane.', 'Pazienza'),
  'pt': ('São João Batista de La Salle', 'Escolas para as crianças pobres', 'Hoje agradece a um professor que te ensinou algo importante.', 'Senhor, abençoa os nossos professores e as crianças das nossas escolas. Amém.', 'Fundou os Irmãos das Escolas Cristãs.', 'Paciência'),
  'fr': ('Saint Jean-Baptiste de La Salle', 'Des écoles pour les enfants pauvres', 'Aujourd’hui, remercie un maître qui t’a appris quelque chose d’important.', 'Seigneur, bénis nos maîtres et les enfants de nos écoles. Amen.', 'Il fonda les Frères des Écoles chrétiennes.', 'Patience'),
  'de': ('Heiliger Johannes Baptist de La Salle', 'Schulen für arme Kinder', 'Danke heute einem Lehrer, der dir etwas Wichtiges beigebracht hat.', 'Herr, segne unsere Lehrer und die Kinder unserer Schulen. Amen.', 'Er gründete die Brüder der christlichen Schulen.', 'Geduld'),
  'la': ('Sanctus Ioannes Baptista de La Salle', 'Scholae pro pueris pauperibus', 'Hodie magistro gratias age.', 'Domine, benedic magistris et pueris. Amen.', 'Fratres Scholarum Christianarum condidit.', 'Patientia')},
 'bookShort': ('Gravissimum educationis', 'Concilium Vaticanum II'),
 'names': {'la': 'Ioannes Baptista de La Salle', 'es': 'Juan Bautista de La Salle', 'it': 'Giovanni Battista de La Salle', 'pt': 'João Batista de La Salle', 'fr': 'Jean-Baptiste de La Salle', 'en': 'John Baptist de La Salle', 'de': 'Johannes Baptist de La Salle', 'pl': 'Jan Chrzciciel de La Salle', 'tl': 'Juan Bautista de La Salle', 'sw': 'Yohane Mbatizaji wa La Salle'},
 'feast': k('7 de abril', 'April 7', '7 aprile', '7 de abril', '7 avril', '7. April', 'VII Idus Apriles'),
 'places': [
  {'lat': 49.2583, 'lon': 4.0317, 'year': '1651', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Reims, Francia', 'Nace y funda las primeras escuelas.'), ('en', 'Reims, France', 'He is born and founds the first schools.'), ('it', 'Reims, Francia', 'Nasce e fonda le prime scuole.'), ('pt', 'Reims, França', 'Nasce e funda as primeiras escolas.'), ('fr', 'Reims', 'Il naît et fonde les premières écoles.'), ('de', 'Reims, Frankreich', 'Geburt und erste Schulen.'), ('la', 'Remi', 'Nascitur et scholas condit.')]}},
  {'lat': 49.4432, 'lon': 1.0999, 'year': '1719', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Ruan, Francia', 'Parte a la casa del Padre el Viernes Santo de 1719.'), ('en', 'Rouen, France', 'He goes home to the Father on Good Friday 1719.'), ('it', 'Rouen, Francia', 'Torna al Padre nel 1719.'), ('pt', 'Ruão, França', 'Parte para o Pai em 1719.'), ('fr', 'Rouen', 'Il rejoint le Père en 1719.'), ('de', 'Rouen, Frankreich', 'Heimgang 1719.'), ('la', 'Rotomagus', 'Ad Patrem migrat MDCCXIX.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan Bautista de La Salle', 'lead': '«God so loved the world», «tanto amó Dios al mundo», el Evangelio de hoy en la música de John Stainer; la misma frase en la cantata BWV 68 de Bach, con el aria «Mein gläubiges Herze», y el salmo «Laudate pueri Dominum», «alabad, niños, al Señor», de William Byrd, para el santo de los niños y sus maestros.'},
                'en': {'title': 'Music for Saint John Baptist de La Salle', 'lead': '“God so loved the world,” today’s Gospel in John Stainer’s setting; the same words in Bach’s cantata BWV 68, with the aria “Mein gläubiges Herze”; and the psalm “Laudate pueri Dominum,” “praise the Lord, you children,” by William Byrd, for the saint of children and their teachers.'}},
 'hymns': [
  {'title': 'God so loved the world · Stainer', 'lang': 'en', 'sub': k('De The Crucifixion, sobre Juan 3,16', 'From The Crucifixion, on John 3:16', 'Da The Crucifixion', 'De The Crucifixion', 'Extrait de The Crucifixion', 'Aus The Crucifixion', 'Ex The Crucifixion'),
   'note': k('El versículo más conocido del Evangelio de Juan, el de hoy, en un coro sencillo y profundo.', 'The best-known verse of John’s Gospel, today’s, in a simple and deep chorus.', '', '', '', '', ''),
   'listen': [listen('Choir of the Basilica of the National Shrine', 'choir', 'https://www.youtube.com/watch?v=0RkDG11kOU8')]},
  {'title': 'Mein gläubiges Herze, BWV 68 · Bach', 'lang': 'de', 'sub': k('Cantata «Also hat Gott die Welt geliebt»', 'Cantata “Also hat Gott die Welt geliebt”', 'Cantata BWV 68', 'Cantata BWV 68', 'Cantate BWV 68', 'Kantate BWV 68', 'Cantata'),
   'note': k('«Corazón mío, alégrate, canta, porque tu Jesús está aquí»: el aria más alegre de la cantata sobre Juan 3,16.', '“My believing heart, rejoice, sing, for your Jesus is here”: the most joyful aria of the cantata on John 3:16.', '', '', '', '', ''),
   'listen': [listen('Oslo Circles', 'voice', 'https://www.youtube.com/watch?v=HFO5BZR54oo')]},
  {'title': 'Laudate pueri Dominum · Byrd', 'lang': 'la', 'sub': k('Salmo 112, de las Cantiones sacrae de 1575', 'Psalm 113, from the 1575 Cantiones sacrae', 'Salmo 113', 'Salmo 113', 'Psaume 113', 'Psalm 113', 'Psalmus CXII'),
   'note': k('«Alabad, niños, al Señor»: un salmo para las escuelas y para quienes enseñan.', '“Praise the Lord, you children”: a psalm for schools and for those who teach.', '', '', '', '', ''),
   'listen': [listen('Deller Consort', 'polyphony', 'https://www.youtube.com/watch?v=oeJao63D3bM')]}],
 'playlistLabel': k('San Juan Bautista de La Salle: escucha las tres piezas seguidas', 'Saint John Baptist de La Salle: play all three pieces', 'San Giovanni Battista de La Salle: ascolta tutti i brani', 'São João Batista de La Salle: ouve todas as peças', 'Saint Jean-Baptiste de La Salle : écoute les trois pièces', 'Hl. Johannes Baptist de La Salle: alle Stücke anhören', 'S. Ioannes Baptista de La Salle: omnia audi'),
 'bookDeep': {'links': [GE | {'lang': 'es'}, GEEN | {'lang': 'en'}],
  'es': {'title': 'Gravissimum educationis', 'paras': [
   'El 28 de octubre de 1965, San Pablo VI promulgó la declaración Gravissimum educationis del Concilio Vaticano II, sobre la educación cristiana. Es un texto breve, de doce números.',
   'Empieza afirmando que todos los hombres, de cualquier raza, condición y edad, tienen derecho a una educación que responda a su dignidad, y que la educación es tarea de toda la sociedad.',
   'Después explica qué es la educación cristiana: no solo formar a la persona, sino ayudar a los bautizados a conocer cada vez más el misterio de la salvación y a vivir como hijos de Dios.',
   'Recuerda que los padres son los primeros y principales educadores de sus hijos, y que la familia es la primera escuela de las virtudes. La Iglesia y la sociedad deben ayudarles en esa tarea.',
   'Dedica varios números a la escuela, y especialmente a la escuela católica, que quiere crear un ambiente animado por el espíritu del Evangelio, de libertad y de caridad. Pide un cuidado especial por los más pobres y por quienes están lejos de la fe.',
   'Habla con gran respeto de los maestros: su vocación es hermosa y de suma importancia, y exige una preparación cuidadosa y un testimonio de vida. Es exactamente lo que soñó San Juan Bautista de La Salle.',
   'El texto está gratis en la página del Vaticano y se lee en veinte minutos.']},
  'en': {'title': 'Gravissimum educationis', 'paras': [
   'On October 28, 1965, Saint Paul VI promulgated the Second Vatican Council’s declaration Gravissimum educationis, on Christian education. It is a short text of twelve sections.',
   'It begins by stating that all people, of every race, condition and age, have a right to an education suited to their dignity, and that education is the task of the whole of society.',
   'Then it explains what Christian education is: not only forming the person, but helping the baptized to know ever more deeply the mystery of salvation and to live as children of God.',
   'It recalls that parents are the first and principal educators of their children, and that the family is the first school of the virtues. The Church and society must help them in this task.',
   'It devotes several sections to schools, and especially to the Catholic school, which seeks to create an atmosphere enlivened by the Gospel spirit of freedom and charity. It asks for special care for the poorest and for those far from the faith.',
   'It speaks with great respect of teachers: their vocation is beautiful and of great importance, and it demands careful preparation and the witness of a life. That is exactly what Saint John Baptist de La Salle dreamed of.',
   'The text is free on the Vatican website and takes twenty minutes to read.']}}}

if __name__ == '__main__':
    build(D)
