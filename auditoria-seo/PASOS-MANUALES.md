# Pasos manuales · SEO / GEO / AEO

Lo que hay que hacer fuera del código, en orden. Los cambios del código están en la rama `seo-geo-aeo`.

Hoy `dialogointerior.app` se sirve desde un servidor Apache con ISPConfig, con Cloudflare adelante. **No** se sirve desde GitHub Pages: la copia de `valenfrancesch.github.io/dialogo-interior-web/` es aparte y sigue publicando `main`.

---

## 1. Publicar los cambios (hoy)

1. Mergear la rama `seo-geo-aeo` en `main`.
2. Subir al servidor de `dialogointerior.app`, como lo hagas siempre, estos archivos:
   - `index.html`, `privacidad.html` y `assets/styles.css` (cambiaron)
   - `404.html`, `sitemap.xml`, `robots.txt` y `llms.txt` (nuevos)
3. **Cloudflare → Caching → Configuration → Purge Everything**, para que no siga sirviendo el `styles.css` y el `robots.txt` viejos.
4. Revisar que funcionen:
   - https://dialogointerior.app/sitemap.xml
   - https://dialogointerior.app/robots.txt (tiene que decir `Sitemap: https://dialogointerior.app/sitemap.xml`; si muestra otra cosa, ver el paso 3.4)
   - https://dialogointerior.app/llms.txt

## 2. Página 404 en el servidor

El servidor no usa `404.html` solo. Elegí una de las dos opciones:

- **ISPConfig:** Sites → `dialogointerior.app` → pestaña **Options** → **Apache Directives**, agregá:
  ```
  ErrorDocument 404 /404.html
  ```
- **O con `.htaccess`** en la raíz del sitio (si ya existe uno, agregá la línea, no lo reemplaces):
  ```
  ErrorDocument 404 /404.html
  ```

Para probar, entrá a https://dialogointerior.app/cualquier-cosa: tiene que aparecer "No encontramos esta página" con la marca.

Aprovechá también para sacar la carpeta `tools/` del servidor: hoy https://dialogointerior.app/tools/build_assets.py se puede descargar. No es grave, pero no hace falta que esté publicada.

## 3. Cloudflare

