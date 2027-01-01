import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 15 de junio de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-06-15'}
VN = {'label': 'Vatican News · Santos del 15 de junio: Santa Germana Cousin, virgen', 'url': 'https://www.vaticannews.va/es/santos/06/15.html'}
SD = {'label': 'San Juan Pablo II · Salvifici doloris, carta apostólica sobre el sentido cristiano del sufrimiento humano, 1984 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'}
SDEN = {'label': 'Saint John Paul II · Salvifici doloris, apostolic letter on the Christian meaning of human suffering, 1984 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'}

AM = ('Señor Jesús, / hoy nos dices: / habéis oído que se dijo: / amarás a tu prójimo y aborrecerás a tu enemigo. / Pero yo os digo: / amad a vuestros enemigos / y rezad por los que os persiguen. / Así seréis hijos de vuestro Padre que está en el cielo, / que hace salir su sol sobre malos y buenos, / y manda la lluvia a justos e injustos. / Porque si amáis solo a los que os aman, / ¿qué premio tendréis? / Sed perfectos, / como vuestro Padre celestial es perfecto. // '
      'Señor, / como Santa Germana, / que amó a los que la despreciaban, / enséñame a rezar hoy por quien me hace sufrir, / y a devolver bien por mal, / con paciencia y sin rencor. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy dice: / alaba, alma mía, al Señor. // '
      'Hoy recordamos a Santa Germana Cousin, / una pastorcita del sur de Francia. / Era enferma y la trataban mal en su casa, / pero nunca se quejaba. / Cuidaba las ovejas, iba a misa cada mañana / y compartía su pan con los pobres. / Vivió solo veintidós años, / y el papa Pío nono la declaró santa. // '
      'Esta noche, / antes de dormir, / reza por los niños que sufren en su casa. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, today you tell us: you have heard that it was said: you shall love your neighbor and hate your enemy. But I say to you: love your enemies, and pray for those who persecute you, that you may be children of your heavenly Father, for he makes his sun rise on the bad and the good, and causes rain to fall on the just and the unjust. For if you love those who love you, what recompense will you have? So be perfect, just as your heavenly Father is perfect. '
         'Lord, like Saint Germaine, who loved those who despised her, teach me to pray today for whoever makes me suffer, and to return good for evil, with patience and without resentment. Amen.')

