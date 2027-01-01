import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 19 de mayo de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-19'}
VN = {'label': 'Vatican News · Santos del 19 de mayo: San Pedro Celestino V, papa', 'url': 'https://www.vaticannews.va/es/santos/05/19.html'}
BX = {'label': 'Benedicto XVI · Homilía en Sulmona, 4 de julio de 2010, sobre San Pedro Celestino (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/homilies/2010/documents/hf_ben-xvi_hom_20100704_sulmona.html'}
BXEN = {'label': 'Benedict XVI · Homily in Sulmona, July 4, 2010, on Saint Peter Celestine (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/homilies/2010/documents/hf_ben-xvi_hom_20100704_sulmona.html'}

AM = ('Señor Jesús, / hoy Juan te dijo: / Maestro, hemos visto a uno que echaba demonios en tu nombre, / y se lo quisimos impedir, / porque no es de los nuestros. / Y tú le respondiste: / no se lo impidáis, / porque uno que hace un milagro en mi nombre / no puede luego hablar mal de mí. / El que no está contra nosotros / está a favor nuestro. // '
      'Señor, / líbrame de los celos y de los bandos, / y enséñame a alegrarme del bien que hacen otros. / Como San Pedro Celestino, / dame amor al silencio, / para escuchar tu voz / en medio del ruido de este día. / La sabiduría, dice hoy la Palabra, / enseña a sus hijos y cuida a los que la buscan. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / completa es la paz de los que aman tu ley. // '
      'Hoy recordamos a San Pedro Celestino, / un ermitaño que amaba el silencio / y fue elegido papa cuando ya era anciano. / Concedió el perdón a los peregrinos de L’Aquila, / y a los pocos meses dejó el papado con humildad. // '
      'Esta noche, / antes de dormir, / guarda un minuto de silencio con Dios. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today John said to you: Teacher, we saw someone driving out demons in your name, and we tried to prevent him because he does not follow us. And you answered: Do not prevent him. There is no one who performs a mighty deed in my name who can at the same time speak ill of me. For whoever is not against us is for us. '
         'Lord, free me from jealousy and factions, and teach me to rejoice in the good that others do. Like Saint Peter Celestine, give me a love of silence, to hear your voice amid the noise of this day. Wisdom, says the Word today, teaches her children and cares for those who seek her. Amen.')

