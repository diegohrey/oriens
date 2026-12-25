import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 15 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-15'}
VA = {'label': 'Santa Sede · Arnoldo Janssen, biografía de la canonización, 5 de octubre de 2003 (vatican.va)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_20031005_janssen_sp.html'}
VAEN = {'label': 'Holy See · Arnold Janssen, canonization biography, October 5, 2003 (vatican.va)', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_20031005_janssen_en.html'}
CE = {'label': 'Catholic Encyclopedia · Arnold Janssen (New Advent)', 'url': 'https://www.newadvent.org/cathen/16047a.htm'}
VD = {'label': 'Benedicto XVI · Verbum Domini, 30 de septiembre de 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/apost_exhortations/documents/hf_ben-xvi_exh_20100930_verbum-domini.html'}
VDEN = {'label': 'Benedict XVI · Verbum Domini, September 30, 2010 (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/apost_exhortations/documents/hf_ben-xvi_exh_20100930_verbum-domini.html'}

AM = ('San Arnoldo Janssen, / eras un sacerdote sencillo, / maestro de escuela, / y soñaste con llevar el Evangelio / a los pueblos que aún no conocían a Cristo. // '
      'Muchos te dijeron que no era el momento. / Tú confiaste en Dios / y abriste una casa de misioneros / en un pueblo pequeño junto a un río. // '
      'De allí salieron sacerdotes, hermanos y hermanas / hacia China, / hacia África, / hacia América. // '
      'Enséñanos a escuchar la Palabra de Dios / cada día, / y a dejar que el Espíritu Santo / nos mueva a compartirla. // '
      'Bendice a los misioneros que hoy están lejos de su casa, / a los que aprenden una lengua nueva / para hablar de Jesús, / y a las familias que los despiden con fe. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'San Arnoldo amaba al Espíritu Santo / y le confiaba todo lo que empezaba. // '
      'Esta noche entrégale lo que mañana te espera: / el trabajo, / la familia, / lo que te preocupa. // '
      'Y reza por un misionero, / por alguien que lleva a Cristo / a un lugar donde lo esperan sin saberlo. // '
      'Que la luz de la Palabra / ilumine tu descanso, / y que mañana despiertes / con ganas de anunciarla. // San Arnoldo, / ruega por nosotros / y por todos los misioneros. // Amén.')
PR_EN = ('Saint Arnold Janssen, you were a simple priest, a schoolteacher, and you dreamed of bringing the Gospel to peoples who did not yet know Christ. Many told you it was not the right time. You trusted in God and opened a house for missionaries in a small town beside a river. '
         'From there priests, brothers and sisters went out to China, to Africa, to America. Teach us to listen to the Word of God every day, and to let the Holy Spirit move us to share it. '
         'Bless the missionaries who are far from home today, those who learn a new language to speak of Jesus, and the families who send them off in faith. Amen.')

D = {'date': '2027-01-15', 'slug': 'san-arnoldo-janssen', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'San Arnoldo Janssen', 'title': 'Sacerdote, fundador de los Misioneros del Verbo Divino', 'am': AM, 'pm': PM,
  'liturgy': 'Viernes de la I semana del tiempo ordinario · se recuerda a San Arnoldo Janssen, presbítero',
  'virtue': 'La confianza audaz',
  'gesture': 'Hoy reza por un misionero, o escríbele a alguien que esté lejos sirviendo a Dios.',
  'life': ['Arnoldo Janssen nació el 5 de noviembre de 1837 en Goch, un pueblo pequeño de la Baja Renania, en Alemania. Fue ordenado sacerdote en 1861 para la diócesis de Münster y durante años enseñó ciencias naturales y matemáticas en una escuela de Bocholt, donde tenía fama de maestro estricto pero justo.',
           'Poco a poco sintió que Dios le pedía trabajar por las misiones. En 1873 fundó una revista mensual, «El pequeño mensajero del Corazón de Jesús», con noticias de las misiones. Muchos pensaban que no era el momento de empezar algo nuevo; él respondió que el Señor nos desafía a hacer algo nuevo justamente cuando tantas cosas se derrumban en la Iglesia.',
           'El 8 de septiembre de 1875 abrió una casa misionera en Steyl, en Holanda, de donde nacieron los Misioneros del Verbo Divino. En 1879 partieron los dos primeros misioneros hacia China; uno de ellos era San José Freinademetz. En 1889 fundó las Siervas del Espíritu Santo, y en 1896 una rama de clausura dedicada a la adoración perpetua.',
           'Partió hacia Dios el 15 de enero de 1909 en Steyl. San Juan Pablo II lo canonizó el 5 de octubre de 2003. Hoy sus familias religiosas están presentes en decenas de países.'],
  'facts': ['Antes de fundar, fue profesor de ciencias naturales y matemáticas, según la biografía publicada por la Santa Sede.', 'Los dos primeros misioneros salieron de Steyl hacia China en 1879, y uno era San José Freinademetz.', 'Fundó tres familias religiosas: los Misioneros del Verbo Divino, las Siervas del Espíritu Santo y las Siervas del Espíritu Santo de Adoración Perpetua.'],
  'book': {'title': 'Verbum Domini', 'author': 'Benedicto XVI, 2010', 'quote': 'Ahora, la Palabra no sólo se puede oír, no sólo tiene una voz, sino que tiene un rostro que podemos ver: Jesús de Nazaret.', 'cite': 'Verbum Domini, 12', 'note': 'La exhortación sobre la Palabra de Dios en la vida y en la misión de la Iglesia. Va bien con quien llamó a su obra «del Verbo Divino».'},
  'sources': [VA, CE, EV],
  'nameNote': '«Arnoldo» viene del germánico: arn, «águila», y wald, «el que gobierna».'},
 'en': {'name': 'Saint Arnold Janssen', 'title': 'Priest, founder of the Divine Word Missionaries', 'prayer': PR_EN,
  'liturgy': 'Friday of the First Week in Ordinary Time · Saint Arnold Janssen, priest, is remembered',
  'virtue': 'Bold trust',
  'gesture': 'Today pray for a missionary, or write to someone who is far away serving God.',
  'life': ['Arnold Janssen was born on November 5, 1837, in Goch, a small town in the Lower Rhine region of Germany. He was ordained a priest in 1861 for the diocese of Münster and for years taught natural sciences and mathematics at a school in Bocholt, where he was known as a strict but fair teacher.',
           'Little by little he felt God was asking him to work for the missions. In 1873 he founded a monthly magazine, “The Little Messenger of the Sacred Heart,” with news from the missions. Many thought it was not the time to begin something new; he answered that the Lord challenges our faith to do something new precisely when so much is collapsing in the Church.',
           'On September 8, 1875, he opened a mission house at Steyl, in Holland, from which the Divine Word Missionaries were born. In 1879 the first two missionaries left for China; one of them was Saint Joseph Freinademetz. In 1889 he founded the Holy Spirit Missionary Sisters, and in 1896 a cloistered branch devoted to perpetual adoration.',
           'He went home to God on January 15, 1909, at Steyl. Saint John Paul II canonized him on October 5, 2003. Today his religious families are present in dozens of countries.'],
  'facts': ['Before founding, he taught natural sciences and mathematics, according to the biography published by the Holy See.', 'The first two missionaries left Steyl for China in 1879, and one was Saint Joseph Freinademetz.', 'He founded three religious families: the Divine Word Missionaries, the Holy Spirit Missionary Sisters and the Holy Spirit Adoration Sisters.'],
  'book': {'title': 'Verbum Domini', 'author': 'Benedict XVI, 2010', 'quote': 'Now the word is not simply audible; not only does it have a voice, now the word has a face.', 'cite': 'Verbum Domini, 12', 'note': 'The exhortation on the Word of God in the life and mission of the Church. A good match for the man who named his work after the Divine Word.'},
  'sources': [VAEN, CE],
  'nameNote': '“Arnold” comes from Germanic: arn, “eagle,” and wald, “ruler.”'},
 'short': {
  'it': ('Sant’Arnoldo Janssen', 'Sacerdote, fondatore dei Missionari del Verbo Divino', 'Oggi prega per un missionario.', 'Sant’Arnoldo, insegnaci ad ascoltare la Parola e a portarla a tutti. Amen.', 'Maestro di scuola, fondò a Steyl i Missionari del Verbo Divino e mandò i primi in Cina.', 'La fiducia audace'),
  'pt': ('Santo Arnaldo Janssen', 'Sacerdote, fundador dos Missionários do Verbo Divino', 'Hoje reza por um missionário.', 'Santo Arnaldo, ensina-nos a escutar a Palavra e a levá-la a todos. Amém.', 'Professor, fundou em Steyl os Missionários do Verbo Divino e enviou os primeiros à China.', 'A confiança audaz'),
  'fr': ('Saint Arnold Janssen', 'Prêtre, fondateur des Missionnaires du Verbe Divin', 'Aujourd’hui, prie pour un missionnaire.', 'Saint Arnold, apprends-nous à écouter la Parole et à la porter à tous. Amen.', 'Professeur, il fonda à Steyl les Missionnaires du Verbe Divin et envoya les premiers en Chine.', 'La confiance audacieuse'),
  'de': ('Heiliger Arnold Janssen', 'Priester, Gründer der Steyler Missionare', 'Bete heute für einen Missionar.', 'Heiliger Arnold, lehre uns, das Wort zu hören und es allen zu bringen. Amen.', 'Der Lehrer gründete in Steyl die Steyler Missionare und sandte die ersten nach China.', 'Kühnes Vertrauen'),
  'la': ('Sanctus Arnoldus Janssen', 'Presbyter, fundator Societatis Verbi Divini', 'Hodie pro missionario ora.', 'Sancte Arnolde, doce nos Verbum audire et omnibus afferre. Amen.', 'Domum missionariam Steylae condidit.', 'Fiducia audax')},
 'bookShort': ('Verbum Domini', 'Benedictus XVI'),
 'names': {'la': 'Arnoldus', 'es': 'Arnoldo', 'it': 'Arnoldo', 'pt': 'Arnaldo', 'fr': 'Arnold', 'en': 'Arnold', 'de': 'Arnold', 'pl': 'Arnold', 'tl': 'Arnoldo', 'sw': 'Arnoldi'},
 'feast': k('15 de enero', 'January 15', '15 gennaio', '15 de janeiro', '15 janvier', '15. Januar', 'Die XV Ianuarii'),
 'places': [
  {'lat': 51.6776, 'lon': 6.1617, 'year': '1837', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Goch', 'Nace en un pueblo pequeño de la Baja Renania.'), ('en', 'Goch', 'Born in a small Lower Rhine town.'), ('it', 'Goch', 'Nasce nella Bassa Renania.'), ('pt', 'Goch', 'Nasce na Baixa Renânia.'), ('fr', 'Goch', 'Naît en Basse-Rhénanie.'), ('de', 'Goch', 'Geboren am Niederrhein.'), ('la', 'Goch', 'Nascitur.')]}},
  {'lat': 51.3333, 'lon': 6.1667, 'year': '1875', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Steyl', 'Abre la casa misionera junto al río Mosa.'), ('en', 'Steyl', 'Opens the mission house by the river Maas.'), ('it', 'Steyl', 'Apre la casa missionaria.'), ('pt', 'Steyl', 'Abre a casa missionária.'), ('fr', 'Steyl', 'Ouvre la maison missionnaire.'), ('de', 'Steyl', 'Eröffnet das Missionshaus.'), ('la', 'Steyl', 'Domum missionariam aperit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Arnoldo Janssen', 'lead': 'Dos cantos al Espíritu Santo, a quien Arnoldo confiaba sus obras, y la gran fantasía de Bach sobre el coral alemán «Ven, Espíritu Santo».'},
                'en': {'title': 'Music for Saint Arnold Janssen', 'lead': 'Two chants to the Holy Spirit, to whom Arnold entrusted his works, and Bach’s great fantasia on the German chorale “Come, Holy Spirit.”'}},
 'hymns': [
  {'title': 'Veni Creator Spiritus', 'lang': 'la', 'sub': k('Himno gregoriano al Espíritu Santo', 'Gregorian hymn to the Holy Spirit', 'Inno gregoriano allo Spirito Santo', 'Hino gregoriano ao Espírito Santo', 'Hymne grégorienne à l’Esprit Saint', 'Gregorianischer Hymnus an den Heiligen Geist', 'Hymnus'),
   'note': k('El himno con que la Iglesia pide la venida del Espíritu en las ordenaciones y en los comienzos importantes.', 'The hymn with which the Church calls on the Spirit at ordinations and at important beginnings.', '', '', '', '', ''),
   'latin': ['Veni, Creator Spiritus,\nmentes tuorum visita,\nimple superna gratia,\nquae tu creasti pectora.'],
   'tr': k(['Ven, Espíritu Creador,\nvisita las almas de los tuyos,\nllena de la gracia de lo alto\nlos corazones que tú creaste.'], ['Come, Creator Spirit,\nvisit the souls of your people,\nfill with heavenly grace\nthe hearts that you have made.'], [''], [''], [''], [''], ['']),
   'listen': [listen('Sacra Musica', 'chant', 'https://www.youtube.com/watch?v=zsPo3lNAZsY')]},
  {'title': 'Veni Sancte Spiritus', 'lang': 'la', 'sub': k('Secuencia gregoriana de Pentecostés', 'Gregorian sequence for Pentecost', 'Sequenza di Pentecoste', 'Sequência de Pentecostes', 'Séquence de Pentecôte', 'Pfingstsequenz', 'Sequentia'),
   'note': k('«Ven, Espíritu Santo, y envía desde el cielo un rayo de tu luz»: la oración del que empieza una obra sin saber cómo terminará.', '“Come, Holy Spirit, send forth from heaven a ray of your light”: the prayer of one who begins a work without knowing how it will end.', '', '', '', '', ''),
   'listen': [listen('Introibo', 'chant', 'https://www.youtube.com/watch?v=5V1q8-Cc3Eo')]},
  {'title': 'Komm, Heiliger Geist, Herre Gott · Bach', 'lang': 'de', 'sub': k('Fantasía para órgano, BWV 651', 'Organ fantasia, BWV 651', 'Fantasia per organo, BWV 651', 'Fantasia para órgão, BWV 651', 'Fantaisie pour orgue, BWV 651', 'Orgelfantasie, BWV 651', 'Phantasia organi'),
   'note': k('El coral alemán «Ven, Espíritu Santo, Señor Dios», en la tierra de Arnoldo, tocado por William Porter.', 'The German chorale “Come, Holy Spirit, Lord God,” from Arnold’s homeland, played by William Porter.', '', '', '', '', ''),
   'listen': [listen('William Porter · Smarano Organ Academy', 'organ', 'https://www.youtube.com/watch?v=vohG88Mj2f4')]}],
 'playlistLabel': k('San Arnoldo: escucha las tres piezas seguidas', 'Saint Arnold: play all three pieces', 'Sant’Arnoldo: ascolta tutti i brani', 'Santo Arnaldo: ouve todas as peças', 'Saint Arnold : écoute les trois pièces', 'Heiliger Arnold: alle Stücke anhören', 'S. Arnoldus: omnia audi'),
 'bookDeep': {'links': [VD | {'lang': 'es'}, VDEN | {'lang': 'en'}],
  'es': {'title': 'Verbum Domini', 'paras': [
   'En octubre de 2008 se reunió en Roma el Sínodo de los Obispos para hablar de la Palabra de Dios. Dos años después, el 30 de septiembre de 2010, Benedicto XVI publicó esta exhortación, que recoge lo que se trabajó allí.',
   'Empieza recordando que la Palabra del Señor permanece para siempre, y que esa Palabra eterna entró en el tiempo: el Verbo se hizo carne. Por eso dice que ahora la Palabra no solo tiene una voz, sino un rostro que podemos ver, el de Jesús de Nazaret.',
   'Tiene tres partes. La primera, «Verbum Dei», habla del Dios que habla y de cómo responde el hombre. La segunda, «Verbum in Ecclesia», trata de la Palabra en la liturgia y en la vida de la Iglesia, incluida la lectura orante de la Biblia.',
   'La tercera, «Verbum Mundo», une la Palabra con la misión: de la Palabra de Dios nace la misión de la Iglesia, y todos los bautizados son responsables de anunciarla. Es justamente lo que Arnoldo Janssen quiso vivir con sus misioneros.',
   'María aparece como la Virgen que escucha y que vive en sintonía con la Palabra. La exhortación dice que la Palabra de Dios era su propia casa.',
   'Siguen sirviendo dos ideas: leer la Biblia cada día como quien escucha a alguien que nos habla, y que esa escucha termine en anuncio.',
   'Para un cuarto de hora, lee los primeros números y los dedicados a la misión, gratis en la página del Vaticano.']},
  'en': {'title': 'Verbum Domini', 'paras': [
   'In October 2008 the Synod of Bishops met in Rome to discuss the Word of God. Two years later, on September 30, 2010, Benedict XVI published this exhortation, which gathers what was worked on there.',
   'It begins by recalling that the word of the Lord abides for ever, and that this eternal Word entered time: the Word became flesh. So it says that now the word is not only audible; it has a face we can see, that of Jesus of Nazareth.',
   'It has three parts. The first, “Verbum Dei,” speaks of the God who speaks and of how man responds. The second, “Verbum in Ecclesia,” is about the Word in the liturgy and the life of the Church, including the prayerful reading of Scripture.',
   'The third, “Verbum Mundo,” joins the Word to mission: the Church’s mission is born of the Word of God, and all the baptized are responsible for proclaiming it. That is just what Arnold Janssen wanted to live with his missionaries.',
   'Mary appears as the Virgin who listens and lives in harmony with the Word. The exhortation says the Word of God was her own home.',
   'Two ideas still help: read the Bible every day like someone listening to a person who speaks to us, and let that listening end in proclamation.',
   'For a quarter of an hour, read the first numbers and those on mission, free on the Vatican website.']}}}

if __name__ == '__main__':
    build(D)
