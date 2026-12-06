// Generador del sitio Oriens. Uso:
//   node build.mjs            → dist/ para producción (URLs limpias: /es/santos/x/)
//   node build.mjs --preview  → dist/ con enlaces a index.html (para verlo sin servidor)
import fs from 'node:fs';
import path from 'node:path';
import { T } from './i18n.mjs';
import './assets/sun.js';

const ROOT = path.dirname(new URL(import.meta.url).pathname);
const OUT = path.join(ROOT, 'dist');
const PREVIEW = process.argv.includes('--preview');
const cfg = JSON.parse(fs.readFileSync(path.join(ROOT, 'config.json'), 'utf8'));
const Sun = globalThis.OriensSun;

const esc = (s = '') => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const ymd = s => s.split('-').map(Number);
const saints = fs.readdirSync(path.join(ROOT, 'content/saints')).filter(f => f.endsWith('.json')).sort()
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, 'content/saints', f), 'utf8')));
const hasImg = s => s.image && fs.existsSync(path.join(ROOT, s.image));

function dateLabel(s, L) {
  const [y, m, d] = ymd(s.date);
  const t = new Intl.DateTimeFormat(T[L].locale, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(new Date(Date.UTC(y, m - 1, d)));
  return t.charAt(0).toUpperCase() + t.slice(1).replace(',', '');
}
const sunriseOf = s => { const [y, m, d] = ymd(s.date); return Sun.fmt(Sun.sunrise(y, m, d)); };

// Rutas: cada página conoce su profundidad para armar enlaces relativos (funciona en cualquier host).
const P = {
  home: L => `${L}/`, saint: (L, s) => `${L}/santos/${s.slug}/`, calendar: L => `${L}/santoral/`,
  portraits: L => `${L}/retratos/`, about: L => `${L}/sobre/`
};
function linker(fromPath) {
  const depth = fromPath.split('/').filter(Boolean).length;
  const up = '../'.repeat(depth);
  return to => up + to + (PREVIEW && to.endsWith('/') ? 'index.html' : '');
}
function wa(text) {
  const n = (cfg.whatsapp || '').replace(/\D/g, '');
  return `https://wa.me/${n}?text=${encodeURIComponent(text)}`;
}

function placeholderSvg(L) {
  return `<svg viewBox="0 0 600 600" role="img" aria-label="${esc(T[L].placeholder)}"><rect width="600" height="600" fill="#fffaf2"/>
<g fill="none" stroke="#c9a24f" stroke-width="1.2" opacity=".55">${[90, 140, 190, 240].map(r => `<path d="M${300 - r} 430a${r} ${r} 0 0 1 ${2 * r} 0"/>`).join('')}</g>
<line x1="60" y1="430" x2="540" y2="430" stroke="#c9a24f" stroke-width="1.5"/>
<text x="300" y="490" text-anchor="middle" font-family="EB Garamond, Georgia, serif" font-style="italic" font-size="24" fill="#7a6a5a">${esc(T[L].placeholder)}</text></svg>`;
}
function drawing(s, L, link) {
  const c = s[L];
  return hasImg(s)
    ? `<img src="${link(s.image)}" width="1200" height="1200" alt="${esc(c.name)}, ${esc(T[L].drawingBy)} ${esc(cfg.artist)}">`
    : placeholderSvg(L);
}

function layout({ L, pagePath, title, desc, body, alt }) {
  const link = linker(pagePath), t = T[L];
  const langs = cfg.languages.map(x => x === L
    ? `<span aria-current="true">${x}</span>`
    : `<a href="${link(alt ? alt(x) : P.home(x))}" hreflang="${x}" lang="${x}">${x}</a>`).join('');
  const hreflang = cfg.languages.map(x => `<link rel="alternate" hreflang="${x}" href="${cfg.site}/${alt ? alt(x) : P.home(x)}">`).join('');
  const social = ['instagram', 'facebook', 'tiktok', 'youtube', 'whatsappChannel'].filter(k => cfg[k])
    .map(k => `<a href="${esc(cfg[k])}">${{ instagram: 'Instagram', facebook: 'Facebook', tiktok: 'TikTok', youtube: 'YouTube', whatsappChannel: 'WhatsApp' }[k]}</a>`).join('');
  const navItem = (key, to) => `<a href="${link(to)}"${pagePath === to ? ' aria-current="page"' : ''}>${t.nav[key]}</a>`;
  return `<!DOCTYPE html>
<html lang="${L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${cfg.site}/${pagePath}">${hreflang}
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="${link('assets/favicon.svg')}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap">
<link rel="stylesheet" href="${link('assets/style.css')}">
</head>
<body>
<header class="top">
  <a class="mark" href="${link(P.home(L))}">Oriens<span>${esc(t.tagline)}</span></a>
  <nav class="nav" aria-label="${t.nav.today}">${navItem('calendar', P.calendar(L))}${navItem('portraits', P.portraits(L))}${navItem('about', P.about(L))}</nav>
  <div class="langs" aria-label="Idioma / Language">${langs}</div>
</header>
<main id="main">
${body}
</main>
<footer class="foot">
  <p class="foot-mark">Oriens</p>
  <p>${esc(t.footer)} ${esc(cfg.artist)}.</p>
  <p><a href="${wa(t.wa.portrait.split(',')[0])}">${esc(t.contact)}</a>${social ? ` · ${social}` : ''}</p>
  <p class="quiet">${esc(t.comingLangs)}</p>
</footer>
<script src="${link('assets/sun.js')}"></script>
<script src="${link('assets/app.js')}"></script>
</body>
</html>`;
}

// Bloque principal de un santo: cielo, dibujo saliendo del horizonte, nombre y oración. Sin venta: la compañía va primero.
function saintHero(s, L, link, { headingTag = 'h1', ficha = true } = {}) {
  const c = s[L], t = T[L];
  return `<section class="sky" data-sky data-date="${s.date}">
  <div class="sky-text">
    ${ficha ? `<p class="vow">${esc(t.vow)}</p>` : ''}
    <p class="dateline"><span data-f="date">${esc(dateLabel(s, L))}</span><span data-f="liturgy">${c.liturgy ? `, ${esc(c.liturgy)}` : ''}</span></p>
    <p class="sunline" data-sunline data-at="${sunriseOf(s)}">${esc(t.sunOn(sunriseOf(s)))}</p>
  </div>
  <figure class="drawing" data-f="drawing">${drawing(s, L, link)}</figure>
</section>
<section class="saint band">
  <${headingTag} class="saint-name" data-f="name">${esc(c.name)}</${headingTag}>
  <p class="saint-role" data-f="title">${esc(c.title)}</p>
  <blockquote class="prayer" data-f="prayer"><p>${esc(c.prayer)}</p></blockquote>
  <div class="voice" data-f="voice"${c.audio ? '' : ' hidden'}><audio controls preload="none" aria-label="${esc(t.listen)}" src="${c.audio ? link(c.audio) : ''}"></audio></div>
  ${ficha ? `<div class="actions"><a class="btn btn-line" data-f="link" href="${link(P.saint(L, s))}">${t.readLife}</a></div>` : ''}
</section>`;
}
// Su nombre en las siete lenguas de Oriens.
const NAME_ORDER = ['la', 'es', 'it', 'pt', 'fr', 'en', 'de'];
function nameRows(s, L) {
  return NAME_ORDER.filter(k => s.names?.[k]).map(k => [T[L].langLabels[k], s.names[k]]);
}
function nameBlock(s, L) {
  const rows = nameRows(s, L);
  return `<section class="names band"${rows.length ? '' : ' hidden'} data-f="namesblock">
  <h2>${T[L].nameTitle}</h2>
  <dl class="name-list" data-f="names">${rows.map(([l, n]) => `<div><dt>${esc(l)}</dt><dd>${esc(n)}</dd></div>`).join('')}</dl>
  <p class="quiet" data-f="namenote">${esc(s[L].nameNote || '')}</p>
</section>`;
}
// La obra: al final, en voz baja. Invita a conversar, no muestra precios.
function obraBlock(s, L) {
  const c = s[L], t = T[L];
  return `<section class="obra band">
  <h2>${t.obraTitle}</h2>
  <p data-f="obra">${esc(s.available ? t.obraText(c.name) : t.obraSold(c.name))}</p>
  <a class="obra-link" data-f="obralink" href="${wa(t.wa.obra(c.name))}">${t.obraCta}</a>
</section>`;
}
function todayBlock(s, L) {
  const c = s[L], t = T[L], b = c.book;
  return `<section class="today band">
  <div class="gesture">
    <h2>${t.gesture}</h2>
    <p class="virtue" data-f="virtue">${esc(c.virtue)}</p>
    <p data-f="gesture">${esc(c.gesture)}</p>
  </div>
  <div class="book">
    <h2>${t.book}</h2>
    <p class="book-quote" data-f="quote">${esc(b.quote)}</p>
    <p class="book-ref" data-f="bookref"><cite>${esc(b.title)}</cite>, ${esc(b.author)}. ${esc(b.cite)}.</p>
    <p class="quiet" data-f="booknote">${esc(b.note)}</p>
  </div>
</section>`;
}
function offers(L, link) {
  const t = T[L];
  return `<section class="offers band">
  <a class="offer" href="${link(P.portraits(L))}"><h2>${t.portraitsTitle}</h2><p>${esc(t.portraitsLead)}</p></a>
  <a class="offer" href="${wa(t.wa.novena)}"><h2>${t.novena}</h2><p>${esc(t.novenaText)}</p></a>
</section>`;
}

// Selección del santo vigente en el momento del build (el navegador lo vuelve a decidir al amanecer).
function currentSaint() {
  const n = Sun.now();
  const today = `${n.y}-${String(n.m).padStart(2, '0')}-${String(n.d).padStart(2, '0')}`;
  const past = saints.filter(s => s.date < today || (s.date === today && n.min >= Sun.sunrise(n.y, n.m, n.d)));
  return past.at(-1) || saints[0];
}

function write(rel, html) {
  const file = path.join(OUT, rel.endsWith('/') ? rel + 'index.html' : rel);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, html);
}

