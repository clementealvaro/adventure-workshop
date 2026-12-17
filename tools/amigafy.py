"""Converte uma imagem gerada por IA em arte com cara de Amiga.

- recorta para a proporção 16:10 (centro, ou --anchor top/bottom)
- reduz para 320x200 com filtro de área (média dos pixels de origem)
- quantiza para até N cores (padrão 32) e encaixa a paleta na grade
  de 4096 cores do Amiga (4 bits por canal)
- dithering opcional (--dither ordered) para degradês

Uso:
  python3 tools/amigafy.py entrada.png saida.png [--colors 32] [--dither none|ordered] [--anchor center|top|bottom]
"""
import argparse
from PIL import Image

W, H = 320, 200

BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def crop_16_10(img, anchor):
    w, h = img.size
    target = W / H
    if w / h > target:
        nw = round(h * target)
        x0 = (w - nw) // 2
        return img.crop((x0, 0, x0 + nw, h))
    nh = round(w / target)
    y0 = {'top': 0, 'bottom': h - nh}.get(anchor, (h - nh) // 2)
    return img.crop((0, y0, w, y0 + nh))


def snap12(v):
    return min(255, round(v / 17) * 17)


def amigafy(src, colors=32, dither='none', anchor='center'):
    img = Image.open(src).convert('RGB')
    img = crop_16_10(img, anchor).resize((W, H), Image.BOX)
    if dither == 'ordered':
        # Leve ruído ordenado antes de quantizar: vira dithering de padrão fixo.
        px = img.load()
        for y in range(H):
            for x in range(W):
                t = (BAYER4[y % 4][x % 4] - 7.5) * 1.6
                r, g, b = px[x, y]
                px[x, y] = tuple(max(0, min(255, int(c + t))) for c in (r, g, b))
    # kmeans refina a paleta e preserva áreas pequenas e saturadas (um brilho, um neon).
    q = img.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, kmeans=3, dither=Image.Dither.NONE)
    pal = q.getpalette()[: colors * 3]
    q.putpalette([snap12(v) for v in pal])
    return q.convert('RGB')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('dst')
    ap.add_argument('--colors', type=int, default=32)
    ap.add_argument('--dither', choices=['none', 'ordered'], default='none')
    ap.add_argument('--anchor', choices=['center', 'top', 'bottom'], default='center')
    a = ap.parse_args()
    out = amigafy(a.src, a.colors, a.dither, a.anchor)
    out.save(a.dst)
    n = len(out.getcolors(maxcolors=1 << 16) or [])
    print(f'ok {a.dst} {out.size[0]}x{out.size[1]} {n} cores')


if __name__ == '__main__':
    main()
