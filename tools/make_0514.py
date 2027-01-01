import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 14 de mayo de 2027: San Matías, apóstol', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-14'}
BX = {'label': 'Benedicto XVI · Audiencia general del 18 de octubre de 2006: Judas Iscariote y Matías (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/es/audiences/2006/documents/hf_ben-xvi_aud_20061018.html'}
BXEN = {'label': 'Benedict XVI · General Audience, October 18, 2006: Judas Iscariot and Matthias (vatican.va)', 'url': 'https://www.vatican.va/content/benedict-xvi/en/audiences/2006/documents/hf_ben-xvi_aud_20061018.html'}

AM = ('Señor Jesús, / tú nos dices hoy: / como el Padre me ha amado, / así os he amado yo; / permaneced en mi amor. / Este es mi mandamiento: / que os améis unos a otros como yo os he amado. // '
      'No sois vosotros los que me habéis elegido, / soy yo quien os he elegido / y os he destinado para que vayáis y deis fruto, / y vuestro fruto permanezca. // '
      'Hoy los apóstoles rezaron diciendo: / Señor, tú que conoces el corazón de todos, / muéstranos a cuál de estos dos has elegido. / Echaron suertes, / le tocó a Matías, / y fue agregado a los once apóstoles. // '
      'Señor, / gracias porque también a mí me elegiste. / Que hoy dé fruto, / y que ese fruto permanezca. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / el Señor lo sentó con los príncipes de su pueblo. // '
      'Hoy celebramos a San Matías, / el discípulo que acompañó a Jesús / desde el bautismo de Juan hasta la Ascensión / y fue elegido para completar el grupo de los Doce, / como testigo de la resurrección. // '
      'Esta noche, / antes de dormir, / agradece a Dios los amigos fieles / que te ha dado. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, you tell us today: as the Father loves me, so I also love you. Remain in my love. This is my commandment: love one another as I love you. It was not you who chose me, but I who chose you and appointed you to go and bear fruit that will remain. '
         'Today the apostles prayed, saying: you, Lord, who know the hearts of all, show which one of these two you have chosen. Then they gave lots, and the lot fell upon Matthias, and he was counted with the eleven apostles. Lord, thank you because you chose me too. May I bear fruit today, and may that fruit remain. Amen.')

