"""매장 세 안. 320x180. 뒤(back)와 앞 카운터(front)를 나눠 그 사이에 손님을 세운다.
벽 0~106, 바닥 106~140, 카운터 윗면 138~166, 카운터 앞면 166~180."""
from px import *
from food import burger, side, MENU
R = np.random.RandomState
def tile(c, x, y, w, h, tw, th, a, b, stag=0):
    c.fill(c.rect(x, y, w, h), a)
    for j, yy in enumerate(range(y, y+h, th)):
        c.p(x, yy+th-1, b, w, 1)
        for xx in range(x-(j % 2)*stag, x+w, tw):
            if xx >= x: c.p(xx, yy, b, 1, min(th, y+h-yy))
def plant(c, x, y, pot, s=1, leaf='#5aa04a'):
    g = R(x); 
    for i in range(9): c.part(c.ell(x+g.randint(-7, 8)*s, y-9*s-g.randint(0, 9)*s, 3.4*s, 2.6*s), leaf)
    c.part(c.poly([(x-5*s, y-7*s), (x+5*s, y-7*s), (x+3.4*s, y), (x-3.4*s, y)]), pot)
def bottle(c, x, y, col):
    c.part(c.rr(x, y-11, 6, 11, 1.6), col); c.part(c.poly([(x+1.5, y-11), (x+4.5, y-11), (x+3.6, y-15), (x+2.4, y-15)]), col, shade=False); c.p(x+1, y-7, '#fff6e8', 4, 3)
def register(c, x, y, col):
    c.part(c.rr(x, y-14, 28, 14, 2), col); c.part(c.poly([(x+3, y-14), (x+25, y-14), (x+22, y-24), (x+6, y-24)]), col)
    c.p(x+8, y-22, '#24384a', 12, 5); c.p(x+9, y-21, '#7cf0c0', 7, 1); c.p(x+9, y-19, '#7cf0c0', 4, 1)
    for i in range(5):
        for j in range(2): c.p(x+5+i*4, y-11+j*3, '#fff6e8' if i < 4 else '#f0605a', 2, 2)
    c.p(x+3, y-4, mix(col, '#24102a', .5), 22, 1)
def board(c, x, y, w, h, frame, face, chalk):
    c.part(c.rect(x, y, w, h), frame); c.fill(c.rect(x+2, y+2, w-4, h-4), face)

