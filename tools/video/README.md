# Videos de Oriens (amanecer y atardecer)

`python3 tools/video/subs.py config.json` hace el video vertical 1080×1920 con subtítulos al ritmo de la oración (necesita Pillow con raqm y ffmpeg).

config.json:
- kind: "am" (amanecer) o "pm" (atardecer)
- date: "Viernes 1 de enero"; name y title (vacíos en "pm")
- image: imagen cuadrada (1200×1200)
- out: ruta sin extensión, p. ej. video/2027-01-01-santa-maria-madre-de-dios (el atardecer: video/2027-01-01-atardecer)
- lead: 2.5; skip: 0 en "am", 1 en "pm"
- greet: el elemento del día de static/saludos.json; en "where" se añade " · <palabra> = <español>" de content/vocab.json
- prayer: la oración con pausas "/" (breve) y "//" (larga)
- con la voz de Diego: "audio" (wav limpio) y "times" (inicio de cada estrofa, sin la primera si skip=1)

Después: `rm -f video/*_s*.png video/*_base.png`.
Ejemplos: los config de diciembre en tools/make_1224.py y tools/make_1225.py (página) y este README.
