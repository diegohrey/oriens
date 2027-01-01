import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 21 de mayo de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-21'}
VN = {'label': 'Vatican News · Santos del 21 de mayo: San Cristóbal Magallanes y compañeros mártires', 'url': 'https://www.vaticannews.va/es/santos/05/21.html'}
BIO = {'label': 'Santa Sede · Biografía de San Cristóbal Magallanes Jara (vatican.va, en italiano)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_20000521_magallanes-jara_it.html'}
JP = {'label': 'Juan Pablo II · Homilía de la canonización, 21 de mayo de 2000 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/homilies/2000/documents/hf_jp-ii_hom_20000521_canonizations.html'}
JPEN = {'label': 'John Paul II · Canonization homily, May 21, 2000 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/homilies/2000/documents/hf_jp-ii_hom_20000521_canonizations.html'}

AM = ('Señor Jesús, / hoy la Palabra nos dice: / un amigo fiel es un refugio seguro, / y el que lo encuentra ha encontrado un tesoro. / Un amigo fiel no tiene precio. // '
      'Y tú, cuando te preguntaron por el matrimonio, / recordaste el principio: / Dios los creó hombre y mujer, / y serán los dos una sola carne. / Lo que Dios ha unido, / que no lo separe el hombre. // '
      'Señor, / gracias por los amigos fieles que me has dado, / y por las familias que se mantienen unidas. / Cuida hoy los matrimonios de mi tierra. / Y por la intercesión de San Cristóbal Magallanes / y de los mártires de México, / dame un corazón valiente / para no esconder que soy tuyo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / instrúyeme, Señor, en el camino de tus decretos. // '
      'Hoy recordamos a San Cristóbal Magallanes y a sus compañeros, / veinticinco mártires de México. / Hace cien años, en mil novecientos veintisiete, / Cristóbal dio la vida por Cristo, / y antes de partir consoló a su compañero: / tranquilo, hijo, / solo un momento y después el cielo. // '
      'Esta noche, / antes de dormir, / reza por los cristianos perseguidos. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Word tells us: a faithful friend is a sturdy shelter; whoever finds one has found a treasure. A faithful friend is beyond price. And you, when they asked you about marriage, recalled the beginning: God made them male and female, and the two shall become one flesh. What God has joined together, no human being must separate. '
         'Lord, thank you for the faithful friends you have given me, and for the families that stay united. Watch over the marriages of my land today. And through the intercession of Saint Christopher Magallanes and the martyrs of Mexico, give me a brave heart never to hide that I am yours. Amen.')

