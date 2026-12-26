import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 27 de marzo de 2027: Sábado Santo y Vigilia pascual', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-27'}
HO = {'label': 'Homilía antigua sobre el grande y santo Sábado (vatican.va)', 'url': 'https://www.vatican.va/spirit/documents/spirit_20010414_omelia-sabato-santo_sp.html'}
HOEN = {'label': 'Ancient homily for Holy Saturday (vatican.va)', 'url': 'https://www.vatican.va/spirit/documents/spirit_20010414_omelia-sabato-santo_en.html'}

AM = ('Señor Jesús, / hoy es Sábado Santo. / Un gran silencio envuelve la tierra, / porque el Rey duerme. / Tu cuerpo descansa en el sepulcro nuevo, / envuelto en lienzos y perfumes, / y una piedra cierra la entrada. // '
      'Las mujeres que te siguieron desde Galilea / miran dónde te pusieron, / y esperan. / Tu madre espera. / La Iglesia espera contigo, / junto al sepulcro, / en oración. // '
      'Bajaste hasta los que estaban en tinieblas, / buscaste a Adán como a la oveja perdida / y le dijiste: / despierta, tú que duermes, / levántate, / y Cristo será tu luz. // '
      'Señor, / que esta noche se encienda en nosotros tu luz, / y que despertemos contigo / a la alegría de la Pascua, / con María, / que nunca dejó de creer. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Esta noche es distinta a todas las noches. // '
      'Esta noche la Iglesia enciende el fuego nuevo, / el cirio pascual entra en el templo a oscuras, / y se canta el pregón: / esta es la noche / en que Cristo rompió las cadenas / y venció para siempre. // '
      'Las campanas vuelven a sonar, / vuelve el aleluya, / y el ángel dice a las mujeres: / no tengáis miedo. / Buscáis a Jesús de Nazaret, el crucificado. / Ha resucitado. / No está aquí. // '
      'Feliz Pascua. // Amén.')
PR_EN = ('Lord Jesus, today is Holy Saturday. A great silence covers the earth, because the King is asleep. Your body rests in the new tomb, wrapped in linen and spices, and a stone closes the entrance. The women who followed you from Galilee see where you were laid, and wait. Your mother waits. The Church waits with you, by the tomb, in prayer. '
         'You went down to those who were in darkness, you sought Adam like the lost sheep and said to him: awake, O sleeper, arise, and Christ will give you light. Lord, may your light be kindled in us tonight, and may we awaken with you to the joy of Easter, with Mary, who never stopped believing. Amen.')