fs.rmSync(OUT, { recursive: true, force: true });
fs.cpSync(path.join(ROOT, 'assets'), path.join(OUT, 'assets'), { recursive: true });
if (fs.existsSync(path.join(ROOT, 'img'))) fs.cpSync(path.join(ROOT, 'img'), path.join(OUT, 'img'), { recursive: true });

for (const L of cfg.languages) {
  const t = T[L];
  if (!saints.length) { write(P.home(L), layout({ L, pagePath: P.home(L), title: 'Oriens', desc: t.siteDesc, body: `<section class="band"><p>${t.empty}</p></section>` })); continue; }
  const cur = currentSaint();

  // Inicio: el santo vigente + datos de todos para que el navegador cambie al amanecer sin recompilar.
  {
    const pagePath = P.home(L), link = linker(pagePath);
    const data = saints.map(s => ({
      date: s.date, sunrise: sunriseOf(s), available: s.available, url: link(P.saint(L, s)),
      img: hasImg(s) ? link(s.image) : null, dateLabel: dateLabel(s, L),
      obra: s.available ? t.obraText(s[L].name) : t.obraSold(s[L].name), obralink: wa(t.wa.obra(s[L].name)),
      audio: s[L].audio ? link(s[L].audio) : '', names: nameRows(s, L), namenote: s[L].nameNote || '',
      name: s[L].name, title: s[L].title, liturgy: s[L].liturgy || '', prayer: s[L].prayer,
      virtue: s[L].virtue, gesture: s[L].gesture, quote: s[L].book.quote,
      bookref: `${s[L].book.title}|${s[L].book.author}|${s[L].book.cite}`, booknote: s[L].book.note
    }));
    const body = `${saintHero(cur, L, link)}${todayBlock(cur, L)}${nameBlock(cur, L)}${obraBlock(cur, L)}${offers(L, link)}
<script type="application/json" id="saints">${JSON.stringify(data).replace(/</g, '\\u003c')}</script>
<script type="application/json" id="strings">${JSON.stringify({ sunBefore: t.sunBefore('{h}', '{at}'), sunAfter: t.sunAfter('{at}') })}</script>`;
    write(pagePath, layout({ L, pagePath, title: `Oriens · ${t.tagline}`, desc: t.siteDesc, body, alt: x => P.home(x) }));
  }

  // Ficha de cada santo.
  saints.forEach((s, i) => {
    const pagePath = P.saint(L, s), link = linker(pagePath), c = s[L];
    const prev = saints[i - 1], next = saints[i + 1];
    const body = `${saintHero(s, L, link, { ficha: false })}
<article class="life band">
  <h2>${t.life}</h2>
  ${c.life.map(p => `<p>${esc(p)}</p>`).join('')}
  <h2>${t.facts}</h2>
  <ul class="facts">${c.facts.map(f => `<li>${esc(f)}</li>`).join('')}</ul>
</article>
${todayBlock(s, L)}
${nameBlock(s, L)}
${obraBlock(s, L)}
<section class="band sources">
  <h2>${t.sources}</h2>
  <p>${c.sources.map(x => `<a href="${esc(x.url)}">${esc(x.label)}</a>`).join(', ')}</p>
  <nav class="pager">${prev ? `<a href="${link(P.saint(L, prev))}">${t.prev}: ${esc(prev[L].name)}</a>` : '<span></span>'}${next ? `<a href="${link(P.saint(L, next))}">${t.next}: ${esc(next[L].name)}</a>` : ''}</nav>
</section>`;
    write(pagePath, layout({ L, pagePath, title: `${c.name} · Oriens`, desc: `${c.name}, ${c.title}. ${c.prayer}`, body, alt: x => P.saint(x, s) }));
  });

  // Santoral.
  {
    const pagePath = P.calendar(L), link = linker(pagePath);
    const items = [...saints].reverse().map(s => `<li><a href="${link(P.saint(L, s))}">
      <span class="thumb">${hasImg(s) ? `<img src="${link(s.image)}" alt="" loading="lazy" width="300" height="300">` : placeholderSvg(L)}</span>
      <span class="cal-date">${esc(dateLabel(s, L))}</span><span class="cal-name">${esc(s[L].name)}</span></a></li>`).join('');
    const body = `<section class="band page-head"><h1>${t.calendarTitle}</h1><p class="lead">${esc(t.calendarLead)}</p></section>
<section class="band"><ul class="calendar">${items}</ul></section>`;
    write(pagePath, layout({ L, pagePath, title: `${t.calendarTitle} · Oriens`, desc: t.calendarLead, body, alt: x => P.calendar(x) }));
  }

  // Retratos como santo.
  {
    const pagePath = P.portraits(L), link = linker(pagePath);
    const body = `<section class="band page-head"><h1>${t.portraitsTitle}</h1><p class="lead">${esc(t.portraitsLead)}</p></section>
<section class="band"><ol class="steps">${t.portraitsSteps.map(x => `<li>${esc(x)}</li>`).join('')}</ol>
<p class="price">${esc(cfg.prices.portrait[L])}</p>
<a class="btn btn-sun" href="${wa(t.wa.portrait)}">${t.portraitsCta}</a></section>`;
    write(pagePath, layout({ L, pagePath, title: `${t.portraitsTitle} · Oriens`, desc: t.portraitsLead, body, alt: x => P.portraits(x) }));
  }

  // Quiénes somos.
  {
    const pagePath = P.about(L), link = linker(pagePath);
    const body = `<section class="band page-head"><h1>${t.aboutTitle}</h1></section>
<section class="band prose">${t.aboutText.map(p => `<p>${esc(p)}</p>`).join('')}<p class="quiet">${esc(t.aboutDraft)}</p></section>`;
    write(pagePath, layout({ L, pagePath, title: `${t.aboutTitle} · Oriens`, desc: t.siteDesc, body, alt: x => P.about(x) }));
  }
}

