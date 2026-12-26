from px import *
INK = '#2a1626'
# 털색, 얼굴 밝은 부분, 귀 종류, 옷 색
K = {
 'dog':     dict(fur='#d99a5b', lite='#fbe8c8', ear='floppy', earc='#8a5232', top='#4f8fd0'),
 'rabbit':  dict(fur='#f3e6e4', lite='#ffffff', ear='long',   earc='#f3e6e4', top='#e8574a'),
 'hamster': dict(fur='#eaa94e', lite='#fff4de', ear='round',  earc='#d08a3a', top='#6fb35a'),
 'cat':     dict(fur='#8d93a8', lite='#eef0f4', ear='tri',    earc='#8d93a8', top='#c768a4'),
 'fox':     dict(fur='#e8743a', lite='#fff1e0', ear='tri',    earc='#e8743a', top='#2f6b66'),
 'bear':    dict(fur='#9a6240', lite='#e6bf94', ear='round',  earc='#9a6240', top='#3f4a78'),
 'lion':    dict(fur='#f0b850', lite='#fff0cc', ear='round',  earc='#f0b850', top='#8a3148'),
 'owl':     dict(fur='#8a6a86', lite='#f2e2cf', ear='tuft',   earc='#6d5070', top='#564074'),
}
def ears(c, k, cx, cy, rx, ry, front):
    d = K[k]; r = ramp(d['earc']); pink = '#f0a0a0'; e = d['ear']; S = lambda m: c.sym(m, cx)
    small = rx < 11
    if e == 'floppy' and front:
        for sx in (-1, 1): c.part(c.ell(cx+sx*rx*.95, cy+ry*.02, max(2.6, rx*.27), ry*.72), r)
    if front: return
    if e == 'long':
        for sx in (-1, 1): c.part(c.ell(cx+sx*rx*.42, cy-ry*1.42, max(2.4, rx*.24), ry*.86), r)
        c.fill(S(c.ell(cx-rx*.42, cy-ry*1.36, max(1.1, rx*.1), ry*.6)), pink)
    if e == 'round':
        q = rx*(.3 if k != 'bear' else .34)
        c.part(S(c.ell(cx-rx*.74, cy-ry*.8, q, q)), r); c.fill(S(c.ell(cx-rx*.74, cy-ry*.76, q*.5, q*.5)), mix(d['earc'], '#f7a8a0', .6))
    if e == 'tri':
        big = 1.62 if k == 'fox' else 1.45
        c.part(S(c.poly([(cx-rx*.98, cy-ry*.2), (cx-rx*.86, cy-ry*big), (cx-rx*.12, cy-ry*.8)])), r)
        c.fill(S(c.poly([(cx-rx*.82, cy-ry*.5), (cx-rx*.78, cy-ry*(big-.3)), (cx-rx*.36, cy-ry*.8)])), pink if k == 'cat' else '#5a2a2c')
    if e == 'tuft':
        c.part(S(c.poly([(cx-rx*.96, cy-ry*.1), (cx-rx*1.06, cy-ry*1.4), (cx-rx*.2, cy-ry*.82)])), r)

