import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 29 de abril de 2027: Santa Catalina de Siena', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-29'}
VN = {'label': 'Vatican News · Santos del 29 de abril: Santa Catalina de Siena', 'url': 'https://www.vaticannews.va/es/santos/04/29.html'}
CS = {'label': 'Benedicto XVI · Audiencia general del 24 de noviembre de 2010: Santa Catalina de Siena (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2010/documents/hf_ben-xvi_aud_20101124.html'}
CSEN = {'label': 'Benedict XVI · General Audience, November 24, 2010: Saint Catherine of Siena (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2010/documents/hf_ben-xvi_aud_20101124.html'}

AM = ('Señor Jesús, / hoy diste gracias al Padre y dijiste: / te alabo, Padre, Señor del cielo y de la tierra, / porque has escondido estas cosas a los sabios y entendidos, / y las has revelado a la gente sencilla. // '
      'Venid a mí todos los que estáis cansados y agobiados, / y yo os aliviaré. / Cargad con mi yugo / y aprended de mí, / que soy manso y humilde de corazón, / y encontraréis descanso para vuestras almas. / Porque mi yugo es suave / y mi carga ligera. // '
      'Y San Juan nos dice hoy: / Dios es luz, / y en él no hay tiniebla alguna. / Si caminamos en la luz, / estamos unidos unos con otros. // '
      'Señor, / hoy vengo a ti con mi cansancio. / Hazme sencillo para conocerte, / y dame tu descanso. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / bendice, alma mía, al Señor, / y no olvides sus beneficios. // '
      'Hoy recordamos a Santa Catalina de Siena, / una joven que casi no había estudiado / y que aconsejó a papas y a reyes, / porque había aprendido todo en la oración. / Es doctora de la Iglesia y patrona de Europa. // '
      'Esta noche, / antes de dormir, / reza por el papa y por la paz. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you gave thanks to the Father and said: I praise you, Father, Lord of heaven and earth, for although you have hidden these things from the wise and the learned, you have revealed them to the childlike. Come to me, all you who labor and are burdened, and I will give you rest. '
         'Take my yoke upon you and learn from me, for I am meek and humble of heart, and you will find rest for yourselves. For my yoke is easy and my burden light. And Saint John tells us today: God is light, and in him there is no darkness at all. If we walk in the light, we have fellowship with one another. Lord, today I come to you with my weariness. Make me simple so as to know you, and give me your rest. Amen.')

