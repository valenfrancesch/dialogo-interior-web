# Plan de actualización de la web · Diálogo Interior

**Fecha:** 27/11/2026 · **App de referencia:** `dialogo-interior` v3.1.2 · **Marca:** manual v2 (`dialogo-interior-comm/dialogo-interior-posts/CLAUDE.md` y `lib/theme/app_theme.dart`)

Objetivo: que la web se vea y se sienta como la app de hoy, que cuente todo lo que la app hace y que, desde el celular, se llegue a la tienda en un toque.

---

## 1. Diagnóstico de la web actual

### Marca
| Hoy en la web | En el manual v2 / la app |
|---|---|
| Paleta Material generada por Stitch (`#780009`, `#fdf9f4`, azules "tertiary" sin uso) | Bordó `#8B0000`, Crema `#F9F6F0`, Blanco `#FFFFFF`, Beige `#EDE0CB`, Dorado `#C5A059` (solo íconos), Tinta `#2C1810` |
| Noto Serif + Manrope | **Fraunces** (marca y títulos) · **Inter** (interfaz) · **Literata** (la Palabra) |
| Sin modo oscuro | Modo oscuro grafito: `#121212` / `#1E1E1E`, Hueso `#F1E8DE`, Encendido `#D9686B`, Dorado `#C9A55C` |
| Íconos Material Symbols en bordó | Dorado para íconos y detalles; bordó para acción |
| Fotos stock de Stitch (`lh3.googleusercontent.com/aida-public/…`) | "Siempre con capturas reales de la app". Además esas URLs son temporales y pueden dejar de cargar |

### Capturas
- Las 4 imágenes (`home_app.png`, `screenshot-*.png`) son de la versión anterior: tipografía Montserrat, encabezado "Diálogo **i**nterior" en minúscula, fechas de Pascua y Cuaresma, luz del día sin la línea dorada, sin Literata en la lectura.
- Marcos de celular distintos entre capturas (uno recortado, otro con márgenes blancos).
- Pesan entre 280 y 390 KB cada una en PNG; el flyer pesa 2 MB.

### Contenido
- Faltan funciones que ya están en la app (ver sección 3).
- Mezcla tuteo y voseo: "Descubre", "Únete", "¿Tienes alguna duda?", "Apoya Nuestra Misión". La marca usa voseo.
- "Únete a miles de personas…": si no está verificado, mejor sacarlo.
- Footer en inglés ("All rights reserved").
- El mail de contacto es texto, no un link `mailto:`.
- La bio dice "Tengo 20 años": confirmar si sigue vigente.

### Mobile (donde va a entrar la mayoría)
- Los botones de las tiendas están **al final de la página**. "Comenzar" hace scroll hasta abajo: en el celular es un viaje largo.
- El hero mide al menos 751 px y el título es de 48 px: en un iPhone el texto ocupa toda la primera pantalla y la captura queda abajo.
- 12 tarjetas de funciones apiladas, una debajo de la otra: unos 12 scrolls de celular con poco contenido visual.
- Las capturas se apilan con márgenes desparejos (`mt-16 md:mt-24`) y el efecto `hover` no existe en táctil.
- El header no tiene botón de descarga; el único botón es "Donar".

### Técnico
- Tailwind por CDN (`cdn.tailwindcss.com`): Tailwind dice que no es para producción. Descarga ~300 KB de JS y compila en el navegador, lo que produce un parpadeo sin estilos.
- Fuente de íconos Material Symbols completa (pesada) para 20 íconos.
- Imágenes sin `width/height`, sin `loading="lazy"`, sin WebP.
- Sin `meta description`, Open Graph (la vista previa al compartir por WhatsApp o Instagram sale vacía), `apple-touch-icon` ni `theme-color`.
- Sin Smart App Banner de iOS.
- El link de App Store tiene `?l=en-GB`, que abre la ficha en inglés.
- El badge de App Store no parece el oficial en español.
- Los botones del hero son `<button onclick>` en vez de links.

---

## 2. Sistema de marca para la web

