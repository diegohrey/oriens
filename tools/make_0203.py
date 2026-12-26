import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 3 de febrero de 2027: San Blas', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-02-03'}
CE = {'label': 'Catholic Encyclopedia · St. Blaise (New Advent)', 'url': 'https://www.newadvent.org/cathen/02592a.htm'}
SD = {'label': 'Juan Pablo II · Salvifici doloris, carta apostólica sobre el sentido cristiano del sufrimiento, 11 de febrero de 1984 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'}
SDEN = {'label': 'John Paul II · Salvifici doloris, on the Christian meaning of suffering, February 11, 1984 (vatican.va, in Spanish)', 'url': SD['url']}

AM = ('San Blas, / fuiste obispo de Sebaste, / en tierras de la antigua Armenia, / y diste la vida por Cristo / en tiempos de persecución. // '
      'Cuentan las historias antiguas / que una madre te trajo a su hijo, / que se ahogaba con una espina de pescado, / y tú rezaste por él. // '
      'Por eso hoy, / en muchas iglesias, / el sacerdote pone dos velas cruzadas junto a la garganta de los fieles / y pide a Dios que, por tu intercesión, / los libre de los males de la garganta / y de todo mal. // '
      'Señor, / cuida a los enfermos, / a los médicos / y a los que acompañan a los que sufren. // '
      'Y guarda nuestra boca, / para que diga palabras buenas. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'En el Evangelio de hoy, / en Nazaret no creyeron en Jesús, / y él se admiraba de su falta de fe. // '
      'Esta noche pídele una fe sencilla, / que se deje sorprender por él / en las cosas de todos los días. // '
      'Reza por alguien que está enfermo, / con su nombre, / y ponlo en las manos de Dios. // '
      'San Blas, / ruega por nosotros / y por los que sufren. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint Blaise, you were bishop of Sebaste, in the lands of ancient Armenia, and you gave your life for Christ in a time of persecution. The old stories tell that a mother brought you her son, who was choking on a fishbone, and you prayed for him. '
         'That is why today, in many churches, the priest holds two crossed candles at the throats of the faithful and asks God, through your intercession, to free them from ailments of the throat and from every evil. '
         'Lord, care for the sick, for doctors and for those who stay beside the suffering. And guard our mouths, so that they speak good words. Amen.')