# ---------------- A 골목 수제버거집: 낮, 벽돌과 나무
def shopA():
    b = Px(320, 180, '#3b2230'); g = R(3)
    c = b; tile(c, 0, 0, 320, 78, 12, 6, '#f0d3a6', '#dcb684', 6)
    for i in range(46): c.p(g.randint(0, 26)*12+1-(0), 0, '#f0d3a6')
    for i in range(60):
        j = g.randint(13); x = g.randint(27)*12-(j % 2)*6+1; c.p(max(0, x), j*6, g.choice(['#e6c08c', '#f7e0ba', '#e0ac7a']), 11 if x >= 0 else 5, 5)
    c.fill(c.rect(0, 76, 320, 30), '#a8623a')                 # 나무 징두리벽
    for x in range(0, 320, 16): c.p(x, 79, '#8a4a2c', 1, 27); c.p(x+1, 79, '#c07a4a', 1, 27)
    c.p(0, 76, '#d89a5e', 320, 3); c.p(0, 79, '#7a3e28', 320, 1); c.p(0, 103, '#7a3e28', 320, 3)
    tile(c, 0, 106, 320, 34, 32, 8, '#c98a54', '#a86a3c', 16)
    # 창문과 거리
    c.part(c.rect(20, 14, 96, 58), '#8a4a2c', shade=False); m = c.rect(24, 18, 88, 50); c.fill(m, '#9fdcf0')
    F = lambda q, col: c.fill(q & m, col)
    for cx, cy in ((44, 28), (92, 24)): F(c.ell(cx, cy, 11, 4) | c.ell(cx-4, cy-3, 5, 4), '#ffffff')
    for x, w, h, col in ((24, 20, 26, '#e8a488'), (46, 16, 34, '#f4d69a'), (64, 22, 22, '#d8848c'), (88, 24, 30, '#a8c8b0')):
        F(c.rect(x, 62-h, w, h), col); F(c.rect(x-1, 60-h, w+2, 3), mix(col, '#5a2a3c', .5))
        for yy in range(66-h, 58, 8):
            for xx in range(x+3, x+w-4, 7): F(c.rect(xx, yy, 3, 4), '#fff3b8')
    F(c.rect(24, 60, 88, 8), '#8fbf62'); F(c.ell(85, 54, 7, 8), '#5aa04a'); F(c.ell(83, 51, 3, 3), '#8ccc62'); F(c.rect(84, 60, 2, 4), '#7a4a30')
    c.p(67, 18, '#8a4a2c', 2, 50); c.p(24, 42, '#8a4a2c', 88, 2); c.p(24, 18, '#d8f4fa', 88, 1); c.part(c.rect(17, 70, 102, 4), '#d89a5e', shade=False)
    for i in range(10): c.part(c.rect(18+i*10, 8, 10, 9) | c.ell(23+i*10, 17, 5, 3), '#e2483c' if i % 2 == 0 else '#fff3dc', line=False)
    c.p(18, 7, '#3b2230', 100, 1)
    # 칠판 메뉴
    board(c, 135, 10, 58, 46, '#8a4a2c', '#2e4a44', 0); text(c, 144, 15, 'BURGER', '#fff3c8', 1); c.p(144, 21, '#f0a85a', 28, 1)
    for i in range(4):
        y = 26+i*7; c.p(140, y, ['#ffcf4a', '#8cd46a', '#ff8a68', '#fff3dc'][i], 4, 3); c.p(147, y+1, '#c8dcd0', [20, 24, 17, 22][i], 1); c.p(178, y, '#fff3c8', 7, 2)
    # 선반
    for y in (32, 58):
        c.part(c.rect(208, y, 60, 4), '#b06a3c', shade=False); c.p(208, y, '#d89a5e', 60, 1)
    for i, q in enumerate(('#e23b34', '#f5bf1e', '#fff3d6', '#7a2e1c')): bottle(c, 212+i*9, 31, q)
    plant(c, 258, 31, '#e8825a'); 
    for x in (212, 226): c.part(c.rr(x, 46, 11, 11, 2), '#cfe8ea'); c.p(x+1, 51, '#7ea436' if x == 212 else '#e8483c', 9, 5); c.p(x, 45, '#b06a3c', 11, 2)
    for i in range(4): c.part(c.rr(242, 55-i*3, 18, 3, 1), '#fff6e8', shade=False)
    # 문
    c.part(c.rect(278, 20, 40, 86), '#b8503c'); c.part(c.rect(284, 27, 28, 38), '#9fdcf0', shade=False); c.fill(c.poly([(288, 65), (300, 27), (306, 27), (294, 65)]), '#cdf0f8')
    c.part(c.rect(284, 72, 28, 26), '#9c3e30'); c.p(281, 68, '#ffd34f', 2, 5)
    c.part(c.rr(286, 40, 24, 11, 2), '#fff3dc', shade=False); text(c, 289, 43, 'OPEN', '#c0392b')
    # 조명
    for x in (126, 201): c.p(x, 0, '#3b2230', 1, 14); c.part(c.poly([(x-2, 14), (x+3, 14), (x+7, 21), (x-6, 21)]), '#e2483c'); c.p(x-2, 22, '#fff3b0', 5, 2)
    plant(c, 8, 110, '#e8825a', 1.3)
    f = Px(320, 180, '#3b2230'); c = f                         # 카운터
    c.fill(c.rect(0, 138, 320, 28), '#e0a468'); c.p(0, 137, '#3b2230', 320, 1); c.p(0, 138, '#f4c88c', 320, 2); c.p(0, 165, '#b87844', 320, 1)
    for i in range(40): c.p(g.randint(320), 141+g.randint(22), '#d0935a', 8+g.randint(16))
    c.fill(c.rect(0, 166, 320, 14), '#9c5434'); c.p(0, 166, '#6e3626', 320, 2)
    for x in range(0, 320, 40): c.p(x, 168, '#7a3e28', 1, 12); c.p(x+1, 168, '#b86c44', 1, 12); c.part(c.rect(x+6, 172, 29, 30), '#a85e3a')
    register(c, 284, 144, '#5aa8a0')
    c.part(c.rr(6, 132, 16, 12, 2), '#fff6e8'); c.p(9, 134, '#e2483c', 10, 2); c.part(c.rr(9, 127, 10, 6, 1), '#ffffff', shade=False)
    for x, q in ((27, '#e23b34'), (35, '#f5bf1e')): bottle(c, x, 145, q)
    return b, f

