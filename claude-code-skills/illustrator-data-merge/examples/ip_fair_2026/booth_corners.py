# 최종 배치도(pptx 도형 위치)로 부스마다 통로 쪽 열린 면을 세어 간판 장수를 낸다: 장수 = 부스 수 + 열린 면 - 1
# 2026-11-25 ASURA님 "가운데는 1장, 모서리만 2장" — 담당자 카톡(B29 3·B30 1 등)과 고객 합계(C138~187=63 등)로 검산
import re, sys, json
rows = [l.split('\t') for l in open(sys.argv[1], encoding='utf-8').read().split('\n')]
U = 108000
B, O = [], []
for t, l, tp, w, h, c, st in rows:
    l, tp, w, h = map(int, (l, tp, w, h))
    m = re.match(r'^([A-D])0*(\d+)(?:\s*~\s*[A-D]?0*(\d+))?', t)
    if m:
        a, b = int(m.group(2)), int(m.group(3) or m.group(2))
        B.append(dict(z=m.group(1), ns=list(range(min(a, b), max(a, b) + 1)), r=(l, tp, l + w, tp + h), t=t))
    elif w * h < (9906000 * 6858000) * 0.3 and c not in ('?', ''):   # 채운 도형(다른 부스·무대·가림막)은 막힌 쪽
        O.append((l, tp, l + w, tp + h))
allr = [b['r'] for b in B]
HB = (min(r[0] for r in allr), min(r[1] for r in allr), max(r[2] for r in allr), max(r[3] for r in allr))
def inside(x, y, r): return r[0] < x < r[2] and r[1] < y < r[3]
def blocked(x, y, me):
    if x <= HB[0] or y <= HB[1] or x >= HB[2]: return True   # 홀 왼쪽·위·오른쪽 끝 = 벽 (아래는 통로 — B01·B05 요청 2장)
    return any(inside(x, y, r) for r in allr + O if r is not me)
def open_sides(b):
    l, t, r, bt = b['r']; e = U // 4; res = {}
    for k, pts in {'L': [(l - e, t + (bt - t) * f) for f in (.15, .5, .85)], 'R': [(r + e, t + (bt - t) * f) for f in (.15, .5, .85)],
                   'T': [(l + (r - l) * f, t - e) for f in (.1, .3, .5, .7, .9)], 'B': [(l + (r - l) * f, bt + e) for f in (.1, .3, .5, .7, .9)]}.items():
        fr = sum(not blocked(x, y, b['r']) for x, y in pts) / len(pts)
        if fr >= 0.5: res[k] = round(fr, 2)   # 가림막이 조금 걸친 면(C196 오른쪽)은 열린 면
    return res
# 섬(맞닿은 부스 묶음) 바깥 테두리에 있는 열린 면만 센다 — 섬 안의 빈칸·기둥 자리(A22 양옆, C55·C56 사이, C51 뒤)는 가운데
# (ASURA님 2026-11-25 "이런거 한개라고 중간이니까", "기둥 있어도 중간이면 1개")
T = U // 20
def touch(a, b):
    ox = min(a[2], b[2]) - max(a[0], b[0]); oy = min(a[3], b[3]) - max(a[1], b[1])
    return (ox > U // 4 and abs(oy) <= T) or (oy > U // 4 and abs(ox) <= T)   # 모서리만 살짝 닿은 건(C122·C123) 다른 섬
par = list(range(len(B)))
def f(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
for i in range(len(B)):
    for j in range(i + 1, len(B)):
        if touch(B[i]['r'], B[j]['r']): par[f(i)] = f(j)
box = {}
for i, b in enumerate(B):
    r = b['r']; k = f(i); q = box.get(k, r); box[k] = (min(q[0], r[0]), min(q[1], r[1]), max(q[2], r[2]), max(q[3], r[3]))
for i, b in enumerate(B):
    ib = box[f(i)]; r = b['r']; b['island'] = f(i)
    edge = {'L': abs(r[0] - ib[0]) <= T, 'T': abs(r[1] - ib[1]) <= T, 'R': abs(r[2] - ib[2]) <= T, 'B': abs(r[3] - ib[3]) <= T}
    b['edge'] = edge
out = []
for b in B:
    o = {k: v for k, v in open_sides(b).items() if b['edge'][k]}; b['open'] = o; b['signs'] = len(b['ns']) + max(len(o) - 1, 0)
    out.append(b)
json.dump([{k: v for k, v in b.items()} for b in out], open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
print('OK', len(out))
