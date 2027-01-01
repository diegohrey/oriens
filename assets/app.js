/* Oriens: el cielo sigue la hora real de Bucaramanga, y en la portada el santo cambia al amanecer. */
{
  const S = window.OriensSun;
  const sky = document.querySelector('[data-sky]');
  const listEl = document.getElementById('saints');
  const strings = JSON.parse(document.getElementById('strings')?.textContent || '{}');
  const saints = listEl ? JSON.parse(listEl.textContent) : null;
  const pad = n => String(n).padStart(2, '0');
  const iso = (y, m, d) => `${y}-${pad(m)}-${pad(d)}`;
  // La portada trae solo los últimos días ya salidos; el de hoy (y el de ayer, si falta) se piden a datos/<idioma>/<fecha>.json,
  // que el servidor entrega desde las 5:30 a. m. de su fecha. Si aún no está, se vuelve a intentar en unos minutos.
  const asked = {};
  function want(d) {
    if (!saints || !strings.datos || saints.some(s => s.date === d) || Date.now() - (asked[d] || 0) < 5 * 60e3) return;
    asked[d] = Date.now();
    fetch(strings.datos + d + '.json').then(r => (r.ok ? r.json() : null)).then(x => {
      if (!x || saints.some(s => s.date === x.date)) return;
      saints.push(x); saints.sort((a, b) => (a.date < b.date ? -1 : 1)); tick();
    }).catch(() => {});
  }

  function phase(now, rise, set) {
    if (now >= rise - 40 && now < rise + 60) return 'dawn';
    if (now >= set - 60 && now < set + 40) return 'dusk';
    if (now >= rise + 60 && now < set - 60) return 'day';
    return 'night';
  }
  function duration(min) {
    const h = Math.floor(min / 60), m = min % 60;
    return h ? `${h} h ${m} min` : `${m} min`;
  }
  const set = (f, v) => { const el = document.querySelector(`[data-f="${f}"]`); if (el) el.textContent = v; };

  function fill(s) {
    document.documentElement.classList.toggle('no-art', !!s.noArt);
    if (!sky || sky.dataset.date === s.date) return;
    sky.dataset.date = s.date;
    set('date', s.dateLabel); set('dusk', s.dusk); set('edition', s.edition || '');
    const lit = document.querySelector('[data-f="lit"]'); if (lit && s.lit) lit.innerHTML = s.lit; // texto armado al compilar
    set('name', s.name); set('title', s.title); set('virtue', s.virtue); set('gesture', s.gesture);
    set('quote', s.quote); set('booknote', s.booknote);
    const p = document.querySelector('[data-f="prayer"] p'); if (p) p.textContent = s.prayer;
    const [bt, ba, bc] = s.bookref.split('|');
    const ref = document.querySelector('[data-f="bookref"]');
    if (ref) { ref.textContent = ''; const c = document.createElement('cite'); c.textContent = bt; ref.append(c, `, ${ba}. ${bc}.`); }
    const link = document.querySelector('[data-f="link"]'); if (link) { link.href = s.url; if (s.linkLabel) link.textContent = s.linkLabel; }
    set('obra', s.obra); set('namenote', s.namenote || '');
    const nb = document.querySelector('[data-f="namesblock"]'), nl = document.querySelector('[data-f="names"]');
    if (nb) nb.hidden = !(s.names && s.names.length);
    if (nl && s.names) nl.replaceChildren(...s.names.map(([l, n]) => { const d = document.createElement('div'), t = document.createElement('dt'), v = document.createElement('dd'); t.textContent = l; v.textContent = n; d.append(t, v); return d; }));
    const ol = document.querySelector('[data-f="obralink"]'); if (ol) ol.href = s.obralink;
    const v = document.querySelector('[data-f="voice"]');
    if (v) { v.hidden = !s.audio; const au = v.querySelector('audio'); if (au) { if (s.audio) au.src = s.audio; else au.removeAttribute('src'); } }
    const fig = document.querySelector('[data-f="drawing"]');
    if (fig && s.img) {
      const img = document.createElement('img');
      img.src = s.img; img.alt = s.name; img.width = 1200; img.height = 1200;
      fig.replaceChildren(img);
    } else if (fig && s.ph) fig.innerHTML = s.ph;
    if (fig) { fig.style.animation = 'none'; void fig.offsetWidth; fig.style.animation = ''; }
  }

  function tick() {
    const n = S.now(), rise = S.sunrise(n.y, n.m, n.d), dusk = S.sunset(n.y, n.m, n.d);
    if (!sky) return;
    if (saints && saints.length) {
      sky.dataset.phase = phase(n.min, rise, dusk);
      const today = iso(n.y, n.m, n.d);
      const y = new Date(Date.UTC(n.y, n.m - 1, n.d - 1));
      want(today); want(iso(y.getUTCFullYear(), y.getUTCMonth() + 1, y.getUTCDate()));
      const visible = saints.filter(s => s.date < today || (s.date === today && n.min >= rise));
      fill(visible.at(-1) || saints[0]);
      const shown = visible.at(-1) || saints[0];
      const line = document.querySelector('[data-sunline]');
      if (line && strings.sunBefore) {
        // Si el santo mostrado aún no ha salido (antes del lanzamiento o antes del amanecer), cuenta regresiva.
        let wait = 0, at = rise;
        if (n.min < rise) wait = rise - n.min;
        else if (shown.date > today) {
          const t = new Date(Date.UTC(n.y, n.m - 1, n.d + 1));
          at = S.sunrise(t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate());
          wait = 1440 - n.min + at;
        }
        line.textContent = wait
          ? strings.sunBefore.replace('{h}', duration(wait)).replace('{at}', S.fmt(at))
          : strings.sunAfter.replace('{at}', S.fmt(rise));
      }
    } else {
      sky.dataset.phase = 'dawn'; // en la ficha, el cielo es siempre el del amanecer de ese día
    }
  }
  tick();
  setInterval(tick, 30000);
}

// Mundo católico: al pasar por un santo de la lista, su camino se ilumina en el mapa.
(function () {
  const maps = document.querySelector('[data-f=map]'); if (!maps) return;
  const set = slug => { if (slug) maps.dataset.active = slug; else delete maps.dataset.active;
    document.querySelectorAll('.route, .legend > li').forEach(el => el.classList.toggle('on', el.dataset.saint === slug)); };
  document.querySelectorAll('.legend > li').forEach(li => {
    li.addEventListener('mouseenter', () => set(li.dataset.saint)); li.addEventListener('mouseleave', () => set(null));
    li.addEventListener('focusin', () => set(li.dataset.saint)); li.addEventListener('focusout', () => set(null));
  });
})();

// Videos: al tocar la miniatura se carga el reproductor (sin cookies) en su lugar.
document.addEventListener('click', e => {
  const b = e.target.closest('.yt'); if (!b) return;
  const f = document.createElement('iframe');
  f.src = `https://www.youtube-nocookie.com/embed/${b.dataset.yt}?autoplay=1&rel=0`;
  f.title = b.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
  b.replaceWith(f);
});