# ---------------- B 네온 다이너: 밤, 크롬과 네온
def neon(c, m, col, off=2):
    from_ = m.copy(); g1 = m.copy()
    for r, t in ((3, .16), (2, .22), (1, .3)):
        q = np.zeros_like(m)
        for dx in range(-r, r+1):
            for dy in range(-r, r+1):
                if dx*dx+dy*dy <= r*r+1: q |= np.roll(np.roll(m, dx, 1), dy, 0)
        c.glow(q, col, t)
    c.fill(m, mix(col, '#ffffff', .5))
def edge(m):
    i = m.copy(); i[1:] &= m[:-1]; i[:-1] &= m[1:]; i[:, 1:] &= m[:, :-1]; i[:, :-1] &= m[:, 1:]; return m & ~i
def tmask(c, x, y, s, big):
    t = Px(c.w, c.h); text(t, x, y, s, '#ffffff', big); return t.a[..., 3] > 0
def shopB():
    b = Px(320, 180, '#1a1238'); c = b; g = R(8)
    c.fill(c.rect(0, 0, 320, 84), '#34246a'); c.fill(c.rect(0, 0, 320, 12), '#241850')
    m = c.rect(0, 14, 320, 62); c.fill(m, '#1c1648')               # 긴 창과 야경
    for i, q in enumerate(('#231a56', '#2f2068', '#472a7c', '#6a388c', '#94488e')): c.fill(c.rect(0, 26+i*10, 320, 10), q)
    for i in range(50): c.p(g.randint(320), 15+g.randint(24), g.choice(['#ffffff', '#a8b8ff']))
    c.fill(c.ell(40, 30, 9, 9), '#ffe9b8'); c.fill(c.ell(44, 28, 8, 8), '#231a56')
    x = 0
    while x < 320:
        w = 12+g.randint(16); h = 14+g.randint(26); c.fill(c.rect(x, 76-h, w, h), g.choice(['#1a1240', '#221650', '#160e36']))
        for yy in range(79-h, 74, 5):
            for xx in range(x+2, x+w-3, 4):
                if g.rand() < .42: c.p(xx, yy, g.choice(['#ffd66a', '#ff9ac8', '#7ce8f0']), 2, 2)
        x += w+g.randint(4)
    for x in (0, 78, 238, 316): c.fill(c.rect(x, 12, 5, 66), '#8fa0c8'); c.p(x, 12, '#dce6ff', 1, 66); c.p(x+4, 12, '#50608c', 1, 66)
    for y in (12, 76): c.fill(c.rect(0, y, 320, 3), '#a8b8dc'); c.p(0, y, '#e8f0ff', 320, 1)
    for j in range(2):                                             # 체크 띠
        for i in range(54): c.fill(c.rect(i*6, 79+j*6, 6, 6), '#f4ecff' if (i+j) % 2 else '#2a1c58')
    c.fill(c.rect(0, 91, 320, 15), '#c23a78'); c.p(0, 91, '#ff7ab0', 320, 1); c.p(0, 105, '#5c1c54', 320, 1)
    for j in range(5):                                             # 원근 체크 바닥
        y = 106+[0, 4, 9, 16, 24][j]; h = [4, 5, 7, 8, 10][j]; z = 16+j*4
        k = (c.Y > y) & (c.Y < y+h); q = (np.floor((c.X-160)/z)+j) % 2 == 0
        c.fill(k & q, '#7cd8d0' if j > 1 else '#5cb8b8'); c.fill(k & ~q, '#2a1c58')
    # 소파석
    for x in (6, 246):
        c.part(c.rr(x, 72, 30, 40, 5), '#e23a6c'); c.part(c.rr(x+42, 72, 30, 40, 5), '#e23a6c')
        for xx in (x, x+42): [c.p(xx+5+i*7, 78, '#8c1c54', 1, 28) for i in range(4)]; c.p(xx+4, 75, '#ffb0c8', 22, 2)
        c.part(c.rect(x+20, 90, 32, 4), '#e8f0ff', shade=False); c.part(c.rect(x+34, 94, 4, 20), '#8fa0c8')
    # 네온 간판
    c.part(c.rr(92, 4, 136, 64, 6), '#1c1240', shade=False); neon(c, edge(c.rr(96, 8, 128, 56, 6)), '#ff4a9c')
    neon(c, tmask(c, 113, 14, 'BURGER', 3), '#ffd24a')
    neon(c, edge(c.ell(160, 48, 16, 10) & (c.Y < 47)), '#ffa03c'); neon(c, c.rect(143, 49, 34, 1), '#6cf07c'); neon(c, c.rect(144, 52, 32, 2), '#ff5a5a'); neon(c, edge(c.rr(145, 56, 30, 6, 3)), '#ffa03c')
    for sx in (-1, 1): neon(c, c.sym(c.poly([(112, 46), (124, 46), (124, 43), (131, 48.5), (124, 54), (124, 51), (112, 51)]), 160) & (c.X*sx > 160*sx), '#4ae8f0')
    # 주크박스
    m = c.part(c.rr(98, 74, 26, 36, 9), '#7a3ac0'); neon(c, edge(c.rr(101, 77, 20, 30, 7)), '#ffd24a'); c.part(c.rr(105, 82, 12, 9, 2), '#7ce8f0', shade=False)
    for i in range(4): c.p(105, 95+i*3, '#ff7ab0' if i % 2 else '#4ae8f0', 12, 1)
    # 둥근 등
    for x in (60, 260): c.p(x, 0, '#dce6ff', 1, 8); c.glow(c.ell(x+.5, 14, 14, 12), '#ffb0e0', .2); c.part(c.ell(x+.5, 13, 7, 6), ['#ff8ac8', '#ffd0ec', '#ffffff'])
    f = Px(320, 180, '#1a1238'); c = f
    c.fill(c.rect(0, 138, 320, 27), '#7ce0d8'); c.p(0, 137, '#1a1238', 320, 1); c.p(0, 138, '#d8fff8', 320, 2); c.p(0, 164, '#3c9ca8', 320, 1)
    for i in range(24): c.p(g.randint(320), 141+g.randint(21), '#b0f4ec', 3+g.randint(10))
    for i, q in enumerate(('#5c6c98', '#e8f0ff', '#a8b8dc', '#6c7cac', '#e8f0ff', '#5c6c98')): c.p(0, 165+i, q, 320, 1)
    c.fill(c.rect(0, 171, 320, 9), '#c22a66')
    for x in range(0, 320, 20): c.p(x, 171, '#7c1850', 1, 9); c.p(x+1, 171, '#ec5a90', 2, 9)
    register(c, 284, 144, '#ff6aa8')
    c.part(c.rr(6, 128, 17, 16, 3), '#c8d4f0'); c.p(9, 132, '#1a1238', 11, 6); c.p(10, 133, '#ffffff', 9, 4)
    for x, q in ((28, '#e23b34'), (36, '#f5bf1e')): bottle(c, x, 145, q)
    return b, f

