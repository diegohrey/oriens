import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 30 de mayo de 2027: Santísimo Cuerpo y Sangre de Cristo', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-30'}
VN = {'label': 'Vatican News · Santos del 30 de mayo: San Fernando, rey de Castilla', 'url': 'https://www.vaticannews.va/es/santos/05/30.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 1322-1419: El sacramento de la Eucaristía (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p2s2c1a3_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 1322-1419: The Sacrament of the Eucharist (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_two/section_two/chapter_one/article_3.html'}

AM = ('Señor Jesús, / hoy, el primer día de los Ázimos, / tus discípulos te preguntaron: / ¿dónde quieres que vayamos a prepararte la cena de Pascua? / Y mientras cenaban, / tomaste pan, / pronunciaste la bendición, / lo partiste y se lo diste diciendo: / tomad, esto es mi cuerpo. / Luego tomaste el cáliz, / diste gracias, / se lo diste y todos bebieron. / Y les dijiste: / esta es mi sangre, / sangre de la alianza, / derramada por muchos. // '
      'Señor Jesús, / te adoro presente en la Eucaristía. / Gracias por quedarte con nosotros / en cada sagrario del mundo. / Que hoy te reciba con fe / y te lleve a los que no te conocen, / a los enfermos, / a los solos / y a los que tienen hambre de ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / alzaré la copa de la salvación, / invocando el nombre del Señor. // '
      'Hoy celebramos el Cuerpo y la Sangre de Cristo: / Jesús se queda con nosotros en la Eucaristía. / En muchos pueblos lo llevan hoy por las calles / en procesión. / Recordamos también a San Fernando, / rey de Castilla, / que fue justo con su pueblo y construyó catedrales. // '
      'Esta noche, / antes de dormir, / haz una comunión espiritual. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today, on the first day of the Feast of Unleavened Bread, your disciples asked you: where do you want us to go and prepare for you to eat the Passover? And while they were eating, you took bread, said the blessing, broke it, gave it to them, and said: take it; this is my body. Then you took a cup, gave thanks, and gave it to them, and they all drank from it. And you said to them: this is my blood of the covenant, which will be shed for many. '
         'Lord Jesus, I adore you present in the Eucharist. Thank you for staying with us in every tabernacle in the world. May I receive you today with faith and carry you to those who do not know you, to the sick, to the lonely and to those who hunger for you. Amen.')

