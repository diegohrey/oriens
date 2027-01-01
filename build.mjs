// Generador del sitio Oriens. Uso:
//   node build.mjs            → dist/ para producción (URLs limpias: /es/santos/x/)
//   node build.mjs --preview  → dist/ con enlaces a index.html (para verlo sin servidor)
import fs from 'node:fs';
import path from 'node:path';
import { T } from './i18n.mjs';
import { EXTRA } from './i18n_more.mjs';
import './assets/sun.js';
import { dayOf, litDay, edition } from './liturgy.mjs';
import { LT, icon } from './liturgy-i18n.mjs';
import { gateText } from './gate.mjs';

const ROOT = path.dirname(new URL(import.meta.url).pathname);
const OUT = path.join(ROOT, 'dist');
const PREVIEW = process.argv.includes('--preview');
const cfg = JSON.parse(fs.readFileSync(path.join(ROOT, 'config.json'), 'utf8'));
const Sun = globalThis.OriensSun;
const GEO = JSON.parse(fs.readFileSync(path.join(ROOT, 'geo/world.json'), 'utf8'));
const WORLD = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/world.json'), 'utf8'));
// Saludo del día en una lengua distinta cada día (static/saludos.json).
const NOVENA = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/novena.json'), 'utf8'));
// Traducciones de la novena: content/novena-i18n/<idioma>.json, con la misma forma que novena.json más «ui».
const NOVENA_ES_UI = { title: 'Novena de Aguinaldos', lead: 'Del 16 al 24 de diciembre, cada noche a las 7, rezamos juntos desde Bucaramanga. Reúne a los tuyos, enciende una vela junto al pesebre y sigue el orden de abajo.', desc: 'La Novena de Aguinaldos completa, del 16 al 24 de diciembre: oraciones, consideración de cada día, gozos y villancicos.', tabs: 'Días de la novena', day: 'Día', order: ['En el nombre del Padre, y del Hijo, y del Espíritu Santo. Amén.', 'Oración para todos los días', 'Consideración del día', 'Oración a la Santísima Virgen', 'Oración a san José', 'Gozos', 'Oración al Niño Jesús', 'Villancicos'], consideration: 'Consideración del día', considerationNote: 'Se abre sola la del día de hoy. Toca otro día para leerlo.', villancicos: 'Villancicos', villancicosText: 'Tutaina, Los peces en el río, A la nanita nana, Antón tiruriruriru, El burrito sabanero, Noche de paz… Al final de cada noche se cantan los villancicos de siempre.', heroLink: 'Novena de Aguinaldos · día {n} · 7:00 p. m.', refrainShort: 'Dulce Jesús mío…' };
const NOVENAS = { es: { ...JSON.parse(fs.readFileSync(path.join(ROOT, 'content/novena.json'), 'utf8')), ui: NOVENA_ES_UI } };
for (const f of fs.existsSync(path.join(ROOT, 'content/novena-i18n')) ? fs.readdirSync(path.join(ROOT, 'content/novena-i18n')) : []) {
  if (!f.endsWith('.json')) continue;
  const x = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/novena-i18n', f), 'utf8'));
  x.days = x.days.map((d, i) => ({ ...d, n: NOVENAS.es.days[i].n, date: NOVENAS.es.days[i].date }));
  NOVENAS[f.replace('.json', '')] = { playlist: NOVENAS.es.playlist, ...x };
}
const novenaOf = L => NOVENAS[L] || NOVENAS.es;
const novenaPath = L => `${NOVENAS[L] ? L : 'es'}/novena/`;
const SALUDOS = JSON.parse(fs.readFileSync(path.join(ROOT, 'static/saludos.json'), 'utf8'));
function saludo(date) {
  const n = Math.round((Date.parse(date) - Date.parse(SALUDOS.start)) / 864e5);
  const l = SALUDOS.list; return n < 0 ? null : l[n % l.length];
}
// Palabra del día: va con el saludo; la palabra i se dice en la lengua del saludo i (content/vocab.json).
const VOCAB = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/vocab.json'), 'utf8'));
function palabra(date) {
  const n = Math.round((Date.parse(date) - Date.parse(VOCAB.start)) / 864e5);
  if (n < 0) return null;
  const w = VOCAB.words[n % VOCAB.words.length], g = saludo(date);
  return { w, g, word: w.day || w[g.code], pron: w.pron };
}

const esc = (s = '') => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const ymd = s => s.split('-').map(Number);
const saints = fs.readdirSync(path.join(ROOT, 'content/saints')).filter(f => f.endsWith('.json')).sort()
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, 'content/saints', f), 'utf8')));
// La música de cada día (content/music.json, por fecha) entra en la ficha que no trae la suya.
const MUSIC_FILE = path.join(ROOT, 'content/music.json');
const MUSIC = fs.existsSync(MUSIC_FILE) ? JSON.parse(fs.readFileSync(MUSIC_FILE, 'utf8')) : {};
for (const s of saints) if (!s.hymns?.length && MUSIC[s.date]?.length) s.hymns = MUSIC[s.date];
// Polaco, tagalo y suajili: lo traducido viene de content/saints-extra-langs.json;
// lo que aún no está traducido se muestra en inglés con un aviso (s._fb[L]).
const XL_FILE = path.join(ROOT, 'content/saints-extra-langs.json');
const XL = fs.existsSync(XL_FILE) ? JSON.parse(fs.readFileSync(XL_FILE, 'utf8')) : {};
const isLangDict = o => o && typeof o === 'object' && !Array.isArray(o) && 'en' in o && ('es' in o || 'de' in o);
function fillLangs(o, skip = new Set(['bookDeep'])) {
  if (Array.isArray(o)) { o.forEach(x => fillLangs(x, skip)); return o; }
  if (!o || typeof o !== 'object') return o;
  if (isLangDict(o)) for (const L of EXTRA) if (!(L in o)) o[L] = o.en;
  for (const [k, v] of Object.entries(o)) if (!skip.has(k) && !EXTRA.includes(k)) fillLangs(v, skip);
  return o;
}
for (const s of saints) {
  s._fb = {};
  for (const L of EXTRA) {
    const x = XL[s.slug]?.[L] || {};
    s[L] = { ...s.en, ...x, book: { ...s.en.book, ...(x.book || {}) } };
    if (!x.life) s._fb[L] = true;
  }
  fillLangs(s);
}
fillLangs(MUSIC);
// "art": false en el JSON = día sin dibujo de Consuelo: no se muestra nada sobre la obra ni su autoría.
const noArt = s => s.art === false;
const hasImg = s => s.image && fs.existsSync(path.join(ROOT, s.image));