// Raíz: envía a cada visitante a su idioma.
const langsJs = JSON.stringify(cfg.languages);
write('index.html', `<!DOCTYPE html><html lang="${cfg.defaultLanguage}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Oriens</title>
${cfg.languages.map(x => `<link rel="alternate" hreflang="${x}" href="${cfg.site}/${x}/">`).join('')}<link rel="alternate" hreflang="x-default" href="${cfg.site}/${cfg.defaultLanguage}/">
<script>(function(){var L=${langsJs},p=(navigator.languages||[navigator.language||''])
.map(function(x){return x.slice(0,2).toLowerCase()}).filter(function(x){return L.indexOf(x)>-1})[0]||'${cfg.defaultLanguage}';
location.replace(p+'/${PREVIEW ? 'index.html' : ''}')})()</script></head>
<body>${cfg.languages.map(x => `<a href="${x}/${PREVIEW ? 'index.html' : ''}">${T[x].langName}</a>`).join(' · ')}</body></html>`);
write('404.html', layout({ L: cfg.defaultLanguage, pagePath: '404/', title: 'Oriens', desc: T.es.siteDesc,
  body: `<section class="band page-head"><h1>${T.es.notFound}</h1><p><a class="btn btn-sun" href="../es/">${T.es.backHome}</a></p></section>` }));
write('robots.txt', `User-agent: *\nAllow: /\nSitemap: ${cfg.site}/sitemap.xml\n`);
const urls = cfg.languages.flatMap(L => [P.home(L), P.calendar(L), P.portraits(L), P.about(L), ...saints.map(s => P.saint(L, s))]);
write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map(u => `<url><loc>${cfg.site}/${u}</loc></url>`).join('\n')}\n</urlset>\n`);

if (!cfg.whatsapp) console.warn('Aviso: config.json → whatsapp está vacío; los botones abren WhatsApp sin número.');
console.log(`Listo: ${saints.length} santo(s), idiomas ${cfg.languages.join(', ')} → ${OUT}${PREVIEW ? ' (vista previa)' : ''}`);
