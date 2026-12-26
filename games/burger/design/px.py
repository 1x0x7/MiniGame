"""도트 그리기 도구. 좌표는 픽셀 단위, 픽셀 중심(+0.5)으로 판정해 좌우 대칭이 유지된다."""
import numpy as np
from PIL import Image

def hx(c):
    c = c.lstrip('#'); c = c if len(c) == 6 else ''.join(x*2 for x in c); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t):
    a, b = hx(a), hx(b); return '#%02x%02x%02x' % tuple(round(x+(y-x)*t) for x, y in zip(a, b))
def ramp(base, warm='#3a1c3c', light='#fff3c8'):
    return [mix(base, warm, .32), base, mix(base, light, .38)]

class Px:
    def __init__(s, w, h, line='#3b2230'):
        s.w, s.h, s.line = w, h, line            # line: 색 | 'self'(면 색을 어둡게) | None
        s.a = np.zeros((h, w, 4), np.uint8)
        s.Y, s.X = np.mgrid[0:h, 0:w] + .5
    # --- 모양 (참/거짓 배열)
    def ell(s, cx, cy, rx, ry, n=2):
        return np.abs((s.X-cx)/rx)**n + np.abs((s.Y-cy)/ry)**n <= 1
    def rect(s, x, y, w, h):
        return (s.X > x) & (s.X < x+w) & (s.Y > y) & (s.Y < y+h)
    def rr(s, x, y, w, h, r=2):
        m = s.rect(x, y, w, h)
        for cx, cy, qx, qy in ((x+r, y+r, -1, -1), (x+w-r, y+r, 1, -1), (x+r, y+h-r, -1, 1), (x+w-r, y+h-r, 1, 1)):
            q = ((s.X-cx)*qx > 0) & ((s.Y-cy)*qy > 0)
            m &= ~(q & ((s.X-cx)**2+(s.Y-cy)**2 > r*r))
        return m
    def poly(s, pts):
        m = np.zeros((s.h, s.w), bool); n = len(pts)
        for i in range(n):
            (x1, y1), (x2, y2) = pts[i], pts[(i+1) % n]
            if y1 == y2: continue
            m ^= ((y1 > s.Y) != (y2 > s.Y)) & (s.X < (x2-x1)*(s.Y-y1)/(y2-y1)+x1)
        return m
    def sym(s, m, cx=None):
        cx = s.w/2 if cx is None else cx
        out = m.copy(); sh = int(round(2*cx)); xs = np.nonzero(m)
        x2 = sh-1-xs[1]; ok = (x2 >= 0) & (x2 < s.w); out[xs[0][ok], x2[ok]] = True
        return out
    # --- 칠하기
    def fill(s, m, c):
        s.a[m] = (*hx(c), 255)
    def part(s, m, r, line=True, shade=True, k=(.52, -.62)):
        """r = [어두움, 기본, 밝음]. 외곽선을 먼저 두르고 왼쪽 위 빛으로 3단 채색."""
        if isinstance(r, str): r = ramp(r)
        if not m.any(): return m
        if line and s.line:
            o = np.zeros_like(m)
            o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]
            s.fill(o & ~m, mix(r[0], '#24102a', .42) if s.line == 'self' else s.line)
        s.fill(m, r[1])
        if shade:
            ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1
            v = (s.X-(x0+x1)/2)/max(1, (x1-x0)/2)*.42 + (s.Y-(y0+y1)/2)/max(1, (y1-y0)/2)*.9
            s.fill(m & (v > k[0]), r[0]); s.fill(m & (v < k[1]), r[2])
        return m
    def p(s, x, y, c, w=1, h=1):
        s.a[max(0, y):max(0, y+h), max(0, x):max(0, x+w)] = (*hx(c), 255)
    def art(s, x, y, rows, pal):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in pal and 0 <= y+j < s.h and 0 <= x+i < s.w: s.p(x+i, y+j, pal[ch])
    def put(s, o, x, y):
        o = o.a if isinstance(o, Px) else o
        for j in range(o.shape[0]):
            for i in range(o.shape[1]):
                if o[j, i, 3] and 0 <= y+j < s.h and 0 <= x+i < s.w: s.a[y+j, x+i] = o[j, i]
    def glow(s, m, c, t):
        s.a[m, :3] = (s.a[m, :3]*(1-t) + np.array(hx(c))*t).astype(np.uint8)
    def img(s): return Image.fromarray(s.a)

FONT = {'A':'.##.#..######..##..#','B':'###.#..####.#..####.','E':'#####...###.#...####','G':'.####...#.###..#.###',
 'I':'###.#..#..#.###','N':'#..###.##.###..##..#','O':'.##.#..##..##..#.##.','P':'###.#..####.#...#...','R':'###.#..####.#.#.#..#',
 'S':'.####....##....####.','T':'###.#..#..#..#.','U':'#..##..##..##..#.##.','D':'###.#..##..##..####.','L':'#...#...#...#...####',
 'M':'#...###.###.#.##...##...#','W':'#...##...##.#.###.###...#','F':'#####...###.#...#...','Y':'#.##.#.#..#..#.',' ':'..........'}
def text(c, x, y, s, col, big=1):
    for ch in s:
        g = FONT[ch]; w = len(g)//5
        for i, q in enumerate(g):
            if q == '#': c.p(x+i % w*big, y+i//w*big, col, big, big)
        x += (w+1)*big
    return x
