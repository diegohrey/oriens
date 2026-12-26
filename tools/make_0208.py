import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 8 de febrero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-08'}
VN = {'label': 'Vatican News · Santa Josefina Bakhita, virgen', 'url': 'https://www.vaticannews.va/es/santos/02/08/s--josefina-bakhita--virgen.html'}
VNEN = {'label': 'Vatican News · St. Josephine Bakhita, Virgin', 'url': 'https://www.vaticannews.va/en/saints/02/08/st--josephine-bakhita--virgin.html'}
SS = {'label': 'Benedicto XVI · Spe salvi, encíclica sobre la esperanza cristiana, 30 de noviembre de 2007 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/encyclicals/documents/hf_ben-xvi_enc_20071130_spe-salvi.html'}
SSEN = {'label': 'Benedict XVI · Spe salvi, on Christian hope, November 30, 2007 (vatican.va, in Spanish)', 'url': SS['url']}

AM = ('Santa Josefina Bakhita, / naciste en Darfur, / en Sudán. / De niña te robaron de tu casa / y te vendieron como esclava muchas veces. // '
      'Los que te secuestraron te llamaron Bakhita, / que quiere decir afortunada. / Tanto miedo pasaste / que olvidaste tu propio nombre. // '
      'En Italia conociste a otro Señor, / un Señor bueno / que te amaba / y te esperaba. / Allí recibiste el bautismo / y te hiciste religiosa. // '
      'Durante muchos años fuiste cocinera, / sacristana y portera / en un convento de Schio, / y la gente te quería por tu bondad. // '
      'Hoy el Evangelio cuenta / que los enfermos tocaban el borde del manto de Jesús / y quedaban sanos. // '
      'Señor, / libera a los que hoy viven esclavizados / y sana las heridas de los que fueron vendidos. / Danos a todos la certeza de Bakhita: / soy amado, / pase lo que pase. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Hoy la Iglesia reza en todo el mundo / contra la trata de personas. // '
      'Esta noche reza por los niños, / las mujeres / y los hombres / que son comprados y vendidos, / por los que trabajan sin paga / y por los que no pueden volver a su casa. // '
      'Y antes de dormir / repite despacio lo que Bakhita aprendió: / Dios me conoce, / me ama / y me espera. // '
      'Santa Josefina Bakhita, / ruega por nosotros. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Josephine Bakhita, you were born in Darfur, in Sudan. As a girl you were stolen from your home and sold as a slave many times. Your kidnappers called you Bakhita, which means fortunate. You suffered so much fear that you forgot your own name. '
         'In Italy you came to know another Master, a good Master who loved you and was waiting for you. There you were baptized and became a religious sister. For many years you were cook, sacristan and doorkeeper in a convent in Schio, and people loved you for your kindness. '
         'Today the Gospel tells how the sick touched the hem of Jesus’ cloak and were healed. Lord, free those who live in slavery today and heal the wounds of those who were sold. Give us all Bakhita’s certainty: I am loved, whatever happens. Amen.')

