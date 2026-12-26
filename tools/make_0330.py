import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 30 de marzo de 2027: martes de la octava de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-30'}
RO = {'label': 'Arthur Roche · «Apostolorum apostola», sobre la fiesta de Santa María Magdalena, 3 de junio de 2016 (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/ccdds/documents/articolo-roche-maddalena_sp.pdf'}
ROEN = {'label': 'Holy See Press Office · Mary Magdalene, apostle of the apostles, June 10, 2016', 'url': 'https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2016/06/10/160610c.html'}

AM = ('Señor Jesús resucitado, / María Magdalena estaba fuera, junto al sepulcro, / llorando. / Se asomó y vio dos ángeles vestidos de blanco, / que le preguntaron: / mujer, ¿por qué lloras? / Ella respondió: / se han llevado a mi Señor / y no sé dónde lo han puesto. // '
      'Se volvió y te vio, / pero no sabía que eras tú. / Pensó que eras el hortelano. / Entonces la llamaste por su nombre: / María. / Y ella te reconoció: / Rabbuní, Maestro. // '
      'No me retengas, le dijiste, / porque todavía no he subido al Padre. / Y la enviaste a anunciar a los discípulos, / y ella corrió a decirles: / he visto al Señor. // '
      'Señor, / llámanos también hoy por nuestro nombre, / para que te reconozcamos / y corramos a anunciarte. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / la misericordia del Señor llena la tierra. // '
      'Esta noche, / antes de dormir, / escucha en silencio cómo Jesús dice tu nombre, / con el mismo amor con que dijo: María. / Y si hoy has llorado, / deja que Él te seque las lágrimas, / como secó las de María junto al sepulcro. // '
      'Santa María Magdalena, / apóstol de los apóstoles, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Risen Lord Jesus, Mary Magdalene was standing outside by the tomb, weeping. She bent down and saw two angels in white, who asked her: woman, why are you weeping? She answered: they have taken away my Lord, and I do not know where they have laid him. She turned and saw you, but did not know it was you. She thought you were the gardener. '
         'Then you called her by name: Mary. And she recognized you: Rabboni, Teacher. Do not hold on to me, you told her, for I have not yet ascended to the Father. And you sent her to the disciples, and she ran to tell them: I have seen the Lord. Lord, call us too by our name today, so that we may recognize you and run to proclaim you. Amen.')

