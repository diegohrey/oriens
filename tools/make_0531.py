import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 31 de mayo de 2027: Visitación de la Santísima Virgen María', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-31'}
BX = {'label': 'Benedicto XVI · Discurso al final del mes mariano, 31 de mayo de 2008, fiesta de la Visitación (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/speeches/2008/may/documents/hf_ben-xvi_spe_20080531_mese-mariano.html'}
BXEN = {'label': 'Benedict XVI · Address at the end of the Marian month, May 31, 2008, feast of the Visitation (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/speeches/2008/may/documents/hf_ben-xvi_spe_20080531_mese-mariano.html'}

AM = ('Señor Jesús, / hoy tu madre se puso en camino / y fue deprisa a la montaña, / a un pueblo de Judá. / Entró en casa de Zacarías / y saludó a Isabel. / Y en cuanto Isabel oyó el saludo de María, / el niño saltó de alegría en su vientre, / y ella, llena del Espíritu Santo, exclamó: / bendita tú entre las mujeres, / y bendito el fruto de tu vientre. / Dichosa tú, que has creído. / Y María dijo: / proclama mi alma la grandeza del Señor, / se alegra mi espíritu en Dios, mi salvador. // '
      'Señor, / dame la prisa de María / para servir a los que me necesitan, / y su alegría para cantar tus maravillas / en medio de mi casa. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / qué grande es en medio de ti el Santo de Israel. // '
      'Hoy celebramos la Visitación: / María, embarazada de Jesús, / fue a ayudar a su prima Isabel. / Isabel la llamó bendita, / y María cantó el Magníficat. / Con esta fiesta termina el mes de mayo, / el mes de la Virgen. // '
      'Esta noche, / antes de dormir, / reza despacio el Magníficat / o un avemaría. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today your mother set out and traveled in haste to the hill country, to a town of Judah. She entered the house of Zechariah and greeted Elizabeth. When Elizabeth heard Mary’s greeting, the infant leaped in her womb, and Elizabeth, filled with the Holy Spirit, cried out: blessed are you among women, and blessed is the fruit of your womb. Blessed are you who believed. And Mary said: my soul proclaims the greatness of the Lord; my spirit rejoices in God my savior. '
         'Lord, give me Mary’s haste to serve those who need me, and her joy to sing your wonders in the midst of my home. Amen.')

