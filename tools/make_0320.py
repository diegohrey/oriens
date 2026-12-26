import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 20 de marzo de 2027: sábado de la V semana de Cuaresma', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-03-20'}
VN = {'label': 'Vatican News · Santos del 20 de marzo: San Juan Nepomuceno', 'url': 'https://www.vaticannews.va/es/santos/03/20.html'}
CE = {'label': 'Catholic Encyclopedia · St. John Nepomucene (New Advent, en inglés)', 'url': 'https://www.newadvent.org/cathen/08467a.htm'}
CEEN = {'label': 'Catholic Encyclopedia · St. John Nepomucene (New Advent)', 'url': CE['url']}
CAT = {'label': 'Catecismo de la Iglesia Católica · El sacramento de la penitencia y de la reconciliación (vatican.va)', 'url': 'https://www.vatican.va/archive/catechism_sp/p2s2c2a4_sp.html'}
CATEN = {'label': 'Catechism of the Catholic Church · The minister of the sacrament of Penance (vatican.va)', 'url': 'https://www.vatican.va/archive/ENG0015/__P4E.HTM'}

AM = ('San Juan Nepomuceno, / sacerdote de Praga, / estudiaste leyes en la universidad / y serviste al arzobispo como su vicario, / predicando con humildad / al pueblo de Bohemia. // '
      'Cuando el rey Wenceslao quiso imponer su voluntad sobre la Iglesia, / tú no cediste. / Te encarcelaron, / te hicieron sufrir, / y por orden del rey / te arrojaron al río desde el puente de Praga. / Cuenta la tradición / que guardaste hasta el final / el secreto de la confesión. // '
      'Hoy el Evangelio nos dice / que Jesús iba a dar su vida, / no solo por su nación, / sino para reunir a los hijos de Dios dispersos. // '
      'Señor, / danos sacerdotes fieles / y un corazón humilde / que sepa guardar los secretos de los demás. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El cántico de hoy dice: / el que dispersó a Israel lo reunirá, / y lo guardará como un pastor a su rebaño. // '
      'Esta noche, / antes de dormir, / pide perdón a Dios por lo que hoy te pesa, / y si hace tiempo no te confiesas, / piensa cuándo podrías hacerlo / en esta Semana Santa. // '
      'San Juan Nepomuceno, / ruega por los sacerdotes / y por todos los que cruzan los puentes. // Que descanses en el Señor. // Amén.')
PR_EN = ('Saint John Nepomucene, priest of Prague, you studied law at the university and served the archbishop as his vicar, preaching humbly to the people of Bohemia. When King Wenceslaus wanted to impose his will on the Church, you did not yield. They imprisoned you, made you suffer, and by the king’s order, one March night, threw you into the river from the bridge of Prague. Tradition tells that you kept the secret of confession to the end. '
         'Today the Gospel tells us that Jesus was to give his life, not only for his nation, but to gather the scattered children of God. Lord, give us faithful priests and a humble heart that knows how to keep the secrets of others. Amen.')

