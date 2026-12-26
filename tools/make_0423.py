import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 23 de abril de 2027: viernes de la IV semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-23'}
VN = {'label': 'Vatican News · Santos del 23 de abril: San Jorge, mártir', 'url': 'https://www.vaticannews.va/es/santos/04/23.html'}
TMA = {'label': 'San Juan Pablo II · Tertio millennio adveniente, 1994 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/1994/documents/hf_jp-ii_apl_19941110_tertio-millennio-adveniente.html'}
TMAEN = {'label': 'Saint John Paul II · Tertio millennio adveniente, 1994 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/1994/documents/hf_jp-ii_apl_19941110_tertio-millennio-adveniente.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / que no se turbe vuestro corazón; / creed en Dios y creed también en mí. / En la casa de mi Padre hay muchas moradas, / y voy a prepararos un lugar. / Cuando vaya y os lo prepare, / volveré y os llevaré conmigo, / para que donde estoy yo / estéis también vosotros. // '
      'Tomás te dijo: / Señor, no sabemos adónde vas, / ¿cómo podemos saber el camino? / Y tú le respondiste: / yo soy el camino, la verdad y la vida. // '
      'Hoy Pablo anuncia en los Hechos: / la promesa hecha a nuestros padres, / Dios nos la ha cumplido / resucitando a Jesús. // '
      'Señor, / cuando tenga miedo, / quédate a mi lado, / y que no se turbe mi corazón. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / tú eres mi hijo, / yo te he engendrado hoy. // '
      'Hoy recordamos a San Jorge, / el soldado que dio su vida por Cristo. / La tradición lo pinta venciendo a un dragón: / es el bien que vence al mal / con la fuerza de la fe. // '
      'Esta noche, / antes de dormir, / pon en manos de Dios el miedo / que más te pesa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: do not let your hearts be troubled; believe in God and believe also in me. In my Father’s house there are many dwelling places, and I go to prepare a place for you. When I go and prepare a place for you, I will come back and take you to myself, so that where I am you also may be. '
         'Thomas said to you: Lord, we do not know where you are going; how can we know the way? And you answered him: I am the way, the truth and the life. Today Paul proclaims in the Acts: the promise made to our ancestors God has fulfilled for us by raising Jesus. Lord, when I am afraid, stay at my side, and let my heart not be troubled. Amen.')