D = {'date': '2027-03-27', 'slug': 'sabado-santo', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Sábado Santo', 'title': 'El gran silencio y la Vigilia pascual', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado Santo · Durante el día no hay misa · Por la noche, Vigilia pascual: Gn 1,1–2,2; Gn 22,1-18; Ex 14,15–15,1; Is 54,5-14; Is 55,1-11; Bar 3,9-15.32–4,4; Ez 36,16-28; Rom 6,3-11; Mc 16,1-7',
  'virtue': 'Esperar en silencio',
  'gesture': 'Hoy guarda un rato de silencio junto a una imagen de la Virgen.',
  'life': ['El Sábado Santo es el día del silencio. Jesús descansa en el sepulcro, y la Iglesia permanece junto a él en oración, con María, meditando su pasión y su descenso a los infiernos, como dice el Credo, y esperando su resurrección. Durante el día no se celebra la misa, el altar sigue desnudo y las campanas no suenan.',
           'Una homilía antigua, que la Iglesia lee hoy en el oficio de lectura, empieza así: ¿qué es lo que hoy sucede? Un gran silencio envuelve la tierra; un gran silencio, porque el Rey duerme. Y cuenta que Cristo baja a buscar a Adán como a la oveja perdida, lo toma de la mano y lo llama a despertar.',
           'Al caer la noche empieza la Vigilia pascual, «la madre de todas las vigilias». Comienza fuera del templo, con la bendición del fuego nuevo y el cirio pascual, que entra en la iglesia a oscuras mientras se canta tres veces: luz de Cristo. Luego se canta el pregón pascual, el Exsultet, que repite: esta es la noche.',
           'Siguen hasta siete lecturas del Antiguo Testamento, de la creación al anuncio de un corazón nuevo, el canto del Gloria con las campanas, la carta a los Romanos sobre el bautismo, el aleluya y el evangelio de Marcos: las mujeres encuentran la piedra corrida y un joven vestido de blanco les dice que Jesús ha resucitado. Esa noche se bautiza a los catecúmenos y todos renuevan sus promesas bautismales.'],
  'facts': ['Durante el día no se celebra la misa.', 'La Vigilia empieza con el fuego nuevo y el cirio pascual.', 'Esta noche se canta el pregón pascual, el Exsultet.'],
  'book': {'title': 'Homilía antigua sobre el grande y santo Sábado', 'author': 'Autor desconocido de los primeros siglos', 'quote': '¿Qué es lo que hoy sucede? Un gran silencio envuelve la tierra; un gran silencio porque el Rey duerme.', 'cite': 'Oficio de lectura del Sábado Santo', 'note': 'La homilía que la Iglesia lee el Sábado Santo, sobre el descenso de Cristo a los infiernos para despertar a Adán.'},
  'sources': [EV, HO],
  'nameNote': '«Pascua» viene del hebreo pésaj, «paso»: el paso del Señor que liberó a Israel, y el paso de Jesús de la cruz a la vida.'},
 'en': {'name': 'Holy Saturday', 'title': 'The great silence and the Easter Vigil', 'prayer': PR_EN,
  'liturgy': 'Holy Saturday · No Mass during the day · At night, the Easter Vigil: Gn 1:1–2:2; Gn 22:1-18; Ex 14:15–15:1; Is 54:5-14; Is 55:1-11; Bar 3:9-15, 32–4:4; Ez 36:16-28; Rom 6:3-11; Mk 16:1-7',
  'virtue': 'Waiting in silence',
  'gesture': 'Today keep a moment of silence before an image of the Virgin.',
  'life': ['Holy Saturday is the day of silence. Jesus rests in the tomb, and the Church remains beside him in prayer, with Mary, meditating on his passion and his descent into hell, as the Creed says, and awaiting his resurrection. During the day Mass is not celebrated, the altar remains bare and the bells do not ring.',
           'An ancient homily, which the Church reads today in the Office of Readings, begins: what is happening today? A great silence covers the earth; a great silence, because the King is asleep. And it tells how Christ goes down to seek Adam like the lost sheep, takes him by the hand and calls him to awake.',
           'At nightfall the Easter Vigil begins, “the mother of all vigils.” It starts outside the church, with the blessing of the new fire and the paschal candle, which enters the dark church while “the light of Christ” is sung three times. Then the Easter proclamation, the Exsultet, is sung, repeating: this is the night.',
           'Up to seven Old Testament readings follow, from the creation to the promise of a new heart, the Gloria with the bells, the letter to the Romans on baptism, the alleluia and Mark’s Gospel: the women find the stone rolled back and a young man dressed in white tells them that Jesus has risen. That night catechumens are baptized and all renew their baptismal promises.'],
  'facts': ['No Mass is celebrated during the day.', 'The Vigil begins with the new fire and the paschal candle.', 'Tonight the Easter proclamation, the Exsultet, is sung.'],
  'book': {'title': 'Ancient homily for Holy Saturday', 'author': 'Unknown author of the early centuries', 'quote': '', 'cite': '', 'note': 'The homily the Church reads on Holy Saturday, on Christ’s descent into hell to awaken Adam.'},
  'sources': [HOEN],
  'nameNote': '“Pasch” comes from the Hebrew pesach, “passing over”: the Lord’s passing that freed Israel, and Jesus’ passing from the cross to life.'},
 'short': {
  'it': ('Sabato Santo', 'Il grande silenzio e la Veglia pasquale', 'Oggi custodisci un po’ di silenzio davanti a un’immagine della Vergine.', 'Signore, accendi in noi la tua luce. Amen.', 'Un grande silenzio avvolge la terra.', 'Attendere in silenzio'),
  'pt': ('Sábado Santo', 'O grande silêncio e a Vigília pascal', 'Hoje guarda um momento de silêncio diante de uma imagem da Virgem.', 'Senhor, acende em nós a tua luz. Amém.', 'Um grande silêncio envolve a terra.', 'Esperar em silêncio'),
  'fr': ('Samedi saint', 'Le grand silence et la Veillée pascale', 'Aujourd’hui, garde un moment de silence devant une image de la Vierge.', 'Seigneur, allume en nous ta lumière. Amen.', 'Un grand silence enveloppe la terre.', 'Attendre en silence'),
  'de': ('Karsamstag', 'Die große Stille und die Osternacht', 'Halte heute eine stille Zeit vor einem Marienbild.', 'Herr, entzünde in uns dein Licht. Amen.', 'Große Stille liegt über der Erde.', 'In Stille warten'),
  'la': ('Sabbatum Sanctum', 'Magnum silentium et Vigilia paschalis', 'Hodie silentium serva.', 'Domine, accende in nobis lumen tuum. Amen.', 'Magnum silentium in terra.', 'In silentio exspectare')},
 'bookShort': ('Homilia antiqua in Sabbato Sancto', 'Auctor ignotus'),
 'namesTitle': {'es': 'Qué significa «Pascua»', 'la': 'Quid significet «Pascha»', 'en': 'What “Pasch” means', 'it': 'Che cosa significa «Pasqua»', 'pt': 'O que significa «Páscoa»', 'fr': 'Ce que signifie « Pâque »', 'de': 'Was „Pascha“ bedeutet', 'pl': 'Co znaczy „Pascha”', 'tl': 'Ano ang kahulugan ng «Paskuwa»', 'sw': 'Maana ya «Pasaka»'},
 'names': {'la': 'Pascha', 'es': 'Pascua', 'it': 'Pasqua', 'pt': 'Páscoa', 'fr': 'Pâque', 'en': 'Pasch', 'de': 'Pascha', 'pl': 'Pascha', 'tl': 'Paskuwa', 'sw': 'Pasaka'},
 'feast': k('Sábado Santo, 27 de marzo de 2027', 'Holy Saturday, March 27, 2027', 'Sabato Santo, 27 marzo 2027', 'Sábado Santo, 27 de março de 2027', 'Samedi saint, 27 mars 2027', 'Karsamstag, 27. März 2027', 'Sabbatum Sanctum'),
 'places': [
  {'lat': 31.7784, 'lon': 35.2296, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Santo Sepulcro', 'El sepulcro nuevo donde descansó el cuerpo de Jesús.'), ('en', 'Jerusalem, the Holy Sepulchre', 'The new tomb where Jesus’ body rested.'), ('it', 'Gerusalemme, Santo Sepolcro', 'Il sepolcro nuovo.'), ('pt', 'Jerusalém, Santo Sepulcro', 'O sepulcro novo.'), ('fr', 'Jérusalem, Saint-Sépulcre', 'Le tombeau neuf.'), ('de', 'Jerusalem, Grabeskirche', 'Das neue Grab.'), ('la', 'Hierosolyma, Sanctum Sepulcrum', 'Monumentum novum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del Sábado Santo', 'lead': 'El responsorio «Sepulto Domino», «sepultado el Señor», en la música de Tomás Luis de Victoria; el coro «Ruht wohl», «descansad en paz», con el que Bach cierra su Pasión según San Juan junto al sepulcro, y por la noche, el pregón pascual, el «Exsultet».'},
                'en': {'title': 'Music for Holy Saturday', 'lead': 'The responsory “Sepulto Domino,” “the Lord being buried,” set by Tomás Luis de Victoria; the chorus “Ruht wohl,” “rest well,” with which Bach closes his Saint John Passion beside the tomb; and at night, the Easter proclamation, the “Exsultet.”'}},
 'hymns': [
  {'title': 'Sepulto Domino · Victoria', 'lang': 'la', 'sub': k('Responsorio de Tinieblas del Sábado Santo', 'Tenebrae responsory for Holy Saturday', 'Responsorio delle Tenebre', 'Responsório das Trevas', 'Répons des Ténèbres', 'Tenebrae-Responsorium', 'Responsorium'),
   'note': k('«Sepultado el Señor, sellaron el sepulcro, rodando una piedra a la entrada»: el canto del gran silencio.', '“The Lord being buried, they sealed the tomb, rolling a stone to its entrance”: the chant of the great silence.', '', '', '', '', ''),
   'listen': [listen('Coro de la Catedral de Westminster', 'polyphony', 'https://www.youtube.com/watch?v=k2PsUA-lU90')]},
  {'title': 'Ruht wohl · Bach', 'lang': 'de', 'sub': k('Pasión según San Juan, BWV 245', 'Saint John Passion, BWV 245', 'Passione secondo Giovanni', 'Paixão segundo São João', 'Passion selon saint Jean', 'Johannes-Passion', 'Passio secundum Ioannem'),
   'note': k('«Descansad en paz, santos restos; ya no os lloraré»: el canto de cuna de Bach ante el sepulcro, que ya mira hacia el cielo abierto.', '“Rest well, you holy limbs; I will weep for you no more”: Bach’s lullaby at the tomb, already looking toward heaven opened.', '', '', '', '', ''),
   'listen': [listen('Philippe Herreweghe', 'orchestra', 'https://www.youtube.com/watch?v=1cMrlPdvpSg')]},
  {'title': 'Exsultet', 'lang': 'la', 'sub': k('Pregón pascual de la Vigilia', 'Easter proclamation of the Vigil', 'Preconio pasquale', 'Precónio pascal', 'Annonce de la Pâque', 'Osterlob', 'Praeconium paschale'),
   'note': k('«Exulten los coros de los ángeles… esta es la noche»: el canto que anuncia la Pascua junto al cirio encendido.', '“Exult, let them exult, the hosts of heaven… this is the night”: the chant that proclaims Easter beside the lit candle.', '', '', '', '', ''),
   'listen': [listen('Marvels of Christendom', 'chant', 'https://www.youtube.com/watch?v=NEs4d3cCX9s')]}],
 'playlistLabel': k('Sábado Santo: escucha las tres piezas seguidas', 'Holy Saturday: play all three pieces', 'Sabato Santo: ascolta tutti i brani', 'Sábado Santo: ouve todas as peças', 'Samedi saint : écoute les trois pièces', 'Karsamstag: alle Stücke anhören', 'Sabbatum Sanctum: omnia audi'),
 'bookDeep': {'links': [HO | {'lang': 'es'}, HOEN | {'lang': 'en'}],
  'es': {'title': 'La homilía antigua del Sábado Santo', 'paras': [
   'En el oficio de lectura del Sábado Santo, la Iglesia lee una homilía muy antigua, de autor desconocido, sobre el descenso de Cristo a los infiernos. Es uno de los textos más bellos de toda la liturgia.',
   'Empieza con una pregunta: ¿qué es lo que hoy sucede? Y responde: un gran silencio envuelve la tierra; un gran silencio, porque el Rey duerme. La tierra está en silencio porque Dios, hecho hombre, descansa en el sepulcro.',
   'Pero ese silencio no es vacío. La homilía cuenta que Cristo baja a buscar a los que vivían en tinieblas, y sobre todo a Adán, el primer hombre, como el pastor que busca a la oveja perdida.',
   'Cristo toma a Adán de la mano y le dice: despierta, tú que duermes, levántate, y Cristo será tu luz. Y más adelante: levántate, salgamos de aquí.',
   'La homilía une la cruz con el paraíso perdido: el costado de Cristo, abierto por la lanza, recuerda el costado de Adán del que nació Eva, y el árbol de la cruz reemplaza al árbol del que Adán fue apartado. Cristo le dice: dormí en la cruz y la lanza atravesó mi costado por ti.',
   'Es un texto para leer despacio, en el silencio de este día, mientras la Iglesia espera junto al sepulcro la noche de la Pascua.',
   'La homilía está gratis en la página del Vaticano, en español y en inglés, y se lee en cinco minutos.']},
  'en': {'title': 'The ancient homily for Holy Saturday', 'paras': [
   'In the Office of Readings for Holy Saturday, the Church reads a very ancient homily, by an unknown author, on Christ’s descent into hell. It is one of the most beautiful texts in the whole liturgy.',
   'It begins with a question: what is happening today? And it answers: a great silence covers the earth; a great silence, because the King is asleep. The earth is silent because God, made man, rests in the tomb.',
   'But that silence is not empty. The homily tells that Christ goes down to seek those who lived in darkness, and above all Adam, the first man, like the shepherd seeking the lost sheep.',
   'Christ takes Adam by the hand and says to him: awake, O sleeper, arise, and Christ will give you light. And later: rise, let us go hence.',
   'The homily joins the cross with paradise lost: Christ’s side, opened by the lance, recalls the side of Adam from which Eve came, and the tree of the cross replaces the tree from which Adam was banished. Christ tells him: I slept on the cross and the lance pierced my side for you.',
   'It is a text to read slowly, in the silence of this day, while the Church waits by the tomb for the night of Easter.',
   'The homily is free on the Vatican website, in Spanish and English, and takes five minutes to read.']}}}

if __name__ == '__main__':
    build(D)
