import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 24 de marzo de 2027: Miércoles Santo', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-24'}
VN = {'label': 'Vatican News · Santos del 24 de marzo: Santa Catalina de Suecia y San Óscar Romero', 'url': 'https://www.vaticannews.va/es/santos/03/24.html'}
CE = {'label': 'Catholic Encyclopedia · St. Catherine of Sweden (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/03448a.htm'}
BX = {'label': 'Benedicto XVI · Audiencia general del 18 de octubre de 2006: Judas Iscariote y Matías (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20061018.html'}
BXEN = {'label': 'Benedict XVI · General audience of October 18, 2006: Judas Iscariot and Matthias (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20061018.html'}

AM = ('Señor Jesús, / hoy el Evangelio nos cuenta / que Judas fue a los sumos sacerdotes y les preguntó: / ¿cuánto me dais si os lo entrego? / Y ellos le ofrecieron treinta monedas de plata, / el precio de un esclavo. / Tanto valías para él. // '
      'En la cena, / mientras comían, / dijiste: / uno de vosotros me va a entregar. / Y cada uno, entristecido, preguntaba: / ¿acaso soy yo, Señor? // '
      'Isaías nos da hoy tu respuesta: / ofrecí la espalda a los que me golpeaban, / no escondí el rostro, / porque el Señor me ayuda. // '
      'Señor, / que nunca te cambiemos por nada, / y que, si caemos, / no desesperemos jamás de tu misericordia, / y volvamos a ti como Pedro, / con lágrimas y con confianza. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche, / antes de dormir, / pregúntale a Jesús con sencillez: / ¿acaso soy yo, Señor? / Y deja que te mire con amor, / sin miedo, / porque Él conoce tu corazón / mejor que tú. // '
      'Mañana empieza el Triduo pascual. / Prepara tu corazón / para acompañarlo en la cena, en la cruz y en el sepulcro, / hasta la luz de la Pascua. // '
      'Santa Catalina de Suecia, / San Óscar Romero, / rueguen por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Gospel tells us that Judas went to the chief priests and asked them: what will you give me if I hand him over to you? And they offered him thirty pieces of silver, the price of a slave. That was all you were worth to him. At supper, while they were eating, you said: one of you will betray me. And each one, saddened, asked: surely it is not I, Lord? '
         'Isaiah gives us your answer today: I gave my back to those who struck me, I did not hide my face, because the Lord helps me. Lord, may we never exchange you for anything, and if we fall, may we never despair of your mercy, and may we return to you like Peter, with tears and with trust. Amen.')