D = {'date': '2027-02-03', 'slug': 'san-blas', 'kind': 'saint', 'era': 'antigua',
 'es': {'name': 'San Blas', 'title': 'Obispo y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Miércoles de la IV semana del tiempo ordinario · memoria libre de San Blas, obispo y mártir · Heb 12,4-7.11-15; Sal 103; Mc 6,1-6 · bendición de las gargantas',
  'virtue': 'El cuidado de los que sufren',
  'gesture': 'Hoy llama o visita a alguien que está enfermo.',
  'life': ['Los martirologios coinciden en que Blas fue obispo de Sebaste, en la antigua Armenia, hoy Sivas, en Turquía. La mayoría de los relatos sitúan su martirio hacia el año 316, en tiempos del emperador Licinio.',
           'Lo demás que se cuenta de él viene de unas actas tardías que los historiadores consideran legendarias: que antes había sido médico, que vivió escondido en una cueva rodeado de animales salvajes y que, al ser llevado preso, curó a un niño que se ahogaba con una espina de pescado.',
           'De ese relato nació su devoción como protector contra los males de la garganta. En la Edad Media se hizo uno de los santos más queridos de Europa, y todavía hoy, el 3 de febrero, muchas parroquias dan la bendición de las gargantas con dos velas cruzadas.',
           'La fórmula pide a Dios que, por la intercesión de San Blas, obispo y mártir, nos libre de los males de la garganta y de cualquier otro mal. No es un amuleto: es una oración de la Iglesia que pone la salud en las manos de Dios. Las Iglesias orientales celebran a San Blas el 11 de febrero.'],
  'facts': ['Los martirologios coinciden en que fue obispo de Sebaste, en la antigua Armenia.', 'La mayoría de los relatos sitúan su martirio hacia el año 316, bajo Licinio.', 'Las Iglesias orientales lo celebran el 11 de febrero.'],
  'book': {'title': 'Salvifici doloris', 'author': 'Juan Pablo II, 1984', 'quote': 'El sufrimiento está presente en el mundo para provocar amor.', 'cite': 'Salvifici doloris, capítulo VII', 'note': 'La carta de Juan Pablo II sobre el sentido cristiano del sufrimiento, que termina con el buen samaritano.'},
  'sources': [EV, CE, SD],
  'nameNote': '«Blas» viene del latín Blasius. Se suele relacionar con blaesus, «el que balbucea», aunque su origen es incierto.'},
 'en': {'name': 'Saint Blaise', 'title': 'Bishop and martyr', 'prayer': PR_EN,
  'liturgy': 'Wednesday of the Fourth Week in Ordinary Time · optional memorial of Saint Blaise, bishop and martyr · Heb 12:4-7, 11-15; Ps 103; Mk 6:1-6 · blessing of throats',
  'virtue': 'Care for those who suffer',
  'gesture': 'Today call or visit someone who is sick.',
  'life': ['The martyrologies agree that Blaise was bishop of Sebaste, in ancient Armenia, today’s Sivas in Turkey. Most accounts place his martyrdom around the year 316, under the emperor Licinius.',
           'Everything else told of him comes from later acts that historians consider legendary: that he had been a physician, that he lived hidden in a cave surrounded by wild animals, and that, when he was taken prisoner, he healed a boy choking on a fishbone.',
           'From that story came his devotion as protector against ailments of the throat. In the Middle Ages he became one of Europe’s best-loved saints, and still today, on February 3, many parishes give the blessing of throats with two crossed candles.',
           'The formula asks God, through the intercession of Saint Blaise, bishop and martyr, to free us from ailments of the throat and from every other evil. It is not a charm: it is a prayer of the Church that places our health in God’s hands. The Eastern Churches celebrate Saint Blaise on February 11.'],
  'facts': ['The martyrologies agree that he was bishop of Sebaste, in ancient Armenia.', 'Most accounts place his martyrdom around the year 316, under Licinius.', 'The Eastern Churches celebrate him on February 11.'],
  'book': {'title': 'Salvifici doloris', 'author': 'John Paul II, 1984', 'quote': 'Suffering is present in the world in order to release love.', 'cite': 'Salvifici doloris, chapter VII', 'note': 'John Paul II’s letter on the Christian meaning of suffering, which ends with the Good Samaritan.'},
  'sources': [CE, SDEN],
  'nameNote': '“Blaise” comes from the Latin Blasius. It is often linked to blaesus, “one who stammers,” though its origin is uncertain.'},
 'short': {
  'it': ('San Biagio', 'Vescovo e martire', 'Oggi telefona o visita un malato.', 'San Biagio, prega per i malati. Amen.', 'Vescovo di Sebaste in Armenia, martire verso il 316.', 'La cura di chi soffre'),
  'pt': ('São Brás', 'Bispo e mártir', 'Hoje telefona ou visita um doente.', 'São Brás, roga pelos doentes. Amém.', 'Bispo de Sebaste, na Arménia, mártir por volta de 316.', 'O cuidado de quem sofre'),
  'fr': ('Saint Blaise', 'Évêque et martyr', 'Aujourd’hui, appelle ou visite un malade.', 'Saint Blaise, prie pour les malades. Amen.', 'Évêque de Sébaste en Arménie, martyr vers 316.', 'Le soin de ceux qui souffrent'),
  'de': ('Heiliger Blasius', 'Bischof und Märtyrer', 'Ruf heute einen Kranken an oder besuche ihn.', 'Heiliger Blasius, bitte für die Kranken. Amen.', 'Bischof von Sebaste in Armenien, Märtyrer um 316.', 'Sorge für die Leidenden'),
  'la': ('Sanctus Blasius', 'Episcopus et martyr', 'Hodie aegrotum visita.', 'Sancte Blasi, ora pro aegrotis. Amen.', 'Episcopus Sebastenus, martyr circa annum CCCXVI.', 'Cura dolentium')},
 'bookShort': ('Salvifici doloris', 'Ioannes Paulus II'),
 'names': {'la': 'Blasius', 'es': 'Blas', 'it': 'Biagio', 'pt': 'Brás', 'fr': 'Blaise', 'en': 'Blaise', 'de': 'Blasius', 'pl': 'Błażej', 'tl': 'Blas', 'sw': 'Blasius'},
 'feast': k('3 de febrero', 'February 3', '3 febbraio', '3 de fevereiro', '3 février', '3. Februar', 'Die III Februarii'),
 'places': [
  {'lat': 39.7477, 'lon': 37.0179, 'year': '316', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Sebaste (Sivas)', 'Obispo y mártir.'), ('en', 'Sebaste (Sivas)', 'Bishop and martyr.'), ('it', 'Sebaste (Sivas)', 'Vescovo e martire.'), ('pt', 'Sebaste (Sivas)', 'Bispo e mártir.'), ('fr', 'Sébaste (Sivas)', 'Évêque et martyr.'), ('de', 'Sebaste (Sivas)', 'Bischof und Märtyrer.'), ('la', 'Sebastia', 'Episcopus et martyr.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Blas', 'lead': 'El salmo 103 del día, «Bendice, alma mía, al Señor», en la versión de Ippolitov-Ivanov; el himno de los mártires, «Oh Dios, corona de tus soldados»; y el canto a los obispos de Bruckner, «He aquí el gran sacerdote».'},
                'en': {'title': 'Music for Saint Blaise', 'lead': 'The day’s Psalm 103, “Bless the Lord, O my soul,” set by Ippolitov-Ivanov; the hymn of martyrs, “O God, the crown of your soldiers”; and Bruckner’s hymn for bishops, “Behold the great priest.”'}},
 'hymns': [
  {'title': 'Bless the Lord, O my soul · Ippolitov-Ivanov', 'lang': 'en', 'sub': k('Salmo 103', 'Psalm 103', 'Salmo 103', 'Salmo 103', 'Psaume 103', 'Psalm 103', 'Psalmus CII'),
   'note': k('El salmo responsorial de hoy, «Bendice, alma mía, al Señor, que cura todas tus enfermedades», en la música del compositor ruso Mijaíl Ippolitov-Ivanov, cantada por el coro de la Basílica del Santuario Nacional de Washington.', 'Today’s responsorial psalm, “Bless the Lord, O my soul, who heals all your ills,” in the music of the Russian composer Mikhail Ippolitov-Ivanov, sung by the Choir of the Basilica of the National Shrine in Washington.', '', '', '', '', ''),
   'listen': [listen('Coro de la Basílica del Santuario Nacional', 'choir', 'https://www.youtube.com/watch?v=94lqclKKaCc')]},
  {'title': 'Deus tuorum militum', 'lang': 'la', 'sub': k('Himno gregoriano de un mártir', 'Gregorian hymn for a martyr', 'Inno per un martire', 'Hino de um mártir', 'Hymne d’un martyr', 'Hymnus für einen Märtyrer', 'Hymnus'),
   'note': k('«Oh Dios, suerte, corona y premio de tus soldados»: el himno que la Iglesia canta en la fiesta de un mártir.', '“O God, the portion, crown and reward of your soldiers”: the hymn the Church sings on the feast of a martyr.', '', '', '', '', ''),
   'listen': [listen('Quodlibet', 'chant', 'https://www.youtube.com/watch?v=YaKOJmpIGaw')]},
  {'title': 'Ecce sacerdos magnus · Bruckner', 'lang': 'la', 'sub': k('Antífona para la llegada del obispo', 'Antiphon for the bishop’s arrival', 'Antifona per il vescovo', 'Antífona para o bispo', 'Antienne pour l’évêque', 'Antiphon zum Empfang des Bischofs', 'Antiphona'),
   'note': k('«He aquí el gran sacerdote, que en sus días agradó a Dios»: para el obispo de Sebaste, en la versión de Anton Bruckner.', '“Behold the great priest, who in his days pleased God”: for the bishop of Sebaste, in Anton Bruckner’s setting.', '', '', '', '', ''),
   'listen': [listen('John Eliot Gardiner', 'choir', 'https://www.youtube.com/watch?v=3cnO7FdWicc')]}],
 'playlistLabel': k('San Blas: escucha las tres piezas seguidas', 'Saint Blaise: play all three pieces', 'San Biagio: ascolta tutti i brani', 'São Brás: ouve todas as peças', 'Saint Blaise : écoute les trois pièces', 'Heiliger Blasius: alle Stücke anhören', 'Sanctus Blasius: omnia audi'),
 'bookDeep': {'links': [SD | {'lang': 'es'}, CE | {'lang': 'en'}],
  'es': {'title': 'Salvifici doloris', 'paras': [
   'El 11 de febrero de 1984, día de la Virgen de Lourdes, Juan Pablo II publicó una carta apostólica sobre el sentido cristiano del sufrimiento humano. Se llama Salvifici doloris, «del dolor que salva».',
   'Empieza mirando el mundo del sufrimiento: el dolor del cuerpo y el del alma, el de cada persona y el de pueblos enteros. No lo esconde ni lo reduce: lo trata con respeto.',
   'Después busca una respuesta en la Biblia. Con el libro de Job muestra que el sufrimiento no siempre es castigo por el pecado. La respuesta definitiva está en la cruz de Cristo, donde el sufrimiento queda vencido por el amor.',
   'Explica también que quien sufre unido a Cristo participa de su obra de salvación, y presenta a María, al pie de la cruz, como la que mejor lo vivió.',
   'El último capítulo es el del buen samaritano. No basta con no pasar de largo: hay que detenerse, conmoverse y ayudar. Ahí está su frase más conocida: el sufrimiento está presente en el mundo para provocar amor, para hacer nacer obras de amor al prójimo.',
   'Es una lectura que viene bien hoy, cuando tantas parroquias rezan por los enfermos en la fiesta de San Blas. Ayuda a acompañar a quien sufre sin palabras vacías.',
   'La carta está gratis en la página del Vaticano. Se lee en una hora, y el capítulo del buen samaritano solo, en un cuarto de hora.']},
  'en': {'title': 'Salvifici doloris', 'paras': [
   'On February 11, 1984, the feast of Our Lady of Lourdes, John Paul II published an apostolic letter on the Christian meaning of human suffering. It is called Salvifici doloris, “of saving suffering.”',
   'It begins by looking at the world of suffering: pain of body and of soul, of each person and of whole peoples. It neither hides it nor makes light of it: it treats it with respect.',
   'Then it seeks an answer in the Bible. With the book of Job it shows that suffering is not always punishment for sin. The definitive answer is the cross of Christ, where suffering is overcome by love.',
   'It also explains that whoever suffers united to Christ shares in his work of salvation, and presents Mary, at the foot of the cross, as the one who lived this best.',
   'The last chapter is about the Good Samaritan. It is not enough not to pass by: we must stop, be moved and help. Here is its best-known sentence: suffering is present in the world in order to release love, to give birth to works of love toward our neighbor.',
   'It is good reading today, when so many parishes pray for the sick on the feast of Saint Blaise. It helps us stay beside those who suffer without empty words.',
   'The letter is free on the Vatican website, in Spanish and other languages.']}}}

if __name__ == '__main__':
    build(D)
