import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 12 de enero de 2027', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-01-12'}
VA = {'label': 'Santa Sede · Marguerite Bourgeoys (1620-1700), biografía de canonización', 'url': 'https://www.vatican.va/news_services/liturgy/saints/ns_lit_doc_19821031_bourgeoys_en.html'}
JP2 = {'label': 'Jean-Paul II · Homélie de canonisation, 31 octobre 1982 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/fr/homilies/1982/documents/hf_jp-ii_hom_19821031_canonizzazioni.html'}
DCB = {'label': 'Dictionary of Canadian Biography · Bourgeoys, Marguerite', 'url': 'https://www.biographi.ca/en/bio/bourgeoys_marguerite_1E.html'}
MD_ES = {'label': 'Juan Pablo II · Mulieris dignitatem, 1988 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/1988/documents/hf_jp-ii_apl_19880815_mulieris-dignitatem.html'}
MD_EN = {'label': 'John Paul II · Mulieris dignitatem, 1988 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/1988/documents/hf_jp-ii_apl_19880815_mulieris-dignitatem.html'}

AM = ('Santa Margarita Bourgeoys, / cruzaste el mar / para llegar a una aldea pequeña / en la orilla de un río frío. // '
      'Abriste la primera escuela de Montreal / en un establo, / como el de Belén. // '
      'Enseñaste a leer y a rezar / a las niñas de las familias que llegaban / y a las de los pueblos que ya vivían allí. // '
      'Bendice hoy a las maestras y a los maestros, / a los que enseñan en escuelas pobres / y a los que empiezan el año con pocos recursos. // '
      'Cuida a las mujeres que sostienen a sus familias / con trabajo y con fe, / y a las que llegan a una tierra nueva / buscando un futuro mejor. // '
      'Y danos tu valentía / para ir adonde Dios nos necesita. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'Margarita contó que la Virgen le dijo: / ve, yo no te abandonaré. // '
      'Con esa palabra cruzó el océano varias veces / y fundó una comunidad de hermanas / que iban por los caminos a enseñar. // '
      'Esta noche entrégale a María / lo que mañana te da miedo empezar. / Ella tampoco te abandona, / nunca. // '
      'Duerme tranquilo. / Mañana el Señor irá contigo. // Santa Margarita, / ruega por los educadores / y por todas las familias. // Amén.')
PR_EN = ('Saint Marguerite Bourgeoys, you crossed the sea to reach a small settlement on the shore of a cold river. You opened the first school in Montreal in a stable, like the one in Bethlehem. '
         'You taught girls to read and to pray, both the daughters of the families arriving and those of the peoples already living there. Bless teachers today, those who teach in poor schools and those beginning the year with few resources. '
         'Look after the women who hold up their families with work and with faith, and those who arrive in a new land seeking a better future. And give us your courage to go where God needs us. Amen.')

