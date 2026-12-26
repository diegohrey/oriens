import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 20 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-20'}
SEB = {'label': 'Catholic Encyclopedia · St. Sebastian (New Advent)', 'url': 'https://www.newadvent.org/cathen/13668a.htm'}
FAB = {'label': 'Catholic Encyclopedia · Pope Saint Fabian (New Advent)', 'url': 'https://www.newadvent.org/cathen/05742d.htm'}
CIC = {'label': 'Catecismo de la Iglesia Católica, nn. 2471-2474: el testimonio y el martirio (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p3s2c2a8_sp.html'}

AM = ('San Fabián y San Sebastián, / hoy la Iglesia los recuerda juntos. // '
      'Fabián era un laico de Roma, / y cuando el pueblo elegía al nuevo papa, / lo escogieron a él. / Cuidó de los pobres de la ciudad, / y entregó la vida por Cristo. // '
      'Sebastián vino de Milán / y dio testimonio en Roma / hasta dar la vida por su fe. / Desde hace siglos el pueblo lo invoca / en tiempos de peste y de enfermedad. // '
      'Hoy pedimos por los enfermos, / por los médicos y enfermeras, / y por los cristianos que sufren por creer. // '
      'Señor, / dales a todos un corazón valiente, / y a nosotros, / la fuerza de no avergonzarnos de ti / en el trabajo, / en la calle / y en la casa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'En el Evangelio de hoy, / Jesús sana en sábado / a un hombre con la mano paralizada. / Le dice: / extiende la mano. // '
      'Esta noche extiende tú también la mano hacia Dios / con lo que tienes cansado o herido, / y déjalo en sus manos. // '
      'Reza por un enfermo que conozcas, / y por quien lo cuida. // '
      'San Fabián y San Sebastián, / rueguen por nosotros / y por los que sufren. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Fabian and Saint Sebastian, today the Church remembers you together. Fabian was a layman of Rome, and when the people were choosing the new pope, they chose him. He cared for the poor of the city and gave his life for Christ. '
         'Sebastian came from Milan and bore witness in Rome until he died for his faith. For centuries the people have called on him in times of plague and sickness. '
         'Today we pray for the sick, for doctors and nurses, and for Christians who suffer for their faith. Lord, give them all a brave heart, and give us the strength not to be ashamed of you at work, in the street and at home. Amen.')