D = {'date': '2027-06-15', 'slug': 'santa-germana-cousin', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Germana Cousin, virgen', 'title': 'La pastorcita de Pibrac', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la XI semana del tiempo ordinario · 2 Cor 8,1-9; Sal 145; Mt 5,43-48',
  'virtue': 'Paciencia en el sufrimiento',
  'gesture': 'Hoy reza por alguien que te cae mal.',
  'life': ['Germana nació en el siglo XVI en Pibrac, un pueblo cerca de Toulouse, en el sur de Francia, en una familia de campesinos. Tenía una mano deforme y una enfermedad en el cuello, y su madre partió a la casa del Padre cuando ella era muy pequeña.',
           'Su padre se casó de nuevo, y la madrastra la rechazó. La hacía dormir en el establo, bajo la escalera, y la mandó a cuidar las ovejas lejos de los demás niños. Germana nunca se quejó: rezaba el rosario en el campo y perdonaba a los que la trataban mal.',
           'Cada mañana iba a misa. Cuentan que dejaba su cayado clavado en la tierra y que las ovejas no se alejaban, y que un día, cuando la madrastra la acusó de robar pan para los pobres, al abrir el delantal salieron flores en pleno invierno.',
           'Partió a la casa del Padre muy joven, hacia los veintidós años. Su fama de santidad creció con los años, y el papa Pío IX la canonizó en 1867. Es patrona de los niños que sufren, de las personas con discapacidad y de los pastores.'],
  'facts': ['Fue una pastorcita de Pibrac, cerca de Toulouse.', 'Perdonaba a los que la maltrataban en su casa.', 'Pío IX la canonizó en 1867.'],
  'book': {'title': 'Salvifici doloris', 'author': 'San Juan Pablo II, 1984', 'quote': 'Buen Samaritano es todo hombre, que se para junto al sufrimiento de otro hombre.', 'cite': 'Salvifici doloris, 28', 'note': 'La carta de San Juan Pablo II sobre el sentido cristiano del sufrimiento.'},
  'sources': [EV, VN, SD],
  'nameNote': 'Germana viene del latín «germana»: hermana de sangre.'},
 'en': {'name': 'Saint Germaine Cousin, Virgin', 'title': 'The little shepherdess of Pibrac', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the Eleventh Week in Ordinary Time · 2 Cor 8:1-9; Ps 146; Mt 5:43-48',
  'virtue': 'Patience in suffering',
  'gesture': 'Today pray for someone you dislike.',
  'life': ['Germaine was born in the sixteenth century in Pibrac, a village near Toulouse, in the south of France, into a farming family. She had a deformed hand and an illness of the neck, and her mother went home to the Father when she was very small.',
           'Her father married again, and her stepmother rejected her. She made her sleep in the stable, under the stairs, and sent her to tend the sheep far from the other children. Germaine never complained: she prayed the rosary in the fields and forgave those who treated her badly.',
           'Every morning she went to Mass. It is told that she left her staff planted in the ground and the sheep did not stray, and that one day, when her stepmother accused her of stealing bread for the poor, flowers fell from her apron in the middle of winter.',
           'She went home to the Father very young, at about twenty-two. Her fame of holiness grew over the years, and Pope Pius IX canonized her in 1867. She is patron of children who suffer, of people with disabilities and of shepherds.'],
  'facts': ['She was a little shepherdess of Pibrac, near Toulouse.', 'She forgave those who mistreated her at home.', 'Pius IX canonized her in 1867.'],
  'book': {'title': 'Salvifici doloris', 'author': 'Saint John Paul II, 1984', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s letter on the Christian meaning of suffering.'},
  'sources': [SDEN],
  'nameNote': 'Germaine comes from the Latin “germana”: sister by blood.'},
 'short': {
  'it': ('Santa Germana Cousin, vergine', 'La pastorella di Pibrac', 'Oggi prega per qualcuno che ti è antipatico.', 'Signore, insegnami a pregare per chi mi fa soffrire. Amen.', 'Canonizzata da Pio IX.', 'Pazienza'),
  'pt': ('Santa Germana Cousin, virgem', 'A pastorinha de Pibrac', 'Hoje reza por alguém de quem não gostas.', 'Senhor, ensina-me a rezar por quem me faz sofrer. Amém.', 'Canonizada por Pio IX.', 'Paciência'),
  'fr': ('Sainte Germaine Cousin, vierge', 'La petite bergère de Pibrac', 'Aujourd’hui, prie pour quelqu’un que tu n’aimes pas.', 'Seigneur, apprends-moi à prier pour qui me fait souffrir. Amen.', 'Canonisée par Pie IX.', 'Patience'),
  'de': ('Heilige Germaine Cousin, Jungfrau', 'Die kleine Hirtin von Pibrac', 'Bete heute für jemanden, den du nicht magst.', 'Herr, lehre mich, für den zu beten, der mich leiden lässt. Amen.', 'Von Pius IX. heiliggesprochen.', 'Geduld'),
  'la': ('Sancta Germana Cousin, virgo', 'Pastorella Pibracensis', 'Hodie pro eo ora qui tibi displicet.', 'Domine, doce me orare pro eis qui me affligunt. Amen.', 'A Pio IX canonizata.', 'Patientia')},
 'bookShort': ('Salvifici doloris', 'Ioannes Paulus II'),
 'names': {'la': 'Germana', 'es': 'Germana', 'it': 'Germana', 'pt': 'Germana', 'fr': 'Germaine', 'en': 'Germaine', 'de': 'Germaine', 'pl': 'Germana', 'tl': 'Germana', 'sw': 'Germana'},
 'feast': k('15 de junio', 'June 15', '15 giugno', '15 de junho', '15 juin', '15. Juni', 'XVII Kalendas Iulias'),
 'places': [
  {'lat': 43.6708, 'lon': 1.2636, 'year': '1601', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Pibrac, cerca de Toulouse, Francia', 'Donde vivió y cuidó las ovejas.'), ('en', 'Pibrac, near Toulouse, France', 'Where she lived and tended the sheep.'), ('it', 'Pibrac, Francia', 'La pastorella.'), ('pt', 'Pibrac, França', 'A pastorinha.'), ('fr', 'Pibrac, France', 'La bergère.'), ('de', 'Pibrac, Frankreich', 'Die Hirtin.'), ('la', 'Pibracum', 'Pastorella.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Germana', 'lead': '«The Lord is my shepherd», de John Rutter, «el Señor es mi pastor», para la pastorcita de Pibrac; «The King of love my shepherd is», «el Rey del amor es mi pastor», y el «Agnus Dei» de la Misa de los Ángeles, para el Cordero manso que ella seguía.'},
                'en': {'title': 'Music for Saint Germaine', 'lead': 'John Rutter’s “The Lord is my shepherd,” for the little shepherdess of Pibrac; “The King of love my shepherd is”; and the “Agnus Dei” of the Mass of the Angels, for the meek Lamb she followed.'}},
 'hymns': [
  {'title': 'The Lord is my shepherd · Rutter', 'lang': 'en', 'sub': k('Salmo 22', 'Psalm 23', 'Salmo 22', 'Salmo 22', 'Psaume 22', 'Psalm 23', 'Psalmus XXII'),
   'note': k('«El Señor es mi pastor, nada me falta».', '“The Lord is my shepherd, I shall not want.”', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=wqGJ_Gh6Fnk')]},
  {'title': 'The King of love my shepherd is', 'lang': 'en', 'sub': k('Himno inglés', 'English hymn', 'Inno inglese', 'Hino inglês', 'Hymne anglais', 'Englischer Hymnus', 'Hymnus Anglicus'),
   'note': k('«El Rey del amor es mi pastor, su bondad no falla nunca».', '“The King of love my shepherd is, whose goodness faileth never.”', '', '', '', '', ''),
   'listen': [listen('Coro de la Abadía de Westminster', 'choir', 'https://www.youtube.com/watch?v=iu83WQdQ7-Y')]},
  {'title': 'Agnus Dei · Missa de Angelis', 'lang': 'la', 'sub': k('Canto gregoriano', 'Gregorian chant', 'Canto gregoriano', 'Canto gregoriano', 'Chant grégorien', 'Gregorianischer Choral', 'Cantus Gregorianus'),
   'note': k('«Cordero de Dios, que quitas el pecado del mundo»: el canto de la misa a la que ella iba cada mañana.', '“Lamb of God, who take away the sins of the world”: the chant of the Mass she attended every morning.', '', '', '', '', ''),
   'listen': [listen('Schola Gregoriana Mediolanensis', 'chant', 'https://www.youtube.com/watch?v=Gv77Jtes9nY')]}],
 'playlistLabel': k('Santa Germana: escucha las tres piezas seguidas', 'Saint Germaine: play all three pieces', 'Santa Germana: ascolta tutti i brani', 'Santa Germana: ouve todas as peças', 'Sainte Germaine : écoute les trois pièces', 'Hl. Germaine: alle Stücke anhören', 'S. Germana: omnia audi'),
 'bookDeep': {'links': [SD | {'lang': 'es'}, SDEN | {'lang': 'en'}],
  'es': {'title': 'Salvifici doloris', 'paras': [
   'Salvifici doloris, «del dolor que salva», es la carta apostólica de San Juan Pablo II sobre el sentido cristiano del sufrimiento humano, publicada el 11 de febrero de 1984, fiesta de la Virgen de Lourdes.',
   'Empieza por San Pablo, que dice que completa en su carne lo que falta a los padecimientos de Cristo. Después recorre el mundo del sufrimiento humano: el del cuerpo y el del alma, el de cada persona y el de los pueblos.',
   'Se pregunta por el sentido del sufrimiento, con el libro de Job, y muestra que no siempre es castigo del pecado. La respuesta más profunda es el amor de Dios, que se revela en la cruz.',
   'Explica que Cristo venció el sufrimiento con el amor, y que quien sufre unido a él participa en su obra de redención. Presenta a la Virgen María al pie de la cruz.',
   'Dedica un capítulo al buen samaritano: es buen samaritano todo hombre que se para junto al sufrimiento de otro, y el mundo del sufrimiento pide sin cesar otro mundo, el del amor.',
   'Termina pidiendo a los que sufren que ofrezcan su dolor por la Iglesia y por el mundo, porque su sufrimiento, unido a Cristo, tiene un valor inmenso.',
   'El texto está gratis en la página del Vaticano y se lee en una hora.']},
  'en': {'title': 'Salvifici doloris', 'paras': [
   'Salvifici doloris, “of saving suffering,” is Saint John Paul II’s apostolic letter on the Christian meaning of human suffering, published on February 11, 1984, feast of Our Lady of Lourdes.',
   'It begins with Saint Paul, who says he completes in his flesh what is lacking in Christ’s afflictions. Then it goes through the world of human suffering: of body and soul, of each person and of peoples.',
   'It asks about the meaning of suffering, with the book of Job, and shows that it is not always punishment for sin. The deepest answer is God’s love, revealed on the cross.',
   'It explains that Christ overcame suffering with love, and that whoever suffers united with him shares in his work of redemption. It presents the Virgin Mary at the foot of the cross.',
   'It devotes a chapter to the Good Samaritan: every person who stops beside the suffering of another is a Good Samaritan, and the world of suffering calls without pause for another world, that of love.',
   'It ends by asking those who suffer to offer their pain for the Church and the world, because their suffering, united with Christ, has immense value.',
   'The text is free on the Vatican website and takes an hour to read.']}}}

if __name__ == '__main__':
    build(D)