D = {'date': '2027-01-12', 'slug': 'santa-margarita-bourgeoys', 'kind': 'saint', 'era': 'moderna',
 'es': {'name': 'Santa Margarita Bourgeoys', 'title': 'Fundadora y maestra en Montreal', 'am': AM, 'pm': PM,
  'liturgy': 'Martes de la I semana del tiempo ordinario · se recuerda a Santa Margarita Bourgeoys, virgen',
  'virtue': 'La valentía de servir',
  'gesture': 'Hoy dale las gracias a una maestra o a un maestro, o ayuda a un niño con una tarea.',
  'life': ['Margarita nació el 17 de abril de 1620 en Troyes, en Francia, en una familia de doce hijos. En 1640, durante una procesión de la Virgen del Rosario, sintió que Dios la llamaba a dejarlo todo y entregarse a su servicio.',
           'En 1653 cruzó el océano y llegó a Ville-Marie, la pequeña aldea que hoy es Montreal, en Canadá. Según su biografía, la Virgen le había dicho: «Ve, yo no te abandonaré».',
           'En 1658 abrió la primera escuela de Montreal en un establo que le cedió el gobernador. Allí nació la Congregación de Nuestra Señora, una comunidad de hermanas sin clausura, algo nuevo en su tiempo, que iban adonde se las necesitara. Enseñaron a niñas francesas e indígenas y acogieron a las jóvenes que llegaban de Francia.',
           'Cruzó el Atlántico varias veces para buscar ayuda y compañeras. La llamaron «madre de la colonia». Partió en Montreal el 12 de enero de 1700. Juan Pablo II la canonizó en 1982: fue la primera santa de la Iglesia de Canadá.'],
  'facts': ['Abrió la primera escuela de Montreal en 1658, en un establo cedido por el gobernador.', 'Su comunidad vivía sin clausura, algo nuevo en su tiempo, para poder enseñar donde hiciera falta.', 'Juan Pablo II la canonizó el 31 de octubre de 1982: fue la primera santa de la Iglesia de Canadá.'],
  'book': {'title': 'Mulieris dignitatem', 'author': 'Juan Pablo II, 1988', 'quote': '', 'cite': '', 'note': 'La carta de San Juan Pablo II sobre la dignidad y la vocación de la mujer, mirando a María. Una buena compañía para el día de una mujer que dedicó su vida a educar a otras mujeres.'},
  'sources': [VA, JP2, DCB],
  'nameNote': '«Margarita» viene del griego margarítes, «perla».'},
 'en': {'name': 'Saint Marguerite Bourgeoys', 'title': 'Foundress and teacher in Montreal', 'prayer': PR_EN,
  'liturgy': 'Tuesday of the First Week in Ordinary Time · Saint Marguerite Bourgeoys, virgin, is remembered',
  'virtue': 'The courage to serve',
  'gesture': 'Today thank a teacher, or help a child with homework.',
  'life': ['Marguerite was born on April 17, 1620, in Troyes, France, into a family of twelve children. In 1640, during a procession of Our Lady of the Rosary, she felt God calling her to leave everything and give herself to his service.',
           'In 1653 she crossed the ocean and arrived at Ville-Marie, the small settlement that is now Montreal, Canada. According to her biography, Our Lady had told her: “Go, I will not forsake you.”',
           'In 1658 she opened Montreal’s first school in a stable the governor gave her. There the Congregation of Notre-Dame was born, a community of sisters without enclosure, something new at the time, who went wherever they were needed. They taught French and Indigenous girls and welcomed the young women arriving from France.',
           'She crossed the Atlantic several times to seek help and companions. She was called “mother of the colony.” She went home to God in Montreal on January 12, 1700. John Paul II canonized her in 1982: she was the first woman saint of the Canadian Church.'],
  'facts': ['She opened Montreal’s first school in 1658, in a stable given by the governor.', 'Her community lived without enclosure, something new in its time, so it could teach wherever needed.', 'John Paul II canonized her on October 31, 1982: she was the first woman saint of the Canadian Church.'],
  'book': {'title': 'Mulieris dignitatem', 'author': 'John Paul II, 1988', 'quote': 'The dignity and the vocation of women.', 'cite': 'Mulieris dignitatem, 1', 'note': 'Saint John Paul II’s letter on the dignity and vocation of women, looking to Mary. Good company for the day of a woman who gave her life to educating other women.'},
  'sources': [VA, DCB],
  'nameNote': '“Marguerite” comes from the Greek margarítes, “pearl.”'},
 'short': {
  'it': ('Santa Margherita Bourgeoys', 'Fondatrice ed educatrice a Montréal', 'Oggi ringrazia un insegnante o aiuta un bambino con i compiti.', 'Santa Margherita, benedici gli insegnanti e dacci il coraggio di andare dove Dio ci chiama. Amen.', 'Aprì la prima scuola di Montréal nel 1658, in una stalla.', 'Il coraggio di servire'),
  'pt': ('Santa Margarida Bourgeoys', 'Fundadora e educadora em Montreal', 'Hoje agradece a um professor ou ajuda uma criança com os trabalhos.', 'Santa Margarida, abençoa os professores e dá-nos coragem para ir aonde Deus nos chama. Amém.', 'Abriu a primeira escola de Montreal em 1658, num estábulo.', 'A coragem de servir'),
  'fr': ('Sainte Marguerite Bourgeoys', 'Fondatrice et éducatrice à Montréal', 'Aujourd’hui, remercie un enseignant ou aide un enfant à faire ses devoirs.', 'Sainte Marguerite, bénis les enseignants et donne-nous le courage d’aller là où Dieu nous appelle. Amen.', 'Elle ouvrit la première école de Montréal en 1658, dans une étable.', 'Le courage de servir'),
  'de': ('Heilige Margareta Bourgeoys', 'Gründerin und Lehrerin in Montreal', 'Danke heute einer Lehrkraft oder hilf einem Kind bei den Hausaufgaben.', 'Heilige Margareta, segne die Lehrer und schenk uns Mut, dorthin zu gehen, wohin Gott uns ruft. Amen.', 'Sie eröffnete 1658 die erste Schule Montreals in einem Stall.', 'Der Mut zu dienen'),
  'la': ('Sancta Margarita Bourgeoys', 'Conditrix et magistra Marianopoli', 'Hodie magistro gratias age.', 'Sancta Margarita, benedic magistris. Amen.', 'Anno 1658 primam scholam Marianopoli in stabulo aperuit.', 'Audacia serviendi')},
 'bookShort': ('Mulieris dignitatem', 'Ioannes Paulus II'),
 'names': {'la': 'Margarita', 'es': 'Margarita', 'it': 'Margherita', 'pt': 'Margarida', 'fr': 'Marguerite', 'en': 'Margaret', 'de': 'Margareta', 'pl': 'Małgorzata', 'tl': 'Margarita', 'sw': 'Margareta'},
 'feast': k('12 de enero', 'January 12', '12 gennaio', '12 de janeiro', '12 janvier', '12. Januar', 'Die XII Ianuarii'),
 'places': [
  {'lat': 48.2973, 'lon': 4.0744, 'year': '1620', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Troyes', 'Nace en una familia de doce hijos.'), ('en', 'Troyes', 'Born into a family of twelve children.'), ('it', 'Troyes', 'Nasce in una famiglia di dodici figli.'), ('pt', 'Troyes', 'Nasce numa família de doze filhos.'), ('fr', 'Troyes', 'Elle naît dans une famille de douze enfants.'), ('de', 'Troyes', 'Geboren in einer Familie mit zwölf Kindern.'), ('la', 'Trecae', 'Nascitur.')]}},
  {'lat': 45.5017, 'lon': -73.5673, 'year': '1658', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Montreal', 'Abre la primera escuela en un establo y parte en 1700.'), ('en', 'Montreal', 'Opens the first school in a stable and goes home to God in 1700.'), ('it', 'Montréal', 'Apre la prima scuola.'), ('pt', 'Montreal', 'Abre a primeira escola.'), ('fr', 'Montréal', 'Elle ouvre la première école.'), ('de', 'Montreal', 'Eröffnet die erste Schule.'), ('la', 'Marianopolis', 'Primam scholam aperit.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de Santa Margarita Bourgeoys', 'lead': 'El villancico wendat de la Nueva Francia de su tiempo, el canto mariano de las comunidades de Nuestra Señora y la súplica de la Salve.'},
                'en': {'title': 'Music for Saint Marguerite Bourgeoys', 'lead': 'The Wendat carol from the New France of her time, a Marian hymn of the communities of Notre-Dame and the plea of the Salve Regina.'}},
 'hymns': [
  {'title': 'Jesous Ahatonhia', 'lang': 'wyn', 'sub': k('Villancico wendat, Nueva Francia, siglo XVII', 'Wendat carol, New France, 17th century', 'Canto natalizio wendat, XVII secolo', 'Cântico wendat, século XVII', 'Noël wendat, Nouvelle-France, XVIIᵉ siècle', 'Wendat-Weihnachtslied, 17. Jh.', 'Cantio Wendat'),
   'note': k('El villancico que los misioneros de la Nueva Francia compusieron en lengua wendat, en el Canadá donde enseñó Margarita. Aquí, cantado en wendat.', 'The carol the missionaries of New France composed in the Wendat language, in the Canada where Marguerite taught. Here, sung in Wendat.', '', '', '', '', ''),
   'listen': [listen('Ensemble Renouveau', 'choir', 'https://www.youtube.com/watch?v=ls_lnzjIDzA')]},
  {'title': 'O Virgo splendens', 'lang': 'la', 'sub': k('Llibre Vermell de Montserrat, siglo XIV', 'Llibre Vermell de Montserrat, 14th century', 'Llibre Vermell, XIV secolo', 'Llibre Vermell, século XIV', 'Llibre Vermell, XIVᵉ siècle', 'Llibre Vermell, 14. Jh.', 'Liber Ruber'),
   'note': k('Un canto de peregrinos a la Virgen, para el día de una mujer que vio en María el modelo de sus hermanas que iban por los caminos.', 'A pilgrims’ song to the Virgin, for the day of a woman who saw in Mary the model for her sisters on the road.', '', '', '', '', ''),
   'listen': [listen('Jordi Savall, Hespèrion XXI', 'polyphony', 'https://www.youtube.com/watch?v=s1nbCOE4Z_8')]},
  {'title': 'Salve Regina', 'lang': 'la', 'sub': k('Antífona gregoriana a la Virgen', 'Gregorian antiphon to the Virgin', 'Antifona gregoriana alla Vergine', 'Antífona gregoriana à Virgem', 'Antienne grégorienne à la Vierge', 'Gregorianische Marienantiphon', 'Antiphona Mariana'),
   'note': k('«Dios te salve, Reina y Madre de misericordia»: aquí por los monjes benedictinos de Silos.', '“Hail, holy Queen, Mother of mercy”: here by the Benedictine monks of Silos.', '', '', '', '', ''),
   'listen': [listen('Monjes de Santo Domingo de Silos', 'chant', 'https://www.youtube.com/watch?v=hwYDY3kifng')]}],
 'playlistLabel': k('Santa Margarita: escucha las tres piezas seguidas', 'Saint Marguerite: play all three pieces', 'Santa Margherita: ascolta tutti i brani', 'Santa Margarida: ouve todas as peças', 'Sainte Marguerite : écoute les trois pièces', 'Heilige Margareta: alle Stücke anhören', 'S. Margarita: omnia audi'),
 'bookDeep': {'links': [MD_ES | {'lang': 'es'}, MD_EN | {'lang': 'en'}, VA | {'lang': 'en'}],
  'es': {'title': 'Mulieris dignitatem, de San Juan Pablo II', 'paras': [
   'Mulieris dignitatem, «La dignidad de la mujer», es una carta apostólica de San Juan Pablo II fechada el 15 de agosto de 1988, al final del Año Mariano. Trata de la dignidad y la vocación de la mujer a la luz de la fe.',
   'Juan Pablo II la escribió después de un sínodo de obispos sobre los laicos, en un tiempo de grandes debates sobre el lugar de la mujer en la sociedad y en la Iglesia. Quiso volver a la raíz: lo que dice la Biblia sobre el hombre y la mujer.',
   'La idea central es que la mujer y el hombre son creados igualmente a imagen de Dios, y que María, la Madre de Dios, muestra hasta dónde llega la grandeza de una mujer que se entrega por amor.',
   'El texto recorre la creación, la historia de Eva y María, la manera en que Jesús trató a las mujeres en el Evangelio, y las dos formas de vivir la vocación de la mujer: la maternidad y la virginidad consagrada.',
   'Siguen sirviendo dos ideas: que la dignidad de cada mujer no depende de lo que hace, sino de que Dios la ama; y que el amor que se entrega, como el de tantas madres y maestras, es la medida de la grandeza.',
   'Encaja con Santa Margarita, que dedicó su vida a educar a niñas y jóvenes. Para un cuarto de hora, lee el capítulo sobre Jesucristo y las mujeres del Evangelio. Está gratis en la página del Vaticano.']},
  'en': {'title': 'Mulieris dignitatem, by Saint John Paul II', 'paras': [
   'Mulieris dignitatem, “On the Dignity and Vocation of Women,” is an apostolic letter of Saint John Paul II dated August 15, 1988, at the close of the Marian Year.',
   'John Paul II wrote it after a synod of bishops on the laity, at a time of great debate about the place of women in society and in the Church. He wanted to go back to the roots: what the Bible says about man and woman.',
   'The central idea is that woman and man are equally created in the image of God, and that Mary, the Mother of God, shows how great a woman can be who gives herself in love.',
   'The letter goes through creation, the story of Eve and Mary, the way Jesus treated women in the Gospel, and the two ways of living a woman’s vocation: motherhood and consecrated virginity.',
   'Two ideas still help: that each woman’s dignity does not depend on what she does but on God’s love for her; and that self-giving love, like that of so many mothers and teachers, is the measure of greatness.',
   'It fits Saint Marguerite, who gave her life to educating girls and young women. For a quarter of an hour, read the chapter on Jesus Christ and the women of the Gospel. It is free on the Vatican website.']}}}

if __name__ == '__main__':
    build(D)