const ROMAN = n => [['XXX', 30], ['XX', 20], ['X', 10], ['IX', 9], ['V', 5], ['IV', 4], ['I', 1]].reduce((a, [r, v]) => { while (n >= v) { a += r; n -= v; } return a; }, '');
const LA_DAYS = ['Dominica', 'Feria secunda', 'Feria tertia', 'Feria quarta', 'Feria quinta', 'Feria sexta', 'Sabbatum'];
const LA_MONTHS = ['Ianuarii', 'Februarii', 'Martii', 'Aprilis', 'Maii', 'Iunii', 'Iulii', 'Augusti', 'Septembris', 'Octobris', 'Novembris', 'Decembris'];
function dateLabel(s, L) {
  const [y, m, d] = ymd(s.date);
  if (L === 'la') return `${LA_DAYS[new Date(Date.UTC(y, m - 1, d)).getUTCDay()]}, die ${ROMAN(d)} ${LA_MONTHS[m - 1]}`;
  const t = new Intl.DateTimeFormat(T[L].locale, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(new Date(Date.UTC(y, m - 1, d)));
  return t.charAt(0).toUpperCase() + t.slice(1).replace(',', '');
}
const sunriseOf = s => { const [y, m, d] = ymd(s.date); return Sun.fmt(Sun.sunrise(y, m, d)); };
const sunsetOf = s => { const [y, m, d] = ymd(s.date); return Sun.fmt(Sun.sunset(y, m, d)); };
// ——— Año litúrgico y numeración del diario ———
// Cada edición lleva su número desde el n.º 1 (config.json → editionStart) y el año cambia en cada aniversario.
const editionLabel = (date, L) => { const e = edition(date, cfg.editionStart); return e ? LT[L].edition(e.year, e.n) : ''; };
const editionNum = (date, L) => { const e = edition(date, cfg.editionStart); return e ? LT[L].num(e.n) : ''; };
// Qué se celebra ese día: el domingo o la fiesta del calendario, o el santo si su rango tiene precedencia.
function litOf(date, L, saint) {
  const d = dayOf(date, saint), lt = LT[L], season = lt.seasons[d.season];
  let label, full = false;
  if (d.winner === 'saint') label = lt.ranks[d.rankKey];
  else if (d.key) { label = lt.days[d.key]; full = d.key !== 'christmasOctave'; }
  else if (d.sunday && ['advent', 'lent', 'easter', 'ordinary'].includes(d.season)) {
    label = lt.sunday(d.week, d.season) + (d.color === 'rose' ? (d.season === 'advent' ? ' · Gaudete' : ' · Laetare') : ''); full = true;
  } else if (d.season === 'lent' && d.week === 0) label = lt.afterAsh;
  else if (d.week && d.season !== 'christmas') label = lt.week(d.week);
  const sym = d.key === 'pentecost' ? 'pentecost' : d.season;
  return { ...d, season: d.season, seasonName: season, label: label || '', text: full ? label : [season, label].filter(Boolean).join(' · '),
    sym, colorName: lt.colors[d.color]?.name || '', special: full };
}
function litLine(date, L, saint) {
  const x = litOf(date, L, saint);
  return `${icon(x.sym)}<span class="lit-text">${esc(x.text)}</span><span class="lit-color"><span class="lit-dot lc-${x.color}" aria-hidden="true"></span>${esc(LT[L].colorWord)} ${esc(x.colorName)}</span>`;
}


// Rutas: cada página conoce su profundidad para armar enlaces relativos (funciona en cualquier host).
const P = {
  home: L => `${L}/`, saint: (L, s) => `${L}/santos/${s.slug}/`, calendar: L => `${L}/santoral/`,
  portraits: L => `${L}/retratos/`, about: L => `${L}/sobre/`,
  world: L => `${L}/${{ es: 'mundo', pt: 'mundo', it: 'mondo', fr: 'monde', de: 'welt', la: 'orbis', pl: 'swiat', tl: 'mundo', sw: 'dunia' }[L] || 'world'}/`
};
function linker(fromPath) {
  const depth = fromPath.split('/').filter(Boolean).length;
  const up = '../'.repeat(depth);
  return to => up + to + (PREVIEW && to.endsWith('/') ? 'index.html' : '');
}
function helpLang(L, extra = '') {
  const h = T[L].helpLang; return h ? `<p class="help-lang quiet">🙏 ${esc(h.text)} <a href="${wa(h.msg + extra)}" rel="noopener">${esc(h.cta)}</a></p>` : '';
}
function wa(text) {
  const n = (cfg.whatsapp || '').replace(/\D/g, '');
  return `https://wa.me/${n}?text=${encodeURIComponent(text)}`;
}

function placeholderSvg(L, plain = false) {
  return `<svg viewBox="0 0 600 600" ${plain ? 'aria-hidden="true"' : `role="img" aria-label="${esc(T[L].placeholder)}"`}><rect width="600" height="600" fill="#fffaf2"/>
<g fill="none" stroke="#c9a24f" stroke-width="1.2" opacity=".55">${[90, 140, 190, 240].map(r => `<path d="M${300 - r} 430a${r} ${r} 0 0 1 ${2 * r} 0"/>`).join('')}</g>
<line x1="60" y1="430" x2="540" y2="430" stroke="#c9a24f" stroke-width="1.5"/>
${plain ? '' : `<text x="300" y="490" text-anchor="middle" font-family="EB Garamond, Georgia, serif" font-style="italic" font-size="24" fill="#7a6a5a">${esc(T[L].placeholder)}</text>`}</svg>`;
}
function drawing(s, L, link) {
  const c = s[L];
  return hasImg(s)
    ? `<img src="${link(s.image)}" width="1200" height="1200" alt="${esc(c.name)}${noArt(s) ? '' : `, ${esc(T[L].drawingBy)} ${esc(cfg.artist)}`}">`
    : placeholderSvg(L, noArt(s));
}
// "imageNote": aviso visible bajo la imagen (p. ej. imagen de referencia mientras llega el dibujo de Consuelo).
const imageNote = (s, L) => s.imageNote?.[L] ? `<p class="quiet img-note">${esc(s.imageNote[L])}</p>` : '';

function layout({ L, pagePath, title, desc, body, alt, art = true }) {
  const link = linker(pagePath), t = T[L];
  // Selector de idioma: una lista desplegable con el nombre completo de cada idioma, en su propia lengua.
  const langs = `<select class="lang-select" aria-label="Idioma / Language" onchange="location.href=this.value">${cfg.languages.map(x =>
    `<option value="${link(alt ? alt(x) : P.home(x))}" lang="${x}"${x === L ? ' selected' : ''}>${esc(T[x].langName)}</option>`).join('')}</select>`;
  const hreflang = cfg.languages.map(x => `<link rel="alternate" hreflang="${x}" href="${cfg.site}/${alt ? alt(x) : P.home(x)}">`).join('');
  const social = ['instagram', 'facebook', 'tiktok', 'youtube', 'x', 'whatsappChannel'].filter(k => cfg[k])
    .map(k => `<a href="${esc(cfg[k])}">${{ instagram: 'Instagram', facebook: 'Facebook', tiktok: 'TikTok', youtube: 'YouTube', x: 'X', whatsappChannel: 'WhatsApp' }[k]}</a>`).join('');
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
  <nav class="nav" aria-label="${t.nav.today}">${navItem('calendar', P.calendar(L))}${navItem('world', P.world(L))}${navItem('portraits', P.portraits(L))}${navItem('about', P.about(L))}</nav>
  <div class="langs">${langs}</div>
</header>
<main id="main">
${body}
</main>
<footer class="foot">
  <p class="foot-mark">Oriens</p>
  ${cfg.kofi ? `<p class="support"><a class="btn btn-sun" href="${esc(cfg.kofi)}" rel="noopener">${esc(t.support)}</a></p>${art ? `<p class="quiet support-text" data-art>${esc(t.supportText)}</p>` : ''}` : ''}
  <p>${esc(t.footer)}</p>
  ${art ? `<p class="quiet" data-art>${esc(t.footerArt)}</p>` : ''}
  <p><a href="${wa(t.wa.portrait.split(',')[0])}">${esc(t.contact)}</a>${social ? ` · ${social}` : ''}</p>
  <p class="memoriam">In memoriam: María del Carmen Rodríguez de Rey (27 de diciembre de 1931 – 13 de diciembre de 2023)</p>
</footer>
<script src="${link('assets/sun.js')}"></script>
<script src="${link('assets/app.js')}"></script>
</body>
</html>`;
}

// Fiestas, misterios y apariciones (Inmaculada, Guadalupe, Loreto…): no tienen «vida», sino «historia».
const isMystery = s => s.kind === 'feast';
const readLabel = (s, t) => isMystery(s) ? t.readStory : t.readLife;

// Saludo y palabra del día: un recuadro legible sobre el cielo, con su significado y la invitación a corregir.
function helloBlock(s, L, link) {
  const g = saludo(s.date), p = palabra(s.date), t = T[L], h = t.helpLang;
  if (!g && !p) return '';
  const meaning = g ? (L === 'es' ? `«Buenos días» en ${g.es}${g.where ? ' · ' + g.where : ''}` : L === 'en' ? `“Good morning” in ${g.lang}${g.where ? ' · ' + g.where : ''}` : g.lang) : '';
  const gl = `<p class="hello-greet"><span class="hello-label">${esc(t.greetingLabel)}</span><strong lang="${g.code}">${esc(g.am)}</strong><span class="hello-meaning">${esc(meaning)}</span></p>`;
  let wl = '';
  if (p) {
    const tr = p.w[L] || p.w.en, root = L === 'es' ? (p.w.root ? 'viene del ' + [p.w.root, p.w.mean].filter(Boolean).join(', ') : p.w.mean || '') : L === 'en' ? p.w.mean_en : '';
    wl = `<p class="hello-word"><span class="hello-label">${esc(t.wotdLabel)}</span><strong lang="${p.g.code}">${esc(p.word)}</strong>${p.pron && p.g.code !== L ? ` <span class="pron">(${esc(p.pron)})</span>` : ''}${tr && tr !== p.word ? ` <span class="eq">= ${esc(tr)}</span>` : ''}${root ? `<span class="hello-root">${esc(root.charAt(0).toUpperCase() + root.slice(1))}</span>` : ''}</p>`;
  }
  const links = `<p class="hello-links"><a href="${link('es/dios-en-idiomas/')}">${esc(t.wotdPlay)} →</a>${h && p ? `<br>🙏 ${esc(h.text)} <a href="${wa(h.msg + `${p.g.lang}: ${p.g.am} / ${p.word} — `)}" rel="noopener">${esc(h.cta)}</a>` : ''}</p>`;
  return `<div class="hello">${gl}${wl}${links}</div>`;
}

// Bloque principal de un santo: cielo, dibujo saliendo del horizonte, nombre y oración. Sin venta: la compañía va primero.
function saintHero(s, L, link, { headingTag = 'h1', ficha = true } = {}) {
  const c = s[L], t = T[L];
  return `<section class="sky" data-sky data-date="${s.date}">
  <div class="sky-text">
    <p class="masthead" data-f="edition">${esc(editionLabel(s.date, L))}</p>
    ${ficha ? `<p class="vow">${esc(t.vow)}</p>` : ''}
    ${helloBlock(s, L, link)}
    ${(d => d ? `<p class="novena-link"><a href="${link(novenaPath(L))}#dia-${d.n}">🕯️ ${esc(novenaOf(L).ui.heroLink.replace('{n}', d.n))}</a></p>` : '')(NOVENA.days.find(d => d.date === s.date))}
    <p class="dateline"><span data-f="date">${esc(dateLabel(s, L))}</span></p>
    <p class="litline" data-f="lit">${litLine(s.date, L, s)}</p>
    <p class="sunline" data-sunline data-at="${sunriseOf(s)}">${esc(t.sunOn(sunriseOf(s)))}</p>
    <p class="duskline" data-f="dusk">${esc(t.duskOn(sunsetOf(s)))}</p>
  </div>
  <figure class="drawing" data-f="drawing">${drawing(s, L, link)}${imageNote(s, L)}</figure>
</section>
<section class="saint band">
  <${headingTag} class="saint-name" data-f="name">${esc(c.name)}</${headingTag}>
  <p class="saint-role" data-f="title">${esc(c.title)}</p>
  <blockquote class="prayer" data-f="prayer"><p>${esc(c.prayer)}</p></blockquote>
  <div class="voice" data-f="voice"${c.audio ? '' : ' hidden'}><audio controls preload="none" aria-label="${esc(t.listen)}" src="${c.audio ? link(c.audio) : ''}"></audio></div>
  ${ficha ? `<div class="actions"><a class="btn btn-line" data-f="link" href="${link(P.saint(L, s))}">${readLabel(s, t)}</a></div>` : ''}
</section>`;
}
// Su nombre en las siete lenguas de Oriens.
const NAME_ORDER = ['la', 'es', 'it', 'pt', 'fr', 'en', 'de', 'pl', 'tl', 'sw'];
function nameRows(s, L) {
  return NAME_ORDER.filter(k => s.names?.[k]).map(k => [T[L].langLabels[k], s.names[k]]);
}
function nameBlock(s, L, { story = false } = {}) {
  const rows = nameRows(s, L), t = T[L], st = story && s.nameStory?.[L];
  return `<section class="names band"${rows.length ? '' : ' hidden'} data-f="namesblock">
  <h2>${s.namesTitle?.[L] || T[L].nameTitle}</h2>
  <dl class="name-list" data-f="names">${rows.map(([l, n]) => `<div><dt>${esc(l)}</dt><dd>${esc(n)}</dd></div>`).join('')}</dl>
  ${st ? `<div class="name-story"><h3>${t.nameStoryTitle}</h3>${st.map(p => `<p>${esc(p)}</p>`).join('')}
    ${s.feast?.[L] ? `<p><strong>${t.feastLabel}:</strong> ${esc(s.feast[L])}</p>` : ''}
    ${s.nameSources?.length ? `<p class="quiet">${t.nameSourcesLabel}: ${s.nameSources.map(x => `<a href="${esc(x.url)}">${esc(x.label)}</a>`).join(', ')}</p>` : ''}</div>`
    : `<p class="quiet" data-f="namenote">${esc(s[L].nameNote || '')}</p>`}
  ${helpLang(L, `${s.names?.[L] || s.slug} — `)}
</section>`;
}
// La obra: al final, en voz baja. Invita a conversar, no muestra precios.
// Himnos (o textos de la tradición) de un santo: original en latín, traducción y grabaciones recomendadas.
function hymnBlock(s, L) {
  if (!s.hymns?.length) return '';
  const t = T[L], br = x => esc(x).replace(/\n/g, '<br>');
  return `<section class="hymns band"><h2>${esc(s.hymnsIntro?.[L]?.title || t.hymnsTitle)}</h2><p class="lead">${esc(s.hymnsIntro?.[L]?.lead || t.hymnsLead)}</p>
${s.playlist ? `<p><a class="playlist-link" href="https://www.youtube.com/playlist?list=${esc(s.playlist.id)}" rel="noopener">▶ ${esc(s.playlist.label[L])}</a></p>` : ''}
${(s.extraPlaylists||[]).map(x => `<p><a class="playlist-link" href="${esc(x.url)}" rel="noopener">▶ ${esc(x.label[L]||x.label.es)}</a></p>`).join('')}
${s.hymns.map(h => `<article class="hymn">
  <h3 lang="${h.lang || 'la'}">${esc(h.title)}</h3><p class="hymn-sub">${esc(h.sub[L])}</p><p>${esc(h.note[L])}</p>
  ${h.latin ? `<div class="hymn-text${L === (h.lang || 'la') ? ' solo' : ''}">${h.latin.map((st, i) => `<p class="la" lang="${h.lang || 'la'}">${br(st)}</p>${L === (h.lang || 'la') ? '' : `<p class="tr">${br(h.tr[L][i])}</p>`}`).join('')}</div>` : ''}
  ${h.listen?.length ? `<div class="videos">${h.listen.map(v => { const id = v.embed !== false && (v.url.match(/[?&]v=([\w-]{11})/) || [])[1]; // embed: false = el dueño no permite verlo fuera de YouTube
    return id ? `<figure class="video"><button type="button" class="yt" data-yt="${id}" aria-label="${esc(t.listenTo)}: ${esc(h.title)}, ${esc(v.by)}">
      <img src="https://i.ytimg.com/vi/${id}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="play" aria-hidden="true"></span></button>
      <figcaption>${esc(v.by)} <span class="quiet">${esc(v.kind[L])}</span> <a class="quiet" href="${esc(v.url)}" rel="noopener">YouTube</a></figcaption></figure>`
      : `<p class="listen"><a href="${esc(v.url)}" rel="noopener">${esc(v.by)}</a></p>`; }).join('')}</div>` : ''}
</article>`).join('')}
</section>`;
}

// El libro del día, a fondo: contexto, qué leer hoy y dónde leerlo gratis (solo en la ficha del santo).
const LANG_NAME = { es: 'ES', en: 'EN', it: 'IT', pt: 'PT', fr: 'FR', de: 'DE', la: 'LA' };
// Audiolibros del libro del día: el de la lengua de la página, en reproductor liviano; los demás, enlazados.
function audioBook(list = [], L) {
  if (!list.length) return '';
  const t = T[L], own = list.find(a => a.lang === L && a.yt);
  const fig = own ? `<figure class="video"><button type="button" class="yt" data-yt="${own.yt}" aria-label="${esc(own.label)}"><img src="https://i.ytimg.com/vi/${own.yt}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="play"></span></button><figcaption>${esc(own.label)} <a class="quiet" href="${esc(own.url)}">YouTube</a></figcaption></figure>` : '';
  return `<h3>${t.listenBook}</h3>${fig}<ul class="read-links">${list.filter(a => a !== own).map(a => `<li><a href="${esc(a.url)}" hreflang="${a.lang}">${esc(a.label)}</a> <span class="quiet">${t.audiobook} · ${LANG_NAME[a.lang] || ''}</span></li>`).join('')}</ul>${(cfg.readingLists || []).length ? `<p class="quiet">${esc(t.readingLists.lead)}: ${cfg.readingLists.map(r => `<a href="https://www.youtube.com/playlist?list=${r.id}">${esc(t.readingLists[r.key])}</a>`).join(' · ')}</p>` : ''}`;
}

function bookDeepBlock(s, L) {
  const d = s.bookDeep; if (!d) return '';
  const t = T[L], c = d[L], links = d.links || [];
  if (!c && !links.length && !d.audio) return '';
  return `<section class="band book-deep">
  <h2>${esc(c?.title || t.bookDeepTitle)}</h2>
  ${c ? c.paras.map(p => `<p>${esc(p)}</p>`).join('') : `<p class="quiet">${esc(s[L].book.note)}</p>`}
  ${audioBook(d.audio, L)}
  ${links.length ? `<h3>${t.whereRead}</h3><ul class="read-links">${links.map(x => `<li><a href="${esc(x.url)}" hreflang="${x.lang}">${esc(x.label)}</a> <span class="quiet">${LANG_NAME[x.lang] || ''}</span></li>`).join('')}</ul>` : ''}
</section>`;
}

// Las listas de YouTube de Oriens: miniaturas livianas que enlazan a cada lista.
function musicBlock(L) {
  const m = T[L].music, lists = cfg.playlists || [];
  if (!lists.length) return '';
  return `<section class="band music">
  <h2>${esc(m.title)}</h2><p class="lead">${esc(m.lead)}</p>
  <ul class="playlists">${lists.map(p => `<li><a href="https://www.youtube.com/playlist?list=${p.id}" rel="noopener">
    <img src="https://i.ytimg.com/vi/${p.thumb}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="pl-name">${esc(m.names[p.key])}</span></a></li>`).join('')}</ul>
  <p class="quiet">${esc(m.cta)}</p>
</section>`;
}

function obraBlock(s, L) {
  const c = s[L], t = T[L];
  return `<section class="obra band" data-art>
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
  return `<section class="offers band" data-art>
  <a class="offer" href="${link(P.portraits(L))}"><h2>${t.portraitsTitle}</h2><p>${esc(t.portraitsLead)}</p></a>
  <a class="offer" href="${wa(t.wa.novena)}"><h2>${t.novena}</h2><p>${esc(t.novenaText)}</p></a>
</section>`;
}


// ——— Mundo católico ———
// Proyección Natural Earth (la misma fórmula de d3-geo con la escala de geo/world.json), para ubicar los lugares al compilar.
function project([lon, lat]) {
  const l = lon * Math.PI / 180, f = lat * Math.PI / 180, f2 = f * f, f4 = f2 * f2;
  const x = l * (0.8707 - 0.131979 * f2 + f4 * (-0.013791 + f4 * (0.003971 * f2 - 0.001529 * f4)));
  const y = f * (1.007226 + f2 * (0.015085 + f4 * (-0.044475 + 0.028874 * f2 - 0.005916 * f4)));
  return [GEO.translate[0] + GEO.scale * x, GEO.translate[1] - GEO.scale * y];
}
// Camino por el círculo máximo entre dos lugares: así se ven las rutas reales sobre la esfera.
function arc(a, b, n = 24) {
  const r = Math.PI / 180, v = ([lon, lat]) => [Math.cos(lat * r) * Math.cos(lon * r), Math.cos(lat * r) * Math.sin(lon * r), Math.sin(lat * r)];
  const A = v(a), B = v(b), d = Math.acos(Math.min(1, A[0] * B[0] + A[1] * B[1] + A[2] * B[2]));
  if (d < 1e-6) return [a, b];
  return Array.from({ length: n + 1 }, (_, i) => {
    const t = i / n, ka = Math.sin((1 - t) * d) / Math.sin(d), kb = Math.sin(t * d) / Math.sin(d);
    const x = ka * A[0] + kb * B[0], y = ka * A[1] + kb * B[1], z = ka * A[2] + kb * B[2];
    return [Math.atan2(y, x) / r, Math.atan2(z, Math.hypot(x, y)) / r];
  });
}
const pt = p => project([p.lon, p.lat]).map(n => n.toFixed(1));
function routeD(places) {
  const pts = places.slice(1).flatMap((p, i) => arc([places[i].lon, places[i].lat], [p.lon, p.lat]).slice(i ? 1 : 0));
  return pts.length ? 'M' + pts.map(q => project(q).map(n => n.toFixed(1)).join(',')).join('L') : '';
}
// Luces de Navidad a lo largo del camino de un santo: bombillos repartidos sobre la ruta proyectada.
const XMAS = ['#ff5a4f', '#ffd84d', '#4fdc84', '#5cb8ff', '#fff1c1'];
function bulbs(places, k) {
  const q = places.length > 1
    ? places.slice(1).flatMap((p, i) => arc([places[i].lon, places[i].lat], [p.lon, p.lat]).slice(i ? 1 : 0)).map(project)
    : [project([places[0].lon, places[0].lat])];
  const seg = q.slice(1).map((b, i) => Math.hypot(b[0] - q[i][0], b[1] - q[i][1])), len = seg.reduce((a, b) => a + b, 0);
  const sp = Math.max(11 / k, len / 70), out = [q[0]];
  for (let d = sp, i = 0, acc = 0; d < len; d += sp) {
    while (acc + seg[i] < d) acc += seg[i++];
    const t = (d - acc) / seg[i]; out.push([q[i][0] + t * (q[i + 1][0] - q[i][0]), q[i][1] + t * (q[i + 1][1] - q[i][1])]);
  }
  if (len > sp / 2) out.push(q.at(-1));
  return { n: out.length, svg: out.map(([x, y], j) => `<circle class="bulb" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(2.4 / k).toFixed(2)}" style="--j:${j};--tw:${((j * 37) % 11) / 10}s;fill:${XMAS[j % 5]}"/>`).join('') };
}
// Recuadro de detalle (Mediterráneo y Asia Menor), en las mismas coordenadas del mapa grande.
const DETAIL = (() => {
  const c = [[-6, 31], [38, 31], [-6, 51.5], [38, 51.5], [16, 51.5], [16, 31]].map(project);
  const x0 = Math.min(...c.map(p => p[0])), x1 = Math.max(...c.map(p => p[0])), y0 = Math.min(...c.map(p => p[1])), y1 = Math.max(...c.map(p => p[1]));
  return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
})();
const inDetail = p => { const [x, y] = project([p.lon, p.lat]); return x >= DETAIL.x && x <= DETAIL.x + DETAIL.w && y >= DETAIL.y && y <= DETAIL.y + DETAIL.h; };

// Épocas de la historia de la Iglesia, para colorear el camino de los santos.
const ERAS = [
  { k: 'biblica', to: 100, color: '#e8b46a', range: '– 100' },
  { k: 'antigua', to: 590, color: '#ff7a66', range: '100–590' },
  { k: 'media', to: 1517, color: '#6fd3a8', range: '590–1517' },
  { k: 'moderna', to: 1789, color: '#b9a2ff', range: '1517–1789' },
  { k: 'contemporanea', to: 1e9, color: '#ffd84d', range: '1789 –' }];
const LO = {
  es: { title: 'Orden de las luces', ed: 'Como salieron en Oriens', hist: 'Orden histórico' },
  en: { title: 'Order of the lights', ed: 'As they appeared in Oriens', hist: 'Historical order' },
  it: { title: 'Ordine delle luci', ed: 'Come sono usciti in Oriens', hist: 'Ordine storico' },
  pt: { title: 'Ordem das luzes', ed: 'Como saíram em Oriens', hist: 'Ordem histórica' },
  fr: { title: 'Ordre des lumières', ed: 'Comme ils sont parus dans Oriens', hist: 'Ordre historique' },
  de: { title: 'Reihenfolge der Lichter', ed: 'Wie sie in Oriens erschienen', hist: 'Historische Reihenfolge' },
  la: { title: 'Ordo luminum', ed: 'Ut in Oriens prodierunt', hist: 'Ordo historicus' },
  pl: { title: 'Kolejność świateł', ed: 'Jak ukazywali się w Oriens', hist: 'Kolejność historyczna' },
  tl: { title: 'Pagkakasunod ng mga ilaw', ed: 'Ayon sa paglabas sa Oriens', hist: 'Ayon sa kasaysayan' },
  sw: { title: 'Mpangilio wa taa', ed: 'Kama walivyotokea Oriens', hist: 'Mpangilio wa kihistoria' }
};
const ROMAN_V = { I: 1, V: 5, X: 10, L: 50, C: 100 };
function yearOf(y = '') {
  y = String(y); const bc = /a\.\s*C\./.test(y);
  const n = y.match(/\d{1,4}/); if (n) return bc ? -+n[0] : +n[0];
  const r = y.match(/s\.\s*([IVXLC]+)/); if (!r) return null;
  const v = [...r[1]].reduce((a, c, i, arr) => a + (ROMAN_V[c] < (ROMAN_V[arr[i + 1]] || 0) ? -ROMAN_V[c] : ROMAN_V[c]), 0);
  return bc ? -(v * 100 - 50) : v * 100 - 50;
}
const eraOf = s => ERAS.find(e => e.k === s.era) || ERAS.find(e => (yearOf(s.places?.[0]?.year) ?? 2000) < e.to);

function saintsMap(L, link) {
  const t = T[L].world, ER = T[L].eras || T.en.eras, era = s => eraOf(s);
  // Santos con lugares hasta un mes adelante; los que aún no salen van marcados y worker.js los quita para el público.
  // (Los de más adelante entran en la siguiente compilación: así la página no pesa de más.)
  const withPlaces = saints.filter(s => s.places?.length && s.date <= MAP_UNTIL).sort((a, b) => ERAS.indexOf(era(a)) - ERAS.indexOf(era(b)) || (yearOf(a.places[0].year) ?? 0) - (yearOf(b.places[0].year) ?? 0));
  // Dos órdenes para encender las luces: como salieron en Oriens (fecha) o histórico (época y año).
  const byDate = [...withPlaces].sort((a, b) => a.date < b.date ? -1 : 1);
  const firstOf = e => byDate.find(s => era(s) === e)?.date || '';
  const routes = (k, labels) => withPlaces.map((s, i) => {
    const dots = s.places.map(p => { const [x, y] = pt(p); return `<circle class="stop" cx="${x}" cy="${y}" r="${(3.2 / k).toFixed(2)}"><title>${esc(p[L].place)}, ${esc(p.yearL?.[L] || p.year)}</title></circle>`; }).join('');
    const b = bulbs(s.places, k);
    return gate(s.date, `<g class="route" data-saint="${s.slug}" data-era="${era(s).k}" data-hist="${i}" data-ed="${byDate.indexOf(s)}" data-n="${b.n}" style="--i:${i};--era:${era(s).color}"><path d="${routeD(s.places)}" pathLength="1" stroke-width="${(1.4 / k).toFixed(2)}"/>${dots}<g class="lights">${b.svg}</g></g>`);
  }).join('') + (labels ? eraLabels(k) : '');
  // Nombres de lugares del recuadro, uno por época: se muestran de a una época (o la elegida) para que no se amontonen.
  function eraLabels(k) {
    return ERAS.map(e => {
      const boxes = [], out = [], cnt = new Map();
      // Cada nombre sale el día del primer santo que pasó por ahí.
      withPlaces.filter(s => era(s) === e).flatMap(s => s.places.filter(inDetail).map(p => [s.date, p])).forEach(([d, p]) => { const c = cnt.get(p[L].place); cnt.set(p[L].place, c ? [c[0] + 1, c[1], c[2] < d ? c[2] : d] : [1, p, d]); });
      // Los lugares que más se repiten primero; si un nombre choca con otro, se prueba debajo del punto, y si no cabe, se omite.
      [...cnt.values()].sort((a, b) => b[0] - a[0]).forEach(([, p, d]) => {
        const name = p[L].place, [x, y] = pt(p).map(Number), fs = 13 / k, w = name.length * fs * 0.55 + fs * 0.4, h = fs * 1.15;
        for (const dy of p.label === 'below' ? [15, -7] : [-7, 15]) {
          const ty = y + dy / k, b = [x - w / 2, ty - h, x + w / 2, ty + h * 0.25];
          if (boxes.some(c => b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1])) continue;
          boxes.push(b); out.push(gate(d, `<text x="${x}" y="${ty.toFixed(1)}" font-size="${fs.toFixed(2)}">${esc(name)}</text>`)); break;
        }
      });
      return out.length ? gate(firstOf(e), `<g class="place-labels era-labels" data-era="${e.k}">${out.join('')}</g>`) : '';
    }).join('');
  }
  // En el mapa grande solo llevan nombre los lugares fuera del recuadro de detalle (campo `short` en el JSON del santo).
  const far = `<g class="place-labels">${withPlaces.flatMap(s => s.places.map(p => [s.date, p])).filter(([, p]) => p.short && !inDetail(p)).map(([d, p]) => { const [x, y] = pt(p); return gate(d, `<text x="${x}" y="${(+y - 10).toFixed(1)}" font-size="17">${esc(p.short === true ? p[L].place : p.short)}</text>`); }).join('')}</g>`;
  const k = 430 / DETAIL.w; // la vista de detalle se ve a unos 430 px de ancho
  const vb = [DETAIL.x, DETAIL.y, DETAIL.w, DETAIL.h].map(n => n.toFixed(1)).join(' ');
  const eraKey = `<div class="era-key" role="group" aria-label="${esc(ER.title)}"><p class="era-title">${esc(ER.title)}</p><button type="button" class="era-btn is-on" data-era="">${esc(ER.all)}</button>${ERAS.filter(e => withPlaces.some(s => era(s) === e)).map(e => gate(firstOf(e), `<button type="button" class="era-btn" data-era="${e.k}" style="--era:${e.color}"><span class="era-dot" aria-hidden="true"></span>${esc(ER.names[ERAS.indexOf(e)])} <span class="quiet">${e.range}</span></button>`)).join('')}<p class="quiet era-note">${esc(ER.note)}</p></div>`;
  const legend = withPlaces.map(s => gate(s.date, `<li data-saint="${s.slug}" data-era="${era(s).k}" style="--era:${era(s).color}"><span class="era-dot" aria-hidden="true"></span><a href="${link(P.saint(L, s))}">${esc(s[L].name)}</a> <span class="quiet era-tag">${esc(ER.names[ERAS.indexOf(era(s))])}</span>
    <ol>${s.places.map(p => `<li><span class="place">${esc(p[L].place)}</span>, ${esc((p.yearL?.[L] || p.year).replace(/\.$/, ''))}. ${esc(p[L].note)}</li>`).join('')}</ol></li>`)).join('');
  return `<section class="band map-band">
  <h2>${t.mapTitle}</h2><p class="lead">${esc(t.mapLead)}</p>
  ${eraKey}
  <div class="light-order" role="group" aria-label="${esc(LO[L].title)}"><p class="era-title">✨ ${esc(LO[L].title)}</p><button type="button" class="order-btn is-on" data-order="ed">${esc(LO[L].ed)}</button><button type="button" class="order-btn" data-order="hist">${esc(LO[L].hist)}</button></div>
  <div class="maps" data-f="map">
    <figure class="chart world"><svg viewBox="0 0 ${GEO.w} ${GEO.h}" role="img" aria-label="${esc(t.mapLabel)}">
      <defs><path id="land" d="${GEO.land}"/></defs>
      <path class="sea" d="${GEO.sphere}"/><path class="grat" d="${GEO.graticule}"/><use href="#land" class="land"/>
      <rect class="detail-frame" x="${DETAIL.x.toFixed(1)}" y="${DETAIL.y.toFixed(1)}" width="${DETAIL.w.toFixed(1)}" height="${DETAIL.h.toFixed(1)}"/>
      ${routes(0.75, false)}${far}</svg></figure>
    <figure class="chart detail"><svg viewBox="${vb}" role="img" aria-label="${esc(t.detail)}">
      <rect class="sea" x="${DETAIL.x}" y="${DETAIL.y}" width="${DETAIL.w}" height="${DETAIL.h}"/><path class="grat" d="${GEO.graticule}"/><use href="#land" class="land"/>
      ${routes(k, true)}</svg><figcaption>${esc(t.detail)} <span class="era-now" aria-live="polite"></span></figcaption></figure>
  </div>
  <ol class="legend">${legend}</ol>
<script>(function(){var S=0.07,G=0.35,maps=document.querySelectorAll('.maps');
function light(order){var r=[].slice.call(maps[0].querySelectorAll('.world .route'));r.sort(function(a,b){return a.dataset[order]-b.dataset[order]});var t=0.3,T={};r.forEach(function(g){var d=Math.min(2.4,Math.max(.6,g.dataset.n*S));T[g.dataset.saint]=[t,d];t+=d+G});
maps.forEach(function(m){m.querySelectorAll('.route').forEach(function(g){var x=T[g.dataset.saint];if(!x)return;g.style.setProperty('--s',x[0]+'s');g.style.setProperty('--dur',x[1]+'s');g.style.setProperty('--step',(x[1]/g.dataset.n)+'s')});m.classList.remove('lit');void m.offsetWidth;m.classList.add('lit')})}
maps.forEach(function(m){m.classList.add('js')});var cur='ed',started=false;
function start(){if(!started){started=true;light(cur)}}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){start();io.disconnect()}},{threshold:.25});maps.forEach(function(m){io.observe(m)})}else start();
var ob=document.querySelectorAll('.order-btn');ob.forEach(function(x){x.addEventListener('click',function(){cur=x.dataset.order;ob.forEach(function(y){y.classList.toggle('is-on',y===x)});started=true;light(cur)})})})();</script>
<script>(function(){var b=document.querySelectorAll('.era-btn');b.forEach(function(x){x.addEventListener('click',function(){var e=x.dataset.era;b.forEach(function(y){y.classList.toggle('is-on',y===x)});document.querySelectorAll('.maps').forEach(function(m){if(e)m.dataset.era=e;else delete m.dataset.era});document.querySelectorAll('.route,.legend > li').forEach(function(r){r.classList.toggle('era-off',!!e&&r.dataset.era!==e)});window.oriensEra&&window.oriensEra(e)})})})();</script>
<script>(function(){var g=[].slice.call(document.querySelectorAll('.detail .era-labels'));if(!g.length)return;var cap=document.querySelector('.era-now'),names={};document.querySelectorAll('.era-btn[data-era]').forEach(function(b){if(b.dataset.era)names[b.dataset.era]=b.textContent.trim()});var i=0,fixed='',tm;
function show(k){g.forEach(function(x){x.classList.toggle('show',x.dataset.era===k)});if(cap)cap.textContent=k&&names[k]?'· '+names[k]:''}
function tick(){if(fixed)return;show(g[i%g.length].dataset.era);i++}
window.oriensEra=function(e){fixed=e||'';if(fixed)show(fixed);else tick()};document.querySelectorAll('.maps').forEach(function(m){m.classList.add('cycle')});tick();tm=setInterval(tick,5000)})();</script>
</section>`;
}

