"""행사 계보 찾기. 배경: 2026-11-24 "거의 행사가 3년은 진행하는데 그 스타일이 있다 — 각 행사마다 파악해서 학습해".
  python -I find_lineage.py "<행사명 또는 작업 폴더 경로>"   → 유형·고정 요소·바꿔도 되는 것·연도별 모습·전년 폴더의 메인비주얼/현장설치물 jpg
  python -I find_lineage.py --list
반복 행사는 판을 만들기 전에 이걸 먼저 돌리고, 나온 전년 jpg 를 열어 본 뒤 시작한다. 등록부: references/event-lineage.json
"""
import json, os, re, sys
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'event-lineage.json')
DB = json.load(open(R, encoding='utf-8'))
EVENTS = DB['events']
TYPE = {'A': 'A 틀 고정·색만 교체 — 전년 판의 배치·서체·모티프를 그대로 두고 색 한 벌·연도·일시·로고만 바꾼다',
        'B': 'B 주인공 규칙 고정·그림은 새로 — 주인공 규칙을 지키고 글자 덩어리는 전년 자리',
        'C': 'C 톤만 유지·콘셉트는 새로 — 밝기·제목 짜임·로고 자리만 지킨다',
        'none': '이어진 틀 없음 — 올해 메인비주얼만 따른다'}
SKIP = ('수상자', '명찰', '명패', '피켓', '유공자', '참가자', '이전')
KEEP = ('메인비주얼', '현장설치물', '바레이션', '바리에이션')
def norm(s): return re.sub(r'[\s_\-·]+', '', s.lower())
def find(text):
    t = norm(text)
    hits = [e for e in EVENTS if any(norm(a) in t for a in e['aliases'])]
    return sorted(hits, key=lambda e: -max(len(norm(a)) for a in e['aliases'] if norm(a) in t))
def prev_images(root, limit=12):
    out = []
    if not os.path.isdir(root): return None
    base = root.rstrip('\\/').count(os.sep)
    for d, subs, files in os.walk(root):
        subs[:] = [s for s in subs if not any(k in s for k in SKIP)]
        if d.count(os.sep) - base > 5: subs[:] = []; continue
        if not any(k in d for k in KEEP): continue
        for f in sorted(files):
            if f.lower().endswith(('.jpg', '.jpeg', '.png')) and not any(k in f for k in SKIP):
                out.append(os.path.join(d, f))
    return out[:limit]
def show(e):
    print(f"LINEAGE {e['id']} | {e['name']} | 유형 {TYPE[e['type']]}")
    print(f"  정체성: {e['identity']}")
    print('  고정(판마다 유지): ' + ' / '.join(e['keep']))
    print('  바꿔도 되는 것: ' + ' / '.join(e['change']))
    for y in e['years']:
        print(f"  {y['year']}: {y['look']}" + (f" | 대표색 {' '.join(y['colors'])}" if y['colors'] else ''))
    if e.get('family'): print(f"  가족 행사: {e['family']} — 같은 해 결과물을 먼저 연다")
    if e.get('note'): print(f"  주의: {e['note']}")
    for r in e['prev_roots']:
        imgs = prev_images(r)
        if imgs is None: print(f"  전년 폴더 없음(드라이브 연결 확인): {r}")
        else:
            print(f"  전년 폴더: {r} — 열어 볼 그림 {len(imgs)}장")
            for p in imgs: print(f"    OPEN {p}")
if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    if sys.argv[1] == '--list':
        for e in EVENTS: print(f"{e['id']:20} {e['type']:5} {e['name']} ({e['years'][0]['year']}~{e['years'][-1]['year']})")
    else:
        hits = find(' '.join(sys.argv[1:]))
        if not hits:
            print('NO_LINEAGE 등록부에 없는 행사 — 완료 드라이브(Y:\\※ 완료행사자료폴더 ※)에서 같은 행사의 전년 폴더를 찾아 메인비주얼·현장설치물을 열어 보고, 확인한 내용을 references/event-lineage.json 에 덧붙인다')
        for e in hits[:2]: show(e)
    # 자체 점검
    assert find('[맥앤윕] 락드쉴즈2026')[0]['id'] == 'locked-shields'
    assert find('제55회 보건의 날 기념행사 운영')[0]['id'] == 'health-day'
    assert find('2027 충청 사이버보안 콘퍼런스')[0]['id'] == 'chungcheong-cyber'
    assert find('X:\\[09.22. 10시] 2026 대한민국 지식재산대전')[0]['id'] == 'ip-fair'
    assert not find('동아시아 기후대화')
    assert all(e['type'] in TYPE for e in EVENTS)
