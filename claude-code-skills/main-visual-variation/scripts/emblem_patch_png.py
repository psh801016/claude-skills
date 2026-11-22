# 2026-11-19 환황해 엠블럼 교체: 맵 PNG 의 옛 엠블럼(남색 고리 원)을 찾아 같은 지름의 새 공식 엠블럼으로 덮는다.
# 사용: python patch_maps.py <map폴더> <출력폴더> [--write]   (--write 없으면 출력폴더에 미리보기만)
import sys, os, numpy as np, cv2, fitz
from PIL import Image
MAP, OUT = sys.argv[1], sys.argv[2]; WRITE = '--write' in sys.argv
EMB = r'X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/엠블럼(공식상표등록).ai'
FILES = ['6m.png','LED1.png','데스크1.png','데스크2.png','데스크3.png','데스크4.png','등록앞판.png','양쪽LED2.png','포토존.png','포토존2.png','홍보부스백월.png']
for a_ in sys.argv:
    if a_.startswith('--files='): FILES = a_[8:].split(',')
ep = fitz.open(EMB)[0]
def emblem(d):
    z = d / ep.rect.width
    pm = ep.get_pixmap(matrix=fitz.Matrix(z * 4, z * 4), alpha=True)   # 4배로 뽑아 줄여 가장자리 매끈하게
    return Image.frombytes('RGBA', (pm.width, pm.height), pm.samples).resize((d, d), Image.LANCZOS)
ALL = []
def find(a):
    gray = a.mean(axis=2)
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    m = ((r < 90) & (g < 80) & (b > 45) & (b - r > 8) & (b - g > 12)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    best = None
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if w < 12 or abs(w - h) > max(2, 0.08 * w): continue
        fill = area / (w * h)
        if not (0.25 < fill < 0.75): continue          # 고리+글자: 속이 빈 원
        cc = gray[y + int(h*0.35):y + int(h*0.65), x + int(w*0.35):x + int(w*0.65)]
        if cc.size == 0 or cc.mean() < 110: continue      # 가운데는 밝은 지구본이어야(양복 같은 어두운 덩어리 제외)
        if best is None or w > best[2]: best = (x, y, w, h, fill)
        ALL.append((x, y, w, h, fill))
    return best
for f in FILES:
    p = os.path.join(MAP, f); im = Image.open(p); mode = im.mode
    a = np.asarray(im.convert('RGB')); ALL.clear(); c = find(a)
    if not c: print('못찾음', f); continue
    base = im.convert('RGBA')
    for (x, y, w, h, fill) in (ALL if '--all' in sys.argv else [c]):   # --all: 엠블럼 여러 개(컨펌 jpg)
        d = max(w, h) + 2; cx, cy = x + w / 2, y + h / 2
        base.alpha_composite(emblem(d), (int(round(cx - d / 2)), int(round(cy - d / 2)))); print('  ', f, x, y, w, h)
    res = base.convert(mode) if mode != 'RGBA' else base
    print(f, im.size, mode, '원', x, y, w, h, 'fill', round(fill, 2))
    pad = int(d * 0.6)
    box = (max(0, x - pad), max(0, y - pad), min(im.width, x + w + pad), min(im.height, y + h + pad))
    Image.fromarray(np.hstack([np.asarray(im.convert('RGB').crop(box)), np.asarray(res.convert('RGB').crop(box))])).save(os.path.join(OUT, 'cmp_' + f))
    if WRITE: res.save(p, quality=95) if p.lower().endswith('.jpg') else res.save(p)
