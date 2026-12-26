import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oriens_day import build, k, listen, ROOT

EV = {'label': 'EWTN · Lecturas del 12 de abril de 2027: lunes de la III semana de Pascua', 'url': 'https://www.ewtn.com/es/catolicismo/lecturas/2027-04-12'}
VN = {'label': 'Vatican News · Santos del 12 de abril: San José Moscati, médico de Nápoles', 'url': 'https://www.vaticannews.va/es/santos/04/12.html'}
SD = {'label': 'Juan Pablo II · Salvifici doloris, sobre el sentido cristiano del sufrimiento humano, 11 de febrero de 1984 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/es/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'}
SDEN = {'label': 'John Paul II · Salvifici doloris, on the Christian meaning of human suffering, February 11, 1984 (vatican.va)', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'}

AM = ('Señor Jesús, / la gente te buscaba / y cruzó el lago hasta Cafarnaún para encontrarte. / Tú les dijiste: / me buscáis porque comisteis pan hasta saciaros. / Trabajad no por el alimento que se acaba, / sino por el alimento que perdura para la vida eterna. // '
      'Ellos te preguntaron: / ¿qué tenemos que hacer para realizar las obras de Dios? / Y tú respondiste: / la obra de Dios es esta: / que creáis en el que él ha enviado. // '
      'Hoy San José Moscati, / médico de Nápoles, / nos enseña a cuidar a los enfermos / con ciencia y con amor. // '
      'Señor, / bendice hoy a los médicos, / a las enfermeras / y a todos los que cuidan a otros, / y consuela a todos los que sufren. // Amén.')
PM = ('Se pone el sol en Bucaramanga. / Te acompañamos en tus sueños. // '
      'El salmo de hoy canta: / dichoso el que camina en la ley del Señor. // '
      'Hoy Esteban, lleno de gracia y de poder, / hacía grandes signos en el pueblo, / y los que discutían con él / no podían resistir la sabiduría con que hablaba. / Su rostro parecía el de un ángel. // '
      'Esta noche, / antes de dormir, / reza por un enfermo que conozcas / y por quien lo cuida. // Que descanses en el Señor. // Amén.')
PR_EN = ('Lord Jesus, the people were looking for you and crossed the lake to Capernaum to find you. You told them: you are looking for me because you ate the bread and were filled. Do not work for food that runs out, but for the food that endures for eternal life. They asked you: what must we do to perform the works of God? '
         'And you answered: this is the work of God, that you believe in the one he has sent. Today Saint Joseph Moscati, a doctor of Naples, teaches us to care for the sick with knowledge and love. Lord, bless doctors today, nurses and all who care for others, and comfort all who suffer. Amen.')

D = {'date': '2027-04-12', 'slug': 'san-jose-moscati', 'kind': 'saint', 'era': 'contemporanea',
 'es': {'name': 'San José Moscati', 'title': 'El médico de los pobres de Nápoles', 'am': AM, 'pm': PM,
  'liturgy': 'Lunes de la III semana de Pascua · Hch 6,8-15; Sal 118; Jn 6,22-29',
  'virtue': 'Servicio a los enfermos',
  'gesture': 'Hoy visita o llama a alguien que está enfermo.',
  'life': ['José Moscati nació en Benevento, en Italia, en 1880, y creció en Nápoles. Estudió medicina y se hizo un médico excelente, investigador y profesor de la universidad.',
           'Trabajó en el Hospital de los Incurables de Nápoles y atendía a todos, sobre todo a los más pobres, a quienes muchas veces no cobraba; cuentan que a veces les dejaba dinero para las medicinas.',
           'En 1906, cuando el Vesubio entró en erupción, ayudó a sacar a los enfermos de un hospital en peligro, y en 1911 trabajó sin descanso durante una epidemia de cólera. Iba a misa cada mañana y veía en cada enfermo al mismo Cristo.',
           'Partió a la casa del Padre en Nápoles el 12 de abril de 1927, a los cuarenta y seis años. San Pablo VI lo beatificó en 1975 y San Juan Pablo II lo canonizó en 1987. Muchos médicos lo tienen como modelo.'],
  'facts': ['San José Moscati fue médico y profesor universitario en Nápoles.', 'En 1906 ayudó a evacuar a los enfermos durante la erupción del Vesubio.', 'San Juan Pablo II lo canonizó en 1987.'],
  'book': {'title': 'Salvifici doloris', 'author': 'Juan Pablo II, 1984', 'quote': 'Buen Samaritano es todo hombre, que se para junto al sufrimiento de otro hombre.', 'cite': 'Salvifici doloris, 28', 'note': 'La carta de San Juan Pablo II sobre el sentido cristiano del sufrimiento, que habla con gratitud de médicos y enfermeras.'},
  'sources': [EV, VN, SD],
  'nameNote': 'José viene del hebreo Yosef, «Dios añadirá». Moscati es su apellido familiar.'},
 'en': {'name': 'Saint Joseph Moscati', 'title': 'The doctor of the poor of Naples', 'prayer': PR_EN,
  'liturgy': 'Monday of the Third Week of Easter · Acts 6:8-15; Ps 119; Jn 6:22-29',
  'virtue': 'Serving the sick',
  'gesture': 'Today visit or call someone who is sick.',
  'life': ['Joseph Moscati was born in Benevento, Italy, in 1880, and grew up in Naples. He studied medicine and became an excellent doctor, researcher and university professor.',
           'He worked at the Hospital of the Incurables in Naples and cared for everyone, above all the poorest, whom he often did not charge; it is said he sometimes left them money for medicine.',
           'In 1906, when Vesuvius erupted, he helped bring the sick out of a hospital in danger, and in 1911 he worked tirelessly during a cholera epidemic. He went to Mass every morning and saw Christ himself in every patient.',
           'He went home to the Father in Naples on April 12, 1927, at forty-six. Saint Paul VI beatified him in 1975 and Saint John Paul II canonized him in 1987. Many doctors take him as their model.'],
  'facts': ['Saint Joseph Moscati was a doctor and university professor in Naples.', 'In 1906 he helped evacuate the sick during the eruption of Vesuvius.', 'Saint John Paul II canonized him in 1987.'],
  'book': {'title': 'Salvifici doloris', 'author': 'John Paul II, 1984', 'quote': '', 'cite': '', 'note': 'Saint John Paul II’s letter on the Christian meaning of suffering, which speaks gratefully of doctors and nurses.'},
  'sources': [SDEN],
  'nameNote': 'Joseph comes from the Hebrew Yosef, “God will add.” Moscati is his family name.'},
 'short': {
  'it': ('San Giuseppe Moscati', 'Il medico dei poveri di Napoli', 'Oggi visita o chiama qualcuno che è malato.', 'Signore, benedici i medici e consola chi soffre. Amen.', 'Fu medico e professore a Napoli.', 'Servizio ai malati'),
  'pt': ('São José Moscati', 'O médico dos pobres de Nápoles', 'Hoje visita ou telefona a alguém que está doente.', 'Senhor, abençoa os médicos e consola quem sofre. Amém.', 'Foi médico e professor em Nápoles.', 'Serviço aos doentes'),
  'fr': ('Saint Joseph Moscati', 'Le médecin des pauvres de Naples', 'Aujourd’hui, visite ou appelle quelqu’un de malade.', 'Seigneur, bénis les médecins et console ceux qui souffrent. Amen.', 'Il fut médecin et professeur à Naples.', 'Service des malades'),
  'de': ('Heiliger Giuseppe Moscati', 'Der Arzt der Armen von Neapel', 'Besuche oder ruf heute jemanden an, der krank ist.', 'Herr, segne die Ärzte und tröste die Leidenden. Amen.', 'Er war Arzt und Professor in Neapel.', 'Dienst an den Kranken'),
  'la': ('Sanctus Iosephus Moscati', 'Medicus pauperum Neapolitanorum', 'Hodie aegrotum visita.', 'Domine, benedic medicis. Amen.', 'Medicus et professor Neapoli.', 'Aegrotis servire')},
 'bookShort': ('Salvifici doloris', 'Ioannes Paulus II'),
 'names': {'la': 'Iosephus Moscati', 'es': 'José Moscati', 'it': 'Giuseppe Moscati', 'pt': 'José Moscati', 'fr': 'Joseph Moscati', 'en': 'Joseph Moscati', 'de': 'Giuseppe Moscati', 'pl': 'Józef Moscati', 'tl': 'Jose Moscati', 'sw': 'Yosefu Moscati'},
 'feast': k('12 de abril', 'April 12', '12 aprile', '12 de abril', '12 avril', '12. April', 'Pridie Idus Apriles'),
 'places': [
  {'lat': 41.1298, 'lon': 14.7826, 'year': '1880', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Benevento, Italia', 'Nace José Moscati.'), ('en', 'Benevento, Italy', 'Joseph Moscati is born.'), ('it', 'Benevento', 'Nasce Giuseppe Moscati.'), ('pt', 'Benevento, Itália', 'Nasce José Moscati.'), ('fr', 'Bénévent', 'Naissance de Joseph Moscati.'), ('de', 'Benevent', 'Geburt.'), ('la', 'Beneventum', 'Nascitur.')]}},
  {'lat': 40.8518, 'lon': 14.2681, 'year': '1927', **{L: {'place': p, 'note': n} for L, p, n in [
    ('es', 'Nápoles, Italia', 'Médico de los pobres en el Hospital de los Incurables.'), ('en', 'Naples, Italy', 'Doctor of the poor at the Hospital of the Incurables.'), ('it', 'Napoli', 'Medico agli Incurabili.'), ('pt', 'Nápoles', 'Médico dos pobres.'), ('fr', 'Naples', 'Médecin des pauvres.'), ('de', 'Neapel', 'Arzt der Armen.'), ('la', 'Neapolis', 'Medicus pauperum.')]}}],
 'hymnsIntro': {'es': {'title': 'La música de San José Moscati', 'lead': '«Beati quorum via», «dichosos los que caminan», sobre el salmo 118 del día, en la música de Charles Villiers Stanford; el «Panis angelicus» de César Franck en la voz del tenor italiano Luciano Pavarotti, para el alimento que perdura, y «Video caelos apertos», el canto gregoriano de San Esteban, protagonista de la primera lectura.'},
                'en': {'title': 'Music for Saint Joseph Moscati', 'lead': '“Beati quorum via,” “blessed are those whose way is blameless,” on the day’s Psalm 119, set by Charles Villiers Stanford; César Franck’s “Panis angelicus” sung by the Italian tenor Luciano Pavarotti, for the food that endures; and “Video caelos apertos,” the Gregorian chant of Saint Stephen, hero of the first reading.'}},
 'hymns': [
  {'title': 'Beati quorum via · Stanford', 'lang': 'la', 'sub': k('Salmo 118,1, de los Tres motetes latinos, op. 38', 'Psalm 119:1, from Three Latin Motets, Op. 38', 'Salmo 119', 'Salmo 119', 'Psaume 119', 'Psalm 119', 'Psalmus CXVIII'),
   'note': k('«Dichosos los que caminan en la ley del Señor»: el salmo de hoy, en seis voces serenas.', '“Blessed are those who walk in the law of the Lord”: today’s psalm, in six serene voices.', '', '', '', '', ''),
   'listen': [listen('John Rutter y The Cambridge Singers', 'choir', 'https://www.youtube.com/watch?v=2biQbSLVu1o')]},
  {'title': 'Panis angelicus · Franck', 'lang': 'la', 'sub': k('Himno de Santo Tomás de Aquino', 'Hymn by Saint Thomas Aquinas', 'Inno di san Tommaso', 'Hino de São Tomás', 'Hymne de saint Thomas', 'Hymnus des hl. Thomas', 'Hymnus'),
   'note': k('«El pan de los ángeles se hace pan de los hombres»: el alimento que perdura para la vida eterna.', '“The bread of angels becomes the bread of men”: the food that endures for eternal life.', '', '', '', '', ''),
   'listen': [listen('Luciano Pavarotti', 'voice', 'https://www.youtube.com/watch?v=Ss_4E90f-iM')]},
  {'title': 'Video caelos apertos', 'lang': 'la', 'sub': k('Canto gregoriano de la fiesta de San Esteban', 'Gregorian chant for the feast of Saint Stephen', 'Canto gregoriano di santo Stefano', 'Canto gregoriano de Santo Estêvão', 'Chant grégorien de saint Étienne', 'Gregorianischer Gesang zum Stephanusfest', 'Communio'),
   'note': k('«Veo los cielos abiertos»: las palabras de Esteban, el diácono lleno de gracia de la primera lectura.', '“I see the heavens opened”: the words of Stephen, the deacon full of grace of the first reading.', '', '', '', '', ''),
   'listen': [listen('Stephan George', 'chant', 'https://www.youtube.com/watch?v=IgE5apvJvtM')]}],
 'playlistLabel': k('San José Moscati: escucha las tres piezas seguidas', 'Saint Joseph Moscati: play all three pieces', 'San Giuseppe Moscati: ascolta tutti i brani', 'São José Moscati: ouve todas as peças', 'Saint Joseph Moscati : écoute les trois pièces', 'Hl. Giuseppe Moscati: alle Stücke anhören', 'S. Iosephus Moscati: omnia audi'),
 'bookDeep': {'links': [SD | {'lang': 'es'}, SDEN | {'lang': 'en'}],
  'es': {'title': 'Salvifici doloris', 'paras': [
   'El 11 de febrero de 1984, fiesta de la Virgen de Lourdes, San Juan Pablo II publicó la carta apostólica Salvifici doloris, sobre el sentido cristiano del sufrimiento humano.',
   'La escribió tres años después del atentado que sufrió en la plaza de San Pedro, y se nota que habla de algo que conocía por dentro.',
   'Empieza reconociendo que el sufrimiento es parte de la vida de todos, en el cuerpo y en el alma, y que el ser humano se pregunta siempre por qué sufre. El libro de Job muestra que el sufrimiento no siempre es un castigo.',
   'La respuesta cristiana está en Cristo: él no explica el sufrimiento desde fuera, sino que lo asume y lo vence por el amor en la cruz y en la Resurrección. Quien sufre unido a él participa de su obra de salvación.',
   'El capítulo más conocido es el del buen samaritano. Buen samaritano es toda persona que se detiene junto al sufrimiento de otra, y el Papa reconoce cuánto de buen samaritano hay en la profesión del médico y de la enfermera.',
   'Ese capítulo describe muy bien la vida de San José Moscati, que veía a Cristo en cada enfermo y hacía de su ciencia un servicio.',
   'El texto está gratis en la página del Vaticano. El capítulo del buen samaritano se lee en diez minutos.']},
  'en': {'title': 'Salvifici doloris', 'paras': [
   'On February 11, 1984, the feast of Our Lady of Lourdes, Saint John Paul II published the apostolic letter Salvifici doloris, on the Christian meaning of human suffering.',
   'He wrote it three years after the attack he suffered in Saint Peter’s Square, and one can tell he speaks of something he knew from within.',
   'It begins by acknowledging that suffering is part of everyone’s life, in body and soul, and that human beings always ask why they suffer. The book of Job shows that suffering is not always a punishment.',
   'The Christian answer is in Christ: he does not explain suffering from outside, but takes it on and overcomes it by love on the cross and in the Resurrection. Whoever suffers united to him shares in his work of salvation.',
   'The best-known chapter is the one on the Good Samaritan. A Good Samaritan is every person who stops beside the suffering of another, and the Pope acknowledges how much of the Good Samaritan there is in the profession of the doctor and the nurse.',
   'That chapter describes very well the life of Saint Joseph Moscati, who saw Christ in every patient and made his science a service.',
   'The text is free on the Vatican website. The chapter on the Good Samaritan takes ten minutes to read.']}}}

if __name__ == '__main__':
    build(D)
