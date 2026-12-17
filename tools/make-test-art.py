"""Gera a arte de TESTE da microaventura teste-m0.

Arte técnica, descartável: serve para exercitar paleta C64, pixels largos
(modo multicolor 160x200 exibido em 320x200), escala inteira e variação de
estado. Não é referência de qualidade para aventura real.

Uso: python3 tools/make-test-art.py adventures/teste-m0/art
"""
import sys
import os
import random
from PIL import Image, ImageDraw

# Paleta C64 "Pepto" (16 cores)
C64 = [
    (0x00, 0x00, 0x00), (0xFF, 0xFF, 0xFF), (0x68, 0x37, 0x2B), (0x70, 0xA4, 0xB2),
    (0x6F, 0x3D, 0x86), (0x58, 0x8D, 0x43), (0x35, 0x28, 0x79), (0xB8, 0xC7, 0x6F),
    (0x6F, 0x4F, 0x25), (0x43, 0x39, 0x00), (0x9A, 0x67, 0x59), (0x44, 0x44, 0x44),
    (0x6C, 0x6C, 0x6C), (0x9A, 0xD2, 0x84), (0x6C, 0x5E, 0xB5), (0x95, 0x95, 0x95),
]
BLACK, WHITE, RED, CYAN, PURPLE, GREEN, BLUE, YELLOW = range(8)
ORANGE, BROWN, LRED, DGREY, GREY, LGREEN, LBLUE, LGREY = range(8, 16)

W, H = 160, 200  # pixels largos


def canvas(bg=BLACK):
    img = Image.new('P', (W, H), bg)
    flat = []
    for c in C64:
        flat.extend(c)
    img.putpalette(flat + [0] * (768 - len(flat)))
    return img, ImageDraw.Draw(img)


def dither(d, box, a, b, density=0.5, seed=1):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x + y) % 2 == 0 and rnd.random() < density * 2:
                d.point((x, y), b)
            else:
                d.point((x, y), a)


def checker(d, box, a, b):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            d.point((x, y), a if (x + y) % 2 else b)


def bricks(d, box, mortar, brick, seed=2):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=mortar)
    row = 0
    for y in range(y0, y1, 6):
        off = 0 if row % 2 == 0 else 5
        for x in range(x0 - off, x1, 10):
            bx0, bx1 = max(x0, x + 1), min(x1 - 1, x + 9)
            if bx1 > bx0:
                d.rectangle((bx0, y + 1, bx1, min(y1 - 1, y + 4)), fill=brick)
                if rnd.random() < 0.25:
                    d.point((bx0 + rnd.randint(0, max(0, bx1 - bx0)), y + 2), mortar)
        row += 1


def save(img, path):
    big = img.resize((W * 2, H), Image.NEAREST)  # pixel largo => 320x200
    big.save(path)