function worldPage(L, link) {
  const t = T[L].world, nf = new Intl.NumberFormat(T[L].locale), W = WORLD, tot = W.total;
  const mill = n => new Intl.NumberFormat(T[L].locale, { maximumFractionDigits: 1, minimumFractionDigits: 1 }).format(n / 1e6);
  const pct = (a, b, d = 1) => new Intl.NumberFormat(T[L].locale, { style: 'percent', maximumFractionDigits: d, minimumFractionDigits: d }).format(a / b);
  const order = Object.keys(W.continents).sort((a, b) => W.continents[b].catholics - W.continents[a].catholics);
  const share = tot.catholics / tot.population * 100;
  const dots = Array.from({ length: 100 }, (_, i) => {
    const x = 6 + (i % 20) * 12, y = 6 + Math.floor(i / 20) * 12, f = Math.max(0, Math.min(1, share - i));
    return `<circle cx="${x}" cy="${y}" r="4.2" class="${f >= 1 ? 'on' : f > 0 ? 'part' : ''}"/>`;
  }).join('');
  const maxPop = Math.max(...order.map(k => W.continents[k].population));
  const bars = order.map(k => { const c = W.continents[k]; return `<li><span class="c-name">${t.continents[k]}</span>
    <span class="bar" style="--w:${(c.population / maxPop * 100).toFixed(2)}%"><span style="--w:${(c.catholics / c.population * 100).toFixed(2)}%"></span></span>
    <span class="c-num"><strong>${pct(c.catholics, c.population)}</strong> ${t.of(mill(c.catholics), mill(c.population))}</span></li>`; }).join('');
  const where = order.map(k => `<li><strong>${nf.format(Math.round(W.continents[k].catholics / tot.catholics * 100))}</strong> ${t.inCont[k]}</li>`).join('');
  const cols = ['bishops', 'priests', 'deacons', 'brothers', 'sisters', 'seminarians', 'catechists', 'perPriest'];
  const row = (name, c, th = 'th') => `<tr><${th} scope="row">${name}</${th}>${cols.map(f => `<td>${nf.format(c[f])}</td>`).join('')}</tr>`;
  const head = `<tr><td></td>${cols.map(f => `<th scope="col">${t.serveCols[f]}</th>`).join('')}</tr>`;
  return `<section class="band page-head"><h1>${t.title}</h1><p class="lead">${esc(t.lead)}</p></section>
<section class="counter-band"><iframe id="cnt" src="${link('es/contador/')}" title="${esc(t.title)}" style="display:block;width:100%;height:2600px;border:0"></iframe></section>
<script>addEventListener('message',function(e){var d=e.data||{},f=document.getElementById('cnt');if(!f||e.source!==f.contentWindow)return;if(d.oriens==='h')f.style.height=d.h+'px';if(d.oriens==='y')scrollTo({top:f.getBoundingClientRect().top+scrollY+d.y-70,behavior:'smooth'})})</script>
<section class="band stats">
  <div class="share">
    <svg viewBox="0 0 240 60" role="img" aria-label="${esc(t.dotsLabel(pct(tot.catholics, tot.population)))}"><defs><linearGradient id="part"><stop offset="${((share % 1) * 100).toFixed(0)}%" stop-color="var(--gold)"/><stop offset="${((share % 1) * 100).toFixed(0)}%" stop-color="var(--line)"/></linearGradient></defs>${dots}</svg>
    <div><h2>${t.shareTitle}</h2><p>${esc(t.shareText(nf.format(tot.catholics), nf.format(tot.population), pct(tot.catholics, tot.population)))}</p></div>
  </div>
  <h2>${t.contTitle}</h2><p class="quiet">${esc(t.contLead)}</p>
  <ul class="bars">${bars}</ul>
  <h2>${t.whereTitle}</h2><p>${esc(t.whereLead)}</p>
  <ul class="where">${where}</ul>
  <h2>${t.serveTitle}</h2><p>${esc(t.serveLead(nf.format(tot.perPriest)))}</p>
  <div class="table-wrap" tabindex="0"><table class="serve"><thead>${head}</thead><tbody>${order.map(k => row(t.continents[k], W.continents[k])).join('')}</tbody><tfoot>${row(t.total, tot)}</tfoot></table></div>
  <h2>${t.countriesTitle}</h2>${t.countriesText.map(p => `<p>${esc(p)}</p>`).join('')}
  <h2>${t.langTitle}</h2><p>${esc(t.langText)}</p>
</section>
<section class="band sources"><h2>${t.sources}</h2><p class="quiet">${esc(t.sourcesNote)}</p>
<p>${W.sources.map(x => `<a href="${esc(x.url)}">${esc(L === 'en' ? x.labelEn : x.label)}</a>`).join(', ')}</p></section>`;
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
  // En la vista previa (sin worker.js) se ve todo, como el editor.
  fs.writeFileSync(file, PREVIEW ? gateText(html, () => true) : html);
}

