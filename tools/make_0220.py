import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 20 de febrero de 2027: sábado de la I semana de Cuaresma, con la conmemoración de los santos Francisco y Jacinta Marto', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-20'}
JP = {'label': 'Juan Pablo II · Homilía en la beatificación de Francisco y Jacinta, Fátima, 13 de mayo de 2000 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/homilies/2000/documents/hf_jp-ii_hom_20000513_beatification-fatima.html'}
JPEN = {'label': 'John Paul II · Homily at the beatification of Francisco and Jacinta, Fatima, May 13, 2000 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/homilies/2000/documents/hf_jp-ii_hom_20000513_beatification-fatima.html'}
FR = {'label': 'Francisco · Homilía en la canonización de Francisco y Jacinta, Fátima, 13 de mayo de 2017 (vatican.va)', 'url': 'https://vatican.va/content/francesco/es/homilies/2017/documents/papa-francesco_20170513_omelia-pellegrinaggio-fatima.html'}
FREN = {'label': 'Pope Francis · Homily at the canonization of Francisco and Jacinta, Fatima, May 13, 2017 (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/homilies/2017/documents/papa-francesco_20170513_omelia-pellegrinaggio-fatima.html'}
MF = {'label': 'Congregación para la Doctrina de la Fe · El mensaje de Fátima, 26 de junio de 2000, con el comentario teológico del cardenal Joseph Ratzinger (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20000626_message-fatima_sp.html'}
MFEN = {'label': 'Congregation for the Doctrine of the Faith · The Message of Fatima, June 26, 2000, with the theological commentary of Cardinal Joseph Ratzinger (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20000626_message-fatima_en.html'}

AM = ('San Francisco y Santa Jacinta, / pastorcitos de Fátima, / en Portugal. / Cuidaban las ovejas con su prima Lucía / cuando la Virgen María / se les mostró en la Cova da Iria. // '
      'Francisco quería consolar a Jesús, / y pasaba horas rezando / junto a Jesús escondido en el Sagrario. / Jacinta rezaba y ofrecía pequeños sacrificios / por los pecadores / y por el Papa. // '
      'Los dos enfermaron siendo niños / y partieron al cielo muy pronto, / sin quejarse, / con la paz de los que confían. // '
      'Hoy Jesús nos pide: / amen a sus enemigos / y recen por los que los persiguen. // '
      'Señor, / danos un corazón de niño / que rece por todos, / también por los que nos hacen daño. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Esta noche reza la oración que aprendieron los pastorcitos: / Dios mío, / yo creo, / adoro, / espero / y te amo. / Te pido perdón por los que no creen, / no adoran, / no esperan / y no te aman. // '
      'Piensa en alguien que te cae mal, / y pon su nombre en las manos de Dios, / como hacía Jacinta con los pecadores. // '
      'San Francisco y Santa Jacinta, / rueguen por nosotros / y por todos los niños. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Francisco and Saint Jacinta, little shepherds of Fatima, in Portugal. You were tending the sheep with your cousin Lucia when the Virgin Mary showed herself to you at the Cova da Iria. '
         'Francisco wanted to console Jesus, and spent hours praying near the hidden Jesus in the tabernacle. Jacinta prayed and offered small sacrifices for sinners and for the Pope. Both fell ill as children and went to heaven very soon, without complaint, with the peace of those who trust. '
         'Today Jesus asks us: love your enemies and pray for those who persecute you. Lord, give us a child’s heart that prays for everyone, even for those who hurt us. Amen.')

