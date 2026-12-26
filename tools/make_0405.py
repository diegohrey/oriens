import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 5 de abril de 2027: Anunciación del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-05'}
RM = {'label': 'Juan Pablo II · Redemptoris Mater, sobre la Virgen María en la vida de la Iglesia peregrina, 25 de marzo de 1987 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_25031987_redemptoris-mater.html'}
RMEN = {'label': 'John Paul II · Redemptoris Mater, on the Blessed Virgin Mary in the life of the pilgrim Church, March 25, 1987 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/encyclicals/documents/hf_jp-ii_enc_25031987_redemptoris-mater.html'}

AM = ('Señor Dios nuestro, / hoy celebramos la Anunciación. / El ángel Gabriel fue enviado por Dios / a una ciudad de Galilea llamada Nazaret, / a una virgen desposada con un hombre llamado José. / La virgen se llamaba María. // '
      'El ángel entró y le dijo: / alégrate, llena de gracia, / el Señor está contigo. / Ella se turbó, / y el ángel le dijo: / no temas, María, / porque has hallado gracia ante Dios. / Concebirás y darás a luz un hijo, / y le pondrás por nombre Jesús. // '
      'María preguntó: / ¿cómo será eso? / Y el ángel respondió: / el Espíritu Santo vendrá sobre ti, / porque para Dios nada hay imposible. // '
      'Entonces María dijo: / aquí está la esclava del Señor, / hágase en mí según tu palabra. // '
      'Señor, / que también nosotros te digamos hoy que sí. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / aquí estoy, Señor, / para hacer tu voluntad. // '
      'Esta noche, / antes de dormir, / reza con María el Regina Caeli, / que en el tiempo de Pascua ocupa el lugar del Ángelus: / Reina del cielo, alégrate, aleluya, / porque el que mereciste llevar en tu seno / ha resucitado, según su palabra, aleluya. // '
      'Y pon en manos de la Virgen / tus sí de cada día, / los fáciles y los difíciles. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord our God, today we celebrate the Annunciation. The angel Gabriel was sent by God to a town of Galilee called Nazareth, to a virgin betrothed to a man named Joseph. The virgin’s name was Mary. The angel came to her and said: rejoice, full of grace, the Lord is with you. She was troubled, and the angel said to her: do not be afraid, Mary, for you have found favor with God. '
         'You will conceive and bear a son, and you shall name him Jesus. Mary asked: how can this be? And the angel answered: the Holy Spirit will come upon you, for nothing is impossible with God. Then Mary said: behold the handmaid of the Lord, be it done to me according to your word. Lord, may we too say yes to you today. Amen.')

