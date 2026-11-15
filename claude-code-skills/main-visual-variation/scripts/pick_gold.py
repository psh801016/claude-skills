"""비율이 가장 가까운 정답 판 고르기. 배경: 2026-11-12 "처음부터 배치하지 말고 정답 판에서 시작".
  python -I pick_gold.py <보이는면 W mm> <H mm> [판 종류 낱말]   → 가까운 순 3개(원본 .ai·판 이름·그림·왜 정답)
  python -I pick_gold.py --list
점수 = |log(목표비율/정답비율)|, 판 종류 낱말(예: 날개·포토존·무대·X배너)이 맞으면 0.5 빼 준다.
"""
import json, math, os, sys
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'gold')
rows = json.load(open(os.path.join(G, 'gold.json'), encoding='utf-8'))
def pick(w, h, kw=''):
    a = w / h
    sc = sorted(rows, key=lambda r: abs(math.log(a / r['aspect'])) - (0.5 if kw and kw in r['kind'] else 0))
    return sc[:3]
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--list':
        for r in rows: print(f"{r['id']:22} {r['kind']:22} {r['w']}x{r['h']} ({r['aspect']}) {r['source']}")
        sys.exit(0)
    w, h = float(sys.argv[1]), float(sys.argv[2]); kw = sys.argv[3] if len(sys.argv) > 3 else ''
    for r in pick(w, h, kw):
        gap = (w / h) / r['aspect']
        print(f"PICK {r['id']} | {r['kind']} {r['w']}x{r['h']} | 비율차 {gap:.2f}배 | {r['source']} | ai={r['ai']} | 판={r['panel']} | 그림=references/gold/{r['image']} | {r['why']}")
    # 자체 점검
    assert pick(500, 3000, '날개')[0]['kind'].startswith('날개')
    assert pick(4000, 2000)[0]['aspect'] == 2.0
