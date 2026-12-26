import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 6 de mayo de 2027: jueves de la VI semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-06'}
VN = {'label': 'Vatican News · Santos del 6 de mayo: Santos Mariano y Santiago, mártires', 'url': 'https://www.vaticannews.va/es/santos/05/06.html'}
FR = {'label': 'Francisco · Audiencia general del 19 de abril de 2023: los mártires, testigos de Cristo (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/audiences/2023/documents/20230419-udienza-generale.html'}
FREN = {'label': 'Pope Francis · General Audience, April 19, 2023: the martyrs, witnesses of Christ (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/audiences/2023/documents/20230419-udienza-generale.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / dentro de poco ya no me veréis, / y dentro de otro poco me volveréis a ver. / Vosotros lloraréis y os lamentaréis, / mientras el mundo se alegrará; / vosotros estaréis tristes, / pero vuestra tristeza se convertirá en alegría. // '
      'Hoy Pablo llegó a Corinto, / se quedó en casa de Aquila y Priscila, / porque eran del mismo oficio, / fabricantes de tiendas, / y trabajaba con ellos. / Cada sábado hablaba en la sinagoga, / y Crispo, el jefe de la sinagoga, / creyó en el Señor con toda su familia. // '
      'Señor, / tú conoces mis tristezas. / Conviértelas hoy en alegría, / y que en mi trabajo de cada día / yo también hable de ti. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor revela a las naciones su salvación. // '
      'Hoy recordamos a los santos Mariano y Santiago, / dos jóvenes del norte de África, / un diácono y un lector, / que en el año doscientos cincuenta y nueve / dieron la vida por Cristo / animando a sus compañeros a seguir firmes en la fe. // '
      'Esta noche, / antes de dormir, / reza por un amigo que necesita ánimo. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: a little while and you will no longer see me, and again a little while later and you will see me. You will weep and mourn, while the world rejoices; you will grieve, but your grief will become joy. Today Paul came to Corinth and stayed with Aquila and Priscilla, because they were of the same trade, tentmakers, and he worked with them. '
         'Every sabbath he spoke in the synagogue, and Crispus, the synagogue official, came to believe in the Lord along with his entire household. Lord, you know my sorrows. Turn them into joy today, and in my daily work may I also speak of you. Amen.')