Un solo archivo `styles.css` con variables CSS copiadas de `app_theme.dart`, para que app y web compartan valores:

```css
:root {
  --bordo: #8B0000;  --crema: #F9F6F0;  --blanco: #FFFFFF;
  --beige: #EDE0CB;  --dorado: #C5A059; --tinta: #2C1810;
  --borde: #E3D6C1;  --pista: #EFE7DA;
  --fondo: var(--crema); --tarjeta: var(--blanco); --texto: var(--tinta);
  --titulo: var(--bordo); --icono: var(--bordo); --luz: var(--beige);
}
@media (prefers-color-scheme: dark) {
  :root {
    --fondo: #121212; --tarjeta: #1E1E1E; --borde: #2C2C2C;
    --texto: #E6DCCF; --titulo: #F1E8DE; --icono: #C9A55C;
    --luz: #3A3222; --enlace: #D9686B;
  }
}
```

- **Tipografías** autoalojadas (`woff2`, solo latín) desde `marca/fuentes`: Fraunces para títulos y frases, Inter para todo lo demás, Literata solo para citas de la Escritura (por ejemplo Lc 2, 19 en el cierre). Sin Sue Ellen en la web: el manual la deja para redes.
- **Motivo "Luz del día"**: la palabra clave de cada título va subrayada como en la app (fondo beige y línea dorada). Al entrar en pantalla, la franja se dibuja de izquierda a derecha, igual que el resaltador de los reels. Es el gesto propio de la marca y une web, app y redes.
- **Íconos**: SVG en línea (estilo de trazo fino, como los `_outlined` de la app), en dorado o bordó según el manual. Se va la fuente Material Symbols.
- **Marco de celular** único en CSS/SVG (cuerpo, Dynamic Island), igual que en los reels. Las capturas se cargan crudas y el marco es siempre el mismo.
- **Botones**: bordó con texto blanco, radio 14 px, mínimo 48 px de alto. Secundario: borde `--borde` y texto bordó.

---

## 3. Funciones: qué falta contar

| Función en la app | ¿Está en la web? | Qué hacer |
|---|---|---|
| Lecturas del día y comentario | Sí | Reescribir |
| **Preparar el corazón** (invocar al Espíritu antes de leer) | No | Agregar: es el primer paso del recorrido |
| **Salmo con su antífona** | No | Agregar |
| **Lectio divina** como marco (es el subtítulo de la tienda) | No | Usarlo para presentar el recorrido |
| Luces del día | Sí | Mostrar con captura |
| ¿Qué me dice Dios hoy? / Propósito del día | Sí | Mostrar con captura |
| Memoria espiritual, calendario, biblioteca por evangelista | Sí (3 tarjetas) | Unir en una sección |
| Santos del día | Sí | Agregar que trae una breve historia |
| **Rezá con el Papa**: Ángelus (domingos) y audiencia general (miércoles) | No | Agregar: es el diferencial más fuerte |
| **Oraciones**: las de siempre y las tuyas | No | Agregar |
| Widgets | Solo inicio | Sumar **pantalla de bloqueo** |
| Recordatorio diario | Sí | Mantener |
| Racha | Sí | Sumar que se puede ocultar del inicio |
| **Modo oscuro** | No | Agregar (y que la web también lo tenga) |
| **Modo Oración** (pantalla completa, sin distracciones) | No | Agregar |
| **Sin conexión** (próximos 7 días descargados) | No | Agregar |
| Compartir en PDF o texto | Sí | Mantener, más chico |
| Tamaño de letra | Sí | Mantener, más chico |
| Gratis, sin anuncios, sin suscripciones | Parcial | Llevar arriba, al hero |
| Escuchar lecturas | — | **No mencionar**: está deshabilitado en el código |

---

## 4. Nueva estructura (mobile primero)

Se pasa de 12 tarjetas de texto a un **recorrido con capturas**: cada función se ve, no solo se describe.

