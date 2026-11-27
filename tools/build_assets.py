"""Genera los assets de la web desde los originales.

Uso (desde la raíz del repo):
    pip install pillow fonttools brotli
    python tools/build_assets.py

Entradas:
    screenshots/IMG_*.PNG              capturas crudas del iPhone (1170 x 2532)
    ../dialogo-interior-comm/.../marca/fuentes/*.ttf   fuentes del manual (OFL)
    ../dialogo-interior/assets/...      logo e ícono de la app
Salidas:
    assets/fonts/*.woff2, assets/img/*.webp|png, og-image.png, apple-touch-icon.png
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PROY = ROOT.parent
FUENTES = PROY / "dialogo-interior-comm" / "dialogo-interior-posts" / "marca" / "fuentes"
APP = PROY / "dialogo-interior"
SHOTS = ROOT / "screenshots"
WIDGET = PROY / "dialogo-interior-comm" / "dialogo-interior-posts" / "posts" / "02-pantallas" / "recursos" / "widget.png"

OUT_IMG = ROOT / "assets" / "img"
OUT_FONT = ROOT / "assets" / "fonts"

CREMA = "#F9F6F0"
BORDO = "#8B0000"
TINTA = "#2C1810"

# nombre en la web -> archivo original
CAPTURAS = {
    "evangelio": "IMG_6992.PNG",      # Evangelio de Adviento con Luces del día
    "luces": "IMG_6993.PNG",          # Luces de hoy + reflexión + propósito
    "angelus": "IMG_6994.PNG",        # Ángelus del Papa
    "santo": "IMG_6995.PNG",          # Ficha del santo del día
    "reflexion": "IMG_6996.PNG",      # ¿Qué me dice Dios hoy? + memoria espiritual
    "oraciones": "IMG_6997.PNG",      # Biblioteca de oraciones
    "oscuro": "IMG_6998.PNG",         # Lectura en modo oscuro
}

ANCHOS = (360, 720)

# Rango "latin" de Google Fonts: alcanza para español.
LATIN = (
    "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,"
    "U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,"
    "U+2215,U+FEFF,U+FFFD"
)


def webp(im: Image.Image, nombre: str, anchos=ANCHOS, calidad=80):
    for w in anchos:
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(OUT_IMG / f"{nombre}-{w}.webp", "WEBP", quality=calidad, method=6)


def capturas():
    for nombre, archivo in CAPTURAS.items():
        im = Image.open(SHOTS / archivo).convert("RGB")
        webp(im, nombre)
    # Widget: difuminar más el dock (desde el 86,5 % del alto) por si queda algo personal.
    im = Image.open(WIDGET).convert("RGB")
    y = int(im.height * 0.865)
    franja = im.crop((0, y, im.width, im.height)).filter(ImageFilter.GaussianBlur(40))
    im.paste(franja, (0, y))
    webp(im, "widget")


def flyer():
    im = Image.open(ROOT / "assets" / "originales" / "flyer.png").convert("RGB")
    webp(im, "flyer", anchos=(480, 960), calidad=78)


def iconos():
    logo = Image.open(APP / "assets" / "images" / "logo.png").convert("RGBA")
    logo.thumbnail((256, 256), Image.LANCZOS)
    logo.save(OUT_IMG / "corazon.png", optimize=True)
    logo.save(OUT_IMG / "corazon.webp", "WEBP", quality=90)

    icono = Image.open(APP / "assets" / "icon" / "app_logo.png").convert("RGB")
    icono.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png", optimize=True)
    icono.resize((192, 192), Image.LANCZOS).save(OUT_IMG / "icono-192.png", optimize=True)
    icono.resize((96, 96), Image.LANCZOS).save(OUT_IMG / "icono-96.webp", "WEBP", quality=90)

    for nombre in ("apple-badge", "google-badge"):
        src = {"apple-badge": "apple-app-store-logo.png", "google-badge": "es-419_badge_web_generic.png"}[nombre]
        im = Image.open(ROOT / "assets" / "originales" / src).convert("RGBA")
        if nombre == "google-badge":
            # El badge de Google trae un margen transparente: se recorta para alinear con el de Apple.
            im = im.crop(im.getbbox())
        im.thumbnail((480, 160), Image.LANCZOS)
        im.save(OUT_IMG / f"{nombre}.png", optimize=True)


def og_image():
    w, h = 1200, 630
    im = Image.new("RGB", (w, h), CREMA)
    d = ImageDraw.Draw(im)
    logo = Image.open(APP / "assets" / "images" / "logo.png").convert("RGBA")
    logo.thumbnail((300, 300), Image.LANCZOS)
    im.paste(logo, (110, (h - logo.height) // 2 - 10), logo)

    fraunces = str(FUENTES / "Fraunces.ttf")
    inter = str(FUENTES / "Inter.ttf")
    marca = ImageFont.truetype(fraunces, 40)
    marca.set_variation_by_axes([72, 600, 0, 0])
    lema = ImageFont.truetype(fraunces, 64)
    lema.set_variation_by_axes([144, 500, 0, 0])
    sub = ImageFont.truetype(inter, 30)
    sub.set_variation_by_axes([14, 500])

    x = 480
    d.text((x, 150), "Diálogo Interior", font=marca, fill=BORDO)
    # Lema con "corazón" subrayado como una Luz del día.
    d.text((x, 225), "El Evangelio hecho", font=lema, fill=TINTA)
    d.text((x, 305), "vida en tu ", font=lema, fill=TINTA)
    x2 = x + d.textlength("vida en tu ", font=lema)
    ancho = d.textlength("corazón", font=lema)
    d.rectangle((x2 - 4, 318, x2 + ancho + 4, 388), fill="#EDE0CB")
    d.line((x2 - 4, 388, x2 + ancho + 4, 388), fill="#C5A059", width=3)
    d.text((x2, 305), "corazón", font=lema, fill=BORDO)
    d.text((x, 430), "Gratis en iOS y Android", font=sub, fill="#6B5A50")
    im.save(ROOT / "og-image.png", optimize=True)


def fuentes():
    from fontTools import subset
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer

    trabajos = {
        # Fraunces: se fijan SOFT y WONK (la app no los usa) y se acota el peso.
        "fraunces": ("Fraunces.ttf", {"SOFT": 0, "WONK": 0, "wght": (400, 700)}),
        "inter": ("Inter.ttf", {"wght": (400, 700)}),
        "literata": ("Literata.ttf", {"wght": (400, 500)}),
    }
    tmp = OUT_FONT / "_tmp.ttf"
    for nombre, (archivo, ejes) in trabajos.items():
        f = TTFont(FUENTES / archivo)
        f = instancer.instantiateVariableFont(f, ejes)
        f.save(tmp)
        subset.main([
            str(tmp), f"--unicodes={LATIN}", "--flavor=woff2",
            "--layout-features=kern,liga,calt,ccmp,locl,mark,mkmk,onum,lnum,pnum,tnum",
            f"--output-file={OUT_FONT / (nombre + '.woff2')}",
        ])
    tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    OUT_IMG.mkdir(parents=True, exist_ok=True)
    OUT_FONT.mkdir(parents=True, exist_ok=True)
    capturas()
    flyer()
    iconos()
    og_image()
    fuentes()
    for p in sorted(list(OUT_IMG.iterdir()) + list(OUT_FONT.iterdir())):
        print(f"{p.relative_to(ROOT)}  {p.stat().st_size // 1024} KB")