D = {'date': '2027-04-29', 'slug': 'santa-catalina-de-siena', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'Santa Catalina de Siena', 'title': 'La joven que aconsejó a los papas', 'am': AM, 'pm': PM,
  'liturgy': 'Santa Catalina de Siena, virgen y doctora de la Iglesia · 1 Jn 1,5–2,2; Sal 102; Mt 11,25-30',
  'virtue': 'Amor a la Iglesia',
  'gesture': 'Hoy reza por el papa y por un sacerdote que conoces.',
  'life': ['Catalina Benincasa nació en Siena, en Italia, en 1347. Su familia era numerosa y su padre era tintorero. Desde niña sintió que Dios la llamaba a darle toda su vida, y entró en la Orden Tercera de Santo Domingo, las mantellate, viviendo en su propia casa.',
           'Pasaba largas horas en oración y servía a los pobres y a los enfermos, también en tiempos de peste. A su alrededor se formó un grupo de amigos y discípulos, laicos, sacerdotes y religiosos, que la llamaban «mamma».',
           'Aunque casi no había estudiado, dictó cientos de cartas y un libro, el Diálogo. Trabajó por la paz entre las ciudades italianas y animó al papa Gregorio XI a dejar Aviñón y volver a Roma, cosa que hizo en 1377.',
           'Partió a la casa del Padre en Roma el 29 de abril de 1380, con treinta y tres años. Pablo VI la proclamó doctora de la Iglesia en 1970, y San Juan Pablo II la nombró copatrona de Europa en 1999.'],
  'facts': ['Santa Catalina nació en Siena en 1347.', 'Animó al papa Gregorio XI a volver de Aviñón a Roma.', 'Es doctora de la Iglesia y copatrona de Europa.'],
  'book': {'title': 'Santa Catalina de Siena', 'author': 'Benedicto XVI, 2010', 'quote': 'Haced memoria de Cristo crucificado, Dios y hombre.', 'cite': 'Santa Catalina, citada en la audiencia general del 24 de noviembre de 2010', 'note': 'La catequesis de Benedicto XVI sobre Santa Catalina, la mujer que amó a Cristo y a la Iglesia con todas sus fuerzas.'},
  'sources': [EV, VN, CS],
  'nameNote': 'Catalina viene del griego «katharós»: pura.'},
 'en': {'name': 'Saint Catherine of Siena', 'title': 'The young woman who counseled popes', 'prayer': PR_EN,
  'liturgy': 'Saint Catherine of Siena, virgin and doctor of the Church · 1 Jn 1:5–2:2; Ps 103; Mt 11:25-30',
  'virtue': 'Love for the Church',
  'gesture': 'Today pray for the pope and for a priest you know.',
  'life': ['Catherine Benincasa was born in Siena, in Italy, in 1347. Her family was large and her father was a dyer. From childhood she felt God calling her to give him her whole life, and she entered the Third Order of Saint Dominic, the mantellate, living in her own home.',
           'She spent long hours in prayer and served the poor and the sick, also in times of plague. Around her a group of friends and disciples gathered, lay people, priests and religious, who called her “mamma.”',
           'Though she had hardly studied, she dictated hundreds of letters and a book, the Dialogue. She worked for peace among the Italian cities and urged Pope Gregory XI to leave Avignon and return to Rome, which he did in 1377.',
           'She went home to the Father in Rome on April 29, 1380, at thirty-three. Paul VI proclaimed her a doctor of the Church in 1970, and Saint John Paul II named her co-patron of Europe in 1999.'],
  'facts': ['Saint Catherine was born in Siena in 1347.', 'She urged Pope Gregory XI to return from Avignon to Rome.', 'She is a doctor of the Church and co-patron of Europe.'],
  'book': {'title': 'Saint Catherine of Siena', 'author': 'Benedict XVI, 2010', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Catherine, the woman who loved Christ and the Church with all her strength.'},
  'sources': [CSEN],
  'nameNote': 'Catherine comes from the Greek “katharos”: pure.'},
 'short': {
  'it': ('Santa Caterina da Siena', 'La giovane che consigliò i papi', 'Oggi prega per il papa e per un sacerdote che conosci.', 'Signore, vengo a te con la mia stanchezza. Amen.', 'È dottore della Chiesa e patrona d’Europa.', 'Amore per la Chiesa'),
  'pt': ('Santa Catarina de Sena', 'A jovem que aconselhou os papas', 'Hoje reza pelo papa e por um sacerdote que conheças.', 'Senhor, venho a ti com o meu cansaço. Amém.', 'É doutora da Igreja e padroeira da Europa.', 'Amor à Igreja'),
  'fr': ('Sainte Catherine de Sienne', 'La jeune femme qui conseilla les papes', 'Aujourd’hui, prie pour le pape et pour un prêtre que tu connais.', 'Seigneur, je viens à toi avec ma fatigue. Amen.', 'Docteur de l’Église et patronne de l’Europe.', 'Amour de l’Église'),
  'de': ('Heilige Katharina von Siena', 'Die junge Frau, die Päpste beriet', 'Bete heute für den Papst und für einen Priester, den du kennst.', 'Herr, ich komme zu dir mit meiner Müdigkeit. Amen.', 'Kirchenlehrerin und Patronin Europas.', 'Liebe zur Kirche'),
  'la': ('Sancta Catharina Senensis', 'Virgo quae pontificibus consuluit', 'Hodie pro papa ora.', 'Domine, venio ad te. Amen.', 'Doctor Ecclesiae, patrona Europae.', 'Amor Ecclesiae')},
 'bookShort': ('Sancta Catharina Senensis', 'Benedictus XVI'),
 'names': {'la': 'Catharina', 'es': 'Catalina', 'it': 'Caterina', 'pt': 'Catarina', 'fr': 'Catherine', 'en': 'Catherine', 'de': 'Katharina', 'pl': 'Katarzyna', 'tl': 'Catalina', 'sw': 'Katarina'},
 'feast': k('29 de abril', 'April 29', '29 aprile', '29 de abril', '29 avril', '29. April', 'III Kalendas Maias'),
 'places': [
  {'lat': 43.3186, 'lon': 11.3307, 'year': '1347', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Siena', 'Su ciudad natal.'), ('en', 'Siena', 'Her birthplace.'), ('it', 'Siena', 'Città natale.'), ('pt', 'Siena', 'Cidade natal.'), ('fr', 'Sienne', 'Ville natale.'), ('de', 'Siena', 'Geburtsort.'), ('la', 'Sena', 'Patria.')]}},
  {'lat': 43.9493, 'lon': 4.8055, 'year': '1376', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Aviñón', 'Habló allí con el papa Gregorio XI.'), ('en', 'Avignon', 'She spoke there with Pope Gregory XI.'), ('it', 'Avignone', 'Incontro con Gregorio XI.'), ('pt', 'Avinhão', 'Encontro com Gregório XI.'), ('fr', 'Avignon', 'Rencontre avec Grégoire XI.'), ('de', 'Avignon', 'Begegnung mit Gregor XI.'), ('la', 'Avenio', 'Cum Gregorio XI.')]}},
  {'lat': 41.8980, 'lon': 12.4778, 'year': '1380', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, Santa María sopra Minerva', 'Donde descansa su cuerpo.'), ('en', 'Rome, Santa Maria sopra Minerva', 'Where her body rests.'), ('it', 'Roma, Santa Maria sopra Minerva', 'Vi riposa.'), ('pt', 'Roma, Santa Maria sopra Minerva', 'Ali repousa.'), ('fr', 'Rome, Santa Maria sopra Minerva', 'Elle y repose.'), ('de', 'Rom, Santa Maria sopra Minerva', 'Hier ruht sie.'), ('la', 'Roma, S. Maria supra Minervam', 'Hic quiescit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Catalina', 'lead': '«Come unto Him», «venid a él, los que estáis cansados», del Mesías de Händel, sobre el Evangelio de hoy; «Veni sponsa Christi», «ven, esposa de Cristo», de Palestrina, para una virgen consagrada, y «Ave verum corpus» de Mozart, por su amor a la Eucaristía.'},
                'en': {'title': 'Music for Saint Catherine', 'lead': '“Come unto Him,” “all ye that labour,” from Handel’s Messiah, on today’s Gospel; Palestrina’s “Veni sponsa Christi,” “come, bride of Christ,” for a consecrated virgin; and Mozart’s “Ave verum corpus,” for her love of the Eucharist.'}},
 'hymns': [
  {'title': 'Come unto Him · Händel', 'lang': 'en', 'sub': k('Del oratorio «El Mesías»', 'From the oratorio Messiah', 'Dall’oratorio Il Messia', 'Do oratório O Messias', 'De l’oratorio Le Messie', 'Aus dem Oratorium Messiah', 'Ex oratorio'),
   'note': k('«Venid a mí todos los cansados»: el Evangelio de hoy, cantado.', '“Come unto Him, all ye that labour”: today’s Gospel, sung.', '', '', '', '', ''),
   'listen': [listen('Katherine Ciesinski', 'voice', 'https://www.youtube.com/watch?v=kVZjZDMyWqY')]},
  {'title': 'Veni sponsa Christi · Palestrina', 'lang': 'la', 'sub': k('Antífona de las vírgenes', 'Antiphon of virgins', 'Antifona delle vergini', 'Antífona das virgens', 'Antienne des vierges', 'Antiphon der Jungfrauen', 'Antiphona'),
   'note': k('«Ven, esposa de Cristo, recibe la corona»: para la joven de Siena que se dio toda al Señor.', '“Come, bride of Christ, receive the crown”: for the young woman of Siena who gave herself wholly to the Lord.', '', '', '', '', ''),
   'listen': [listen('The Sixteen', 'polyphony', 'https://www.youtube.com/watch?v=Gxp61-ugquc')]},
  {'title': 'Ave verum corpus · Mozart', 'lang': 'la', 'sub': k('Motete eucarístico', 'Eucharistic motet', 'Mottetto eucaristico', 'Moteto eucarístico', 'Motet eucharistique', 'Eucharistische Motette', 'Motettum'),
   'note': k('Catalina vivía de la Eucaristía: «Salve, cuerpo verdadero, nacido de María Virgen».', 'Catherine lived from the Eucharist: “Hail, true body, born of the Virgin Mary.”', '', '', '', '', ''),
   'listen': [listen('Niños Cantores de Viena', 'choir', 'https://www.youtube.com/watch?v=spZ9FufCQT0')]}],
 'playlistLabel': k('Santa Catalina: escucha las tres piezas seguidas', 'Saint Catherine: play all three pieces', 'Santa Caterina: ascolta tutti i brani', 'Santa Catarina: ouve todas as peças', 'Sainte Catherine : écoute les trois pièces', 'Hl. Katharina: alle Stücke anhören', 'S. Catharina: omnia audi'),
 'bookDeep': {'links': [CS | {'lang': 'es'}, CSEN | {'lang': 'en'}],
  'es': {'title': 'Santa Catalina de Siena', 'paras': [
   'El 24 de noviembre de 2010, Benedicto XVI dedicó su audiencia general a Santa Catalina de Siena, que vivió entre 1347 y 1380, en un tiempo difícil para la Iglesia y para Europa.',
   'El Papa cuenta que de joven entró en la Orden Tercera de Santo Domingo y se dedicó a la oración, la penitencia y las obras de caridad, sobre todo con los enfermos.',
   'Personas de todas las clases venían a pedirle consejo. Escribió al papa Gregorio XI y lo animó a volver de Aviñón a Roma, y trabajó por la reforma de la Iglesia y la paz entre los pueblos.',
   'Por eso San Juan Pablo II la nombró copatrona de Europa. Pablo VI la proclamó doctora de la Iglesia por su Diálogo, sus cartas y sus oraciones, aunque casi no había estudiado.',
   'El Papa subraya que su espiritualidad estaba centrada en Cristo: lo amaba en la Eucaristía, y amaba a los sacerdotes a pesar de sus fallas, porque a través de ellos nos llega la sangre de Cristo.',
   'Catalina describía a Cristo como un puente entre el cielo y la tierra. Y pedía: haced memoria de Cristo crucificado, Dios y hombre.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Catherine of Siena', 'paras': [
   'On November 24, 2010, Benedict XVI devoted his general audience to Saint Catherine of Siena, who lived from 1347 to 1380, a difficult time for the Church and for Europe.',
   'The Pope tells how as a young woman she entered the Third Order of Saint Dominic and devoted herself to prayer, penance and works of charity, above all with the sick.',
   'People of every class came to ask her advice. She wrote to Pope Gregory XI and urged him to return from Avignon to Rome, and worked for the reform of the Church and peace among peoples.',
   'That is why Saint John Paul II named her co-patron of Europe. Paul VI proclaimed her a doctor of the Church for her Dialogue, her letters and her prayers, though she had hardly studied.',
   'The Pope stresses that her spirituality was centered on Christ: she loved him in the Eucharist, and loved priests despite their failings, because through them the blood of Christ reaches us.',
   'Catherine described Christ as a bridge between heaven and earth. And she asked: remember Christ crucified, God and man.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