D = {'date': '2027-03-24', 'slug': 'miercoles-santo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Miércoles Santo', 'title': 'Treinta monedas de plata', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles Santo · Is 50,4-9a; Sal 69; Mt 26,14-25 · El Martirologio recuerda a Santa Catalina de Suecia y a San Óscar Romero, obispo y mártir',
  'virtue': 'La fidelidad',
  'gesture': 'Hoy pregúntale a Jesús: ¿acaso soy yo, Señor?',
  'life': ['El Miércoles Santo la Iglesia lee el pacto de Judas. El evangelio de Mateo cuenta que fue a los sumos sacerdotes y les preguntó cuánto le darían por entregar a Jesús, y que ellos le ofrecieron treinta monedas de plata. Desde entonces buscaba la ocasión de entregarlo.',
           'Luego vienen los preparativos de la Pascua y la cena. Mientras comían, Jesús dijo que uno de los Doce lo iba a entregar, y cada uno, muy triste, empezó a preguntarle: ¿acaso soy yo, Señor? Judas también lo preguntó, y Jesús le respondió: tú lo has dicho.',
           'La primera lectura es el tercer canto del Siervo de Isaías: el Señor le ha dado una lengua de discípulo, cada mañana le despierta el oído, y él no se resiste; ofrece la espalda a los que lo golpean y no esconde el rostro, porque el Señor lo ayuda. Mañana por la tarde, con la misa de la Cena del Señor, termina la Cuaresma y empieza el Triduo pascual.',
           'El Martirologio recuerda hoy a Santa Catalina de Suecia, hija de Santa Brígida, que la acompañó a Roma, llevó su cuerpo de vuelta a Suecia en 1374 y guió el monasterio de Vadstena; partió al cielo el 24 de marzo de 1381. También recuerda a San Óscar Romero, arzobispo de San Salvador, que dio su vida el 24 de marzo de 1980 mientras celebraba la misa, y a quien el papa Francisco canonizó en 2018.'],
  'facts': ['Judas recibió treinta monedas de plata.', 'Hoy se lee el tercer canto del Siervo de Isaías.', 'Santa Catalina de Suecia era hija de Santa Brígida.'],
  'book': {'title': 'Judas Iscariote y Matías', 'author': 'Benedicto XVI, audiencia general del 18 de octubre de 2006', 'quote': 'No desesperar nunca de la misericordia de Dios.', 'cite': 'Benedicto XVI, citando la Regla de San Benito', 'note': 'Una catequesis serena sobre el misterio de Judas, el arrepentimiento de Pedro y la elección de Matías.'},
  'sources': [EV, VN, CE, BX],
  'nameNote': 'En algunos países este día se llama «miércoles de la traición», por el pacto de Judas.'},
 'en': {'name': 'Wednesday of Holy Week', 'title': 'Thirty pieces of silver', 'prayer': PR_EN,
  'liturgy': 'Wednesday of Holy Week · Is 50:4-9a; Ps 69; Mt 26:14-25 · The Martyrology remembers Saint Catherine of Sweden and Saint Óscar Romero, bishop and martyr',
  'virtue': 'Faithfulness',
  'gesture': 'Today ask Jesus: surely it is not I, Lord?',
  'life': ['On Wednesday of Holy Week the Church reads of Judas’s bargain. Matthew’s Gospel tells that he went to the chief priests and asked what they would give him to hand Jesus over, and they offered him thirty pieces of silver. From then on he looked for an opportunity to hand him over.',
           'Then come the preparations for the Passover and the supper. While they were eating, Jesus said that one of the Twelve would betray him, and each one, deeply saddened, began to ask him: surely it is not I, Lord? Judas asked too, and Jesus answered: you have said so.',
           'The first reading is Isaiah’s third Servant song: the Lord has given him the tongue of a disciple, every morning he opens his ear, and he does not resist; he gives his back to those who strike him and does not hide his face, because the Lord helps him. Tomorrow evening, with the Mass of the Lord’s Supper, Lent ends and the Easter Triduum begins.',
           'The Martyrology today remembers Saint Catherine of Sweden, daughter of Saint Bridget, who went with her to Rome, brought her body back to Sweden in 1374 and led the monastery of Vadstena; she went to heaven on March 24, 1381. It also remembers Saint Óscar Romero, archbishop of San Salvador, who gave his life on March 24, 1980, while celebrating Mass, and whom Pope Francis canonized in 2018.'],
  'facts': ['Judas received thirty pieces of silver.', 'Today Isaiah’s third Servant song is read.', 'Saint Catherine of Sweden was the daughter of Saint Bridget.'],
  'book': {'title': 'Judas Iscariot and Matthias', 'author': 'Benedict XVI, general audience of October 18, 2006', 'quote': '', 'cite': '', 'note': 'A serene catechesis on the mystery of Judas, Peter’s repentance and the choice of Matthias.'},
  'sources': [CE, BXEN],
  'nameNote': 'In English this day is sometimes called “Spy Wednesday,” because of Judas’s bargain.'},
 'short': {
  'it': ('Mercoledì Santo', 'Trenta monete d’argento', 'Oggi chiedi a Gesù: sono forse io, Signore?', 'Signore, che non disperiamo mai della tua misericordia. Amen.', 'Giuda pattuisce trenta monete d’argento.', 'La fedeltà'),
  'pt': ('Quarta-feira Santa', 'Trinta moedas de prata', 'Hoje pergunta a Jesus: porventura sou eu, Senhor?', 'Senhor, que nunca desesperemos da tua misericórdia. Amém.', 'Judas combina trinta moedas de prata.', 'A fidelidade'),
  'fr': ('Mercredi saint', 'Trente pièces d’argent', 'Aujourd’hui, demande à Jésus : serait-ce moi, Seigneur ?', 'Seigneur, que jamais nous ne désespérions de ta miséricorde. Amen.', 'Judas convient de trente pièces d’argent.', 'La fidélité'),
  'de': ('Mittwoch der Karwoche', 'Dreißig Silberstücke', 'Frag Jesus heute: Bin ich es etwa, Herr?', 'Herr, lass uns nie an deiner Barmherzigkeit verzweifeln. Amen.', 'Judas vereinbart dreißig Silberstücke.', 'Treue'),
  'la': ('Feria IV Hebdomadae Sanctae', 'Triginta argentei', 'Hodie interroga: numquid ego sum, Domine?', 'Domine, numquam de misericordia tua desperemus. Amen.', 'Iudas triginta argenteos accipit.', 'Fidelitas')},
 'bookShort': ('Iudas Iscariotes et Matthias', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «traicionar»', 'la': 'Quid significet «tradere»', 'en': 'What “betray” means', 'it': 'Che cosa significa «tradire»', 'pt': 'O que significa «trair»', 'fr': 'Ce que signifie « trahir »', 'de': 'Was „verraten“ bedeutet', 'pl': 'Co znaczy „zdradzić”', 'tl': 'Ano ang kahulugan ng «ipagkanulo»', 'sw': 'Maana ya «kusaliti»'},
 'names': {'la': 'Tradere', 'es': 'Traicionar', 'it': 'Tradire', 'pt': 'Trair', 'fr': 'Trahir', 'en': 'Betray', 'de': 'Verraten', 'pl': 'Zdradzić', 'tl': 'Ipagkanulo', 'sw': 'Kusaliti'},
 'feast': k('Miércoles Santo, 24 de marzo de 2027', 'Wednesday of Holy Week, March 24, 2027', 'Mercoledì Santo, 24 marzo 2027', 'Quarta-feira Santa, 24 de março de 2027', 'Mercredi saint, 24 mars 2027', 'Mittwoch der Karwoche, 24. März 2027', 'Feria IV Hebdomadae Sanctae'),
 'places': [
  {'lat': 31.7767, 'lon': 35.2345, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén', 'La ciudad de la última cena.'), ('en', 'Jerusalem', 'The city of the Last Supper.'), ('it', 'Gerusalemme', 'L’ultima cena.'), ('pt', 'Jerusalém', 'A última ceia.'), ('fr', 'Jérusalem', 'La dernière Cène.'), ('de', 'Jerusalem', 'Das letzte Abendmahl.'), ('la', 'Hierosolyma', 'Cena Domini.')]}},
  {'lat': 58.3770, 'lon': 14.6240, 'year': '1381', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Vadstena, Suecia', 'El monasterio de Santa Catalina.'), ('en', 'Vadstena, Sweden', 'Saint Catherine’s monastery.'), ('it', 'Vadstena, Svezia', 'Il monastero.'), ('pt', 'Vadstena, Suécia', 'O mosteiro.'), ('fr', 'Vadstena, Suède', 'Le monastère.'), ('de', 'Vadstena, Schweden', 'Das Kloster.'), ('la', 'Vadstena', 'Monasterium.')]}},
  {'lat': 13.7069, 'lon': -89.2186, 'year': '1980', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'San Salvador', 'Allí San Óscar Romero dio su vida celebrando la misa.'), ('en', 'San Salvador', 'Here Saint Óscar Romero gave his life celebrating Mass.'), ('it', 'San Salvador', 'San Óscar Romero.'), ('pt', 'San Salvador', 'São Óscar Romero.'), ('fr', 'San Salvador', 'Saint Óscar Romero.'), ('de', 'San Salvador', 'Heiliger Óscar Romero.'), ('la', 'Sanctus Salvator', 'Sanctus Oscar Romero.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Miércoles Santo', 'lead': 'El responsorio de Tinieblas «Judas mercator pessimus», «Judas, el peor de los mercaderes», en la música de Tomás Luis de Victoria; el aria «Blute nur» de la Pasión según San Mateo de Bach, que sigue al pacto de las treinta monedas, y el salmo de hoy, «Improperium exspectavit», en la música de Palestrina.'},
                'en': {'title': 'Music for Wednesday of Holy Week', 'lead': 'The Tenebrae responsory “Judas mercator pessimus,” “Judas, the worst of merchants,” set by Tomás Luis de Victoria; the aria “Blute nur” from Bach’s Saint Matthew Passion, which follows the bargain of the thirty pieces; and today’s psalm, “Improperium exspectavit,” set by Palestrina.'}},
 'hymns': [
  {'title': 'Judas mercator pessimus · Victoria', 'lang': 'la', 'sub': k('Responsorio de Tinieblas', 'Tenebrae responsory', 'Responsorio delle Tenebre', 'Responsório das Trevas', 'Répons des Ténèbres', 'Tenebrae-Responsorium', 'Responsorium'),
   'note': k('«Judas, el peor de los mercaderes, buscó al Señor con un beso»: el canto de la noche santa sobre la traición.', '“Judas, the worst of merchants, sought out the Lord with a kiss”: the night-office chant on the betrayal.', '', '', '', '', ''),
   'listen': [listen('Choir of King’s College, Cambridge', 'polyphony', 'https://www.youtube.com/watch?v=BXk5yArxy3w')]},
  {'title': 'Blute nur · Bach', 'lang': 'de', 'sub': k('Pasión según San Mateo, BWV 244', 'Saint Matthew Passion, BWV 244', 'Passione secondo Matteo', 'Paixão segundo São Mateus', 'Passion selon saint Matthieu', 'Matthäus-Passion', 'Passio secundum Matthaeum'),
   'note': k('«Sangra, corazón querido»: el lamento que Bach pone justo después de que Judas acepta las treinta monedas.', '“Bleed on, dear heart”: the lament Bach places right after Judas accepts the thirty pieces.', '', '', '', '', ''),
   'listen': [listen('Philippe Herreweghe', 'orchestra', 'https://www.youtube.com/watch?v=FsZmQYfOFuI')]},
  {'title': 'Improperium exspectavit · Palestrina', 'lang': 'la', 'sub': k('Ofertorio sobre el salmo 69', 'Offertory on Psalm 69', 'Offertorio sul Salmo 69', 'Ofertório sobre o Salmo 69', 'Offertoire sur le psaume 69', 'Offertorium über Psalm 69', 'Offertorium'),
   'note': k('«Mi corazón esperaba la afrenta; esperé que alguien se compadeciera, y no lo hubo»: el salmo responsorial de hoy.', '“My heart expected reproach; I looked for one to grieve with me, and there was none”: today’s responsorial psalm.', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=TFNhxgZKB1E')]}],
 'playlistLabel': k('Miércoles Santo: escucha las tres piezas seguidas', 'Wednesday of Holy Week: play all three pieces', 'Mercoledì Santo: ascolta tutti i brani', 'Quarta-feira Santa: ouve todas as peças', 'Mercredi saint : écoute les trois pièces', 'Mittwoch der Karwoche: alle Stücke anhören', 'Feria IV: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Judas y Matías, según Benedicto XVI', 'paras': [
   'Durante dos años, Benedicto XVI dedicó sus audiencias de los miércoles a presentar uno por uno a los apóstoles. El 18 de octubre de 2006 habló de los dos nombres más difíciles de la lista: Judas Iscariote y Matías, el que ocupó su lugar.',
   'Recuerda que los evangelios ponen a Judas siempre al final de la lista de los Doce, pero como miembro de pleno derecho: Jesús lo eligió y lo trató como amigo. Por eso su traición sigue siendo un misterio.',
   'El papa no se detiene en explicaciones como la ambición o la decepción política. Los textos, dice, hablan de la influencia del mal y de la responsabilidad personal de Judas, que tomó una decisión libre. Y añade que no nos toca juzgar su destino final.',
   'Compara a Judas con Pedro: los dos fallaron a Jesús en la misma noche. El arrepentimiento de Judas se convirtió en desesperación; el de Pedro, en llanto y en perdón. Y cita la Regla de San Benito: no desesperar nunca de la misericordia de Dios.',
   'La segunda parte trata de Matías, elegido después de la Pascua para completar el número de los Doce. Sabemos poco de él, salvo que había acompañado a Jesús desde el bautismo de Juan, y que fue un testigo fiel.',
   'La enseñanza final es clara: Jesús respeta nuestra libertad, y el testimonio fiel de los discípulos es la mejor respuesta al mal que hacen los cristianos que no son dignos de ese nombre.',
   'La audiencia está gratis en la página del Vaticano y se lee en diez minutos, una buena lectura para este miércoles.']},
  'en': {'title': 'Judas and Matthias, according to Benedict XVI', 'paras': [
   'For two years Benedict XVI devoted his Wednesday audiences to presenting the apostles one by one. On October 18, 2006, he spoke of the two hardest names on the list: Judas Iscariot and Matthias, who took his place.',
   'He recalls that the Gospels always put Judas at the end of the list of the Twelve, but as a full member: Jesus chose him and treated him as a friend. That is why his betrayal remains a mystery.',
   'The Pope does not dwell on explanations such as greed or political disappointment. The texts, he says, speak of the influence of evil and of Judas’s personal responsibility for a free decision. And he adds that it is not for us to judge his final fate.',
   'He compares Judas with Peter: both failed Jesus on the same night. Judas’s remorse turned into despair; Peter’s, into tears and forgiveness. And he quotes the Rule of Saint Benedict: never despair of God’s mercy.',
   'The second part is about Matthias, chosen after Easter to complete the number of the Twelve. We know little of him, except that he had been with Jesus since the baptism of John, and that he was a faithful witness.',
   'The final teaching is clear: Jesus respects our freedom, and the faithful witness of the disciples is the best answer to the harm done by Christians unworthy of the name.',
   'The audience is free on the Vatican website and takes ten minutes to read, good reading for this Wednesday.']}}}

if __name__ == '__main__':
    build(D)