D = {'date': '2027-02-20', 'slug': 'san-francisco-y-santa-jacinta-marto', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'San Francisco y Santa Jacinta Marto', 'title': 'Pastorcitos de Fátima', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la I semana de Cuaresma · Conmemoración de San Francisco y Santa Jacinta Marto · Dt 26,16-19; Sal 119; Mt 5,43-48',
  'virtue': 'La oración por los demás',
  'gesture': 'Hoy reza por alguien que te cae mal.',
  'life': ['Francisco y Jacinta Marto eran hermanos y vivían en Aljustrel, una aldea cerca de Fátima, en Portugal. Francisco nació en 1908 y Jacinta en 1910. Cuidaban las ovejas de la familia con su prima Lucía dos Santos.',
           'Entre mayo y octubre de 1917 los tres niños contaron que la Virgen María se les había mostrado en la Cova da Iria. Les pidió rezar el rosario y ofrecer sacrificios por la conversión de los pecadores. La Iglesia aprobó estas apariciones como revelación privada, que no añade nada a la fe, pero ayuda a vivirla.',
           'Francisco se dedicó sobre todo a consolar a Jesús: pasaba largos ratos rezando ante el Sagrario, al que llamaba «Jesús escondido». Jacinta, impresionada por lo que habían visto, rezaba y ofrecía pequeños sacrificios por los pecadores y por el Papa. Según contó San Juan Pablo II, a una señora que le preguntó quién le había enseñado tan buenos consejos, respondió: «Fue Nuestra Señora».',
           'Los dos enfermaron en la gran epidemia de gripe que siguió a la Primera Guerra Mundial. Francisco partió al cielo en su casa el 4 de abril de 1919. Jacinta partió en un hospital de Lisboa el 20 de febrero de 1920. San Juan Pablo II los beatificó en Fátima el 13 de mayo de 2000, y el papa Francisco los canonizó allí el 13 de mayo de 2017.'],
  'facts': ['Francisco llamaba al Sagrario «Jesús escondido».', 'Su prima Lucía, la tercera vidente, vivió como religiosa hasta 2005.', 'Fueron canonizados en el centenario de la primera aparición.'],
  'book': {'title': 'El mensaje de Fátima', 'author': 'Congregación para la Doctrina de la Fe, 2000', 'quote': 'El corazón abierto a Dios, purificado por la contemplación de Dios, es más fuerte que los fusiles.', 'cite': 'Cardenal Joseph Ratzinger, comentario teológico', 'note': 'El documento con que la Santa Sede publicó en el año 2000 el llamado secreto de Fátima, con el comentario del cardenal Ratzinger, que luego fue Benedicto XVI.'},
  'sources': [EV, JP, FR],
  'nameNote': '«Francisco» quiere decir «el francés», y «Jacinta» viene de la flor del jacinto. En Portugal los llaman «os Pastorinhos».'},
 'en': {'name': 'Saints Francisco and Jacinta Marto', 'title': 'Little shepherds of Fatima', 'prayer': PR_EN,
  'liturgy': 'Saturday of the First Week of Lent · Commemoration of Saints Francisco and Jacinta Marto · Dt 26:16-19; Ps 119; Mt 5:43-48',
  'virtue': 'Praying for others',
  'gesture': 'Today pray for someone you find hard to like.',
  'life': ['Francisco and Jacinta Marto were brother and sister and lived in Aljustrel, a village near Fatima, in Portugal. Francisco was born in 1908 and Jacinta in 1910. They tended the family’s sheep with their cousin Lucia dos Santos.',
           'Between May and October 1917 the three children said that the Virgin Mary had shown herself to them at the Cova da Iria. She asked them to pray the rosary and offer sacrifices for the conversion of sinners. The Church approved these apparitions as a private revelation, which adds nothing to the faith but helps us live it.',
           'Francisco gave himself above all to consoling Jesus: he spent long hours praying before the tabernacle, which he called the “hidden Jesus.” Jacinta, deeply moved by what they had seen, prayed and offered small sacrifices for sinners and for the Pope. As Saint John Paul II recounted, when a lady asked her who had taught her such good advice, she answered: “It was Our Lady.”',
           'Both fell ill in the great influenza epidemic that followed the First World War. Francisco went to heaven at home on April 4, 1919. Jacinta went to heaven in a Lisbon hospital on February 20, 1920. Saint John Paul II beatified them at Fatima on May 13, 2000, and Pope Francis canonized them there on May 13, 2017.'],
  'facts': ['Francisco called the tabernacle the “hidden Jesus.”', 'Their cousin Lucia, the third seer, lived as a religious sister until 2005.', 'They were canonized on the centenary of the first apparition.'],
  'book': {'title': 'The Message of Fatima', 'author': 'Congregation for the Doctrine of the Faith, 2000', 'quote': '', 'cite': '', 'note': 'The document with which the Holy See published the so-called secret of Fatima in 2000, with the commentary of Cardinal Ratzinger, later Benedict XVI.'},
  'sources': [JPEN, FREN, MFEN],
  'nameNote': '“Francisco” means “the Frenchman,” and “Jacinta” comes from the hyacinth flower. In Portugal they are called “os Pastorinhos,” the little shepherds.'},
 'namesTitle': {'es': 'Qué significa «pastorcitos»', 'la': 'Quid significet «pastorculi»', 'en': 'What “little shepherds” means', 'it': 'Che cosa significa «pastorelli»', 'pt': 'O que significa «pastorinhos»', 'fr': 'Ce que signifie « petits bergers »', 'de': 'Was „Hirtenkinder“ bedeutet', 'pl': 'Co znaczy „pastuszkowie”', 'tl': 'Ano ang kahulugan ng «maliliit na pastol»', 'sw': 'Maana ya «wachungaji wadogo»'},
 'short': {
  'it': ('Santi Francesco e Giacinta Marto', 'Pastorelli di Fatima', 'Oggi prega per qualcuno che ti è antipatico.', 'Santi Francesco e Giacinta, pregate per noi. Amen.', 'I due fratelli pastori di Fatima.', 'La preghiera per gli altri'),
  'pt': ('São Francisco e Santa Jacinta Marto', 'Pastorinhos de Fátima', 'Hoje reza por alguém de quem não gostas.', 'São Francisco e Santa Jacinta, rogai por nós. Amém.', 'Os dois irmãos pastores de Fátima.', 'A oração pelos outros'),
  'fr': ('Saints François et Jacinthe Marto', 'Petits bergers de Fatima', 'Aujourd’hui, prie pour quelqu’un qui t’agace.', 'Saints François et Jacinthe, priez pour nous. Amen.', 'Les deux petits bergers de Fatima.', 'La prière pour les autres'),
  'de': ('Heilige Francisco und Jacinta Marto', 'Hirtenkinder von Fátima', 'Bete heute für jemanden, den du nicht magst.', 'Heilige Francisco und Jacinta, bittet für uns. Amen.', 'Die beiden Hirtenkinder von Fátima.', 'Das Gebet für andere'),
  'la': ('Sancti Franciscus et Hyacintha Marto', 'Pastorculi Fatimenses', 'Hodie ora pro eo qui tibi displicet.', 'Sancti Francisce et Hyacintha, orate pro nobis. Amen.', 'Duo fratres pastores Fatimae.', 'Oratio pro aliis')},
 'bookShort': ('El mensaje de Fátima', 'Congregatio pro Doctrina Fidei'),
 'names': {'la': 'Pastorculi', 'es': 'Pastorcitos', 'it': 'Pastorelli', 'pt': 'Pastorinhos', 'fr': 'Petits bergers', 'en': 'Little shepherds', 'de': 'Hirtenkinder', 'pl': 'Pastuszkowie', 'tl': 'Maliliit na pastol', 'sw': 'Wachungaji wadogo'},
 'feast': k('20 de febrero', 'February 20', '20 febbraio', '20 de fevereiro', '20 février', '20. Februar', 'X Kalendas Martias'),
 'places': [
  {'lat': 39.6317, 'lon': -8.6726, 'year': '1917', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Fátima, Portugal', 'La Cova da Iria, donde los tres niños vieron a la Virgen.'), ('en', 'Fatima, Portugal', 'The Cova da Iria, where the three children saw the Virgin.'), ('it', 'Fatima', 'Cova da Iria.'), ('pt', 'Fátima', 'Cova da Iria.'), ('fr', 'Fatima', 'Cova da Iria.'), ('de', 'Fátima', 'Cova da Iria.'), ('la', 'Fatima', 'Cova da Iria.')]}},
  {'lat': 38.7259, 'lon': -9.1364, 'year': '1920', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Lisboa', 'Allí partió al cielo Jacinta.'), ('en', 'Lisbon', 'Jacinta went to heaven here.'), ('it', 'Lisbona', 'Giacinta.'), ('pt', 'Lisboa', 'Jacinta.'), ('fr', 'Lisbonne', 'Jacinthe.'), ('de', 'Lissabon', 'Jacinta.'), ('la', 'Olisipo', 'Hyacintha.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los pastorcitos', 'lead': 'El «Avé de Fátima», que cantan los peregrinos en el santuario, la oración que el ángel enseñó a los tres niños, y el «Adoro te devote» ante Jesús escondido en el Sagrario, al que tanto rezaba Francisco.'},
                'en': {'title': 'Music for the little shepherds', 'lead': 'The “Avé de Fátima,” sung by pilgrims at the shrine, the prayer the angel taught the three children, and “Adoro te devote” before the hidden Jesus in the tabernacle, to whom Francisco prayed so much.'}},
 'hymns': [
  {'title': 'A treze de Maio (Avé de Fátima)', 'lang': 'pt', 'sub': k('Canto popular portugués', 'Portuguese hymn', 'Canto popolare portoghese', 'Cântico popular português', 'Cantique populaire portugais', 'Portugiesisches Lied', 'Canticum Lusitanum'),
   'note': k('«El trece de mayo, en la Cova da Iria»: el canto con estribillo de avemarías que acompaña las procesiones de las velas en Fátima.', '“On the thirteenth of May, at the Cova da Iria”: the hymn with its Ave Maria refrain that accompanies the candlelight processions at Fatima.', '', '', '', '', ''),
   'listen': [listen('Paróquia Santo Afonso de Ligório, Belo Horizonte', 'choir', 'https://www.youtube.com/watch?v=9Fvp81W6HFk')]},
  {'title': 'Meu Deus, eu creio, adoro, espero e amo-vos', 'lang': 'pt', 'sub': k('La oración del ángel', 'The angel’s prayer', 'La preghiera dell’angelo', 'A oração do anjo', 'La prière de l’ange', 'Das Gebet des Engels', 'Oratio angeli'),
   'note': k('Según las Memorias de Lucía, un ángel enseñó esta oración a los tres niños en 1916: «Dios mío, yo creo, adoro, espero y te amo».', 'According to Lucia’s Memoirs, an angel taught this prayer to the three children in 1916: “My God, I believe, I adore, I hope and I love you.”', '', '', '', '', ''),
   'listen': [listen('Pedro Felipe', 'voice', 'https://www.youtube.com/watch?v=cZPTouFBYi8')]},
  {'title': 'Adoro te devote', 'lang': 'la', 'sub': k('Himno eucarístico de Santo Tomás de Aquino', 'Eucharistic hymn of Saint Thomas Aquinas', 'Inno eucaristico di san Tommaso', 'Hino eucarístico de São Tomás', 'Hymne eucharistique de saint Thomas', 'Eucharistischer Hymnus des hl. Thomas', 'Hymnus eucharisticus'),
   'note': k('«Te adoro con devoción, Dios escondido»: el himno al Jesús escondido del Sagrario, a quien Francisco quería consolar.', '“I adore you devoutly, hidden God”: the hymn to the hidden Jesus of the tabernacle, whom Francisco wanted to console.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=SC9Ycn-cHBo')]}],
 'playlistLabel': k('Pastorcitos de Fátima: escucha las tres piezas seguidas', 'Little shepherds of Fatima: play all three pieces', 'Pastorelli di Fatima: ascolta tutti i brani', 'Pastorinhos de Fátima: ouve todas as peças', 'Petits bergers de Fatima : écoute les trois pièces', 'Hirtenkinder von Fátima: alle Stücke anhören', 'Pastorculi Fatimenses: omnia audi'),
 'bookDeep': {'links': [MF | {'lang': 'es'}, MFEN | {'lang': 'en'}],
  'es': {'title': 'El mensaje de Fátima', 'paras': [
   'El 26 de junio de 2000 la Congregación para la Doctrina de la Fe publicó este documento, después de que San Juan Pablo II beatificara a Francisco y Jacinta. En él la Santa Sede dio a conocer el texto completo de lo que se ha llamado el secreto de Fátima.',
   'Lo presenta el entonces secretario de la Congregación, Tarcisio Bertone. Después vienen las tres partes del secreto, tal como las escribió Sor Lucía: las dos primeras en su tercera memoria, de 1941, y la tercera en una carta fechada en Tuy en 1944.',
   'Siguen una carta de Juan Pablo II a Sor Lucía, el relato de un encuentro con ella en abril de 2000 y el comunicado que leyó en Fátima el cardenal Angelo Sodano el día de la beatificación.',
   'La parte más larga es el comentario teológico del cardenal Joseph Ratzinger, que luego fue Benedicto XVI. Explica con sencillez qué es una revelación privada: no completa la Revelación de Cristo, sino que ayuda a vivirla mejor en un momento de la historia.',
   'Ratzinger se detiene en el triple grito del ángel, «¡Penitencia, penitencia, penitencia!», como palabra clave del mensaje: una llamada a la conversión y a la fe. Y explica la promesa de la Virgen, «mi Corazón Inmaculado triunfará», con una frase luminosa: el corazón abierto a Dios, purificado por la contemplación de Dios, es más fuerte que los fusiles.',
   'Para quien quiere conocer a los pastorcitos, el documento ayuda a mirar Fátima sin curiosidad ni miedo, con la mirada de la Iglesia: lo central es la oración, la conversión y la confianza en el amor de Dios.',
   'El texto completo está gratis en la página del Vaticano. El comentario de Ratzinger se lee en media hora.']},
  'en': {'title': 'The Message of Fatima', 'paras': [
   'On June 26, 2000, the Congregation for the Doctrine of the Faith published this document, after Saint John Paul II had beatified Francisco and Jacinta. In it the Holy See made known the full text of what has been called the secret of Fatima.',
   'It is introduced by the then secretary of the Congregation, Tarcisio Bertone. Then come the three parts of the secret, as Sister Lucia wrote them: the first two in her third memoir, of 1941, and the third in a letter dated at Tuy in 1944.',
   'There follow a letter from John Paul II to Sister Lucia, an account of a meeting with her in April 2000, and the communiqué read at Fatima by Cardinal Angelo Sodano on the day of the beatification.',
   'The longest part is the theological commentary of Cardinal Joseph Ratzinger, later Benedict XVI. He explains simply what a private revelation is: it does not complete the Revelation of Christ, but helps us live it more fully at a given moment of history.',
   'Ratzinger dwells on the angel’s threefold cry, “Penance, penance, penance!”, as the key word of the message: a call to conversion and faith. And he explains Our Lady’s promise, “my Immaculate Heart will triumph,” with a luminous sentence: the heart open to God, purified by the contemplation of God, is stronger than guns.',
   'For anyone who wants to know the little shepherds, the document helps us look at Fatima without curiosity or fear, with the eyes of the Church: what matters is prayer, conversion and trust in God’s love.',
   'The full text is free on the Vatican website, in English and Spanish. Ratzinger’s commentary can be read in half an hour.']}}}

if __name__ == '__main__':
    build(D)
