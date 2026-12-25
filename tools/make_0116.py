import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 16 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-16'}
AL = {'label': 'Almudi · Las fiestas de la Virgen en el año litúrgico (cita el Directorio sobre la piedad popular, 188)', 'url': 'https://www.almudi.org/articulos/16979-las-fiestas-de-la-virgen-en-el-ano-liturgico-catolico-ii'}
DIR = {'label': 'Santa Sede · Directorio sobre la piedad popular y la liturgia, 2001 (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20020513_vers-direttorio_sp.html'}
DIREN = {'label': 'Holy See · Directory on Popular Piety and the Liturgy, 2001 (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20020513_vers-direttorio_en.html'}
RVM = {'label': 'Juan Pablo II · Rosarium Virginis Mariae, 16 de octubre de 2002 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/2002/documents/hf_jp-ii_apl_20021016_rosarium-virginis-mariae.html'}
RVMLA = {'label': 'Ioannes Paulus II · Rosarium Virginis Mariae (vatican.va, latine)', 'url': 'https://www.vatican.va/content/john-paul-ii/la/apost_letters/2002/documents/hf_jp-ii_apl_20021016_rosarium-virginis-mariae.html'}
ROS = {'label': 'Santa Sede · El Santo Rosario (vatican.va)', 'url': 'https://www.vatican.va/special/rosary/index_rosary_sp.htm'}
ROSEN = {'label': 'Holy See · The Holy Rosary (vatican.va)', 'url': 'https://www.vatican.va/special/rosary/index_rosary.htm'}

AM = ('Santa María, / hoy es sábado, / y la Iglesia te recuerda con cariño / desde hace más de mil años. // '
      'Cuando tu Hijo estaba en el sepulcro / y los discípulos tenían miedo, / tú seguiste creyendo. / Guardaste la esperanza / en la noche más larga. // '
      'Enséñanos a esperar como tú, / cuando la oración parece no tener respuesta / y el camino se hace oscuro. // '
      'Hoy queremos rezar contigo el Rosario, / mirar el rostro de Jesús con tus ojos, / desde el pesebre hasta la cruz / y la mañana de Pascua. // '
      'Cuida a las madres que esperan a un hijo que se fue, / a las que rezan solas en la cocina, / y a todas las familias de Bucaramanga. // '
      'Dios te salve, María, / llena eres de gracia. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche reza un misterio del Rosario, / despacio, / con calma. / Uno solo basta. // '
      'Pon en cada Avemaría / un nombre: / el de alguien que amas, / el de alguien que sufre, / el de alguien con quien no te entiendes. // '
      'María guarda todo en su corazón, / también lo que tú no sabes decir. // '
      'Duerme tranquilo. / Mañana es domingo, / el día del Señor, / y ella te acompaña hasta allí. // '
      'Santa María, / Madre nuestra, / ruega por nosotros. // Amén.')
PR_EN = ('Holy Mary, today is Saturday, and the Church has remembered you lovingly for more than a thousand years. When your Son lay in the tomb and the disciples were afraid, you went on believing. You kept hope alive in the longest night. '
         'Teach us to hope like you, when prayer seems to have no answer and the road grows dark. Today we want to pray the Rosary with you, to look at the face of Jesus with your eyes, from the manger to the cross and the morning of Easter. '
         'Look after mothers waiting for a child who has gone away, those who pray alone in the kitchen, and all families. Hail Mary, full of grace. Amen.')

