// Prueba worker.js contra dist/ sin Cloudflare: node build.mjs && node tools/test_worker.mjs
// Simula la hora de Bogotá y revisa que el público no vea días futuros y el editor sí.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const DIST = path.join(ROOT, 'dist');
const src = fs.readFileSync(path.join(ROOT, 'worker.js'), 'utf8')
  .replace("import S from './schedule.json';", "import S from './schedule.json' with { type: 'json' };");
const tmp = path.join(ROOT, '.worker-test.mjs');
fs.writeFileSync(tmp, src);
const { default: W } = await import(tmp + '?' + Date.now());
fs.rmSync(tmp);

const TYPES = { '.html': 'text/html; charset=utf-8', '.xml': 'application/xml', '.json': 'application/json', '.jpg': 'image/jpeg' };
const ASSETS = {
  async fetch(req) {
    let p = decodeURIComponent(new URL(req.url).pathname);
    if (p.endsWith('/')) p += 'index.html';
    const f = path.join(DIST, p);
    if (!fs.existsSync(f)) return new Response('no', { status: 404 });
    const body = fs.readFileSync(f), etag = '"' + body.length + '"';
    if (req.headers.get('if-none-match') === etag) return new Response(null, { status: 304, headers: { etag } });
    return new Response(body, { headers: { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream', etag } });
  }
};
const KEY = 'clave-de-prueba-larga-123';
const env = { ASSETS, EDITOR_KEY: KEY };
const realNow = Date.now;
const at = bogota => { const t = Date.parse(bogota + ':00Z') + 5 * 3600e3; Date.now = () => t; };
const get = async (p, headers = {}) => W.fetch(new Request('https://oriens.today' + p, { headers }), env);

const S = JSON.parse(fs.readFileSync(path.join(ROOT, 'schedule.json'), 'utf8'));
assert.ok(S.length > 3, 'schedule.json trae días futuros');
const fut = S[2]; // un día que aún no sale
const before = fut.date + 'T05:29', after = fut.date + 'T05:30';

// 1. Público, antes de la fecha: ficha, datos, calendario y sitemap no lo muestran.
at(before);
assert.equal((await get(`/es/santos/${fut.slug}/`)).status, 404, 'ficha futura oculta');
assert.equal((await get(`/datos/es/${fut.date}.json`)).status, 404, 'datos futuros ocultos');
let cal = await (await get('/es/santoral/')).text();
assert.ok(!cal.includes(`/santos/${fut.slug}/`), 'el calendario no enlaza el día futuro');
assert.ok(!cal.includes('<!--desde:') && !cal.includes('<!--hasta:'), 'no quedan marcas en el HTML público');
assert.ok(cal.includes(`data-date="${fut.date}"`), 'la casilla vacía del día sigue en el calendario');
let sm = await (await get('/sitemap.xml')).text();
assert.ok(!sm.includes(`/santos/${fut.slug}/`), 'el sitemap no lo nombra');
const home = await (await get('/es/')).text();
assert.ok(!home.includes(`"date":"${fut.date}"`), 'la portada no trae sus datos');
const prevDay = S[1];
const prevPage = await get(`/es/santos/${prevDay.slug}/`);
if (prevPage.status === 200) assert.ok(!(await prevPage.text()).includes(`/santos/${fut.slug}/`), '«siguiente» no apunta al día futuro');

// 2. Público, desde las 5:30 de su fecha: todo aparece solo, sin recompilar.
at(after);
assert.equal((await get(`/es/santos/${fut.slug}/`)).status, 200, 'la ficha sale a las 5:30');
assert.equal((await get(`/datos/es/${fut.date}.json`)).status, 200, 'los datos salen a las 5:30');
cal = await (await get('/es/santoral/', { 'if-none-match': '"1"' })).text();
assert.ok(cal.includes(`/santos/${fut.slug}/`), 'el calendario ya lo enlaza');
sm = await (await get('/sitemap.xml')).text();
assert.ok(sm.includes(`/santos/${fut.slug}/`), 'el sitemap ya lo nombra');
const one = cal.match(new RegExp(`data-date="${fut.date}"`, 'g')).length;
assert.equal(one, 1, 'una sola casilla por día');

// 3. Editor: ve todo antes de tiempo; con clave mala no entra.
at(before);
assert.equal((await get('/editor?clave=mala')).status, 403);
const login = await get('/editor?clave=' + encodeURIComponent(KEY));
assert.equal(login.status, 303);
const ck = login.headers.get('set-cookie').split(';')[0];
assert.ok(!ck.includes(KEY), 'la cookie no guarda la clave');
const ed = { cookie: ck };
assert.equal((await get(`/es/santos/${fut.slug}/`, ed)).status, 200, 'el editor ve la ficha futura');
const last = S.at(-1);
const edCal = await get('/es/santoral/', ed);
const edText = await edCal.text();
assert.ok(edText.includes(`/santos/${last.slug}/`), 'el editor ve en el calendario hasta el último día preparado');
assert.ok(edText.includes('Vista de editor'), 'aviso de vista de editor');
assert.equal(edCal.headers.get('cache-control'), 'private, no-store');
assert.equal((await get(`/es/santos/${fut.slug}/`, { cookie: 'oriens_editor=falsa' })).status, 404, 'cookie falsa no sirve');
// Sin secreto configurado, no hay vista de editor.
assert.equal((await W.fetch(new Request('https://oriens.today/editor?clave=' + KEY), { ASSETS })).status, 404);
const out = await get('/editor/salir', ed);
assert.match(out.headers.get('set-cookie'), /Max-Age=0/);

Date.now = realNow;
console.log(`OK: ${fut.date} (${fut.slug}) oculto hasta las 5:30 de su fecha; editor ve hasta ${last.date}.`);
