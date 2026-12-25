# Arma la ficha de un día (content/saints/AAAA-MM-DD-slug.json) con el mismo formato que
# content/saints/2026-12-25-navidad.json, y deja aparte los textos para los docs
# "Oriens — Días preparados 2027" y "Oriens — Oraciones para grabar <mes> <año>".
# Uso: cada tools/make_AAMMDD.py llama a build(D) con un diccionario de datos.
import json, re, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L7 = ['es', 'en', 'it', 'pt', 'fr', 'de', 'la']
OUT = os.path.join(ROOT, 'tools', 'dias')  # textos para los docs (markdown + JSON del video)

IMAGE_NOTE = {
    'es': 'Imagen de referencia; el dibujo de Consuelo llega pronto.',
    'en': 'Reference image; Consuelo’s drawing is coming soon.',
    'it': 'Immagine di riferimento; il disegno di Consuelo arriverà presto.',
    'pt': 'Imagem de referência; o desenho de Consuelo chega em breve.',
    'fr': 'Image de référence ; le dessin de Consuelo arrive bientôt.',
    'de': 'Referenzbild; Consuelos Zeichnung kommt bald.',
    'la': 'Imago ad exemplum; pictura Consuelonis mox veniet.'}
ART_NOTE = 'Dibujado a mano por Consuelo de los Ríos · oriens.today'
KIND = {'choir': ('coro', 'choir', 'coro', 'coro', 'chœur', 'Chor', 'chorus'),
        'chant': ('canto gregoriano', 'Gregorian chant', 'canto gregoriano', 'canto gregoriano', 'chant grégorien', 'Gregorianischer Choral', 'cantus Gregorianus'),
        'polyphony': ('polifonía', 'polyphony', 'polifonia', 'polifonia', 'polyphonie', 'Polyphonie', 'polyphonia'),
        'organ': ('órgano', 'organ', 'organo', 'órgão', 'orgue', 'Orgel', 'organum'),
        'voice': ('voz', 'voice', 'voce', 'voz', 'voix', 'Stimme', 'vox'),
        'eastern': ('canto oriental', 'Eastern chant', 'canto orientale', 'canto oriental', 'chant oriental', 'ostkirchlicher Gesang', 'cantus orientalis'),
        'orchestra': ('coro y orquesta', 'choir and orchestra', 'coro e orchestra', 'coro e orquestra', 'chœur et orchestre', 'Chor und Orchester', 'chorus et orchestra')}


def k(*v):
    return dict(zip(L7, v))


def clean(p):
    """Oración sin las marcas de pausa, para la página."""
    p = p.replace('//', ' ').replace(' / ', ' ').replace('/', ' ')
    return re.sub(r'\s+', ' ', p).strip()


def words(p):
    return len(clean(p).replace('«', ' ').replace('»', ' ').split())


def saludo(date):
    S = json.load(open(os.path.join(ROOT, 'static/saludos.json')))
    V = json.load(open(os.path.join(ROOT, 'content/vocab.json')))
    n = (datetime.date.fromisoformat(date) - datetime.date.fromisoformat(S['start'])).days
    g = S['list'][n % len(S['list'])]
    m = (datetime.date.fromisoformat(date) - datetime.date.fromisoformat(V['start'])).days
    w = V['words'][m % len(V['words'])]
    return g, w


def listen(by, kind, url):
    return {'by': by, 'kind': k(*KIND[kind]), 'url': url}


def build(D):
    P = os.path.join(ROOT, 'content/saints', f"{D['date']}-{D['slug']}.json")
    d = {'date': D['date'], 'slug': D['slug'], 'kind': D['kind'], 'image': f"img/{D['date']}-{D['slug']}.jpg",
         'available': True, 'art': D.get('art', False), 'imageNote': D.get('imageNote', IMAGE_NOTE), 'era': D['era']}
    for L in ('es', 'en'):
        x = D[L]
        d[L] = {'name': x['name'], 'title': x['title'], 'liturgy': x['liturgy'], 'virtue': x['virtue'],
                'gesture': x['gesture'], 'prayer': clean(x['am']) if L == 'es' else x['prayer'],
                'life': x['life'], 'facts': x['facts'], 'book': x['book'], 'sources': x['sources'],
                'nameNote': x['nameNote']}
    for L, (name, title, ges, pr, line, vir) in D['short'].items():
        d[L] = {'name': name, 'title': title, 'liturgy': '', 'virtue': vir, 'gesture': ges, 'prayer': pr,
                'life': [line], 'facts': [], 'book': {'title': D['bookShort'][0], 'author': D['bookShort'][1],
                                                      'quote': '', 'cite': '', 'note': ''},
                'sources': D['es']['sources'][:1], 'nameNote': ''}
    if D.get('namesTitle'):
        d['namesTitle'] = D['namesTitle']
    d['names'] = D['names']
    d['feast'] = D['feast']
    if D.get('places'):
        d['places'] = D['places']
    d['hymnsIntro'] = {L: (D['hymnsIntro'][L] if L in D['hymnsIntro'] else {'title': 'Musica', 'lead': ''}) for L in L7}
    d['hymns'] = D['hymns']
    ids = [re.search(r'v=([\w-]{11})', v['url']).group(1) for h in D['hymns'] for v in h['listen']]
    d['extraPlaylists'] = [{'url': 'https://www.youtube.com/watch_videos?video_ids=' + ','.join(ids),
                            'label': D['playlistLabel']}]
    d['bookDeep'] = D['bookDeep']
    json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
    # comprobaciones
    am, pm = words(D['es']['am']), words(D['es']['pm'])
    assert D['es']['pm'].startswith('Se pone el sol en Bucaramanga.') and clean(D['es']['pm']).endswith('Amén.'), 'pm'
    assert len(D['es']['life']) == 4 and len(D['en']['life']) == 4, 'life'
    assert len(D['es']['facts']) == 3, 'facts'
    assert 6 <= len(D['bookDeep']['es']['paras']) <= 7 and 6 <= len(D['bookDeep']['en']['paras']) <= 7, 'bookDeep'
    assert 3 <= len(ids) <= 5, 'music'
    for L in D['names']:
        pass
    assert set(D['names']) == {'la', 'es', 'it', 'pt', 'fr', 'en', 'de', 'pl', 'tl', 'sw'}
    print(f"{D['date']} {D['slug']}: am {am} palabras, pm {pm} palabras, {len(ids)} piezas")
    if not (110 <= am <= 150) or not (80 <= pm <= 110):
        print('  ¡OJO! largo de oración fuera de rango')
    # textos para los docs
    os.makedirs(OUT, exist_ok=True)
    g, w = saludo(D['date'])
    video = {'date': D['date'], 'name': D['es']['name'], 'title': D['es']['title'], 'greet': g['am'],
             'am': D['es']['am'], 'pm': D['es']['pm'], 'image': d['image'], 'slug': D['slug']}
    json.dump({'video': video, 'saludo': g, 'palabra': w}, open(os.path.join(OUT, f"{D['date']}.json"), 'w'),
              ensure_ascii=False, indent=1)
    return d
