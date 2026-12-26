"""python3 build.py  →  draft/ 에 도트 시트를 만든다. (필요: pillow, numpy)
customers-*.png  가로 8칸(강아지 토끼 햄스터 고양이 여우 곰 사자 부엉이), 세로 4칸(기본 기쁨 초조 화남)
burgers-*.png    52x64 칸, 메뉴 6종 / layers-*.png 52x30 칸, 재료 21종(가로 7칸)
sides-*.png      28x36 칸, 5종 / shop-*-back.png, shop-*-front.png 320x180"""
import os
from animals import *; from food import *; from shops import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'draft')
ING = ['bottom', 'top', 'bottom:plain', 'top:plain', 'patty:raw', 'patty:rare', 'patty', 'patty:burnt', 'chicken', 'lettuce', 'cheese', 'tomato', 'onion', 'pickle', 'bacon', 'egg']+['sauce:'+s for s in SAU]
def sheet(items, cols, cw, ch, name):
    W = Px(cols*cw, (len(items)+cols-1)//cols*ch)
    for i, o in enumerate(items): W.put(o, i % cols*cw+(cw-o.w)//2, (i//cols+1)*ch-o.a.shape[0])
    W.img().save(f'{D}/{name}.png', optimize=True)
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True)
    for s in 'ABC':
        o = STY[s]('dog'); sheet([STY[s](k, m) for m in ('normal', 'happy', 'wait', 'angry') for k in K], 8, o.w, o.h, 'customers-'+s)
        sheet([burger(s, m[2]) for m in MENU], 6, 52, 64, 'burgers-'+s)
        sheet([burger(s, [i]) for i in ING], 7, 52, 30, 'layers-'+s)
        sheet([side(s, k[0]) for k in SIDES], 5, 28, 36, 'sides-'+s)
        for n, l in zip(('back', 'front'), SHOP[s]()): l.img().save(f'{D}/shop-{s}-{n}.png', optimize=True)