D = {'date': '2027-05-06', 'slug': 'santos-mariano-y-santiago', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santos Mariano y Santiago, mártires', 'title': 'Firmes en la fe', 'am': AM, 'pm': PM,
  'liturgy': 'Jueves de la VI semana de Pascua · Hch 18,1-8; Sal 97; Jn 16,16-20',
  'virtue': 'Perseverancia',
  'gesture': 'Hoy anima a alguien que está pasando un momento difícil.',
  'life': ['Mariano y Santiago eran dos jóvenes cristianos del norte de África, en la antigua Numidia, en la actual Argelia. Mariano era diácono y Santiago era lector de la Iglesia.',
           'Habían escapado a la persecución del emperador Decio, pero pocos años después, en tiempos del emperador Valeriano, fueron detenidos con otros cristianos.',
           'En la prisión no se dejaron vencer por el miedo: animaban a sus compañeros a seguir firmes en la fe. Según el relato antiguo de su pasión, escrito por un compañero que los conoció, rezaban y se consolaban unos a otros.',
           'En el año 259, en Lambesa, en Numidia, dieron la vida por Cristo junto con otros cristianos. La Iglesia de África los veneró desde el principio como testigos de la esperanza.'],
  'facts': ['Mariano era diácono y Santiago era lector.', 'Animaban a sus compañeros a seguir firmes en la fe.', 'Dieron la vida por Cristo en Lambesa, Numidia, en el año 259.'],
  'book': {'title': 'Los mártires, testigos de Cristo', 'author': 'Francisco, 2023', 'quote': 'La palabra «martirio» deriva del griego martyria, que significa precisamente testimonio.', 'cite': 'Audiencia general del 19 de abril de 2023', 'note': 'Una de las catequesis del papa Francisco sobre el celo apostólico, dedicada a los mártires.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Mariano viene del latín «Marianus», de la familia romana Mario. Santiago viene de «Sant Iacob», San Jacobo.'},
 'en': {'name': 'Saints Marian and James, Martyrs', 'title': 'Firm in the faith', 'prayer': PR_EN,
  'liturgy': 'Thursday of the Sixth Week of Easter · Acts 18:1-8; Ps 98; Jn 16:16-20',
  'virtue': 'Perseverance',
  'gesture': 'Today encourage someone who is going through a hard time.',
  'life': ['Marian and James were two young Christians of North Africa, in ancient Numidia, present-day Algeria. Marian was a deacon and James was a lector of the Church.',
           'They had escaped the persecution of the emperor Decius, but a few years later, under the emperor Valerian, they were arrested with other Christians.',
           'In prison they were not overcome by fear: they encouraged their companions to stay firm in the faith. According to the ancient account of their passion, written by a companion who knew them, they prayed and comforted one another.',
           'In the year 259, at Lambaesis in Numidia, they gave their lives for Christ together with other Christians. The Church of Africa venerated them from the beginning as witnesses of hope.'],
  'facts': ['Marian was a deacon and James was a lector.', 'They encouraged their companions to stay firm in the faith.', 'They gave their lives for Christ at Lambaesis, Numidia, in 259.'],
  'book': {'title': 'The martyrs, witnesses of Christ', 'author': 'Pope Francis, 2023', 'quote': '', 'cite': '', 'note': 'One of Pope Francis’s catecheses on apostolic zeal, devoted to the martyrs.'},
  'sources': [FREN],
  'nameNote': 'Marian comes from the Latin “Marianus,” from the Roman family Marius. James comes from Jacob.'},
 'short': {
  'it': ('Santi Mariano e Giacomo, martiri', 'Saldi nella fede', 'Oggi incoraggia chi sta passando un momento difficile.', 'Signore, cambia la mia tristezza in gioia. Amen.', 'Diacono e lettore, testimoni nel 259.', 'Perseveranza'),
  'pt': ('Santos Mariano e Tiago, mártires', 'Firmes na fé', 'Hoje anima alguém que passa por um momento difícil.', 'Senhor, muda a minha tristeza em alegria. Amém.', 'Diácono e leitor, testemunhas em 259.', 'Perseverança'),
  'fr': ('Saints Marien et Jacques, martyrs', 'Fermes dans la foi', 'Aujourd’hui, encourage quelqu’un qui traverse un moment difficile.', 'Seigneur, change ma tristesse en joie. Amen.', 'Diacre et lecteur, témoins en 259.', 'Persévérance'),
  'de': ('Heilige Marianus und Jakobus, Märtyrer', 'Fest im Glauben', 'Ermutige heute jemanden, der es gerade schwer hat.', 'Herr, verwandle meine Trauer in Freude. Amen.', 'Diakon und Lektor, Zeugen im Jahr 259.', 'Beharrlichkeit'),
  'la': ('Sancti Marianus et Iacobus, martyres', 'Firmi in fide', 'Hodie aliquem in angustia conforta.', 'Domine, tristitiam meam in gaudium verte. Amen.', 'Diaconus et lector.', 'Perseverantia')},
 'bookShort': ('De martyribus', 'Franciscus'),
 'names': {'la': 'Marianus', 'es': 'Mariano', 'it': 'Mariano', 'pt': 'Mariano', 'fr': 'Marien', 'en': 'Marian', 'de': 'Marianus', 'pl': 'Marian', 'tl': 'Mariano', 'sw': 'Mariano'},
 'feast': k('6 de mayo', 'May 6', '6 maggio', '6 de maio', '6 mai', '6. Mai', 'Pridie Nonas Maias'),
 'places': [
  {'lat': 35.4889, 'lon': 6.2556, 'year': '259', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lambesa, Numidia', 'Donde dieron testimonio.'), ('en', 'Lambaesis, Numidia', 'Where they bore witness.'), ('it', 'Lambesi, Numidia', 'Luogo del martirio.'), ('pt', 'Lambese, Numídia', 'Lugar do testemunho.'), ('fr', 'Lambèse, Numidie', 'Lieu du témoignage.'), ('de', 'Lambaesis, Numidien', 'Ort ihres Zeugnisses.'), ('la', 'Lambaesis', 'Locus martyrii.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los santos Mariano y Santiago', 'lead': '«Sanctorum meritis», el himno de los mártires; el «Te Deum», que alaba a Dios con «el blanco ejército de los mártires», y «Cantate Domino», de Hassler, sobre el salmo de hoy: cantad al Señor un cántico nuevo.'},
                'en': {'title': 'Music for Saints Marian and James', 'lead': '“Sanctorum meritis,” the hymn of martyrs; the “Te Deum,” which praises God with “the white-robed army of martyrs”; and Hassler’s “Cantate Domino,” on today’s psalm: sing to the Lord a new song.'}},
 'hymns': [
  {'title': 'Sanctorum meritis', 'lang': 'la', 'sub': k('Himno de los mártires', 'Hymn of martyrs', 'Inno dei martiri', 'Hino dos mártires', 'Hymne des martyrs', 'Märtyrerhymnus', 'Hymnus'),
   'note': k('«Cantemos los méritos de los santos»: el himno de vísperas de varios mártires.', '“Let us sing the merits of the saints”: the Vespers hymn of several martyrs.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=q27h0GZ_Xu0')]},
  {'title': 'Te Deum', 'lang': 'la', 'sub': k('Himno de acción de gracias', 'Hymn of thanksgiving', 'Inno di ringraziamento', 'Hino de ação de graças', 'Hymne d’action de grâces', 'Dankhymnus', 'Hymnus'),
   'note': k('«A ti te alaba el blanco ejército de los mártires».', '“The white-robed army of martyrs praises you.”', '', '', '', '', ''),
   'listen': [listen('Cantus Planus Gregorian', 'chant', 'https://www.youtube.com/watch?v=N88eBGitrxA')]},
  {'title': 'Cantate Domino · Hassler', 'lang': 'la', 'sub': k('Motete sobre el salmo 96', 'Motet on Psalm 96', 'Mottetto sul salmo 96', 'Moteto sobre o salmo 96', 'Motet sur le psaume 96', 'Motette über Psalm 96', 'Motettum'),
   'note': k('«Cantad al Señor un cántico nuevo»: el salmo de hoy anuncia la salvación a las naciones.', '“Sing to the Lord a new song”: today’s psalm proclaims salvation to the nations.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'polyphony', 'https://www.youtube.com/watch?v=La18GUTn1PI')]}],
 'playlistLabel': k('Mariano y Santiago: escucha las tres piezas seguidas', 'Marian and James: play all three pieces', 'Mariano e Giacomo: ascolta tutti i brani', 'Mariano e Tiago: ouve todas as peças', 'Marien et Jacques : écoute les trois pièces', 'Marianus und Jakobus: alle Stücke anhören', 'Marianus et Iacobus: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'Los mártires, testigos de Cristo', 'paras': [
   'El 19 de abril de 2023, en su serie de catequesis sobre el celo apostólico, el papa Francisco habló no de un santo, sino de todos los mártires.',
   'Explica que la palabra martirio viene del griego martyria, que significa testimonio. Al principio se usaba para todo cristiano que daba testimonio de Jesús con su vida; después pasó a nombrar a quienes llegan a derramar su sangre por él.',
   'Los mártires no son héroes aislados: son frutos maduros de la viña del Señor, que es la Iglesia. Nacen de la Eucaristía, donde aprenden de Cristo a darse por los demás.',
   'El Papa recuerda la enseñanza del Concilio: el martirio es el testimonio supremo del amor. Y señala que los mártires rezan por quienes los persiguen.',
   'Dice que hoy hay más mártires que en los primeros siglos, y que los cristianos siguen siendo perseguidos en muchas partes del mundo.',
   'Termina pidiendo que todos los santos mártires sean semillas de paz y de reconciliación entre los pueblos, y recuerda que nunca se debe hacer violencia en nombre de Dios, porque ante él todos somos hermanos.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'The martyrs, witnesses of Christ', 'paras': [
   'On April 19, 2023, in his series of catecheses on apostolic zeal, Pope Francis spoke not of one saint but of all the martyrs.',
   'He explains that the word martyrdom comes from the Greek martyria, which means testimony. At first it was used for every Christian who bore witness to Jesus with their life; later it came to name those who go as far as shedding their blood for him.',
   'Martyrs are not isolated heroes: they are mature fruits of the Lord’s vineyard, which is the Church. They are born from the Eucharist, where they learn from Christ to give themselves for others.',
   'The Pope recalls the Council’s teaching: martyrdom is the supreme witness of love. And he notes that martyrs pray for those who persecute them.',
   'He says there are more martyrs today than in the first centuries, and that Christians are still persecuted in many parts of the world.',
   'He closes asking that all the holy martyrs be seeds of peace and reconciliation among peoples, and recalls that violence must never be done in God’s name, because before him we are all brothers and sisters.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
