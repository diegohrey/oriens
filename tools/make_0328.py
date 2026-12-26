import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 28 de marzo de 2027: Domingo de Pascua de la Resurrección del Señor', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-28'}
JC = {'label': 'San Juan Crisóstomo · Homilía de Pascua (EWTN Noticias)', 'url': 'https://www.ewtnnews.com/es/mundo/una-hermosa-homilia-de-pascua-del-santo-cuyo-nombre-significa-boca-de-oro'}
JCEN = {'label': 'Saint John Chrysostom · The Paschal Sermon (Saint Andrew Greek Orthodox Church)', 'url': 'https://saintandrewgoc.org/blog/2013/5/6/the-paschal-sermon-of-st-john-chrystotom.html'}

AM = ('¡Cristo ha resucitado! / ¡Verdaderamente ha resucitado! / Aleluya, aleluya. // '
      'El primer día de la semana, / muy de mañana, / cuando todavía estaba oscuro, / María Magdalena fue al sepulcro / y vio la piedra quitada. / Corrió a avisar a Pedro y al otro discípulo, / y los dos salieron corriendo. / El otro discípulo llegó primero, / entró, / vio los lienzos en el suelo, / y creyó. // '
      'Este es el día en que actuó el Señor: / sea nuestra alegría y nuestro gozo. // '
      'Señor Jesús resucitado, / entra hoy en nuestra casa, / en nuestras familias, / en nuestras tristezas y en nuestros miedos, / y llénalo todo de tu luz, / para que también nosotros, / como el discípulo amado, / veamos y creamos. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy San Pablo nos dice: / ya que habéis resucitado con Cristo, / buscad los bienes de allá arriba. // '
      'Esta noche, / antes de dormir, / da gracias a Dios por tres cosas buenas de este día de Pascua, / y repite despacio: / Jesús vive, / Jesús vive en mí, / y nada ni nadie / podrá apagar esta alegría. // '
      'Feliz Pascua. / Que la paz del Resucitado / quede en tu casa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Christ is risen! He is truly risen! Alleluia. On the first day of the week, very early, while it was still dark, Mary Magdalene went to the tomb and saw the stone taken away. She ran to tell Peter and the other disciple, and the two went running. The other disciple arrived first, went in, saw the linen cloths lying there, and believed. '
         'This is the day the Lord has made: let us rejoice and be glad in it. Risen Lord Jesus, come today into our home, our families, our sorrows and our fears, and fill everything with your light, so that we too, like the beloved disciple, may see and believe. Amen.')

