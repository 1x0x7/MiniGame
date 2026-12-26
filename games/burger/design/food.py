from px import *
BUN = '#e09a48'
def bunc(t): return {'toast': ['#a55a24', '#d98a38', '#f6bf6c'], 'plain': ['#cf9450', '#efbf7c', '#fce3ae']}[t]
PAT = {'raw': ['#b84a52', '#e07a78', '#f4a8a0'], 'rare': ['#8a4038', '#b05c4c', '#cf8068'], 'good': ['#4e2a22', '#7a4430', '#a5643e'], 'burnt': ['#1c1518', '#352a2c', '#544648']}
SAU = {'ketchup': '#e0322c', 'mayo': '#fff3d6', 'mustard': '#f5bf1e', 'bbq': '#7a2e1c', 'chili': '#f0601c'}
VEG = {'lettuce': ['#4c9a34', '#7cc845', '#bdea74'], 'tomato': ['#b8282c', '#e8483c', '#ff8a68'], 'cheese': ['#e08c18', '#ffc02e', '#ffe27a'],
 'onion': ['#b888b4', '#f0dcec', '#ffffff'], 'pickle': ['#4a7424', '#7ea436', '#b4cc5c'], 'bacon': ['#9c2f2c', '#d6574a', '#f6c0a0'], 'egg': ['#d8d4e0', '#ffffff', '#ffffff'], 'chicken': ['#a85c18', '#dc9030', '#f8c468']}
def split(n): return (n.split(':')+['good' if n.startswith('patty') else 'toast'])[:2]
H_A = dict(bottom=8, top=15, patty=7, lettuce=3, tomato=4, cheese=2, onion=3, pickle=3, bacon=3, egg=3, chicken=8, sauce=2)
def rough(c, x, y, w, h, r, seed, amp=1):
    g = np.random.RandomState(seed); m = c.rr(x, y, w, h, r)
    for i in range(int(x)+2, int(x+w)-2, 3):
        if g.rand() < .5: m[max(0, int(y)-amp):int(y), i:i+2] = True
        if g.rand() < .5: m[int(y+h):int(y+h)+amp, i:i+2] = True
    return m