D = {'date': '2027-05-19', 'slug': 'san-pedro-celestino-v', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Pedro Celestino V, papa', 'title': 'El ermitaño que fue papa', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la VII semana del tiempo ordinario · Eclo 4,11-19; Sal 118; Mc 9,38-40',
  'virtue': 'Humildad',
  'gesture': 'Hoy guarda cinco minutos de silencio para escuchar a Dios.',
  'life': ['Pedro de Morrone nació hacia 1209 en el Molise, en Italia, en una familia campesina. Muy joven se hizo monje benedictino y luego se retiró a vivir como ermitaño en los montes de los Abruzos, sobre todo en el monte Morrone, cerca de Sulmona.',
           'Su fama de santidad atrajo a muchos discípulos, y con ellos fundó una congregación de monjes, que después se llamaron celestinos. Vivía en pobreza, oración y penitencia, y buscaba a Dios en el silencio.',
           'En 1294, después de más de dos años sin papa, los cardenales reunidos en Perugia lo eligieron, cuando ya era anciano. Fue coronado en la basílica de Collemaggio, en L’Aquila, y tomó el nombre de Celestino V. Allí concedió el perdón a quien visitara la basílica confesado, el 29 de agosto: la «Perdonanza», que se celebra hasta hoy.',
           'Sintiéndose incapaz de gobernar la Iglesia, renunció al papado el 13 de diciembre de 1294 y quiso volver a su vida de ermitaño. Su sucesor lo mantuvo bajo custodia en el castillo de Fumone, donde partió a la casa del Padre el 19 de mayo de 1296. Fue canonizado en 1313.'],
  'facts': ['Vivió como ermitaño en el monte Morrone.', 'Fue elegido papa en 1294 y renunció ese mismo año.', 'Creó la «Perdonanza» de L’Aquila.'],
  'book': {'title': 'Homilía en Sulmona sobre San Pedro Celestino', 'author': 'Benedicto XVI, 2010', 'quote': 'El silencio se transforma así en el elemento que caracteriza su vida cotidiana.', 'cite': 'Homilía en Sulmona, 4 de julio de 2010', 'note': 'Benedicto XVI fue a Sulmona, al pie del monte Morrone, para los ochocientos años del nacimiento del santo.'},
  'sources': [EV, VN, BX],
  'nameNote': 'Celestino viene del latín «caelestis»: celestial, del cielo.'},
 'en': {'name': 'Saint Peter Celestine V, Pope', 'title': 'The hermit who became pope', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Seventh Week in Ordinary Time · Sir 4:11-19; Ps 119; Mk 9:38-40',
  'virtue': 'Humility',
  'gesture': 'Today keep five minutes of silence to listen to God.',
  'life': ['Peter of Morrone was born around 1209 in Molise, in Italy, into a farming family. Very young he became a Benedictine monk and then withdrew to live as a hermit in the mountains of Abruzzo, above all on Mount Morrone, near Sulmona.',
           'His reputation for holiness drew many disciples, and with them he founded a congregation of monks, later called Celestines. He lived in poverty, prayer and penance, and sought God in silence.',
           'In 1294, after more than two years without a pope, the cardinals gathered in Perugia elected him, when he was already old. He was crowned in the basilica of Collemaggio, in L’Aquila, and took the name Celestine V. There he granted pardon to all who visited the basilica after confession on August 29: the “Perdonanza,” celebrated to this day.',
           'Feeling unable to govern the Church, he resigned the papacy on December 13, 1294, wishing to return to his hermit life. His successor kept him in custody in the castle of Fumone, where he went home to the Father on May 19, 1296. He was canonized in 1313.'],
  'facts': ['He lived as a hermit on Mount Morrone.', 'He was elected pope in 1294 and resigned that same year.', 'He created the “Perdonanza” of L’Aquila.'],
  'book': {'title': 'Homily in Sulmona on Saint Peter Celestine', 'author': 'Benedict XVI, 2010', 'quote': '', 'cite': '', 'note': 'Benedict XVI went to Sulmona, at the foot of Mount Morrone, for the eight hundredth anniversary of the saint’s birth.'},
  'sources': [BXEN],
  'nameNote': 'Celestine comes from the Latin “caelestis”: heavenly.'},
 'short': {
  'it': ('San Pietro Celestino V, papa', 'L’eremita diventato papa', 'Oggi custodisci cinque minuti di silenzio con Dio.', 'Signore, insegnami ad ascoltarti nel silenzio. Amen.', 'Istituì la Perdonanza dell’Aquila.', 'Umiltà'),
  'pt': ('São Pedro Celestino V, papa', 'O eremita que foi papa', 'Hoje guarda cinco minutos de silêncio com Deus.', 'Senhor, ensina-me a escutar-te no silêncio. Amém.', 'Criou a Perdonanza de L’Aquila.', 'Humildade'),
  'fr': ('Saint Pierre Célestin V, pape', 'L’ermite devenu pape', 'Aujourd’hui, garde cinq minutes de silence avec Dieu.', 'Seigneur, apprends-moi à t’écouter dans le silence. Amen.', 'Il institua la Perdonanza de L’Aquila.', 'Humilité'),
  'de': ('Heiliger Petrus Cölestin V., Papst', 'Der Einsiedler, der Papst wurde', 'Halte heute fünf Minuten Stille mit Gott.', 'Herr, lehre mich, dich in der Stille zu hören. Amen.', 'Er stiftete die Perdonanza von L’Aquila.', 'Demut'),
  'la': ('Sanctus Petrus Caelestinus V, papa', 'Eremita qui papa factus est', 'Hodie quinque minuta silentii cum Deo serva.', 'Domine, doce me te in silentio audire. Amen.', 'Perdonantiam Aquilanam instituit.', 'Humilitas')},
 'bookShort': ('Homilia Sulmonae de S. Petro Caelestino', 'Benedictus XVI'),
 'names': {'la': 'Petrus', 'es': 'Pedro', 'it': 'Pietro', 'pt': 'Pedro', 'fr': 'Pierre', 'en': 'Peter', 'de': 'Petrus', 'pl': 'Piotr', 'tl': 'Pedro', 'sw': 'Petro'},
 'feast': k('19 de mayo', 'May 19', '19 maggio', '19 de maio', '19 mai', '19. Mai', 'XIV Kalendas Iunias'),
 'places': [
  {'lat': 42.0754, 'lon': 13.9225, 'year': '1294', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Monte Morrone, Sulmona', 'Su ermita de San Onofre.'), ('en', 'Mount Morrone, Sulmona', 'His hermitage of Saint Onuphrius.'), ('it', 'Monte Morrone, Sulmona', 'Eremo di Sant’Onofrio.'), ('pt', 'Monte Morrone, Sulmona', 'Sua ermida.'), ('fr', 'Mont Morrone, Sulmona', 'Son ermitage.'), ('de', 'Monte Morrone, Sulmona', 'Seine Einsiedelei.'), ('la', 'Mons Morronus', 'Eremus eius.')]}},
  {'lat': 42.3454, 'lon': 13.4079, 'year': '1294', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'L’Aquila, basílica de Collemaggio', 'Su coronación y la «Perdonanza».'), ('en', 'L’Aquila, basilica of Collemaggio', 'His coronation and the “Perdonanza.”'), ('it', 'L’Aquila, Collemaggio', 'Incoronazione e Perdonanza.'), ('pt', 'L’Aquila, Collemaggio', 'Coroação e Perdonanza.'), ('fr', 'L’Aquila, Collemaggio', 'Couronnement et Perdonanza.'), ('de', 'L’Aquila, Collemaggio', 'Krönung und Perdonanza.'), ('la', 'Aquila, Collemadium', 'Coronatio.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Pedro Celestino', 'lead': '«Sicut cervus», de Palestrina, «como busca la cierva corrientes de agua», para el ermitaño que buscaba a Dios; «Nada te turbe», de Taizé, para su paz en medio de las pruebas, y el «Miserere» de Allegri, para el papa del perdón.'},
                'en': {'title': 'Music for Saint Peter Celestine', 'lead': 'Palestrina’s “Sicut cervus,” “as the deer longs for running streams,” for the hermit who sought God; Taizé’s “Nada te turbe,” for his peace amid trials; and Allegri’s “Miserere,” for the pope of pardon.'}},
 'hymns': [
  {'title': 'Sicut cervus · Palestrina', 'lang': 'la', 'sub': k('Motete sobre el salmo 41', 'Motet on Psalm 42', 'Mottetto sul salmo 41', 'Moteto sobre o salmo 41', 'Motet sur le psaume 41', 'Motette über Psalm 42', 'Motettum'),
   'note': k('«Como busca la cierva corrientes de agua, así mi alma te busca a ti, Dios mío»: la sed del ermitaño.', '“As the deer longs for running streams, so my soul longs for you, O God”: the hermit’s thirst.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=P7j1JEXWP3g')]},
  {'title': 'Nada te turbe · Taizé', 'lang': 'es', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Cantus'),
   'note': k('«Nada te turbe, nada te espante: solo Dios basta»: las palabras de Santa Teresa para quien busca a Dios en el silencio.', '“Let nothing disturb you, nothing frighten you: God alone suffices”: Saint Teresa’s words for one who seeks God in silence.', '', '', '', '', ''),
   'listen': [listen('Notre Dame Newman Centre', 'choir', 'https://www.youtube.com/watch?v=FgtNVMsLU0E')]},
  {'title': 'Miserere · Allegri', 'lang': 'la', 'sub': k('Salmo 50', 'Psalm 51', 'Salmo 50', 'Salmo 50', 'Psaume 50', 'Psalm 51', 'Psalmus L'),
   'note': k('«Misericordia, Dios mío, por tu bondad»: para el papa que abrió a los peregrinos la puerta del perdón.', '“Have mercy on me, O God, in your goodness”: for the pope who opened the door of pardon to pilgrims.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=Hm2x22I_CPE')]}],
 'playlistLabel': k('San Pedro Celestino: escucha las tres piezas seguidas', 'Saint Peter Celestine: play all three pieces', 'San Pietro Celestino: ascolta tutti i brani', 'São Pedro Celestino: ouve todas as peças', 'Saint Pierre Célestin : écoute les trois pièces', 'Hl. Petrus Cölestin: alle Stücke anhören', 'S. Petrus Caelestinus: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Homilía en Sulmona sobre San Pedro Celestino', 'paras': [
   'El 4 de julio de 2010, Benedicto XVI celebró la misa en Sulmona, la ciudad al pie del monte Morrone, en el año jubilar por los ochocientos años del nacimiento de San Pedro Celestino.',
   'Dice que la santidad de Celestino no ha perdido su fuerza con el tiempo, y que sigue hablando a los cristianos de hoy.',
   'Lo presenta como un buscador de Dios, que se retiró del mundo para vivir como ermitaño y escuchar al Señor. El silencio, explica, llegó a ser lo que caracterizaba su vida de cada día.',
   'Aclara que su encuentro con Dios no fue fruto de su propio esfuerzo, sino de la gracia de Dios, que lo buscó primero.',
   'Recuerda que en la ermita de San Onofre recibió la noticia de su elección como papa, y que fue coronado en la basílica de Collemaggio, en L’Aquila, donde el propio Benedicto XVI había venerado sus restos después del terremoto de 2009.',
   'Habla de su pontificado breve y lleno de sufrimientos, de su conciencia del pecado y de la misericordia de Dios, que lo llevó a conceder la indulgencia de la «Perdonanza».',
   'Termina pidiendo a los sacerdotes que sean testigos de la reconciliación. El texto está gratis en la página del Vaticano y se lee en quince minutos.']},
  'en': {'title': 'Homily in Sulmona on Saint Peter Celestine', 'paras': [
   'On July 4, 2010, Benedict XVI celebrated Mass in Sulmona, the town at the foot of Mount Morrone, in the jubilee year for the eight hundredth anniversary of the birth of Saint Peter Celestine.',
   'He says that Celestine’s holiness has not lost its strength over time, and that it still speaks to Christians today.',
   'He presents him as a seeker of God, who withdrew from the world to live as a hermit and listen to the Lord. Silence, he explains, became the mark of his daily life.',
   'He makes clear that his encounter with God was not the fruit of his own effort, but of the grace of God, who sought him first.',
   'He recalls that at the hermitage of Saint Onuphrius he received the news of his election as pope, and that he was crowned in the basilica of Collemaggio, in L’Aquila, where Benedict XVI himself had venerated his remains after the 2009 earthquake.',
   'He speaks of his brief pontificate full of suffering, of his awareness of sin and of God’s mercy, which led him to grant the indulgence of the “Perdonanza.”',
   'He ends by asking priests to be witnesses of reconciliation. The text is free on the Vatican website and takes fifteen minutes to read.']}}}

if __name__ == '__main__':
    build(D)
