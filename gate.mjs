// Marcas de fecha en el HTML y el sitemap que escribe build.mjs:
//   <!--desde:AAAA-MM-DD-->…<!--/desde:AAAA-MM-DD-->  solo se ve cuando ese día ya salió
//   <!--hasta:AAAA-MM-DD-->…<!--/hasta:AAAA-MM-DD-->  solo se ve mientras ese día no ha salido
// worker.js las resuelve en cada visita (el público ve solo lo que ya salió; el editor lo ve todo),
// así que las listas, el calendario, el mapa y el sitemap cambian solos cada día sin recompilar.
const MARK = /<!--(desde|hasta):(\d{4}-\d{2}-\d{2})-->([\s\S]*?)<!--\/\1:\2-->/g;

export function gateText(text, isOpen) {
  if (!text.includes('<!--desde:') && !text.includes('<!--hasta:')) return text;
  return text.replace(MARK, (_, kind, date, inner) => ((kind === 'desde') === !!isOpen(date) ? inner : ''));
}
