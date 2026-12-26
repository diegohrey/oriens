import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 11 de abril de 2027: III Domingo de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-11'}
VD = {'label': 'Benedicto XVI · Verbum Domini, sobre la Palabra de Dios, 30 de septiembre de 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/apost_exhortations/documents/hf_ben-xvi_exh_20100930_verbum-domini.html'}
VDEN = {'label': 'Benedict XVI · Verbum Domini, on the Word of God, September 30, 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/apost_exhortations/documents/hf_ben-xvi_exh_20100930_verbum-domini.html'}

AM = ('Señor Jesús resucitado, / hoy es domingo, / el día en que te pones en medio de nosotros / y nos dices otra vez: / paz a vosotros. // '
      'Los discípulos se asustaron, / pero tú les mostraste las manos y los pies, / comiste con ellos / y les abriste el entendimiento / para comprender las Escrituras. / Les dijiste: / estaba escrito que el Mesías padecería, / resucitaría al tercer día, / y que en su nombre se anunciaría la conversión / y el perdón de los pecados a todos los pueblos. // '
      'San Juan nos dice hoy: / si alguno peca, / tenemos un abogado ante el Padre, / Jesucristo, el Justo. // '
      'Señor, / ábrenos hoy el entendimiento, / danos tu perdón / y llénanos de tu paz. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy es una oración para la noche: / en paz me acuesto / y enseguida me duermo, / porque tú solo, Señor, / me haces vivir tranquilo. // '
      'Hoy recordamos también a San Estanislao, / obispo de Cracovia, / que dio su vida por Cristo / y es patrono de Polonia. // '
      'Esta noche, / repite despacio el salmo, / y duerme en paz, / sin miedo, / en las manos del Señor resucitado. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, today is Sunday, the day you stand among us and say once more: peace be with you. The disciples were frightened, but you showed them your hands and feet, ate with them and opened their minds to understand the Scriptures. You told them: it was written that the Messiah would suffer, rise on the third day, and that repentance and forgiveness of sins would be preached in his name to all nations. '
         'Saint John tells us today: if anyone sins, we have an advocate with the Father, Jesus Christ the righteous. Lord, open our minds today, give us your forgiveness and fill us with your peace. Amen.')

