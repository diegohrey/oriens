import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 8 de mayo de 2027: sábado de la VI semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-08'}
VN = {'label': 'Vatican News · Santos del 8 de mayo: San Bonifacio IV, papa', 'url': 'https://www.vaticannews.va/es/santos/05/08.html'}
FR = {'label': 'Francisco · Audiencia general del 30 de octubre de 2013: la comunión de los santos (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/audiences/2013/documents/papa-francesco_20131030_udienza-generale.html'}
FREN = {'label': 'Pope Francis · General Audience, October 30, 2013: the communion of saints (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/audiences/2013/documents/papa-francesco_20131030_udienza-generale.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / yo os aseguro, / si pedís algo al Padre en mi nombre, / os lo dará. / Hasta ahora no habéis pedido nada en mi nombre: / pedid y recibiréis, / para que vuestra alegría sea completa. // '
      'El Padre mismo os quiere, / porque vosotros me queréis / y creéis que yo salí de Dios. / Salí del Padre y vine al mundo; / ahora dejo el mundo y vuelvo al Padre. // '
      'Hoy Priscila y Aquila escucharon a Apolo en Éfeso, / lo tomaron aparte / y le explicaron con más exactitud el camino de Dios. // '
      'Señor, / enséñame a pedir en tu nombre, / y a confiar en el amor del Padre, / que me quiere y me escucha. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / Dios es el rey del mundo. // '
      'Hoy recordamos al papa San Bonifacio cuarto, / que convirtió el Panteón de Roma, / un templo antiguo de todos los dioses, / en una iglesia dedicada a la Virgen María y a todos los mártires. // '
      'Esta noche, / antes de dormir, / pide a los santos del cielo / que recen por ti y por tu familia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: amen, amen, I say to you, whatever you ask the Father in my name he will give you. Until now you have not asked anything in my name; ask and you will receive, so that your joy may be complete. For the Father himself loves you, because you have loved me and have come to believe that I came from God. I came from the Father and have come into the world. Now I am leaving the world and going back to the Father. '
         'Today Priscilla and Aquila heard Apollos at Ephesus, took him aside and explained to him the Way of God more accurately. Lord, teach me to ask in your name, and to trust in the love of the Father, who loves me and hears me. Amen.')

