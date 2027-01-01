import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 6 de junio de 2027: X domingo del tiempo ordinario', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-06'}
VN = {'label': 'Vatican News · Santos del 6 de junio: San Norberto, obispo', 'url': 'https://www.vaticannews.va/es/santos/06/06.html'}
CC = {'label': 'Catecismo de la Iglesia Católica, 385-421: La caída (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p1s2c1p7_sp.html'}
CCEN = {'label': 'Catechism of the Catholic Church, 385-421: The Fall (vatican.va)', 'url': 'https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_one/article_1/paragraph_7_the_fall.html'}

AM = ('Señor Jesús, / hoy llegaste a casa / y se juntó tanta gente / que no podías ni comer. / Tus parientes vinieron a llevarte, / porque decían que no estabas en tus cabales. / Y los escribas decían que echabas los demonios / con el poder del jefe de los demonios. / Tú les respondiste: / ¿cómo puede Satanás echar a Satanás? / Cuando llegaron tu madre y tus hermanos, / miraste a los que estaban sentados a tu alrededor / y dijiste: / el que hace la voluntad de Dios, / ese es mi hermano, / y mi hermana, / y mi madre. // '
      'Señor, / quiero ser de tu familia, / como tu madre, / que escuchó tu palabra y la cumplió. / Enséñame hoy a hacer la voluntad del Padre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / del Señor viene la misericordia, / la redención copiosa. // '
      'Hoy es el décimo domingo del tiempo ordinario. / La primera lectura nos recuerda que, después del pecado, / Dios no abandonó al hombre, / y prometió la victoria sobre el mal. / Recordamos también a San Norberto, / un sacerdote alemán que fundó una orden de canónigos / y fue arzobispo de Magdeburgo. // '
      'Esta noche, / antes de dormir, / pide perdón a Dios por lo de hoy. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you came home and so many people gathered that you could not even eat. Your relatives came to seize you, for they said you were out of your mind. And the scribes said that you drove out demons by the prince of demons. You answered them: how can Satan drive out Satan? When your mother and your brothers arrived, you looked at those seated around you and said: whoever does the will of God is my brother and sister and mother. '
         'Lord, I want to be part of your family, like your mother, who heard your word and kept it. Teach me today to do the will of the Father. Amen.')

