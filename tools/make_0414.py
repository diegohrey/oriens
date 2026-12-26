import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 14 de abril de 2027: miércoles de la III semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-14'}
VN = {'label': 'Vatican News · Santos del 14 de abril: Santos Tiburcio, Valeriano y Máximo', 'url': 'https://www.vaticannews.va/es/santos/04/14.html'}
ST = {'label': 'Benedicto XVI · Audiencia general del 10 de enero de 2007: San Esteban, protomártir (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2007/documents/hf_ben-xvi_aud_20070110.html'}
STEN = {'label': 'Benedict XVI · General Audience, January 10, 2007: Saint Stephen, the protomartyr (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2007/documents/hf_ben-xvi_aud_20070110.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / yo soy el pan de vida. / Todo lo que me da el Padre vendrá a mí, / y al que venga a mí / no lo echaré fuera. / Porque he bajado del cielo, / no para hacer mi voluntad, / sino la voluntad del que me ha enviado. // '
      'Y esta es la voluntad de mi Padre: / que todo el que ve al Hijo y cree en él / tenga vida eterna, / y yo lo resucitaré en el último día. // '
      'Hoy los Hechos cuentan / que Felipe anunciaba a Cristo en Samaría, / y hubo una gran alegría en aquella ciudad. // '
      'Señor, / recíbeme hoy como soy, / no me eches fuera, / y lléname de esa alegría. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / aclamad al Señor, tierra entera, / tocad en honor de su nombre. // '
      'Hoy recordamos a los santos Tiburcio y Valeriano, / dos hermanos de Roma. / Según la tradición, / Valeriano era el esposo de Santa Cecilia, / y ella le enseñó a conocer a Cristo. // '
      'Esta noche, / antes de dormir, / da gracias por la persona / que te habló de Dios por primera vez. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: I am the bread of life. Everything the Father gives me will come to me, and whoever comes to me I will not cast out. For I have come down from heaven, not to do my own will, but the will of the one who sent me. And this is my Father’s will: that everyone who sees the Son and believes in him may have eternal life, and I will raise him up on the last day. '
         'Today the Acts tell us that Philip proclaimed Christ in Samaria, and there was great joy in that city. Lord, receive me today as I am, do not cast me out, and fill me with that joy. Amen.')

