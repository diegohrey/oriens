import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 25 de abril de 2027: V Domingo de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-25'}
DV = {'label': 'Concilio Vaticano II · Dei Verbum, constitución sobre la divina revelación, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_sp.html'}
DVEN = {'label': 'Second Vatican Council · Dei Verbum, Constitution on Divine Revelation, 1965 (vatican.va)', 'url': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_en.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / yo soy la verdadera vid, / y mi Padre es el labrador. / A todo sarmiento que da fruto, / lo poda para que dé más fruto. // '
      'Permaneced en mí, / y yo en vosotros. / Como el sarmiento no puede dar fruto por sí mismo / si no permanece en la vid, / así tampoco vosotros, / si no permanecéis en mí. / Yo soy la vid, / vosotros los sarmientos; / el que permanece en mí y yo en él, / ese da fruto abundante, / porque sin mí no podéis hacer nada. // '
      'Señor, / que hoy permanezca unido a ti como el sarmiento a la vid, / y que mi vida dé fruto / para la gloria del Padre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Juan nos dice hoy: / hijos míos, no amemos de palabra ni de boca, / sino con obras y según la verdad. // '
      'Hoy recordamos también a San Marcos, / el evangelista, / compañero de Pablo y de Bernabé, / y discípulo de Pedro, / que escribió para nosotros el Evangelio de Jesús. // '
      'Esta noche, / antes de dormir, / mira con sencillez si hoy amaste con obras, / y da gracias a Dios. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: I am the true vine, and my Father is the vine grower. Every branch that bears fruit he prunes so that it may bear more fruit. Remain in me, as I remain in you. Just as a branch cannot bear fruit on its own unless it remains on the vine, so neither can you unless you remain in me. '
         'I am the vine, you are the branches; whoever remains in me and I in him will bear much fruit, because without me you can do nothing. Lord, may I remain united to you today as the branch to the vine, and may my life bear fruit for the glory of the Father. Amen.')