D = {'date': '2027-03-20', 'slug': 'san-juan-nepomuceno', 'kind': 'saint', 'era': 'media',
 'es': {'name': 'San Juan Nepomuceno', 'title': 'Sacerdote y mártir', 'am': AM, 'pm': PM,
  'liturgy': 'Sábado de la V semana de Cuaresma · Ez 37,21-28; Cántico Jr 31,10-13; Jn 11,45-56 · El Martirologio recuerda a San Juan Nepomuceno, sacerdote y mártir',
  'virtue': 'La fidelidad que no se vende',
  'gesture': 'Hoy guarda en silencio algo que te confiaron.',
  'life': ['Juan nació hacia 1340 en Nepomuk, un pueblo de Bohemia, en la actual República Checa. Estudió teología y derecho en la Universidad de Praga, y en 1387 se doctoró en derecho canónico.',
           'Fue notario y secretario del arzobispo Juan de Jenstein, sirvió en varias parroquias de Praga y llegó a ser vicario general de la arquidiócesis. Era un predicador humilde y un hombre de leyes.',
           'En 1393 el rey Wenceslao IV quería disponer de una abadía para un favorito suyo. Juan, como vicario, confirmó la elección del nuevo abad que habían hecho los monjes, y el rey lo mandó encarcelar. Lo hicieron sufrir mucho, y el 20 de marzo de 1393, por orden del rey, lo arrojaron al río Moldava desde el puente de Praga.',
           'Desde el siglo XV se cuenta que el rey lo odiaba también porque no quiso revelarle la confesión de la reina; los historiadores tienen esa historia por leyenda. La Iglesia lo beatificó en 1721 y lo canonizó en 1729. Es patrono de Bohemia, y su estatua está en el puente de Carlos, en Praga, y en muchos puentes del mundo.'],
  'facts': ['Fue vicario general de la arquidiócesis de Praga.', 'Lo arrojaron al río Moldava el 20 de marzo de 1393.', 'Fue canonizado en 1729.'],
  'book': {'title': 'El sacramento de la penitencia', 'author': 'Catecismo de la Iglesia Católica, 1992', 'quote': 'Este secreto, que no admite excepción, se llama «sigilo sacramental»…', 'cite': 'Catecismo, 1467', 'note': 'Lo que la Iglesia enseña sobre la confesión, el perdón de Dios y el secreto que el sacerdote guarda siempre.'},
  'sources': [EV, VN, CE, CAT],
  'nameNote': '«Juan» viene del hebreo Yohanán, «Dios es misericordioso». «Nepomuceno» quiere decir «de Nepomuk», su pueblo.'},
 'en': {'name': 'Saint John Nepomucene', 'title': 'Priest and martyr', 'prayer': PR_EN,
  'liturgy': 'Saturday of the Fifth Week of Lent · Ez 37:21-28; Canticle Jer 31:10-13; Jn 11:45-56 · The Martyrology remembers Saint John Nepomucene, priest and martyr',
  'virtue': 'Faithfulness that cannot be bought',
  'gesture': 'Today keep silent about something someone entrusted to you.',
  'life': ['John was born around 1340 in Nepomuk, a town in Bohemia, in today’s Czech Republic. He studied theology and law at the University of Prague, and in 1387 became a doctor of canon law.',
           'He was notary and secretary to Archbishop John of Jenstein, served in several Prague parishes and became vicar general of the archdiocese. He was a humble preacher and a man of the law.',
           'In 1393 King Wenceslaus IV wanted an abbey for a favourite of his. John, as vicar, confirmed the election of the new abbot the monks had made, and the king had him imprisoned. He was made to suffer greatly, and on March 20, 1393, by the king’s order, he was thrown into the Vltava river from the bridge of Prague.',
           'From the fifteenth century it was told that the king also hated him for refusing to reveal the queen’s confession; historians regard that story as legend. The Church beatified him in 1721 and canonized him in 1729. He is patron of Bohemia, and his statue stands on Charles Bridge in Prague and on many bridges around the world.'],
  'facts': ['He was vicar general of the archdiocese of Prague.', 'He was thrown into the Vltava on March 20, 1393.', 'He was canonized in 1729.'],
  'book': {'title': 'The Sacrament of Penance', 'author': 'Catechism of the Catholic Church, 1992', 'quote': '', 'cite': '', 'note': 'What the Church teaches about confession, God’s forgiveness and the secret the priest always keeps.'},
  'sources': [CEEN, CATEN],
  'nameNote': '“John” comes from the Hebrew Yohanan, “God is merciful.” “Nepomucene” means “from Nepomuk,” his town.'},
 'short': {
  'it': ('San Giovanni Nepomuceno', 'Sacerdote e martire', 'Oggi custodisci in silenzio qualcosa che ti hanno confidato.', 'San Giovanni Nepomuceno, prega per noi. Amen.', 'Vicario generale di Praga, fedele fino alla fine.', 'La fedeltà che non si vende'),
  'pt': ('São João Nepomuceno', 'Sacerdote e mártir', 'Hoje guarda em silêncio algo que te confiaram.', 'São João Nepomuceno, rogai por nós. Amém.', 'Vigário-geral de Praga, fiel até o fim.', 'A fidelidade que não se vende'),
  'fr': ('Saint Jean Népomucène', 'Prêtre et martyr', 'Aujourd’hui, garde en silence ce qu’on t’a confié.', 'Saint Jean Népomucène, prie pour nous. Amen.', 'Vicaire général de Prague, fidèle jusqu’au bout.', 'La fidélité qui ne se vend pas'),
  'de': ('Heiliger Johannes Nepomuk', 'Priester und Märtyrer', 'Bewahre heute schweigend, was dir anvertraut wurde.', 'Heiliger Johannes Nepomuk, bitte für uns. Amen.', 'Generalvikar von Prag, treu bis zuletzt.', 'Treue, die sich nicht kaufen lässt'),
  'la': ('Sanctus Ioannes Nepomucenus', 'Sacerdos et martyr', 'Hodie tace quod tibi creditum est.', 'Sancte Ioannes, ora pro nobis. Amen.', 'Vicarius generalis Pragensis.', 'Fidelitas')},
 'bookShort': ('De sacramento paenitentiae', 'Catechismus Catholicae Ecclesiae'),
 'names': {'la': 'Ioannes Nepomucenus', 'es': 'Juan Nepomuceno', 'it': 'Giovanni Nepomuceno', 'pt': 'João Nepomuceno', 'fr': 'Jean Népomucène', 'en': 'John Nepomucene', 'de': 'Johannes Nepomuk', 'pl': 'Jan Nepomucen', 'tl': 'Juan Nepomuceno', 'sw': 'Yohane Nepomuceno'},
 'feast': k('20 de marzo, en el Martirologio; su fiesta tradicional es el 16 de mayo', 'March 20, in the Martyrology; his traditional feast is May 16', '20 marzo; festa tradizionale 16 maggio', '20 de março; festa tradicional 16 de maio', '20 mars ; fête traditionnelle le 16 mai', '20. März; traditionelles Fest am 16. Mai', 'XIII Kalendas Apriles'),
 'places': [
  {'lat': 49.4864, 'lon': 13.5826, 'year': '1340', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nepomuk, Bohemia', 'Su pueblo natal.'), ('en', 'Nepomuk, Bohemia', 'His home town.'), ('it', 'Nepomuk, Boemia', 'Paese natale.'), ('pt', 'Nepomuk, Boêmia', 'Terra natal.'), ('fr', 'Nepomuk, Bohême', 'Ville natale.'), ('de', 'Nepomuk, Böhmen', 'Geburtsort.'), ('la', 'Nepomucum', 'Patria.')]}},
  {'lat': 50.0865, 'lon': 14.4114, 'year': '1393', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Praga, puente de Carlos', 'Desde aquí lo arrojaron al río; hoy está su estatua.'), ('en', 'Prague, Charles Bridge', 'He was thrown into the river from here; his statue stands here today.'), ('it', 'Praga, Ponte Carlo', 'La sua statua.'), ('pt', 'Praga, Ponte Carlos', 'A sua estátua.'), ('fr', 'Prague, pont Charles', 'Sa statue.'), ('de', 'Prag, Karlsbrücke', 'Seine Statue.'), ('la', 'Praga, pons Carolinus', 'Statua eius.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San Juan Nepomuceno', 'lead': 'Música de su tierra, Bohemia: el antiguo coral de San Wenceslao, que los checos cantan desde la Edad Media, en la meditación de Josef Suk, y el salmo 23, «El Señor es mi pastor», en las Canciones bíblicas de Antonín Dvořák, como el cántico de hoy, que llama a Dios pastor de su pueblo.'},
                'en': {'title': 'Music for Saint John Nepomucene', 'lead': 'Music from his land, Bohemia: the ancient Saint Wenceslas chorale, sung by Czechs since the Middle Ages, in Josef Suk’s meditation, and Psalm 23, “The Lord is my shepherd,” from Antonín Dvořák’s Biblical Songs, like today’s canticle, which calls God the shepherd of his people.'}},
 'hymns': [
  {'title': 'Meditación sobre el coral de San Wenceslao · Josef Suk', 'lang': 'cs', 'sub': k('Coral checo medieval, op. 35a', 'Medieval Czech chorale, Op. 35a', 'Corale ceco medievale', 'Coral checo medieval', 'Choral tchèque médiéval', 'Mittelalterlicher tschechischer Choral', 'Choralis Bohemicus'),
   'note': k('El canto más antiguo de Bohemia pide al santo rey que no deje perecer a su pueblo; Suk lo convirtió en una meditación para cuerdas.', 'Bohemia’s oldest hymn asks the holy king not to let his people perish; Suk turned it into a meditation for strings.', '', '', '', '', ''),
   'listen': [listen('Rique Borges', 'orchestra', 'https://www.youtube.com/watch?v=pBZiOLDCEF8')]},
  {'title': 'Hospodin jest můj pastýř · Dvořák', 'lang': 'cs', 'sub': k('Canciones bíblicas, op. 99, n.º 4: salmo 23', 'Biblical Songs, Op. 99 No. 4: Psalm 23', 'Canti biblici, Salmo 23', 'Canções bíblicas, Salmo 23', 'Chants bibliques, psaume 23', 'Biblische Lieder, Psalm 23', 'Psalmus XXII'),
   'note': k('«El Señor es mi pastor, nada me falta», cantado en checo, la lengua de Juan Nepomuceno.', '“The Lord is my shepherd, I shall not want,” sung in Czech, John Nepomucene’s language.', '', '', '', '', ''),
   'listen': [listen('Jan Martiník', 'voice', 'https://www.youtube.com/watch?v=U0XcHOdL_7g')]},
  {'title': 'Miserere · Allegri', 'lang': 'la', 'sub': k('Salmo 51', 'Psalm 51', 'Salmo 51', 'Salmo 51', 'Psaume 51', 'Psalm 51', 'Psalmus L'),
   'note': k('«Ten piedad de mí, oh Dios»: el salmo del perdón, para preparar la confesión antes de la Semana Santa.', '“Have mercy on me, O God”: the psalm of forgiveness, to prepare for confession before Holy Week.', '', '', '', '', ''),
   'listen': [listen('The Tallis Scholars', 'polyphony', 'https://www.youtube.com/watch?v=Hm2x22I_CPE')]}],
 'playlistLabel': k('San Juan Nepomuceno: escucha las tres piezas seguidas', 'Saint John Nepomucene: play all three pieces', 'San Giovanni Nepomuceno: ascolta tutti i brani', 'São João Nepomuceno: ouve todas as peças', 'Saint Jean Népomucène : écoute les trois pièces', 'Heiliger Johannes Nepomuk: alle Stücke anhören', 'Sanctus Ioannes: omnia audi'),
 'bookDeep': {'links': [CAT | {'lang': 'es'}, CATEN | {'lang': 'en'}],
  'es': {'title': 'El sacramento de la penitencia en el Catecismo', 'paras': [
   'El Catecismo de la Iglesia Católica dedica un artículo entero al sacramento de la penitencia y de la reconciliación, que también llamamos confesión. Es una lectura ideal antes de la Semana Santa.',
   'Empieza recordando que quienes se acercan a este sacramento reciben de la misericordia de Dios el perdón de las ofensas hechas a Él, y al mismo tiempo se reconcilian con la Iglesia.',
   'Explica por qué tiene tantos nombres: sacramento de conversión, de penitencia, de confesión, de perdón y de reconciliación, porque cada uno muestra un aspecto distinto del mismo regalo de Dios.',
   'Habla de los actos del penitente: el arrepentimiento, la confesión de los pecados y la satisfacción, y del ministro, el sacerdote, que actúa en nombre de Cristo, el Buen Pastor que busca la oveja perdida.',
   'En el número 1467 enseña que, por la delicadeza y la grandeza de este ministerio, todo sacerdote que oye confesiones está obligado a guardar un secreto absoluto sobre los pecados que le han confesado. Ese secreto se llama sigilo sacramental, y no admite excepción.',
   'La tradición cuenta que San Juan Nepomuceno guardó ese secreto hasta el final. Sea cual sea la historia exacta, su figura ha quedado como la del sacerdote fiel que no traiciona lo que se le confía.',
   'El texto está gratis en la página del Vaticano. La parte sobre el sigilo se lee en un minuto, y el artículo completo en media hora.']},
  'en': {'title': 'The Sacrament of Penance in the Catechism', 'paras': [
   'The Catechism of the Catholic Church devotes a whole article to the sacrament of penance and reconciliation, which we also call confession. It is ideal reading before Holy Week.',
   'It begins by recalling that those who approach this sacrament obtain pardon from God’s mercy for the offence committed against him, and are at the same time reconciled with the Church.',
   'It explains why it has so many names: the sacrament of conversion, of penance, of confession, of forgiveness and of reconciliation, because each shows a different side of the same gift of God.',
   'It speaks of the acts of the penitent, contrition, confession of sins and satisfaction, and of the minister, the priest, who acts in the name of Christ, the Good Shepherd who seeks the lost sheep.',
   'In number 1467 it teaches that, given the delicacy and greatness of this ministry, every priest who hears confessions is bound to keep absolute secrecy regarding the sins confessed to him. That secret is called the sacramental seal, and it admits no exception.',
   'Tradition tells that Saint John Nepomucene kept that secret to the end. Whatever the exact history, he has remained the figure of the faithful priest who does not betray what is entrusted to him.',
   'The text is free on the Vatican website. The part on the seal takes a minute to read, the whole article half an hour.']}}}

if __name__ == '__main__':
    build(D)