**0. Header fijo compacto.** Ícono + "Diálogo Interior" en Fraunces, Instagram y un botón **Descargar**. El botón detecta el sistema: en iPhone abre App Store, en Android abre Google Play, en compu baja a la sección de descarga. "Donar" pasa a la sección Colaborar y al footer.

**1. Hero.**
- Etiqueta: `Gratis · Sin anuncios · iOS y Android`.
- Título (Fraunces): "El Evangelio hecho vida en tu **corazón**" (lema, con "corazón" como luz del día). Alternativa más directa: "Rezá el **Evangelio** de cada día".
- Bajada (Inter, 1 o 2 renglones): "Leé, rezá y escribí lo que Dios te dice. Con el Libro del Pueblo de Dios."
- Badges oficiales de las dos tiendas **ya en el hero**; en el celular primero el de su sistema.
- Captura: Evangelio con una luz del día, dentro del marco. En mobile el celular asoma recortado debajo de los botones (se ve el título y los botones sin scroll).

**2. Franja de confianza** (4 ítems con ícono dorado, en mobile 2×2): Libro del Pueblo de Dios · Gratis y sin anuncios · Tu diario es privado · Funciona sin conexión.

**3. "Tu rato de oración, paso a paso"** (lectio divina). Reemplaza los bloques 1 y 2 y la sección de capturas.
1. **Prepará el corazón** · captura de Preparar el corazón.
2. **Leé la Palabra** · lecturas, salmo con antífona, Evangelio y comentario.
3. **Subrayá tu Luz del día** · captura con el subrayado.
4. **Escribí lo que Dios te dice** · ¿Qué me dice Dios hoy? y Propósito del día.

En mobile: carrusel horizontal con `scroll-snap`, una pantalla por paso, puntos de progreso y texto corto debajo. En desktop: el celular queda fijo a la derecha y la captura cambia a medida que se avanza en los pasos de la izquierda.

**4. "Rezá con la Iglesia"**, 3 tarjetas con captura:
- **Rezá con el Papa**: Ángelus y audiencia general, los domingos y miércoles.
- **Santo del día**: una breve historia para conocer modelos de fe y pedir su intercesión.
- **Oraciones**: las de siempre y las tuyas.

En mobile, carrusel deslizable; en desktop, 3 columnas.

**5. "Volvé a lo que Dios te dijo"**: memoria espiritual al releer un pasaje, calendario y biblioteca por evangelista. Una captura de la biblioteca y 3 frases cortas.

**6. "Un hábito que se sostiene"**: imagen grande de la pantalla de bloqueo con el widget y, al lado, una lista compacta: recordatorio a tu hora · racha (podés ocultarla) · modo oscuro · Modo Oración · sin conexión · tamaño de letra · compartir en PDF. En mobile, lista de íconos en 2 columnas, sin tarjetas.

**7. El corazón del proyecto**: más corto y en primera persona, con una foto tuya si querés (genera más confianza que el ícono de "persona"). Misión en 2 renglones.

**8. "Sumate a la misión"**: une Donar y Flyer y agrega lo que más ayuda hoy al crecimiento:
- Dejá una reseña en la tienda (ayuda al ASO).
- Dejá un flyer en tu parroquia (miniatura liviana + link a Drive).
- Colaborá con un cafecito.
- Seguinos en Instagram.

**9. Preguntas frecuentes** (`<details>`, se abren con un toque): ¿Es gratis? ¿Necesito crear una cuenta? ¿De dónde salen las lecturas? (Libro del Pueblo de Dios, datos de Evangelizo.org) ¿Funciona sin internet? ¿Quién lee mis reflexiones? ¿Sirve fuera de Argentina? Responde dudas antes de descargar y suma texto para Google.

**10. Cierre**: "Empezá hoy tu diálogo con Dios" + badges + la cita "María guardaba todas estas cosas, meditándolas en su corazón" (Lc 2, 19) en Literata.

**11. Footer** en español: contacto (`mailto:`), Instagram, Privacidad, Colaborar, créditos de las lecturas.

