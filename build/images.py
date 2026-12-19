#!/usr/bin/env python3
"""Genera versiones WebP de las fotos en varios anchos (assets/img/<nombre>-<ancho>.webp).

Uso: python3 build/images.py  (necesita Pillow: pip install Pillow)
Ejecútalo cuando añadas o cambies una foto en assets/img/; build.py usa las
variantes que encuentre y, si no hay, sirve el JPEG original.
"""
import glob, os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIDTHS = (480, 960, 1400)
QUALITY = 72


def main():
    made = 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'assets/img/*.jpg'))):
        base = path[:-4]
        with Image.open(path) as im:
            im = im.convert('RGB')
            for w in WIDTHS:
                if w > im.width:
                    continue
                out = '%s-%d.webp' % (base, w)
                if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(path):
                    continue
                h = round(im.height * w / im.width)
                im.resize((w, h), Image.LANCZOS).save(out, 'WEBP', quality=QUALITY, method=6)
                made += 1
    print('variantes nuevas:', made)


if __name__ == '__main__':
    main()