D = {'date': '2027-04-14', 'slug': 'santos-tiburcio-y-valeriano', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santos Tiburcio y Valeriano', 'title': 'Dos hermanos que conocieron a Cristo por Cecilia', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la III semana de Pascua · Hch 8,1b-8; Sal 65; Jn 6,35-40',
  'virtue': 'Dar testimonio',
  'gesture': 'Hoy agradece a quien te habló de Dios por primera vez.',
  'life': ['Tiburcio y Valeriano fueron dos hermanos cristianos de Roma en el siglo III. Lo que sabemos de ellos viene sobre todo de la tradición que se conserva en las Actas de Santa Cecilia.',
           'Según esa tradición, Valeriano era el esposo de Santa Cecilia. Ella le habló de Cristo, él se bautizó, y después compartió la fe con su hermano Tiburcio.',
           'Los dos hermanos se dedicaron a una obra de misericordia arriesgada en tiempos de persecución: dar sepultura a los cristianos que habían dado su vida por Cristo. Por eso fueron detenidos y condenados.',
           'La tradición cuenta que antes de dar ellos también su vida por la fe, su testimonio llevó a Cristo al oficial que los custodiaba, Máximo, que hoy es venerado con ellos. Fueron sepultados junto a la vía Apia, en el cementerio de Pretextato.'],
  'facts': ['Según la tradición, Valeriano era el esposo de Santa Cecilia.', 'Los dos hermanos daban sepultura a los cristianos perseguidos.', 'Fueron sepultados junto a la vía Apia, en el cementerio de Pretextato.'],
  'book': {'title': 'San Esteban, protomártir', 'author': 'Benedicto XVI, 2007', 'quote': 'Esta es la primera lección que podemos aprender de san Esteban: la caridad y el anuncio van siempre juntos.', 'cite': 'Audiencia general del 10 de enero de 2007', 'note': 'La catequesis de Benedicto XVI sobre San Esteban y sobre cómo la persecución en Jerusalén llevó el Evangelio a Samaría, como cuenta la primera lectura de hoy.'},
  'sources': [EV, VN, ST],
  'nameNote': 'Valeriano viene del latín «valere», ser fuerte; Tiburcio, de Tíbur, la actual Tívoli, cerca de Roma.'},
 'en': {'name': 'Saints Tiburtius and Valerian', 'title': 'Two brothers who came to Christ through Cecilia', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Third Week of Easter · Acts 8:1b-8; Ps 66; Jn 6:35-40',
  'virtue': 'Bearing witness',
  'gesture': 'Today thank the person who first spoke to you about God.',
  'life': ['Tiburtius and Valerian were two Christian brothers in Rome in the third century. What we know of them comes mainly from the tradition preserved in the Acts of Saint Cecilia.',
           'According to that tradition, Valerian was Saint Cecilia’s husband. She spoke to him of Christ, he was baptized, and then he shared the faith with his brother Tiburtius.',
           'The two brothers devoted themselves to a risky work of mercy in times of persecution: burying the Christians who had given their lives for Christ. For this they were arrested and condemned.',
           'Tradition says that before they too gave their lives for the faith, their witness brought to Christ the officer who guarded them, Maximus, who is venerated with them today. They were buried beside the Appian Way, in the cemetery of Praetextatus.'],
  'facts': ['According to tradition, Valerian was Saint Cecilia’s husband.', 'The two brothers buried persecuted Christians.', 'They were buried beside the Appian Way, in the cemetery of Praetextatus.'],
  'book': {'title': 'Saint Stephen, the protomartyr', 'author': 'Benedict XVI, 2007', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on Saint Stephen and on how persecution in Jerusalem carried the Gospel to Samaria, as today’s first reading tells.'},
  'sources': [STEN],
  'nameNote': 'Valerian comes from the Latin “valere,” to be strong; Tiburtius, from Tibur, today’s Tivoli, near Rome.'},
 'short': {
  'it': ('Santi Tiburzio e Valeriano', 'Due fratelli che conobbero Cristo grazie a Cecilia', 'Oggi ringrazia chi ti ha parlato di Dio per la prima volta.', 'Signore, accoglimi come sono e riempimi di gioia. Amen.', 'Valeriano era lo sposo di santa Cecilia.', 'Dare testimonianza'),
  'pt': ('Santos Tibúrcio e Valeriano', 'Dois irmãos que conheceram Cristo por Cecília', 'Hoje agradece a quem te falou de Deus pela primeira vez.', 'Senhor, acolhe-me como sou e enche-me de alegria. Amém.', 'Valeriano era o esposo de Santa Cecília.', 'Dar testemunho'),
  'fr': ('Saints Tiburce et Valérien', 'Deux frères venus au Christ par Cécile', 'Aujourd’hui, remercie qui t’a parlé de Dieu la première fois.', 'Seigneur, accueille-moi tel que je suis et remplis-moi de joie. Amen.', 'Valérien était l’époux de sainte Cécile.', 'Rendre témoignage'),
  'de': ('Heilige Tiburtius und Valerian', 'Zwei Brüder, die durch Cäcilia zu Christus fanden', 'Danke heute dem Menschen, der dir zuerst von Gott erzählt hat.', 'Herr, nimm mich an, wie ich bin, und erfülle mich mit Freude. Amen.', 'Valerian war der Gatte der hl. Cäcilia.', 'Zeugnis geben'),
  'la': ('Sancti Tiburtius et Valerianus', 'Fratres per Caeciliam ad Christum conversi', 'Hodie gratias age ei qui tibi de Deo locutus est.', 'Domine, suscipe me. Amen.', 'Valerianus sponsus Caeciliae.', 'Testimonium dare')},
 'bookShort': ('Sanctus Stephanus protomartyr', 'Benedictus XVI'),
 'names': {'la': 'Tiburtius et Valerianus', 'es': 'Tiburcio y Valeriano', 'it': 'Tiburzio e Valeriano', 'pt': 'Tibúrcio e Valeriano', 'fr': 'Tiburce et Valérien', 'en': 'Tiburtius and Valerian', 'de': 'Tiburtius und Valerian', 'pl': 'Tyburcjusz i Walerian', 'tl': 'Tiburcio at Valeriano', 'sw': 'Tiburtio na Valeriano'},
 'feast': k('14 de abril', 'April 14', '14 aprile', '14 de abril', '14 avril', '14. April', 'XVIII Kalendas Maias'),
 'places': [
  {'lat': 41.8607, 'lon': 12.5185, 'year': '230', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, vía Apia, cementerio de Pretextato', 'Lugar de su sepultura.'), ('en', 'Rome, Appian Way, cemetery of Praetextatus', 'Their burial place.'), ('it', 'Roma, via Appia, Pretestato', 'Luogo della sepoltura.'), ('pt', 'Roma, via Ápia', 'Lugar da sepultura.'), ('fr', 'Rome, voie Appienne', 'Lieu de leur sépulture.'), ('de', 'Rom, Via Appia', 'Ort ihrer Beisetzung.'), ('la', 'Roma, via Appia', 'Locus sepulturae.')]}},
  {'lat': 32.2763, 'lon': 35.1952, 'year': '35', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Samaría', 'Felipe anuncia a Cristo y hay gran alegría.'), ('en', 'Samaria', 'Philip proclaims Christ and there is great joy.'), ('it', 'Samaria', 'Filippo annuncia Cristo.'), ('pt', 'Samaria', 'Filipe anuncia Cristo.'), ('fr', 'Samarie', 'Philippe annonce le Christ.'), ('de', 'Samarien', 'Philippus verkündet Christus.'), ('la', 'Samaria', 'Philippus Christum praedicat.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los santos Tiburcio y Valeriano', 'lead': '«Cantantibus organis», la antífona de Santa Cecilia, la esposa de Valeriano; «Jubilate Deo omnis terra», «aclamad al Señor, tierra entera», el salmo 65 del día en la música de Giovanni Gabrieli, y «Justorum animae», «las almas de los justos están en las manos de Dios», de William Byrd.'},
                'en': {'title': 'Music for Saints Tiburtius and Valerian', 'lead': '“Cantantibus organis,” the antiphon of Saint Cecilia, Valerian’s wife; “Jubilate Deo omnis terra,” “shout to God, all the earth,” the day’s Psalm 66 set by Giovanni Gabrieli; and “Justorum animae,” “the souls of the just are in the hand of God,” by William Byrd.'}},
 'hymns': [
  {'title': 'Cantantibus organis', 'lang': 'la', 'sub': k('Antífona gregoriana de Santa Cecilia', 'Gregorian antiphon of Saint Cecilia', 'Antifona di santa Cecilia', 'Antífona de Santa Cecília', 'Antienne de sainte Cécile', 'Antiphon der hl. Cäcilia', 'Antiphona'),
   'note': k('«Mientras sonaban los instrumentos, Cecilia cantaba en su corazón al Señor»: la esposa de Valeriano.', '“While the instruments played, Cecilia sang in her heart to the Lord”: Valerian’s wife.', '', '', '', '', ''),
   'listen': [listen('Schola Cantorum Extrematurensis', 'chant', 'https://www.youtube.com/watch?v=QTiT2KbAMbI')]},
  {'title': 'Jubilate Deo omnis terra · Gabrieli', 'lang': 'la', 'sub': k('Salmo 65, a ocho voces', 'Psalm 66, for eight voices', 'Salmo 66', 'Salmo 66', 'Psaume 66', 'Psalm 66', 'Psalmus LXV'),
   'note': k('El salmo de hoy en la alegría de dos coros que se responden, como en San Marcos de Venecia.', 'Today’s psalm in the joy of two answering choirs, as in Saint Mark’s, Venice.', '', '', '', '', ''),
   'listen': [listen('John Rutter, The Cambridge Singers y La Nuova Musica', 'choir', 'https://www.youtube.com/watch?v=6QJdrtxldmI')]},
  {'title': 'Justorum animae · Byrd', 'lang': 'la', 'sub': k('Ofertorio sobre Sabiduría 3', 'Offertory on Wisdom 3', 'Offertorio su Sapienza 3', 'Ofertório sobre Sabedoria 3', 'Offertoire sur Sagesse 3', 'Offertorium über Weisheit 3', 'Offertorium'),
   'note': k('«Las almas de los justos están en las manos de Dios»: para los testigos de los primeros siglos.', '“The souls of the just are in the hand of God”: for the witnesses of the first centuries.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=y7P1Zs_27es')]}],
 'playlistLabel': k('Santos Tiburcio y Valeriano: escucha las tres piezas seguidas', 'Saints Tiburtius and Valerian: play all three pieces', 'Santi Tiburzio e Valeriano: ascolta tutti i brani', 'Santos Tibúrcio e Valeriano: ouve todas as peças', 'Saints Tiburce et Valérien : écoute les trois pièces', 'Hll. Tiburtius und Valerian: alle Stücke anhören', 'SS. Tiburtius et Valerianus: omnia audi'),
 'bookDeep': {'links': [ST | {'lang': 'es'}, STEN | {'lang': 'en'}],
  'es': {'title': 'San Esteban, protomártir', 'paras': [
   'El 10 de enero de 2007, Benedicto XVI dedicó su audiencia general a San Esteban, el primero de los siete hombres que los apóstoles eligieron para servir a los pobres de Jerusalén.',
   'El Papa recuerda que los apóstoles les impusieron las manos, y que Esteban, además de servir las mesas, anunciaba a Cristo con sabiduría y valentía.',
   'Esteban leía todo el Antiguo Testamento a la luz de la cruz y la Resurrección de Jesús. Por eso sus adversarios lo acusaron, y terminó apedreado fuera de la ciudad, perdonando a quienes le hacían daño.',
   'Saulo estaba presente aquel día. El Papa señala que, años después, ya convertido en San Pablo, retomó la manera en que Esteban leía las Escrituras a partir de Cristo.',
   'Después de Esteban vino una persecución, y los creyentes se dispersaron. Pero esa dispersión se convirtió en misión: el Evangelio llegó a Samaría, Fenicia, Siria y Antioquía. Es lo que cuenta la primera lectura de hoy.',
   'La primera lección, dice el Papa, es que la caridad y el anuncio van siempre juntos. Y recuerda la frase de Tertuliano: la sangre de los cristianos es semilla.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Saint Stephen, the protomartyr', 'paras': [
   'On January 10, 2007, Benedict XVI devoted his general audience to Saint Stephen, the first of the seven men the apostles chose to serve the poor of Jerusalem.',
   'The Pope recalls that the apostles laid hands on them, and that Stephen, besides serving at table, proclaimed Christ with wisdom and courage.',
   'Stephen read the whole Old Testament in the light of Jesus’ cross and Resurrection. That is why his adversaries accused him, and he ended up stoned outside the city, forgiving those who harmed him.',
   'Saul was present that day. The Pope notes that years later, now Saint Paul, he took up Stephen’s way of reading the Scriptures from Christ.',
   'After Stephen came a persecution, and the believers were scattered. But that scattering became mission: the Gospel reached Samaria, Phoenicia, Syria and Antioch. That is what today’s first reading tells.',
   'The first lesson, the Pope says, is that charity and proclamation always go together. And he recalls Tertullian’s saying: the blood of Christians is a seed.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
