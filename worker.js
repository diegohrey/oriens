// Oculta los días futuros: un día (su ficha, sus datos, su video, su imagen, su audio y todo lo que lo nombra en
// listas, calendario, mapa y sitemap) solo se ve desde las 5:30 a. m. (hora de Bogotá) de su fecha.
// El editor lo ve todo: entra una vez en /editor?clave=… con la clave guardada como secreto EDITOR_KEY en Cloudflare.
import S from './schedule.json';
import { gateText } from './gate.mjs';

const OPEN = '05:30';
const COOKIE = 'oriens_editor';
const MAX_AGE = 180 * 864e2; // 180 días

function nowBogota() {
  const d = new Date(Date.now() - 5 * 3600e3);
  return d.toISOString().slice(0, 10) + ' ' + d.toISOString().slice(11, 16);
}

// La cookie guarda un resumen de la clave, no la clave.
async function editorToken(env) {
  const k = env.EDITOR_KEY;
  if (!k || k.length < 16) return null;
  const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('oriens-editor:' + k));
  return [...new Uint8Array(h)].map(b => b.toString(16).padStart(2, '0')).join('');
}
function same(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let x = 0;
  for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return x === 0;
}
function cookie(req, name) {
  const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]*)'));
  return m ? m[1] : null;
}
function page(status, html, extra = {}) {
  return new Response(`<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Oriens · Editor</title><body style="font:17px/1.5 system-ui,sans-serif;max-width:32rem;margin:3rem auto;padding:0 1rem">${html}</body></html>`,
    { status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', ...extra } });
}

// ¿Esta ruta es de un día que todavía no sale? Devuelve la fecha o null.
function pendingDate(p, now) {
  for (const s of S) {
    if (now >= s.date + ' ' + OPEN) continue;
    if (p.includes('/santos/' + s.slug + '/') || p.startsWith('/video/' + s.date) || p.startsWith('/img/' + s.date) ||
      p.startsWith('/audio/' + s.date) || (p.startsWith('/datos/') && p.endsWith('/' + s.date + '.json'))) return s.date;
  }
  return null;
}

const BANNER = '<div style="position:sticky;top:0;z-index:99;background:#5b2a86;color:#fff;font:14px/1.4 system-ui,sans-serif;padding:.45rem 1rem;text-align:center">Vista de editor: ves también los días que aún no salen. <a href="/editor/salir" style="color:#fff">Salir</a></div>';

export default {
  async fetch(req, env) {
    const u = new URL(req.url), p = decodeURIComponent(u.pathname), now = nowBogota();
    const token = await editorToken(env);

    // Entrar y salir de la vista de editor.
    if (p === '/editor' || p === '/editor/') {
      if (!token) return page(404, '<p>La vista de editor no está activada.</p>');
      const k = u.searchParams.get('clave');
      if (k && same(await editorToken({ EDITOR_KEY: k }) || '', token)) {
        return new Response(null, { status: 303, headers: { location: '/es/santoral/', 'cache-control': 'no-store',
          'set-cookie': `${COOKIE}=${token}; Path=/; Max-Age=${MAX_AGE}; HttpOnly; Secure; SameSite=Lax` } });
      }
      return page(403, '<p>Clave incorrecta.</p>');
    }
    if (p === '/editor/salir') {
      return new Response(null, { status: 303, headers: { location: '/es/', 'cache-control': 'no-store',
        'set-cookie': `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax` } });
    }
    const editor = !!token && same(cookie(req, COOKIE), token);

    if (!editor && pendingDate(p, now)) {
      const nf = await env.ASSETS.fetch(new Request(new URL('/404.html', u)));
      return new Response(nf.body, { status: 404, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
    }

    // Las páginas y el sitemap cambian según el día y según quién mira: se piden enteras (sin 304) y se resuelven aquí.
    const doc = p.endsWith('/') || p.endsWith('.html') || p.endsWith('.xml');
    if (!doc) return env.ASSETS.fetch(req);
    const h = new Headers(req.headers);
    h.delete('if-none-match'); h.delete('if-modified-since');
    const res = await env.ASSETS.fetch(new Request(req.url, { method: req.method, headers: h }));
    const ct = res.headers.get('content-type') || '';
    if (res.status !== 200 || !/html|xml/.test(ct)) return res;
    let text = gateText(await res.text(), d => editor || now >= d + ' ' + OPEN);
    if (editor && ct.includes('html')) text = text.replace(/<body[^>]*>/, m => m + BANNER);
    const out = new Headers(res.headers);
    out.delete('etag'); out.delete('last-modified'); out.delete('content-length');
    out.set('cache-control', editor ? 'private, no-store' : 'public, max-age=0, must-revalidate');
    if (editor) out.set('x-robots-tag', 'noindex');
    return new Response(text, { status: 200, headers: out });
  }
};
