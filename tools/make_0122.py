import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

CE = {'label': 'Catholic Encyclopedia · St. Vincent of Saragossa (New Advent)', 'url': 'https://www.newadvent.org/cathen/15434b.htm'}
AUG = {'label': 'San Agustín · Sermón 276 sobre San Vicente, Oficio de lectura del 22 de enero (Crossroads Initiative, en inglés)', 'url': 'https://www.crossroadsinitiative.com/media/articles/st-vincent-deacon-and-martyr'}
AUGEN = {'label': 'Augustine · Sermon 276 on Saint Vincent, Office of Readings for January 22 (Crossroads Initiative)', 'url': 'https://www.crossroadsinitiative.com/media/articles/st-vincent-deacon-and-martyr'}
CIC = {'label': 'Catecismo de la Iglesia Católica, nn. 1569-1571: los diáconos (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p2s2c3a6_sp.html'}

AM = ('San Vicente, / diácono de Zaragoza, / tu obispo Valerio hablaba con dificultad, / y tú predicabas por él. / Fuiste su voz / y su ayuda. // '
      'Cuando llegó la persecución, / los llevaron presos a Valencia. / Te torturaron sin piedad, / pero no dejaste de alabar a Cristo. // '
      'San Agustín decía / que tu cuerpo sufría / y el Espíritu hablaba por ti. / Y tu nombre, Vicente, / quiere decir el que vence. // '
      'Hoy te pedimos por los diáconos, / por los sacerdotes y los obispos, / y por todos los que sirven en la Iglesia / sin buscar aplausos. // '
      'Y para nosotros, / pedimos ser la voz de los que no pueden hablar, / y la mano que ayuda / sin hacer ruido. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'En el Evangelio de hoy, / Jesús sube al monte, / llama a los que quiere, / y elige a doce / para que estén con él. // '
      'Esta noche recuerda que también a ti / te llamó por tu nombre. / Dale gracias por tu bautismo, / y por la gente que te enseñó la fe. // '
      'Si hoy te tocó sufrir, / ofrécelo junto a la cruz de Jesús. // '
      'San Vicente, / ruega por nosotros / y por los que sirven en la Iglesia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Vincent, deacon of Saragossa, your bishop Valerius found it hard to speak, and you preached for him. You were his voice and his help. When the persecution came, they were taken prisoner to Valencia. They tortured you without mercy, but you did not stop praising Christ. '
         'Saint Augustine said that your body suffered and the Spirit spoke through you. Today we pray for deacons, priests and bishops, and for all who serve in the Church without seeking applause. '
         'And for ourselves, we ask to be the voice of those who cannot speak, and the hand that helps without making noise. Amen.')