def room(door_open):
    img, d = canvas()
    # parede de fundo
    bricks(d, (0, 0, W, 120), DGREY, GREY, seed=3)
    # sombra superior
    for y in range(0, 14):
        for x in range(W):
            if (x + y) % 2 == 0 or y < 6:
                d.point((x, y), BLACK if y < 6 else DGREY)
    # chão de tábuas
    d.rectangle((0, 120, W, H), fill=BROWN)
    for i, y in enumerate([124, 130, 138, 148, 160, 175, 193]):
        d.line((0, y, W, y), fill=ORANGE if i % 2 else BLACK)
    for x in range(-200, 360, 24):
        d.line((80 + (x - 80) // 6, 120, x, H), fill=BLACK)
    # porta
    dx0, dx1, dy0, dy1 = 64, 96, 46, 120
    d.rectangle((dx0 - 3, dy0 - 3, dx1 + 3, dy1), fill=BROWN)
    if door_open:
        d.rectangle((dx0, dy0, dx1, dy1), fill=LGREY)
        dither(d, (dx0, dy0, dx1, dy0 + 30), LGREY, WHITE, 0.3, seed=9)
        d.rectangle((dx0, dy1 - 14, dx1, dy1), fill=GREY)
        # folha torta
        d.polygon([(dx1, dy0), (dx1 + 14, dy0 + 6), (dx1 + 14, dy1 + 6), (dx1, dy1)], fill=ORANGE)
        d.line((dx1 + 7, dy0 + 3, dx1 + 7, dy1 + 3), fill=BROWN)
        # luz no chão
        d.polygon([(dx0, dy1), (dx1, dy1), (dx1 + 20, H), (dx0 - 20, H)], fill=ORANGE)
        dither(d, (dx0 - 10, dy1 + 2, dx1 + 10, H), ORANGE, YELLOW, 0.15, seed=4)
    else:
        d.rectangle((dx0, dy0, dx1, dy1), fill=ORANGE)
        for x in range(dx0 + 4, dx1, 8):
            d.line((x, dy0, x, dy1), fill=BROWN)
        d.line((dx0, dy0 + 18, dx1, dy0 + 18), fill=BROWN)
        d.line((dx0, dy1 - 18, dx1, dy1 - 18), fill=BROWN)
        d.rectangle((dx1 - 6, 82, dx1 - 4, 86), fill=YELLOW)
    # prateleiras à esquerda
    for y in (34, 58, 82):
        d.rectangle((6, y, 44, y + 3), fill=ORANGE)
        d.line((6, y + 4, 44, y + 4), fill=BLACK)
    d.rectangle((6, 34, 8, 120), fill=BROWN)
    d.rectangle((42, 34, 44, 120), fill=BROWN)
    d.rectangle((14, 52, 20, 57), fill=LGREY)
    d.rectangle((30, 76, 36, 81), fill=CYAN)
    # caixa de ferramentas à direita
    d.rectangle((118, 128, 150, 146), fill=RED)
    d.rectangle((118, 128, 150, 131), fill=LRED)
    d.line((118, 146, 150, 146), fill=BLACK)
    d.rectangle((130, 124, 138, 126), fill=DGREY)
    d.rectangle((133, 132, 135, 135), fill=LGREY)
    # tapete
    d.polygon([(30, 160), (100, 160), (110, 188), (20, 188)], fill=PURPLE)
    checker(d, (40, 168, 92, 180), PURPLE, LBLUE)
    d.polygon([(20, 188), (34, 182), (40, 190)], fill=LBLUE)  # ponta levantada
    # lâmpada
    d.line((120, 0, 120, 16), fill=BLACK)
    d.rectangle((118, 16, 122, 19), fill=YELLOW)
    return img


def patio():
    img, d = canvas()
    # céu nublado
    d.rectangle((0, 0, W, 90), fill=GREY)
    dither(d, (0, 0, W, 40), GREY, LGREY, 0.35, seed=11)
    dither(d, (0, 40, W, 70), GREY, DGREY, 0.15, seed=12)
    # muros em perspectiva
    d.polygon([(0, 0), (30, 40), (30, 130), (0, 170)], fill=DGREY)
    bricks(d, (0, 40, 28, 130), DGREY, GREY, seed=5)
    d.polygon([(0, 0), (30, 40), (0, 40)], fill=GREY)
    d.polygon([(W, 0), (128, 40), (128, 130), (W, 170)], fill=DGREY)
    # portão a leste (na parede direita)
    d.polygon([(132, 60), (152, 50), (152, 150), (132, 130)], fill=BLACK)
    for x in range(134, 152, 4):
        d.line((x, 60 - (x - 132) // 2 + 1, x, 130 + (x - 132) // 2 - 1), fill=LGREY)
    d.line((132, 95, 152, 98), fill=LGREY)
    d.rectangle((140, 92, 143, 97), fill=YELLOW)
    # muro do fundo
    bricks(d, (30, 70, 128, 130), DGREY, GREY, seed=6)
    d.line((30, 70, 128, 70), fill=LGREY)
    # chão de cimento rachado
    d.polygon([(0, 170), (30, 130), (128, 130), (W, 170), (W, H), (0, H)], fill=LGREY)
    dither(d, (0, 150, W, H), LGREY, GREY, 0.2, seed=7)
    d.line((60, 140, 70, 160), fill=DGREY)
    d.line((70, 160, 64, 185), fill=DGREY)
    d.line((70, 160, 92, 172), fill=DGREY)
    # chave enferrujada no chão
    d.rectangle((96, 178, 104, 179), fill=ORANGE)
    d.rectangle((94, 176, 96, 181), fill=ORANGE)
    # porta do depósito ao sul (sombra em primeiro plano)
    d.rectangle((0, 194, W, H), fill=BLACK)
    return img


def final():
    img, d = canvas(BLUE)
    # céu de fim de chuva, faixas
    bands = [BLUE, BLUE, LBLUE, BLUE, LBLUE, LBLUE, CYAN, LBLUE, CYAN, CYAN]
    for i, c in enumerate(bands):
        d.rectangle((0, i * 9, W, i * 9 + 8), fill=c)
        if i % 2:
            dither(d, (0, i * 9, W, i * 9 + 9), c, bands[i - 1], 0.3, seed=20 + i)
    # prédios em silhueta
    rnd = random.Random(42)
    x = 0
    while x < W:
        w = rnd.randint(10, 22)
        h = rnd.randint(30, 70)
        d.rectangle((x, 90 - h, x + w, 100), fill=BLACK)
        for wy in range(90 - h + 4, 96, 7):
            for wx in range(x + 2, x + w - 2, 4):
                if rnd.random() < 0.3:
                    d.point((wx, wy), YELLOW)
        x += w + rnd.randint(0, 3)
    # rua molhada com reflexos
    d.rectangle((0, 100, W, H), fill=DGREY)
    for y in range(102, H, 3):
        for x in range(0, W):
            if rnd.random() < 0.08:
                d.point((x, y), CYAN if y < 150 else LBLUE)
    d.polygon([(70, 100), (90, 100), (130, H), (30, H)], fill=GREY)
    dither(d, (50, 120, 110, H), GREY, CYAN, 0.12, seed=31)
    # poste com luz
    d.rectangle((122, 40, 124, 110), fill=BLACK)
    d.rectangle((118, 38, 128, 41), fill=BLACK)
    d.rectangle((119, 42, 127, 44), fill=YELLOW)
    d.polygon([(118, 45), (128, 45), (140, 110), (106, 110)], fill=None, outline=None)
    # portão aberto em primeiro plano
    for x0 in (0, 136):
        d.rectangle((x0, 20, x0 + 24, H), fill=BLACK)
        for x in range(x0 + 3, x0 + 24, 5):
            d.line((x, 24, x, H - 4), fill=DGREY)
        d.line((x0, 60, x0 + 24, 60), fill=DGREY)
    # silhueta saindo
    d.ellipse((76, 128, 84, 137), fill=BLACK)
    d.rectangle((75, 137, 85, 160), fill=BLACK)
    d.rectangle((76, 160, 79, 174), fill=BLACK)
    d.rectangle((82, 160, 85, 172), fill=BLACK)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else 'adventures/teste-m0/art'
    os.makedirs(out, exist_ok=True)
    save(room(False), os.path.join(out, 'deposito.png'))
    save(room(True), os.path.join(out, 'deposito-aberto.png'))
    save(patio(), os.path.join(out, 'patio.png'))
    save(final(), os.path.join(out, 'final-liberdade.png'))
    print('ok', out)


if __name__ == '__main__':
    main()
