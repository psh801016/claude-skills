# 출력(_출) .ai 를 일러 없이 읽어 'CS6 저장' + '열면 대지가 화면 가운데' 를 잰다 → VIEW_OK 없으면 납품 금지.
# 2026-11-26 사고: build_out_ad.jsx 의 rgFitView 가 B·C 6개에서 보기를 못 맞춘 채 저장(보기 가운데 -3366,6063)했는데
# audit_out 은 그룹만 보고 '문제 0' 을 냈다. A·D 는 단독 regroup_out 로 맞춰져 (70,-76) — 그 값이 정상 기준.
# 사용: python chk_view.py <폴더 또는 .ai> [허용 pt=300]
import os, re, sys
p = sys.argv[1]; tol = float(sys.argv[2]) if len(sys.argv) > 2 else 300
files = [p] if p.endswith(".ai") else [os.path.join(p, n) for n in sorted(os.listdir(p)) if n.endswith("_출.ai")]
bad = 0
for f in files:
    h = open(f, "rb").read(3_000_000)
    cs6 = b"Illustrator(R) 16.0" in h
    v = re.search(rb"%AI9_OpenToView: ([^\r\n]+)", h)
    if not v: print("NO_VIEW", os.path.basename(f)); bad += 1; continue
    x, y, z, w, hh = map(float, v.group(1).split()[:5])
    cx, cy = x + w / z / 2, y - hh / z / 2   # 보기 왼쪽 위 + 창 크기/배율 반 = 보기 가운데 (문서 좌표, 대지 가운데 = 0,0)
    ok = cs6 and abs(cx) < tol and abs(cy) < tol
    bad += not ok
    print("OK " if ok else "BAD", os.path.basename(f), "CS6" if cs6 else "CS?", "보기 가운데 (%d,%d)" % (cx, cy))
print("VIEW_OK" if files and not bad else "VIEW_FAIL %d/%d" % (bad, len(files)))