D = {'date': '2027-03-30', 'slug': 'martes-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Martes de Pascua', 'title': 'María, he visto al Señor', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la octava de Pascua · Hch 2,36-41; Sal 33; Jn 20,11-18',
  'virtue': 'Reconocer a Jesús',
  'gesture': 'Hoy llama a alguien por su nombre con cariño.',
  'life': ['El martes de la octava de Pascua, la Iglesia lee el encuentro de Jesús resucitado con María Magdalena. Ella estaba junto al sepulcro, llorando. Se asomó y vio dos ángeles vestidos de blanco, que le preguntaron por qué lloraba. Se han llevado a mi Señor, respondió, y no sé dónde lo han puesto.',
           'Se volvió y vio a Jesús, pero no lo reconoció; pensó que era el hortelano. Jesús la llamó por su nombre: María. Ella se volvió y le dijo en hebreo: Rabbuní, que significa Maestro. Jesús la envió a decir a los discípulos que subía al Padre, y ella fue a anunciarles: he visto al Señor.',
           'Por eso la Iglesia llama a María Magdalena «apóstol de los apóstoles», un título que usaron Rábano Mauro y Santo Tomás de Aquino. En 2016, por deseo del papa Francisco, su memoria del 22 de julio pasó a ser fiesta. San Gregorio Magno escribió que en el paraíso una mujer llevó al hombre a la caída, y desde un sepulcro una mujer anuncia la vida a los hombres.',
           'En la primera lectura, al oír a Pedro, la gente pregunta: ¿qué tenemos que hacer? Pedro responde: convertíos y bautizaos en el nombre de Jesucristo. Aquel día se bautizaron unas tres mil personas.'],
  'facts': ['Jesús llamó a María Magdalena por su nombre.', 'Ella es llamada «apóstol de los apóstoles».', 'Aquel día se bautizaron unas tres mil personas.'],
  'book': {'title': 'Apostolorum apostola', 'author': 'Arthur Roche, 2016', 'quote': '', 'cite': '', 'note': 'El artículo que explica por qué el papa Francisco elevó a fiesta la celebración de Santa María Magdalena, primera testigo de la resurrección.'},
  'sources': [EV, RO],
  'nameNote': '«Rabbuní» es una forma aramea de «rabí», «maestro mío», más cariñosa y respetuosa.'},
 'en': {'name': 'Easter Tuesday', 'title': 'Mary, I have seen the Lord', 'prayer': PR_EN,
  'liturgy': 'Tuesday within the Octave of Easter · Acts 2:36-41; Ps 33; Jn 20:11-18',
  'virtue': 'Recognizing Jesus',
  'gesture': 'Today call someone by name with affection.',
  'life': ['On Tuesday of the Easter octave, the Church reads of the risen Jesus’ meeting with Mary Magdalene. She was by the tomb, weeping. She bent down and saw two angels in white, who asked her why she was weeping. They have taken away my Lord, she answered, and I do not know where they have laid him.',
           'She turned and saw Jesus, but did not recognize him; she thought he was the gardener. Jesus called her by name: Mary. She turned and said to him in Hebrew: Rabboni, which means Teacher. Jesus sent her to tell the disciples that he was ascending to the Father, and she went and announced to them: I have seen the Lord.',
           'That is why the Church calls Mary Magdalene “apostle of the apostles,” a title used by Rabanus Maurus and Saint Thomas Aquinas. In 2016, at Pope Francis’s wish, her memorial on July 22 became a feast. Saint Gregory the Great wrote that in paradise a woman brought ruin to man, and from a tomb a woman announces life to men.',
           'In the first reading, hearing Peter, the people ask: what are we to do? Peter answers: repent and be baptized in the name of Jesus Christ. That day about three thousand people were baptized.'],
  'facts': ['Jesus called Mary Magdalene by her name.', 'She is called “apostle of the apostles.”', 'That day about three thousand people were baptized.'],
  'book': {'title': 'Apostolorum apostola', 'author': 'Arthur Roche, 2016', 'quote': '', 'cite': '', 'note': 'The article explaining why Pope Francis raised the celebration of Saint Mary Magdalene, first witness of the resurrection, to a feast.'},
  'sources': [ROEN],
  'nameNote': '“Rabboni” is an Aramaic form of “rabbi,” “my teacher,” more tender and respectful.'},
 'short': {
  'it': ('Martedì di Pasqua', 'Maria, ho visto il Signore', 'Oggi chiama qualcuno per nome con affetto.', 'Signore, chiamaci per nome perché ti riconosciamo. Amen.', 'Gesù chiama Maria Maddalena per nome.', 'Riconoscere Gesù'),
  'pt': ('Terça-feira de Páscoa', 'Maria, vi o Senhor', 'Hoje chama alguém pelo nome com carinho.', 'Senhor, chama-nos pelo nome para te reconhecermos. Amém.', 'Jesus chama Maria Madalena pelo nome.', 'Reconhecer Jesus'),
  'fr': ('Mardi de Pâques', 'Marie, j’ai vu le Seigneur', 'Aujourd’hui, appelle quelqu’un par son prénom avec tendresse.', 'Seigneur, appelle-nous par notre nom pour que nous te reconnaissions. Amen.', 'Jésus appelle Marie-Madeleine par son nom.', 'Reconnaître Jésus'),
  'de': ('Osterdienstag', 'Maria, ich habe den Herrn gesehen', 'Nenne heute jemanden liebevoll beim Namen.', 'Herr, ruf uns beim Namen, damit wir dich erkennen. Amen.', 'Jesus ruft Maria Magdalena beim Namen.', 'Jesus erkennen'),
  'la': ('Feria III infra octavam Paschae', 'Vidi Dominum', 'Hodie aliquem nomine voca.', 'Domine, voca nos nomine. Amen.', 'Maria! Rabboni!', 'Iesum agnoscere')},
 'bookShort': ('Apostolorum apostola', 'Arthur Roche'),
 'namesTitle': {'es': 'Qué significa «Rabbuní»', 'la': 'Quid significet «Rabboni»', 'en': 'What “Rabboni” means', 'it': 'Che cosa significa «Rabbunì»', 'pt': 'O que significa «Rabôni»', 'fr': 'Ce que signifie « Rabbouni »', 'de': 'Was „Rabbuni“ bedeutet', 'pl': 'Co znaczy „Rabbuni”', 'tl': 'Ano ang kahulugan ng «Rabboni»', 'sw': 'Maana ya «Raboni»'},
 'names': {'la': 'Rabboni', 'es': 'Rabbuní', 'it': 'Rabbunì', 'pt': 'Rabôni', 'fr': 'Rabbouni', 'en': 'Rabboni', 'de': 'Rabbuni', 'pl': 'Rabbuni', 'tl': 'Rabboni', 'sw': 'Raboni'},
 'feast': k('Martes de la octava de Pascua, 30 de marzo de 2027', 'Easter Tuesday, March 30, 2027', 'Martedì di Pasqua, 30 marzo 2027', 'Terça-feira de Páscoa, 30 de março de 2027', 'Mardi de Pâques, 30 mars 2027', 'Osterdienstag, 30. März 2027', 'Feria III infra octavam Paschae'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2296, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el huerto del sepulcro', 'Jesús llama a María por su nombre.'), ('en', 'Jerusalem, the garden of the tomb', 'Jesus calls Mary by name.'), ('it', 'Gerusalemme, il giardino', 'Maria!'), ('pt', 'Jerusalém, o jardim', 'Maria!'), ('fr', 'Jérusalem, le jardin', 'Marie !'), ('de', 'Jerusalem, der Garten', 'Maria!'), ('la', 'Hierosolyma, hortus', 'Maria!')]}},
  {'lat': 32.8250, 'lon': 35.5170, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Magdala, Galilea', 'El pueblo de María Magdalena, junto al lago.'), ('en', 'Magdala, Galilee', 'Mary Magdalene’s town, by the lake.'), ('it', 'Magdala', 'Il paese di Maria.'), ('pt', 'Magdala', 'A terra de Maria.'), ('fr', 'Magdala', 'La ville de Marie.'), ('de', 'Magdala', 'Marias Heimatort.'), ('la', 'Magdala', 'Patria Mariae.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del martes de Pascua', 'lead': '«Maria Magdalene et altera Maria», el motete de Francisco Guerrero sobre las mujeres que van al sepulcro; el canto de Taizé «Surrexit Christus», y «I know that my Redeemer liveth», del Mesías de Händel: yo sé que mi Redentor vive.'},
                'en': {'title': 'Music for Easter Tuesday', 'lead': '“Maria Magdalene et altera Maria,” Francisco Guerrero’s motet on the women going to the tomb; the Taizé chant “Surrexit Christus”; and “I know that my Redeemer liveth,” from Handel’s Messiah.'}},
 'hymns': [
  {'title': 'Maria Magdalene · Guerrero', 'lang': 'la', 'sub': k('Motete pascual a seis voces', 'Easter motet for six voices', 'Mottetto pasquale', 'Moteto pascal', 'Motet pascal', 'Ostermotette', 'Motetum'),
   'note': k('«María Magdalena y la otra María fueron muy de mañana al sepulcro»: la polifonía española del Siglo de Oro canta la mañana de Pascua.', '“Mary Magdalene and the other Mary went very early to the tomb”: Spanish Golden Age polyphony sings Easter morning.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=ctkLLt0TmhE')]},
  {'title': 'Surrexit Christus · Taizé', 'lang': 'la', 'sub': k('Canto de la comunidad de Taizé', 'Chant of the Taizé community', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Cantus Taizé'),
   'note': k('«Cristo ha resucitado, aleluya; cantad al Señor, aleluya»: un canto sencillo para repetir todo el día.', '“Christ is risen, alleluia; sing to the Lord, alleluia”: a simple chant to repeat all day.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=ZywXuMyYnkw')]},
  {'title': 'I know that my Redeemer liveth · Händel', 'lang': 'en', 'sub': k('El Mesías: Job 19 y 1 Corintios 15', 'Messiah: Job 19 and 1 Corinthians 15', 'Il Messia', 'O Messias', 'Le Messie', 'Der Messias', 'Messias'),
   'note': k('«Yo sé que mi Redentor vive»: la confianza de Job, cumplida en la mañana de Pascua.', '“I know that my Redeemer liveth”: Job’s trust, fulfilled on Easter morning.', '', '', '', '', ''),
   'listen': [listen('Choir of New College, Oxford', 'choir', 'https://www.youtube.com/watch?v=4Q0qho_hKEg')]}],
 'playlistLabel': k('Martes de Pascua: escucha las tres piezas seguidas', 'Easter Tuesday: play all three pieces', 'Martedì di Pasqua: ascolta tutti i brani', 'Terça-feira de Páscoa: ouve todas as peças', 'Mardi de Pâques : écoute les trois pièces', 'Osterdienstag: alle Stücke anhören', 'Feria III Paschae: omnia audi'),
 'bookDeep': {'links': [RO | {'lang': 'es'}, ROEN | {'lang': 'en'}],
  'es': {'title': 'María Magdalena, apóstol de los apóstoles', 'paras': [
   'El 3 de junio de 2016, solemnidad del Sagrado Corazón, la Congregación para el Culto Divino publicó un decreto: por deseo expreso del papa Francisco, la celebración de Santa María Magdalena, el 22 de julio, pasaba de memoria obligatoria a fiesta, como la de los apóstoles.',
   'Para explicar la decisión, el arzobispo Arthur Roche, entonces secretario de la Congregación, escribió un artículo titulado «Apostolorum apostola», apóstol de los apóstoles.',
   'Roche recuerda que María Magdalena fue la primera testigo, «prima testis», de la resurrección del Señor: estuvo al pie de la cruz, fue al sepulcro de madrugada y fue la primera a quien Jesús resucitado se mostró y envió.',
   'El título de apóstol de los apóstoles lo usaron Rábano Mauro y Santo Tomás de Aquino: ella anunció a los apóstoles la resurrección, y ellos la anunciaron al mundo.',
   'Cita también a San Gregorio Magno, que comparó dos huertos: en el paraíso, una mujer llevó al hombre a la caída; desde un sepulcro, una mujer anuncia la vida a los hombres.',
   'El texto ayuda a ver la dignidad de la mujer en la Iglesia y la misión de todo cristiano: como María, ser testigo de que Jesús vive.',
   'El artículo está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Mary Magdalene, apostle of the apostles', 'paras': [
   'On June 3, 2016, the solemnity of the Sacred Heart, the Congregation for Divine Worship published a decree: at the express wish of Pope Francis, the celebration of Saint Mary Magdalene on July 22 was raised from an obligatory memorial to a feast, like those of the apostles.',
   'To explain the decision, Archbishop Arthur Roche, then secretary of the Congregation, wrote an article titled “Apostolorum apostola,” apostle of the apostles.',
   'Roche recalls that Mary Magdalene was the first witness, “prima testis,” of the Lord’s resurrection: she stood at the foot of the cross, went to the tomb at dawn, and was the first to whom the risen Jesus showed himself and whom he sent.',
   'The title apostle of the apostles was used by Rabanus Maurus and Saint Thomas Aquinas: she announced the resurrection to the apostles, and they announced it to the world.',
   'He also quotes Saint Gregory the Great, who compared two gardens: in paradise a woman brought ruin to man; from a tomb a woman announces life to men.',
   'The text helps us see the dignity of women in the Church and the mission of every Christian: like Mary, to be a witness that Jesus lives.',
   'The Spanish article is free on the Vatican website, and the Holy See Press Office has an English summary.']}}}

if __name__ == '__main__':
    build(D)
