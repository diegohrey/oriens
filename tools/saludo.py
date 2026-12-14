# Uso: python3 tools/saludo.py AAAA-MM-DD  → el saludo del día (JSON)
import json, sys, datetime, os
d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'static', 'saludos.json')))
day = datetime.date.fromisoformat(sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat())
i = (day - datetime.date.fromisoformat(d['start'])).days % len(d['list'])
print(json.dumps(d['list'][i], ensure_ascii=False))