D = {'date': '2027-01-16', 'slug': 'santa-maria-en-sabado', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Santa María en sábado', 'title': 'Memoria de la Virgen María', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la I semana del tiempo ordinario · memoria libre de Santa María en sábado',
  'virtue': 'La esperanza fiel',
  'gesture': 'Hoy reza un misterio del Rosario, poniendo en cada Avemaría el nombre de una persona.',
  'life': ['Cuando un sábado no tiene otra fiesta, la Iglesia puede dedicarlo a la Virgen María. Es una memoria sencilla: se celebra la misa de Santa María o se reza el oficio en su honor.',
           'Esta costumbre es muy antigua. Según el Directorio sobre la piedad popular y la liturgia, la memoria de Santa María en sábado se remonta a la época carolingia, en el siglo IX. El monje y maestro Alcuino de York compuso misas votivas para cada día de la semana y dedicó el sábado a Santa María.',
           'El mismo Directorio reconoce que no se saben con certeza los motivos por los que se eligió el sábado. Con el tiempo, muchos cristianos lo unieron al Sábado Santo: el día en que Jesús estaba en el sepulcro y María seguía creyendo y esperando.',
           'Por eso el sábado mariano es una invitación a mirar a María como la mujer que guarda la fe cuando todo parece perdido, y a prepararse con ella para el domingo, el día de la Resurrección.'],
  'facts': ['La memoria de Santa María en sábado se remonta al siglo IX, según el Directorio sobre la piedad popular y la liturgia.', 'Se atribuye a Alcuino de York una serie de misas votivas para cada día de la semana, con el sábado dedicado a Santa María.', 'San Juan Pablo II escribió que el Rosario era su oración predilecta.'],
  'book': {'title': 'Rosarium Virginis Mariae', 'author': 'San Juan Pablo II, 2002', 'quote': 'El Rosario es mi oración predilecta.', 'cite': 'Rosarium Virginis Mariae, 2', 'note': 'La carta sobre el Rosario, con la que San Juan Pablo II propuso los misterios de luz e invitó a rezarlo por la paz y por la familia.'},
  'sources': [AL, DIR, EV],
  'nameNote': '«María» viene del hebreo Miryam; se le han dado muchos significados, entre ellos «amada» y «señora».'},
 'en': {'name': 'Saint Mary on Saturday', 'title': 'Memorial of the Virgin Mary', 'prayer': PR_EN,
  'liturgy': 'Saturday of the First Week in Ordinary Time · optional memorial of Saint Mary on Saturday',
  'virtue': 'Faithful hope',
  'gesture': 'Today pray one mystery of the Rosary, placing a person’s name in each Hail Mary.',
  'life': ['When a Saturday has no other feast, the Church may dedicate it to the Virgin Mary. It is a simple memorial: the Mass of Saint Mary is celebrated or the office is prayed in her honor.',
           'The custom is very old. According to the Directory on Popular Piety and the Liturgy, the memorial of Saint Mary on Saturday goes back to the Carolingian age, in the 9th century. The monk and teacher Alcuin of York composed votive Masses for each day of the week and gave Saturday to Saint Mary.',
           'The same Directory admits that the reasons for choosing Saturday are not known for certain. Over time many Christians linked it to Holy Saturday: the day Jesus lay in the tomb and Mary went on believing and hoping.',
           'So the Marian Saturday invites us to look at Mary as the woman who keeps faith when all seems lost, and to prepare with her for Sunday, the day of the Resurrection.'],
  'facts': ['The memorial of Saint Mary on Saturday goes back to the 9th century, according to the Directory on Popular Piety and the Liturgy.', 'Alcuin of York is credited with a set of votive Masses for each day of the week, with Saturday given to Saint Mary.', 'Saint John Paul II wrote that the Rosary was his favorite prayer.'],
  'book': {'title': 'Rosarium Virginis Mariae', 'author': 'Saint John Paul II, 2002', 'quote': '', 'cite': '', 'note': 'The letter on the Rosary, in which Saint John Paul II proposed the luminous mysteries and invited us to pray it for peace and for the family.'},
  'sources': [DIREN, ROSEN],
  'nameNote': '“Mary” comes from the Hebrew Miryam; many meanings have been given to it, among them “beloved” and “lady.”'},
 'short': {
  'it': ('Santa Maria in sabato', 'Memoria della Vergine Maria', 'Oggi prega un mistero del Rosario.', 'Santa Maria, insegnaci a sperare come te. Amen.', 'Dal IX secolo la Chiesa dedica il sabato a Maria, che credette mentre Gesù era nel sepolcro.', 'La speranza fedele'),
  'pt': ('Santa Maria no sábado', 'Memória da Virgem Maria', 'Hoje reza um mistério do Rosário.', 'Santa Maria, ensina-nos a esperar como tu. Amém.', 'Desde o século IX a Igreja dedica o sábado a Maria, que acreditou enquanto Jesus estava no sepulcro.', 'A esperança fiel'),
  'fr': ('Sainte Marie le samedi', 'Mémoire de la Vierge Marie', 'Aujourd’hui, prie un mystère du Rosaire.', 'Sainte Marie, apprends-nous à espérer comme toi. Amen.', 'Depuis le IXe siècle, l’Église consacre le samedi à Marie, qui crut quand Jésus était au tombeau.', 'L’espérance fidèle'),
  'de': ('Marien-Samstag', 'Gedenktag der Jungfrau Maria', 'Bete heute ein Gesätz des Rosenkranzes.', 'Heilige Maria, lehre uns hoffen wie du. Amen.', 'Seit dem 9. Jahrhundert weiht die Kirche den Samstag Maria, die glaubte, als Jesus im Grab lag.', 'Treue Hoffnung'),
  'la': ('Sancta Maria in sabbato', 'Memoria Beatae Mariae Virginis', 'Hodie unum Rosarii mysterium ora.', 'Sancta Maria, doce nos sperare. Amen.', 'Saeculo IX sabbatum Mariae dicatum est.', 'Spes fidelis')},
 'bookShort': ('Rosarium Virginis Mariae', 'S. Ioannes Paulus II'),
 'names': {'la': 'Maria', 'es': 'María', 'it': 'Maria', 'pt': 'Maria', 'fr': 'Marie', 'en': 'Mary', 'de': 'Maria', 'pl': 'Maryja', 'tl': 'Maria', 'sw': 'Maria'},
 'feast': k('Sábado 16 de enero de 2027', 'Saturday, January 16, 2027', 'Sabato 16 gennaio 2027', 'Sábado, 16 de janeiro de 2027', 'Samedi 16 janvier 2027', 'Samstag, 16. Januar 2027', 'Sabbato XVI Ianuarii MMXXVII'),
 'places': [
  {'lat': 32.7022, 'lon': 35.2978, 'year': 's. I', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nazaret', 'Donde María dijo sí a Dios.'), ('en', 'Nazareth', 'Where Mary said yes to God.'), ('it', 'Nazaret', 'Dove Maria disse sì a Dio.'), ('pt', 'Nazaré', 'Onde Maria disse sim a Deus.'), ('fr', 'Nazareth', 'Où Marie dit oui à Dieu.'), ('de', 'Nazareth', 'Wo Maria Ja zu Gott sagte.'), ('la', 'Nazareth', 'Ubi Maria Deo assensit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa María en sábado', 'lead': 'La antífona mariana que la Iglesia canta en este tiempo, el himno más antiguo de las vísperas de la Virgen y el Avemaría de Tomás Luis de Victoria.'},
                'en': {'title': 'Music for Saint Mary on Saturday', 'lead': 'The Marian antiphon the Church sings in this season, the ancient vespers hymn of the Virgin, and the Ave Maria of Tomás Luis de Victoria.'}},
 'hymns': [
  {'title': 'Alma Redemptoris Mater', 'lang': 'la', 'sub': k('Antífona mariana, tono sencillo', 'Marian antiphon, simple tone', 'Antifona mariana, tono semplice', 'Antífona mariana, tom simples', 'Antienne mariale, ton simple', 'Marianische Antiphon, einfacher Ton', 'Antiphona Mariana'),
   'note': k('«Madre del Redentor, puerta del cielo, estrella del mar»: la antífona que se canta al final del día desde el Adviento hasta el 2 de febrero.', '“Loving Mother of the Redeemer, gate of heaven, star of the sea”: the antiphon sung at the end of the day from Advent to February 2.', '', '', '', '', ''),
   'latin': ['Alma Redemptoris Mater, quae pervia caeli\nporta manes, et stella maris,\nsuccurre cadenti, surgere qui curat, populo.'],
   'tr': k(['Madre del Redentor, que eres puerta abierta del cielo\ny estrella del mar,\nsocorre al pueblo que cae y que quiere levantarse.'], ['Loving Mother of the Redeemer, open gate of heaven\nand star of the sea,\nhelp your people who fall and strive to rise.'], [''], [''], [''], [''], ['']),
   'listen': [listen('CroceVia', 'chant', 'https://www.youtube.com/watch?v=flawOw7x3Gg')]},
  {'title': 'Ave maris stella', 'lang': 'la', 'sub': k('Himno gregoriano de las vísperas de la Virgen', 'Gregorian vespers hymn of the Virgin', 'Inno gregoriano dei vespri mariani', 'Hino gregoriano das vésperas marianas', 'Hymne grégorienne des vêpres mariales', 'Gregorianischer Marienhymnus', 'Hymnus ad Vesperas'),
   'note': k('«Salve, estrella del mar»: uno de los himnos marianos más queridos de la Iglesia latina.', '“Hail, star of the sea”: one of the best-loved Marian hymns of the Latin Church.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=83VCRk8nMkw')]},
  {'title': 'Ave Maria · Tomás Luis de Victoria', 'lang': 'la', 'sub': k('Motete a cuatro voces', 'Four-voice motet', 'Mottetto a quattro voci', 'Moteto a quatro vozes', 'Motet à quatre voix', 'Motette zu vier Stimmen', 'Motetum'),
   'note': k('El Avemaría del gran compositor de Ávila, cantado por un coro de niños de Lituania.', 'The Ave Maria of the great composer from Ávila, sung by a boys’ choir from Lithuania.', '', '', '', '', ''),
   'listen': [listen('Coro de niños Dagilėlis', 'choir', 'https://www.youtube.com/watch?v=GpSksEZ6Exs')]}],
 'playlistLabel': k('Santa María: escucha las tres piezas seguidas', 'Saint Mary: play all three pieces', 'Santa Maria: ascolta tutti i brani', 'Santa Maria: ouve todas as peças', 'Sainte Marie : écoute les trois pièces', 'Maria: alle Stücke anhören', 'S. Maria: omnia audi'),
 'bookDeep': {'links': [RVM | {'lang': 'es'}, ROS | {'lang': 'es'}, ROSEN | {'lang': 'en'}, RVMLA | {'lang': 'la'}],
  'es': {'title': 'Rosarium Virginis Mariae', 'paras': [
   'San Juan Pablo II firmó esta carta apostólica el 16 de octubre de 2002, al empezar el año veinticinco de su pontificado. Con ella abrió un Año del Rosario, de octubre de 2002 a octubre de 2003.',
   'En la carta recuerda unas palabras suyas de 1978: «El Rosario es mi oración predilecta». Y explica por qué: aunque es una oración mariana, su centro es Cristo.',
   'La idea principal es que rezar el Rosario es contemplar el rostro de Cristo junto con María, que es el mejor modelo de esa contemplación. Por eso la carta llama al Rosario un compendio del Evangelio.',
   'Para que lo sea más plenamente, el Papa propuso cinco misterios nuevos, los misterios de luz, tomados de la vida pública de Jesús: el Bautismo en el Jordán, las bodas de Caná, el anuncio del Reino con la llamada a la conversión, la Transfiguración y la institución de la Eucaristía. Dejó su uso a la libre decisión de cada persona y comunidad.',
   'La carta propone además el Rosario como oración por la paz y como oración que une y fortalece a la familia.',
   'Sigue sirviendo una idea sencilla: el Rosario no es repetir palabras, sino quedarse un rato mirando a Jesús con los ojos de su Madre.',
   'Para un cuarto de hora, lee los primeros números y los que presentan los misterios de luz, gratis en la página del Vaticano.']},
  'en': {'title': 'Rosarium Virginis Mariae', 'paras': [
   'Saint John Paul II signed this apostolic letter on October 16, 2002, at the start of the twenty-fifth year of his pontificate. With it he opened a Year of the Rosary, from October 2002 to October 2003.',
   'In the letter he recalls his own words from 1978, that the Rosary is his favorite prayer, and explains why: though it is a Marian prayer, its center is Christ.',
   'The main idea is that praying the Rosary means contemplating the face of Christ together with Mary, the best model of that contemplation. So the letter calls the Rosary a compendium of the Gospel.',
   'To make it more fully so, the Pope proposed five new mysteries, the luminous mysteries, from Jesus’ public life: the Baptism in the Jordan, the wedding at Cana, the proclamation of the Kingdom with the call to conversion, the Transfiguration and the institution of the Eucharist. He left their use to the free choice of each person and community.',
   'The letter also proposes the Rosary as a prayer for peace and as a prayer that unites and strengthens the family.',
   'One simple idea still helps: the Rosary is not repeating words, but staying a while looking at Jesus with his Mother’s eyes.',
   'For a quarter of an hour, read the first numbers and those presenting the luminous mysteries, free on the Vatican website.']}},
 'namesTitle': {'es': 'Qué significa «María»', 'la': 'Quid significet «Maria»', 'en': 'What “Mary” means', 'it': 'Che cosa significa «Maria»', 'pt': 'O que significa «Maria»', 'fr': 'Ce que signifie « Marie »', 'de': 'Was „Maria“ bedeutet', 'pl': 'Co znaczy „Maryja”', 'tl': 'Ano ang kahulugan ng «Maria»', 'sw': 'Maana ya «Maria»'}}

if __name__ == '__main__':
    build(D)