def layerA(c, n, cx, y):                               # y = 이 층의 바닥선. A: 옆모습
    k, v = split(n); X = int(cx); g = np.random.RandomState(len(n)*7)
    if k == 'bottom':
        c.part(c.rr(cx-19, y-8, 38, 8, 4) | c.rect(cx-19, y-8, 38, 4), bunc(v)); c.p(X-18, y-8, '#fdeac0', 36, 1); c.p(X-18, y-7, bunc(v)[2], 36)
    elif k == 'top':
        m = c.ell(cx, y-3, 20, 13, 2.35) & (c.Y < y); b = bunc(v); c.part(m, b, k=(.62, -.4)); c.p(X-18, y-1, '#fdeac0', 36, 1)
        for sx, sy in ((-12, -9), (-6, -13), (0, -10), (5, -14), (10, -10), (-2, -6), (14, -6), (-15, -5)): c.p(X+sx, y+sy, '#fff6d8', 2, 1); c.p(X+sx+1, y+sy+1, b[0], 1, 1)
        c.p(X-13, y-12, '#fff0c4', 4, 1)
    elif k == 'patty':
        r = PAT[v]; m = c.part(rough(c, cx-20, y-7, 40, 7, 3, 3), r)
        for i in range(26): c.fill(c.rect(X-18+g.randint(36), y-6+g.randint(5), 1+g.randint(2), 1) & m, r[g.choice([0, 0, 2])])
    elif k == 'chicken':
        r = VEG[k]; m = c.part(rough(c, cx-20, y-8, 40, 8, 3, 9), r)
        for i in range(34): c.fill(c.rect(X-19+g.randint(38), y-7+g.randint(7), 2, 1) & m, r[g.choice([0, 2, 2])])
    elif k == 'lettuce':
        r = VEG[k]; m = np.zeros_like(c.X, bool)
        for i in range(-22, 22): m |= c.rect(X+i, y-3, 1, 3+[0, 1, 2, 2, 1, 0][(i+22) % 6]+(1 if (i+22) % 12 < 6 else 0))
        c.part(m, r, k=(.45, -.45)); [c.p(X+i, y-2, r[2], 1, 3) for i in range(-19, 20, 6)]
    elif k == 'tomato':
        for x in (-19, 1): c.part(c.rr(cx+x, y-4, 18, 4, 1.6), VEG[k], k=(.5, -.5)); c.p(X+x+3, y-3, '#ffc0a0', 3); c.p(X+x+10, y-3, '#ffc0a0', 3)
    elif k == 'cheese':
        r = VEG[k]; m = c.rect(cx-21, y-2, 42, 2)|c.poly([(cx-15, y), (cx-1, y), (cx-8, y+6)])|c.poly([(cx+6, y), (cx+18, y), (cx+13, y+5)]); c.part(m, r, k=(2, -2)); c.p(X-20, y-2, r[2], 40)
    elif k == 'onion':
        for x in (-18, -5, 8): c.part(c.rr(cx+x, y-3, 11, 3, 1), VEG[k], shade=False); c.p(X+x+1, y-1, VEG[k][0], 9)
    elif k == 'pickle':
        for x in (-17, -5, 7): c.part(c.rr(cx+x, y-3, 10, 3, 1), VEG[k], shade=False); c.p(X+x+1, y-3, VEG[k][2], 8); c.p(X+x+2, y-1, VEG[k][0], 6)
    elif k == 'bacon':
        m = np.zeros_like(c.X, bool)
        for i in range(-22, 22): m |= c.rect(X+i, y-3+[0, 0, 1, 2, 2, 2, 1, 0][(i+22) % 8]-1, 1, 4)
        c.part(m, VEG[k], shade=False)
        for i in range(-21, 21): c.p(X+i, y-3+[0, 0, 1, 2, 2, 2, 1, 0][(i+22) % 8], VEG[k][2])
    elif k == 'egg':
        c.part(rough(c, cx-20, y-2, 40, 3, 1.4, 5), VEG[k], k=(.4, -9)); c.part(c.ell(cx-2, y-2, 8, 4) & (c.Y < y-1), ['#e8860c', '#ffb01c', '#ffe08a'])
    elif k == 'sauce':
        s = SAU[v]; m = c.rect(cx-18, y-2, 36, 2)
        for x, h in ((-15, 4), (-6, 2), (2, 5), (12, 3)): m |= c.rr(cx+x, y-2, 4, 2+h, 1.6)
        c.part(m, s, shade=False); c.p(X-16, y-2, mix(s, '#ffffff', .5), 12); c.p(X+3, y+1, mix(s, '#ffffff', .5), 1, 2)
H_B = dict(bottom=6, top=13, patty=6, lettuce=3, tomato=3, cheese=2, onion=2, pickle=2, bacon=2, egg=3, chicken=7, sauce=1)
def disc(c, cx, y, rx, ry, t, side, top, wav=None):
    """두께 t의 원판. y = 윗면 중심에서 아래로 t 내려간 바닥 중심."""
    f = lambda yy: (((c.X-cx)/rx)**2+((c.Y-yy)/ry)**2 <= (1 if wav is None else 1+wav(np.arctan2((c.Y-yy)/ry, (c.X-cx)/rx))))
    m = np.zeros_like(c.X, bool)
    for i in range(t+1): m |= f(y-i)
    c.part(m, side, k=(.55, -9)); tp = f(y-t); c.fill(tp & m, top[1]); c.fill(tp & ~f(y-t+1), top[2]); return m, tp
