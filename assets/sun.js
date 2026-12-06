/* Amanecer y atardecer en Bucaramanga (algoritmo del Almanac for Computers, precisión ~1 min).
   Se usa igual en el navegador y en build.mjs. */
(function (g) {
  var LAT = 7.12539, LON = -73.1198, TZ = -5; // Bucaramanga, UTC-5 sin horario de verano
  var R = Math.PI / 180;
  function norm(v, m) { v = v % m; return v < 0 ? v + m : v; }
  function dayOfYear(y, m, d) { return Math.round((Date.UTC(y, m - 1, d) - Date.UTC(y, 0, 0)) / 864e5); }
  // rising: true = amanecer, false = atardecer. Devuelve minutos locales desde medianoche.
  function event(y, m, d, rising) {
    var N = dayOfYear(y, m, d), lngHour = LON / 15;
    var t = N + ((rising ? 6 : 18) - lngHour) / 24;
    var M = 0.9856 * t - 3.289;
    var L = norm(M + 1.916 * Math.sin(M * R) + 0.020 * Math.sin(2 * M * R) + 282.634, 360);
    var RA = norm(Math.atan(0.91764 * Math.tan(L * R)) / R, 360);
    RA = (RA + (Math.floor(L / 90) * 90 - Math.floor(RA / 90) * 90)) / 15;
    var sinDec = 0.39782 * Math.sin(L * R), cosDec = Math.cos(Math.asin(sinDec));
    var cosH = (Math.cos(90.833 * R) - sinDec * Math.sin(LAT * R)) / (cosDec * Math.cos(LAT * R));
    var H = (rising ? 360 - Math.acos(cosH) / R : Math.acos(cosH) / R) / 15;
    var T = H + RA - 0.06571 * t - 6.622;
    var UT = norm(T - lngHour, 24);
    return Math.floor(norm(UT + TZ, 24) * 60);
  }
  function fmt(min) { var h = Math.floor(min / 60), mm = min % 60; return h + ':' + (mm < 10 ? '0' : '') + mm; }
  // Fecha y minutos actuales en Bucaramanga, sin depender de la zona del visitante.
  function nowInBucaramanga(date) {
    var u = new Date((date || new Date()).getTime() + TZ * 3600e3);
    return { y: u.getUTCFullYear(), m: u.getUTCMonth() + 1, d: u.getUTCDate(), min: u.getUTCHours() * 60 + u.getUTCMinutes() };
  }
  g.OriensSun = {
    sunrise: function (y, m, d) { return event(y, m, d, true); },
    sunset: function (y, m, d) { return event(y, m, d, false); },
    fmt: fmt, now: nowInBucaramanga
  };
})(typeof window !== 'undefined' ? window : globalThis);
