import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 14 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-14'}
CE = {'label': 'Catholic Encyclopedia · St. Felix of Nola (New Advent)', 'url': 'https://www.newadvent.org/cathen/06033b.htm'}
B16 = {'label': 'Benedicto XVI · Catequesis sobre San Paulino de Nola, 12 de diciembre de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20071212.html'}
B16EN = {'label': 'Benedict XVI · General Audience on Saint Paulinus of Nola, December 12, 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20071212.html'}

AM = ('San Félix de Nola, / sacerdote valiente, // en tiempo de persecución / te encarcelaron y te golpearon, / pero no dejaste de cuidar a tu obispo / ni a tu pueblo. // '
      'Cuando te buscaban, / Dios te protegió / con algo tan pequeño / como una telaraña. // '
      'Después no quisiste ser obispo: / trabajaste la tierra con tus manos / y diste a los pobres lo que te sobraba. // '
      'Enséñanos a confiar en Dios / en los momentos de peligro, / cuando todo parece perdido, / y a compartir el fruto de nuestro trabajo / con alegría y sin hacer ruido. // '
      'Ruega por los cristianos perseguidos / y por los sacerdotes que cuidan a su gente, / de día y de noche, / en la ciudad y en el campo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Paulino de Nola amaba tanto a San Félix / que cada año le escribía un poema en su fiesta, / y decía que, recordándolo, / glorificaba a Cristo mismo. // '
      'Esta noche confía tus miedos a Dios. / Él sabe protegerte / con lo grande / y con lo pequeño, / como protegió a Félix / con una telaraña. // Y piensa en alguien que hoy tiene miedo: / ponlo también en sus manos. // '
      'San Félix, / ruega por nosotros / y guarda nuestro descanso. // Amén.')
PR_EN = ('Saint Felix of Nola, brave priest, in a time of persecution you were imprisoned and beaten, but you never stopped caring for your bishop and your people. When they searched for you, God protected you with something as small as a spider’s web. '
         'Afterwards you did not want to be bishop: you worked the land with your hands and gave the poor what you had left. Teach us to trust in God in moments of danger, when all seems lost, and to share the fruit of our work joyfully and quietly. '
         'Pray for persecuted Christians and for priests who look after their people, day and night, in the city and in the countryside. Amen.')

