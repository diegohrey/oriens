import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 5 de junio de 2027: Inmaculado Corazón de la Virgen María', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-05'}
VN = {'label': 'Vatican News · Santos del 5 de junio: San Bonifacio, obispo y mártir', 'url': 'https://www.vaticannews.va/es/santos/06/05.html'}
MF = {'label': 'Congregación para la Doctrina de la Fe · El mensaje de Fátima, con el comentario teológico del cardenal Ratzinger, 2000 (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20000626_message-fatima_sp.html'}
MFEN = {'label': 'Congregation for the Doctrine of the Faith · The Message of Fatima, with Cardinal Ratzinger’s theological commentary, 2000 (vatican.va)', 'url': 'https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20000626_message-fatima_en.html'}

AM = ('Señor Jesús, / hoy el Evangelio nos cuenta que tus padres / subían cada año a Jerusalén para la Pascua. / Cuando tenías doce años, / te quedaste en la ciudad sin que ellos lo supieran. / Te buscaron con angustia, / y al tercer día te encontraron en el templo, / sentado en medio de los maestros. / Tú les dijiste: / ¿no sabíais que yo debía estar en las cosas de mi Padre? / Bajaste con ellos a Nazaret / y vivías sujeto a ellos. / Y tu madre conservaba todo esto en su corazón. // '
      'Señor, / dame un corazón como el de María, / que guarda tu palabra / y te busca siempre, / también cuando no entiendo lo que me pasa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El cántico de hoy dice: / mi corazón se regocija por el Señor, / mi salvador. // '
      'Hoy celebramos el Inmaculado Corazón de María, / al día siguiente del Sagrado Corazón de su Hijo. / Su corazón guardaba y meditaba todo lo que vivía con Jesús. / Recordamos también a San Bonifacio, / el obispo que llevó el Evangelio a Alemania. // '
      'Esta noche, / antes de dormir, / pon en el corazón de María lo que te preocupa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Gospel tells us that your parents went to Jerusalem every year for Passover. When you were twelve, you stayed in the city without their knowing. They looked for you anxiously, and on the third day they found you in the temple, sitting in the midst of the teachers. You said to them: did you not know that I must be in my Father’s house? You went down with them to Nazareth and were obedient to them. And your mother kept all these things in her heart. '
         'Lord, give me a heart like Mary’s, which keeps your word and always seeks you, even when I do not understand what is happening to me. Amen.')

