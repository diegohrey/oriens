// Año litúrgico (Calendario Romano General, como se celebra en Colombia: Epifanía, Ascensión y
// Corpus Christi pasan al domingo). Da para cada fecha el tiempo, la semana, la celebración del día,
// su precedencia y su color. Sin dependencias; lo usa build.mjs.
//
// Precedencia (menor gana), según las Normas universales del año litúrgico:
//  1 Triduo pascual · 2 Navidad, Epifanía, Ascensión, Pentecostés, domingos de Adviento, Cuaresma y Pascua,
//  Miércoles de Ceniza, Semana Santa, octava de Pascua · 3 solemnidades, Fieles difuntos · 5 fiestas del Señor
//  · 6 domingos de Navidad y del Tiempo Ordinario · 7 fiestas · 9 ferias del 17 al 24 de diciembre, octava de
//  Navidad, ferias de Cuaresma · 10 memorias · 12 memorias libres · 13 demás ferias.

const DAY = 864e5;
const U = (y, m, d) => Date.UTC(y, m - 1, d);
const toIso = t => new Date(t).toISOString().slice(0, 10);
const dow = t => new Date(t).getUTCDay();
const fromIso = s => { const [y, m, d] = s.split('-').map(Number); return U(y, m, d); };

export function easter(y) { // algoritmo gregoriano anónimo (Meeus/Jones/Butcher)
  const a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4;
  const f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30;
  const i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
  const mo = Math.floor((h + l - 7 * m + 114) / 31), da = ((h + l - 7 * m + 114) % 31) + 1;
  return U(y, mo, da);
}
// Primer domingo de Adviento: el cuarto domingo antes de Navidad (entre el 27 de nov. y el 3 de dic.).
export function advent1(y) { const x = U(y, 12, 25); return x - ((dow(x) || 7) + 21) * DAY; }
// Epifanía en Colombia: el domingo entre el 2 y el 8 de enero.
function epiphany(y) { const j2 = U(y, 1, 2); return j2 + ((7 - dow(j2)) % 7) * DAY; }
function baptism(y) { const e = epiphany(y), d = new Date(e).getUTCDate(); return d >= 7 ? e + DAY : e + 7 * DAY; }

const cache = new Map();
// Celebraciones con nombre propio de un año civil: { 'AAAA-MM-DD': { key, rank, color } }.
function specials(y) {
  if (cache.has(y)) return cache.get(y);
  const S = {}, E = easter(y), add = (t, key, rank, color = 'white') => { S[toIso(t)] = { key, rank, color }; };
  const palm = E - 7 * DAY, pent = E + 49 * DAY;
  add(U(y, 1, 1), 'maryMother', 3);
  add(epiphany(y), 'epiphany', 2);
  add(baptism(y), 'baptism', 5);
  add(U(y, 2, 2), 'presentation', 5);
  add(E - 46 * DAY, 'ashWed', 2, 'violet');
  add(palm, 'palm', 2, 'red');
  add(E - 6 * DAY, 'holyMon', 2, 'violet'); add(E - 5 * DAY, 'holyTue', 2, 'violet'); add(E - 4 * DAY, 'holyWed', 2, 'violet');
  add(E - 3 * DAY, 'holyThu', 1); add(E - 2 * DAY, 'goodFri', 1, 'red'); add(E - DAY, 'holySat', 1, 'violet');
  add(E, 'easter', 1);
  for (let i = 1; i <= 6; i++) add(E + i * DAY, 'easterOctave', 2);
  add(E + 42 * DAY, 'ascension', 2);
  add(pent, 'pentecost', 2, 'red');
  add(pent + 7 * DAY, 'trinity', 3);
  add(pent + 14 * DAY, 'corpus', 3);
  add(pent + 19 * DAY, 'sacredHeart', 3);
  // San José: si cae en Semana Santa, el sábado antes de Ramos; si en domingo de Cuaresma, el lunes.
  let jo = U(y, 3, 19);
  if (jo >= palm && jo <= E) jo = palm - DAY; else if (dow(jo) === 0) jo += DAY;
  add(jo, 'joseph', 3);
  // Anunciación: si cae en Semana Santa u octava de Pascua, el lunes después del II domingo de Pascua.
  let an = U(y, 3, 25);
  if (an >= palm && an <= E + 7 * DAY) an = E + 8 * DAY; else if (dow(an) === 0) an += DAY;
  add(an, 'annunciation', 3);
  add(U(y, 6, 24), 'johnBirth', 3);
  add(U(y, 6, 29), 'peterPaul', 3, 'red');
  add(U(y, 8, 6), 'transfiguration', 5);
  add(U(y, 8, 15), 'assumption', 3);
  add(U(y, 9, 14), 'cross', 5, 'red');
  add(U(y, 11, 1), 'allSaints', 3);
  add(U(y, 11, 2), 'allSouls', 3, 'violet');
  add(U(y, 11, 9), 'lateran', 5);
  add(advent1(y) - 7 * DAY, 'christKing', 3);
  let im = U(y, 12, 8); if (dow(im) === 0) im += DAY; // la Inmaculada no se celebra en domingo de Adviento
  add(im, 'immaculate', 3);
  const xm = U(y, 12, 25);
  add(xm, 'christmas', 2);
  for (let d = 26; d <= 31; d++) add(U(y, 12, d), 'christmasOctave', 9);
  const hf = [26, 27, 28, 29, 30, 31].map(d => U(y, 12, d)).find(t => dow(t) === 0) || U(y, 12, 30);
  add(hf, 'holyFamily', 5);
  cache.set(y, S);
  return S;
}

