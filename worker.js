// Oculta los días futuros: una ficha, su video y su imagen solo se ven desde las 5:30 a. m. (hora de Bogotá) de su fecha.
import S from './schedule.json';
const OPEN = '05:30';
function nowBogota() {
  const d = new Date(Date.now() - 5 * 3600e3);
  return d.toISOString().slice(0, 10) + ' ' + d.toISOString().slice(11, 16);
}
export default {
  async fetch(req, env) {
    const u = new URL(req.url), p = decodeURIComponent(u.pathname), now = nowBogota();
    for (const s of S) {
      if (now >= s.date + ' ' + OPEN) continue;
      if (p.includes('/santos/' + s.slug + '/') || p.startsWith('/video/' + s.date) || p.startsWith('/img/' + s.date) || p.startsWith('/audio/' + s.date)) {
        const nf = await env.ASSETS.fetch(new Request(new URL('/404.html', u)));
        return new Response(nf.body, { status: 404, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
      }
    }
    return env.ASSETS.fetch(req);
  }
};