D = {'date': '2027-05-08', 'slug': 'san-bonifacio-iv', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Bonifacio IV, papa', 'title': 'El papa que dedicó el Panteón a los mártires', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la VI semana de Pascua · Hch 18,23-28; Sal 46; Jn 16,23-28',
  'virtue': 'Piedad',
  'gesture': 'Hoy pide a tu santo preferido que rece por alguien que lo necesita.',
  'life': ['Bonifacio nació en la región de los marsos, en el centro de Italia. Fue papa entre los años 608 y 615, en un tiempo de hambre, pestes y pobreza en Roma.',
           'Su obra más recordada es el Panteón. Este gran templo romano, dedicado antiguamente a todos los dioses, fue cedido al papa por el emperador Focas. Bonifacio lo consagró como iglesia de Santa María y de todos los mártires.',
           'Según la tradición, llevó allí restos de mártires de las catacumbas. La fiesta de aquella dedicación es una de las raíces de la celebración de Todos los Santos.',
           'Bonifacio vivió con austeridad, favoreció a los monjes y recibió cartas del misionero irlandés San Columbano. Partió a la casa del Padre en 615 y descansa en la basílica de San Pedro.'],
  'facts': ['Fue papa entre los años 608 y 615.', 'Consagró el Panteón como iglesia de Santa María y de todos los mártires.', 'Recibió cartas del misionero irlandés San Columbano.'],
  'book': {'title': 'La comunión de los santos', 'author': 'Francisco, 2013', 'quote': 'Esta comunión entre tierra y cielo se realiza especialmente en la oración de intercesión.', 'cite': 'Audiencia general del 30 de octubre de 2013', 'note': 'Una catequesis del papa Francisco sobre la comunión de los santos, para el día del papa que dedicó el Panteón a todos los mártires.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Bonifacio viene del latín «bonum facere»: el que hace el bien.'},
 'en': {'name': 'Saint Boniface IV, Pope', 'title': 'The pope who dedicated the Pantheon to the martyrs', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Sixth Week of Easter · Acts 18:23-28; Ps 47; Jn 16:23-28',
  'virtue': 'Piety',
  'gesture': 'Today ask your favorite saint to pray for someone who needs it.',
  'life': ['Boniface was born in the land of the Marsi, in central Italy. He was pope from 608 to 615, in a time of famine, plague and poverty in Rome.',
           'His best-remembered work is the Pantheon. This great Roman temple, once dedicated to all the gods, was given to the pope by the emperor Phocas. Boniface consecrated it as the church of Saint Mary and all the martyrs.',
           'According to tradition, he brought there relics of martyrs from the catacombs. The feast of that dedication is one of the roots of the celebration of All Saints.',
           'Boniface lived austerely, favored the monks and received letters from the Irish missionary Saint Columbanus. He went home to the Father in 615 and rests in Saint Peter’s Basilica.'],
  'facts': ['He was pope from 608 to 615.', 'He consecrated the Pantheon as the church of Saint Mary and all the martyrs.', 'He received letters from the Irish missionary Saint Columbanus.'],
  'book': {'title': 'The communion of saints', 'author': 'Pope Francis, 2013', 'quote': '', 'cite': '', 'note': 'A catechesis of Pope Francis on the communion of saints, for the day of the pope who dedicated the Pantheon to all the martyrs.'},
  'sources': [FREN],
  'nameNote': 'Boniface comes from the Latin “bonum facere”: one who does good.'},
 'short': {
  'it': ('San Bonifacio IV, papa', 'Il papa che dedicò il Pantheon ai martiri', 'Oggi chiedi al tuo santo preferito di pregare per chi ne ha bisogno.', 'Signore, insegnami a chiedere nel tuo nome. Amen.', 'Consacrò il Pantheon a Maria e ai martiri.', 'Pietà'),
  'pt': ('São Bonifácio IV, papa', 'O papa que dedicou o Panteão aos mártires', 'Hoje pede ao teu santo preferido que reze por quem precisa.', 'Senhor, ensina-me a pedir em teu nome. Amém.', 'Consagrou o Panteão a Maria e aos mártires.', 'Piedade'),
  'fr': ('Saint Boniface IV, pape', 'Le pape qui dédia le Panthéon aux martyrs', 'Aujourd’hui, demande à ton saint préféré de prier pour quelqu’un.', 'Seigneur, apprends-moi à demander en ton nom. Amen.', 'Il consacra le Panthéon à Marie et aux martyrs.', 'Piété'),
  'de': ('Heiliger Bonifatius IV., Papst', 'Der Papst, der das Pantheon den Märtyrern weihte', 'Bitte heute deinen Lieblingsheiligen, für jemanden zu beten.', 'Herr, lehre mich, in deinem Namen zu bitten. Amen.', 'Er weihte das Pantheon Maria und den Märtyrern.', 'Frömmigkeit'),
  'la': ('Sanctus Bonifatius IV, papa', 'Pantheon martyribus dicavit', 'Hodie sanctum tuum pro aliquo ora.', 'Domine, doce me in nomine tuo petere. Amen.', 'S. Maria ad Martyres.', 'Pietas')},
 'bookShort': ('De communione sanctorum', 'Franciscus'),
 'names': {'la': 'Bonifatius', 'es': 'Bonifacio', 'it': 'Bonifacio', 'pt': 'Bonifácio', 'fr': 'Boniface', 'en': 'Boniface', 'de': 'Bonifatius', 'pl': 'Bonifacy', 'tl': 'Bonifacio', 'sw': 'Bonifasi'},
 'feast': k('8 de mayo', 'May 8', '8 maggio', '8 de maio', '8 mai', '8. Mai', 'VIII Idus Maias'),
 'places': [
  {'lat': 41.8986, 'lon': 12.4769, 'year': '609', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, el Panteón', 'Santa María y todos los mártires.'), ('en', 'Rome, the Pantheon', 'Saint Mary and all the martyrs.'), ('it', 'Roma, il Pantheon', 'Santa Maria ad Martyres.'), ('pt', 'Roma, o Panteão', 'Santa Maria dos Mártires.'), ('fr', 'Rome, le Panthéon', 'Sainte-Marie-aux-Martyrs.'), ('de', 'Rom, Pantheon', 'Santa Maria ad Martyres.'), ('la', 'Roma, Pantheon', 'S. Maria ad Martyres.')]}},
  {'lat': 41.9022, 'lon': 12.4539, 'year': '615', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, San Pedro', 'Donde descansa.'), ('en', 'Rome, Saint Peter’s', 'Where he rests.'), ('it', 'Roma, San Pietro', 'Vi riposa.'), ('pt', 'Roma, São Pedro', 'Ali repousa.'), ('fr', 'Rome, Saint-Pierre', 'Il y repose.'), ('de', 'Rom, Petersdom', 'Hier ruht er.'), ('la', 'Roma, S. Petrus', 'Hic quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Bonifacio IV', 'lead': '«Tu es Petrus», de Palestrina, por un sucesor de Pedro; «Justorum animae», de Byrd, «las almas de los justos están en las manos de Dios», por los mártires del Panteón, y «Ave maris stella», el himno a la Virgen, a quien dedicó aquella iglesia.'},
                'en': {'title': 'Music for Saint Boniface IV', 'lead': 'Palestrina’s “Tu es Petrus,” for a successor of Peter; Byrd’s “Justorum animae,” “the souls of the just are in the hand of God,” for the martyrs of the Pantheon; and “Ave maris stella,” the hymn to Our Lady, to whom he dedicated that church.'}},
 'hymns': [
  {'title': 'Tu es Petrus · Palestrina', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Tú eres Pedro, y sobre esta piedra edificaré mi Iglesia».', '“You are Peter, and on this rock I will build my Church.”', '', '', '', '', ''),
   'listen': [listen('Coro de la Capilla Sixtina', 'polyphony', 'https://www.youtube.com/watch?v=dPsMQwkDUdo')]},
  {'title': 'Justorum animae · Byrd', 'lang': 'la', 'sub': k('Motete de Todos los Santos', 'All Saints motet', 'Mottetto di Ognissanti', 'Moteto de Todos os Santos', 'Motet de la Toussaint', 'Allerheiligenmotette', 'Motettum'),
   'note': k('«Las almas de los justos están en las manos de Dios»: por los mártires que descansan en el Panteón.', '“The souls of the just are in the hand of God”: for the martyrs who rest in the Pantheon.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=y7P1Zs_27es')]},
  {'title': 'Ave maris stella', 'lang': 'la', 'sub': k('Himno mariano', 'Marian hymn', 'Inno mariano', 'Hino mariano', 'Hymne marial', 'Marienhymnus', 'Hymnus'),
   'note': k('«Salve, estrella del mar»: por Santa María de los Mártires, el nombre cristiano del Panteón.', '“Hail, star of the sea”: for Saint Mary of the Martyrs, the Pantheon’s Christian name.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=83VCRk8nMkw')]}],
 'playlistLabel': k('San Bonifacio IV: escucha las tres piezas seguidas', 'Saint Boniface IV: play all three pieces', 'San Bonifacio IV: ascolta tutti i brani', 'São Bonifácio IV: ouve todas as peças', 'Saint Boniface IV : écoute les trois pièces', 'Hl. Bonifatius IV.: alle Stücke anhören', 'S. Bonifatius IV: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'La comunión de los santos', 'paras': [
   'El 30 de octubre de 2013, en vísperas de Todos los Santos, el papa Francisco dedicó su audiencia general a la comunión de los santos, una verdad que rezamos en el Credo.',
   'Explica que los santos, en este sentido, son todos los que creen en Jesús y están unidos a él en la Iglesia por el Bautismo.',
   'La Iglesia es ante todo comunión con Dios: una relación de amor con Cristo y con el Padre en el Espíritu Santo. De allí nace una vida fraterna que nos acerca unos a otros.',
   'El Papa dice que todos somos frágiles y tenemos límites. Por eso la fe se sostiene con la ayuda de los demás, sobre todo en los momentos difíciles, y no conviene aislarse.',
   'Esta comunión no se rompe con el final de la vida terrena: une a los que peregrinamos en la tierra, a las almas del purgatorio y a los santos del cielo.',
   'Esta comunión entre tierra y cielo se realiza especialmente en la oración de intercesión: rezamos unos por otros, y los santos rezan por nosotros.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'The communion of saints', 'paras': [
   'On October 30, 2013, on the eve of All Saints, Pope Francis devoted his general audience to the communion of saints, a truth we pray in the Creed.',
   'He explains that the saints, in this sense, are all who believe in Jesus and are united to him in the Church through Baptism.',
   'The Church is above all communion with God: a relationship of love with Christ and with the Father in the Holy Spirit. From it comes a fraternal life that draws us close to one another.',
   'The Pope says we are all fragile and have limits. That is why faith is sustained by the help of others, above all in hard times, and it is better not to isolate ourselves.',
   'This communion is not broken when earthly life ends: it unites those of us on pilgrimage on earth, the souls in purgatory and the saints in heaven.',
   'This communion between earth and heaven is lived especially in the prayer of intercession: we pray for one another, and the saints pray for us.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
