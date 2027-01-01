import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 13 de mayo de 2027: Nuestra Señora de Fátima', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-05-13'}
HO = {'label': 'Francisco · Homilía en Fátima, 13 de mayo de 2017, canonización de Francisco y Jacinta Marto (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/es/homilies/2017/documents/papa-francesco_20170513_omelia-pellegrinaggio-fatima.html'}
HOEN = {'label': 'Pope Francis · Homily at Fatima, May 13, 2017, canonization of Francisco and Jacinta Marto (vatican.va)', 'url': 'https://www.vatican.va/content/francesco/en/homilies/2017/documents/papa-francesco_20170513_omelia-pellegrinaggio-fatima.html'}

AM = ('Señor Jesús, / hoy rezaste al Padre por todos los que creerían en ti: / que todos sean uno, / como tú, Padre, en mí y yo en ti, / que ellos también lo sean en nosotros, / para que el mundo crea que tú me has enviado. // '
      'Padre, este es mi deseo: / que los que me confiaste / estén conmigo donde yo estoy. // '
      'Y a Pablo, de noche, le dijiste: / ánimo, / lo mismo que has dado testimonio de mí en Jerusalén, / tienes que darlo en Roma. // '
      'Señor, / en este día de la Virgen de Fátima, / pongo en sus manos mi familia / y la paz del mundo. / Que rece el rosario con el corazón, / y que sea uno con mis hermanos, / como tú pediste al Padre. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / protégeme, Dios mío, que me refugio en ti. // '
      'Hoy recordamos a la Virgen de Fátima. / El trece de mayo de mil novecientos diecisiete, / según contaron, / se apareció en Portugal / a tres niños pastores, / Lucía, Francisco y Jacinta, / y les pidió rezar el rosario por la paz. // '
      'Esta noche, / antes de dormir, / reza un misterio del rosario con tu familia. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you prayed to the Father for all who would believe in you: that they may all be one, as you, Father, are in me and I in you, that they also may be in us, that the world may believe that you sent me. Father, they are your gift to me; I wish that where I am they also may be with me. '
         'And to Paul, at night, you said: take courage. For just as you have borne witness to my cause in Jerusalem, so you must also bear witness in Rome. Lord, on this day of Our Lady of Fatima, I place my family and the peace of the world in her hands. May I pray the rosary with my heart, and be one with my brothers and sisters, as you asked the Father. Amen.')