D = {'date': '2027-04-23', 'slug': 'san-jorge', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Jorge', 'title': 'El soldado que venció el miedo', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la IV semana de Pascua · Hch 13,26-33; Sal 2; Jn 14,1-6',
  'virtue': 'Valentía',
  'gesture': 'Hoy haz con valentía algo bueno que te da miedo.',
  'life': ['Sabemos muy poco de la vida de San Jorge. Según la tradición, era un soldado cristiano que dio su vida por Cristo en Lida, en Palestina, hacia el año 303, durante la persecución del emperador Diocleciano.',
           'Su recuerdo se extendió muy pronto por Oriente y Occidente. Ya en el siglo V, el papa Gelasio lo contaba entre los santos cuyos nombres veneran con razón los hombres, aunque sus obras solo las conoce Dios.',
           'En la Edad Media nació la leyenda del dragón: Jorge, a caballo, vence al monstruo y libera a una ciudad. La Iglesia la lee como una imagen: la fe que vence al mal y protege a los débiles.',
           'Hoy es patrono de muchos pueblos y lugares, como Inglaterra, Georgia y Cataluña, donde en su día se regalan rosas y libros. Innumerables iglesias en el mundo llevan su nombre.'],
  'facts': ['Según la tradición, San Jorge era un soldado que dio su vida por Cristo hacia el año 303.', 'La leyenda del dragón nació en la Edad Media.', 'Es patrono de Inglaterra, Georgia y Cataluña.'],
  'book': {'title': 'Tertio millennio adveniente', 'author': 'San Juan Pablo II, 1994', 'quote': 'La Iglesia del primer milenio nació de la sangre de los mártires.', 'cite': 'Tertio millennio adveniente, 37', 'note': 'La carta de San Juan Pablo II para preparar el Jubileo del año 2000, que recuerda a los mártires de los primeros siglos y a los de nuestro tiempo.'},
  'sources': [EV, VN, TMA],
  'nameNote': 'Jorge viene del griego «georgós»: el que trabaja la tierra, el agricultor.'},
 'en': {'name': 'Saint George', 'title': 'The soldier who overcame fear', 'prayer': PR_EN,
  'liturgy': 'Friday of the Fourth Week of Easter · Acts 13:26-33; Ps 2; Jn 14:1-6',
  'virtue': 'Courage',
  'gesture': 'Today bravely do something good that frightens you.',
  'life': ['We know very little of Saint George’s life. According to tradition, he was a Christian soldier who gave his life for Christ at Lydda, in Palestine, around 303, during the persecution of the emperor Diocletian.',
           'His memory spread very early through East and West. Already in the fifth century, Pope Gelasius counted him among the saints whose names are rightly revered by men, though their deeds are known only to God.',
           'In the Middle Ages the legend of the dragon was born: George, on horseback, defeats the monster and frees a city. The Church reads it as an image: faith that overcomes evil and protects the weak.',
           'Today he is patron of many peoples and places, such as England, Georgia and Catalonia, where roses and books are given on his day. Countless churches in the world bear his name.'],
  'facts': ['According to tradition, Saint George was a soldier who gave his life for Christ around 303.', 'The legend of the dragon was born in the Middle Ages.', 'He is patron of England, Georgia and Catalonia.'],
  'book': {'title': 'Tertio millennio adveniente', 'author': 'Saint John Paul II, 1994', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s letter preparing for the Jubilee of 2000, which remembers the martyrs of the first centuries and those of our time.'},
  'sources': [TMAEN],
  'nameNote': 'George comes from the Greek “georgos”: one who works the land, a farmer.'},
 'short': {
  'it': ('San Giorgio', 'Il soldato che vinse la paura', 'Oggi fai con coraggio qualcosa di buono che ti fa paura.', 'Signore, non si turbi il mio cuore. Amen.', 'È patrono dell’Inghilterra e della Georgia.', 'Coraggio'),
  'pt': ('São Jorge', 'O soldado que venceu o medo', 'Hoje faz com coragem algo bom que te dá medo.', 'Senhor, que não se perturbe o meu coração. Amém.', 'É padroeiro da Inglaterra e da Geórgia.', 'Coragem'),
  'fr': ('Saint Georges', 'Le soldat qui vainquit la peur', 'Aujourd’hui, fais avec courage une bonne chose qui te fait peur.', 'Seigneur, que mon cœur ne se trouble pas. Amen.', 'Il est patron de l’Angleterre et de la Géorgie.', 'Courage'),
  'de': ('Heiliger Georg', 'Der Soldat, der die Angst besiegte', 'Tu heute mutig etwas Gutes, das dir Angst macht.', 'Herr, lass mein Herz sich nicht verwirren. Amen.', 'Er ist Patron Englands und Georgiens.', 'Mut'),
  'la': ('Sanctus Georgius', 'Miles qui timorem vicit', 'Hodie fortiter bonum fac.', 'Domine, non turbetur cor meum. Amen.', 'Patronus Angliae.', 'Fortitudo')},
 'bookShort': ('Tertio millennio adveniente', 'Ioannes Paulus II'),
 'names': {'la': 'Georgius', 'es': 'Jorge', 'it': 'Giorgio', 'pt': 'Jorge', 'fr': 'Georges', 'en': 'George', 'de': 'Georg', 'pl': 'Jerzy', 'tl': 'Jorge', 'sw': 'Jorj'},
 'feast': k('23 de abril', 'April 23', '23 aprile', '23 de abril', '23 avril', '23. April', 'IX Kalendas Maias'),
 'places': [
  {'lat': 31.9516, 'lon': 34.8953, 'year': '303', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lida (hoy Lod)', 'Según la tradición, lugar de su martirio y su sepulcro.'), ('en', 'Lydda (today Lod)', 'By tradition, place of his martyrdom and tomb.'), ('it', 'Lidda', 'Luogo del martirio.'), ('pt', 'Lida', 'Lugar do martírio.'), ('fr', 'Lydda', 'Lieu du martyre.'), ('de', 'Lydda', 'Ort des Martyriums.'), ('la', 'Lydda', 'Locus martyrii.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Jorge', 'lead': '«Deus tuorum militum», «oh Dios, corona de tus soldados», el himno antiguo de los mártires; «O quam gloriosum est regnum», «qué glorioso es el reino donde los santos se alegran con Cristo», de Tomás Luis de Victoria, y «The Call» de Vaughan Williams, sobre el poema de George Herbert: «ven, mi camino, mi verdad, mi vida».'},
                'en': {'title': 'Music for Saint George', 'lead': '“Deus tuorum militum,” “O God, crown of your soldiers,” the ancient hymn of martyrs; Tomás Luis de Victoria’s “O quam gloriosum est regnum,” “how glorious is the kingdom where the saints rejoice with Christ”; and Vaughan Williams’s “The Call,” on George Herbert’s poem: “Come, my Way, my Truth, my Life.”'}},
 'hymns': [
  {'title': 'Deus tuorum militum', 'lang': 'la', 'sub': k('Himno de los mártires', 'Hymn of martyrs', 'Inno dei martiri', 'Hino dos mártires', 'Hymne des martyrs', 'Märtyrerhymnus', 'Hymnus de martyribus'),
   'note': k('«Oh Dios, suerte y corona de tus soldados»: para el santo soldado.', '“O God, the portion and crown of your soldiers”: for the soldier saint.', '', '', '', '', ''),
   'listen': [listen('Quodlibet', 'chant', 'https://www.youtube.com/watch?v=YaKOJmpIGaw')]},
  {'title': 'O quam gloriosum est regnum · Victoria', 'lang': 'la', 'sub': k('Motete para Todos los Santos', 'Motet for All Saints', 'Mottetto per Ognissanti', 'Moteto para Todos os Santos', 'Motet pour la Toussaint', 'Motette zu Allerheiligen', 'Motettum'),
   'note': k('Los santos que siguieron al Cordero, en la música del gran polifonista de Ávila.', 'The saints who followed the Lamb, in the music of the great polyphonist of Ávila.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=c8YctlsYBXg')]},
  {'title': 'The Call · Vaughan Williams', 'lang': 'en', 'sub': k('De las «Cinco canciones místicas»', 'From the Five Mystical Songs', 'Dalle Five Mystical Songs', 'Das Five Mystical Songs', 'Des Five Mystical Songs', 'Aus den Five Mystical Songs', 'Cantus'),
   'note': k('«Ven, mi camino, mi verdad, mi vida»: el poema de George Herbert sobre el Evangelio de hoy.', '“Come, my Way, my Truth, my Life”: George Herbert’s poem on today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('Orphean Sodality', 'voice', 'https://www.youtube.com/watch?v=jg9QZ_Jeqqo')]}],
 'playlistLabel': k('San Jorge: escucha las tres piezas seguidas', 'Saint George: play all three pieces', 'San Giorgio: ascolta tutti i brani', 'São Jorge: ouve todas as peças', 'Saint Georges : écoute les trois pièces', 'Hl. Georg: alle Stücke anhören', 'S. Georgius: omnia audi'),
 'bookDeep': {'links': [TMA | {'lang': 'es'}, TMAEN | {'lang': 'en'}],
  'es': {'title': 'Tertio millennio adveniente', 'paras': [
   'San Juan Pablo II firmó esta carta apostólica el 10 de noviembre de 1994, para preparar a la Iglesia al gran Jubileo del año 2000.',
   'La carta recorre la historia: el Hijo de Dios entra en el tiempo, y por eso el tiempo tiene sentido. Celebrar dos mil años de la Encarnación es dar gracias por ese regalo.',
   'Pide a los cristianos un examen de conciencia y un camino de conversión, y propone tres años de preparación dedicados a Jesucristo, al Espíritu Santo y al Padre.',
   'En el número 37 habla de los mártires. Dice que la Iglesia del primer milenio nació de la sangre de los mártires, y que su testimonio fue más decisivo que los cambios políticos de aquella época.',
   'Añade que, al final del segundo milenio, la Iglesia ha vuelto a ser Iglesia de mártires: sacerdotes, religiosos y laicos que en muchas partes del mundo han dado su vida por Cristo.',
   'Pide que no se pierda su memoria, y recuerda que católicos, ortodoxos, anglicanos y protestantes tienen mártires en común, y que ese testimonio también nos une.',
   'El texto está gratis en la página del Vaticano. El número 37 se lee en cinco minutos.']},
  'en': {'title': 'Tertio millennio adveniente', 'paras': [
   'Saint John Paul II signed this apostolic letter on November 10, 1994, to prepare the Church for the great Jubilee of the year 2000.',
   'The letter traces history: the Son of God enters time, and that is why time has meaning. Celebrating two thousand years of the Incarnation is giving thanks for that gift.',
   'It asks Christians for an examination of conscience and a path of conversion, and proposes three years of preparation devoted to Jesus Christ, the Holy Spirit and the Father.',
   'In number 37 it speaks of the martyrs. It says the Church of the first millennium was born of the blood of martyrs, and that their witness was more decisive than the political changes of that age.',
   'It adds that, at the end of the second millennium, the Church has once again become a Church of martyrs: priests, religious and lay people who in many parts of the world have given their lives for Christ.',
   'It asks that their memory not be lost, and recalls that Catholics, Orthodox, Anglicans and Protestants have martyrs in common, and that this witness also unites us.',
   'The text is free on the Vatican website. Number 37 takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
