"""간판 한 장씩 원본·출력 차이(평균) — 가장 큰 장 3개를 본다. 덩어리 차이(로고 빠짐 등)면 평균이 크게 튄다."""
import fitz, sys, numpy as np
from PIL import Image
src, dst, key = sys.argv[1:4]
a, b = fitz.open(src)[0], fitz.open(dst)[0]
rows = [l.split("\t") for l in open(f"{key}/pos.tsv", encoding="utf-8").read().splitlines()[1:]]
def g(pg, r):
    p = pg.get_pixmap(matrix=fitz.Matrix(1.2, 1.2), clip=r); return np.asarray(Image.frombytes("RGB", (p.width, p.height), p.samples)).astype(int)
res = []
for r in rows:
    R = fitz.Rect(*map(float, r[1:5])); d = np.abs(g(a, R) - g(b, R)).max(2)
    res.append((round(d.mean(), 1), round((d > 60).mean() * 100, 2), r[0]))
res.sort(reverse=True)
print(f"SIGN {key} {len(res)}장 · 평균차 최대 {res[0]} · 다음 {res[1:3]} · 전체 평균 {np.mean([x[0] for x in res]):.1f}")