// El día litúrgico de una fecha (AAAA-MM-DD).
export function litDay(iso) {
  const t = fromIso(iso), y = new Date(t).getUTCFullYear(), wd = dow(t), sunday = wd === 0;
  const E = easter(y), A = advent1(y), ash = E - 46 * DAY, pent = E + 49 * DAY, bap = baptism(y);
  let season, week = 0, rank = 13, color = 'green';
  if (t >= A && t < U(y, 12, 25)) {
    season = 'advent'; week = Math.floor((t - A) / (7 * DAY)) + 1; color = 'violet';
    rank = sunday ? 2 : t >= U(y, 12, 17) ? 9 : 13;
    if (sunday && week === 3) color = 'rose'; // Gaudete
  } else if (t >= U(y, 12, 25) || t <= bap) {
    season = 'christmas'; color = 'white'; rank = sunday ? 6 : 13;
  } else if (t < ash) {
    season = 'ordinary'; const ref = bap - dow(bap) * DAY; week = Math.floor((t - ref) / (7 * DAY)) + 1; rank = sunday ? 6 : 13;
  } else if (t < E - 7 * DAY) {
    season = 'lent'; color = 'violet'; week = Math.floor((t - (ash + 4 * DAY)) / (7 * DAY)) + 1; // week 0 = después de Ceniza
    rank = sunday ? 2 : 9; if (sunday && week === 4) color = 'rose'; // Laetare
  } else if (t < E - 3 * DAY) { season = 'holyweek'; color = 'violet'; rank = 2; }
  else if (t < E) { season = 'triduum'; color = 'violet'; rank = 1; }
  else if (t <= pent) { season = 'easter'; color = 'white'; week = Math.floor((t - E) / (7 * DAY)) + 1; rank = sunday ? 2 : 13; }
  else { season = 'ordinary'; week = 35 - Math.ceil((A - t) / (7 * DAY)); rank = sunday ? 6 : 13; }
  const sp = specials(y)[iso];
  let key = null;
  if (sp && sp.rank <= rank) { key = sp.key; rank = sp.rank; color = sp.color; }
  else if (sp && sp.key === 'christmasOctave' && !sunday) key = 'christmasOctave';
  // Ciclos de lecturas: el año litúrgico empieza en Adviento.
  const ly = t >= A ? y + 1 : y;
  return { date: iso, season, week, sunday, weekday: wd, key, rank, color,
    cycle: { sunday: 'ABC'[(ly + 2) % 3], weekday: ly % 2 ? 'I' : 'II', from: ly - 1, to: ly } };
}

// Precedencia de la celebración de un santo según el rango que trae su ficha.
export const SAINT_RANK = { solemnity: 3, feast: 7, memorial: 10, optional: 12 };
// Quién manda ese día: el santo (si su celebración tiene precedencia) o el día del calendario.
export function dayOf(iso, saint) {
  const d = litDay(iso);
  const sr = SAINT_RANK[saint?.rank];
  if (sr && (sr < d.rank || (sr === d.rank && d.key && d.key !== "christmasOctave"))) return { ...d, winner: 'saint', rankKey: saint.rank, color: saint.color || 'white' };
  // En las ferias corrientes la memoria libre se puede celebrar: se toma el color del santo.
  return { ...d, winner: 'day' };
}

// Ediciones del diario: el n.º 1 salió el día de inicio; el año cambia en cada aniversario.
export function edition(iso, start) {
  const t = fromIso(iso), s = fromIso(start);
  if (t < s) return null;
  const n = Math.round((t - s) / DAY) + 1;
  const [sy, sm, sd] = start.split('-').map(Number), [y, m, d] = iso.split('-').map(Number);
  let year = y - sy; if (m < sm || (m === sm && d < sd)) year--;
  return { year: year + 1, n };
}
export { toIso, fromIso, U, DAY, dow };
