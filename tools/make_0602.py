import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 2 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-02'}
VN = {'label': 'Vatican News · Santos del 2 de junio: Santos Marcelino y Pedro, mártires', 'url': 'https://www.vaticannews.va/es/santos/06/02.html'}
FR = {'label': 'Papa Francisco · Audiencia general del 7 de marzo de 2018: la Plegaria eucarística (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/audiences/2018/documents/papa-francesco_20180307_udienza-generale.html'}
FREN = {'label': 'Pope Francis · General Audience, March 7, 2018: the Eucharistic Prayer (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/audiences/2018/documents/papa-francesco_20180307_udienza-generale.html'}

AM = ('Señor Jesús, / hoy los saduceos, que no creen en la resurrección, / te quisieron poner a prueba / con la historia de una mujer que tuvo siete maridos. / Y tú les dijiste: / estáis equivocados, / porque no entendéis las Escrituras / ni el poder de Dios. / Cuando resuciten, serán como ángeles del cielo. / Dios es un Dios de vivos, / y para él todos están vivos. // '
      'Y la Palabra nos cuenta que Tobit y Sara / rezaron en su tristeza, / y Dios escuchó la oración de los dos. // '
      'Señor, / escucha hoy mi oración, / y la de todos los que están tristes. / Dame la fe de los mártires / que esperaban con alegría la vida eterna / y no tuvieron miedo. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / a ti, Señor, levanto mi alma. // '
      'Hoy recordamos a los santos Marcelino y Pedro, / un sacerdote y un exorcista de Roma, / que dieron la vida por Cristo hace más de mil setecientos años. / Sus nombres se dicen todavía en la misa, / en la primera plegaria eucarística. // '
      'Esta noche, / antes de dormir, / reza por los cristianos que sufren por su fe. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today the Sadducees, who say there is no resurrection, tried to test you with the story of a woman who had seven husbands. And you said to them: you are misled, because you do not know the Scriptures or the power of God. When they rise, they will be like the angels in heaven. He is the God of the living. And the Word tells us that Tobit and Sarah prayed in their sorrow, and God heard the prayer of both. '
         'Lord, hear my prayer today, and that of all who are sad. Give me the faith of the martyrs who hoped joyfully for eternal life and were not afraid. Amen.')