def layerB(c, n, cx, y):                               # B: 비스듬히 내려다본 모습
    k, v = split(n); X = int(cx); y0 = y-7; g = np.random.RandomState(len(n)*5)
    if k == 'bottom':
        b = bunc(v); m = c.ell(cx, y0-1, 20, 7) | (c.ell(cx, y0-1, 20, 8.4) & (c.Y > y0-1)) | c.ell(cx, y0-6, 20, 7) | c.rect(cx-20, y0-6, 40, 5)
        c.part(m, b, k=(.5, -9)); c.fill(c.ell(cx, y0-6, 19, 6), '#fdeac0'); c.fill(c.ell(cx, y0-6, 17, 5), '#f8d898')
    elif k == 'top':
        b = bunc(v); m = (c.ell(cx, y0-2, 21, 15, 2.2) & (c.Y < y0-1)) | (c.ell(cx, y0-2, 21, 7.4) & (c.Y > y0-2)); c.part(m, b, k=(.5, -.3))
        c.fill(c.ell(cx-6, y0-11, 6, 2.6), mix(b[2], '#ffffff', .45))
        for sx, sy in ((-14, -5), (-8, -7), (-3, -13), (3, -9), (9, -12), (12, -6), (-1, -4), (6, -3), (-9, -1), (16, -2)): c.p(X+sx, y0+sy, '#fff6d8', 2, 1); c.p(X+sx, y0+sy+1, b[0], 2)
    elif k in ('patty', 'chicken'):
        r = PAT[v] if k == 'patty' else VEG[k]; t = H_B[k]; w = lambda a: .05*np.sin(a*11)+.04*np.sin(a*23)
        m, tp = disc(c, cx, y0, 20.5, 7.5, t, r, r, w)
        for i in range(60): c.fill(c.rect(X-20+g.randint(40), y0-t-6+g.randint(t+13), 2, 1) & m, r[g.choice([0, 2])])
        if k == 'patty' and v in ('good', 'burnt'):
            for i in (-10, -2, 6): c.fill(tp & (np.abs((c.X-cx)-i+(c.Y-y0+t)*.8) < 1.2), r[0])
    elif k == 'lettuce': r = VEG[k]; m, tp = disc(c, cx, y0+1, 22, 8.4, 2, [r[0], r[1], r[2]], r, lambda a: .13*np.sin(a*13)); [c.fill(m & (np.abs((c.X-cx)-(c.Y-y0)*i*1.1-i*7) < .6), r[2]) for i in (-2, -1, 0, 1, 2)]
    elif k == 'tomato':
        for dx, dy in ((-7, -2), (8, -1), (0, 2)):
            disc(c, cx+dx, y0+dy, 11, 4.6, 2, VEG[k], VEG[k]); [c.fill(c.ell(cx+dx+i, y0+dy-2+j, 2, 1), '#ffb890') for i, j in ((-5, 0), (5, 0), (0, 2), (0, -2))]
    elif k == 'cheese':
        r = VEG[k]; m = c.poly([(cx-23, y0-1), (cx, y0-9), (cx+23, y0-1), (cx, y0+8)]) | c.poly([(cx-23, y0-1), (cx-17, y0-2), (cx-19, y0+5)]) | c.poly([(cx+23, y0-1), (cx+17, y0-2), (cx+19, y0+5)]) | c.poly([(cx-5, y0+5), (cx+5, y0+5), (cx, y0+12)])
        c.part(m, r, k=(.6, -.5))
    elif k == 'onion':
        for dx, dy in ((-8, -1), (8, -1), (0, 2)):
            m = c.ell(cx+dx, y0+dy-1, 9, 3.8); c.part(m & ~c.ell(cx+dx, y0+dy-1, 5.5, 1.9), VEG[k], shade=False); c.fill(m & ~c.ell(cx+dx, y0+dy-1, 7.6, 3) & (c.Y > y0+dy), VEG[k][0])
    elif k == 'pickle':
        for dx, dy in ((-12, -1), (12, -1), (0, -4), (-5, 3), (7, 3)): disc(c, cx+dx, y0+dy, 5.6, 2.6, 1, VEG[k], VEG[k]); c.p(X+dx-1, y0+dy-1, VEG[k][2], 2)
    elif k == 'bacon':
        for j in (-3, 2):
            m = np.zeros_like(c.X, bool); wv = lambda i: int(round(1.5*np.sin(i*.5+j)))
            for i in range(-24, 24): m |= c.rect(X+i, y0+j-2+wv(i), 1, 5)
            c.part(m, VEG[k], shade=False)
            for i in range(-24, 24): c.p(X+i, y0+j+wv(i), VEG[k][2]); c.p(X+i, y0+j+2+wv(i), VEG[k][0])
    elif k == 'egg':
        disc(c, cx, y0, 20, 8, 1, VEG[k], VEG[k], lambda a: .1*np.sin(a*5+1)); c.part(c.ell(cx+1, y0-3, 8, 4.4), ['#e8860c', '#ffb01c', '#ffe08a']); c.p(X-3, y0-5, '#fff', 3)
    elif k == 'sauce':
        s = SAU[v]; m = c.ell(cx, y0-1, 18, 6.4) | c.rr(cx-13, y0, 5, 7, 2) | c.rr(cx+2, y0, 6, 10, 3) | c.rr(cx+12, y0-2, 4, 6, 2); c.part(m, [mix(s, '#3a1c3c', .3), s, mix(s, '#ffffff', .4)], k=(.6, -.55))