1. **HTTPS obligatorio:** SSL/TLS → Edge Certificates → **Always Use HTTPS: On**. Hoy `http://dialogointerior.app` responde sin redirigir.
   - Si el servidor tiene certificado propio (Let's Encrypt en ISPConfig), en SSL/TLS → Overview poné el modo **Full (strict)**.
2. **www:** DNS → Add record → `CNAME`, nombre `www`, destino `dialogointerior.app`, con proxy (nube naranja). Después, Rules → **Redirect Rules** → Create rule → plantilla **"Redirect from WWW to root"** (301).
3. **IndexNow (Bing y otros):** Caching → Configuration → **Crawler Hints: On**. Avisa solo a Bing cuando cambia algo.
4. **Bots de IA:** en Security → Bots (o **AI Crawl Control**), dejá **apagado** "Block AI bots". En la misma sección, si aparece **"Managed robots.txt"**, apagalo para que se use el `robots.txt` del sitio. Hoy GPTBot, ClaudeBot y PerplexityBot entran bien: no hay que cambiar nada, solo no activarlo.
5. *(Opcional)* Scrape Shield → **Email Address Obfuscation**. Hoy Cloudflare esconde el mail y los bots leen "[email protected]". Si lo apagás, buscadores e IA ven el contacto, pero puede llegar algo más de spam. El mail igual ya está en el schema.

## 4. Google Search Console

1. Entrá a https://search.google.com/search-console → **Agregar propiedad** → **Dominio** → `dialogointerior.app`.
2. Verificación: Google te da un registro TXT. Como el DNS está en Cloudflare, suele ofrecer **"Verificar con Cloudflare"** automático; si no, creá el TXT a mano en Cloudflare → DNS.
3. **Sitemaps** (menú izquierdo) → escribí `sitemap.xml` → Enviar.
4. **Inspección de URLs** → pegá `https://dialogointerior.app/` → **Solicitar indexación**. Repetí con `https://dialogointerior.app/privacidad.html`.
5. A los 3-7 días, revisá **Páginas** (indexación) y buscá en Google `site:dialogointerior.app`. Si todavía aparece github.io, es normal: el canonical nuevo tarda unas semanas en ganar.
6. **Experiencia → Core Web Vitals**: se llena solo con el tiempo. Mientras tanto, corré https://pagespeed.web.dev con la versión móvil.

## 5. Bing Webmaster Tools (ChatGPT y Copilot usan el índice de Bing)

1. Entrá a https://www.bing.com/webmasters con una cuenta de Microsoft o de Google.
2. Elegí **Import from Google Search Console**: importa el sitio verificado y el sitemap en un paso. Hacelo después del punto 4.
   - Si no, Add site → `https://dialogointerior.app/` → verificá con DNS (CNAME) en Cloudflare.
3. **Sitemaps** → confirmá que esté `https://dialogointerior.app/sitemap.xml`.
4. **URL Submission** → enviá la home.
5. Para revisar más adelante: **AI Performance** (o Copilot insights, según cómo lo nombren) muestra cuándo te citan las respuestas con IA de Bing.

## 6. Unificar todos los links al dominio

El canonical nuevo le dice a Google que la versión principal es `dialogointerior.app`. Igual conviene que todos los links apunten ahí:

1. **App Store Connect** → la app → App Information / versión: **Marketing URL**, **Support URL** y **Privacy Policy URL** → `https://dialogointerior.app/` y `https://dialogointerior.app/privacidad.html`.
2. **Google Play Console** → Store presence → Store settings → **Website** y **Privacy policy** → las mismas URLs. *(Esos dos links desde Apple y Google son de los más valiosos que podés tener.)*
3. **Instagram**: link de la bio → `https://dialogointerior.app`.
4. **Flyer**, firmas de mail, Cafecito y cualquier otro lugar donde esté el link de github.io.
5. **GitHub Pages:** cuando lo anterior apunte al dominio, podés apagar la copia en el repo → Settings → **Pages** → Source: **None**. Mientras siga prendida no hace daño, porque desde este cambio apunta al dominio con el canonical.

## 7. Validar los datos estructurados y la vista previa

1. https://search.google.com/test/rich-results → `https://dialogointerior.app/`: tiene que detectar **Software App** (con la valoración) y las preguntas frecuentes, sin errores.
2. https://validator.schema.org → misma URL: tienen que aparecer Organization, Person, WebSite, WebPage, MobileApplication y FAQPage.
3. https://developers.facebook.com/tools/debug/ → la URL → **Scrape Again**, así WhatsApp e Instagram toman la imagen y la URL nuevas.

## 8. Mantenimiento

- **Valoración:** el schema dice 5,0 con **13 calificaciones** (App Store Argentina, 2/12/2026). Cada uno o dos meses, actualizá `ratingCount` (y `ratingValue` si cambia) en `index.html`. Si querés sumar las de Google Play, usá el total de las dos tiendas y el promedio ponderado. Tiene que coincidir con lo real: Google penaliza las valoraciones inventadas.
- **`sitemap.xml`:** cuando cambies una página, actualizá su `<lastmod>`. Si sumás una página nueva, agregala ahí.
- **Una vez por mes:** Search Console (consultas, impresiones, clics), GoatCounter (toques en descargar) y preguntá a ChatGPT, Perplexity y Gemini *"¿qué app católica me recomendás para rezar el Evangelio del día?"*. Anotá si aparece Diálogo Interior.

## 9. Lo que quedó afuera porque cambia el contenido visible

Por si más adelante querés hacerlo:

- Una línea en el hero que diga qué es la app: *"App católica para rezar el Evangelio del día"*.
- Cambiar "Tengo 20 años" en la bio por algo que no venza.
- Más preguntas frecuentes: qué es la lectio divina, qué traducción usa, si sirve para rezar en grupo, en qué países funciona.
- Guías permanentes (por ejemplo, `/lectio-divina`) y páginas diarias del Evangelio y del santo. Para las páginas diarias, primero hay que confirmar con la Conferencia Episcopal Argentina los derechos de los textos.
- Enlaces desde parroquias, colegios y medios católicos hacia `dialogointerior.app`.