D = {'date': '2027-03-28', 'slug': 'domingo-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Domingo de Pascua', 'title': 'De la Resurrección del Señor', 'am': AM, 'pm': PM,
  'liturgy': 'Domingo de Pascua de la Resurrección del Señor · Hch 10,34a.37-43; Sal 118; Col 3,1-4 o 1 Cor 5,6b-8; Secuencia Victimae paschali; Jn 20,1-9',
  'virtue': 'La alegría',
  'gesture': 'Hoy saluda a alguien diciendo: ¡Cristo ha resucitado!',
  'life': ['La Pascua es la fiesta más grande del año cristiano: Jesús ha resucitado. Todo lo que la Iglesia celebra, cada domingo y cada misa, nace de este día. Por eso la Pascua no dura un solo día, sino una octava, ocho días como uno solo, y un tiempo de cincuenta días hasta Pentecostés.',
           'El evangelio de hoy, de San Juan, cuenta que el primer día de la semana, muy de mañana, María Magdalena fue al sepulcro y vio quitada la piedra. Corrió a avisar a Simón Pedro y al discípulo amado. Los dos corrieron; el otro discípulo llegó primero, pero esperó a Pedro. Entraron, vieron los lienzos en el suelo y el sudario enrollado aparte, y el discípulo vio y creyó.',
           'En la primera lectura, Pedro anuncia en casa de Cornelio lo que vio: que Dios resucitó a Jesús al tercer día y que ellos comieron y bebieron con él después de su resurrección. El salmo canta: este es el día que hizo el Señor, sea nuestra alegría y nuestro gozo. Hoy se canta también la secuencia «Victimae paschali laudes».',
           'En la misa de hoy se renuevan las promesas del bautismo y se rocía al pueblo con agua bendita. Vuelve el aleluya, que no se había cantado en toda la Cuaresma. Los cristianos de Oriente se saludan durante estos días con las palabras: ¡Cristo ha resucitado! ¡Verdaderamente ha resucitado!'],
  'facts': ['La Pascua se celebra durante ocho días como uno solo.', 'El discípulo amado vio los lienzos y creyó.', 'Hoy vuelve a cantarse el aleluya.'],
  'book': {'title': 'Homilía de Pascua', 'author': 'San Juan Crisóstomo, siglo IV', 'quote': 'Vengan todos: entren en el gozo de su Señor.', 'cite': 'Homilía de Pascua', 'note': 'La homilía del gran predicador de Antioquía y Constantinopla que invita a todos, a los primeros y a los últimos, a la fiesta de la Pascua.'},
  'sources': [EV, JC],
  'nameNote': '«Aleluya» viene del hebreo hallelu-Yah, «alabad al Señor».'},
 'en': {'name': 'Easter Sunday', 'title': 'Of the Resurrection of the Lord', 'prayer': PR_EN,
  'liturgy': 'Easter Sunday of the Resurrection of the Lord · Acts 10:34a, 37-43; Ps 118; Col 3:1-4 or 1 Cor 5:6b-8; Sequence Victimae paschali; Jn 20:1-9',
  'virtue': 'Joy',
  'gesture': 'Today greet someone by saying: Christ is risen!',
  'life': ['Easter is the greatest feast of the Christian year: Jesus is risen. Everything the Church celebrates, every Sunday and every Mass, is born of this day. That is why Easter does not last a single day but an octave, eight days as one, and a season of fifty days until Pentecost.',
           'Today’s Gospel, from Saint John, tells that on the first day of the week, very early, Mary Magdalene went to the tomb and saw the stone taken away. She ran to tell Simon Peter and the beloved disciple. The two ran; the other disciple arrived first but waited for Peter. They went in, saw the linen cloths lying there and the face cloth rolled up apart, and the disciple saw and believed.',
           'In the first reading, Peter proclaims in Cornelius’s house what he saw: that God raised Jesus on the third day and that they ate and drank with him after his resurrection. The psalm sings: this is the day the Lord has made, let us rejoice and be glad. Today the sequence “Victimae paschali laudes” is also sung.',
           'At today’s Mass baptismal promises are renewed and the people are sprinkled with holy water. The alleluia returns, unsung throughout Lent. Eastern Christians greet one another in these days with the words: Christ is risen! He is truly risen!'],
  'facts': ['Easter is celebrated for eight days as one.', 'The beloved disciple saw the linen cloths and believed.', 'Today the alleluia is sung again.'],
  'book': {'title': 'Paschal Sermon', 'author': 'Saint John Chrysostom, fourth century', 'quote': '', 'cite': '', 'note': 'The homily of the great preacher of Antioch and Constantinople inviting everyone, first and last, to the feast of Easter.'},
  'sources': [JCEN],
  'nameNote': '“Alleluia” comes from the Hebrew hallelu-Yah, “praise the Lord.”'},
 'short': {
  'it': ('Domenica di Pasqua', 'Risurrezione del Signore', 'Oggi saluta qualcuno dicendo: Cristo è risorto!', 'Cristo è risorto! È veramente risorto! Alleluia.', 'Il discepolo vide e credette.', 'La gioia'),
  'pt': ('Domingo de Páscoa', 'Ressurreição do Senhor', 'Hoje cumprimenta alguém dizendo: Cristo ressuscitou!', 'Cristo ressuscitou! Verdadeiramente ressuscitou! Aleluia.', 'O discípulo viu e acreditou.', 'A alegria'),
  'fr': ('Dimanche de Pâques', 'Résurrection du Seigneur', 'Aujourd’hui, salue quelqu’un en disant : Christ est ressuscité !', 'Christ est ressuscité ! Il est vraiment ressuscité ! Alléluia.', 'Le disciple vit et il crut.', 'La joie'),
  'de': ('Ostersonntag', 'Auferstehung des Herrn', 'Grüße heute jemanden mit: Christus ist auferstanden!', 'Christus ist auferstanden! Er ist wahrhaft auferstanden! Halleluja.', 'Der Jünger sah und glaubte.', 'Freude'),
  'la': ('Dominica Paschae', 'In Resurrectione Domini', 'Hodie saluta: Christus resurrexit!', 'Christus resurrexit! Vere resurrexit! Alleluia.', 'Vidit et credidit.', 'Gaudium')},
 'bookShort': ('Homilia Paschalis', 'Ioannes Chrysostomus'),
 'namesTitle': {'es': 'Qué significa «aleluya»', 'la': 'Quid significet «alleluia»', 'en': 'What “alleluia” means', 'it': 'Che cosa significa «alleluia»', 'pt': 'O que significa «aleluia»', 'fr': 'Ce que signifie « alléluia »', 'de': 'Was „Halleluja“ bedeutet', 'pl': 'Co znaczy „alleluja”', 'tl': 'Ano ang kahulugan ng «aleluya»', 'sw': 'Maana ya «aleluya»'},
 'names': {'la': 'Alleluia', 'es': 'Aleluya', 'it': 'Alleluia', 'pt': 'Aleluia', 'fr': 'Alléluia', 'en': 'Alleluia', 'de': 'Halleluja', 'pl': 'Alleluja', 'tl': 'Aleluya', 'sw': 'Aleluya'},
 'feast': k('Domingo de Pascua, 28 de marzo de 2027', 'Easter Sunday, March 28, 2027', 'Domenica di Pasqua, 28 marzo 2027', 'Domingo de Páscoa, 28 de março de 2027', 'Dimanche de Pâques, 28 mars 2027', 'Ostersonntag, 28. März 2027', 'Dominica Paschae in Resurrectione Domini'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2296, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Santo Sepulcro', 'El sepulcro vacío.'), ('en', 'Jerusalem, the Holy Sepulchre', 'The empty tomb.'), ('it', 'Gerusalemme, Santo Sepolcro', 'Il sepolcro vuoto.'), ('pt', 'Jerusalém, Santo Sepulcro', 'O sepulcro vazio.'), ('fr', 'Jérusalem, Saint-Sépulcre', 'Le tombeau vide.'), ('de', 'Jerusalem, Grabeskirche', 'Das leere Grab.'), ('la', 'Hierosolyma, Sanctum Sepulcrum', 'Monumentum vacuum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Pascua', 'lead': 'La secuencia de hoy, «Victimae paschali laudes», cantada por los monjes de Solesmes; el gradual «Haec dies», «este es el día», en la música de William Byrd, y el «Aleluya» del Mesías de Händel.'},
                'en': {'title': 'Music for Easter', 'lead': 'Today’s sequence, “Victimae paschali laudes,” sung by the monks of Solesmes; the gradual “Haec dies,” “this is the day,” set by William Byrd; and the “Hallelujah” from Handel’s Messiah.'}},
 'hymns': [
  {'title': 'Victimae paschali laudes', 'lang': 'la', 'sub': k('Secuencia de Pascua', 'Easter sequence', 'Sequenza di Pasqua', 'Sequência pascal', 'Séquence de Pâques', 'Ostersequenz', 'Sequentia paschalis'),
   'note': k('«Dinos, María, ¿qué viste en el camino?»: el canto de la mañana de Pascua.', '“Tell us, Mary, what did you see on the way?”: the song of Easter morning.', '', '', '', '', ''),
   'listen': [listen('Monjes de Solesmes, dir. Joseph Gajard', 'chant', 'https://www.youtube.com/watch?v=16dWntSFtyw')]},
  {'title': 'Haec dies · Byrd', 'lang': 'la', 'sub': k('Gradual de Pascua, salmo 118', 'Easter gradual, Psalm 118', 'Graduale di Pasqua', 'Gradual da Páscoa', 'Graduel de Pâques', 'Ostergraduale', 'Graduale'),
   'note': k('«Este es el día que hizo el Señor: alegrémonos y gocemos en él»: el salmo de hoy, con alegría de campanas.', '“This is the day the Lord has made: let us rejoice and be glad in it”: today’s psalm, with the joy of bells.', '', '', '', '', ''),
   'listen': [listen('Coro de St David’s, Baltimore', 'polyphony', 'https://www.youtube.com/watch?v=FL8Cx9_wQew')]},
  {'title': 'Hallelujah · Händel', 'lang': 'en', 'sub': k('El Mesías', 'Messiah', 'Il Messia', 'O Messias', 'Le Messie', 'Der Messias', 'Messias'),
   'note': k('«Aleluya, porque reina el Señor, nuestro Dios todopoderoso»: el coro más famoso de la música sacra.', '“Hallelujah, for the Lord God omnipotent reigneth”: the most famous chorus in sacred music.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'choir', 'https://www.youtube.com/watch?v=eDfUqCrF49k')]}],
 'playlistLabel': k('Pascua: escucha las tres piezas seguidas', 'Easter: play all three pieces', 'Pasqua: ascolta tutti i brani', 'Páscoa: ouve todas as peças', 'Pâques : écoute les trois pièces', 'Ostern: alle Stücke anhören', 'Pascha: omnia audi'),
 'bookDeep': {'links': [JC | {'lang': 'es'}, JCEN | {'lang': 'en'}],
  'es': {'title': 'La homilía de Pascua de San Juan Crisóstomo', 'paras': [
   'San Juan Crisóstomo, «boca de oro», fue el gran predicador de Antioquía y después arzobispo de Constantinopla, a finales del siglo IV. Su homilía de Pascua es breve, alegre y llena de ritmo, y las Iglesias de tradición bizantina la leen cada año en la noche de Pascua.',
   'Empieza con una invitación: si alguno es piadoso y ama a Dios, que disfrute de esta fiesta hermosa y luminosa. Vengan todos: entren en el gozo de su Señor.',
   'Luego retoma la parábola de los trabajadores de la viña. El Señor ofrece el descanso a quienes llegan a la hora undécima así como al que ha trabajado desde la primera: recibe al último como al primero.',
   'Por eso invita a todos sin excepción a la mesa ya servida: ricos y pobres, fuertes y débiles, los que ayunaron y los que no. Nadie se lamente de su pobreza ni llore sus faltas, porque el perdón ha brotado del sepulcro.',
   'La parte final es un canto de victoria que repite una y otra vez: Cristo ha resucitado. Cristo ha resucitado y los ángeles se alegran. Cristo ha resucitado y la vida reina.',
   'Es un texto para leer en voz alta, en familia o con amigos, el mismo día de Pascua: se lee en cinco minutos y deja el corazón en fiesta.',
   'La homilía está gratis en español en EWTN Noticias, y en inglés en la página de una parroquia ortodoxa griega.']},
  'en': {'title': 'The Paschal Sermon of Saint John Chrysostom', 'paras': [
   'Saint John Chrysostom, “golden mouth,” was the great preacher of Antioch and then archbishop of Constantinople at the end of the fourth century. His Easter homily is short, joyful and full of rhythm, and the Churches of Byzantine tradition read it every year on Easter night.',
   'It begins with an invitation: if anyone is devout and loves God, let him enjoy this fair and radiant feast. Come, all of you: enter into the joy of your Lord.',
   'Then it takes up the parable of the labourers in the vineyard. The Lord gives rest to those who come at the eleventh hour as to the one who has worked from the first: he receives the last as the first.',
   'So it invites everyone without exception to the table already set: rich and poor, strong and weak, those who fasted and those who did not. Let no one lament his poverty or weep for his faults, for forgiveness has shone forth from the tomb.',
   'The final part is a song of victory repeating again and again: Christ is risen. Christ is risen, and the angels rejoice. Christ is risen, and life reigns.',
   'It is a text to read aloud, with family or friends, on Easter Day itself: it takes five minutes and leaves the heart rejoicing.',
   'The homily is free in Spanish on EWTN News, and in English on the website of a Greek Orthodox parish.']}}}

if __name__ == '__main__':
    build(D)