D = {'date': '2027-06-05', 'slug': 'inmaculado-corazon-de-maria', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Inmaculado Corazón de la Virgen María', 'title': 'Su madre lo guardaba todo en su corazón', 'am': AM, 'pm': PM,
  'liturgy': 'Inmaculado Corazón de la Virgen María · Is 61,9-11; 1 Sam 2,1.4-8; Lc 2,41-51',
  'virtue': 'Contemplación',
  'gesture': 'Hoy guarda en silencio, un momento, una palabra del Evangelio.',
  'life': ['El sábado que sigue a la solemnidad del Sagrado Corazón de Jesús, la Iglesia celebra la memoria del Inmaculado Corazón de la Virgen María. Así une el corazón del Hijo y el de la madre, que lo amó más que nadie.',
           'El Evangelio de San Lucas dice dos veces que María guardaba las cosas en su corazón: después del nacimiento de Jesús en Belén y después de encontrarlo en el templo a los doce años. Su corazón es un corazón que escucha, medita y cree.',
           'La devoción al Corazón de María creció con San Juan Eudes, en el siglo XVII, y con las apariciones de Fátima, en 1917, donde la Virgen pidió la consagración a su Inmaculado Corazón. El papa Pío XII consagró el mundo a él en 1942, y San Juan Pablo II renovó esa consagración en 1984.',
           'Este año el 5 de junio recuerda también a San Bonifacio, monje inglés del siglo VIII que llevó el Evangelio a los pueblos germanos y es llamado el apóstol de Alemania. Dio la vida por Cristo en Frisia, en el año 754.'],
  'facts': ['Se celebra el sábado después del Sagrado Corazón de Jesús.', 'En Fátima la Virgen habló de su Inmaculado Corazón.', 'San Bonifacio es el apóstol de Alemania.'],
  'book': {'title': 'El mensaje de Fátima', 'author': 'Congregación para la Doctrina de la Fe, 2000', 'quote': 'El «corazón inmaculado» es, según Mt 5,8, un corazón que a partir de Dios ha alcanzado una perfecta unidad interior y, por lo tanto, «ve a Dios».', 'cite': 'Cardenal Joseph Ratzinger, comentario teológico', 'note': 'El cardenal Ratzinger explica qué quiere decir la devoción al Inmaculado Corazón de María.'},
  'sources': [EV, VN, MF],
  'nameNote': 'Inmaculado viene del latín «immaculatus»: sin mancha.'},
 'en': {'name': 'Immaculate Heart of the Blessed Virgin Mary', 'title': 'His mother kept all these things in her heart', 'prayer': PR_EN,
  'liturgy': 'Immaculate Heart of the Blessed Virgin Mary · Is 61:9-11; 1 Sm 2:1, 4-8; Lk 2:41-51',
  'virtue': 'Contemplation',
  'gesture': 'Today keep a word of the Gospel in silence for a moment.',
  'life': ['On the Saturday after the solemnity of the Sacred Heart of Jesus, the Church celebrates the memorial of the Immaculate Heart of the Virgin Mary. In this way it unites the heart of the Son and that of the mother, who loved him more than anyone.',
           'Saint Luke’s Gospel says twice that Mary kept things in her heart: after Jesus’ birth in Bethlehem and after finding him in the temple at twelve. Her heart is a heart that listens, ponders and believes.',
           'Devotion to the Heart of Mary grew with Saint John Eudes, in the seventeenth century, and with the apparitions of Fatima in 1917, where the Virgin asked for consecration to her Immaculate Heart. Pope Pius XII consecrated the world to it in 1942, and Saint John Paul II renewed that consecration in 1984.',
           'This year June 5 also remembers Saint Boniface, an English monk of the eighth century who brought the Gospel to the Germanic peoples and is called the apostle of Germany. He gave his life for Christ in Frisia, in 754.'],
  'facts': ['It is celebrated on the Saturday after the Sacred Heart of Jesus.', 'At Fatima the Virgin spoke of her Immaculate Heart.', 'Saint Boniface is the apostle of Germany.'],
  'book': {'title': 'The Message of Fatima', 'author': 'Congregation for the Doctrine of the Faith, 2000', 'quote': '', 'cite': '', 'note': 'Cardinal Ratzinger explains what devotion to the Immaculate Heart of Mary means.'},
  'sources': [MFEN],
  'nameNote': 'Immaculate comes from the Latin “immaculatus”: without stain.'},
 'short': {
  'it': ('Cuore Immacolato della Beata Vergine Maria', 'Custodiva tutto nel suo cuore', 'Oggi custodisci in silenzio una parola del Vangelo.', 'Signore, dammi un cuore come quello di Maria. Amen.', 'Il giorno dopo il Sacro Cuore.', 'Contemplazione'),
  'pt': ('Imaculado Coração da Virgem Maria', 'Guardava tudo no seu coração', 'Hoje guarda em silêncio uma palavra do Evangelho.', 'Senhor, dá-me um coração como o de Maria. Amém.', 'No dia seguinte ao Sagrado Coração.', 'Contemplação'),
  'fr': ('Cœur immaculé de la Vierge Marie', 'Elle gardait tout dans son cœur', 'Aujourd’hui, garde en silence une parole de l’Évangile.', 'Seigneur, donne-moi un cœur comme celui de Marie. Amen.', 'Le lendemain du Sacré-Cœur.', 'Contemplation'),
  'de': ('Unbeflecktes Herz Mariä', 'Sie bewahrte alles in ihrem Herzen', 'Bewahre heute ein Wort des Evangeliums in der Stille.', 'Herr, schenke mir ein Herz wie das Herz Marias. Amen.', 'Am Tag nach dem Herz-Jesu-Fest.', 'Betrachtung'),
  'la': ('Immaculatum Cor Beatae Mariae Virginis', 'Conservabat omnia in corde suo', 'Hodie verbum Evangelii in silentio serva.', 'Domine, da mihi cor sicut cor Mariae. Amen.', 'Postridie Sacratissimi Cordis.', 'Contemplatio')},
 'bookShort': ('Nuntius Fatimae', 'Congregatio pro Doctrina Fidei'),
 'namesTitle': {'es': 'Cómo se dice «María»', 'la': 'Quomodo dicatur «Maria»', 'en': 'How to say “Mary”', 'it': 'Come si dice «Maria»', 'pt': 'Como se diz «Maria»', 'fr': 'Comment dire « Marie »', 'de': 'Wie man „Maria“ sagt', 'pl': 'Jak się mówi „Maryja”', 'tl': 'Paano sabihin ang «Maria»', 'sw': 'Jinsi ya kusema «Maria»'},
 'names': {'la': 'Maria', 'es': 'María', 'it': 'Maria', 'pt': 'Maria', 'fr': 'Marie', 'en': 'Mary', 'de': 'Maria', 'pl': 'Maryja', 'tl': 'Maria', 'sw': 'Maria'},
 'feast': k('Sábado después del Sagrado Corazón, 5 de junio de 2027', 'Saturday after the Sacred Heart, June 5, 2027', 'Sabato dopo il Sacro Cuore, 5 giugno 2027', 'Sábado depois do Sagrado Coração, 5 de junho de 2027', 'Samedi après le Sacré-Cœur, 5 juin 2027', 'Samstag nach dem Herz-Jesu-Fest, 5. Juni 2027', 'Sabbato post Sacratissimum Cor'),
 'places': [
  {'lat': 31.7767, 'lon': 35.2345, 'year': '8', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el templo', 'María encuentra a Jesús entre los maestros.'), ('en', 'Jerusalem, the temple', 'Mary finds Jesus among the teachers.'), ('it', 'Gerusalemme, il tempio', 'Gesù tra i dottori.'), ('pt', 'Jerusalém, o templo', 'Jesus entre os doutores.'), ('fr', 'Jérusalem, le Temple', 'Jésus parmi les docteurs.'), ('de', 'Jerusalem, der Tempel', 'Jesus unter den Lehrern.'), ('la', 'Hierusalem, templum', 'Iesus inter doctores.')]}},
  {'lat': 39.6317, 'lon': -8.6723, 'year': '1917', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Fátima, Portugal', 'La Virgen habla de su Inmaculado Corazón.'), ('en', 'Fatima, Portugal', 'The Virgin speaks of her Immaculate Heart.'), ('it', 'Fatima, Portogallo', 'Il Cuore Immacolato.'), ('pt', 'Fátima, Portugal', 'O Imaculado Coração.'), ('fr', 'Fatima, Portugal', 'Le Cœur immaculé.'), ('de', 'Fátima, Portugal', 'Das Unbefleckte Herz.'), ('la', 'Fatima', 'Cor Immaculatum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Inmaculado Corazón de María', 'lead': '«Sub tuum praesidium», la oración a María más antigua que se conserva; «Ave maris stella», «salve, estrella del mar», y el «Ave virgo sanctissima» de Francisco Guerrero, polifonía española del siglo XVI.'},
                'en': {'title': 'Music for the Immaculate Heart of Mary', 'lead': '“Sub tuum praesidium,” the oldest surviving prayer to Mary; “Ave maris stella,” “hail, star of the sea”; and Francisco Guerrero’s “Ave virgo sanctissima,” Spanish polyphony of the sixteenth century.'}},
 'hymns': [
  {'title': 'Sub tuum praesidium', 'lang': 'la', 'sub': k('Antífona mariana', 'Marian antiphon', 'Antifona mariana', 'Antífona mariana', 'Antienne mariale', 'Marianische Antiphon', 'Antiphona'),
   'note': k('«Bajo tu amparo nos acogemos, santa Madre de Dios»: la oración mariana más antigua.', '“We fly to your patronage, holy Mother of God”: the oldest Marian prayer.', '', '', '', '', ''),
   'listen': [listen('Canto gregoriano', 'chant', 'https://www.youtube.com/watch?v=n6bmfW9NZWk')]},
  {'title': 'Ave maris stella', 'lang': 'la', 'sub': k('Himno mariano', 'Marian hymn', 'Inno mariano', 'Hino mariano', 'Hymne marial', 'Marienhymnus', 'Hymnus'),
   'note': k('«Salve, estrella del mar, madre santa de Dios»: el himno de Vísperas de la Virgen.', '“Hail, star of the sea, holy mother of God”: the Vespers hymn of the Virgin.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=BaqTi37s8IM')]},
  {'title': 'Ave virgo sanctissima · Guerrero', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Salve, virgen santísima, madre de Dios, estrella del mar»: Sevilla, siglo XVI.', '“Hail, most holy virgin, mother of God, star of the sea”: Seville, sixteenth century.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=c4gVwWWq7Ok')]}],
 'playlistLabel': k('Corazón de María: escucha las tres piezas seguidas', 'Heart of Mary: play all three pieces', 'Cuore di Maria: ascolta tutti i brani', 'Coração de Maria: ouve todas as peças', 'Cœur de Marie : écoute les trois pièces', 'Herz Mariä: alle Stücke anhören', 'Cor Mariae: omnia audi'),
 'bookDeep': {'links': [MF | {'lang': 'es'}, MFEN | {'lang': 'en'}],
  'es': {'title': 'El mensaje de Fátima', 'paras': [
   'El 26 de junio de 2000, la Congregación para la Doctrina de la Fe publicó el documento El mensaje de Fátima, con el texto completo del llamado secreto que la Virgen confió a los tres pastorcitos en 1917.',
   'Incluye una presentación del arzobispo Tarcisio Bertone, el texto escrito por la hermana Lucía y el comentario teológico del cardenal Joseph Ratzinger, que después fue el papa Benedicto XVI.',
   'Ratzinger explica primero la diferencia entre la revelación pública, que terminó con Cristo, y las revelaciones privadas, que ayudan a vivirla mejor y nunca añaden nada a la fe.',
   'Después comenta la devoción al Inmaculado Corazón de María. Dice que un corazón inmaculado, según las bienaventuranzas, es un corazón que ha alcanzado una perfecta unidad interior y por eso ve a Dios.',
   'Explica que la devoción al Inmaculado Corazón significa acercarse a esta actitud del corazón, en la que el sí de María, «hágase tu voluntad», se convierte en el centro de toda la vida.',
   'Sobre la frase «al final mi Inmaculado Corazón triunfará», dice que el corazón abierto a Dios es más fuerte que cualquier arma, porque el sí de María abrió la puerta a Dios en el mundo.',
   'El texto está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'The Message of Fatima', 'paras': [
   'On June 26, 2000, the Congregation for the Doctrine of the Faith published the document The Message of Fatima, with the full text of the so-called secret the Virgin entrusted to the three shepherd children in 1917.',
   'It includes a presentation by Archbishop Tarcisio Bertone, the text written by Sister Lucia, and the theological commentary of Cardinal Joseph Ratzinger, who later became Pope Benedict XVI.',
   'Ratzinger first explains the difference between public revelation, which ended with Christ, and private revelations, which help us live it better and never add anything to the faith.',
   'Then he comments on devotion to the Immaculate Heart of Mary. He says that an immaculate heart, according to the Beatitudes, is a heart that has come to perfect interior unity and therefore sees God.',
   'He explains that devotion to the Immaculate Heart means drawing near to this attitude of heart, in which Mary’s yes, “your will be done,” becomes the center of one’s whole life.',
   'On the phrase “in the end my Immaculate Heart will triumph,” he says that the heart open to God is stronger than any weapon, because Mary’s yes opened the door to God in the world.',
   'The text is free on the Vatican website and takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
