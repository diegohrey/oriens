// Herramienta de una sola vez (no la usa build.mjs): genera geo/world.json con d3-geo, topojson y world-atlas.
// Uso: npm i d3-geo topojson-client topojson-simplify world-atlas; node gen-world.mjs geo/world.json 0.06
import fs from 'node:fs';
import { geoNaturalEarth1, geoPath, geoGraticule10 } from 'd3-geo';
import { feature } from 'topojson-client';
import { presimplify, simplify, quantile } from 'topojson-simplify';
const W = 1000, H = 520;
let topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/land-50m.json'));
topo = presimplify(topo); topo = simplify(topo, quantile(topo, +process.argv[3]));
const land = feature(topo, topo.objects.land);
const proj = geoNaturalEarth1().fitExtent([[4, 4], [W - 4, H - 4]], { type: 'Sphere' });
const p = geoPath(proj).digits(1);
const out = { w: W, h: H, scale: proj.scale(), translate: proj.translate(), sphere: p({ type: 'Sphere' }), graticule: p(geoGraticule10()), land: p(land) };
fs.writeFileSync(process.argv[2], JSON.stringify(out));
console.log(out.scale, out.translate, (JSON.stringify(out).length / 1024).toFixed(0) + 'KB');
// self-check: forward formula
const [x, y] = proj([9.19, 45.46]); console.log('milan', x, y);