**Extra mobile: barra de descarga fija abajo.** Aparece cuando el hero sale de pantalla y se oculta cuando se ve la sección de cierre. Un solo botón según el sistema ("Descargar en App Store" / "en Google Play"). Respeta `safe-area-inset-bottom`.

---

## 5. Capturas nuevas

Necesito capturas **crudas** (sin leyenda ni marco) de un iPhone de 6,9" (1290 × 2796), en modo claro salvo la 10, con fecha de Adviento y sin datos personales (sin notificaciones ni nombre en el perfil):

| # | Pantalla | Sección |
|---|---|---|
| 1 | Evangelio del día con una Luz del día subrayada | Hero y paso 3 |
| 2 | Preparar el corazón | Paso 1 |
| 3 | Salmo con su antífona | Paso 2 |
| 4 | ¿Qué me dice Dios hoy? + Propósito del día completos | Paso 4 |
| 5 | Ángelus o audiencia del Papa | Sección 4 |
| 6 | Santo del día con su historia | Sección 4 |
| 7 | Oraciones | Sección 4 |
| 8 | Biblioteca por evangelista (con la racha) | Sección 5 |
| 9 | Pantalla de bloqueo con el widget | Sección 6 |
| 10 | Lectura en modo oscuro | Sección 6 / versión oscura del hero |

Si ya tenés las crudas que usaste para las 8 placas de la tienda, sirven casi todas. Se exportan a WebP en 2 tamaños (≈400 y ≈800 px de ancho) con `srcset`: cada una baja de ~350 KB a ~40–70 KB.

Opcional: un video corto en loop y mudo (abrir → subrayar → escribir el propósito) para el hero en desktop, reutilizando material de los reels.

---

## 6. Técnico, SEO y accesibilidad

- **Sin Tailwind CDN**: HTML semántico + `styles.css` escrito a mano. Es una sola página y GitHub Pages no necesita build. Se puede seguir editando a mano.
- **JS mínimo** (`main.js`, sin librerías): detección de iOS/Android para botones y barra fija, `IntersectionObserver` para la barra y para el subrayado animado, puntos del carrusel.
- **Imágenes**: WebP + `srcset`, `width/height` (sin saltos al cargar), `loading="lazy"` salvo el hero. Flyer comprimido para la vista previa; el PDF/PNG original sigue en Drive.
- **Meta**: `title` "Diálogo Interior: Evangelio del día y oración diaria", `meta description`, Open Graph y Twitter con una imagen 1200 × 630 (crema, ícono, lema), `apple-touch-icon`, `theme-color` claro y oscuro, `canonical`.
- **Smart App Banner** de iOS: `<meta name="apple-itunes-app" content="app-id=6762490880">`.
- **Datos estructurados** JSON-LD `MobileApplication` (nombre, sistemas, precio 0, categoría), sin inventar calificaciones.
- **Links de tiendas**: sacar `?l=en-GB`; badges oficiales en español ("Descargalo en el App Store" / "Disponible en Google Play").
- **Página `/privacidad`** con el texto de `privacy_policy.dart`: las tiendas piden una URL de privacidad y hoy la web no la tiene.
- **Accesibilidad**: dorado nunca como color de texto, foco visible, objetivos táctiles de 44 px o más, `alt` en español y descriptivos, links en vez de `<button onclick>`, `prefers-reduced-motion` desactiva animaciones, contraste AA en ambos modos.
- **Medición (opcional)**: una analítica sin cookies (GoatCounter o Plausible) para contar toques en cada badge y saber cuánto aporta la web a las descargas.

---

## 7. Textos: criterio

- Voseo en todo: Rezá, Dejá, Descubrí, Sumate, Escribí.
- "Diálogo Interior" con I mayúscula, "Evangelio" con mayúscula, "fe" en minúscula, "iOS y Android".
- Palabras de la app tal cual: Luces del día · Preparar el corazón · Propósito del día · Diario espiritual · Santos del día · Modo Oración.
- Frases cortas, sin tecnicismos, sin promesas no verificables ("miles de personas", "la mejor app").
- Títulos en oración, no en Title Case ("Apoyá la misión", no "Apoya Nuestra Misión").