D = {'date': '2027-02-08', 'slug': 'santa-josefina-bakhita', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'Santa Josefina Bakhita', 'title': 'Virgen, religiosa canosiana', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la V semana del tiempo ordinario · Memoria libre de Santa Josefina Bakhita · Gn 1,1-19; Sal 104; Mc 6,53-56',
  'virtue': 'La esperanza',
  'gesture': 'Hoy reza por las víctimas de la trata y dile a alguien que es amado.',
  'life': ['Bakhita nació hacia 1869 en Darfur, en Sudán. Cuando tenía unos nueve años, unos traficantes de esclavos la secuestraron en el campo. Del miedo olvidó su nombre y el de sus padres, y sus captores la llamaron Bakhita, que quiere decir «afortunada».',
           'La vendieron varias veces en los mercados de El Obeid y de Jartum, y sus amos la maltrataron con dureza: le quedaron cicatrices en todo el cuerpo. En 1882 la compró el cónsul italiano Calixto Legnani, el primero que la trató con bondad. Cuando él tuvo que volver a Italia, ella le pidió que la llevara consigo, y allí fue niñera en la familia Michieli.',
           'En 1888 se quedó una temporada con las Hermanas Canosianas de Venecia, y allí conoció a Dios, a quien llamaba «el Paron», el Señor. Eligió quedarse en Italia, libre. El 9 de enero de 1890 recibió el bautismo, la primera comunión y la confirmación, con los nombres de Josefina, Margarita y Fortunata, y en 1896 hizo sus votos como religiosa canosiana en Verona.',
           'Vivió casi cincuenta años en el convento de Schio, como cocinera, sacristana y portera, y la gente la llamaba con cariño «la hermana morena». Decía que, si volviera a ver a los que la secuestraron, les besaría las manos, porque gracias a ellos había conocido a Cristo. Partió al cielo el 8 de febrero de 1947. San Juan Pablo II la canonizó, y hoy es patrona de Sudán.'],
  'facts': ['«Bakhita» quiere decir «afortunada», el nombre que le pusieron sus captores.', 'Benedicto XVI cuenta su historia al comienzo de la encíclica Spe salvi.', 'En su fiesta, el 8 de febrero, la Iglesia reza cada año contra la trata de personas.'],
  'book': {'title': 'Spe salvi', 'author': 'Benedicto XVI, 2007', 'quote': 'Yo soy definitivamente amada, suceda lo que suceda; este gran Amor me espera.', 'cite': 'Spe salvi, 3', 'note': 'La encíclica de Benedicto XVI sobre la esperanza cristiana, que empieza contando la historia de Bakhita.'},
  'sources': [EV, VN, SS],
  'nameNote': '«Bakhita» es una palabra árabe que quiere decir «afortunada». En el bautismo recibió también el nombre de Fortunata, que significa lo mismo en latín.'},
 'en': {'name': 'Saint Josephine Bakhita', 'title': 'Virgin, Canossian sister', 'prayer': PR_EN,
  'liturgy': 'Monday of the Fifth Week in Ordinary Time · Optional memorial of Saint Josephine Bakhita · Gn 1:1-19; Ps 104; Mk 6:53-56',
  'virtue': 'Hope',
  'gesture': 'Today pray for victims of trafficking and tell someone they are loved.',
  'life': ['Bakhita was born around 1869 in Darfur, in Sudan. When she was about nine, slave traders kidnapped her in the fields. In her fear she forgot her own name and her parents’ names, and her captors called her Bakhita, which means “fortunate.”',
           'She was sold several times in the markets of El Obeid and Khartoum, and her masters treated her harshly: she was left with scars all over her body. In 1882 the Italian consul Callisto Legnani bought her and was the first to treat her kindly. When he had to return to Italy, she asked him to take her with him, and there she became a nanny in the Michieli family.',
           'In 1888 she stayed for a time with the Canossian Sisters in Venice, and there she came to know God, whom she called “the Paron,” the Master. She chose to stay in Italy, free. On January 9, 1890, she received baptism, first communion and confirmation, with the names Josephine, Margaret and Fortunata, and in 1896 she made her vows as a Canossian sister in Verona.',
           'She lived almost fifty years in the convent at Schio, as cook, sacristan and doorkeeper, and people affectionately called her “the brown sister.” She said that if she met her kidnappers again she would kiss their hands, because through them she had come to know Christ. She went to heaven on February 8, 1947. Saint John Paul II canonized her, and today she is patroness of Sudan.'],
  'facts': ['“Bakhita” means “fortunate,” the name her captors gave her.', 'Benedict XVI tells her story at the start of the encyclical Spe salvi.', 'On her feast, February 8, the Church prays each year against human trafficking.'],
  'book': {'title': 'Spe salvi', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s encyclical on Christian hope, which opens with Bakhita’s story.'},
  'sources': [VNEN, SSEN],
  'nameNote': '“Bakhita” is an Arabic word meaning “fortunate.” At baptism she also received the name Fortunata, which means the same in Latin.'},
 'short': {
  'it': ('Santa Giuseppina Bakhita', 'Vergine, canossiana', 'Oggi prega per le vittime della tratta.', 'Santa Giuseppina Bakhita, prega per noi. Amen.', 'Schiava in Sudan, poi suora canossiana a Schio.', 'La speranza'),
  'pt': ('Santa Josefina Bakhita', 'Virgem, canossiana', 'Hoje reza pelas vítimas do tráfico de pessoas.', 'Santa Josefina Bakhita, roga por nós. Amém.', 'Escrava no Sudão, depois irmã canossiana em Schio.', 'A esperança'),
  'fr': ('Sainte Joséphine Bakhita', 'Vierge, canossienne', 'Aujourd’hui, prie pour les victimes de la traite.', 'Sainte Joséphine Bakhita, prie pour nous. Amen.', 'Esclave au Soudan, puis sœur canossienne à Schio.', 'L’espérance'),
  'de': ('Heilige Josephine Bakhita', 'Jungfrau, Canossianerin', 'Bete heute für die Opfer des Menschenhandels.', 'Heilige Josephine Bakhita, bitte für uns. Amen.', 'Sklavin im Sudan, dann Canossianerin in Schio.', 'Die Hoffnung'),
  'la': ('Sancta Iosephina Bakhita', 'Virgo', 'Hodie ora pro iis qui venduntur.', 'Sancta Iosephina Bakhita, ora pro nobis. Amen.', 'Serva in Sudania, deinde soror Canossiana.', 'Spes')},
 'bookShort': ('Spe salvi', 'Benedictus XVI'),
 'names': {'la': 'Iosephina Bakhita', 'es': 'Josefina Bakhita', 'it': 'Giuseppina Bakhita', 'pt': 'Josefina Bakhita', 'fr': 'Joséphine Bakhita', 'en': 'Josephine Bakhita', 'de': 'Josephine Bakhita', 'pl': 'Józefina Bakhita', 'tl': 'Josefina Bakhita', 'sw': 'Josephine Bakhita'},
 'feast': k('8 de febrero', 'February 8', '8 febbraio', '8 de fevereiro', '8 février', '8. Februar', 'VI Idus Februarias'),
 'places': [
  {'lat': 45.4408, 'lon': 12.3155, 'year': '1890', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Venecia', 'Bautismo con las Canosianas.'), ('en', 'Venice', 'Baptism with the Canossian Sisters.'), ('it', 'Venezia', 'Battesimo dalle Canossiane.'), ('pt', 'Veneza', 'Batismo com as Canossianas.'), ('fr', 'Venise', 'Baptême chez les Canossiennes.'), ('de', 'Venedig', 'Taufe bei den Canossianerinnen.'), ('la', 'Venetiae', 'Baptismus.')]}},
  {'lat': 45.7139, 'lon': 11.3594, 'year': '1947', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Schio', 'Casi cincuenta años de servicio; allí partió al cielo.'), ('en', 'Schio', 'Almost fifty years of service; she went to heaven there.'), ('it', 'Schio', 'Quasi cinquant’anni di servizio.'), ('pt', 'Schio', 'Quase cinquenta anos de serviço.'), ('fr', 'Schio', 'Près de cinquante ans de service.'), ('de', 'Schio', 'Fast fünfzig Jahre Dienst.'), ('la', 'Scledum', 'Ubi in caelum migravit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Josefina Bakhita', 'lead': 'El salmo de hoy cantado en Taizé, «Bendice, alma mía, al Señor», un espiritual de los esclavos afroamericanos sobre el bálsamo que sana, y el Gloria de la Misa Luba, una misa africana del Congo.'},
                'en': {'title': 'Music for Saint Josephine Bakhita', 'lead': 'Today’s psalm sung at Taizé, “Bless the Lord, my soul,” a spiritual of African American slaves about the balm that heals, and the Gloria of the Missa Luba, an African Mass from the Congo.'}},
 'hymns': [
  {'title': 'Bless the Lord, my soul · Taizé', 'lang': 'en', 'sub': k('Canto de Taizé sobre el salmo 104', 'Taizé chant on Psalm 104', 'Canto di Taizé sul salmo 104', 'Canto de Taizé sobre o salmo 104', 'Chant de Taizé sur le psaume 104', 'Taizé-Gesang zu Psalm 104', 'Psalmus CIII'),
   'note': k('El salmo de hoy, «Bendice, alma mía, al Señor», en el canto sencillo de la comunidad de Taizé.', 'Today’s psalm, “Bless the Lord, my soul,” in the simple chant of the Taizé community.', '', '', '', '', ''),
   'listen': [listen('Iglesia episcopal de San Andrés, Seattle', 'choir', 'https://www.youtube.com/watch?v=EnHx2eAC0D8')]},
  {'title': 'There is a balm in Gilead', 'lang': 'en', 'sub': k('Espiritual afroamericano', 'African American spiritual', 'Spiritual afroamericano', 'Spiritual afro-americano', 'Negro spiritual', 'Afroamerikanisches Spiritual', 'Canticum'),
   'note': k('Un canto de los esclavos de Estados Unidos: hay un bálsamo que sana el alma herida. Como Bakhita, ellos encontraron en Cristo la libertad que nadie les podía quitar.', 'A song of enslaved people in the United States: there is a balm that heals the wounded soul. Like Bakhita, they found in Christ a freedom no one could take away.', '', '', '', '', ''),
   'listen': [listen('Houston Chamber Choir', 'choir', 'https://www.youtube.com/watch?v=P-43jV8mmLY')]},
  {'title': 'Missa Luba · Gloria', 'lang': 'la', 'sub': k('Misa africana del Congo', 'African Mass from the Congo', 'Messa africana del Congo', 'Missa africana do Congo', 'Messe africaine du Congo', 'Afrikanische Messe aus dem Kongo', 'Missa Africana'),
   'note': k('El Gloria en latín con ritmos y voces del Congo, para la santa africana que hoy es patrona de Sudán.', 'The Gloria in Latin with the rhythms and voices of the Congo, for the African saint who is now patroness of Sudan.', '', '', '', '', ''),
   'listen': [listen('Coro congoleño, grabación de 1965', 'choir', 'https://www.youtube.com/watch?v=G4jeTWheAxA')]}],
 'playlistLabel': k('Santa Josefina Bakhita: escucha las tres piezas seguidas', 'Saint Josephine Bakhita: play all three pieces', 'Santa Giuseppina Bakhita: ascolta tutti i brani', 'Santa Josefina Bakhita: ouve todas as peças', 'Sainte Joséphine Bakhita : écoute les trois pièces', 'Heilige Josephine Bakhita: alle Stücke anhören', 'Sancta Iosephina Bakhita: omnia audi'),
 'bookDeep': {'links': [SS | {'lang': 'es'}, VNEN | {'lang': 'en'}],
  'es': {'title': 'Spe salvi', 'paras': [
   'El 30 de noviembre de 2007 Benedicto XVI publicó su segunda encíclica, Spe salvi, sobre la esperanza cristiana. El título viene de una frase de San Pablo a los Romanos: «en esperanza fuimos salvados».',
   'Después de la introducción, el Papa no empieza con una idea, sino con una persona: «la africana Josefina Bakhita, canonizada por el Papa Juan Pablo II». Cuenta su infancia de esclava y su llegada a Italia.',
   'Allí, dice, Bakhita conoció un dueño totalmente distinto, al que llamó «Paron» en el dialecto de Venecia. Había oído que ese Señor estaba por encima de todos los amos, que era bueno, y que la había creado y la amaba. Esa noticia le cambió la vida: ya no estaba sola.',
   'Benedicto XVI pone en sus labios esta frase: «Yo soy definitivamente amada, suceda lo que suceda; este gran Amor me espera». Esa es, para el Papa, la esperanza cristiana: no una promesa de que todo saldrá bien, sino la certeza de un amor que nos espera.',
   'Luego la encíclica explica qué es la vida eterna, por qué la esperanza cristiana no es egoísta, y por qué el progreso y la ciencia, aunque buenos, no pueden salvar al hombre por sí solos.',
   'La última parte señala tres lugares donde se aprende a esperar: la oración, el obrar y el sufrir, y el juicio de Dios. Termina con una oración a María, estrella de la esperanza.',
   'La encíclica está gratis en la página del Vaticano. La historia de Bakhita es el número tres y se lee en cinco minutos.']},
  'en': {'title': 'Spe salvi', 'paras': [
   'On November 30, 2007, Benedict XVI published his second encyclical, Spe salvi, on Christian hope. The title comes from a sentence of Saint Paul to the Romans: “in hope we were saved.”',
   'After the introduction, the Pope begins not with an idea but with a person: the African Josephine Bakhita, canonized by Pope John Paul II. He tells of her childhood as a slave and her arrival in Italy.',
   'There, he says, Bakhita came to know a completely different master, whom she called “Paron” in the Venetian dialect. She had heard that this Lord was above all masters, that he was good, and that he had created her and loved her. That news changed her life: she was no longer alone.',
   'Benedict XVI puts these words on her lips: “I am definitively loved and whatever happens to me, I am awaited by this Love.” That, for the Pope, is Christian hope: not a promise that everything will turn out well, but the certainty of a love that awaits us.',
   'Then the encyclical explains what eternal life is, why Christian hope is not selfish, and why progress and science, good as they are, cannot save humanity on their own.',
   'The last part points to three places where we learn to hope: prayer, action and suffering, and God’s judgment. It ends with a prayer to Mary, star of hope.',
   'The encyclical is free on the Vatican website. Bakhita’s story is section three and takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