D = {'date': '2027-05-14', 'slug': 'san-matias-apostol', 'kind': 'saint', 'era': 'biblica',
 'es': {'name': 'San Matías, apóstol', 'title': 'El apóstol elegido después de la Ascensión', 'am': AM, 'pm': PM,
  'liturgy': 'San Matías, apóstol · Hch 1,15-17.20-26; Sal 112; Jn 15,9-17',
  'virtue': 'Fidelidad',
  'gesture': 'Hoy agradece a un amigo que ha estado contigo en los momentos difíciles.',
  'life': ['Después de la Ascensión, los apóstoles se reunieron en Jerusalén con María y los demás discípulos, unas ciento veinte personas. Pedro les propuso elegir a alguien para ocupar el lugar que Judas había dejado entre los Doce.',
           'Debía ser uno de los que habían acompañado a Jesús todo el tiempo, desde el bautismo de Juan hasta la Ascensión, para ser con ellos testigo de la resurrección. Propusieron a dos: José, llamado Barsabás, y Matías.',
           'Rezaron pidiendo al Señor que mostrara a quién había elegido, echaron suertes, y la suerte cayó sobre Matías. Así quedó completo otra vez el grupo de los Doce, antes de Pentecostés.',
           'Los Hechos no cuentan nada más de él. Según la tradición, predicó el Evangelio y dio la vida por Cristo. Sus reliquias se veneran en Roma y en Tréveris, en Alemania.'],
  'facts': ['Matías acompañó a Jesús desde el bautismo de Juan hasta la Ascensión.', 'Fue elegido por suertes, después de la oración de los apóstoles.', 'Completó el grupo de los Doce antes de Pentecostés.'],
  'book': {'title': 'Judas Iscariote y Matías', 'author': 'Benedicto XVI, 2006', 'quote': 'No sabemos nada más de él, salvo que fue testigo de la vida pública de Jesús (cf. Hch 1, 21-22), siéndole fiel hasta el final.', 'cite': 'Audiencia general del 18 de octubre de 2006', 'note': 'La catequesis de Benedicto XVI sobre el apóstol que traicionó y el que fue elegido para ocupar su lugar.'},
  'sources': [EV, BX],
  'nameNote': 'Matías viene del hebreo «Mattityahu»: don de Dios.'},
 'en': {'name': 'Saint Matthias, Apostle', 'title': 'The apostle chosen after the Ascension', 'prayer': PR_EN,
  'liturgy': 'Saint Matthias, Apostle · Acts 1:15-17, 20-26; Ps 113; Jn 15:9-17',
  'virtue': 'Faithfulness',
  'gesture': 'Today thank a friend who has stood by you in hard times.',
  'life': ['After the Ascension, the apostles gathered in Jerusalem with Mary and the other disciples, about a hundred and twenty people. Peter proposed choosing someone to take the place Judas had left among the Twelve.',
           'It had to be one of those who had accompanied Jesus the whole time, from John’s baptism until the Ascension, to be with them a witness to the resurrection. They proposed two: Joseph, called Barsabbas, and Matthias.',
           'They prayed asking the Lord to show whom he had chosen, cast lots, and the lot fell upon Matthias. So the group of the Twelve was complete again before Pentecost.',
           'Acts tells nothing more about him. According to tradition, he preached the Gospel and gave his life for Christ. His relics are venerated in Rome and in Trier, Germany.'],
  'facts': ['Matthias accompanied Jesus from John’s baptism until the Ascension.', 'He was chosen by lot, after the apostles’ prayer.', 'He completed the Twelve before Pentecost.'],
  'book': {'title': 'Judas Iscariot and Matthias', 'author': 'Benedict XVI, 2006', 'quote': '', 'cite': '', 'note': 'Benedict XVI’s catechesis on the apostle who betrayed and the one chosen to take his place.'},
  'sources': [BXEN],
  'nameNote': 'Matthias comes from the Hebrew “Mattityahu”: gift of God.'},
 'short': {
  'it': ('San Mattia, apostolo', 'L’apostolo scelto dopo l’Ascensione', 'Oggi ringrazia un amico che ti è stato vicino.', 'Signore, grazie perché hai scelto anche me. Amen.', 'Associato agli undici apostoli.', 'Fedeltà'),
  'pt': ('São Matias, apóstolo', 'O apóstolo escolhido depois da Ascensão', 'Hoje agradece a um amigo que esteve contigo.', 'Senhor, obrigado por me escolheres. Amém.', 'Agregado aos onze apóstolos.', 'Fidelidade'),
  'fr': ('Saint Matthias, apôtre', 'L’apôtre choisi après l’Ascension', 'Aujourd’hui, remercie un ami resté près de toi.', 'Seigneur, merci de m’avoir choisi. Amen.', 'Adjoint aux onze apôtres.', 'Fidélité'),
  'de': ('Heiliger Matthias, Apostel', 'Der nach der Himmelfahrt erwählte Apostel', 'Danke heute einem Freund, der zu dir gestanden hat.', 'Herr, danke, dass du auch mich erwählt hast. Amen.', 'Den elf Aposteln zugezählt.', 'Treue'),
  'la': ('Sanctus Matthias, apostolus', 'Apostolus post Ascensionem electus', 'Hodie amico fideli gratias age.', 'Domine, gratias quod me elegisti. Amen.', 'Cum undecim apostolis adnumeratus.', 'Fidelitas')},
 'bookShort': ('Iudas et Matthias', 'Benedictus XVI'),
 'names': {'la': 'Matthias', 'es': 'Matías', 'it': 'Mattia', 'pt': 'Matias', 'fr': 'Matthias', 'en': 'Matthias', 'de': 'Matthias', 'pl': 'Maciej', 'tl': 'Matias', 'sw': 'Mathiya'},
 'feast': k('14 de mayo', 'May 14', '14 maggio', '14 de maio', '14 mai', '14. Mai', 'Pridie Idus Maias'),
 'places': [
  {'lat': 31.7717, 'lon': 35.2290, 'year': '30', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Jerusalén, el Cenáculo', 'Donde fue elegido.'), ('en', 'Jerusalem, the Upper Room', 'Where he was chosen.'), ('it', 'Gerusalemme, Cenacolo', 'Vi fu scelto.'), ('pt', 'Jerusalém, Cenáculo', 'Ali foi escolhido.'), ('fr', 'Jérusalem, Cénacle', 'Il y fut choisi.'), ('de', 'Jerusalem, Abendmahlssaal', 'Hier erwählt.'), ('la', 'Hierusalem, Cenaculum', 'Hic electus.')]}},
  {'lat': 49.7390, 'lon': 6.6470, 'year': '1127', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Tréveris, abadía de San Matías', 'Donde se veneran sus reliquias.'), ('en', 'Trier, Abbey of Saint Matthias', 'Where his relics are venerated.'), ('it', 'Treviri, abbazia di San Mattia', 'Vi si venerano le reliquie.'), ('pt', 'Tréveris, abadia de São Matias', 'Relíquias veneradas.'), ('fr', 'Trèves, abbaye Saint-Matthias', 'Reliques vénérées.'), ('de', 'Trier, Abtei St. Matthias', 'Hier seine Reliquien.'), ('la', 'Augusta Treverorum', 'Reliquiae.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Matías', 'lead': '«Alleluia, Non vos me elegistis», el aleluya gregoriano de los apóstoles con el Evangelio de hoy: «no me elegisteis vosotros a mí»; «Ecce quam bonum», «qué bueno es que los hermanos vivan unidos», por los Doce otra vez completos, y «Cantate Domino», de Hassler.'},
                'en': {'title': 'Music for Saint Matthias', 'lead': '“Alleluia, Non vos me elegistis,” the Gregorian alleluia of the apostles with today’s Gospel: “you did not choose me”; “Ecce quam bonum,” “how good it is when brothers live in unity,” for the Twelve complete again; and Hassler’s “Cantate Domino.”'}},
 'hymns': [
  {'title': 'Alleluia, Non vos me elegistis', 'lang': 'la', 'sub': k('Aleluya de los apóstoles', 'Alleluia of the apostles', 'Alleluia degli apostoli', 'Aleluia dos apóstolos', 'Alléluia des apôtres', 'Halleluja der Apostel', 'Alleluia'),
   'note': k('«No me elegisteis vosotros a mí, sino que yo os elegí»: el Evangelio de hoy.', '“You did not choose me, but I chose you”: today’s Gospel.', '', '', '', '', ''),
   'listen': [listen('Studio Giovanni Vianini, Milán', 'chant', 'https://www.youtube.com/watch?v=B_3QEkEr7L4')]},
  {'title': 'Ecce quam bonum', 'lang': 'la', 'sub': k('Salmo 133', 'Psalm 133', 'Salmo 133', 'Salmo 133', 'Psaume 133', 'Psalm 133', 'Psalmus'),
   'note': k('«Qué bueno y qué dulce es que los hermanos vivan unidos»: los Doce vuelven a estar completos.', '“How good and pleasant it is when brothers live in unity”: the Twelve are complete again.', '', '', '', '', ''),
   'listen': [listen('Mulier cantat in ecclesia', 'chant', 'https://www.youtube.com/watch?v=jdp3LnXEoy0')]},
  {'title': 'Cantate Domino · Hassler', 'lang': 'la', 'sub': k('Motete', 'Motet', 'Mottetto', 'Moteto', 'Motet', 'Motette', 'Motettum'),
   'note': k('«Cantad al Señor un cántico nuevo»: alegría por el apóstol que el Señor eligió.', '“Sing to the Lord a new song”: joy for the apostle the Lord chose.', '', '', '', '', ''),
   'listen': [listen('Les Voix Dominicaines', 'polyphony', 'https://www.youtube.com/watch?v=La18GUTn1PI')]}],
 'playlistLabel': k('San Matías: escucha las tres piezas seguidas', 'Saint Matthias: play all three pieces', 'San Mattia: ascolta tutti i brani', 'São Matias: ouve todas as peças', 'Saint Matthias : écoute les trois pièces', 'Hl. Matthias: alle Stücke anhören', 'S. Matthias: omnia audi'),
 'bookDeep': {'links': [BX | {'lang': 'es'}, BXEN | {'lang': 'en'}],
  'es': {'title': 'Judas Iscariote y Matías', 'paras': [
   'El 18 de octubre de 2006, en su serie sobre los doce apóstoles, Benedicto XVI habló de dos figuras opuestas: Judas, que traicionó a Jesús, y Matías, que fue elegido para ocupar su lugar.',
   'Sobre Judas, el Papa advierte que no nos corresponde medir su gesto ni juzgar su destino final; y recuerda que Jesús respeta nuestra libertad y siempre espera nuestro arrepentimiento.',
   'Antes de Pentecostés, explica, la comunidad de Jerusalén propuso a dos discípulos, rezó y echó suertes. Así fue elegido Matías y agregado a los once.',
   'No sabemos nada más de él, salvo que fue testigo de la vida pública de Jesús y le fue fiel hasta el final.',
   'A la grandeza de su fidelidad, dice el Papa, se añadió la llamada divina a ocupar el lugar de Judas, como para compensar aquella traición.',
   'La enseñanza es clara: aunque en la Iglesia haya cristianos infieles, cada uno está llamado a contrarrestar ese daño con un testimonio fiel de Jesucristo.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Judas Iscariot and Matthias', 'paras': [
   'On October 18, 2006, in his series on the twelve apostles, Benedict XVI spoke of two opposite figures: Judas, who betrayed Jesus, and Matthias, who was chosen to take his place.',
   'Of Judas the Pope warns that it is not for us to measure his act or judge his final destiny; and he recalls that Jesus respects our freedom and always awaits our repentance.',
   'Before Pentecost, he explains, the community of Jerusalem proposed two disciples, prayed and cast lots. So Matthias was chosen and added to the Eleven.',
   'We know nothing more of him, except that he was a witness of Jesus’ public life and was faithful to him to the end.',
   'To the greatness of his faithfulness, the Pope says, was added the divine call to take Judas’s place, as if to make up for that betrayal.',
   'The lesson is clear: even if there are unfaithful Christians in the Church, each of us is called to counter that harm by a faithful witness to Jesus Christ.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