D = {'date': '2027-06-02', 'slug': 'santos-marcelino-y-pedro', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'Santos Marcelino y Pedro, mártires', 'title': 'Sus nombres se dicen en la misa', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la IX semana del tiempo ordinario · Tob 3,1-11a.16-17a; Sal 24; Mc 12,18-27',
  'virtue': 'Fortaleza',
  'gesture': 'Hoy, en la misa o en tu oración, reza por los cristianos perseguidos.',
  'life': ['Marcelino era sacerdote y Pedro exorcista en la Iglesia de Roma, a finales del siglo III y comienzos del IV. Vivieron en los años de la gran persecución del emperador Diocleciano, la más dura contra los cristianos.',
           'Según la tradición, fueron detenidos por su fe y, en la cárcel, siguieron animando a los demás presos y convirtieron a algunos de sus guardianes. No abandonaron a Cristo a pesar de los tormentos, y dieron la vida por él hacia el año 304.',
           'El papa San Dámaso, que gobernó la Iglesia pocos años después, cuenta en una inscripción que escribió para su sepulcro que oyó la historia de niño de labios de uno de sus propios verdugos, que después se había hecho cristiano.',
           'Fueron sepultados en una catacumba de la vía Labicana, y el emperador Constantino hizo construir allí una basílica en su honor. Sus nombres se recitan todavía en la primera plegaria eucarística, el antiguo Canon Romano de la misa.'],
  'facts': ['Marcelino era sacerdote y Pedro exorcista.', 'Fueron mártires en la persecución de Diocleciano.', 'Sus nombres están en la primera plegaria eucarística.'],
  'book': {'title': 'La Plegaria eucarística', 'author': 'Papa Francisco, 2018', 'quote': 'Nada ni nadie es olvidado en la Oración eucarística, sino que cada cosa es reconducida a Dios.', 'cite': 'Audiencia general del 7 de marzo de 2018', 'note': 'El papa Francisco explica la gran oración de la misa, en la que la Iglesia recuerda a los santos, entre ellos Marcelino y Pedro.'},
  'sources': [EV, VN, FR],
  'nameNote': 'Marcelino es diminutivo de Marcelo, del latín «Marcellus», derivado de Marte; Pedro viene del griego «Pétros»: piedra.'},
 'en': {'name': 'Saints Marcellinus and Peter, Martyrs', 'title': 'Their names are said at Mass', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Ninth Week in Ordinary Time · Tb 3:1-11a, 16-17a; Ps 25; Mk 12:18-27',
  'virtue': 'Fortitude',
  'gesture': 'Today, at Mass or in your prayer, pray for persecuted Christians.',
  'life': ['Marcellinus was a priest and Peter an exorcist in the Church of Rome, at the end of the third century and the beginning of the fourth. They lived in the years of the great persecution of the emperor Diocletian, the harshest against Christians.',
           'According to tradition, they were arrested for their faith and, in prison, kept encouraging the other prisoners and converted some of their guards. They did not abandon Christ despite torments, and gave their lives for him around 304.',
           'Pope Saint Damasus, who led the Church a few years later, tells in an inscription he wrote for their tomb that he heard the story as a child from one of their own executioners, who had later become a Christian.',
           'They were buried in a catacomb on the Via Labicana, and the emperor Constantine had a basilica built there in their honor. Their names are still recited in the First Eucharistic Prayer, the ancient Roman Canon of the Mass.'],
  'facts': ['Marcellinus was a priest and Peter an exorcist.', 'They were martyrs in the persecution of Diocletian.', 'Their names are in the First Eucharistic Prayer.'],
  'book': {'title': 'The Eucharistic Prayer', 'author': 'Pope Francis, 2018', 'quote': '', 'cite': '', 'note': 'Pope Francis explains the great prayer of the Mass, in which the Church remembers the saints, among them Marcellinus and Peter.'},
  'sources': [FREN],
  'nameNote': 'Marcellinus is a diminutive of Marcellus, from Mars; Peter comes from the Greek “Petros”: rock.'},
 'short': {
  'it': ('Santi Marcellino e Pietro, martiri', 'I loro nomi si dicono nella messa', 'Oggi prega per i cristiani perseguitati.', 'Signore, ascolta la mia preghiera. Amen.', 'Sono nel Canone Romano.', 'Fortezza'),
  'pt': ('Santos Marcelino e Pedro, mártires', 'Os seus nomes dizem-se na missa', 'Hoje reza pelos cristãos perseguidos.', 'Senhor, escuta a minha oração. Amém.', 'Estão no Cânon Romano.', 'Fortaleza'),
  'fr': ('Saints Marcellin et Pierre, martyrs', 'Leurs noms sont dits à la messe', 'Aujourd’hui, prie pour les chrétiens persécutés.', 'Seigneur, écoute ma prière. Amen.', 'Ils sont dans le Canon romain.', 'Force'),
  'de': ('Heilige Marcellinus und Petrus, Märtyrer', 'Ihre Namen werden in der Messe genannt', 'Bete heute für verfolgte Christen.', 'Herr, erhöre mein Gebet. Amen.', 'Sie stehen im Römischen Kanon.', 'Tapferkeit'),
  'la': ('Sancti Marcellinus et Petrus, martyres', 'Nomina in Canone Romano', 'Hodie pro christianis persecutionem patientibus ora.', 'Domine, exaudi orationem meam. Amen.', 'In Canone Romano.', 'Fortitudo')},
 'bookShort': ('De Prece eucharistica', 'Franciscus'),
 'names': {'la': 'Marcellinus', 'es': 'Marcelino', 'it': 'Marcellino', 'pt': 'Marcelino', 'fr': 'Marcellin', 'en': 'Marcellinus', 'de': 'Marcellinus', 'pl': 'Marcelin', 'tl': 'Marcelino', 'sw': 'Marselino'},
 'feast': k('2 de junio', 'June 2', '2 giugno', '2 de junho', '2 juin', '2. Juni', 'IV Nonas Iunias'),
 'places': [
  {'lat': 41.8801, 'lon': 12.5449, 'year': '304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma, catacumba de los santos Marcelino y Pedro, vía Labicana', 'Donde fueron sepultados.'), ('en', 'Rome, catacomb of Saints Marcellinus and Peter, Via Labicana', 'Where they were buried.'), ('it', 'Roma, catacombe dei Santi Marcellino e Pietro', 'Sepoltura.'), ('pt', 'Roma, catacumba de Marcelino e Pedro', 'Sepultura.'), ('fr', 'Rome, catacombe de Marcellin et Pierre', 'Sépulture.'), ('de', 'Rom, Katakombe der Heiligen Marcellinus und Petrus', 'Grabstätte.'), ('la', 'Roma, via Labicana', 'Sepulcrum.')]}},
  {'lat': 41.8986, 'lon': 12.4768, 'year': '304', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Roma', 'Donde fueron sacerdote y exorcista.'), ('en', 'Rome', 'Where they served as priest and exorcist.'), ('it', 'Roma', 'Sacerdote ed esorcista.'), ('pt', 'Roma', 'Sacerdote e exorcista.'), ('fr', 'Rome', 'Prêtre et exorciste.'), ('de', 'Rom', 'Priester und Exorzist.'), ('la', 'Roma', 'Presbyter et exorcista.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de los santos Marcelino y Pedro', 'lead': '«Sanctorum meritis», el himno antiguo de los mártires; «Deus tuorum militum», «oh Dios, premio de tus soldados», y «Justorum animae», de Byrd, «las almas de los justos están en las manos de Dios».'},
                'en': {'title': 'Music for Saints Marcellinus and Peter', 'lead': '“Sanctorum meritis,” the ancient hymn of the martyrs; “Deus tuorum militum,” “O God, reward of your soldiers”; and Byrd’s “Justorum animae,” “the souls of the just are in the hand of God.”'}},
 'hymns': [
  {'title': 'Sanctorum meritis', 'lang': 'la', 'sub': k('Himno de los mártires', 'Hymn of the martyrs', 'Inno dei martiri', 'Hino dos mártires', 'Hymne des martyrs', 'Märtyrerhymnus', 'Hymnus'),
   'note': k('«Cantemos los méritos de los santos»: el himno con que la Iglesia celebra a sus mártires.', '“Let us sing the merits of the saints”: the hymn with which the Church celebrates her martyrs.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=q27h0GZ_Xu0')]},
  {'title': 'Deus tuorum militum', 'lang': 'la', 'sub': k('Himno de un mártir', 'Hymn for a martyr', 'Inno per un martire', 'Hino de um mártir', 'Hymne d’un martyr', 'Hymnus für einen Märtyrer', 'Hymnus'),
   'note': k('«Oh Dios, premio y corona de tus soldados»: para los que no abandonaron a Cristo en la prueba.', '“O God, the reward and crown of your soldiers”: for those who did not abandon Christ in trial.', '', '', '', '', ''),
   'listen': [listen('Quodlibet', 'chant', 'https://www.youtube.com/watch?v=YaKOJmpIGaw')]},
  {'title': 'Justorum animae · Byrd', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Las almas de los justos están en las manos de Dios»: la esperanza de los mártires.', '“The souls of the just are in the hand of God”: the hope of the martyrs.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'polyphony', 'https://www.youtube.com/watch?v=y7P1Zs_27es')]}],
 'playlistLabel': k('Marcelino y Pedro: escucha las tres piezas seguidas', 'Marcellinus and Peter: play all three pieces', 'Marcellino e Pietro: ascolta tutti i brani', 'Marcelino e Pedro: ouve todas as peças', 'Marcellin et Pierre : écoute les trois pièces', 'Marcellinus und Petrus: alle Stücke anhören', 'Marcellinus et Petrus: omnia audi'),
 'bookDeep': {'links': [FR | {'lang': 'es'}, FREN | {'lang': 'en'}],
  'es': {'title': 'La Plegaria eucarística', 'paras': [
   'El 7 de marzo de 2018, dentro de sus catequesis sobre la misa, el papa Francisco explicó la Plegaria eucarística, el momento central de la celebración, que conduce a la comunión.',
   'Dice que en ella revive la acción de gracias de Jesús en la Última Cena, y que el sacerdote la pronuncia en voz alta en nombre de todos, dirigiéndose al Padre por Cristo en el Espíritu Santo.',
   'Explica el prefacio, que da gracias por los dones de Dios y sobre todo por el envío de su Hijo, y que termina con el canto del Santo, unidos a los ángeles y a los santos.',
   'Después habla de la invocación del Espíritu Santo, que consagra el pan y el vino para que sean el Cuerpo y la Sangre de Cristo.',
   'Subraya la comunión de la Iglesia en esta oración: se nombra al papa y al obispo, se reza por todos, vivos y difuntos, con la Virgen María y los santos. Nada ni nadie queda olvidado.',
   'Termina con tres actitudes que nos enseña: dar gracias siempre, hacer de la vida un don de amor y construir comunión con todos.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'The Eucharistic Prayer', 'paras': [
   'On March 7, 2018, in his catecheses on the Mass, Pope Francis explained the Eucharistic Prayer, the central moment of the celebration, which leads to communion.',
   'He says that in it Jesus’ thanksgiving at the Last Supper comes alive again, and that the priest says it aloud in the name of all, addressing the Father through Christ in the Holy Spirit.',
   'He explains the preface, which gives thanks for God’s gifts and above all for the sending of his Son, and ends with the singing of the Holy, united with the angels and saints.',
   'Then he speaks of the invocation of the Holy Spirit, who consecrates the bread and wine so that they become the Body and Blood of Christ.',
   'He stresses the communion of the Church in this prayer: the pope and the bishop are named, prayers are offered for all, living and departed, with the Virgin Mary and the saints. Nothing and no one is forgotten.',
   'He ends with three attitudes it teaches us: always give thanks, make life a gift of love, and build communion with all.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
