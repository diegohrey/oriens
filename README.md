# Oriens — sitio web (oriens.today)

Sitio estático generado con Node (sin dependencias). Cada santo es un archivo JSON; el generador
produce todas las páginas en cada idioma. La portada cambia sola al santo del día **a la hora del
amanecer en Bucaramanga** (el cálculo corre en el navegador), así que se pueden subir santos con días de anticipación.

## Estructura

```
config.json              WhatsApp, redes, precios, idiomas activos
i18n.mjs                 textos de la interfaz por idioma
content/saints/*.json    un archivo por santo: AAAA-MM-DD-slug.json
img/                     fotos de los dibujos (JPG cuadrado, 1200 × 1200 px)
assets/                  estilos, script del cielo y cálculo del amanecer
build.mjs                generador → carpeta dist/
```

## Publicar un santo nuevo

1. Copiar `content/saints/2026-12-06-san-nicolas-de-bari.json` con la fecha y el slug nuevos y llenar `es` y `en`.
2. Guardar la foto del dibujo en `img/` con el nombre que dice el campo `image` (JPG, 1200 × 1200 px, menos de 400 KB).
   Si es una fiesta, un misterio o una aparición (Inmaculada, Guadalupe, Loreto…), agregar `"kind": "feast"`: la web dirá «Su historia» en vez de «Su vida».
3. Cuando se venda el original, cambiar `"available": true` a `false`.
4. Compilar y subir (ver abajo).

**La música del día** está en `content/music.json`, por fecha (ya cargada hasta el 1 de enero de 2027). Si la ficha del santo no trae su propio campo `hymns`, la web usa la de esa fecha. Todas las piezas están también en la lista de YouTube «Adviento y Navidad · Oriens».

## Compilar

```
node build.mjs            # producción → dist/
node build.mjs --preview  # para abrir dist/es/index.html directo en el navegador
```

## Montarlo en oriens.today con Cloudflare Workers (gratis)

El repositorio ya trae `wrangler.jsonc`, que publica la carpeta `dist/` como Worker de archivos estáticos.

1. dash.cloudflare.com → Workers & Pages → Create → Import a repository → `diegohrey/oriens`.
2. Build command: `node build.mjs` · Deploy command: `npx wrangler deploy` (el que viene por defecto).
3. Queda en `oriens.<tu-subdominio>.workers.dev`. Cada push a `main` vuelve a publicar.

**Dominio de GoDaddy:**
1. En Cloudflare: Add a domain → `oriens.today` → plan Free. Cloudflare muestra dos *nameservers*.
2. En GoDaddy: Mis dominios → oriens.today → DNS → Nameservers → Cambiar → "Usaré mis propios nameservers" → pegar los dos de Cloudflare.
3. Cuando la zona quede activa: en el Worker `oriens` → Settings → Domains & Routes → Add → Custom domain → `oriens.today` (y otro para `www.oriens.today`).

## Antes de lanzar

- `config.json`: poner el número de WhatsApp con indicativo (57…), y los enlaces de Instagram, Facebook, TikTok, YouTube y el canal de WhatsApp.
- Foto del dibujo de San Nicolás en `img/2026-12-06-san-nicolas-de-bari.jpg`.
- Texto de "Quiénes somos" con la historia de Consuelo (hoy es provisional).

## Días futuros y vista de editor

Se pueden subir días con meses de anticipación: el público ve cada día solo **desde las 5:30 a. m. (hora de Bogotá) de su fecha**, y el editor los ve todos.

- `worker.js` corre en Cloudflare antes de servir cada archivo. Mientras un día no sale, su ficha, su `datos/<idioma>/<fecha>.json`, su imagen, su audio y su video responden 404.
- `build.mjs` marca todo lo que nombra un día futuro (casillas del calendario, lista, mapa, enlace «siguiente», sitemap) con `<!--desde:fecha-->…<!--/desde:fecha-->`, y `gate.mjs` las resuelve en cada visita. Por eso el sitio cambia solo cada día, sin recompilar. El mapa trae los santos de hasta un mes adelante; los de más adelante entran en la siguiente compilación (cada push a `main`).
- La portada trae solo los últimos días ya salidos y pide el de hoy a `datos/` cuando llega su hora.

**Vista de editor.** En Cloudflare: Workers & Pages → `oriens` → Settings → Variables and Secrets → Add → tipo *Secret*, nombre `EDITOR_KEY`, valor: una clave larga (20 caracteres o más) que solo sepa el editor. Luego se entra una vez en `https://oriens.today/editor?clave=LA-CLAVE` desde cada navegador: queda una cookie por 180 días y arriba sale la franja «Vista de editor». `https://oriens.today/editor/salir` la quita. Sin el secreto, la vista de editor está apagada.

Para verlo todo sin servidor: `node build.mjs --preview`. Para probar el worker: `node build.mjs && node tools/test_worker.mjs`.

**Ojo:** si el repositorio es público, los textos de los días futuros se pueden leer en GitHub aunque el sitio los esconda. Para protegerlos del todo, el repositorio debe ser privado (Cloudflare sigue compilando desde un repositorio privado si su app de GitHub tiene acceso a él).

## Sumar un idioma

1. Copiar el bloque `es` de `i18n.mjs` con el código nuevo (`la`, `it`, `pt`, `fr`, `de`) y traducirlo.
2. Agregar el bloque del idioma en cada JSON de santo.
3. Añadir el código en `config.json → languages`.

## Páginas estáticas

Todo lo que está en `static/` se copia tal cual a la raíz del sitio. Ahí vive el contador de católicos (`static/es/contador/index.html` → oriens.today/es/contador/). Cada octubre, con el informe de Fides, se actualizan en su `<script>` el total y la fecha de partida (`TOTAL0`, `BASE`) y el crecimiento de cada continente (`g`).