D = {'date': '2027-05-31', 'slug': 'visitacion-de-la-virgen-maria', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'Visitación de la Santísima Virgen María', 'title': 'María va deprisa a servir', 'am': AM, 'pm': PM,
  'liturgy': 'Visitación de la Virgen María · Sof 3,14-18 o Rom 12,9-16b; Is 12; Lc 1,39-56',
  'virtue': 'Servicio',
  'gesture': 'Hoy visita o llama a alguien de tu familia que necesite compañía.',
  'life': ['El 31 de mayo la Iglesia celebra la fiesta de la Visitación: el viaje de María a casa de su prima Isabel, contado por San Lucas. Con esta fiesta se cierra el mes de mayo, dedicado a la Virgen.',
           'Después de que el ángel le anunció que sería la madre del Hijo de Dios, María supo que Isabel, ya mayor, esperaba un hijo. Sin pensar en sí misma, se puso en camino deprisa hacia la montaña de Judá para ayudarla, y se quedó con ella unos tres meses.',
           'Cuando Isabel oyó el saludo de María, el niño que llevaba en su vientre, Juan el Bautista, saltó de alegría. Isabel, llena del Espíritu Santo, la llamó bendita entre las mujeres, y de sus palabras nació la segunda parte del avemaría.',
           'María respondió con el Magníficat, el canto en el que alaba a Dios, que mira la humildad de su esclava, derriba a los poderosos y enaltece a los humildes. La Iglesia lo canta cada tarde en las Vísperas.'],
  'facts': ['María se quedó unos tres meses con Isabel.', 'Las palabras de Isabel forman parte del avemaría.', 'El Magníficat se canta cada tarde en las Vísperas.'],
  'book': {'title': 'Discurso al final del mes mariano', 'author': 'Benedicto XVI, 2008', 'quote': 'He aquí la grandeza sencilla y sublime de María.', 'cite': 'Discurso del 31 de mayo de 2008', 'note': 'Las palabras de Benedicto XVI en la fiesta de la Visitación, al terminar el rosario del mes de mayo.'},
  'sources': [EV, BX],
  'nameNote': 'Visitación viene del latín «visitare»: ir a ver a alguien con frecuencia y con cariño.'},
 'en': {'name': 'The Visitation of the Blessed Virgin Mary', 'title': 'Mary hurries to serve', 'prayer': PR_EN,
  'liturgy': 'Visitation of the Blessed Virgin Mary · Zep 3:14-18a or Rom 12:9-16; Is 12; Lk 1:39-56',
  'virtue': 'Service',
  'gesture': 'Today visit or call a family member who needs company.',
  'life': ['On May 31 the Church celebrates the feast of the Visitation: Mary’s journey to the house of her cousin Elizabeth, told by Saint Luke. This feast closes the month of May, dedicated to the Virgin.',
           'After the angel announced that she would be the mother of the Son of God, Mary learned that Elizabeth, already old, was expecting a child. Without thinking of herself, she set out in haste to the hill country of Judah to help her, and stayed with her about three months.',
           'When Elizabeth heard Mary’s greeting, the child in her womb, John the Baptist, leaped for joy. Elizabeth, filled with the Holy Spirit, called her blessed among women, and from her words came the second part of the Hail Mary.',
           'Mary answered with the Magnificat, the song in which she praises God, who looks on the lowliness of his servant, casts down the mighty and lifts up the lowly. The Church sings it every evening at Vespers.'],
  'facts': ['Mary stayed with Elizabeth about three months.', 'Elizabeth’s words form part of the Hail Mary.', 'The Magnificat is sung every evening at Vespers.'],
  'book': {'title': 'Address at the end of the Marian month', 'author': 'Benedict XVI, 2008', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s words on the feast of the Visitation, at the end of the rosary of the month of May.'},
  'sources': [BXEN],
  'nameNote': 'Visitation comes from the Latin “visitare”: to go and see someone often and with affection.'},
 'short': {
  'it': ('Visitazione della Beata Vergine Maria', 'Maria va in fretta a servire', 'Oggi visita o chiama un familiare che ha bisogno di compagnia.', 'L’anima mia magnifica il Signore. Amen.', 'Maria restò con Elisabetta tre mesi.', 'Servizio'),
  'pt': ('Visitação de Nossa Senhora', 'Maria vai depressa servir', 'Hoje visita ou liga a alguém da família que precise de companhia.', 'A minha alma engrandece o Senhor. Amém.', 'Maria ficou três meses com Isabel.', 'Serviço'),
  'fr': ('Visitation de la Vierge Marie', 'Marie se hâte de servir', 'Aujourd’hui, rends visite ou appelle un proche qui a besoin de compagnie.', 'Mon âme exalte le Seigneur. Amen.', 'Marie resta trois mois avec Élisabeth.', 'Service'),
  'de': ('Mariä Heimsuchung', 'Maria eilt, um zu dienen', 'Besuche oder ruf heute jemanden aus der Familie an, der Gesellschaft braucht.', 'Meine Seele preist die Größe des Herrn. Amen.', 'Maria blieb drei Monate bei Elisabet.', 'Dienst'),
  'la': ('Visitatio Beatae Mariae Virginis', 'Maria festinat servire', 'Hodie propinquum solum visita.', 'Magnificat anima mea Dominum. Amen.', 'Tres menses mansit.', 'Servitium')},
 'bookShort': ('Allocutio in fine mensis Mariani', 'Benedictus XVI'),
 'namesTitle': {'es': 'Qué significa «Magníficat»', 'la': 'Quid significet «Magnificat»', 'en': 'What “Magnificat” means', 'it': 'Che cosa significa «Magnificat»', 'pt': 'O que significa «Magnificat»', 'fr': 'Ce que signifie « Magnificat »', 'de': 'Was „Magnificat“ bedeutet', 'pl': 'Co znaczy „Magnificat”', 'tl': 'Ano ang kahulugan ng «Magnificat»', 'sw': 'Maana ya «Magnificat»'},
 'names': {'la': 'Magnificat', 'es': 'Proclama mi alma', 'it': 'L’anima mia magnifica', 'pt': 'A minha alma engrandece', 'fr': 'Mon âme exalte', 'en': 'My soul proclaims', 'de': 'Meine Seele preist', 'pl': 'Wielbi dusza moja', 'tl': 'Dinadakila ng aking kaluluwa', 'sw': 'Moyo wangu wamtukuza'},
 'feast': k('31 de mayo', 'May 31', '31 maggio', '31 de maio', '31 mai', '31. Mai', 'Pridie Kalendas Iunias'),
 'places': [
  {'lat': 32.7019, 'lon': 35.3033, 'year': '1 a. C.', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nazaret', 'De donde María salió deprisa.'), ('en', 'Nazareth', 'From where Mary set out in haste.'), ('it', 'Nazaret', 'Partenza di Maria.'), ('pt', 'Nazaré', 'Partida de Maria.'), ('fr', 'Nazareth', 'Départ de Marie.'), ('de', 'Nazaret', 'Aufbruch Marias.'), ('la', 'Nazareth', 'Profectio.')]}},
  {'lat': 31.7664, 'lon': 35.1560, 'year': '1 a. C.', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Ain Karem, montaña de Judá', 'Donde la tradición sitúa la casa de Isabel.'), ('en', 'Ein Karem, hill country of Judah', 'Where tradition places Elizabeth’s house.'), ('it', 'Ain Karem', 'Casa di Elisabetta.'), ('pt', 'Ain Karem', 'Casa de Isabel.'), ('fr', 'Aïn Karem', 'Maison d’Élisabeth.'), ('de', 'Ein Karem', 'Haus Elisabets.'), ('la', 'Ain Karem', 'Domus Elisabeth.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Visitación', 'lead': 'El «Magníficat» de Taizé, el canto de María en casa de Isabel; «Bogoróditse Dévo», de Rajmáninov, que repite el saludo de Isabel, «bendito el fruto de tu vientre», y el «Ave Maria» de Tomás Luis de Victoria.'},
                'en': {'title': 'Music for the Visitation', 'lead': 'Taizé’s “Magnificat,” Mary’s song in Elizabeth’s house; Rachmaninoff’s “Bogoroditse Devo,” which repeats Elizabeth’s greeting, “blessed is the fruit of your womb”; and Tomás Luis de Victoria’s “Ave Maria.”'}},
 'hymns': [
  {'title': 'Magnificat', 'lang': 'la', 'sub': k('Canto de Taizé', 'Taizé chant', 'Canto di Taizé', 'Canto de Taizé', 'Chant de Taizé', 'Gesang aus Taizé', 'Canticum'),
   'note': k('«Proclama mi alma la grandeza del Señor»: el canto de María en casa de Isabel.', '“My soul proclaims the greatness of the Lord”: Mary’s song in Elizabeth’s house.', '', '', '', '', ''),
   'listen': [listen('Comunidad de Taizé', 'choir', 'https://www.youtube.com/watch?v=ijHz0HfRt10')]},
  {'title': 'Bogoróditse Dévo · Rajmáninov', 'lang': 'cu', 'sub': k('De las Vísperas, op. 37', 'From the All-Night Vigil, op. 37', 'Dai Vespri, op. 37', 'Das Vésperas, op. 37', 'Des Vêpres, op. 37', 'Aus der Vesper, op. 37', 'Ex Vesperis'),
   'note': k('«Alégrate, Virgen Madre de Dios, bendita tú entre las mujeres y bendito el fruto de tu vientre»: el saludo del ángel y de Isabel.', '“Rejoice, Virgin Mother of God, blessed are you among women and blessed is the fruit of your womb”: the greeting of the angel and of Elizabeth.', '', '', '', '', ''),
   'listen': [listen('Tenebrae', 'choir', 'https://www.youtube.com/watch?v=Gi0V367U2QA')]},
  {'title': 'Ave Maria · Tomás Luis de Victoria', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Dios te salve, María»: la oración que une el saludo del ángel y el de Isabel.', '“Hail Mary”: the prayer that joins the angel’s greeting and Elizabeth’s.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=JDie9CrHv2M')]}],
 'playlistLabel': k('Visitación: escucha las tres piezas seguidas', 'Visitation: play all three pieces', 'Visitazione: ascolta tutti i brani', 'Visitação: ouve todas as peças', 'Visitation : écoute les trois pièces', 'Mariä Heimsuchung: alle Stücke anhören', 'Visitatio: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Discurso al final del mes mariano', 'paras': [
   'El 31 de mayo de 2008, fiesta de la Visitación, Benedicto XVI rezó el rosario con los fieles en la plaza de San Pedro para cerrar el mes de mayo, dedicado a la Virgen.',
   'Explica que el rosario no es una repetición mecánica, sino una meditación bíblica que nos hace recorrer con María la vida del Señor, y anima a las familias y parroquias a seguir rezándolo.',
   'Habla de la Visitación: María, que acababa de recibir el anuncio del ángel y llevaba en su seno al Salvador, salió deprisa de Nazaret para ayudar a su prima Isabel. He aquí, dice, la grandeza sencilla y sublime de María.',
   'Recuerda las palabras de Isabel, llena del Espíritu Santo: dichosa tú, que has creído, porque se cumplirá lo que te ha dicho el Señor.',
   'Explica que el Magníficat reconoce la grandeza de Dios como fundamento de la confianza, y que la fe de María ve a Dios obrar en la historia, aun en medio de las tormentas.',
   'Termina pidiendo que volvamos a casa con el Magníficat en el corazón, que imitemos la disponibilidad de María para servir y que confiemos en la Providencia.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Address at the end of the Marian month', 'paras': [
   'On May 31, 2008, feast of the Visitation, Benedict XVI prayed the rosary with the faithful in Saint Peter’s Square to close the month of May, dedicated to the Virgin.',
   'He explains that the rosary is not a mechanical repetition but a biblical meditation that makes us go through the life of the Lord with Mary, and encourages families and parishes to keep praying it.',
   'He speaks of the Visitation: Mary, who had just received the angel’s announcement and carried the Savior in her womb, set out in haste from Nazareth to help her cousin Elizabeth. Here, he says, is the simple and sublime greatness of Mary.',
   'He recalls the words of Elizabeth, filled with the Holy Spirit: blessed are you who believed that what was spoken to you by the Lord would be fulfilled.',
   'He explains that the Magnificat recognizes God’s greatness as the foundation of trust, and that Mary’s faith sees God at work in history, even amid storms.',
   'He ends by asking us to go home with the Magnificat in our hearts, to imitate Mary’s readiness to serve and to trust in Providence.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