D = {'date': '2027-04-25', 'slug': 'quinto-domingo-de-pascua', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'V Domingo de Pascua', 'title': 'Yo soy la vid, vosotros los sarmientos', 'am': AM, 'pm': PM,
  'liturgy': 'V Domingo de Pascua · Hch 9,26-31; Sal 21; 1 Jn 3,18-24; Jn 15,1-8',
  'virtue': 'Permanecer en Cristo',
  'gesture': 'Hoy haz una obra concreta de amor por alguien de tu casa.',
  'life': ['En el quinto domingo de Pascua, Jesús usa una imagen del campo: él es la vid, nosotros los sarmientos, y el Padre es el labrador. El sarmiento solo vive y da fruto si permanece unido a la vid. Sin él no podemos hacer nada.',
           'La poda parece una pérdida, pero el labrador poda para que la planta dé más fruto. Así trabaja Dios en nuestra vida: lo que corta, lo corta para que demos más fruto.',
           'En la primera lectura, Saulo llega a Jerusalén después de su conversión, y los discípulos le tienen miedo. Bernabé lo presenta a los apóstoles, y la Iglesia crece en paz. En la segunda, San Juan pide que amemos no de palabra, sino con obras y según la verdad.',
           'El 25 de abril se celebra a San Marcos evangelista, que este año cede ante el domingo. Fue compañero de Pablo y de Bernabé, y San Pedro lo llama su hijo. La tradición dice que su Evangelio recoge la predicación de Pedro. Sus reliquias se veneran en Venecia desde el siglo IX.'],
  'facts': ['Jesús dice: yo soy la vid, vosotros los sarmientos.', 'Bernabé presentó a Saulo a los apóstoles en Jerusalén.', 'San Marcos fue compañero de Pablo y de Bernabé, y discípulo de Pedro.'],
  'book': {'title': 'Dei Verbum', 'author': 'Concilio Vaticano II, 1965', 'quote': 'Los Evangelios ocupan, con razón, el lugar preeminente, puesto que son el testimonio principal de la vida y doctrina del Verbo Encarnado, nuestro Salvador.', 'cite': 'Dei Verbum, 18', 'note': 'La constitución del Concilio sobre la Palabra de Dios, para el día de San Marcos, el primero de los evangelistas que muchos leen.'},
  'sources': [EV, DV],
  'nameNote': 'En el Evangelio, el sarmiento es la rama de la vid que da las uvas.'},
 'en': {'name': 'Fifth Sunday of Easter', 'title': 'I am the vine, you are the branches', 'prayer': PR_EN,
  'liturgy': 'Fifth Sunday of Easter · Acts 9:26-31; Ps 22; 1 Jn 3:18-24; Jn 15:1-8',
  'virtue': 'Remaining in Christ',
  'gesture': 'Today do one concrete act of love for someone at home.',
  'life': ['On the Fifth Sunday of Easter, Jesus uses an image from the fields: he is the vine, we are the branches, and the Father is the vine grower. A branch lives and bears fruit only if it remains joined to the vine. Without him we can do nothing.',
           'Pruning looks like a loss, but the grower prunes so that the plant may bear more fruit. That is how God works in our lives: what he cuts away, he cuts so that we may bear more fruit.',
           'In the first reading, Saul arrives in Jerusalem after his conversion, and the disciples are afraid of him. Barnabas presents him to the apostles, and the Church grows in peace. In the second, Saint John asks us to love not in word, but in deed and in truth.',
           'April 25 is the feast of Saint Mark the evangelist, which this year gives way to the Sunday. He was a companion of Paul and Barnabas, and Saint Peter calls him his son. Tradition says his Gospel gathers Peter’s preaching. His relics have been venerated in Venice since the ninth century.'],
  'facts': ['Jesus says: I am the vine, you are the branches.', 'Barnabas presented Saul to the apostles in Jerusalem.', 'Saint Mark was a companion of Paul and Barnabas, and a disciple of Peter.'],
  'book': {'title': 'Dei Verbum', 'author': 'Second Vatican Council, 1965', 'quote': '', 'cite': '', 'note': 'The Council’s constitution on the Word of God, for the day of Saint Mark.'},
  'sources': [DVEN],
  'nameNote': 'In the Gospel, the branch is the shoot of the vine that bears the grapes.'},
 'short': {
  'it': ('V Domenica di Pasqua', 'Io sono la vite, voi i tralci', 'Oggi fai un gesto concreto d’amore per qualcuno di casa.', 'Signore, fa’ che rimanga in te. Amen.', 'Senza di me non potete far nulla.', 'Rimanere in Cristo'),
  'pt': ('V Domingo da Páscoa', 'Eu sou a videira, vós os ramos', 'Hoje faz um gesto concreto de amor por alguém de casa.', 'Senhor, que eu permaneça em ti. Amém.', 'Sem mim nada podeis fazer.', 'Permanecer em Cristo'),
  'fr': ('Ve dimanche de Pâques', 'Je suis la vigne, vous les sarments', 'Aujourd’hui, fais un geste concret d’amour pour quelqu’un de ta maison.', 'Seigneur, que je demeure en toi. Amen.', 'En dehors de moi vous ne pouvez rien faire.', 'Demeurer dans le Christ'),
  'de': ('Fünfter Sonntag der Osterzeit', 'Ich bin der Weinstock, ihr seid die Reben', 'Tu heute eine konkrete Tat der Liebe für jemanden zu Hause.', 'Herr, lass mich in dir bleiben. Amen.', 'Getrennt von mir könnt ihr nichts vollbringen.', 'In Christus bleiben'),
  'la': ('Dominica V Paschae', 'Ego sum vitis, vos palmites', 'Hodie opus amoris domi fac.', 'Domine, fac ut maneam in te. Amen.', 'Sine me nihil potestis facere.', 'Manere in Christo')},
 'bookShort': ('Dei Verbum', 'Concilium Vaticanum II'),
 'namesTitle': {'es': 'Qué significa «vid»', 'la': 'Quid significet «vitis»', 'en': 'What “vine” means', 'it': 'Che cosa significa «vite»', 'pt': 'O que significa «videira»', 'fr': 'Ce que signifie « vigne »', 'de': 'Was „Weinstock“ bedeutet', 'pl': 'Co znaczy „winorośl”', 'tl': 'Ano ang kahulugan ng «puno ng ubas»', 'sw': 'Maana ya «mzabibu»'},
 'names': {'la': 'vitis', 'es': 'vid', 'it': 'vite', 'pt': 'videira', 'fr': 'vigne', 'en': 'vine', 'de': 'Weinstock', 'pl': 'winorośl', 'tl': 'puno ng ubas', 'sw': 'mzabibu'},
 'feast': k('V Domingo de Pascua, 25 de abril de 2027', 'Fifth Sunday of Easter, April 25, 2027', 'V Domenica di Pasqua, 25 aprile 2027', 'V Domingo da Páscoa, 25 de abril de 2027', 'Ve dimanche de Pâques, 25 avril 2027', 'Fünfter Sonntag der Osterzeit, 25. April 2027', 'Dominica V Paschae'),
 'places': [
  {'lat': 31.7781, 'lon': 35.2354, 'year': '35', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'Bernabé presenta a Saulo a los apóstoles.'), ('en', 'Jerusalem', 'Barnabas presents Saul to the apostles.'), ('it', 'Gerusalemme', 'Barnaba presenta Saulo.'), ('pt', 'Jerusalém', 'Barnabé apresenta Saulo.'), ('fr', 'Jérusalem', 'Barnabé présente Saul.'), ('de', 'Jerusalem', 'Barnabas stellt Saulus vor.'), ('la', 'Hierosolyma', 'Barnabas Saulum praesentat.')]}},
  {'lat': 45.4345, 'lon': 12.3397, 'year': '828', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Venecia, basílica de San Marcos', 'Donde se veneran las reliquias del evangelista.'), ('en', 'Venice, Saint Mark’s Basilica', 'Where the evangelist’s relics are venerated.'), ('it', 'Venezia, San Marco', 'Reliquie dell’evangelista.'), ('pt', 'Veneza, São Marcos', 'Relíquias do evangelista.'), ('fr', 'Venise, Saint-Marc', 'Reliques de l’évangéliste.'), ('de', 'Venedig, Markusdom', 'Reliquien des Evangelisten.'), ('la', 'Venetiae, S. Marcus', 'Reliquiae evangelistae.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la vid', 'lead': '«Ego sum vitis vera», «yo soy la verdadera vid», la antífona de comunión de este domingo; «Beatus vir» de Claudio Monteverdi, maestro de capilla de la basílica de San Marcos en Venecia, y «Ubi caritas» de Taizé, para amar con obras, como pide San Juan.'},
                'en': {'title': 'Music of the vine', 'lead': '“Ego sum vitis vera,” “I am the true vine,” this Sunday’s communion antiphon; “Beatus vir” by Claudio Monteverdi, choirmaster of Saint Mark’s Basilica in Venice; and Taizé’s “Ubi caritas,” to love in deed, as Saint John asks.'}},
 'hymns': [
  {'title': 'Ego sum vitis vera', 'lang': 'la', 'sub': k('Antífona de comunión del V Domingo de Pascua', 'Communion antiphon, Fifth Sunday of Easter', 'Antifona di comunione', 'Antífona de comunhão', 'Antienne de communion', 'Kommunionvers', 'Communio'),
   'note': k('«Yo soy la verdadera vid, y vosotros los sarmientos»: el Evangelio de hoy, cantado en la comunión.', '“I am the true vine, and you are the branches”: today’s Gospel, sung at communion.', '', '', '', '', ''),
   'listen': [listen('detlefkorsen', 'chant', 'https://www.youtube.com/watch?v=m2s4M1Vqwuk')]},
  {'title': 'Beatus vir · Monteverdi', 'lang': 'la', 'sub': k('Salmo 111, de la Selva morale', 'Psalm 112, from the Selva morale', 'Salmo 112', 'Salmo 112', 'Psaume 112', 'Psalm 112', 'Psalmus CXI'),
   'note': k('Monteverdi fue maestro de capilla de San Marcos de Venecia: música para el día del evangelista.', 'Monteverdi was choirmaster of Saint Mark’s, Venice: music for the evangelist’s day.', '', '', '', '', ''),
   'listen': [listen('La Cetra Barockorchester Basel', 'choir', 'https://www.youtube.com/watch?v=rDHIu5vdLd4')]},
  {'title': 'Ubi caritas · Taizé', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Taizé-Gesang', 'Cantus Taizé'),
   'note': k('«Donde hay caridad y amor, allí está Dios»: amar con obras y según la verdad.', '“Where charity and love are, God is there”: loving in deed and in truth.', '', '', '', '', ''),
   'listen': [listen('Notre Dame Newman Centre', 'choir', 'https://www.youtube.com/watch?v=4KtCBx3sTrs')]}],
 'playlistLabel': k('La vid: escucha las tres piezas seguidas', 'The vine: play all three pieces', 'La vite: ascolta tutti i brani', 'A videira: ouve todas as peças', 'La vigne : écoute les trois pièces', 'Der Weinstock: alle Stücke anhören', 'Vitis: omnia audi'),
 'bookDeep': {'links': [DV | {'lang': 'es'}, DVEN | {'lang': 'en'}],
  'es': {'title': 'Dei Verbum', 'paras': [
   'El Concilio Vaticano II aprobó esta constitución sobre la divina revelación el 18 de noviembre de 1965. Es uno de sus cuatro grandes documentos.',
   'Empieza explicando que Dios, por amor, se da a conocer a los hombres y les habla como a amigos, para invitarlos a vivir en comunión con él. Esa revelación llega a su plenitud en Cristo.',
   'El segundo capítulo explica cómo se transmite esa revelación: la Escritura y la Tradición, unidas, guardadas e interpretadas por el Magisterio de la Iglesia.',
   'Los capítulos siguientes hablan de la inspiración de la Biblia, del Antiguo Testamento y del Nuevo. En el número 18 dice que, entre todas las Escrituras, los Evangelios ocupan un lugar eminente, porque son el testimonio principal de la vida y la doctrina de Jesús.',
   'En el número 19 añade que la Iglesia siempre ha creído que los cuatro Evangelios transmiten fielmente lo que Jesús hizo y enseñó. San Marcos es uno de esos cuatro testigos.',
   'El último capítulo pide que todos los fieles tengan fácil acceso a la Sagrada Escritura, y recuerda una frase de San Jerónimo: el desconocimiento de las Escrituras es desconocimiento de Cristo.',
   'El texto está gratis en la página del Vaticano y es breve: se lee en media hora.']},
  'en': {'title': 'Dei Verbum', 'paras': [
   'The Second Vatican Council approved this constitution on divine revelation on November 18, 1965. It is one of its four great documents.',
   'It begins by explaining that God, out of love, makes himself known to people and speaks to them as friends, to invite them into communion with him. That revelation reaches its fullness in Christ.',
   'The second chapter explains how revelation is handed on: Scripture and Tradition, joined together, guarded and interpreted by the Church’s Magisterium.',
   'The following chapters speak of the inspiration of the Bible, of the Old Testament and of the New. In number 18 it says that among all the Scriptures the Gospels have a special place, because they are the principal witness to the life and teaching of Jesus.',
   'In number 19 it adds that the Church has always held that the four Gospels faithfully hand on what Jesus did and taught. Saint Mark is one of those four witnesses.',
   'The last chapter asks that all the faithful have easy access to Sacred Scripture, and recalls Saint Jerome’s saying: ignorance of Scripture is ignorance of Christ.',
   'The text is free on the Vatican website and is short: it can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
