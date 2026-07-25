"""Génère les variantes WebP optimisées des images lourdes de static/images/.

Le WebP sert de format principal (via CSS image-set), le PNG d'origine restant
le fallback pour les navigateurs anciens. L'image source n'est jamais modifiée.

Usage :
    ../venv/Scripts/python.exe scripts/optimize_images.py
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / 'static' / 'images'

# (source, largeurs cibles, qualité). Une largeur égale à la source = pas de
# redimensionnement, uniquement la conversion de format.
TARGETS = [
    ('hero.png', [(1536, 'hero.webp'), (768, 'hero-sm.webp')], 82),
]


def main():
    for filename, variants, quality in TARGETS:
        source = IMAGES_DIR / filename
        if not source.exists():
            print(f'introuvable, ignoré : {filename}')
            continue

        with Image.open(source) as image:
            original_kb = source.stat().st_size / 1024

            for width, out_name in variants:
                resized = image
                if width != image.width:
                    height = round(image.height * width / image.width)
                    resized = image.resize((width, height), Image.LANCZOS)

                destination = IMAGES_DIR / out_name
                resized.save(destination, 'WEBP', quality=quality, method=6)
                new_kb = destination.stat().st_size / 1024
                print(
                    f'{filename} ({original_kb:.0f} Ko) -> {out_name} '
                    f'({new_kb:.0f} Ko, -{100 - new_kb / original_kb * 100:.0f}%)'
                )


if __name__ == '__main__':
    main()
