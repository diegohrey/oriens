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
3. Cuando se venda el original, cambiar `"available": true` a `false`.
4. Compilar y subir (ver abajo).

## Compilar

```
node build.mjs            # producción → dist/
node build.mjs --preview  # para abrir dist/es/index.html directo en el navegador
```

## Montarlo en oriens.today con Cloudflare Pages (gratis)

**Opción rápida (hoy):** subida directa.
1. Crear cuenta en dash.cloudflare.com → Workers & Pages → Create → Pages → *Upload assets*.
2. Nombre del proyecto: `oriens`. Arrastrar la carpeta `dist/`. Queda en `oriens.pages.dev`.

**Opción automática (recomendada desde enero):** GitHub.
1. Crear el repositorio `oriens` en GitHub y subir esta carpeta (sin `dist/`).
2. Cloudflare Pages → Create → *Connect to Git* → elegir el repo.
   Build command: `node build.mjs` · Output directory: `dist`.
3. Cada vez que se sube un santo nuevo al repo, el sitio se publica solo.

**Conectar el dominio de GoDaddy:**
1. En Cloudflare: *Add a site* → `oriens.today` → plan Free. Cloudflare muestra dos *nameservers*.
2. En GoDaddy: Mis dominios → oriens.today → DNS → Nameservers → *Cambiar* → "Usaré mis propios nameservers" → pegar los dos de Cloudflare.
3. Esperar la activación (de minutos a 24 h).
4. En el proyecto de Pages → *Custom domains* → agregar `oriens.today` y `www.oriens.today`.

## Antes de lanzar

- `config.json`: poner el número de WhatsApp con indicativo (57…), y los enlaces de Instagram, Facebook, TikTok, YouTube y el canal de WhatsApp.
- Foto del dibujo de San Nicolás en `img/2026-12-06-san-nicolas-de-bari.jpg`.
- Texto de "Quiénes somos" con la historia de Consuelo (hoy es provisional).

## Sumar un idioma

1. Copiar el bloque `es` de `i18n.mjs` con el código nuevo (`la`, `it`, `pt`, `fr`, `de`) y traducirlo.
2. Agregar el bloque del idioma en cada JSON de santo.
3. Añadir el código en `config.json → languages`.