fs.rmSync(OUT, { recursive: true, force: true });
// Días futuros para worker.js (no va en dist/: no se publica).
fs.writeFileSync(path.join(ROOT, 'schedule.json'), JSON.stringify(saints.filter(s => s.date >= new Date(Date.now() - 5 * 3600e3).toISOString().slice(0, 10)).map(s => ({ date: s.date, slug: s.slug }))));
fs.cpSync(path.join(ROOT, 'assets'), path.join(OUT, 'assets'), { recursive: true });
if (fs.existsSync(path.join(ROOT, 'img'))) fs.cpSync(path.join(ROOT, 'img'), path.join(OUT, 'img'), { recursive: true });
if (fs.existsSync(path.join(ROOT, 'audio'))) fs.cpSync(path.join(ROOT, 'audio'), path.join(OUT, 'audio'), { recursive: true });
if (fs.existsSync(path.join(ROOT, 'video'))) fs.cpSync(path.join(ROOT, 'video'), path.join(OUT, 'video'), { recursive: true });
// Páginas estáticas hechas a mano (p. ej. static/es/contador/): se copian tal cual a la raíz del sitio.
if (fs.existsSync(path.join(ROOT, 'static'))) fs.cpSync(path.join(ROOT, 'static'), OUT, { recursive: true });