# ---------------- C 숲속 푸드트럭: 트럭 창 너머로 내다본 숲
def shopC():
    b = Px(320, 180, 'self'); c = b; g = R(5)
    for y, q in ((0, '#8fd8e8'), (18, '#a8e2e8'), (34, '#c8eee0'), (48, '#e8f6d0')): c.fill(c.rect(0, y, 320, 90), q)
    for x, y in ((70, 26), (180, 18), (262, 32)): c.fill(c.ell(x, y, 16, 5) | c.ell(x-5, y-4, 7, 5) | c.ell(x+5, y-3, 6, 4), '#ffffff')
    c.fill(c.ell(60, 96, 90, 46), '#a8d8b0'); c.fill(c.ell(230, 100, 120, 48), '#98cea8')
    def pine(x, y, s, q):
        r = ramp(q, '#1c3a4c', '#f4f8a0'); c.fill(c.rect(x-2*s, y-5*s, 4*s, 6*s), '#7a4a38')
        for i in range(3):
            t = y-6*s-i*10*s; w = (14-i*3.4)*s; T = c.poly([(x-w, t), (x+w, t), (x, t-17*s)]); c.fill(T, r[1]); c.fill(T & (c.X > x+w*.15), r[0]); c.fill(T & (c.X < x-w*.3), r[2])
    for i in range(17): pine(i*20+g.randint(-4, 5), 92+g.randint(4), .8+g.rand()*.3, '#5fae88')
    for x, s in ((14, 1.5), (52, 1.15), (268, 1.2), (306, 1.55)): pine(x, 108, s, '#3d8c5c')
    c.fill(c.rect(0, 98, 320, 60), '#8ccc5c'); c.p(0, 98, '#b4e474', 320, 2)
    c.fill(c.poly([(140, 98), (176, 98), (236, 142), (84, 142)]), '#ecd49a'); c.fill(c.poly([(140, 98), (143, 98), (92, 142), (84, 142)]), '#cfae72')
    for i in range(70):
        x, y = g.randint(320), 101+g.randint(36)
        if tuple(c.a[y, x, :3]) == hx('#8ccc5c'): c.p(x, y, '#5fa844', 1, 2); c.p(x+1 if x < 319 else x, y+1, '#5fa844')
    for i in range(16):
        x, y = g.randint(316), 104+g.randint(30)
        if tuple(c.a[y, x, :3]) == hx('#8ccc5c'): c.p(x, y, g.choice(['#ffffff', '#ffd34f', '#ff9ab0']), 2, 2)
    # 캠핑 텐트, 피크닉 테이블, 버섯
    c.part(c.poly([(196, 106), (222, 76), (252, 106)]), '#f08a4c'); c.part(c.poly([(214, 106), (222, 80), (232, 106)]), '#5a3048', shade=False); c.p(221, 72, '#7a4a38', 2, 6); c.part(c.poly([(223, 71), (231, 74), (223, 77)]), '#e23b4b', shade=False)
    c.part(c.rect(66, 97, 44, 4), '#c88850'); c.part(c.rect(60, 106, 56, 3), '#c88850'); [c.part(c.rect(x, 101, 3, 13), '#9a5c38') for x in (74, 99)]
    c.put(side('C', 'cola').a[2:34:2, ::2], 80, 81)
    for x, y in ((30, 122), (40, 126), (286, 124)): c.part(c.rect(x-1.5, y, 3, 5), '#fff3dc'); c.part(c.ell(x, y, 5, 4) & (c.Y < y+1), '#e2483c'); c.p(x-2, y-2, '#fff', 1); c.p(x+1, y-3, '#fff', 2)
    f = Px(320, 180, '#4a2a3c'); c = f                            # 트럭 창틀, 어닝, 선반
    fr = c.rect(0, 0, 320, 180) & ~c.rr(12, 8, 296, 150, 7); c.fill(fr, '#f6e6c4'); c.fill(edge(c.rr(11, 7, 298, 152, 7)), '#4a2a3c')
    c.p(0, 0, '#fff6dc', 4, 180); c.p(8, 20, '#d8be90', 2, 120); c.p(311, 20, '#d8be90', 2, 120)
    for y in range(24, 136, 22): c.p(4, y, '#b09468', 2, 2); c.p(315, y, '#b09468', 2, 2)
    for i in range(16): c.part(c.rect(i*20, 0, 20, 12) | c.ell(i*20+10, 12, 10, 5), '#3fa08c' if i % 2 == 0 else '#fff3dc', line=False); c.fill(c.rect(i*20, 0, 20, 2), '#2c7468' if i % 2 == 0 else '#d8be90')
    e = edge(c.sym(np.logical_or.reduce([c.rect(i*20, -2, 20, 14) | c.ell(i*20+10, 12, 10, 5) for i in range(16)]))); c.fill(e & (c.Y > 12), '#4a2a3c')
    for x in range(14, 308):                                     # 알전구
        y = 23+int(round(5*np.sin((x-14)/294*np.pi*4)**2)); c.p(x, y, '#5a3a48')
        if x % 18 == 8: c.p(x-1, y+1, '#ffe48a', 3, 3); c.p(x, y+1, '#ffffff'); c.p(x-1, y+4, '#f4b83c', 3, 1)
    c.fill(c.rect(0, 138, 320, 28), '#d8a068'); c.p(0, 137, '#4a2a3c', 320, 1); c.p(0, 138, '#f0c890', 320, 2); c.p(0, 165, '#a87040', 320, 1)
    for i in range(40): c.p(g.randint(320), 141+g.randint(22), '#c48c56', 8+g.randint(14))
    c.fill(c.rect(0, 166, 320, 14), '#3fa08c'); c.p(0, 166, '#2c7468', 320, 2); c.p(0, 172, '#fff3dc', 320, 3); c.p(0, 175, '#2c7468', 320, 1)
    c.part(c.rr(284, 122, 26, 21, 2), '#fff3dc'); c.p(287, 125, '#24384a', 20, 12); c.p(289, 127, '#7cf0c0', 10, 1); c.p(289, 130, '#ffd34f', 14, 1); c.p(289, 133, '#7cf0c0', 7, 1); c.p(294, 143, '#4a2a3c', 6, 2)
    plant(c, 20, 146, '#e8825a'); 
    for x, q in ((32, '#e23b34'), (40, '#f5bf1e')): bottle(c, x, 145, q)
    return b, f
SHOP = {'A': shopA, 'B': shopB, 'C': shopC}