D = {'date': '2027-05-21', 'slug': 'san-cristobal-magallanes-y-companeros', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'San Cristóbal Magallanes y compañeros, mártires', 'title': 'Los mártires de México', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la VII semana del tiempo ordinario · Eclo 6,5-17; Sal 118; Mc 10,1-12',
  'virtue': 'Fortaleza',
  'gesture': 'Hoy perdona de corazón a alguien que te hizo daño.',
  'life': ['Cristóbal Magallanes Jara nació el 30 de julio de 1869 en Totatiche, en el estado de Jalisco, en México. Fue párroco de su pueblo natal, y misionero entre los huicholes, un pueblo indígena de la región.',
           'En los años veinte, el gobierno mexicano aplicó leyes muy duras contra la Iglesia: se cerraron templos y seminarios y se persiguió a los sacerdotes. Cuando cerraron el seminario de Guadalajara, el padre Cristóbal abrió uno en su parroquia para seguir formando a los futuros sacerdotes.',
           'Fue detenido y, sin juicio, fusilado el 25 de mayo de 1927 en Colotlán, Jalisco. Antes de partir, consoló a su compañero, el joven sacerdote Agustín Caloca, con estas palabras: «Tranquilo, hijo, solo un momento y después el cielo». Perdonó a quienes lo perseguían.',
           'Con él, la Iglesia recuerda hoy a veinticuatro compañeros, casi todos sacerdotes y tres laicos, que dieron la vida en la misma persecución. San Juan Pablo II los canonizó el 21 de mayo de 2000. En 2027 se cumplen cien años del martirio del padre Cristóbal.'],
  'facts': ['Abrió un seminario en su parroquia durante la persecución.', 'Fue mártir en Colotlán, Jalisco, en 1927.', 'Juan Pablo II canonizó a los veinticinco en el año 2000.'],
  'book': {'title': 'Homilía de la canonización de los mártires mexicanos', 'author': 'San Juan Pablo II, 2000', 'quote': 'Todos aceptaron libre y serenamente el martirio como testimonio de su fe, perdonando explícitamente a sus perseguidores.', 'cite': 'Homilía del 21 de mayo de 2000', 'note': 'La homilía con la que San Juan Pablo II canonizó a San Cristóbal Magallanes y a sus compañeros.'},
  'sources': [EV, VN, BIO, JP],
  'nameNote': 'Cristóbal viene del griego «Christóphoros»: el que lleva a Cristo.'},
 'en': {'name': 'Saint Christopher Magallanes and Companions, Martyrs', 'title': 'The martyrs of Mexico', 'prayer': PR_EN,
  'liturgy': 'Friday of the Seventh Week in Ordinary Time · Sir 6:5-17; Ps 119; Mk 10:1-12',
  'virtue': 'Fortitude',
  'gesture': 'Today forgive from the heart someone who hurt you.',
  'life': ['Christopher Magallanes Jara was born on July 30, 1869, in Totatiche, in the state of Jalisco, in Mexico. He was parish priest of his hometown and a missionary among the Huichol, an indigenous people of the region.',
           'In the 1920s, the Mexican government enforced harsh laws against the Church: churches and seminaries were closed and priests were persecuted. When the seminary of Guadalajara was closed, Father Christopher opened one in his parish so that future priests could keep being formed.',
           'He was arrested and, without trial, shot on May 25, 1927, in Colotlán, Jalisco. Before going home to God, he comforted his companion, the young priest Agustín Caloca, with these words: “Be at peace, my son, only a moment and then heaven.” He forgave those who persecuted him.',
           'With him, the Church remembers today twenty-four companions, almost all priests and three laymen, who gave their lives in the same persecution. Saint John Paul II canonized them on May 21, 2000. In 2027 it is one hundred years since Father Christopher’s martyrdom.'],
  'facts': ['He opened a seminary in his parish during the persecution.', 'He was martyred in Colotlán, Jalisco, in 1927.', 'John Paul II canonized the twenty-five in 2000.'],
  'book': {'title': 'Homily for the canonization of the Mexican martyrs', 'author': 'Saint John Paul II, 2000', 'quote': '', 'cite': '', 'note': 'The homily in which Saint John Paul II canonized Saint Christopher Magallanes and his companions.'},
  'sources': [JPEN],
  'nameNote': 'Christopher comes from the Greek “Christophoros”: the one who carries Christ.'},
 'short': {
  'it': ('San Cristoforo Magallanes e compagni, martiri', 'I martiri del Messico', 'Oggi perdona di cuore qualcuno che ti ha ferito.', 'Signore, dammi un cuore coraggioso. Amen.', 'Martire a Colotlán nel 1927.', 'Fortezza'),
  'pt': ('São Cristóvão Magalhães e companheiros, mártires', 'Os mártires do México', 'Hoje perdoa de coração alguém que te feriu.', 'Senhor, dá-me um coração corajoso. Amém.', 'Mártir em Colotlán em 1927.', 'Fortaleza'),
  'fr': ('Saint Christophe Magallanes et ses compagnons, martyrs', 'Les martyrs du Mexique', 'Aujourd’hui, pardonne de tout cœur à quelqu’un qui t’a blessé.', 'Seigneur, donne-moi un cœur courageux. Amen.', 'Martyr à Colotlán en 1927.', 'Force'),
  'de': ('Heiliger Christophorus Magallanes und Gefährten, Märtyrer', 'Die Märtyrer Mexikos', 'Vergib heute von Herzen jemandem, der dich verletzt hat.', 'Herr, gib mir ein mutiges Herz. Amen.', 'Märtyrer in Colotlán 1927.', 'Tapferkeit'),
  'la': ('Sanctus Christophorus Magallanes et socii, martyres', 'Martyres Mexicani', 'Hodie ex corde ignosce.', 'Domine, da mihi cor forte. Amen.', 'Martyr Colotlani, 1927.', 'Fortitudo')},
 'bookShort': ('Homilia canonizationis', 'Ioannes Paulus II'),
 'names': {'la': 'Christophorus', 'es': 'Cristóbal', 'it': 'Cristoforo', 'pt': 'Cristóvão', 'fr': 'Christophe', 'en': 'Christopher', 'de': 'Christoph', 'pl': 'Krzysztof', 'tl': 'Cristobal', 'sw': 'Kristofa'},
 'feast': k('21 de mayo', 'May 21', '21 maggio', '21 de maio', '21 mai', '21. Mai', 'XII Kalendas Iunias'),
 'places': [
  {'lat': 21.9331, 'lon': -103.4436, 'year': '1869', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Totatiche, Jalisco', 'Su pueblo y su parroquia.'), ('en', 'Totatiche, Jalisco', 'His hometown and parish.'), ('it', 'Totatiche, Jalisco', 'Paese e parrocchia.'), ('pt', 'Totatiche, Jalisco', 'Terra e paróquia.'), ('fr', 'Totatiche, Jalisco', 'Village et paroisse.'), ('de', 'Totatiche, Jalisco', 'Heimat und Pfarrei.'), ('la', 'Totatiche', 'Paroecia eius.')]}},
  {'lat': 22.1139, 'lon': -103.2650, 'year': '1927', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Colotlán, Jalisco', 'Lugar de su martirio.'), ('en', 'Colotlán, Jalisco', 'Place of his martyrdom.'), ('it', 'Colotlán, Jalisco', 'Luogo del martirio.'), ('pt', 'Colotlán, Jalisco', 'Lugar do martírio.'), ('fr', 'Colotlán, Jalisco', 'Lieu du martyre.'), ('de', 'Colotlán, Jalisco', 'Ort des Martyriums.'), ('la', 'Colotlanum', 'Martyrium.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los mártires de México', 'lead': '«Christus vincit», «Cristo vence, Cristo reina», como gritaban los mártires mexicanos; «La Guadalupana», la Virgen de su pueblo, y «O quam gloriosum», de Victoria, para el reino de los santos.'},
                'en': {'title': 'Music for the martyrs of Mexico', 'lead': '“Christus vincit,” “Christ conquers, Christ reigns,” as the Mexican martyrs cried out; “La Guadalupana,” the Virgin of their people; and Victoria’s “O quam gloriosum,” for the kingdom of the saints.'}},
 'hymns': [
  {'title': 'Christus vincit', 'lang': 'la', 'sub': k('Aclamaciones', 'Acclamations', 'Acclamazioni', 'Aclamações', 'Acclamations', 'Akklamationen', 'Laudes regiae'),
   'note': k('«Cristo vence, Cristo reina, Cristo impera»: la fe de los que gritaban «¡viva Cristo Rey!».', '“Christ conquers, Christ reigns, Christ commands”: the faith of those who cried “Long live Christ the King!”', '', '', '', '', ''),
   'listen': [listen('TradOrganist', 'organ', 'https://www.youtube.com/watch?v=k2iexF0JfIw')]},
  {'title': 'La Guadalupana', 'lang': 'es', 'sub': k('Canto popular mexicano', 'Mexican popular song', 'Canto popolare messicano', 'Canto popular mexicano', 'Chant populaire mexicain', 'Mexikanisches Volkslied', 'Cantus popularis'),
   'note': k('«Desde el cielo una hermosa mañana»: el canto a la Virgen de Guadalupe, madre de México.', '“One beautiful morning from heaven”: the song to Our Lady of Guadalupe, mother of Mexico.', '', '', '', '', ''),
   'listen': [listen('Miriam Solís', 'voice', 'https://www.youtube.com/watch?v=4W53NfQrNQg')]},
  {'title': 'O quam gloriosum est regnum · Victoria', 'lang': 'la', 'sub': k('Motete de Todos los Santos', 'All Saints motet', 'Mottetto di Ognissanti', 'Moteto de Todos os Santos', 'Motet de la Toussaint', 'Allerheiligen-Motette', 'Motettum'),
   'note': k('«Qué glorioso es el reino donde todos los santos se alegran con Cristo»: la meta de los mártires.', '“How glorious is the kingdom in which all the saints rejoice with Christ”: the goal of the martyrs.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'polyphony', 'https://www.youtube.com/watch?v=c8YctlsYBXg')]}],
 'playlistLabel': k('Mártires de México: escucha las tres piezas seguidas', 'Martyrs of Mexico: play all three pieces', 'Martiri del Messico: ascolta tutti i brani', 'Mártires do México: ouve todas as peças', 'Martyrs du Mexique : écoute les trois pièces', 'Märtyrer Mexikos: alle Stücke anhören', 'Martyres Mexicani: omnia audi'),
 'bookDeep': {'links': [JP | {'lang': 'es'}, JPEN | {'lang': 'en'}],
  'es': {'title': 'Homilía de la canonización de los mártires mexicanos', 'paras': [
   'El 21 de mayo de 2000, en pleno Gran Jubileo, San Juan Pablo II canonizó en Roma a veintisiete santos de México, entre ellos San Cristóbal Magallanes y sus veinticuatro compañeros.',
   'Parte del Evangelio de la vid y los sarmientos: «Permaneced en mí y yo en vosotros». La santidad, explica, es permanecer unidos a Cristo por el bautismo, la oración, los sacramentos y las virtudes.',
   'Sobre los mártires, dice que la mayoría eran sacerdotes diocesanos y que tres eran laicos muy comprometidos en ayudar a los sacerdotes.',
   'Subraya que no abandonaron su ministerio cuando la persecución se hizo más dura, y que todos aceptaron libre y serenamente el martirio como testimonio de su fe, perdonando a sus perseguidores.',
   'Habla también de San José María de Yermo y Parres, fundador dedicado a los pobres, y de Santa María de Jesús Sacramentado Venegas, que sirvió a los enfermos con gran amor a la Eucaristía.',
   'Termina invitando a todos los fieles a buscar la santidad y confiando a México a la Virgen de Guadalupe.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Homily for the canonization of the Mexican martyrs', 'paras': [
   'On May 21, 2000, during the Great Jubilee, Saint John Paul II canonized in Rome twenty-seven saints of Mexico, among them Saint Christopher Magallanes and his twenty-four companions.',
   'He starts from the Gospel of the vine and the branches: “Remain in me, as I remain in you.” Holiness, he explains, is remaining united to Christ through baptism, prayer, the sacraments and the virtues.',
   'About the martyrs, he says that most were diocesan priests and that three were laymen deeply committed to helping priests.',
   'He stresses that they did not abandon their ministry when persecution grew harsher, and that all freely and serenely accepted martyrdom as a witness to their faith, forgiving their persecutors.',
   'He also speaks of Saint José María de Yermo y Parres, a founder devoted to the poor, and of Saint María de Jesús Sacramentado Venegas, who served the sick with great love for the Eucharist.',
   'He ends by inviting all the faithful to seek holiness and entrusting Mexico to Our Lady of Guadalupe.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