D = {'date': '2027-01-22', 'slug': 'san-vicente-diacono', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Vicente', 'title': 'Diácono y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la II semana del tiempo ordinario · Heb 8,6-13; Sal 85; Mc 3,13-19 · se recuerda a San Vicente, diácono y mártir',
  'virtue': 'El servicio humilde',
  'gesture': 'Hoy haz un servicio en silencio, sin que nadie lo sepa: lava algo, arregla algo, ayuda a alguien.',
  'life': ['Vicente era diácono de Valerio, obispo de Zaragoza, en Hispania. Como el obispo tenía dificultad para hablar, le encargó a Vicente la predicación en la diócesis.',
           'En el año 304, durante la persecución del emperador Diocleciano, el gobernador Daciano hizo llevar presos al obispo y a su diácono hasta Valencia. Allí Vicente fue encarcelado y sometido a tormentos terribles: el potro, la parrilla, los azotes.',
           'Según los relatos antiguos, partió hacia Dios cuando lo pusieron por fin en una cama blanda, pensando que así cedería. Cuentan también que unos cuervos protegieron su cuerpo y que una viuda piadosa le dio sepultura.',
           'Su fama llegó pronto a toda la Iglesia. El poeta Prudencio le dedicó un largo himno, y San Agustín predicó varios sermones en su fiesta. Es patrono de Valencia, de Zaragoza y de Portugal, y se lo nombra en las letanías de los santos.'],
  'facts': ['Predicaba en nombre de su obispo, Valerio, que tenía dificultad para hablar.', 'San Agustín predicó varios sermones en su fiesta; uno se lee hoy en la Liturgia de las Horas.', 'Es patrono de Valencia, de Zaragoza y de Portugal.'],
  'book': {'title': 'Catecismo de la Iglesia Católica, los diáconos', 'author': 'Iglesia Católica, 1992', 'quote': 'Los diáconos participan de una manera especial en la misión y la gracia de Cristo.', 'cite': 'Catecismo, 1570', 'note': 'Tres números del Catecismo sobre el servicio de los diáconos, para entender a Vicente.'},
  'sources': [CE, AUG],
  'nameNote': '«Vicente» viene del latín vincens, «el que vence».'},
 'en': {'name': 'Saint Vincent', 'title': 'Deacon and martyr', 'prayer': PR_EN,
  'liturgy': 'Friday of the Second Week in Ordinary Time · Heb 8:6-13; Ps 85; Mk 3:13-19 · Saint Vincent, deacon and martyr, is remembered',
  'virtue': 'Humble service',
  'gesture': 'Today do a service in silence, without anyone knowing: wash something, fix something, help someone.',
  'life': ['Vincent was deacon to Valerius, bishop of Saragossa in Roman Spain. Because the bishop had difficulty speaking, he entrusted the preaching of the diocese to Vincent.',
           'In 304, during the persecution of Emperor Diocletian, the governor Dacian had the bishop and his deacon taken prisoner to Valencia. There Vincent was imprisoned and subjected to terrible tortures: the rack, the gridiron, scourging.',
           'According to the ancient accounts, he went home to God when they finally laid him on a soft bed, thinking he would give way. They also tell that ravens protected his body and that a pious widow buried him.',
           'His fame soon spread through the whole Church. The poet Prudentius dedicated a long hymn to him, and Saint Augustine preached several sermons on his feast. He is patron of Valencia, Saragossa and Portugal, and is named in the Litany of the Saints.'],
  'facts': ['He preached in the name of his bishop, Valerius, who had difficulty speaking.', 'Saint Augustine preached several sermons on his feast; one is read today in the Liturgy of the Hours.', 'He is patron of Valencia, Saragossa and Portugal.'],
  'book': {'title': 'Catechism of the Catholic Church, on deacons', 'author': 'Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'Three numbers of the Catechism on the service of deacons, to understand Vincent.'},
  'sources': [CE, AUGEN],
  'nameNote': '“Vincent” comes from the Latin vincens, “the one who conquers.”'},
 'short': {
  'it': ('San Vincenzo', 'Diacono e martire', 'Oggi fai un servizio in silenzio, senza che nessuno lo sappia.', 'San Vincenzo, insegnaci a servire con umiltà. Amen.', 'Diacono di Saragozza, predicava per il suo vescovo; martire a Valencia nel 304.', 'Il servizio umile'),
  'pt': ('São Vicente', 'Diácono e mártir', 'Hoje faz um serviço em silêncio, sem que ninguém saiba.', 'São Vicente, ensina-nos a servir com humildade. Amém.', 'Diácono de Saragoça, pregava pelo seu bispo; mártir em Valência em 304; padroeiro de Portugal.', 'O serviço humilde'),
  'fr': ('Saint Vincent', 'Diacre et martyr', 'Aujourd’hui, rends un service en silence, sans que personne le sache.', 'Saint Vincent, apprends-nous à servir avec humilité. Amen.', 'Diacre de Saragosse, il prêchait pour son évêque ; martyr à Valence en 304.', 'Le service humble'),
  'de': ('Heiliger Vinzenz', 'Diakon und Märtyrer', 'Tu heute einen Dienst im Stillen, ohne dass es jemand weiß.', 'Heiliger Vinzenz, lehre uns, demütig zu dienen. Amen.', 'Diakon von Saragossa, predigte für seinen Bischof; Märtyrer in Valencia im Jahr 304.', 'Demütiger Dienst'),
  'la': ('Sanctus Vincentius', 'Diaconus et martyr', 'Hodie in silentio aliquid servitii praesta.', 'Sancte Vincenti, doce nos humiliter servire. Amen.', 'Diaconus Caesaraugustanus, Valentiae martyrium passus anno 304.', 'Humile servitium')},
 'bookShort': ('Catechismus Catholicae Ecclesiae', '1569-1571'),
 'names': {'la': 'Vincentius', 'es': 'Vicente', 'it': 'Vincenzo', 'pt': 'Vicente', 'fr': 'Vincent', 'en': 'Vincent', 'de': 'Vinzenz', 'pl': 'Wincenty', 'tl': 'Vicente', 'sw': 'Vinsenti'},
 'feast': k('22 de enero', 'January 22', '22 gennaio', '22 de janeiro', '22 janvier', '22. Januar', 'Die XXII Ianuarii'),
 'places': [
  {'lat': 41.6561, 'lon': -0.8773, 'year': 'c. 300', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Zaragoza', 'Diácono del obispo Valerio; predica por él.'), ('en', 'Saragossa', 'Deacon of Bishop Valerius; preaches for him.'), ('it', 'Saragozza', 'Diacono del vescovo Valerio.'), ('pt', 'Saragoça', 'Diácono do bispo Valério.'), ('fr', 'Saragosse', 'Diacre de l’évêque Valère.'), ('de', 'Saragossa', 'Diakon des Bischofs Valerius.'), ('la', 'Caesaraugusta', 'Diaconus Valerii episcopi.')]}},
  {'lat': 39.4699, 'lon': -0.3763, 'year': '304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Valencia', 'Prisión, tormentos y martirio.'), ('en', 'Valencia', 'Prison, torture and martyrdom.'), ('it', 'Valencia', 'Prigione e martirio.'), ('pt', 'Valência', 'Prisão e martírio.'), ('fr', 'Valence', 'Prison et martyre.'), ('de', 'Valencia', 'Kerker und Martyrium.'), ('la', 'Valentia', 'Carcer et martyrium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Vicente', 'lead': 'Un himno de Prudencio, el poeta hispano que cantó a Vicente, el himno de los mártires en la versión de Vivaldi y un motete de Tomás Luis de Victoria, maestro de Ávila.'},
                'en': {'title': 'Music for Saint Vincent', 'lead': 'A hymn by Prudentius, the Hispanic poet who sang of Vincent, the hymn of martyrs in Vivaldi’s setting, and a motet by Tomás Luis de Victoria of Ávila.'}},
 'hymns': [
  {'title': 'Corde natus ex parentis · Prudencio', 'lang': 'la', 'sub': k('Himno de Aurelio Prudencio, siglo cuarto', 'Hymn by Aurelius Prudentius, fourth century', 'Inno di Prudenzio', 'Hino de Prudêncio', 'Hymne de Prudence', 'Hymnus des Prudentius', 'Hymnus Prudentii'),
   'note': k('Prudencio, nacido en Hispania, escribió este himno a Cristo y también un largo poema a San Vicente.', 'Prudentius, born in Hispania, wrote this hymn to Christ and also a long poem to Saint Vincent.', '', '', '', '', ''),
   'latin': ['Corde natus ex parentis\nante mundi exordium,\nA et O cognominatus.'],
   'tr': k(['Nacido del corazón del Padre\nantes del comienzo del mundo,\nllamado Alfa y Omega.'], ['Born of the Father’s heart\nbefore the world began,\ncalled Alpha and Omega.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Giovanni Vianini', 'chant', 'https://www.youtube.com/watch?v=qirjBJwcjSc')]},
  {'title': 'Deus tuorum militum, RV 612 · Vivaldi', 'lang': 'la', 'sub': k('El himno de los mártires en música barroca', 'The hymn of martyrs in Baroque music', 'Inno dei martiri, Vivaldi', 'Hino dos mártires, Vivaldi', 'Hymne des martyrs, Vivaldi', 'Märtyrerhymnus, Vivaldi', 'Hymnus martyrum, Vivaldi'),
   'note': k('«Oh Dios, suerte, corona y premio de tus soldados», con la voz de Delphine Galou.', '“O God, portion, crown and reward of your soldiers,” sung by Delphine Galou.', '', '', '', '', ''),
   'listen': [listen('Delphine Galou', 'voice', 'https://www.youtube.com/watch?v=LhIpGfw241c')]},
  {'title': 'O quam gloriosum est regnum · Victoria', 'lang': 'la', 'sub': k('Motete de Tomás Luis de Victoria', 'Motet by Tomás Luis de Victoria', 'Mottetto di Victoria', 'Moteto de Victoria', 'Motet de Victoria', 'Motette von Victoria', 'Motettum Victoriae'),
   'note': k('«¡Qué glorioso es el reino en que todos los santos se alegran con Cristo!»: un maestro de Ávila canta a los que siguieron al Cordero.', '“How glorious is the kingdom in which all the saints rejoice with Christ!”: a master from Ávila sings of those who followed the Lamb.', '', '', '', '', ''),
   'latin': ['O quam gloriosum est regnum,\nin quo cum Christo gaudent omnes sancti.'],
   'tr': k(['¡Qué glorioso es el reino\nen que todos los santos se alegran con Cristo!'], ['How glorious is the kingdom\nin which all the saints rejoice with Christ!'], [''], [''], [''], [''], ['']),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=c8YctlsYBXg')]}],
 'playlistLabel': k('San Vicente: escucha las tres piezas seguidas', 'Saint Vincent: play all three pieces', 'San Vincenzo: ascolta tutti i brani', 'São Vicente: ouve todas as peças', 'Saint Vincent : écoute les trois pièces', 'Heiliger Vinzenz: alle Stücke anhören', 'S. Vincentius: omnia audi'),
 'bookDeep': {'links': [CIC | {'lang': 'es'}, AUGEN | {'lang': 'en'}, CE | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica, los diáconos', 'paras': [
   'El Catecismo de la Iglesia Católica, publicado por San Juan Pablo II en 1992, dedica un artículo al sacramento del Orden, en la segunda parte, la de los sacramentos.',
   'Allí explica que el Orden tiene tres grados: el episcopado, el presbiterado y el diaconado. Hoy proponemos leer los números sobre el tercero, el de los diáconos, que fue el de Vicente.',
   'El número 1569 dice que en el grado inferior de la jerarquía están los diáconos, que reciben la imposición de las manos no para el sacerdocio, sino para el servicio. Solo el obispo impone las manos al diácono, para unirlo de modo especial a su servicio.',
   'El número 1570 dice que los diáconos participan de una manera especial en la misión y la gracia de Cristo. El sacramento los marca con un sello que los configura con Cristo, que se hizo servidor de todos.',
   'Allí se enumeran sus tareas: asistir al obispo y a los sacerdotes en la misa, distribuir la comunión, asistir al matrimonio y bendecirlo, proclamar el Evangelio y predicar, presidir los funerales y dedicarse a los servicios de la caridad. Vicente hacía justo eso en Zaragoza.',
   'El número 1571 recuerda que el Concilio Vaticano II restableció el diaconado permanente, que pueden recibir también hombres casados. Hoy hay diáconos permanentes en muchas diócesis del mundo.',
   'Se lee gratis en la página del Vaticano. Para un cuarto de hora, lee los números 1569 a 1571. Si quieres más, el sermón de San Agustín sobre Vicente está en inglés en el enlace.']},
  'en': {'title': 'Catechism of the Catholic Church, on deacons', 'paras': [
   'The Catechism of the Catholic Church, published by Saint John Paul II in 1992, devotes an article to the sacrament of Holy Orders, in its second part, on the sacraments.',
   'There it explains that Holy Orders has three degrees: the episcopate, the presbyterate and the diaconate. Today we suggest reading the numbers on the third, that of deacons, which was Vincent’s.',
   'Number 1569 says that at the lower level of the hierarchy are deacons, who receive the laying on of hands not for priesthood but for ministry. Only the bishop lays hands on the deacon, binding him in a special way to his service.',
   'Number 1570 says that deacons share in Christ’s mission and grace in a special way. The sacrament marks them with a seal that configures them to Christ, who made himself the servant of all.',
   'It lists their tasks: assisting the bishop and priests at Mass, distributing Holy Communion, assisting at and blessing marriages, proclaiming the Gospel and preaching, presiding at funerals and dedicating themselves to works of charity. Vincent did exactly that in Saragossa.',
   'Number 1571 recalls that the Second Vatican Council restored the permanent diaconate, which married men may also receive. Today there are such deacons in many parishes.',
   'It is free to read on the Vatican website. For a quarter of an hour, read numbers 1569 to 1571. For more, Saint Augustine’s sermon on Vincent is at the link.']}}}

if __name__ == '__main__':
    build(D)