D = {'date': '2027-01-14', 'slug': 'san-felix-de-nola', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Félix de Nola', 'title': 'Presbítero y confesor', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la I semana del tiempo ordinario · se recuerda a San Félix de Nola, presbítero',
  'virtue': 'La confianza en Dios',
  'gesture': 'Hoy comparte con alguien que lo necesita algo fruto de tu trabajo.',
  'life': ['Félix vivió en el siglo III en Nola, cerca de Nápoles, en Italia. A la muerte de su padre repartió casi todos sus bienes entre los pobres. El obispo Máximo lo ordenó sacerdote.',
           'En el año 250, durante la persecución del emperador Decio, el obispo huyó a las montañas. Félix fue azotado, encadenado y encarcelado. Según la tradición, un ángel lo liberó para que fuera a socorrer a su obispo, que estaba muriendo de frío y de hambre.',
           'Cuando volvieron a buscarlo, se escondió en un hueco de una pared, y una araña tejió su tela sobre la entrada, de modo que los soldados pasaron de largo. Al terminar la persecución, siguió sirviendo a su pueblo.',
           'Cuando murió el obispo Máximo, el pueblo quiso elegir a Félix, pero él pidió que eligieran a otro sacerdote. Arrendó un pequeño campo, lo trabajó con sus manos y daba a los pobres lo que le sobraba. Partió un 14 de enero; el año no se conoce con certeza. Más tarde San Paulino de Nola se instaló junto a su tumba.'],
  'facts': ['En el año 250, durante la persecución de Decio, fue azotado, encadenado y encarcelado, según la Enciclopedia Católica.', 'Según la tradición, una telaraña cubrió la entrada de su escondite y los soldados no lo encontraron.', 'San Paulino de Nola lo tomó como patrono y le escribió poemas para su fiesta, recuerda Benedicto XVI.'],
  'book': {'title': 'Poemas y cartas de San Paulino de Nola', 'author': 'San Paulino de Nola, hacia 395-431', 'quote': 'Recordando a san Félix, quería glorificar a Cristo mismo.', 'cite': 'Benedicto XVI, sobre San Paulino', 'note': 'Los poemas que San Paulino escribió cada año para la fiesta de San Félix, y sus cartas de amistad con San Agustín. Benedicto XVI los presenta en una catequesis.'},
  'sources': [CE, B16, EV],
  'nameNote': '«Félix» viene del latín felix, «feliz, afortunado».'},
 'en': {'name': 'Saint Felix of Nola', 'title': 'Priest and confessor', 'prayer': PR_EN,
  'liturgy': 'Thursday of the First Week in Ordinary Time · Saint Felix of Nola, priest, is remembered',
  'virtue': 'Trust in God',
  'gesture': 'Today share something that comes from your work with someone in need.',
  'life': ['Felix lived in the 3rd century in Nola, near Naples, Italy. When his father died he gave almost all his goods to the poor. Bishop Maximus ordained him a priest.',
           'In 250, during the persecution of Emperor Decius, the bishop fled to the mountains. Felix was scourged, chained and imprisoned. According to tradition, an angel freed him so he could help his bishop, who was dying of cold and hunger.',
           'When they came for him again, he hid in a gap in a wall, and a spider spun its web across the opening, so the soldiers passed by. When the persecution ended, he went on serving his people.',
           'When Bishop Maximus died, the people wanted to choose Felix, but he asked them to choose another priest. He rented a small field, worked it with his own hands and gave the poor whatever was left. He went home to God on a January 14; “the year of his death is uncertain.” Later Saint Paulinus of Nola settled beside his tomb.'],
  'facts': ['In 250, during the Decian persecution, he was scourged, chained and imprisoned, according to the Catholic Encyclopedia.', 'According to tradition, a spider’s web covered the opening of his hiding place and the soldiers did not find him.', 'Saint Paulinus of Nola took him as patron and wrote poems for his feast, as Benedict XVI recalled.'],
  'book': {'title': 'Poems and letters of Saint Paulinus of Nola', 'author': 'Saint Paulinus of Nola, around 395-431', 'quote': '', 'cite': '', 'note': 'The poems Saint Paulinus wrote every year for Saint Felix’s feast, and his letters of friendship with Saint Augustine. Benedict XVI presents them in a catechesis.'},
  'sources': [CE, B16EN],
  'nameNote': '“Felix” comes from the Latin felix, “happy, fortunate.”'},
 'short': {
  'it': ('San Felice da Nola', 'Presbitero e confessore', 'Oggi condividi con chi ha bisogno qualcosa frutto del tuo lavoro.', 'San Felice, insegnaci a confidare in Dio nel pericolo e a condividere. Amen.', 'Perseguitato sotto Decio, rifiutò di essere vescovo e diede ai poveri il frutto del suo campo.', 'La fiducia in Dio'),
  'pt': ('São Félix de Nola', 'Presbítero e confessor', 'Hoje partilha com quem precisa algo fruto do teu trabalho.', 'São Félix, ensina-nos a confiar em Deus no perigo e a partilhar. Amém.', 'Perseguido sob Décio, recusou ser bispo e deu aos pobres o fruto do seu campo.', 'A confiança em Deus'),
  'fr': ('Saint Félix de Nole', 'Prêtre et confesseur', 'Aujourd’hui, partage avec quelqu’un dans le besoin un fruit de ton travail.', 'Saint Félix, apprends-nous à faire confiance à Dieu dans le danger et à partager. Amen.', 'Persécuté sous Dèce, il refusa l’épiscopat et donna aux pauvres le fruit de son champ.', 'La confiance en Dieu'),
  'de': ('Heiliger Felix von Nola', 'Priester und Bekenner', 'Teile heute etwas aus deiner Arbeit mit jemandem in Not.', 'Heiliger Felix, lehre uns, in Gefahr Gott zu vertrauen und zu teilen. Amen.', 'Unter Decius verfolgt, lehnte er das Bischofsamt ab und gab den Armen den Ertrag seines Feldes.', 'Vertrauen auf Gott'),
  'la': ('Sanctus Felix Nolanus', 'Presbyter et confessor', 'Hodie fructum laboris tui cum egenis communica.', 'Sancte Felix, doce nos Deo confidere. Amen.', 'Sub Decio persecutionem passus, episcopatum recusavit.', 'Fiducia in Deum')},
 'bookShort': ('Carmina natalicia', 'S. Paulinus Nolanus'),
 'names': {'la': 'Felix', 'es': 'Félix', 'it': 'Felice', 'pt': 'Félix', 'fr': 'Félix', 'en': 'Felix', 'de': 'Felix', 'pl': 'Feliks', 'tl': 'Felix', 'sw': 'Feliki'},
 'feast': k('14 de enero', 'January 14', '14 gennaio', '14 de janeiro', '14 janvier', '14. Januar', 'Die XIV Ianuarii'),
 'places': [
  {'lat': 40.9262, 'lon': 14.5272, 'year': 's. III', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nola', 'Sacerdote, perseguido y servidor de los pobres.'), ('en', 'Nola', 'Priest, persecuted and servant of the poor.'), ('it', 'Nola', 'Sacerdote e servo dei poveri.'), ('pt', 'Nola', 'Sacerdote e servo dos pobres.'), ('fr', 'Nole', 'Prêtre et serviteur des pauvres.'), ('de', 'Nola', 'Priester und Diener der Armen.'), ('la', 'Nola', 'Presbyter et pauperum minister.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Félix de Nola', 'lead': 'El canto gregoriano del justo que florece como la palmera, el salmo del hombre que da a los pobres en la versión de Monteverdi, y el canto de la caridad.'},
                'en': {'title': 'Music for Saint Felix of Nola', 'lead': 'The Gregorian chant of the just who flourish like the palm, Monteverdi’s setting of the psalm of the one who gives to the poor, and the chant of charity.'}},
 'hymns': [
  {'title': 'Iustus ut palma florebit', 'lang': 'la', 'sub': k('Gradual gregoriano de los santos confesores', 'Gregorian gradual for holy confessors', 'Graduale gregoriano dei confessori', 'Gradual gregoriano dos confessores', 'Graduel grégorien des confesseurs', 'Gregorianisches Graduale der Bekenner', 'Graduale de confessoribus'),
   'note': k('«El justo florecerá como la palmera»: el salmo 92, con que la liturgia celebra a los santos que, como Félix, dieron testimonio de la fe.', '“The just shall flourish like the palm tree”: Psalm 92, with which the liturgy honors saints who, like Felix, bore witness to the faith.', '', '', '', '', ''),
   'latin': ['Iustus ut palma florebit:\nsicut cedrus Libani multiplicabitur\nin domo Domini.'],
   'tr': k(['El justo florecerá como la palmera,\ncrecerá como un cedro del Líbano\nen la casa del Señor.'], ['The just shall flourish like the palm tree,\nhe shall grow like a cedar of Lebanon\nin the house of the Lord.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=tGhxrpDFpjM')]},
  {'title': 'Beatus vir · Monteverdi', 'lang': 'la', 'sub': k('Salmo 112, Selva morale e spirituale, 1641', 'Psalm 112, Selva morale e spirituale, 1641', 'Salmo 112, Selva morale, 1641', 'Salmo 112, Selva morale, 1641', 'Psaume 112, Selva morale, 1641', 'Psalm 112, Selva morale, 1641', 'Psalmus CXI'),
   'note': k('«Dichoso el que reparte y da a los pobres»: el salmo de quien vive como Félix, que daba a los pobres el fruto de su campo.', '“Blessed is the man who gives freely to the poor”: the psalm of one who lives like Felix, who gave the poor the fruit of his field.', '', '', '', '', ''),
   'listen': [listen('La Cetra Barockorchester Basel', 'choir', 'https://www.youtube.com/watch?v=rDHIu5vdLd4')]},
  {'title': 'Ubi caritas', 'lang': 'la', 'sub': k('Antífona gregoriana', 'Gregorian antiphon', 'Antifona gregoriana', 'Antífona gregoriana', 'Antienne grégorienne', 'Gregorianische Antiphon', 'Antiphona'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: el canto que resume la vida de Félix entre los pobres de Nola.', '“Where charity and love are, there God is”: the chant that sums up Felix’s life among the poor of Nola.', '', '', '', '', ''),
   'listen': [listen('Chants of a Lifetime', 'chant', 'https://www.youtube.com/watch?v=Gf71iuLYfXw')]}],
 'playlistLabel': k('San Félix: escucha las tres piezas seguidas', 'Saint Felix: play all three pieces', 'San Felice: ascolta tutti i brani', 'São Félix: ouve todas as peças', 'Saint Félix : écoute les trois pièces', 'Heiliger Felix: alle Stücke anhören', 'S. Felix: omnia audi'),
 'bookDeep': {'links': [B16 | {'lang': 'es'}, B16EN | {'lang': 'en'}, CE | {'lang': 'en'}],
  'es': {'title': 'Poemas y cartas de San Paulino de Nola', 'paras': [
   'San Paulino nació en Aquitania, en la Galia, y fue gobernador de Campania antes de convertirse. Con su esposa Teresa vendió sus bienes para ayudar a los pobres y se instaló en Nola, junto a la tumba de San Félix. Hacia el año 409 fue elegido obispo de Nola.',
   'Paulino eligió a Félix como su patrono, y creía que su intercesión lo había llevado a la conversión. Cada año, para la fiesta del 14 de enero, escribía un poema en su honor. Construyó además una basílica con pinturas que enseñaban la fe a los peregrinos.',
   'La idea central de estos poemas es que, al recordar a un santo, se glorifica a Cristo. Paulino dejó la poesía de los dioses paganos y tomó a Cristo como su único tema.',
   'Se conservan también sus cartas, sobre todo las que intercambió con San Agustín. Benedicto XVI destacó que en ellas se ve una amistad espiritual profunda: aunque lejos, se sentían miembros de un solo cuerpo, con una sola cabeza y un solo Espíritu.',
   'Siguen sirviendo dos ideas: que la amistad entre cristianos es imagen de la Iglesia; y que los santos nos ayudan a encontrar a Cristo, no a distraernos de él.',
   'Para un cuarto de hora, lee la catequesis de Benedicto XVI sobre San Paulino, gratis en la página del Vaticano. Resume su vida, sus poemas para San Félix y sus cartas.']},
  'en': {'title': 'Poems and letters of Saint Paulinus of Nola', 'paras': [
   'Saint Paulinus was born in Aquitaine, in Gaul, and was governor of Campania before his conversion. With his wife Therasia he sold his goods to help the poor and settled in Nola, beside the tomb of Saint Felix. Around 409 he was elected bishop of Nola.',
   'Paulinus chose Felix as his patron and believed his intercession had led him to conversion. Every year, for the feast of January 14, he wrote a poem in his honor. He also built a basilica with paintings that taught the faith to pilgrims.',
   'The central idea of these poems is that remembering a saint glorifies Christ. Paulinus left behind the poetry of the pagan gods and took Christ as his only theme.',
   'His letters also survive, above all those he exchanged with Saint Augustine. Benedict XVI noted the deep spiritual friendship they show: though far apart, they felt themselves members of one body, with one head and one Spirit.',
   'Two ideas still help: that friendship among Christians is an image of the Church; and that the saints help us find Christ, not distract us from him.',
   'For a quarter of an hour, read Benedict XVI’s catechesis on Saint Paulinus, free on the Vatican website. It sums up his life, his poems for Saint Felix and his letters.']}}}

if __name__ == '__main__':
    build(D)