H_C = dict(bottom=5, top=9, patty=4, lettuce=2, tomato=2, cheese=1, onion=1, pickle=2, bacon=2, egg=2, chicken=5, sauce=1)
def layerC(c, n, cx, y):                               # C: 28칸 미니, 외곽선 없음
    k, v = split(n); X = int(cx); P = c.p
    if k == 'bottom': b = bunc(v); P(X-12, y-5, b[2], 24, 1); P(X-12, y-4, b[1], 24, 3); P(X-11, y-1, b[0], 22, 1); P(X-12, y-2, b[0], 24, 1)
    elif k == 'top':
        b = bunc(v)
        for j, w in enumerate((7, 9, 11, 12, 12, 13, 13, 13, 12)): P(X-w, y-9+j, b[2] if j < 2 else b[1] if j < 7 else b[0], 2*w, 1)
        P(X-9, y-7, b[2], 6, 2)
        for i, j in ((-6, -6), (-1, -7), (4, -6), (8, -4), (0, -4), (-9, -3)): P(X+i, y+j, '#fff6d8', 2, 1)
    elif k in ('patty', 'chicken'):
        r = PAT[v] if k == 'patty' else VEG[k]; h = H_C[k]; P(X-13, y-h+1, r[1], 26, h-2); P(X-12, y-h, r[2], 24, 1); P(X-12, y-1, r[0], 24, 1)
        for i in range(-11, 12, 5): P(X+i, y-h+1+(i % 2), r[0 if k == 'patty' else 2], 2, 1)
    elif k == 'lettuce': r = VEG[k]; P(X-14, y-2, r[1], 28, 2); P(X-14, y-2, r[2], 28, 1); [P(X+i, y, r[0], 2, 1) for i in range(-13, 13, 4)]
    elif k == 'tomato': r = VEG[k]; P(X-12, y-2, '#5a2f22', 24, 2); P(X-12, y-2, r[1], 11, 2); P(X+1, y-2, r[1], 11, 2); P(X-11, y-2, r[2], 4); P(X+2, y-2, r[2], 4)
    elif k == 'cheese': r = VEG[k]; P(X-13, y-1, r[1], 26, 1); P(X-9, y, r[1], 7); P(X-7, y+1, r[1], 3); P(X+4, y, r[1], 6); P(X+6, y+1, r[0], 2)
    elif k == 'onion': r = VEG[k]; P(X-12, y-1, '#5a2f22', 24, 1); [P(X+i, y-1, r[j], 5) for i, j in ((-12, 2), (-6, 0), (0, 2), (6, 0))]
    elif k == 'pickle': r = VEG[k]; P(X-12, y-2, '#5a2f22', 24, 2); [(P(X+i, y-2, r[2], 6), P(X+i, y-1, r[0], 6)) for i in (-11, -3, 5)]
    elif k == 'bacon': r = VEG[k]; [P(X+i, y-2+(i//3) % 2, r[1], 1, 2) or P(X+i, y-2+(i//3) % 2, r[2], 1, 1) for i in range(-14, 14)]
    elif k == 'egg': P(X-13, y-1, '#ffffff', 26); P(X-11, y, '#e4deec', 9); P(X-5, y-3, '#ffc840', 8); P(X-6, y-2, '#ffb01c', 10)
    elif k == 'sauce': s = SAU[v]; P(X-12, y-1, s, 24); P(X-10, y, s, 3, 2); P(X-1, y, s, 2, 1); P(X+6, y, s, 3, 2)
LAY = {'A': (layerA, H_A, 'dark', 48), 'B': (layerB, H_B, 'self', 52), 'C': (layerC, H_C, None, 30)}
def burger(st, layers, plate=False):
    f, H, ln, w = LAY[st]; hs = [H[split(n)[0]] for n in layers]; h = sum(hs)+(18 if st == 'B' else 8)
    if len(layers) == 1: h = sum(hs)+30
    c = Px(w, h, '#3b2230' if ln == 'dark' else ln); y = h-(2 if st != 'B' else 2)-(8 if len(layers) == 1 and st != 'C' else 3 if len(layers) == 1 else 0)
    for n, q in zip(layers, hs):
        f(c, n, w/2, y); y -= q
    ys, xs = np.nonzero(c.a[..., 3]); c.a = c.a[ys.min():ys.max()+1]; c.h = c.a.shape[0]; return c
MENU = [
 ('기본 버거', 1, ['bottom', 'patty', 'sauce:ketchup', 'top']),
 ('치즈버거', 2, ['bottom', 'lettuce', 'patty', 'cheese', 'sauce:ketchup', 'top']),
 ('토마토 마요', 3, ['bottom:plain', 'lettuce', 'tomato', 'patty', 'cheese', 'sauce:mayo', 'top:plain']),
 ('클래식', 5, ['bottom', 'lettuce', 'patty', 'cheese', 'onion', 'pickle', 'sauce:mustard', 'top']),
 ('베이컨 더블', 7, ['bottom', 'patty', 'cheese', 'patty', 'cheese', 'bacon', 'sauce:bbq', 'top']),
 ('칠리 치킨 에그', 9, ['bottom', 'lettuce', 'chicken', 'sauce:chili', 'tomato', 'egg', 'top'])]
def side(st, k):
    c = Px(28, 36, {'A': '#3b2230', 'B': 'self', 'C': None}[st]); S = c.sym
    cup = lambda top, bot, t, b: c.poly([(14-top, t), (14+top, t), (14+bot, b), (14-bot, b)])
    if k in ('cola', 'cider'):
        a = '#d8322e' if k == 'cola' else '#3fae5c'
        c.part(c.rect(15, 2, 2, 9), '#fff6e8', shade=False); c.p(15, 4, a, 2, 1); c.p(15, 7, a, 2, 1)
        m = c.part(cup(8, 6, 11, 34), a, k=(2, -2)); c.fill(m & (c.X > 19), ramp(a)[0]); c.fill(m & (c.X < 9), ramp(a)[2]); c.part(c.rr(5, 9, 18, 3, 1), '#fff6e8', shade=False)
        c.fill(m & c.ell(14, 22, 5, 5), '#fff6e8'); c.fill(c.ell(14, 22, 2.6, 2.6), '#5a2a24' if k == 'cola' else '#a8e8f0')
    if k == 'fries':
        g = np.random.RandomState(4)
        for i, x in enumerate((4, 7, 10, 13, 16, 19, 22)):
            t = [9, 5, 8, 3, 7, 4, 10][i]; c.part(c.rect(x, t, 3, 22-t), ['#e09a20', '#ffcf4a', '#ffeb9a'], shade=False); c.p(x, t, '#ffeb9a', 1, 22-t)
        m = c.part(cup(11, 8, 17, 34) & ~c.ell(14, 15, 7, 5), '#e23b34', k=(.7, -9)); c.fill(m & (np.abs(c.X-14) < 2), '#fff6e8'); c.fill(m & (np.abs(np.abs(c.X-14)-6) < 1), '#fff6e8')
    if k == 'balls':
        for x, y in ((9, 18), (19, 18), (14, 12), (14, 19)):
            m = c.part(c.ell(x, y, 5, 5), ['#c87818', '#f4a62c', '#ffd878']); c.fill(m & c.rect(x-1, y+1, 2, 1), '#fff0b0')
        c.part(cup(12, 9, 21, 33), '#5aa0c8', k=(.6, -9)); c.p(6, 24, '#fff6e8', 16, 2)
    if k == 'shake':
        c.part(c.rect(18, 1, 2, 12), '#ff7aa8', shade=False); m = c.part(cup(8, 5, 13, 31), ['#e088a8', '#ffb8cc', '#ffe4ec'], k=(2, -2)); c.fill(m & (c.X < 9), '#ffe4ec'); c.fill(m & (c.X > 18), '#e088a8')
        c.part(c.rr(7, 31, 14, 3, 1), '#c8e4f0', shade=False); c.part(c.ell(14, 12, 9, 3.6) | c.ell(13, 8, 6, 4), ['#e8d0dc', '#ffffff', '#ffffff']); c.part(c.ell(12, 4, 2.6, 2.6), '#e0283c')
    return c
SIDES = [('cola', '콜라', 4), ('fries', '감자튀김', 6), ('balls', '치즈볼', 8), ('cider', '사이다', 8), ('shake', '밀크셰이크', 10)]