---

## 8. Fases

| Fase | Qué incluye | Depende de |
|---|---|---|
| **0. Antes del domingo 29/11 (Adviento)** | Arreglos rápidos sobre la web actual: voseo, footer en español, `mailto:`, link de App Store sin `en-GB`, meta + Open Graph + Smart App Banner, badges en el hero, mención de Adviento | Nada |
| **1. Base de marca** | `styles.css` con los tokens, fuentes autoalojadas, íconos SVG, marco de celular, modo oscuro; sacar Tailwind CDN y fotos de Stitch | Nada |
| **2. Nueva estructura** | Secciones 0–11, carruseles mobile, desplazamiento con celular fijo en desktop, barra de descarga fija, FAQ, sección Colaborar | Fase 1 |
| **3. Capturas** | Optimizar e integrar las 10 capturas | Capturas de la sección 5 |
| **4. Pulido** | Subrayado animado, página de privacidad, imagen Open Graph, analítica, prueba en iPhone y Android reales y Lighthouse (objetivo ≥ 95 en mobile) | Fases 2 y 3 |

Mientras llegan las capturas, la fase 2 se puede armar con las actuales como provisorias.

---

## 9. Lo que necesito de vos

1. Las **capturas crudas** de la sección 5 (o las que usaste para las placas de la tienda).
2. ¿Querés una **foto tuya** para "El corazón del proyecto"? ¿La bio sigue vigente (edad, estudios)?
3. ¿Hay **modo invitado** (usar la app sin crear cuenta)? Si sí, va en el hero y en la FAQ.
4. ¿Agregamos **analítica** sin cookies?
5. Título del hero: ¿el **lema** ("El Evangelio hecho vida en tu corazón") o el **directo** ("Rezá el Evangelio de cada día")?

---

## 10. Webs de la competencia (revisadas el 27/11/2026)

| Web | Lo bueno | Lo flojo |
|---|---|---|
| **Rezandovoy** (rezandovoy.org) | El inicio muestra la oración de hoy, lista para escuchar. "Gratuito y queremos que siga siéndolo". Cita del Papa Francisco y "desde 2011" como respaldo | Muchas secciones parecidas, menú cargado, banner de cookies |
| **Lectio 365** (lectio365.com) | Teléfono + foto en el inicio, badges repetidos, reseñas reales con estrellas, "330k personas", presenta a quienes escriben | Larga, con tarjetas de blog que compiten con la descarga |
| **ePrex** (eprex.app) | En la tienda abre con "Gratis y sin publicidad · sin conexión". Donaciones en un bloque aparte | En la web no dice "gratis", muestra funciones "PRÓXIMAMENTE" y un contador en 0, cifras que no coinciden con la tienda |
| **Hallow** (hallow.com/es) | En la tienda separa con claridad lo gratis de lo pago | El inicio es un muro de inicio de sesión, "n.º 1 del mundo" sin respaldo |
| **Theo** (theopray.com) | Aval de teólogos y testimonios | CTA repetido ~8 veces, logos de prensa que no llevan a ningún lado, emojis por todos lados |
| **Evangelizo** (evangelizo.org) | — | No explica qué hace la app, copyright de 2022 |
| **Click To Pray** | — | Página solo en JavaScript: sin contenido para Google ni para quien la comparte |

**Ya aplicado:** calificación real (5,0 en las dos tiendas) junto a los badges; una reseña real de App Store, sin el nombre del autor; "gratis, sin anuncios y sin cuenta" en el inicio; donación en su bloque, aparte de la descarga; sin cifras inventadas ni funciones "próximamente"; HTML que se lee sin JavaScript.

**Para después:**
- Mostrar el Evangelio del día en vivo en la web, como Rezandovoy. Necesita una fuente de datos.
- Sumar más reseñas cuando las haya. Hoy hay una sola escrita en App Store.
- Pedir un aval breve de un sacerdote, con nombre y cargo.
- Actualizar el "5,0" si cambia la calificación.
