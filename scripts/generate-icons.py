"""Gera ícones rasterizados da marca. Uso opcional: Python com Pillow instalado."""

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SCALE = 16
SIZE = 64 * SCALE
BACKGROUND = '#171b19'
OUTLINES = [
    [(112, 4), (242, 51), (242, 312), (219, 312), (219, 62), (112, 24)],
    [(112, 33), (211, 69), (211, 312), (189, 312), (189, 111), (180, 111), (112, 213)],
    [(14, 110), (54, 110), (112, 216), (181, 110), (171, 185), (114, 268), (103, 268), (57, 187), (57, 312), (14, 312)],
    [(114, 260), (171, 181), (171, 285), (114, 300)],
    [(114, 310), (171, 296), (171, 312), (114, 319)],
]


def create_icon(rounded=False):
    canvas = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    if rounded:
        draw.rounded_rectangle((0, 0, SIZE - 1, SIZE - 1), radius=12 * SCALE, fill=BACKGROUND)
    else:
        draw.rectangle((0, 0, SIZE - 1, SIZE - 1), fill=BACKGROUND)
    # Geometria vetorial do monograma fornecido, na área segura dos atalhos mobile.
    mask = Image.new('L', (SIZE, SIZE), 0)
    mask_draw = ImageDraw.Draw(mask)
    for points in OUTLINES:
        mask_draw.polygon([(round((15.5 + x * .13) * SCALE), round((10.8 + y * .13) * SCALE)) for x, y in points], fill=255)
    gold = Image.new('RGBA', (SIZE, SIZE))
    gold_draw = ImageDraw.Draw(gold)
    stops = [(0, (255, 240, 180)), (.45, (217, 175, 92)), (1, (157, 107, 41))]
    for row in range(SIZE):
        position = min(1, max(0, (row / SCALE - 11) / 41))
        left, right = (stops[0], stops[1]) if position <= .45 else (stops[1], stops[2])
        fraction = (position - left[0]) / (right[0] - left[0])
        color = tuple(round(a + (b - a) * fraction) for a, b in zip(left[1], right[1]))
        gold_draw.line((0, row, SIZE, row), fill=(*color, 255))
    canvas.paste(gold, (0, 0), mask)
    return canvas


icon = create_icon()
for name, size in [('apple-touch-icon.png', 180), ('icon-192.png', 192), ('icon-512.png', 512)]:
    icon.resize((size, size), Image.Resampling.LANCZOS).convert('RGB').save(ROOT / 'assets' / name, optimize=True)

favicon = create_icon(rounded=True)
favicon.resize((32, 32), Image.Resampling.LANCZOS).save(ROOT / 'assets' / 'favicon-32.png', optimize=True)
favicon.save(ROOT / 'favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
print('Ícones SVG, PNG e ICO prontos para navegador, favoritos e tela inicial.')