D = {'date': '2027-05-13', 'slug': 'nuestra-senora-de-fatima', 'kind': 'feast', 'era': 'contemporanea',
 'es': {'name': 'Nuestra Señora de Fátima', 'title': 'La Virgen que pidió el rosario por la paz', 'am': AM, 'pm': PM,
  'liturgy': 'Nuestra Señora de Fátima · Hch 22,30; 23,6-11; Sal 15; Jn 17,20-26',
  'virtue': 'Oración',
  'gesture': 'Hoy reza un misterio del rosario por la paz.',
  'life': ['El 13 de mayo de 1917, en plena Primera Guerra Mundial, tres niños pastores de Fátima, en Portugal, contaron que la Virgen se les había aparecido en la Cova da Iria. Eran Lucía dos Santos y sus primos Francisco y Jacinta Marto.',
           'Según su relato, la Virgen volvió el día trece de cada mes hasta octubre. Les pidió rezar el rosario todos los días por la paz del mundo, ofrecer sacrificios y rezar por los pecadores. El 13 de octubre se presentó como la Señora del Rosario.',
           'Aquel día, según muchos testigos, miles de personas vieron un fenómeno extraordinario en el sol. En 1930 el obispo de Leiría declaró dignas de fe las apariciones, y Fátima se convirtió en uno de los grandes santuarios marianos del mundo.',
           'Francisco y Jacinta partieron al cielo muy jóvenes, pocos años después. El papa Francisco los canonizó en Fátima el 13 de mayo de 2017, en el centenario de las apariciones.'],
  'facts': ['Las apariciones empezaron el 13 de mayo de 1917.', 'La Virgen pidió rezar el rosario todos los días por la paz.', 'Francisco canonizó a Francisco y Jacinta Marto en 2017.'],
  'book': {'title': 'Homilía en Fátima, 2017', 'author': 'Francisco, 2017', 'quote': 'La vida sólo puede sobrevivir gracias a la generosidad de otra vida.', 'cite': 'Homilía del 13 de mayo de 2017', 'note': 'La homilía de la misa en que el papa Francisco canonizó a los pastorcitos Francisco y Jacinta, en el centenario de Fátima.'},
  'sources': [EV, HO],
  'nameNote': 'Rosario viene del latín «rosarium»: un jardín de rosas, una corona de oraciones ofrecida a la Virgen.'},
 'en': {'name': 'Our Lady of Fatima', 'title': 'Our Lady who asked for the rosary for peace', 'prayer': PR_EN,
  'liturgy': 'Our Lady of Fatima · Acts 22:30; 23:6-11; Ps 16; Jn 17:20-26',
  'virtue': 'Prayer',
  'gesture': 'Today pray one mystery of the rosary for peace.',
  'life': ['On May 13, 1917, in the middle of the First World War, three shepherd children of Fatima, in Portugal, said that Our Lady had appeared to them at the Cova da Iria. They were Lúcia dos Santos and her cousins Francisco and Jacinta Marto.',
           'According to their account, Our Lady returned on the thirteenth of each month until October. She asked them to pray the rosary every day for peace in the world, to offer sacrifices and to pray for sinners. On October 13 she presented herself as the Lady of the Rosary.',
           'That day, according to many witnesses, thousands of people saw an extraordinary phenomenon in the sun. In 1930 the bishop of Leiria declared the apparitions worthy of belief, and Fatima became one of the great Marian shrines of the world.',
           'Francisco and Jacinta went to heaven very young, a few years later. Pope Francis canonized them at Fatima on May 13, 2017, the centenary of the apparitions.'],
  'facts': ['The apparitions began on May 13, 1917.', 'Our Lady asked for the rosary to be prayed every day for peace.', 'Francis canonized Francisco and Jacinta Marto in 2017.'],
  'book': {'title': 'Homily at Fatima, 2017', 'author': 'Pope Francis, 2017', 'quote': '', 'cite': '', 'note': 'The homily of the Mass in which Pope Francis canonized the shepherd children Francisco and Jacinta, at the Fatima centenary.'},
  'sources': [HOEN],
  'nameNote': 'Rosary comes from the Latin “rosarium”: a rose garden, a crown of prayers offered to Our Lady.'},
 'short': {
  'it': ('Nostra Signora di Fatima', 'La Vergine che chiese il rosario per la pace', 'Oggi prega un mistero del rosario per la pace.', 'Signore, fa’ che tutti siano una cosa sola. Amen.', 'Dal 13 maggio 1917.', 'Preghiera'),
  'pt': ('Nossa Senhora de Fátima', 'A Virgem que pediu o terço pela paz', 'Hoje reza um mistério do terço pela paz.', 'Senhor, que todos sejam um. Amém.', 'Desde 13 de maio de 1917.', 'Oração'),
  'fr': ('Notre-Dame de Fatima', 'La Vierge qui demanda le chapelet pour la paix', 'Aujourd’hui, prie une dizaine du chapelet pour la paix.', 'Seigneur, que tous soient un. Amen.', 'Depuis le 13 mai 1917.', 'Prière'),
  'de': ('Unsere Liebe Frau von Fatima', 'Die Jungfrau, die um den Rosenkranz für den Frieden bat', 'Bete heute ein Gesätz des Rosenkranzes für den Frieden.', 'Herr, lass alle eins sein. Amen.', 'Seit dem 13. Mai 1917.', 'Gebet'),
  'la': ('Beata Maria Virgo de Fatima', 'Virgo quae rosarium pro pace petiit', 'Hodie rosarium pro pace ora.', 'Domine, ut omnes unum sint. Amen.', 'Die XIII Maii MCMXVII.', 'Oratio')},
 'bookShort': ('Homilia Fatimae', 'Franciscus'),
 'namesTitle': {'es': 'Qué significa «rosario»', 'la': 'Quid significet «rosarium»', 'en': 'What “rosary” means', 'it': 'Che cosa significa «rosario»', 'pt': 'O que significa «rosário»', 'fr': 'Ce que signifie « rosaire »', 'de': 'Was „Rosenkranz“ bedeutet', 'pl': 'Co znaczy „różaniec”', 'tl': 'Ano ang kahulugan ng «rosaryo»', 'sw': 'Maana ya «rozari»'},
 'names': {'la': 'rosarium', 'es': 'rosario', 'it': 'rosario', 'pt': 'rosário', 'fr': 'rosaire', 'en': 'rosary', 'de': 'Rosenkranz', 'pl': 'różaniec', 'tl': 'rosaryo', 'sw': 'rozari'},
 'feast': k('13 de mayo', 'May 13', '13 maggio', '13 de maio', '13 mai', '13. Mai', 'III Idus Maias'),
 'places': [
  {'lat': 39.6317, 'lon': -8.6732, 'year': '1917', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Fátima, Cova da Iria', 'Donde los niños vieron a la Virgen.'), ('en', 'Fatima, Cova da Iria', 'Where the children saw Our Lady.'), ('it', 'Fatima, Cova da Iria', 'Luogo delle apparizioni.'), ('pt', 'Fátima, Cova da Iria', 'Lugar das aparições.'), ('fr', 'Fatima, Cova da Iria', 'Lieu des apparitions.'), ('de', 'Fatima, Cova da Iria', 'Ort der Erscheinungen.'), ('la', 'Fatima', 'Locus apparitionum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de la Virgen de Fátima', 'lead': '«A treze de maio», el himno popular de Fátima que cantan los peregrinos; «Totus tuus», de Henryk Górecki, el lema del papa que atribuyó a la Virgen de Fátima su salvación en 1981, y la «Salve Regina» gregoriana.'},
                'en': {'title': 'Music for Our Lady of Fatima', 'lead': '“A treze de maio,” the popular hymn of Fatima sung by pilgrims; Henryk Górecki’s “Totus tuus,” the motto of the pope who credited Our Lady of Fatima with saving his life in 1981; and the Gregorian “Salve Regina.”'}},
 'hymns': [
  {'title': 'A treze de maio', 'lang': 'pt', 'sub': k('Himno popular de Fátima', 'Popular hymn of Fatima', 'Inno popolare di Fatima', 'Hino popular de Fátima', 'Hymne populaire de Fatima', 'Volkslied von Fatima', 'Hymnus'),
   'note': k('«El trece de mayo, en la Cova da Iria, apareció brillando la Virgen María»: el canto de los peregrinos.', '“On the thirteenth of May, at the Cova da Iria, the Virgin Mary appeared shining”: the pilgrims’ song.', '', '', '', '', ''),
   'listen': [listen('Canal Louva a Deus', 'voice', 'https://www.youtube.com/watch?v=whXgmjDx5vM')]},
  {'title': 'Totus tuus · Górecki', 'lang': 'la', 'sub': k('Motete mariano', 'Marian motet', 'Mottetto mariano', 'Moteto mariano', 'Motet marial', 'Marienmotette', 'Motettum'),
   'note': k('«Todo tuyo, María»: el lema de San Juan Pablo II, que atribuyó a la Virgen de Fátima su salvación en el atentado de 1981.', '“All yours, Mary”: the motto of Saint John Paul II, who credited Our Lady of Fatima with saving his life in 1981.', '', '', '', '', ''),
   'listen': [listen('Choir of New College, Oxford', 'choir', 'https://www.youtube.com/watch?v=UpYRrRxHWws')]},
  {'title': 'Salve Regina', 'lang': 'la', 'sub': k('Antífona mariana', 'Marian antiphon', 'Antifona mariana', 'Antífona mariana', 'Antienne mariale', 'Marianische Antiphon', 'Antiphona Mariana'),
   'note': k('«Dios te salve, Reina y Madre de misericordia»: la antífona con que termina tantos rosarios.', '“Hail, holy Queen, Mother of mercy”: the antiphon that closes so many rosaries.', '', '', '', '', ''),
   'listen': [listen('Monjes de Santo Domingo de Silos', 'chant', 'https://www.youtube.com/watch?v=hwYDY3kifng')]}],
 'playlistLabel': k('Fátima: escucha las tres piezas seguidas', 'Fatima: play all three pieces', 'Fatima: ascolta tutti i brani', 'Fátima: ouve todas as peças', 'Fatima : écoute les trois pièces', 'Fatima: alle Stücke anhören', 'Fatima: omnia audi'),
 'bookDeep': {'links': [HO | {'lang': 'es'}, HOEN | {'lang': 'en'}],
  'es': {'title': 'Homilía en Fátima, 2017', 'paras': [
   'El 13 de mayo de 2017, en el centenario de las apariciones, el papa Francisco celebró la misa en el santuario de Fátima y canonizó a Francisco y Jacinta Marto, dos de los tres pastorcitos.',
   'Presenta a María como una madre que cubre a sus hijos con su manto, y a Fátima como un manto de luz de Dios que nos cubre a todos, estemos donde estemos.',
   'Recuerda que la Virgen no vino para que la viéramos: vino para llevarnos a Dios. Los pastorcitos quedaron envueltos en la luz de Dios que irradiaba de ella.',
   'El Papa invita a anclar la esperanza en Jesús, en la humanidad que él llevó al cielo, como un ancla firme para la vida.',
   'Señala el ejemplo de Francisco y Jacinta: su oración por los pecadores, su amor a Jesús escondido en el sagrario y su deseo de consolar a Dios.',
   'Dice que la vida sólo puede sobrevivir gracias a la generosidad de otra vida, y pide una Iglesia misionera, acogedora, libre y fiel, rica en amor.',
   'El texto está gratis en la página del Vaticano y se lee en diez minutos.']},
  'en': {'title': 'Homily at Fatima, 2017', 'paras': [
   'On May 13, 2017, the centenary of the apparitions, Pope Francis celebrated Mass at the shrine of Fatima and canonized Francisco and Jacinta Marto, two of the three shepherd children.',
   'He presents Mary as a mother who covers her children with her mantle, and Fatima as a mantle of God’s light that covers us all, wherever we are.',
   'He recalls that Our Lady did not come so that we might see her: she came to lead us to God. The children were enveloped in the light of God that shone from her.',
   'The Pope invites us to anchor our hope in Jesus, in the humanity he took to heaven, as a firm anchor for life.',
   'He points to the example of Francisco and Jacinta: their prayer for sinners, their love for Jesus hidden in the tabernacle and their desire to console God.',
   'He says life can only survive thanks to the generosity of another life, and asks for a missionary Church, welcoming, free and faithful, rich in love.',
   'The text is free on the Vatican website and takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
