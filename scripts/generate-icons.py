"""Gera ícones rasterizados da marca. Uso opcional: Python com Pillow instalado."""

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SCALE = 16
SIZE = 64 * SCALE
BACKGROUND = '#171b19'
BRONZE = '#c8a178'


def create_icon(rounded=False):
    canvas = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    if rounded:
        draw.rounded_rectangle((0, 0, SIZE - 1, SIZE - 1), radius=12 * SCALE, fill=BACKGROUND)
    else:
        draw.rectangle((0, 0, SIZE - 1, SIZE - 1), fill=BACKGROUND)
    # A mesma geometria do favicon.svg, dentro da área segura de recorte mobile.
    outlines = [
        [(15.25, 50.75), (15.25, 13.25), (48.75, 13.25), (48.75, 50.75), (45.25, 50.75), (45.25, 16.75), (18.75, 16.75), (18.75, 50.75)],
        [(24.25, 50.75), (24.25, 23.74), (39.75, 18.57), (39.75, 50.75), (36.25, 50.75), (36.25, 23.43), (27.75, 26.26), (27.75, 50.75)],
    ]
    for points in outlines:
        draw.polygon([(round(x * SCALE), round(y * SCALE)) for x, y in points], fill=BRONZE)
    draw.rectangle((31.75 * SCALE, 32.75 * SCALE, 34.25 * SCALE, 40.25 * SCALE), fill=BRONZE)
    return canvas


icon = create_icon()
for name, size in [('apple-touch-icon.png', 180), ('icon-192.png', 192), ('icon-512.png', 512)]:
    icon.resize((size, size), Image.Resampling.LANCZOS).convert('RGB').save(ROOT / 'assets' / name, optimize=True)

favicon = create_icon(rounded=True)
favicon.resize((32, 32), Image.Resampling.LANCZOS).save(ROOT / 'assets' / 'favicon-32.png', optimize=True)
favicon.save(ROOT / 'favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
print('Ícones SVG, PNG e ICO prontos para navegador, favoritos e tela inicial.')
