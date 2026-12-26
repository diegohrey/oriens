import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 10 de marzo de 2027: miércoles de la IV semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-10'}
VN = {'label': 'Vatican News · Santos del 10 de marzo: San Juan Ogilvie', 'url': 'https://www.vaticannews.va/es/santos/03/10.html'}
NCE = {'label': 'New Catholic Encyclopedia · Ogilvie, John, St. (encyclopedia.com, en inglés)', 'url': 'https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ogilvie-john-st'}
NCEEN = {'label': 'New Catholic Encyclopedia · Ogilvie, John, St. (encyclopedia.com)', 'url': NCE['url']}
DH = {'label': 'Concilio Vaticano II · Dignitatis humanae, declaración sobre la libertad religiosa, 7 de diciembre de 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651207_dignitatis-humanae_sp.html'}
DHEN = {'label': 'Second Vatican Council · Dignitatis humanae, declaration on religious freedom, December 7, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decl_19651207_dignitatis-humanae_en.html'}

AM = ('San Juan Ogilvie, / creciste en Escocia, / y de joven, estudiando lejos de tu tierra, / abrazaste la fe católica. // '
      'Te hiciste jesuita, / te ordenaron sacerdote en París, / y volviste a tu patria / cuando allí la misa estaba prohibida. / Celebrabas a escondidas en Edimburgo y en Glasgow, / hasta que alguien te traicionó. // '
      'Sufriste mucho en la cárcel, / y no renegaste de tu fe. / En Glasgow entregaste la vida por Cristo / el diez de marzo de mil seiscientos quince. // '
      'Hoy Dios nos dice por Isaías: / aunque una madre se olvide de su hijo, / yo no te olvidaré. // '
      'Señor, / danos el valor de San Juan Ogilvie, / y que nunca nos avergoncemos de ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / el Señor es clemente y compasivo, / lento a la cólera y rico en piedad. / El Señor está cerca de los que lo invocan. // '
      'Esta noche, / antes de dormir, / reza por los cristianos / que hoy no pueden vivir su fe en libertad, / y da gracias a Dios / porque tú puedes ir a misa / sin miedo. // '
      'San Juan Ogilvie, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint John Ogilvie, you grew up in Scotland, and as a young man, studying far from home, you embraced the Catholic faith. You became a Jesuit, were ordained a priest in Paris, and went back to your homeland when the Mass was forbidden there. You celebrated in secret in Edinburgh and Glasgow, until someone betrayed you. '
         'You suffered greatly in prison, and did not deny your faith. In Glasgow you gave your life for Christ on March 10, 1615. Today God tells us through Isaiah: even if a mother forgets her child, I will not forget you. Lord, give us the courage of Saint John Ogilvie, and may we never be ashamed of you. Amen.')

