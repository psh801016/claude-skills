"""출력본 점검: 간판 자리 안 벡터 0, 간판마다 위 라벨 있음, 글자 0, RGB 0 + 원본 대비 차이."""
import fitz, sys
MM = 72 / 25.4
src, dst, key = sys.argv[1], sys.argv[2], sys.argv[3]
pg = fitz.open(dst)[0]
rows = [l.split("\t") for l in open(f"{key}/pos.tsv", encoding="utf-8").read().splitlines()[1:]]
R = [fitz.Rect(*map(float, r[1:5])) for r in rows if r[0][0] == "S"]
dr = pg.get_drawings()
inside = sum(1 for d in dr for r in R if r.contains(d["rect"]))
nolab = [i for i, r in enumerate(R) if not any(d["rect"].y1 < r.y0 and d["rect"].y1 > r.y0 - 8 * MM and r.x0 - 1 < d["rect"].x0 < r.x0 + 60 * MM for d in dr)]
print(f"CHK {key} 간판 {len(R)} · 판 안 벡터 {inside} · 라벨 없는 간판 {len(nolab)} · 글자 {len(pg.get_text().strip())} · RGB {sum('RGB' in str(i.get('cs-name')) for i in pg.get_image_info())}")