def head(c, k, cx, cy, rx, ry, eye, mood='normal'):
    d = K[k]; S = lambda m: c.sym(m, cx); L = d['lite']; fur = ramp(d['fur']); small = eye == 'dot'
    if k == 'lion':
        m = c.ell(cx, cy+ry*.02, rx*1.16, ry*1.24)
        for i in range(14):
            a = i/14*6.2832+.22; m |= c.ell(cx+np.cos(a)*rx*1.12, cy+np.sin(a)*ry*1.2, rx*.25, rx*.25)
        c.part(S(m), '#a8502c')
    ears(c, k, cx, cy, rx, ry, False)
    h = c.ell(cx, cy, rx, ry, 2.5)
    if k == 'hamster': h |= c.ell(cx, cy+ry*.3, rx*1.1, ry*.72, 2.4)
    if k == 'fox': h |= S(c.poly([(cx-rx*1.12, cy+ry*.42), (cx-rx*.8, cy-ry*.35), (cx-rx*.3, cy+ry*.8)]))
    c.part(h, fur, k=(.72, -.66))
    F = lambda m, col: c.fill(m & h, col)
    # 무늬
    if k == 'dog':
        F(c.ell(cx+rx*.42, cy-ry*.1, rx*.36, ry*.5), d['earc']); F(c.ell(cx, cy-ry*.75, rx*.12, ry*.5), L)
        F(c.ell(cx, cy+ry*.48, rx*.52, ry*.46), L)
    if k == 'rabbit': F(c.ell(cx, cy+ry*.45, rx*.42, ry*.36), L)
    if k == 'hamster':
        F(S(c.ell(cx-rx*.56, cy+ry*.44, rx*.52, ry*.52)), L); F(c.ell(cx, cy+ry*.4, rx*.4, ry*.5), L); F(c.ell(cx, cy-ry*.7, rx*.1, ry*.5), '#a5632c')
    if k == 'cat':
        F(c.ell(cx, cy+ry*.5, rx*.5, ry*.42), L); s = '#5c6178'
        for x in (0, -.3): F(S(c.rect(round(cx+x*rx)-(1 if x == 0 or small else 1), cy-ry, 1 if small else 2 if x else 1, ry*(.5 if x == 0 else .36))), s)
        F(S(c.rect(cx-rx, round(cy+ry*.12), rx*.24, 1)), s); F(S(c.rect(cx-rx, round(cy+ry*.12)+3, rx*.2, 1)), s)
    if k == 'fox': F(S(c.poly([(cx-rx*1.2, cy+ry*.2), (cx-rx*.5, cy+ry*.12), (cx, cy+ry*.45), (cx, cy+ry*1.1), (cx-rx, cy+ry*1.1)])), L)
    if k in ('bear', 'lion'): F(c.ell(cx, cy+ry*.46, rx*.44, ry*.42), L)
    if k == 'owl':
        F(S(c.ell(cx-rx*.44, cy+ry*.04, rx*.5, ry*.62)), L); F(c.poly([(cx-rx*.3, cy-ry), (cx+rx*.3, cy-ry), (cx, cy+ry*.05)]), '#6d5070')
    ears(c, k, cx, cy, rx, ry, True)
    # 표정
    ex = max(3, round(rx*(.42 if k != 'owl' else .42))); ey = int(round(cy+ry*.0)); X = int(cx)
    def eyes(f):                       # f(x 왼쪽끝, 방향)
        f(X-ex-1, -1); f(X+ex-(1 if not small else 0), 1)
    blush = '#f58f86'
    if small:
        for sx, x in ((-1, X-ex-1), (1, X+ex-1)):
            if mood == 'happy': c.p(x, ey, INK, 2, 1); c.p(x-(sx < 0), ey+1, INK); c.p(x+1+(sx > 0), ey+1, INK)
            elif mood == 'wait': c.p(x, ey+1, INK, 2, 1)
            else: c.p(x, ey, INK, 2, 2 if eye == 'dot' else 3)
            if mood == 'angry': c.p(x-(sx < 0), ey-2 + (0 if sx < 0 else 1), INK, 2); c.p(x+1, ey-1 - (0 if sx < 0 else 1), INK, 2) 
        c.p(X-ex-3, ey+3, blush, 2); c.p(X+ex+1, ey+3, blush, 2)
    else:
        W = 3
        for sx, x in ((-1, X-ex-2), (1, X+ex-1)):
            if mood == 'happy':
                c.p(x, ey, INK, 3); c.p(x-1, ey+1, INK, 1, 2); c.p(x+3, ey+1, INK, 1, 2)
            elif eye == 'lid':          # 반쯤 감은 멋쟁이 눈
                q = 4; x -= sx < 0
                c.p(x, ey-2, INK, q, 1); c.p(x, ey-1, '#ffffff', q, 5); c.p(x, ey-1, mix(d['fur'], INK, .35), q, 0 if mood == 'angry' else 1 if mood != 'wait' else 3)
                c.p(x+(1 if sx < 0 else 1), ey+(0 if mood != 'wait' else 2), INK, 2, 4 if mood != 'wait' else 2)
                c.p(x+1, ey+1 if mood != 'wait' else ey+2, '#ffffff'); c.p(x-(sx < 0), ey-2, INK, 5 if sx < 0 else 5)
            elif mood == 'wait':
                c.p(x-1, ey+1, INK, 5); c.p(x, ey+2, INK, 3, 2)
            else:
                c.p(x, ey-1, INK, 3, 5); c.p(x+(0 if sx < 0 else 0), ey-1, '#ffffff', 1, 2); c.p(x+2, ey+3, '#6c4a5c')
            if mood == 'angry':
                for i in range(5):
                    yy = ey-5+(i//2 if sx < 0 else (4-i)//2); c.p(x-1+i, yy, INK, 1, 2)
        if k != 'owl':
            by = ey+5; c.p(X-ex-4, by, blush, 3, 2); c.p(X+ex+1, by, blush, 3, 2)
    # 코와 입
    ny = int(round(cy+ry*.3)) if not small else ey+2
    nose = '#e8788a' if k in ('rabbit', 'cat', 'hamster') else INK
    if k == 'owl':
        c.part(c.poly([(cx-rx*.16-1, ny-2), (cx+rx*.16+1, ny-2), (cx, ny+ry*.3+1)]), '#f2a83c', line=not small)
        if mood == 'happy' and not small: c.p(X-1, ny+4, '#c04848', 2, 2)
        return
    if small:
        c.p(X-1, ny, nose, 2)
        if mood == 'happy': c.p(X-1, ny+2, '#c04848', 2, 2)
        elif mood == 'angry': c.p(X-1, ny+2, INK, 2)
        else: c.p(X-1, ny+1, INK, 2) if k in ('dog', 'bear', 'lion') else None
        return
    c.p(X-2, ny, nose, 4); c.p(X-1, ny+1, nose, 2)
    m = ny+3
    if mood == 'happy':
        c.p(X-3, m, INK, 6); c.p(X-3, m+1, '#8e2c3c', 6); c.p(X-2, m+2, '#f0707c', 4); c.p(X-1, m+3, INK, 2); c.p(X-3, m+2, INK); c.p(X+2, m+2, INK); c.p(X-2, m+3, INK, 4)
    elif mood == 'angry': c.p(X-2, m, INK, 4); c.p(X-3, m+1, INK); c.p(X+2, m+1, INK)
    elif mood == 'wait': c.p(X-2, m+1, INK, 4)
    else: c.p(X-1, ny+2, INK, 2); c.p(X-3, m, INK, 2); c.p(X+1, m, INK, 2); c.p(X-4, m-1, INK); c.p(X+3, m-1, INK)
    if k == 'rabbit' and mood != 'happy': c.p(X-1, m+1, '#ffffff', 2, 2)
    if k == 'cat':
        for sx in (-1, 1): 
            x0 = X-int(rx)-1 if sx < 0 else X+int(rx)-3
            c.p(x0, ny+1, '#ffffff', 4)
def extras(c, k, cx, cy, rx, ry, mood, small=False):
    X = int(cx)
    if k == 'fox':                                     # 평론가: 베레모와 외알 안경
        t = cy-ry*.98
        c.part(c.ell(cx+rx*.12, t, rx*.68, max(2.5, ry*.27)), '#b03848'); c.p(X+int(rx*.12), int(t-ry*.27)-2, '#7a2434', 2, 2)
        if not small:
            q = 5; ex = X+round(rx*.42)+.5
            ring = c.ell(ex, cy+1.5, q, q) & ~c.ell(ex, cy+1.5, q-1.1, q-1.1); c.fill(ring, '#f4c84c')
            for i in range(5): c.p(int(ex)+4, int(cy)+5+i*2, '#f4c84c')
    if k == 'rabbit':                                  # 급한 손님: 땀 / 헤드밴드
        y = int(cy-ry*.62); w = int(rx*.86)
        m = c.rect(cx-w, y, 2*w, 2 if small else 3); c.fill(m & (c.a[..., 3] > 0), '#e8574a')
    if mood == 'wait' and not small:
        c.art(X+int(rx)+2, int(cy-ry)-1, ['..a..', '.aba.', 'abbba', 'abbba', '.aaa.'], {'a': '#3f86c8', 'b': '#a8dcf8'})
    if mood == 'angry' and not small:
        c.art(X+int(rx)-1, int(cy-ry)-4, ['.r.r.', 'rr.rr', '.....', 'rr.rr', '.r.r.'], {'r': '#e23b3b'})
def cloth(c, k, cx, y, w, small=False):
    """목 아래 y부터 옷 소품"""
    X = int(cx); y = int(y)
    if k in ('bear', 'lion', 'owl'):                   # 심사단: 셔츠, 나비넥타이, 메달
        c.fill(c.poly([(cx-w*.3, y), (cx+w*.3, y), (cx, y+w*.7)]) & (c.a[..., 3] > 0), '#fbf4e6')
        t = '#e23b4b'
        if small: c.p(X-2, y+1, t, 4, 1); return
        c.art(X-4, y+1, ['aa....aa', 'aaabbaaa', 'aaabbaaa', 'aa....aa'], {'a': t, 'b': '#8e1f34'})
        c.art(X+int(w*.5)-2, y+7, ['yyy', 'yoy', 'yyy'], {'y': '#ffd34f', 'o': '#c98a1c'})
    elif not small:
        if k == 'dog': c.p(X-6, y+1, '#e23b4b', 12, 2); c.p(X-1, y+3, '#ffd34f', 2, 3)
        if k == 'cat': c.art(X-5, y, ['pp......pp', 'pppp..pppp', '.ppprrppp.', 'pppp..pppp', 'pp......pp'], {'p': '#ffd34f', 'r': '#c98a1c'})
        if k == 'hamster': c.p(X-1, y+2, '#fff4de', 2, 2); c.p(X-1, y+6, '#fff4de', 2, 2)
        if k == 'fox': c.p(X-6, y, '#f4c84c', 12, 3); c.p(X+2, y+3, '#f4c84c', 4, 6); c.p(X+2, y+8, '#c98a1c', 4, 1)
        if k == 'rabbit': c.p(X-1, y+1, '#fff', 2, 12)

# ---- 손님 세 안
def bust(k, mood='normal'):                            # A: 48x56, 2등신 흉상, 진한 외곽선
    c = Px(48, 56, '#3b2230'); cx, cy, rx, ry = 24, 30, 15, 12.5; d = K[k]
    c.part(c.rr(10, 43, 28, 20, 8), d['top']); 
    for sx in (-1, 1): c.part(c.rr(24+sx*13-3.0, 47, 6, 14, 3), d['top'])
    cloth(c, k, cx, 44, 14); head(c, k, cx, cy, rx, ry, 'round', mood); extras(c, k, cx, cy, rx, ry, mood); return c
def slim(k, mood='normal'):                            # B: 48x72, 3등신 상반신, 반쯤 감은 눈
    c = Px(48, 72, 'self'); cx, cy, rx, ry = 24, 29, 12.5, 12.5; d = K[k]; T = ramp(d['top'], '#1e1048', '#ffd0e8')
    c.part(c.rect(18, 38, 12, 10), d['fur'])
    c.part(c.poly([(20, 45), (28, 45), (38, 49), (36, 74), (12, 74), (10, 49)]), T, k=(.8, -.7))
    for sx in (-1, 1): c.part(c.poly([(24+sx*10, 48), (24+sx*15, 50), (24+sx*17, 72), (24+sx*12, 73)]), T)
    if k in ('dog', 'hamster', 'rabbit', 'cat'):       # 가죽 재킷 / 교복 재킷
        body = c.a[..., 3] > 0
        c.fill(c.poly([(19, 45), (29, 45), (24, 60)]) & body, '#fbf4e6'); c.part(c.sym(c.poly([(18, 45), (21, 45), (24, 60), (20, 57), (15, 51)])), mix(d['top'], '#ffffff', .28))
        c.p(24, 60, mix(d['top'], INK, .5), 1, 12)
        for y in (62, 67): c.p(26, y, '#ffd34f', 1, 2)
    else: cloth(c, k, cx, 46, 12)
    head(c, k, cx, cy, rx, ry, 'lid', mood)
    if k == 'dog':                                     # 리젠트 머리
        c.part(c.ell(22, 17, 9, 4) | c.ell(30, 15, 5, 4), '#4a2a3c')
    if k == 'cat': c.part(c.sym(c.ell(29, 14.5, 3.6, 2.6), 33), '#ff5d9e'); c.p(32, 14, '#c0307a', 2, 2)
    extras(c, k, cx, cy, rx, ry, mood); return c
def tiny(k, mood='normal'):                            # C: 28x36, 꼬마 전신, 점 눈
    c = Px(28, 36, 'self'); cx, cy, rx, ry = 14, 17, 8.4, 7; d = K[k]; f = ramp(d['fur'])
    if k in ('fox', 'cat', 'dog', 'lion'): 
        c.part(c.ell(22.5, 28, 3.6 if k == 'fox' else 2, 3.4), f); 
        if k == 'fox': c.p(23, 25, d['lite'], 2, 2)
        if k == 'lion': c.p(22, 24, '#a8502c', 3, 2)
    for x in (10, 15): c.part(c.rect(x, 31, 3, 4), f, shade=False)
    c.part(c.rr(8, 22, 12, 11, 4), d['top'])
    for x in (6.5, 18.5): c.part(c.rr(x, 24, 3, 6, 1.4), f)
    cloth(c, k, cx, 23, 6, True); head(c, k, cx, cy, rx, ry, 'dot', mood); extras(c, k, cx, cy, rx, ry, mood, True)
    if k == 'dog': c.p(11, 24, '#e23b4b', 6, 1)
    return c
STY = {'A': bust, 'B': slim, 'C': tiny}