D = {'date': '2027-05-30', 'slug': 'corpus-christi', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Santísimo Cuerpo y Sangre de Cristo', 'title': 'Esto es mi cuerpo', 'am': AM, 'pm': PM,
  'liturgy': 'Corpus Christi · Éx 24,3-8; Sal 115; Heb 9,11-15; Mc 14,12-16.22-26',
  'virtue': 'Adoración',
  'gesture': 'Hoy visita a Jesús en el sagrario, aunque sea cinco minutos.',
  'life': ['La solemnidad del Cuerpo y la Sangre de Cristo, o Corpus Christi, celebra que Jesús se quedó con nosotros en la Eucaristía. En Colombia se celebra el domingo después de la Santísima Trinidad, y en muchos lugares se hace una procesión con el Santísimo por las calles.',
           'La fiesta nació en el siglo XIII en Lieja, en la actual Bélgica, por la devoción de Santa Juliana de Cornillon. En 1264 el papa Urbano IV la extendió a toda la Iglesia, y pidió a Santo Tomás de Aquino que escribiera los textos y los himnos de la misa y del oficio.',
           'El Evangelio de hoy cuenta la Última Cena: Jesús toma el pan y dice «esto es mi cuerpo», toma el cáliz y dice «esta es mi sangre de la alianza». La carta a los Hebreos explica que Cristo es el sacerdote de la nueva alianza, sellada con su propia sangre.',
           'Este año, el 30 de mayo recuerda también a San Fernando III, rey de Castilla y de León, que gobernó con justicia, impulsó la catedral de Burgos y la Universidad de Salamanca, y partió a la casa del Padre en Sevilla en 1252.'],
  'facts': ['La fiesta nació en Lieja en el siglo XIII.', 'Santo Tomás de Aquino escribió sus himnos.', 'En Colombia se celebra el domingo después de la Trinidad.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: El sacramento de la Eucaristía', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'La comunión acrecienta nuestra unión con Cristo.', 'cite': 'Catecismo de la Iglesia Católica, 1391', 'note': 'Las páginas del Catecismo sobre la Eucaristía, fuente y cumbre de la vida cristiana.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Corpus Christi, en latín: el Cuerpo de Cristo.'},
 'en': {'name': 'The Most Holy Body and Blood of Christ', 'title': 'This is my body', 'prayer': PR_EN,
  'liturgy': 'Corpus Christi · Ex 24:3-8; Ps 116; Heb 9:11-15; Mk 14:12-16, 22-26',
  'virtue': 'Adoration',
  'gesture': 'Today visit Jesus in the tabernacle, even for five minutes.',
  'life': ['The solemnity of the Body and Blood of Christ, or Corpus Christi, celebrates that Jesus stayed with us in the Eucharist. In Colombia it is celebrated on the Sunday after the Most Holy Trinity, and in many places the Blessed Sacrament is carried in procession through the streets.',
           'The feast was born in the thirteenth century in Liège, in today’s Belgium, through the devotion of Saint Juliana of Cornillon. In 1264 Pope Urban IV extended it to the whole Church, and asked Saint Thomas Aquinas to write the texts and hymns of the Mass and Office.',
           'Today’s Gospel tells of the Last Supper: Jesus takes bread and says “this is my body,” takes the cup and says “this is my blood of the covenant.” The Letter to the Hebrews explains that Christ is the priest of the new covenant, sealed with his own blood.',
           'This year May 30 also remembers Saint Ferdinand III, king of Castile and León, who ruled with justice, promoted Burgos Cathedral and the University of Salamanca, and went home to the Father in Seville in 1252.'],
  'facts': ['The feast was born in Liège in the thirteenth century.', 'Saint Thomas Aquinas wrote its hymns.', 'In Colombia it is celebrated on the Sunday after Trinity.'],
  'book': {'title': 'Catechism of the Catholic Church: The Sacrament of the Eucharist', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s pages on the Eucharist, source and summit of the Christian life.'},
  'sources': [CCEN],
  'nameNote': 'Corpus Christi is Latin for the Body of Christ.'},
 'short': {
  'it': ('Santissimo Corpo e Sangue di Cristo', 'Questo è il mio corpo', 'Oggi visita Gesù nel tabernacolo.', 'Gesù, ti adoro nell’Eucaristia. Amen.', 'Nata a Liegi nel secolo XIII.', 'Adorazione'),
  'pt': ('Santíssimo Corpo e Sangue de Cristo', 'Isto é o meu corpo', 'Hoje visita Jesus no sacrário.', 'Jesus, eu te adoro na Eucaristia. Amém.', 'Nasceu em Liège no século XIII.', 'Adoração'),
  'fr': ('Saint-Sacrement du Corps et du Sang du Christ', 'Ceci est mon corps', 'Aujourd’hui, rends visite à Jésus au tabernacle.', 'Jésus, je t’adore dans l’Eucharistie. Amen.', 'Née à Liège au XIIIe siècle.', 'Adoration'),
  'de': ('Fronleichnam', 'Das ist mein Leib', 'Besuche heute Jesus im Tabernakel.', 'Jesus, ich bete dich an in der Eucharistie. Amen.', 'Entstanden in Lüttich im 13. Jahrhundert.', 'Anbetung'),
  'la': ('Sanctissimum Corpus et Sanguis Christi', 'Hoc est corpus meum', 'Hodie Iesum in tabernaculo visita.', 'Iesu, te adoro in Eucharistia. Amen.', 'Leodii orta.', 'Adoratio')},
 'bookShort': ('Catechismus: de Eucharistia', 'Catechismus Catholicae Ecclesiae'),
 'namesTitle': {'es': 'Qué significa «Eucaristía»', 'la': 'Quid significet «Eucharistia»', 'en': 'What “Eucharist” means', 'it': 'Che cosa significa «Eucaristia»', 'pt': 'O que significa «Eucaristia»', 'fr': 'Ce que signifie « Eucharistie »', 'de': 'Was „Eucharistie“ bedeutet', 'pl': 'Co znaczy „Eucharystia”', 'tl': 'Ano ang kahulugan ng «Eukaristiya»', 'sw': 'Maana ya «Ekaristi»'},
 'names': {'la': 'Eucharistia', 'es': 'Eucaristía', 'it': 'Eucaristia', 'pt': 'Eucaristia', 'fr': 'Eucharistie', 'en': 'Eucharist', 'de': 'Eucharistie', 'pl': 'Eucharystia', 'tl': 'Eukaristiya', 'sw': 'Ekaristi'},
 'feast': k('Domingo después de la Santísima Trinidad, 30 de mayo de 2027', 'Sunday after Trinity, May 30, 2027', 'Domenica dopo la Trinità, 30 maggio 2027', 'Domingo depois da Trindade, 30 de maio de 2027', 'Dimanche après la Trinité, 30 mai 2027', 'Sonntag nach Dreifaltigkeit, 30. Mai 2027', 'Dominica post Trinitatem'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2294, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Cenáculo', 'Donde Jesús instituyó la Eucaristía.'), ('en', 'Jerusalem, the Upper Room', 'Where Jesus instituted the Eucharist.'), ('it', 'Gerusalemme, Cenacolo', 'L’Ultima Cena.'), ('pt', 'Jerusalém, Cenáculo', 'A Última Ceia.'), ('fr', 'Jérusalem, Cénacle', 'La Cène.'), ('de', 'Jerusalem, Abendmahlssaal', 'Das Letzte Abendmahl.'), ('la', 'Hierusalem, Cenaculum', 'Cena Domini.')]}},
  {'lat': 50.6326, 'lon': 5.5797, 'year': '1246', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lieja, Bélgica', 'Donde nació la fiesta del Corpus.'), ('en', 'Liège, Belgium', 'Where the feast of Corpus Christi was born.'), ('it', 'Liegi', 'Nascita della festa.'), ('pt', 'Liège', 'Nasceu a festa.'), ('fr', 'Liège', 'Naissance de la fête.'), ('de', 'Lüttich', 'Ursprung des Festes.'), ('la', 'Leodium', 'Festi origo.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Corpus Christi', 'lead': '«Pange lingua», el himno que Santo Tomás de Aquino escribió para esta fiesta y que acompaña las procesiones; el «Ave verum corpus» de Mozart, «salve, verdadero cuerpo nacido de María», y «O sacrum convivium», de Tallis, «oh sagrado banquete».'},
                'en': {'title': 'Music for Corpus Christi', 'lead': '“Pange lingua,” the hymn Saint Thomas Aquinas wrote for this feast, which accompanies the processions; Mozart’s “Ave verum corpus,” “hail, true body born of Mary”; and Tallis’s “O sacrum convivium,” “O sacred banquet.”'}},
 'hymns': [
  {'title': 'Pange lingua', 'lang': 'la', 'sub': k('Himno de Santo Tomás de Aquino', 'Hymn of Saint Thomas Aquinas', 'Inno di san Tommaso d’Aquino', 'Hino de São Tomás de Aquino', 'Hymne de saint Thomas d’Aquin', 'Hymnus des hl. Thomas von Aquin', 'Hymnus'),
   'note': k('«Canta, lengua, el misterio del cuerpo glorioso»: el himno de las procesiones del Corpus.', '“Sing, my tongue, the mystery of the glorious body”: the hymn of the Corpus Christi processions.', '', '', '', '', ''),
   'listen': [listen('Voces para la Paz', 'choir', 'https://www.youtube.com/watch?v=7AFr720M4dU')]},
  {'title': 'Ave verum corpus · Mozart', 'lang': 'la', 'sub': k('Motete eucarístico', 'Eucharistic motet', 'Mottetto eucaristico', 'Moteto eucarístico', 'Motet eucharistique', 'Eucharistische Motette', 'Motettum'),
   'note': k('«Salve, verdadero cuerpo, nacido de María Virgen»: escrito por Mozart para la fiesta del Corpus.', '“Hail, true body, born of the Virgin Mary”: written by Mozart for the feast of Corpus Christi.', '', '', '', '', ''),
   'listen': [listen('Niños Cantores de Viena', 'choir', 'https://www.youtube.com/watch?v=spZ9FufCQT0')]},
  {'title': 'O sacrum convivium · Tallis', 'lang': 'la', 'sub': k('Antífona del Corpus', 'Corpus Christi antiphon', 'Antifona del Corpus Domini', 'Antífona do Corpo de Deus', 'Antienne de la Fête-Dieu', 'Antiphon zu Fronleichnam', 'Antiphona'),
   'note': k('«Oh sagrado banquete, en que Cristo es nuestra comida»: la antífona de Santo Tomás para las Vísperas de hoy.', '“O sacred banquet, in which Christ is received”: Saint Thomas’s antiphon for today’s Vespers.', '', '', '', '', ''),
   'listen': [listen('Choir of the Basilica of the National Shrine', 'polyphony', 'https://www.youtube.com/watch?v=1Lwc_dvODxA')]}],
 'playlistLabel': k('Corpus Christi: escucha las tres piezas seguidas', 'Corpus Christi: play all three pieces', 'Corpus Domini: ascolta tutti i brani', 'Corpo de Deus: ouve todas as peças', 'Fête-Dieu : écoute les trois pièces', 'Fronleichnam: alle Stücke anhören', 'Corpus Christi: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: El sacramento de la Eucaristía', 'paras': [
   'Los números 1322 a 1419 del Catecismo explican el sacramento de la Eucaristía, el centro de la vida de la Iglesia.',
   'El número 1324, citando al Concilio, dice que la Eucaristía es fuente y culmen de toda la vida cristiana, y que en ella se resume toda nuestra fe.',
   'Después explica los nombres del sacramento, como Cena del Señor, fracción del pan, santo sacrificio o santa misa, y lo que cada uno muestra.',
   'Cuenta la Eucaristía en la historia de la salvación: el pan y el vino, la institución en la Última Cena y el mandato de Jesús de hacerlo en memoria suya.',
   'Explica la celebración de la misa a lo largo de los siglos, y la Eucaristía como acción de gracias, memorial del sacrificio de Cristo y presencia real del Señor bajo las especies.',
   'El número 1391 enseña que la comunión acrecienta nuestra unión con Cristo, y el final habla de la Eucaristía como anticipo de la gloria del cielo.',
   'El texto está gratis en la página del Vaticano y se lee en una hora, por partes.']},
  'en': {'title': 'Catechism of the Catholic Church: The Sacrament of the Eucharist', 'paras': [
   'Numbers 1322 to 1419 of the Catechism explain the sacrament of the Eucharist, the center of the Church’s life.',
   'Number 1324, quoting the Council, says that the Eucharist is the source and summit of the whole Christian life, and that our whole faith is summed up in it.',
   'Then it explains the names of the sacrament, such as the Lord’s Supper, the breaking of bread, the holy sacrifice or holy Mass, and what each one shows.',
   'It tells of the Eucharist in salvation history: bread and wine, the institution at the Last Supper and Jesus’ command to do it in his memory.',
   'It explains the celebration of Mass through the centuries, and the Eucharist as thanksgiving, memorial of Christ’s sacrifice and real presence of the Lord under the species.',
   'Number 1391 teaches that communion increases our union with Christ, and the end speaks of the Eucharist as a foretaste of the glory of heaven.',
   'The text is free on the Vatican website and takes an hour to read, in parts.']}}}

if __name__ == '__main__':
    build(D)