D = {'date': '2027-04-11', 'slug': 'tercer-domingo-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'III Domingo de Pascua', 'title': 'Les abrió el entendimiento', 'am': AM, 'pm': PM,
  'liturgy': 'III Domingo de Pascua · Hch 3,13-15.17-19; Sal 4; 1 Jn 2,1-5; Lc 24,35-48',
  'virtue': 'Escucha de la Palabra',
  'gesture': 'Hoy lee despacio el Evangelio del domingo antes o después de misa.',
  'life': ['El tercer domingo de Pascua vuelve a la tarde del día de la Resurrección. Los discípulos de Emaús cuentan cómo reconocieron a Jesús al partir el pan, y Jesús se presenta en medio de todos y les dice: paz a vosotros. Les muestra las manos y los pies, y come con ellos para que vean que no es un fantasma.',
           'Después les abre el entendimiento para comprender las Escrituras: todo lo que estaba escrito en la ley de Moisés, en los profetas y en los salmos se cumple en él. Y los envía: en su nombre se anunciará a todos los pueblos la conversión y el perdón de los pecados.',
           'En la primera lectura, Pedro anuncia al pueblo que Dios resucitó a Jesús y lo invita a convertirse para que se borren sus pecados. En la segunda, San Juan escribe: si alguno peca, tenemos un abogado ante el Padre, Jesucristo, el Justo. El salmo 4 es una oración para la noche: en paz me acuesto y enseguida me duermo.',
           'Hoy el Martirologio recuerda a San Estanislao, obispo de Cracovia en el siglo XI. Defendió a los pobres y la ley de Dios ante el rey Boleslao II, y en 1079 dio su vida por Cristo; según la tradición, mientras celebraba la misa. Es patrono de Polonia, y San Juan Pablo II, que fue su sucesor en Cracovia, lo veneraba con mucho cariño.'],
  'facts': ['San Juan llama a Jesús nuestro abogado ante el Padre.', 'El salmo 4 es una de las oraciones de la noche de la Iglesia.', 'San Estanislao, obispo de Cracovia, es patrono de Polonia.'],
  'book': {'title': 'Verbum Domini', 'author': 'Benedicto XVI, 2010', 'quote': 'Esta palabra, que permanece para siempre, ha entrado en el tiempo.', 'cite': 'Verbum Domini, 1', 'note': 'La exhortación de Benedicto XVI sobre la Palabra de Dios, para pedir que Jesús nos abra también a nosotros el entendimiento.'},
  'sources': [EV, VD],
  'nameNote': 'En griego, abogado es «paráclito»: el que es llamado para estar a tu lado y defenderte.'},
 'en': {'name': 'Third Sunday of Easter', 'title': 'He opened their minds', 'prayer': PR_EN,
  'liturgy': 'Third Sunday of Easter · Acts 3:13-15, 17-19; Ps 4; 1 Jn 2:1-5; Lk 24:35-48',
  'virtue': 'Listening to the Word',
  'gesture': 'Today read Sunday’s Gospel slowly before or after Mass.',
  'life': ['The Third Sunday of Easter returns to the evening of the day of the Resurrection. The Emmaus disciples tell how they recognized Jesus in the breaking of the bread, and Jesus stands among them all and says: peace be with you. He shows them his hands and feet, and eats with them so they can see he is no ghost.',
           'Then he opens their minds to understand the Scriptures: everything written in the law of Moses, the prophets and the psalms is fulfilled in him. And he sends them: in his name repentance and forgiveness of sins will be preached to all nations.',
           'In the first reading, Peter proclaims to the people that God raised Jesus and invites them to repent so that their sins may be wiped away. In the second, Saint John writes: if anyone sins, we have an advocate with the Father, Jesus Christ the righteous. Psalm 4 is a prayer for the night: in peace I lie down and soon fall asleep.',
           'Today the Martyrology remembers Saint Stanislaus, bishop of Kraków in the eleventh century. He defended the poor and God’s law before King Bolesław II, and in 1079 he gave his life for Christ; according to tradition, while celebrating Mass. He is patron of Poland, and Saint John Paul II, his successor in Kraków, venerated him with great affection.'],
  'facts': ['Saint John calls Jesus our advocate with the Father.', 'Psalm 4 is one of the Church’s night prayers.', 'Saint Stanislaus, bishop of Kraków, is patron of Poland.'],
  'book': {'title': 'Verbum Domini', 'author': 'Benedict XVI, 2010', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s exhortation on the Word of God, to ask Jesus to open our minds too.'},
  'sources': [VDEN],
  'nameNote': 'In Greek, advocate is “paraclete”: the one called to stand at your side and defend you.'},
 'short': {
  'it': ('III Domenica di Pasqua', 'Aprì loro la mente', 'Oggi leggi con calma il Vangelo della domenica.', 'Signore, aprici la mente e donaci la tua pace. Amen.', 'Giovanni chiama Gesù nostro avvocato presso il Padre.', 'Ascolto della Parola'),
  'pt': ('III Domingo da Páscoa', 'Abriu-lhes o entendimento', 'Hoje lê com calma o Evangelho do domingo.', 'Senhor, abre-nos o entendimento e dá-nos a tua paz. Amém.', 'João chama a Jesus nosso advogado junto do Pai.', 'Escuta da Palavra'),
  'fr': ('IIIe dimanche de Pâques', 'Il leur ouvrit l’intelligence', 'Aujourd’hui, lis lentement l’Évangile du dimanche.', 'Seigneur, ouvre notre intelligence et donne-nous ta paix. Amen.', 'Jean appelle Jésus notre défenseur auprès du Père.', 'Écoute de la Parole'),
  'de': ('Dritter Sonntag der Osterzeit', 'Er öffnete ihnen den Sinn', 'Lies heute in Ruhe das Sonntagsevangelium.', 'Herr, öffne uns den Sinn und schenke uns deinen Frieden. Amen.', 'Johannes nennt Jesus unseren Beistand beim Vater.', 'Hören auf das Wort'),
  'la': ('Dominica III Paschae', 'Aperuit illis sensum', 'Hodie Evangelium lente lege.', 'Domine, aperi nobis sensum. Amen.', 'Advocatum habemus apud Patrem.', 'Verbum audire')},
 'bookShort': ('Verbum Domini', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «abogado»', 'la': 'Quid significet «advocatus»', 'en': 'What “advocate” means', 'it': 'Che cosa significa «avvocato»', 'pt': 'O que significa «advogado»', 'fr': 'Ce que signifie « défenseur »', 'de': 'Was „Beistand“ bedeutet', 'pl': 'Co znaczy „orędownik”', 'tl': 'Ano ang kahulugan ng «tagapagtanggol»', 'sw': 'Maana ya «mtetezi»'},
 'names': {'la': 'Advocatus', 'es': 'Abogado', 'it': 'Avvocato', 'pt': 'Advogado', 'fr': 'Défenseur', 'en': 'Advocate', 'de': 'Beistand', 'pl': 'Orędownik', 'tl': 'Tagapagtanggol', 'sw': 'Mtetezi'},
 'feast': k('III Domingo de Pascua, 11 de abril de 2027', 'Third Sunday of Easter, April 11, 2027', 'III Domenica di Pasqua, 11 aprile 2027', 'III Domingo da Páscoa, 11 de abril de 2027', 'IIIe dimanche de Pâques, 11 avril 2027', 'Dritter Sonntag der Osterzeit, 11. April 2027', 'Dominica III Paschae'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2290, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Jesús abre el entendimiento de los discípulos.'), ('en', 'Jerusalem', 'Jesus opens the disciples’ minds.'), ('it', 'Gerusalemme', 'Gesù apre la mente ai discepoli.'), ('pt', 'Jerusalém', 'Jesus abre o entendimento.'), ('fr', 'Jérusalem', 'Jésus ouvre l’intelligence.'), ('de', 'Jerusalem', 'Jesus öffnet den Sinn.'), ('la', 'Hierosolyma', 'Aperuit illis sensum.')]}},
  {'lat': 50.0540, 'lon': 19.9354, 'year': '1079', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Cracovia, Polonia', 'San Estanislao, obispo, da su vida por Cristo.'), ('en', 'Kraków, Poland', 'Saint Stanislaus, bishop, gives his life for Christ.'), ('it', 'Cracovia', 'San Stanislao vescovo.'), ('pt', 'Cracóvia', 'Santo Estanislau, bispo.'), ('fr', 'Cracovie', 'Saint Stanislas, évêque.'), ('de', 'Krakau', 'Hl. Stanislaus, Bischof.'), ('la', 'Cracovia', 'S. Stanislaus episcopus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del III Domingo de Pascua', 'lead': '«In pace in idipsum», «en paz me acuesto», el salmo 4 del día en la polifonía de Thomas Tallis; «Gaude Mater Polonia», el himno medieval en honor de San Estanislao, y «Surrexit Christus», el aleluya pascual de Taizé.'},
                'en': {'title': 'Music for the Third Sunday of Easter', 'lead': '“In pace in idipsum,” “in peace I will lie down,” the day’s Psalm 4 in Thomas Tallis’s polyphony; “Gaude Mater Polonia,” the medieval hymn in honor of Saint Stanislaus; and “Surrexit Christus,” the Easter alleluia of Taizé.'}},
 'hymns': [
  {'title': 'In pace in idipsum · Tallis', 'lang': 'la', 'sub': k('Responsorio sobre el salmo 4', 'Responsory on Psalm 4', 'Responsorio sul Salmo 4', 'Responsório sobre o Salmo 4', 'Répons sur le psaume 4', 'Responsorium über Psalm 4', 'Responsorium'),
   'note': k('«En paz me acuesto y enseguida me duermo»: el salmo de hoy, cantado para la oración de la noche.', '“In peace I will lie down and sleep”: today’s psalm, sung for night prayer.', '', '', '', '', ''),
   'listen': [listen('Andrew Carwood', 'polyphony', 'https://www.youtube.com/watch?v=Igkl4mU6ArA')]},
  {'title': 'Gaude Mater Polonia', 'lang': 'la', 'sub': k('Himno del siglo XIII a San Estanislao', 'Thirteenth-century hymn to Saint Stanislaus', 'Inno del XIII secolo', 'Hino do século XIII', 'Hymne du XIIIe siècle', 'Hymnus aus dem 13. Jahrhundert', 'Hymnus saeculi XIII'),
   'note': k('«Alégrate, madre Polonia»: el himno escrito para la canonización de San Estanislao.', '“Rejoice, Mother Poland”: the hymn written for Saint Stanislaus’s canonization.', '', '', '', '', ''),
   'listen': [listen('Chór Cantabile Sulechów', 'choir', 'https://www.youtube.com/watch?v=pCtPgtVAyUo')]},
  {'title': 'Surrexit Christus · Taizé', 'lang': 'la', 'sub': k('Canto pascual de Taizé', 'Easter chant from Taizé', 'Canto pasquale di Taizé', 'Canto pascal de Taizé', 'Chant pascal de Taizé', 'Osterlied aus Taizé', 'Canticum paschale'),
   'note': k('«Cristo ha resucitado, aleluya»: un domingo de Pascua cantado sin prisa.', '“Christ is risen, alleluia”: an Easter Sunday sung without hurry.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=ZywXuMyYnkw')]}],
 'playlistLabel': k('III Domingo de Pascua: escucha las tres piezas seguidas', 'Third Sunday of Easter: play all three pieces', 'III Domenica di Pasqua: ascolta tutti i brani', 'III Domingo da Páscoa: ouve todas as peças', 'IIIe dimanche de Pâques : écoute les trois pièces', 'Dritter Ostersonntag: alle Stücke anhören', 'Dominica III Paschae: omnia audi'),
 'bookDeep': {'links': [VD | {'lang': 'es'}, VDEN | {'lang': 'en'}],
  'es': {'title': 'Verbum Domini', 'paras': [
   'El 30 de septiembre de 2010, fiesta de San Jerónimo, Benedicto XVI publicó la exhortación apostólica Verbum Domini, después del Sínodo de los Obispos de 2008 sobre la Palabra de Dios.',
   'El título viene de la primera carta de Pedro: la palabra del Señor permanece para siempre. Y el Papa añade: esa palabra, que permanece para siempre, ha entrado en el tiempo, porque se hizo carne en Jesús.',
   'La primera parte, Verbum Dei, explica que Dios habla: en la creación, en la historia de Israel, sobre todo en Cristo, y que la Escritura se lee en la Iglesia, con la ayuda del Espíritu Santo que la inspiró.',
   'La segunda, Verbum in Ecclesia, habla de la Palabra en la liturgia, sobre todo en la misa del domingo, de la homilía, de la lectura orante de la Biblia y de la lectio divina, con sus pasos: leer, meditar, orar y contemplar.',
   'La tercera, Verbum mundo, recuerda que la Palabra se anuncia a todos los pueblos, se hace servicio a los pobres y entra en diálogo con las culturas. Es lo que Jesús encarga hoy a los discípulos.',
   'Termina con la Virgen María, Madre del Verbo, que guardaba la Palabra en su corazón.',
   'El texto está gratis en la página del Vaticano. Sus números sobre la lectio divina son una buena guía para leer el Evangelio de este domingo.']},
  'en': {'title': 'Verbum Domini', 'paras': [
   'On September 30, 2010, the feast of Saint Jerome, Benedict XVI published the apostolic exhortation Verbum Domini, after the 2008 Synod of Bishops on the Word of God.',
   'The title comes from the first letter of Peter: the word of the Lord abides forever. And the Pope adds: this word, which abides forever, has entered into time, because it became flesh in Jesus.',
   'The first part, Verbum Dei, explains that God speaks: in creation, in the history of Israel, above all in Christ, and that Scripture is read within the Church, with the help of the Holy Spirit who inspired it.',
   'The second, Verbum in Ecclesia, speaks of the Word in the liturgy, above all at Sunday Mass, of the homily, of prayerful reading of the Bible and lectio divina, with its steps: reading, meditation, prayer and contemplation.',
   'The third, Verbum mundo, recalls that the Word is proclaimed to all peoples, becomes service to the poor and enters into dialogue with cultures. That is what Jesus entrusts to the disciples today.',
   'It ends with the Virgin Mary, Mother of the Word, who kept the Word in her heart.',
   'The text is free on the Vatican website. Its sections on lectio divina are a good guide for reading this Sunday’s Gospel.']}}}

if __name__ == '__main__':
    build(D)