D = {'date': '2027-04-05', 'slug': 'anunciacion-del-senor', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Anunciación del Señor', 'title': 'Hágase en mí según tu palabra', 'am': AM, 'pm': PM,
  'liturgy': 'Solemnidad de la Anunciación del Señor · Is 7,10-14; 8,10; Sal 39; Heb 10,4-10; Lc 1,26-38',
  'virtue': 'Disponibilidad',
  'gesture': 'Hoy di que sí, con alegría, a algo que te piden.',
  'life': ['La Anunciación se celebra normalmente el 25 de marzo, nueve meses antes de Navidad. Cuando ese día cae en la Semana Santa o en la octava de Pascua, se traslada al lunes después del segundo domingo de Pascua. En 2027 el 25 de marzo fue Jueves Santo, y por eso la Iglesia la celebra hoy, 5 de abril.',
           'San Lucas cuenta que el ángel Gabriel fue enviado a Nazaret, a una virgen llamada María, desposada con José. Le dijo: alégrate, llena de gracia, el Señor está contigo. Le anunció que concebiría por obra del Espíritu Santo y daría a luz un hijo, al que llamaría Jesús. Y María respondió: aquí está la esclava del Señor, hágase en mí según tu palabra.',
           'La primera lectura es la profecía de Isaías: la virgen concebirá y dará a luz un hijo, y le pondrá por nombre Emmanuel, Dios con nosotros. La segunda pone en labios de Cristo, al entrar en el mundo, las palabras del salmo: aquí estoy, oh Dios, para hacer tu voluntad. El sí de María y el sí del Hijo se encuentran en este día.',
           'En Nazaret, la Basílica de la Anunciación guarda la gruta que la tradición venera como la casa de María. En el altar se lee una inscripción en latín: «Verbum caro hic factum est», aquí el Verbo se hizo carne. Por este misterio la Iglesia reza el Ángelus tres veces al día; en el tiempo de Pascua lo reemplaza el Regina Caeli.'],
  'facts': ['La Anunciación se celebra nueve meses antes de Navidad.', 'En 2027 se traslada al 5 de abril porque el 25 de marzo fue Jueves Santo.', 'En la gruta de Nazaret se lee «Verbum caro hic factum est»: aquí el Verbo se hizo carne.'],
  'book': {'title': 'Redemptoris Mater', 'author': 'Juan Pablo II, 1987', 'quote': 'Cuando Dios revela hay que prestarle «la obediencia de la fe».', 'cite': 'Redemptoris Mater, 13', 'note': 'La encíclica de San Juan Pablo II sobre la Virgen María, publicada precisamente en la fiesta de la Anunciación.'},
  'sources': [EV, RM],
  'nameNote': 'Emmanuel es una palabra hebrea: «Dios con nosotros». San Mateo la cita para anunciar el nacimiento de Jesús.'},
 'en': {'name': 'Annunciation of the Lord', 'title': 'Be it done to me according to your word', 'prayer': PR_EN,
  'liturgy': 'Solemnity of the Annunciation of the Lord · Is 7:10-14; 8:10; Ps 40; Heb 10:4-10; Lk 1:26-38',
  'virtue': 'Availability',
  'gesture': 'Today say yes, gladly, to something you are asked.',
  'life': ['The Annunciation is normally celebrated on March 25, nine months before Christmas. When that day falls in Holy Week or the Easter octave, it is moved to the Monday after the Second Sunday of Easter. In 2027 March 25 was Holy Thursday, so the Church celebrates it today, April 5.',
           'Saint Luke tells that the angel Gabriel was sent to Nazareth, to a virgin named Mary, betrothed to Joseph. He said to her: rejoice, full of grace, the Lord is with you. He announced that she would conceive by the Holy Spirit and bear a son, whom she would name Jesus. And Mary answered: behold the handmaid of the Lord, be it done to me according to your word.',
           'The first reading is Isaiah’s prophecy: the virgin shall conceive and bear a son, and shall name him Emmanuel, God with us. The second places on Christ’s lips, as he comes into the world, the words of the psalm: here I am, O God, to do your will. Mary’s yes and the Son’s yes meet on this day.',
           'In Nazareth, the Basilica of the Annunciation keeps the grotto tradition venerates as Mary’s house. On the altar a Latin inscription reads: “Verbum caro hic factum est,” here the Word was made flesh. Because of this mystery the Church prays the Angelus three times a day; in Eastertide the Regina Caeli takes its place.'],
  'facts': ['The Annunciation is celebrated nine months before Christmas.', 'In 2027 it moves to April 5 because March 25 was Holy Thursday.', 'In the grotto of Nazareth one reads “Verbum caro hic factum est”: here the Word was made flesh.'],
  'book': {'title': 'Redemptoris Mater', 'author': 'John Paul II, 1987', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s encyclical on the Virgin Mary, published on the very feast of the Annunciation.'},
  'sources': [RMEN],
  'nameNote': 'Emmanuel is a Hebrew word: “God with us.” Saint Matthew quotes it to announce the birth of Jesus.'},
 'short': {
  'it': ('Annunciazione del Signore', 'Avvenga per me secondo la tua parola', 'Oggi di’ di sì, con gioia, a qualcosa che ti chiedono.', 'Ecco la serva del Signore: avvenga per me secondo la tua parola. Amen.', 'Si celebra nove mesi prima di Natale.', 'Disponibilità'),
  'pt': ('Anunciação do Senhor', 'Faça-se em mim segundo a tua palavra', 'Hoje diz sim, com alegria, a algo que te pedem.', 'Eis a serva do Senhor: faça-se em mim segundo a tua palavra. Amém.', 'Celebra-se nove meses antes do Natal.', 'Disponibilidade'),
  'fr': ('Annonciation du Seigneur', 'Qu’il me soit fait selon ta parole', 'Aujourd’hui, dis oui, avec joie, à ce qu’on te demande.', 'Voici la servante du Seigneur : qu’il me soit fait selon ta parole. Amen.', 'On la fête neuf mois avant Noël.', 'Disponibilité'),
  'de': ('Verkündigung des Herrn', 'Mir geschehe nach deinem Wort', 'Sag heute freudig Ja zu etwas, worum man dich bittet.', 'Siehe, ich bin die Magd des Herrn; mir geschehe nach deinem Wort. Amen.', 'Man feiert sie neun Monate vor Weihnachten.', 'Bereitschaft'),
  'la': ('In Annuntiatione Domini', 'Fiat mihi secundum verbum tuum', 'Hodie libenter assentire.', 'Ecce ancilla Domini: fiat mihi secundum verbum tuum. Amen.', 'Novem mensibus ante Nativitatem.', 'Promptitudo')},
 'bookShort': ('Redemptoris Mater', 'Ioannes Paulus II'),
 'namesTitle': {'es': 'Qué significa «Emmanuel»', 'la': 'Quid significet «Emmanuel»', 'en': 'What “Emmanuel” means', 'it': 'Che cosa significa «Emmanuele»', 'pt': 'O que significa «Emanuel»', 'fr': 'Ce que signifie « Emmanuel »', 'de': 'Was „Immanuel“ bedeutet', 'pl': 'Co znaczy „Emmanuel”', 'tl': 'Ano ang kahulugan ng «Emmanuel»', 'sw': 'Maana ya «Imanueli»'},
 'names': {'la': 'Emmanuel', 'es': 'Emmanuel', 'it': 'Emmanuele', 'pt': 'Emanuel', 'fr': 'Emmanuel', 'en': 'Emmanuel', 'de': 'Immanuel', 'pl': 'Emmanuel', 'tl': 'Emmanuel', 'sw': 'Imanueli'},
 'feast': k('Solemnidad de la Anunciación del Señor, trasladada al 5 de abril de 2027', 'Solemnity of the Annunciation of the Lord, moved to April 5, 2027', 'Annunciazione del Signore, 5 aprile 2027', 'Anunciação do Senhor, 5 de abril de 2027', 'Annonciation du Seigneur, 5 avril 2027', 'Verkündigung des Herrn, 5. April 2027', 'In Annuntiatione Domini'),
 'places': [
  {'lat': 32.7021, 'lon': 35.2978, 'year': '0', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nazaret', 'El ángel Gabriel anuncia a María.'), ('en', 'Nazareth', 'The angel Gabriel announces to Mary.'), ('it', 'Nazaret', 'L’angelo Gabriele annuncia a Maria.'), ('pt', 'Nazaré', 'O anjo Gabriel anuncia a Maria.'), ('fr', 'Nazareth', 'L’ange Gabriel annonce à Marie.'), ('de', 'Nazaret', 'Der Engel Gabriel verkündet Maria.'), ('la', 'Nazareth', 'Angelus Gabriel Mariae nuntiat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Anunciación', 'lead': 'El ofertorio gregoriano «Ave Maria», con las palabras del ángel; «Ne timeas, Maria», «no temas, María», de Tomás Luis de Victoria, y «Bogoroditse Devo», el saludo del ángel en eslavo antiguo, en las Vísperas de Rajmáninov.'},
                'en': {'title': 'Music for the Annunciation', 'lead': 'The Gregorian offertory “Ave Maria,” with the angel’s words; Tomás Luis de Victoria’s “Ne timeas, Maria,” “do not be afraid, Mary”; and “Bogoroditse Devo,” the angel’s greeting in Church Slavonic, from Rachmaninoff’s Vespers.'}},
 'hymns': [
  {'title': 'Ave Maria, ofertorio gregoriano', 'lang': 'la', 'sub': k('Ofertorio de la misa de la Anunciación', 'Offertory of the Annunciation Mass', 'Offertorio dell’Annunciazione', 'Ofertório da Anunciação', 'Offertoire de l’Annonciation', 'Offertorium der Verkündigung', 'Offertorium'),
   'note': k('El saludo de Gabriel cantado tal como lo canta la Iglesia en este día.', 'Gabriel’s greeting sung as the Church sings it on this day.', '', '', '', '', ''),
   'listen': [listen('Catholic Chants TV', 'chant', 'https://www.youtube.com/watch?v=bhtgUzrU5A4')]},
  {'title': 'Ne timeas, Maria · Victoria', 'lang': 'la', 'sub': k('Motete para la Anunciación', 'Motet for the Annunciation', 'Mottetto per l’Annunciazione', 'Moteto para a Anunciação', 'Motet pour l’Annonciation', 'Motette zur Verkündigung', 'Motettum'),
   'note': k('«No temas, María, has hallado gracia ante Dios»: el abulense pone música a las palabras del ángel.', '“Do not be afraid, Mary, you have found favor with God”: the Spanish master sets the angel’s words.', '', '', '', '', ''),
   'listen': [listen('Polyphonia', 'polyphony', 'https://www.youtube.com/watch?v=J8Fz3SRjj2k')]},
  {'title': 'Bogoroditse Devo · Rajmáninov', 'lang': 'cu', 'sub': k('Vísperas, op. 37', 'All-Night Vigil, Op. 37', 'Vespri, op. 37', 'Vésperas, op. 37', 'Vêpres, op. 37', 'Vesper, op. 37', 'Vesperae'),
   'note': k('«Virgen Madre de Dios, alégrate»: el Ave María de las Iglesias de Oriente.', '“Rejoice, Virgin Mother of God”: the Hail Mary of the Eastern Churches.', '', '', '', '', ''),
   'listen': [listen('Tenebrae', 'eastern', 'https://www.youtube.com/watch?v=Gi0V367U2QA')]}],
 'playlistLabel': k('Anunciación: escucha las tres piezas seguidas', 'Annunciation: play all three pieces', 'Annunciazione: ascolta tutti i brani', 'Anunciação: ouve todas as peças', 'Annonciation : écoute les trois pièces', 'Verkündigung: alle Stücke anhören', 'Annuntiatio: omnia audi'),
 'bookDeep': {'links': [RM | {'lang': 'es'}, RMEN | {'lang': 'en'}],
  'es': {'title': 'Redemptoris Mater', 'paras': [
   'San Juan Pablo II firmó la encíclica Redemptoris Mater el 25 de marzo de 1987, fiesta de la Anunciación. Con ella anunció un Año Mariano, en preparación al tercer milenio del nacimiento de Cristo.',
   'La primera parte, María en el misterio de Cristo, empieza con el saludo del ángel: llena de gracia. El Papa explica que esa gracia es una elección y un don del Padre, para que María fuera la madre del Hijo.',
   'Después medita la respuesta de María. Cuando Dios revela, hay que prestarle la obediencia de la fe, y eso hace María en Nazaret: se entrega entera a Dios. Por eso Isabel la llama dichosa, porque ha creído.',
   'El Papa sigue la fe de María en todo el camino de Jesús, hasta la cruz. La llama una peregrinación de la fe, en la que María, como nosotros, también avanzaba sin verlo todo.',
   'La segunda parte presenta a la Madre de Dios en el centro de la Iglesia peregrina: con los apóstoles en el Cenáculo, esperando el Espíritu Santo, y acompañando hoy el camino de todos los cristianos.',
   'La tercera habla de su mediación materna: María no ocupa el lugar de Cristo, el único mediador, sino que lleva a él, como en Caná, cuando dice: haced lo que él os diga.',
   'El texto está gratis en la página del Vaticano. Su primera parte es una hermosa lectura para hoy, junto al Evangelio de la Anunciación.']},
  'en': {'title': 'Redemptoris Mater', 'paras': [
   'Saint John Paul II signed the encyclical Redemptoris Mater on March 25, 1987, the feast of the Annunciation. With it he announced a Marian Year, in preparation for the third millennium of Christ’s birth.',
   'The first part, Mary in the mystery of Christ, begins with the angel’s greeting: full of grace. The Pope explains that this grace is a choice and a gift of the Father, so that Mary might be the mother of the Son.',
   'Then he meditates on Mary’s answer. When God reveals, the obedience of faith must be given to him, and that is what Mary does in Nazareth: she entrusts herself wholly to God. That is why Elizabeth calls her blessed, because she believed.',
   'The Pope follows Mary’s faith along the whole path of Jesus, up to the cross. He calls it a pilgrimage of faith, in which Mary, like us, also went forward without seeing everything.',
   'The second part presents the Mother of God at the center of the pilgrim Church: with the apostles in the Upper Room, awaiting the Holy Spirit, and accompanying the journey of all Christians today.',
   'The third speaks of her maternal mediation: Mary does not take the place of Christ, the one mediator, but leads to him, as at Cana, when she says: do whatever he tells you.',
   'The text is free on the Vatican website. Its first part is beautiful reading for today, alongside the Gospel of the Annunciation.']}}}

if __name__ == '__main__':
    build(D)