D = {'date': '2027-01-20', 'slug': 'san-fabian-y-san-sebastian', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Fabián y San Sebastián', 'title': 'Papa y mártir; mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la II semana del tiempo ordinario · Heb 7,1-3.15-17; Sal 110; Mc 3,1-6 · se recuerda a San Fabián, papa y mártir, y a San Sebastián, mártir',
  'virtue': 'La valentía de dar testimonio',
  'gesture': 'Hoy visita, llama o escríbele a un enfermo, o reza un Padrenuestro por los médicos y enfermeras de tu ciudad.',
  'life': ['Fabián era un laico de Roma. En el año 236, cuando el clero y el pueblo se reunieron para elegir al nuevo obispo de la ciudad, el historiador Eusebio cuenta que una paloma se posó sobre él, y todos lo eligieron por unanimidad.',
           'Gobernó la Iglesia de Roma catorce años. Dividió la ciudad en siete distritos, cada uno a cargo de un diácono, para atender a los pobres, e hizo recoger las actas de los mártires. Al empezar la persecución del emperador Decio, partió hacia Dios como mártir el 20 de enero del año 250. Su tumba, en la cripta de los papas de las catacumbas de San Calixto, lleva escrito en griego: «Fabián, obispo, mártir».',
           'De Sebastián se sabe con certeza que fue un mártir de Roma, que fue sepultado en la vía Apia y que San Ambrosio lo consideraba nacido en Milán. Sobre su tumba se levantó una basílica, que llegó a ser una de las siete iglesias principales de Roma.',
           'Unas actas escritas más tarde cuentan que era oficial de la guardia del emperador, que ayudaba en secreto a los cristianos, que lo asaetearon, que una viuda llamada Irene lo curó y que después le quitaron la vida a golpes. Por eso se lo pinta atravesado por flechas, y desde hace siglos se lo invoca contra la peste.'],
  'facts': ['Según Eusebio, una paloma se posó sobre Fabián el día de su elección.', 'La tumba de Fabián en las catacumbas de San Calixto dice en griego: «Fabián, obispo, mártir».', 'La imagen de Sebastián joven y atravesado por flechas viene sobre todo del Renacimiento; el mosaico más antiguo lo muestra como un hombre con barba.'],
  'book': {'title': 'Catecismo de la Iglesia Católica, el martirio', 'author': 'Iglesia Católica, 1992', 'quote': 'El martirio es el supremo testimonio de la verdad de la fe; designa un testimonio que llega hasta la muerte.', 'cite': 'Catecismo, 2473', 'note': 'Unos pocos números del Catecismo sobre qué significa ser testigo de Cristo, para leer en el día de dos mártires.'},
  'sources': [FAB, SEB, EV],
  'nameNote': '«Fabián» viene del latín Fabianus, de la familia romana de los Fabios. «Sebastián» viene del griego sebastós, «venerable, digno de respeto».'},
 'en': {'name': 'Saint Fabian and Saint Sebastian', 'title': 'Pope and martyr; martyr', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Second Week in Ordinary Time · Heb 7:1-3, 15-17; Ps 110; Mk 3:1-6 · Saint Fabian, pope and martyr, and Saint Sebastian, martyr, are remembered',
  'virtue': 'The courage to bear witness',
  'gesture': 'Today visit, call or write to someone who is sick, or pray an Our Father for the doctors and nurses of your city.',
  'life': ['Fabian was a layman of Rome. In 236, when the clergy and people gathered to elect the new bishop of the city, the historian Eusebius says a dove settled on him, and everyone chose him unanimously.',
           'He led the Church of Rome for fourteen years. He divided the city into seven districts, each under a deacon, to care for the poor, and had the acts of the martyrs collected. When the persecution of Emperor Decius began, he went home to God as a martyr on January 20, 250. His tomb, in the crypt of the popes in the catacombs of Saint Callistus, reads in Greek: “Fabian, bishop, martyr.”',
           'Of Sebastian it is certain that he was a martyr of Rome, that he was buried on the Appian Way, and that Saint Ambrose considered him a native of Milan. A basilica rose over his tomb and became one of the seven principal churches of Rome.',
           'Acts written later tell that he was an officer of the emperor’s guard who secretly helped Christians, that he was shot with arrows, healed by a widow named Irene and then beaten to death. That is why he is painted pierced by arrows, and for centuries he has been invoked against plague.'],
  'facts': ['According to Eusebius, a dove settled on Fabian on the day of his election.', 'Fabian’s tomb in the catacombs of Saint Callistus reads in Greek: “Fabian, bishop, martyr.”', 'The image of a young Sebastian pierced by arrows comes mostly from the Renaissance; the oldest mosaic shows a bearded man.'],
  'book': {'title': 'Catechism of the Catholic Church, on martyrdom', 'author': 'Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'A few numbers of the Catechism on what it means to be a witness of Christ, to read on the day of two martyrs.'},
  'sources': [FAB, SEB],
  'nameNote': '“Fabian” comes from the Latin Fabianus, from the Roman family of the Fabii. “Sebastian” comes from the Greek sebastos, “venerable, worthy of respect.”'},
 'short': {
  'it': ('San Fabiano e San Sebastiano', 'Papa e martire; martire', 'Oggi visita, chiama o scrivi a un malato.', 'Santi Fabiano e Sebastiano, dateci un cuore coraggioso. Amen.', 'Fabiano, papa, morì martire nel 250; Sebastiano, martire di Roma, è invocato contro la peste.', 'Il coraggio della testimonianza'),
  'pt': ('São Fabião e São Sebastião', 'Papa e mártir; mártir', 'Hoje visita, liga ou escreve a um doente.', 'São Fabião e São Sebastião, dai-nos um coração corajoso. Amém.', 'Fabião, papa, morreu mártir em 250; Sebastião, mártir de Roma, é invocado contra a peste.', 'A coragem do testemunho'),
  'fr': ('Saint Fabien et saint Sébastien', 'Pape et martyr ; martyr', 'Aujourd’hui, visite, appelle ou écris à un malade.', 'Saints Fabien et Sébastien, donnez-nous un cœur courageux. Amen.', 'Fabien, pape, mourut martyr en 250 ; Sébastien, martyr de Rome, est invoqué contre la peste.', 'Le courage du témoignage'),
  'de': ('Heiliger Fabian und heiliger Sebastian', 'Papst und Märtyrer; Märtyrer', 'Besuche heute einen Kranken, rufe ihn an oder schreibe ihm.', 'Heilige Fabian und Sebastian, schenkt uns ein mutiges Herz. Amen.', 'Fabian, Papst, starb 250 als Märtyrer; Sebastian, Märtyrer in Rom, wird gegen die Pest angerufen.', 'Mut zum Zeugnis'),
  'la': ('Sanctus Fabianus et Sanctus Sebastianus', 'Papa et martyr; martyr', 'Hodie aegrotum visita aut ei scribe.', 'Sancti Fabiane et Sebastiane, date nobis cor fortem. Amen.', 'Fabianus papa anno 250 martyrium passus est; Sebastianus Romae martyr.', 'Fortitudo testimonii')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', '2473-2474'),
 'names': {'la': 'Fabianus et Sebastianus', 'es': 'Fabián y Sebastián', 'it': 'Fabiano e Sebastiano', 'pt': 'Fabião e Sebastião', 'fr': 'Fabien et Sébastien', 'en': 'Fabian and Sebastian', 'de': 'Fabian und Sebastian', 'pl': 'Fabian i Sebastian', 'tl': 'Fabian at Sebastian', 'sw': 'Fabiano na Sebastiani'},
 'feast': k('20 de enero', 'January 20', '20 gennaio', '20 de janeiro', '20 janvier', '20. Januar', 'Die XX Ianuarii'),
 'places': [
  {'lat': 41.8580, 'lon': 12.5150, 'year': '250', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Catacumbas de San Calixto, Roma', 'Fabián es sepultado en la cripta de los papas.'), ('en', 'Catacombs of Saint Callistus, Rome', 'Fabian is buried in the crypt of the popes.'), ('it', 'Catacombe di San Callisto, Roma', 'Sepolto nella cripta dei papi.'), ('pt', 'Catacumbas de São Calisto, Roma', 'Sepultado na cripta dos papas.'), ('fr', 'Catacombes de Saint-Calixte, Rome', 'Enseveli dans la crypte des papes.'), ('de', 'Calixtus-Katakomben, Rom', 'In der Papstgruft begraben.'), ('la', 'Coemeterium Callisti, Roma', 'In crypta paparum sepultus.')]}},
  {'lat': 41.8556, 'lon': 12.5160, 'year': '367', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'San Sebastián extramuros, vía Apia, Roma', 'Basílica sobre la tumba de Sebastián.'), ('en', 'Saint Sebastian Outside the Walls, Appian Way, Rome', 'Basilica over Sebastian’s tomb.'), ('it', 'San Sebastiano fuori le mura, Roma', 'Basilica sulla tomba di Sebastiano.'), ('pt', 'São Sebastião extramuros, Roma', 'Basílica sobre o túmulo.'), ('fr', 'Saint-Sébastien-hors-les-Murs, Rome', 'Basilique sur sa tombe.'), ('de', 'San Sebastiano fuori le mura, Rom', 'Basilika über seinem Grab.'), ('la', 'Basilica S. Sebastiani, via Appia', 'Basilica super sepulcrum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Fabián y San Sebastián', 'lead': 'Dos motetes del siglo quince a San Sebastián, compuestos cuando Europa lo invocaba contra la peste, y el antiguo himno de los mártires.'},
                'en': {'title': 'Music for Saint Fabian and Saint Sebastian', 'lead': 'Two fifteenth-century motets to Saint Sebastian, written when Europe called on him against plague, and the ancient hymn of the martyrs.'}},
 'hymns': [
  {'title': 'O beate Sebastiane · Johannes Martini', 'lang': 'la', 'sub': k('Motete del siglo quince', 'Fifteenth-century motet', 'Mottetto del Quattrocento', 'Moteto do século XV', 'Motet du XVe siècle', 'Motette des 15. Jahrhunderts', 'Motettum saeculi XV'),
   'note': k('«Oh bienaventurado Sebastián»: una súplica para que el santo libre al pueblo de la peste.', '“O blessed Sebastian”: a plea that the saint free the people from plague.', '', '', '', '', ''),
   'latin': ['O beate Sebastiane,\nmagna est fides tua.'],
   'tr': k(['Oh bienaventurado Sebastián,\ngrande es tu fe.'], ['O blessed Sebastian,\ngreat is your faith.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Johannes Martini', 'polyphony', 'https://www.youtube.com/watch?v=1Ct6fFoT7tk')]},
  {'title': 'O beate Sebastiane · Gaspar van Weerbeke', 'lang': 'la', 'sub': k('Otro motete de la misma época', 'Another motet of the same time', 'Altro mottetto', 'Outro moteto', 'Autre motet', 'Weitere Motette', 'Aliud motettum'),
   'note': k('El mismo texto, puesto en música por un compositor flamenco que trabajó en Milán y en Roma.', 'The same text, set by a Flemish composer who worked in Milan and Rome.', '', '', '', '', ''),
   'listen': [listen('Companyia Musical', 'polyphony', 'https://www.youtube.com/watch?v=lIHZgtxqceE')]},
  {'title': 'Deus tuorum militum', 'lang': 'la', 'sub': k('Himno gregoriano del común de un mártir', 'Gregorian hymn for one martyr', 'Inno gregoriano per un martire', 'Hino gregoriano de um mártir', 'Hymne grégorienne d’un martyr', 'Gregorianischer Märtyrerhymnus', 'Hymnus de uno martyre'),
   'note': k('«Oh Dios, suerte, corona y premio de tus soldados»: el himno que la Iglesia canta en las fiestas de los mártires.', '“O God, portion, crown and reward of your soldiers”: the hymn the Church sings on martyrs’ feasts.', '', '', '', '', ''),
   'listen': [listen('Quodlibet', 'chant', 'https://www.youtube.com/watch?v=YaKOJmpIGaw')]}],
 'playlistLabel': k('San Sebastián: escucha las tres piezas seguidas', 'Saint Sebastian: play all three pieces', 'San Sebastiano: ascolta tutti i brani', 'São Sebastião: ouve todas as peças', 'Saint Sébastien : écoute les trois pièces', 'Heiliger Sebastian: alle Stücke anhören', 'S. Sebastianus: omnia audi'),
 'bookDeep': {'links': [CIC | {'lang': 'es'}, FAB | {'lang': 'en'}, SEB | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica, el martirio', 'paras': [
   'El Catecismo de la Iglesia Católica fue publicado por San Juan Pablo II en 1992. Reúne en un solo libro lo que la Iglesia cree, celebra, vive y reza.',
   'Hoy proponemos unos pocos números de la tercera parte, en el capítulo sobre el octavo mandamiento: no darás falso testimonio. Allí el Catecismo habla de la verdad y de dar testimonio de ella.',
   'El número 2471 recuerda a Jesús ante Pilato, que dice que vino al mundo para dar testimonio de la verdad. El cristiano no debe avergonzarse de dar testimonio del Señor.',
   'El número 2473 define el martirio: es el supremo testimonio de la verdad de la fe, un testimonio que llega hasta la muerte. El mártir da testimonio de Cristo, muerto y resucitado, al que está unido por la caridad.',
   'El número 2474 cuenta que la Iglesia ha recogido con mucho cuidado los recuerdos de quienes llegaron hasta el final para dar testimonio de su fe. Son las actas de los mártires, las mismas que el papa Fabián mandó reunir en Roma.',
   'El Catecismo cita allí palabras de San Ignacio de Antioquía y de San Policarpo, mártires de los primeros siglos. Leerlas ayuda a entender a Fabián y a Sebastián.',
   'Se lee gratis en la página del Vaticano. Para un cuarto de hora, lee los números 2471 a 2474.']},
  'en': {'title': 'Catechism of the Catholic Church, on martyrdom', 'paras': [
   'The Catechism of the Catholic Church was published by Saint John Paul II in 1992. It gathers in one book what the Church believes, celebrates, lives and prays.',
   'Today we suggest a few numbers from the third part, in the chapter on the eighth commandment: you shall not bear false witness. There the Catechism speaks of truth and of bearing witness to it.',
   'Number 2471 recalls Jesus before Pilate, saying he came into the world to bear witness to the truth. Christians must not be ashamed of testifying to the Lord.',
   'Number 2473 defines martyrdom: it is the supreme witness given to the truth of the faith, a witness even unto death. The martyr bears witness to Christ, who died and rose, to whom he is united by charity.',
   'Number 2474 says the Church has carefully gathered the records of those who persevered to the end in witness to their faith. These are the acts of the martyrs, the same ones Pope Fabian had collected in Rome.',
   'There the Catechism quotes words of Saint Ignatius of Antioch and Saint Polycarp, martyrs of the first centuries. Reading them helps us understand Fabian and Sebastian.',
   'It is free to read on the Vatican website. For a quarter of an hour, read numbers 2471 to 2474.']}}}

if __name__ == '__main__':
    build(D)