D = {'date': '2027-03-10', 'slug': 'san-juan-ogilvie', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Juan Ogilvie', 'title': 'Sacerdote jesuita y mártir de Escocia', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la IV semana de Cuaresma · Martirologio: San Juan Ogilvie, presbítero y mártir · Is 49,8-15; Sal 145; Jn 5,17-30',
  'virtue': 'El valor de la fe',
  'gesture': 'Hoy reza por los cristianos que no pueden vivir su fe en libertad.',
  'life': ['John Ogilvie nació en Escocia hacia 1579, probablemente en el condado de Banff. Creció en la fe calvinista de su familia, y muy joven lo enviaron a estudiar al continente europeo.',
           'En el colegio escocés de Lovaina se hizo católico. Estudió después en Ratisbona y en Olomouc, entró en el noviciado de los jesuitas en Brno en 1599 e hizo sus votos en Graz el 26 de diciembre de 1601. En 1610 fue a París, donde lo ordenaron sacerdote.',
           'En 1613 volvió a Escocia, donde en esos años la misa católica estaba prohibida. Trabajó a escondidas en Edimburgo, en Renfrewshire y en Glasgow, hasta que en octubre de 1614 alguien lo traicionó en Glasgow. En la cárcel sufrió duras torturas, y escribió un relato de su prisión que logró salir a escondidas.',
           'Lo condenaron por defender la autoridad espiritual del Papa, y entregó la vida en la Cruz de Glasgow el 10 de marzo de 1615. Pío XI lo beatificó en 1929, y San Pablo VI lo canonizó el 17 de octubre de 1976.'],
  'facts': ['Se hizo católico mientras estudiaba en Lovaina.', 'Fue ordenado sacerdote en París en 1610.', 'Escribió en la cárcel un relato de su prisión.'],
  'book': {'title': 'Dignitatis humanae', 'author': 'Concilio Vaticano II, 1965', 'quote': 'Esta libertad consiste en que todos los hombres han de estar inmunes de coacción.', 'cite': 'Dignitatis humanae, 2', 'note': 'La declaración del Concilio sobre la libertad religiosa, un derecho que San Juan Ogilvie no pudo tener.'},
  'sources': [EV, VN, NCE, DH],
  'nameNote': '«Juan» viene del hebreo y significa «Dios es misericordioso». En Escocia lo llaman St John Ogilvie.'},
 'en': {'name': 'Saint John Ogilvie', 'title': 'Jesuit priest and martyr of Scotland', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Fourth Week of Lent · Roman Martyrology: Saint John Ogilvie, priest and martyr · Is 49:8-15; Ps 145; Jn 5:17-30',
  'virtue': 'The courage of faith',
  'gesture': 'Today pray for Christians who cannot live their faith freely.',
  'life': ['John Ogilvie was born in Scotland around 1579, probably in Banffshire. He grew up in his family’s Calvinist faith, and very young he was sent to study on the European continent.',
           'At the Scots College in Louvain he became a Catholic. He then studied in Regensburg and Olomouc, entered the Jesuit novitiate in Brno in 1599 and took his vows in Graz on December 26, 1601. In 1610 he went to Paris, where he was ordained a priest.',
           'In 1613 he returned to Scotland, where in those years the Catholic Mass was forbidden. He worked in secret in Edinburgh, Renfrewshire and Glasgow, until in October 1614 someone betrayed him in Glasgow. In prison he suffered harsh torture, and wrote an account of his imprisonment that was smuggled out.',
           'He was condemned for defending the spiritual authority of the Pope, and gave his life at Glasgow Cross on March 10, 1615. Pius XI beatified him in 1929, and Saint Paul VI canonized him on October 17, 1976.'],
  'facts': ['He became a Catholic while studying in Louvain.', 'He was ordained a priest in Paris in 1610.', 'In prison he wrote an account of his imprisonment.'],
  'book': {'title': 'Dignitatis humanae', 'author': 'Second Vatican Council, 1965', 'quote': '', 'cite': '', 'note': 'The Council’s declaration on religious freedom, a right Saint John Ogilvie could not enjoy.'},
  'sources': [NCEEN, DHEN],
  'nameNote': '“John” comes from Hebrew and means “God is merciful.”'},
 'short': {
  'it': ('San Giovanni Ogilvie', 'Sacerdote gesuita e martire di Scozia', 'Oggi prega per i cristiani che non sono liberi.', 'San Giovanni Ogilvie, prega per noi. Amen.', 'Diede la vita per la fede a Glasgow.', 'Il coraggio della fede'),
  'pt': ('São João Ogilvie', 'Sacerdote jesuíta e mártir da Escócia', 'Hoje reza pelos cristãos que não são livres.', 'São João Ogilvie, rogai por nós. Amém.', 'Deu a vida pela fé em Glasgow.', 'A coragem da fé'),
  'fr': ('Saint Jean Ogilvie', 'Prêtre jésuite et martyr d’Écosse', 'Aujourd’hui, prie pour les chrétiens privés de liberté.', 'Saint Jean Ogilvie, prie pour nous. Amen.', 'Il donna sa vie pour la foi à Glasgow.', 'Le courage de la foi'),
  'de': ('Heiliger John Ogilvie', 'Jesuitenpriester und Märtyrer Schottlands', 'Bete heute für Christen, die nicht frei glauben können.', 'Heiliger John Ogilvie, bitte für uns. Amen.', 'Er gab in Glasgow sein Leben für den Glauben.', 'Der Mut des Glaubens'),
  'la': ('Sanctus Ioannes Ogilvie', 'Sacerdos Societatis Iesu, martyr Scotiae', 'Hodie pro Christianis non liberis ora.', 'Sancte Ioannes, ora pro nobis. Amen.', 'Glascuae vitam pro fide dedit.', 'Fortitudo fidei')},
 'bookShort': ('Dignitatis humanae', 'Concilium Vaticanum II'),
 'names': {'la': 'Ioannes', 'es': 'Juan', 'it': 'Giovanni', 'pt': 'João', 'fr': 'Jean', 'en': 'John', 'de': 'Johannes', 'pl': 'Jan', 'tl': 'Juan', 'sw': 'Yohane'},
 'feast': k('10 de marzo', 'March 10', '10 marzo', '10 de março', '10 mars', '10. März', 'VI Idus Martias'),
 'places': [
  {'lat': 50.8798, 'lon': 4.7005, 'year': '1596', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lovaina', 'Allí se hizo católico.'), ('en', 'Louvain', 'He became a Catholic here.'), ('it', 'Lovanio', 'Conversione.'), ('pt', 'Lovaina', 'Conversão.'), ('fr', 'Louvain', 'Conversion.'), ('de', 'Löwen', 'Bekehrung.'), ('la', 'Lovanium', 'Conversio.')]}},
  {'lat': 55.8581, 'lon': -4.2443, 'year': '1615', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Glasgow Cross', 'Allí entregó la vida por Cristo.'), ('en', 'Glasgow Cross', 'He gave his life for Christ here.'), ('it', 'Glasgow Cross', 'Martirio.'), ('pt', 'Glasgow Cross', 'Martírio.'), ('fr', 'Glasgow Cross', 'Martyre.'), ('de', 'Glasgow Cross', 'Martyrium.'), ('la', 'Glascua', 'Martyrium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan Ogilvie', 'lead': 'El «O bone Jesu» del escocés Robert Carver, una de las grandes obras de la música de Escocia antes de la Reforma, el himno de los mártires «Deus tuorum militum», y el «O quam gloriosum» de Tomás Luis de Victoria, sobre el Reino de los santos.'},
                'en': {'title': 'Music for Saint John Ogilvie', 'lead': 'The “O bone Jesu” of the Scottish composer Robert Carver, one of the great works of Scottish music before the Reformation, the martyrs’ hymn “Deus tuorum militum,” and Tomás Luis de Victoria’s “O quam gloriosum,” on the Kingdom of the saints.'}},
 'hymns': [
  {'title': 'O bone Jesu · Carver', 'lang': 'la', 'sub': k('Motete escocés del siglo XVI', 'Scottish motet, 16th century', 'Mottetto scozzese', 'Motete escocês', 'Motet écossais', 'Schottische Motette', 'Motectum Scoticum'),
   'note': k('«Oh buen Jesús»: la música católica de Escocia, la tierra de Juan Ogilvie, un siglo antes de su martirio.', '“O good Jesus”: the Catholic music of Scotland, John Ogilvie’s homeland, a century before his martyrdom.', '', '', '', '', ''),
   'listen': [listen('Symphony DSCH', 'polyphony', 'https://www.youtube.com/watch?v=vvIq0rlVpfc')]},
  {'title': 'Deus tuorum militum', 'lang': 'la', 'sub': k('Himno de un mártir', 'Hymn for a martyr', 'Inno per un martire', 'Hino de um mártir', 'Hymne d’un martyr', 'Hymnus für einen Märtyrer', 'Hymnus de uno martyre'),
   'note': k('«Oh Dios, corona de tus soldados»: el himno que la Iglesia canta a los mártires como Juan Ogilvie.', '“O God, crown of your soldiers”: the hymn the Church sings for martyrs like John Ogilvie.', '', '', '', '', ''),
   'listen': [listen('Quodlibet', 'chant', 'https://www.youtube.com/watch?v=YaKOJmpIGaw')]},
  {'title': 'O quam gloriosum est regnum · Victoria', 'lang': 'la', 'sub': k('Motete de Todos los Santos', 'Motet for All Saints', 'Mottetto di Ognissanti', 'Motete de Todos os Santos', 'Motet de la Toussaint', 'Motette zu Allerheiligen', 'Motectum'),
   'note': k('«Qué glorioso es el Reino donde se alegran con Cristo todos los santos»: la meta de los que dieron la vida por él.', '“How glorious is the Kingdom where all the saints rejoice with Christ”: the goal of those who gave their lives for him.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=c8YctlsYBXg')]}],
 'playlistLabel': k('San Juan Ogilvie: escucha las tres piezas seguidas', 'Saint John Ogilvie: play all three pieces', 'San Giovanni Ogilvie: ascolta tutti i brani', 'São João Ogilvie: ouve todas as peças', 'Saint Jean Ogilvie : écoute les trois pièces', 'Heiliger John Ogilvie: alle Stücke anhören', 'Sanctus Ioannes Ogilvie: omnia audi'),
 'bookDeep': {'links': [DH | {'lang': 'es'}, DHEN | {'lang': 'en'}],
  'es': {'title': 'Dignitatis humanae', 'paras': [
   'El 7 de diciembre de 1965, en la víspera de la clausura del Concilio Vaticano II, San Pablo VI promulgó la declaración Dignitatis humanae, sobre la libertad religiosa.',
   'Su idea central es sencilla y fuerte: esta libertad consiste en que todos los hombres han de estar inmunes de coacción, de modo que nadie sea forzado a obrar contra su conciencia en materia religiosa, ni impedido de obrar según ella.',
   'El primer capítulo explica que este derecho se funda en la dignidad de la persona humana, y que vale también para las comunidades religiosas y para las familias, dentro de los límites del orden público.',
   'El segundo capítulo mira la libertad religiosa a la luz de la Revelación: Cristo no impuso la fe por la fuerza, y los apóstoles anunciaron el Evangelio con la fuerza de la palabra, no con la espada.',
   'El texto recuerda que este camino lo siguieron innumerables mártires y fieles a través de los siglos.',
   'San Juan Ogilvie vivió en un tiempo sin esa libertad, y la pagó con su vida. Pablo VI, que promulgó esta declaración, fue quien lo canonizó once años después.',
   'El texto está gratis en la página del Vaticano. Es breve: se lee entero en media hora.']},
  'en': {'title': 'Dignitatis humanae', 'paras': [
   'On December 7, 1965, the day before the close of the Second Vatican Council, Saint Paul VI promulgated the declaration Dignitatis humanae, on religious freedom.',
   'Its central idea is simple and strong: this freedom means that all people are to be immune from coercion, so that no one is forced to act against their conscience in religious matters, nor prevented from acting according to it.',
   'The first chapter explains that this right is founded on the dignity of the human person, and that it also holds for religious communities and families, within the limits of public order.',
   'The second chapter looks at religious freedom in the light of Revelation: Christ did not impose faith by force, and the apostles proclaimed the Gospel by the power of the word, not by the sword.',
   'The text recalls that countless martyrs and faithful followed this path through the centuries.',
   'Saint John Ogilvie lived in a time without that freedom, and paid for it with his life. Paul VI, who promulgated this declaration, canonized him eleven years later.',
   'The text is free on the Vatican website, in English and Spanish. It is short: it can be read whole in half an hour.']}}}

if __name__ == '__main__':
    build(D)
