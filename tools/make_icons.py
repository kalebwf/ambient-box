"""Draw the Home Screen icons: the dark case, a paper screen, the ring of twelve notes with a chord lit.
   python3 tools/make_icons.py   ->  src/icon-180.png, src/icon-512.png"""
import math, struct, zlib, os
def png(path, n, px):
    raw = b''.join(b'\x00' + bytes(v for p in row for v in p) for row in px)
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', n, n, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 9)) + ch(b'IEND', b''))
CASE, PAPER, LINE, DARK, INK, TEAL, AMBER = (27,27,26), (239,236,226), (220,216,201), (157,152,132), (30,29,25), (84,153,149), (201,138,34)
def icon(n):
    ss = 3; N = n * ss
    shapes = []   # (kind, cx, cy, r, colour, width) in 0..1 units, painted in order
    shapes.append(('rect', .1, .1, .9, .9, PAPER))
    shapes.append(('ring', .5, .5, .33, TEAL, .024))
    chord = {0, 3, 7, 10}; scale = {0, 2, 3, 5, 7, 8, 10}
    for i in range(12):
        a = i / 12 * math.tau; x, y = .5 + math.sin(a) * .235, .5 - math.cos(a) * .235
        if i in chord: shapes.append(('disc', x, y, .045, DARK if i else INK, 0))
        elif i in scale: shapes.append(('disc', x, y, .045, LINE, 0))
        else: shapes.append(('ring', x, y, .03, DARK, .008))
    shapes.append(('disc', .5, .5, .05, AMBER, 0))
    px = []
    for Y in range(n):
        row = []
        for X in range(n):
            acc = [0, 0, 0]
            for sy in range(ss):
                for sx in range(ss):
                    u, v = (X * ss + sx + .5) / N, (Y * ss + sy + .5) / N; c = CASE
                    for s in shapes:
                        if s[0] == 'rect':
                            if s[1] <= u <= s[3] and s[2] <= v <= s[4]: c = s[5]
                        else:
                            d = math.hypot(u - s[1], v - s[2])
                            if (s[0] == 'disc' and d <= s[3]) or (s[0] == 'ring' and abs(d - s[3]) <= s[5] / 2): c = s[4]
                    acc = [a + b for a, b in zip(acc, c)]
            row.append(tuple(round(a / ss / ss) for a in acc))
        px.append(row)
    return px
here = os.path.join(os.path.dirname(__file__), '..', 'src')
for n in (180, 512): png(os.path.join(here, f'icon-{n}.png'), n, icon(n))