// Días que salen desde hoy (hora de Bogotá): todo lo que los nombra (listas, calendario, mapa, «siguiente», sitemap)
// va entre marcas <!--desde:fecha--> que worker.js resuelve en cada visita: el público lo ve desde las 5:30 a. m.
// de esa fecha y el editor lo ve siempre. Así el sitio cambia solo cada día sin recompilar. Ver gate.mjs.
const TODAY_B = new Date(Date.now() - 5 * 3600e3).toISOString().slice(0, 10);
const MAP_UNTIL = new Date(Date.now() - 5 * 3600e3 + 31 * 864e5).toISOString().slice(0, 10);
const gate = (d, html) => d >= TODAY_B ? `<!--desde:${d}-->${html}<!--/desde:${d}-->` : html;
const gateUntil = (d, html) => d >= TODAY_B ? `<!--hasta:${d}-->${html}<!--/hasta:${d}-->` : '';
for (const L of cfg.languages) {
  const t = T[L];
  if (!saints.length) { write(P.home(L), layout({ L, pagePath: P.home(L), title: 'Oriens', desc: t.siteDesc, body: `<section class="band"><p>${t.empty}</p></section>` })); continue; }
  const cur = currentSaint();

  // Inicio: el santo vigente + datos de todos para que el navegador cambie al amanecer sin recompilar.
  {
    const pagePath = P.home(L), link = linker(pagePath);
    // Datos de cada día en datos/<idioma>/<fecha>.json (worker.js los esconde hasta su fecha); la portada trae
    // solo los últimos días ya salidos y pide el de hoy al llegar su hora.
    const dayData = s => ({
      date: s.date, sunrise: sunriseOf(s), dusk: t.duskOn(sunsetOf(s)), available: s.available, url: link(P.saint(L, s)), linkLabel: readLabel(s, t),
      img: hasImg(s) ? link(s.image) : null, ph: hasImg(s) ? '' : placeholderSvg(L, noArt(s)), noArt: noArt(s), dateLabel: dateLabel(s, L),
      obra: s.available ? t.obraText(s[L].name) : t.obraSold(s[L].name), obralink: wa(t.wa.obra(s[L].name)),
      audio: s[L].audio ? link(s[L].audio) : '', names: nameRows(s, L), namenote: s[L].nameNote || '',
      name: s[L].name, title: s[L].title, edition: editionLabel(s.date, L), lit: litLine(s.date, L, s), prayer: s[L].prayer,
      virtue: s[L].virtue, gesture: s[L].gesture, quote: s[L].book.quote,
      bookref: `${s[L].book.title}|${s[L].book.author}|${s[L].book.cite}`, booknote: s[L].book.note
    });
    // Los enlaces del JSON van relativos a la portada, que es la que lo usa.
    if (!PREVIEW) for (const s of saints) write(`datos/${L}/${s.date}.json`, JSON.stringify(dayData(s)));
    const data = (PREVIEW ? saints : saints.filter(s => s.date <= cur.date).slice(-3)).map(dayData);
    const body = `${saintHero(cur, L, link)}${todayBlock(cur, L)}${nameBlock(cur, L)}${obraBlock(cur, L)}${musicBlock(L)}${offers(L, link)}
<script type="application/json" id="saints">${JSON.stringify(data).replace(/</g, '\\u003c')}</script>
<script type="application/json" id="strings">${JSON.stringify({ sunBefore: t.sunBefore('{h}', '{at}'), sunAfter: t.sunAfter('{at}'), datos: PREVIEW ? '' : link(`datos/${L}/`) })}</script>`;
    write(pagePath, layout({ L, pagePath, title: `Oriens · ${t.tagline}`, desc: t.siteDesc, body, alt: x => P.home(x) }));
  }

  // Ficha de cada santo.
  saints.forEach((s, i) => {
    const pagePath = P.saint(L, s), link = linker(pagePath), c = s[L];
    const prev = saints[i - 1], next = saints[i + 1];
    const body = `${saintHero(s, L, link, { ficha: false })}
<article class="life band">
  <h2>${isMystery(s) ? t.story : t.life}</h2>
  ${s._fb?.[L] ? `<p class="quiet">${esc(t.fallbackNote)}</p>` : ''}
  ${c.life.map(p => `<p>${esc(p)}</p>`).join('')}
  <h2>${t.facts}</h2>
  <ul class="facts">${c.facts.map(f => `<li>${esc(f)}</li>`).join('')}</ul>
</article>
${hymnBlock(s, L)}
${s.hymns?.length ? musicBlock(L) : ''}
${todayBlock(s, L)}
${bookDeepBlock(s, L)}
${nameBlock(s, L, { story: true })}
${noArt(s) ? '' : obraBlock(s, L)}
<section class="band sources">
  <h2>${t.sources}</h2>
  <p>${c.sources.map(x => `<a href="${esc(x.url)}">${esc(x.label)}</a>`).join(', ')}</p>
  <nav class="pager">${prev ? `<a href="${link(P.saint(L, prev))}">${t.prev}: ${esc(prev[L].name)}</a>` : '<span></span>'}${next ? gate(next.date, `<a href="${link(P.saint(L, next))}">${t.next}: ${esc(next[L].name)}</a>`) : ''}</nav>
</section>`;
    write(pagePath, layout({ L, pagePath, title: `${c.name} · Oriens`, desc: `${c.name}, ${c.title}. ${c.prayer}`, body, alt: x => P.saint(x, s), art: !noArt(s) }));
  });

  // Santoral: calendario por meses dentro del año litúrgico, con el santo de cada día al centro.
  {
    const pagePath = P.calendar(L), link = linker(pagePath), lt = LT[L], C = lt.cal;
    const byDate = new Map(saints.map(s => [s.date, s]));
    const n = Sun.now(), todayIso = `${n.y}-${String(n.m).padStart(2, '0')}-${String(n.d).padStart(2, '0')}`;
    const first = saints[0].date.slice(0, 7), lastS = saints.at(-1).date.slice(0, 7);
    let [ey, em] = (lastS > todayIso.slice(0, 7) ? lastS : todayIso.slice(0, 7)).split('-').map(Number);
    em++; if (em > 12) { em = 1; ey++; }
    const months = []; for (let [y, m] = first.split('-').map(Number); y < ey || (y === ey && m <= em); m === 12 ? (m = 1, y++) : m++) months.push([y, m]);
    const LA_MONTHS_N = ['Ianuarius', 'Februarius', 'Martius', 'Aprilis', 'Maius', 'Iunius', 'Iulius', 'Augustus', 'September', 'October', 'November', 'December'];
    const monthName = (y, m) => L === 'la' ? `${LA_MONTHS_N[m - 1]} ${y}` : (x => x.charAt(0).toUpperCase() + x.slice(1))(new Intl.DateTimeFormat(t.locale, { month: 'long', year: 'numeric', timeZone: 'UTC' }).format(new Date(Date.UTC(y, m - 1, 1))));
    // La semana empieza en domingo, el día del Señor (7 de enero de 2024 fue domingo).
    const wdNames = L === 'la' ? ['Dom.', 'F. II', 'F. III', 'F. IV', 'F. V', 'F. VI', 'Sab.']
      : [7, 8, 9, 10, 11, 12, 13].map(d => new Intl.DateTimeFormat(t.locale, { weekday: 'short', timeZone: 'UTC' }).format(new Date(Date.UTC(2024, 0, d))));
    const grid = months.map(([y, m]) => {
      const days = new Date(Date.UTC(y, m, 0)).getUTCDate(), lead = new Date(Date.UTC(y, m - 1, 1)).getUTCDay();
      const seasonsIn = [];
      // Un día que aún no sale lleva dos versiones de su casilla: vacía (hasta su fecha) y con el santo (desde su fecha).
      const cells = Array.from({ length: days }, (_, i) => {
        const iso = `${y}-${String(m).padStart(2, '0')}-${String(i + 1).padStart(2, '0')}`, s = byDate.get(iso);
        return s ? gateUntil(iso, cell(iso, i, null)) + gate(iso, cell(iso, i, s)) : cell(iso, i, null);
      }).join('');
      function cell(iso, i, s) {
        const x = litOf(iso, L, s);
        if (!seasonsIn.includes(x.season)) seasonsIn.push(x.season);
        const num = s ? editionNum(iso, L) : '';
        const lit = x.special ? `<span class="d-lit">${esc(x.label)}</span>` : (s && x.winner === 'saint' ? `<span class="d-lit">${esc(x.label)}</span>` : '');
        const th = s ? `<span class="d-thumb">${hasImg(s) ? `<img src="${link(s.image)}" alt="" loading="lazy" width="300" height="300">` : placeholderSvg(L, true)}</span>` : '';
        const name = s ? `<a class="d-name" href="${link(P.saint(L, s))}">${esc(s[L].name)}</a>` : '';
        const title = `${dateLabel({ date: iso }, L)} · ${x.text} · ${lt.colorWord} ${x.colorName}`;
        return `<li class="day lc-${x.color}${x.sunday ? ' is-sun' : ''}${s ? ' has-saint' : ''}${x.special ? ' is-special' : ''}" data-date="${iso}" title="${esc(title)}">
  <span class="d-head"><span class="d-num">${i + 1}</span><span class="d-wd">${esc(wdNames[new Date(Date.UTC(y, m - 1, i + 1)).getUTCDay()])}</span>${num ? `<span class="d-ed">${esc(num)}</span>` : ''}</span>
  ${th}${name}${lit}</li>`;
      }
      const chips = seasonsIn.map(k => `<span class="season-chip">${icon(k)}${esc(lt.seasons[k])}</span>`).join('');
      return `<section class="month" aria-labelledby="m-${y}-${m}">
  <header class="month-head"><h2 id="m-${y}-${m}">${esc(monthName(y, m))}</h2><p class="month-seasons">${chips}</p></header>
  <ol class="month-grid" role="list"><li class="wd-row" aria-hidden="true">${wdNames.map(w => `<span>${esc(w)}</span>`).join('')}</li>${lead ? `<li class="pad" style="grid-column: span ${lead}" aria-hidden="true"></li>` : ''}${cells}</ol>
</section>`;
    }).join('');
    const cy = litDay(todayIso < saints[0].date ? saints[0].date : todayIso).cycle;
    const legend = `<section class="band lit-legend">
  <div><h2>${esc(C.colorsTitle)}</h2><ul class="color-list">${['violet', 'rose', 'white', 'red', 'green'].map(k => `<li><span class="swatch lc-${k}" aria-hidden="true"></span><span><strong>${esc(lt.colors[k].name)}</strong> · ${esc(lt.colors[k].mean)}</span></li>`).join('')}</ul></div>
  <div><h2>${esc(C.seasonsTitle)}</h2><ul class="symbol-list">${['advent', 'christmas', 'ordinary', 'lent', 'holyweek', 'easter'].map(k => `<li>${icon(k)}<span><strong>${esc(lt.seasons[k])}</strong> · ${esc(lt.symbols[k])}</span></li>`).join('')}</ul>
  <p class="quiet">${esc(C.note)}</p></div>
</section>`;
    const items = [...saints].reverse().map(s => gate(s.date, `<li><a href="${link(P.saint(L, s))}">
      <span class="thumb">${hasImg(s) ? `<img src="${link(s.image)}" alt="" loading="lazy" width="300" height="300">` : placeholderSvg(L, noArt(s))}</span>
      <span class="cal-date">${esc(dateLabel(s, L))} · ${esc(editionNum(s.date, L))}</span><span class="cal-name">${esc(s[L].name)}</span></a></li>`)).join('');
    const body = `<section class="band page-head"><h1>${t.calendarTitle}</h1><p class="lead">${esc(C.lead)}</p><p class="lit-year">${esc(C.year(cy.from, cy.to, cy.sunday, cy.weekday))}</p></section>
<section class="band months">${grid}</section>
${legend}
${saintsMap(L, link)}
<script>(function(){var t=new Date().toLocaleDateString('en-CA',{timeZone:'America/Bogota'}),d=document.querySelector('.day[data-date="'+t+'"]');if(d){d.classList.add('is-today');d.setAttribute('aria-current','date');var h=d.querySelector('.d-head');if(h){var s=document.createElement('span');s.className='d-today';s.textContent=${JSON.stringify(C.today)};h.appendChild(s)}}})();</script>`;
    write(pagePath, layout({ L, pagePath, title: `${t.calendarTitle} · Oriens`, desc: C.lead, body, alt: x => P.calendar(x) }));
  }

  // Mundo católico.
  {
    const pagePath = P.world(L), link = linker(pagePath);
    write(pagePath, layout({ L, pagePath, title: `${t.world.title} · Oriens`, desc: t.world.lead, body: worldPage(L, link), alt: x => P.world(x) }));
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

  // Novena de Aguinaldos: el texto tradicional en español y su traducción en cada idioma que la tenga.
  if (NOVENAS[L]) {
    const pagePath = `${L}/novena/`, link = linker(pagePath), N = NOVENAS[L], U = N.ui;
    const paras = a => a.map(x => `<p>${esc(x)}</p>`).join('');
    const block = (b, id) => `<section class="band prose novena-part" id="${id}"><h2>${esc(b.title)}</h2>${paras(b.text)}${b.after ? `<p class="quiet"><em>${esc(b.after)}</em></p>` : ''}</section>`;
    const lines = x => esc(x).replace(/\n/g, '<br>');
    const gozos = `<section class="band prose novena-part" id="gozos"><h2>${esc(N.gozos.title)}</h2><p class="quiet">${esc(N.gozos.intro)}</p><p class="refrain"><strong>${lines(N.gozos.refrain)}</strong></p>${N.gozos.stanzas.map(st => `<p>${lines(st)}</p><p class="refrain quiet"><em>${esc(U.refrainShort)}</em></p>`).join('')}<p><strong>${lines(N.gozos.end)}</strong></p></section>`;
    const days = N.days.map(d => `<details class="novena-day" id="dia-${d.n}" data-date="${d.date}"><summary><strong>${esc(U.day)} ${d.n}</strong> · ${esc(dateLabel({ date: d.date }, L))} · ${esc(d.theme)}</summary>${paras(d.text)}</details>`).join('');
    const tabs = N.days.map(d => `<a href="#dia-${d.n}" data-day="${d.n}">${d.n}</a>`).join('');
    const pl = N.playlist ? `<p><a class="playlist-link" href="https://www.youtube.com/playlist?list=${esc(N.playlist.id)}" rel="noopener">▶ ${esc(U.playlist || N.playlist.label)}</a></p>` : '';
    const ids = ['', 'todos', 'consideracion', 'virgen', 'jose', 'gozos', 'nino', 'villancicos'];
    const body = `<section class="band page-head"><h1>${esc(U.title)}</h1><p class="lead">${esc(U.lead)}</p>${U.feedback ? `<p class="translation-note">${esc(U.feedback)} <a href="${wa(U.feedbackMsg + ' ')}">${esc(U.feedbackCta)}</a></p>` : ''}<nav class="novena-tabs" aria-label="${esc(U.tabs)}">${tabs}</nav></section>
<section class="band prose"><ol class="novena-order">${U.order.map((x, i) => `<li>${i ? `<a href="#${ids[i]}">${esc(x)}</a>` : esc(x)}</li>`).join('')}</ol></section>
${block(N.todos, 'todos')}
<section class="band prose novena-part" id="consideracion"><h2>${esc(U.consideration)}</h2><p class="quiet">${esc(U.considerationNote)}</p>${days}</section>
${block(N.virgen, 'virgen')}
${block(N.jose, 'jose')}
${gozos}
${block(N.nino, 'nino')}
<section class="band prose novena-part" id="villancicos"><h2>${esc(U.villancicos)}</h2><p>${esc(U.villancicosText)}</p>${pl}</section>
<section class="band prose"><p class="quiet">${esc(N.source)}</p>${U.feedback ? `<p class="quiet">${esc(U.feedback)} <a href="${wa(U.feedbackMsg + ' ')}">${esc(U.feedbackCta)}</a></p>` : ''}</section>
<script>(function(){var t=new Date().toLocaleDateString('en-CA',{timeZone:'America/Bogota'});var d=document.querySelector('.novena-day[data-date="'+t+'"]')||document.querySelector('.novena-day');if(d)d.open=true;var h=location.hash.match(/dia-(\d)/);if(h){var e=document.getElementById('dia-'+h[1]);if(e){e.open=true}}document.querySelectorAll('.novena-tabs a').forEach(function(a){a.addEventListener('click',function(){var e=document.getElementById('dia-'+a.dataset.day);if(e)e.open=true})})})();</script>`;
    write(pagePath, layout({ L, pagePath, title: `${U.title} · Oriens`, desc: U.desc, body, alt: x => novenaPath(x) }));
  }

  // Juegos de palabras de la fe (por ahora la página es en español; el juego deja escoger el idioma).
  if (L === 'es') {
    const pagePath = 'es/dios-en-idiomas/', link = linker(pagePath);
    const LN = { la: 'latín', grc: 'griego', en: 'inglés', it: 'italiano', pt: 'portugués', fr: 'francés', de: 'alemán', pl: 'polaco', tl: 'tagalo', sw: 'suajili' };
    const data = VOCAB.words.map(w => { const o = { root: w.root, mean: w.mean, grcT: w.grcT }; for (const k of ['es', ...Object.keys(LN)]) o[k] = w[k]; return o; });
    const today = palabra(new Date().toISOString().slice(0, 10));
    const body = `<section class="band page-head"><h1>Dios en idiomas</h1><p class="lead">Las palabras más importantes de la fe, del Credo a la Eucaristía, en diez idiomas y en sus lenguas raíz, el latín y el griego. Cada día una sale junto al saludo; aquí puedes jugar y aprenderlas todas.</p></section>
<section class="band game" id="parejas"><h2>Parejas</h2><p class="quiet">Voltea dos cartas: une cada palabra en español con la misma palabra en otro idioma.</p>
<p><label>Idioma: <select class="lang-select" id="pj-lang">${Object.entries(LN).map(([k, v]) => `<option value="${k}"${k === 'la' ? ' selected' : ''}>${v}</option>`).join('')}</select></label> <button type="button" class="btn" id="pj-new">Nueva ronda</button> <span class="quiet" id="pj-score"></span></p>
<div class="pj-grid" id="pj-grid"></div></section>
<section class="band game" id="origen"><h2>¿De dónde viene?</h2><p class="quiet">Cada palabra de la fe guarda una historia. Lee la pista y escoge la palabra.</p>
<div class="og-card"><p class="og-q" id="og-q"></p><div class="og-opts" id="og-opts"></div><div class="og-a" id="og-a" hidden></div><p><button type="button" class="btn" id="og-next" hidden>Otra</button> <span class="quiet" id="og-score"></span></p></div></section>
<section class="band prose"><h2>Las 40 palabras</h2><div class="vocab-table-wrap"><table class="vocab-table"><thead><tr><th>español</th><th>latín</th><th>griego</th>${['en', 'it', 'pt', 'fr', 'de', 'pl', 'tl', 'sw'].map(k => `<th>${LN[k]}</th>`).join('')}</tr></thead><tbody>${VOCAB.words.map(w => `<tr><th>${esc(w.es)}</th><td lang="la">${esc(w.la)}</td><td lang="grc">${esc(w.grc)}<br><span class="quiet">${esc(w.grcT)}</span></td>${['en', 'it', 'pt', 'fr', 'de', 'pl', 'tl', 'sw'].map(k => `<td lang="${k}">${esc(w[k])}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
${helpLang('es', 'Dios en idiomas — ')}</section>
<script>(function(){var V=${JSON.stringify(data).replace(/</g, '\\u003c')};
function sh(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
var g=document.getElementById('pj-grid'),sel=document.getElementById('pj-lang'),sc=document.getElementById('pj-score'),open=[],done=0,tries=0,lock=false;
function round(){var L=sel.value,ws=sh(V).slice(0,6),cards=[];ws.forEach(function(w,i){cards.push({i:i,t:w.es,l:'es'});cards.push({i:i,t:w[L]+(L==='grc'?' · '+w.grcT:''),l:L})});g.innerHTML='';open=[];done=0;tries=0;sc.textContent='';
sh(cards).forEach(function(c){var b=document.createElement('button');b.type='button';b.className='pj-card';b.dataset.i=c.i;b.innerHTML='<span class="pj-back">☀</span><span class="pj-face" lang="'+c.l+'"></span>';b.querySelector('.pj-face').textContent=c.t;b.onclick=function(){flip(b)};g.appendChild(b)})}
function flip(b){if(lock||b.classList.contains('is-up'))return;b.classList.add('is-up');open.push(b);if(open.length<2)return;tries++;var a=open[0],c=open[1];open=[];
if(a.dataset.i===c.dataset.i){a.classList.add('is-ok');c.classList.add('is-ok');done++;sc.textContent=done===6?'¡Completo en '+tries+' intentos!':done+' de 6'}else{lock=true;setTimeout(function(){a.classList.remove('is-up');c.classList.remove('is-up');lock=false},900)}}
sel.onchange=round;document.getElementById('pj-new').onclick=round;round();
var q=document.getElementById('og-q'),op=document.getElementById('og-opts'),an=document.getElementById('og-a'),nx=document.getElementById('og-next'),os=document.getElementById('og-score'),ok=0,n=0;
function ask(){var ws=sh(V).slice(0,4),w=ws[0];q.innerHTML='';q.textContent='Viene del '+w.root+': '+w.mean+'. ¿Qué palabra es?';op.innerHTML='';an.hidden=true;nx.hidden=true;
sh(ws).forEach(function(x){var b=document.createElement('button');b.type='button';b.className='btn og-opt';b.textContent=x.es;b.onclick=function(){if(!an.hidden)return;n++;var good=x===w;if(good)ok++;b.classList.add(good?'is-ok':'is-no');
[].forEach.call(op.children,function(c){if(c.textContent===w.es)c.classList.add('is-ok')});
an.innerHTML='<p><strong>'+(good?'¡Así es!':'Era «'+w.es+'».')+'</strong></p><p class="og-langs"></p>';an.querySelector('.og-langs').textContent=['la','grc','en','it','pt','fr','de','pl','tl','sw'].map(function(k){return w[k]}).join(' · ');an.hidden=false;nx.hidden=false;os.textContent=ok+' de '+n};op.appendChild(b)})}
nx.onclick=ask;ask()})();</script>`;
    write(pagePath, layout({ L, pagePath, title: 'Dios en idiomas · Oriens', desc: 'Las palabras más importantes del Credo en diez idiomas, con su origen latino y griego: Parejas y ¿De dónde viene?', body, alt: () => pagePath }));
    write('es/juegos/', `<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Dios en idiomas · Oriens</title><link rel="canonical" href="../dios-en-idiomas/"><meta http-equiv="refresh" content="0; url=../dios-en-idiomas/"><a href="../dios-en-idiomas/">Dios en idiomas</a></html>`);
  }

  // Quiénes somos.
  {
    const pagePath = P.about(L), link = linker(pagePath);
    const body = `<section class="band page-head"><h1>${t.aboutTitle}</h1></section>
<section class="band prose">${t.aboutText.map(p => `<p>${esc(p)}</p>`).join('')}</section>
<section class="band prose community"><h2>${esc(t.community.title)}</h2>${t.community.paras.map(p => `<p>${esc(p)}</p>`).join('')}<p><a class="btn btn-sun" href="${wa(t.community.msg)}">${esc(t.community.cta)}</a></p></section>`;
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
const urls = cfg.languages.flatMap(L => [P.home(L), P.calendar(L), P.world(L), P.portraits(L), P.about(L), ...(NOVENAS[L] ? [`${L}/novena/`] : []), ...saints.map(s => [P.saint(L, s), s.date])]);
write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map(u => Array.isArray(u) ? gate(u[1], `<url><loc>${cfg.site}/${u[0]}</loc></url>\n`) : `<url><loc>${cfg.site}/${u}</loc></url>\n`).join('')}</urlset>\n`);

if (!cfg.whatsapp) console.warn('Aviso: config.json → whatsapp está vacío; los botones abren WhatsApp sin número.');
console.log(`Listo: ${saints.length} santo(s), idiomas ${cfg.languages.join(', ')} → ${OUT}${PREVIEW ? ' (vista previa)' : ''}`);