D = {'date': '2027-06-06', 'slug': 'x-domingo-del-tiempo-ordinario', 'kind': 'feast', 'era': 'biblica',
 'es': {'name': 'X domingo del tiempo ordinario', 'title': 'Mi madre y mis hermanos', 'am': AM, 'pm': PM,
  'liturgy': 'X domingo del tiempo ordinario · Gén 3,9-15; Sal 129; 2 Cor 4,13–5,1; Mc 3,20-35',
  'virtue': 'Obediencia a Dios',
  'gesture': 'Hoy haz algo que sepas que agrada a Dios.',
  'life': ['Después de las grandes fiestas de Pascua, Pentecostés, la Trinidad y el Corpus, la Iglesia vuelve a los domingos del tiempo ordinario. Este es el décimo, del año B, en el que se lee el Evangelio de San Marcos.',
           'La primera lectura cuenta cómo, después del pecado, Dios llama a Adán: «¿dónde estás?». Y anuncia que el linaje de la mujer aplastará la cabeza de la serpiente. La Iglesia ve en estas palabras el primer anuncio del Salvador y de su madre.',
           'En el Evangelio, algunos creen que Jesús ha perdido el juicio, y otros que actúa con el poder del demonio. Jesús responde que un reino dividido no puede mantenerse, y dice que su familia son los que hacen la voluntad de Dios. María es la primera de ellos.',
           'Este año el 6 de junio recuerda también a San Norberto, nacido en Xanten, Alemania, hacia 1080. Después de una conversión profunda, fundó en Prémontré, Francia, la orden de los canónigos premostratenses, y fue arzobispo de Magdeburgo, donde partió a la casa del Padre en 1134.'],
  'facts': ['Se lee el Evangelio de San Marcos, año B.', 'La primera lectura contiene el primer anuncio del Salvador.', 'San Norberto fundó los canónigos premostratenses.'],
  'book': {'title': 'Catecismo de la Iglesia Católica: La caída', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Tras la caída, el hombre no fue abandonado por Dios.', 'cite': 'Catecismo de la Iglesia Católica, 410', 'note': 'Las páginas del Catecismo sobre el pecado original y la promesa del Salvador, que explican la primera lectura de hoy.'},
  'sources': [EV, VN, CC],
  'nameNote': 'Misericordia viene del latín «miser», el que sufre, y «cor», corazón: un corazón que se inclina ante el que sufre.'},
 'en': {'name': 'Tenth Sunday in Ordinary Time', 'title': 'My mother and my brothers', 'prayer': PR_EN,
  'liturgy': 'Tenth Sunday in Ordinary Time · Gn 3:9-15; Ps 130; 2 Cor 4:13–5:1; Mk 3:20-35',
  'virtue': 'Obedience to God',
  'gesture': 'Today do something you know pleases God.',
  'life': ['After the great feasts of Easter, Pentecost, the Trinity and Corpus Christi, the Church returns to the Sundays in Ordinary Time. This is the tenth, in Year B, when the Gospel of Saint Mark is read.',
           'The first reading tells how, after sin, God calls Adam: “where are you?” And he announces that the offspring of the woman will strike the serpent’s head. The Church sees in these words the first announcement of the Savior and his mother.',
           'In the Gospel, some think Jesus is out of his mind, and others that he acts by the power of the devil. Jesus answers that a divided kingdom cannot stand, and says that his family are those who do the will of God. Mary is the first of them.',
           'This year June 6 also remembers Saint Norbert, born in Xanten, Germany, around 1080. After a deep conversion, he founded at Prémontré, France, the order of the Premonstratensian canons, and was archbishop of Magdeburg, where he went home to the Father in 1134.'],
  'facts': ['The Gospel of Saint Mark is read, Year B.', 'The first reading contains the first announcement of the Savior.', 'Saint Norbert founded the Premonstratensian canons.'],
  'book': {'title': 'Catechism of the Catholic Church: The Fall', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'The Catechism’s pages on original sin and the promise of the Savior, which explain today’s first reading.'},
  'sources': [CCEN],
  'nameNote': 'Mercy, “misericordia” in Latin, from “miser,” one who suffers, and “cor,” heart: a heart that bends toward the one who suffers.'},
 'short': {
  'it': ('X domenica del tempo ordinario', 'Mia madre e i miei fratelli', 'Oggi fa’ una cosa che sai piacere a Dio.', 'Signore, insegnami a fare la volontà del Padre. Amen.', 'Il primo annuncio del Salvatore.', 'Obbedienza'),
  'pt': ('X domingo do tempo comum', 'Minha mãe e meus irmãos', 'Hoje faz uma coisa que sabes agradar a Deus.', 'Senhor, ensina-me a fazer a vontade do Pai. Amém.', 'O primeiro anúncio do Salvador.', 'Obediência'),
  'fr': ('Xe dimanche du temps ordinaire', 'Ma mère et mes frères', 'Aujourd’hui, fais une chose qui plaît à Dieu.', 'Seigneur, apprends-moi à faire la volonté du Père. Amen.', 'La première annonce du Sauveur.', 'Obéissance'),
  'de': ('10. Sonntag im Jahreskreis', 'Meine Mutter und meine Brüder', 'Tu heute etwas, von dem du weißt, dass es Gott gefällt.', 'Herr, lehre mich, den Willen des Vaters zu tun. Amen.', 'Die erste Ankündigung des Erlösers.', 'Gehorsam'),
  'la': ('Dominica X per annum', 'Mater mea et fratres mei', 'Hodie fac quod Deo placet.', 'Domine, doce me facere voluntatem Patris. Amen.', 'Protoevangelium.', 'Oboedientia')},
 'bookShort': ('Catechismus: De lapsu', 'Catechismus Catholicae Ecclesiae'),
 'namesTitle': {'es': 'Cómo se dice «misericordia»', 'la': 'Quomodo dicatur «misericordia»', 'en': 'How to say “mercy”', 'it': 'Come si dice «misericordia»', 'pt': 'Como se diz «misericórdia»', 'fr': 'Comment dire « miséricorde »', 'de': 'Wie man „Barmherzigkeit“ sagt', 'pl': 'Jak się mówi „miłosierdzie”', 'tl': 'Paano sabihin ang «awa»', 'sw': 'Jinsi ya kusema «huruma»'},
 'names': {'la': 'Misericordia', 'es': 'Misericordia', 'it': 'Misericordia', 'pt': 'Misericórdia', 'fr': 'Miséricorde', 'en': 'Mercy', 'de': 'Barmherzigkeit', 'pl': 'Miłosierdzie', 'tl': 'Awa', 'sw': 'Huruma'},
 'feast': k('6 de junio de 2027', 'June 6, 2027', '6 giugno 2027', '6 de junho de 2027', '6 juin 2027', '6. Juni 2027', 'VIII Idus Iunias'),
 'places': [
  {'lat': 32.5568, 'lon': 35.8469, 'year': '28', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Galilea, en casa', 'El que hace la voluntad de Dios es mi madre y mis hermanos.'), ('en', 'Galilee, at home', 'Whoever does God’s will is my mother and brothers.'), ('it', 'Galilea, in casa', 'Chi fa la volontà di Dio.'), ('pt', 'Galileia, em casa', 'Quem faz a vontade de Deus.'), ('fr', 'Galilée, à la maison', 'Qui fait la volonté de Dieu.'), ('de', 'Galiläa, im Haus', 'Wer den Willen Gottes tut.'), ('la', 'Galilaea, domi', 'Qui fecerit voluntatem Dei.')]}},
  {'lat': 49.5397, 'lon': 3.4525, 'year': '1120', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Prémontré, Francia', 'San Norberto funda los premostratenses.'), ('en', 'Prémontré, France', 'Saint Norbert founds the Premonstratensians.'), ('it', 'Prémontré, Francia', 'San Norberto.'), ('pt', 'Prémontré, França', 'São Norberto.'), ('fr', 'Prémontré, France', 'Saint Norbert.'), ('de', 'Prémontré, Frankreich', 'Hl. Norbert.'), ('la', 'Praemonstratum', 'S. Norbertus.')]}}],
 'hymnsIntro': {'es': {'title': 'La música del X domingo', 'lead': '«De profundis», el salmo de hoy, «desde lo hondo a ti grito, Señor», en la versión de Arvo Pärt; «Misericordias Domini» de Mozart, «cantaré eternamente las misericordias del Señor», y la «Salve Regina», para la madre que hizo la voluntad de Dios.'},
                'en': {'title': 'Music for the Tenth Sunday', 'lead': '“De profundis,” today’s psalm, “out of the depths I cry to you, O Lord,” in Arvo Pärt’s setting; Mozart’s “Misericordias Domini,” “I will sing for ever the mercies of the Lord”; and the “Salve Regina,” for the mother who did the will of God.'}},
 'hymns': [
  {'title': 'De profundis · Pärt', 'lang': 'la', 'sub': k('Salmo 129', 'Psalm 130', 'Salmo 129', 'Salmo 129', 'Psaume 129', 'Psalm 130', 'Psalmus CXXIX'),
   'note': k('«Desde lo hondo a ti grito, Señor»: el salmo de la misericordia, cantado hoy en la misa.', '“Out of the depths I cry to you, O Lord”: the psalm of mercy, sung at today’s Mass.', '', '', '', '', ''),
   'listen': [listen('The Hilliard Ensemble', 'polyphony', 'https://www.youtube.com/watch?v=3OWbJ17NuyE')]},
  {'title': 'Misericordias Domini · Mozart', 'lang': 'la', 'sub': k('Ofertorio', 'Offertory', 'Offertorio', 'Ofertório', 'Offertoire', 'Offertorium', 'Offertorium'),
   'note': k('«Cantaré eternamente las misericordias del Señor».', '“I will sing for ever the mercies of the Lord.”', '', '', '', '', ''),
   'listen': [listen('Anthony Mondon', 'choir', 'https://www.youtube.com/watch?v=u5dGgwydwG4')]},
  {'title': 'Salve Regina', 'lang': 'la', 'sub': k('Antífona mariana', 'Marian antiphon', 'Antifona mariana', 'Antífona mariana', 'Antienne mariale', 'Marianische Antiphon', 'Antiphona'),
   'note': k('«Dios te salve, Reina y Madre de misericordia»: la nueva Eva, madre de los que hacen la voluntad de Dios.', '“Hail, holy Queen, Mother of mercy”: the new Eve, mother of those who do the will of God.', '', '', '', '', ''),
   'listen': [listen('Monjes de Santo Domingo de Silos', 'chant', 'https://www.youtube.com/watch?v=hwYDY3kifng')]}],
 'playlistLabel': k('X domingo: escucha las tres piezas seguidas', 'Tenth Sunday: play all three pieces', 'X domenica: ascolta tutti i brani', 'X domingo: ouve todas as peças', 'Xe dimanche : écoute les trois pièces', '10. Sonntag: alle Stücke anhören', 'Dominica X: omnia audi'),
 'bookDeep': {'links': [CC | {'lang': 'es'}, CCEN | {'lang': 'en'}],
  'es': {'title': 'Catecismo de la Iglesia Católica: La caída', 'paras': [
   'Los números 385 a 421 del Catecismo explican la caída del hombre, es decir, el pecado de los orígenes y sus consecuencias, y sobre todo la promesa de salvación que Dios hizo enseguida.',
   'Empiezan diciendo que Dios es infinitamente bueno y que todas sus obras son buenas. El mal no viene de Dios, y solo se entiende a la luz de Cristo, que lo vence.',
   'Después hablan de la caída de los ángeles y del pecado de Adán y Eva, que desconfiaron de Dios y quisieron ser como él sin él.',
   'Explican el pecado original: la herida que todos heredamos, que debilita nuestra naturaleza pero no la destruye, y que el bautismo borra, aunque deja la inclinación al mal contra la que luchamos.',
   'El número 410 dice que, tras la caída, el hombre no fue abandonado por Dios. Dios lo llama y le anuncia la victoria sobre el mal: es lo que se lee hoy en el Génesis.',
   'El número 411 explica que la tradición cristiana ve en ese pasaje el anuncio de Cristo, el nuevo Adán, y de María, la nueva Eva, que fue la primera en beneficiarse de esa victoria.',
   'El texto está gratis en la página del Vaticano y se lee en media hora.']},
  'en': {'title': 'Catechism of the Catholic Church: The Fall', 'paras': [
   'Paragraphs 385 to 421 of the Catechism explain the fall of man, that is, the sin at the beginning and its consequences, and above all the promise of salvation that God made right away.',
   'They begin by saying that God is infinitely good and all his works are good. Evil does not come from God, and it can only be understood in the light of Christ, who overcomes it.',
   'Then they speak of the fall of the angels and of the sin of Adam and Eve, who distrusted God and wanted to be like him without him.',
   'They explain original sin: the wound we all inherit, which weakens our nature but does not destroy it, and which baptism takes away, though it leaves the inclination to evil against which we struggle.',
   'Paragraph 410 says that after his fall, man was not abandoned by God. God calls him and announces the victory over evil: this is what is read today in Genesis.',
   'Paragraph 411 explains that Christian tradition sees in that passage the announcement of Christ, the new Adam, and of Mary, the new Eve, who was the first to benefit from that victory.',
   'The text is free on the Vatican website and takes half an hour to read.']}}}

if __name__ == '__main__':
    build(D)
