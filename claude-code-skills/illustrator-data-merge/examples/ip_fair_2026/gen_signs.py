# 최종 배치도 계산(booth_corners.py → corners.json)으로 B·C 부스별 간판 장수표 signs_1125.json 을 만든다.
# 2026-11-25 ASURA님 "가운데는 1장 모서리만 2장", 담당자 카톡(B29 3·B30 1, B35 1·B36 2, C1 1·C2 2, C35 1·C37 2) 우선,
# 기둥·빈칸 옆 가운데 1장(A87·A22), 여러 칸 부스의 남는 장은 열린 끝 번호에.
import json, sys
L = json.load(open(sys.argv[1], encoding="utf-8"))
ov = {"C029~031": 5, "B29~B30": 4}
END = {  # 여러 칸 부스: 남는 장을 받는 번호(열린 끝) — 배치도 번호 방향(아래 줄은 왼쪽이 큰 번호)
    "C138~C142": [138], "C144~C145": [145], "C146~C147": [146], "C152~C153": [153], "C158~C163": [158], "C174~C175": [174],
    "C021~C23": [21], "C013~C015": [13], "C006~C007": [6], "C001~C002": [2], "C035~C037": [37], "C029~031": [29, 30],
    "B29~B30": [29, 29], "B35~B36": [36], "B06~B07": [6], "B22~B24": [22],
}
S = {}
for b in L:
    z, t, ns = b["z"], b["t"], b["ns"]
    if z not in "BC" or t == "B12~B15": continue
    n = ov.get(t, b["signs"]); extra = n - len(ns)
    for k in ns: S["%s-%d" % (z, k)] = 1
    if extra:
        ends = END.get(t) if len(ns) > 1 else [ns[0]] * extra
        assert ends and len(ends) >= extra or len(ns) == 1, (t, extra, ends)
        for k in (ends * extra)[:extra] if len(ends) < extra else ends[:extra]: S["%s-%d" % (z, k)] += 1
json.dump(S, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("SIGNS_OK", {z: sum(v for k, v in S.items() if k[0] == z) for z in "BC"})
if __name__ == "__main__":
    assert S["B-29"] == 3 and S["B-30"] == 1 and S["B-36"] == 2 and S["C-2"] == 2 and S["C-37"] == 2 and S["C-39"] == 1 and S["C-138"] == 2
