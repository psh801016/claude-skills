"""정답 판 모음(gold) 만들기 — 사용자 최종본·디자인팀 판을 판 종류별로 모아 축소 그림 + gold.json 목록.
배경: 2026-11-12 사용자 "회사 자료를 다 봐도 학습이 안 된다" → 처음부터 배치하지 말고 비율이 가장 가까운 정답 판에서 시작한다.
원본(X:)은 읽기만 한다. 새 정답이 생기면 ENTRIES 에 한 줄 더하고 다시 돌린다:  python -I build_gold.py
"""
import json, os, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'references', 'gold')
K = 'X:/[06.25. 12시] 2026년 KOBC BADA 컨퍼런스 개최용역/'
MAP, ORD, DT = K + '01 3D/map/', K + '01 3D/발주/원본/', K + '09 현장설치물/'
# (id, 판 종류, 보이는 면 WxH mm, 그림 파일, 원본 .ai, 원본 안 판 이름(묶음 이름 또는 대지 이름), 출처, 왜 정답인지)
ENTRIES = [
 ('kobc_reg_backwall', '등록 백월(넓은 가로)', 7000, 2440, MAP+'등록데스크_백월.png', ORD+'등록데스크_발주.ai', '등록데스크_백월', '사용자 최종', '구역 3칸 영문 안내 + 슬로건 한 줄, 머리띠 상자 없이 한 장 그라데이션, 그래픽 아래 50%'),
 ('kobc_reg_front', '등록 앞판(아주 넓은 띠)', 7000, 1050, MAP+'등록데스크_앞판.png', ORD+'등록데스크_발주.ai', '등록데스크_앞판', '사용자 최종', 'BMFW + 영문 풀네임 가로 조합, 로고 줄 가운데, 아래로 밝아지는 그라데이션'),
 ('kobc_reg_side', '등록 옆가림막(정사각)', 1000, 1050, MAP+'등록데스크_옆가림막.png', ORD+'등록데스크_발주.ai', '등록데스크_옆가림막', '사용자 최종', '작은 판은 글자 없이 도시 그래픽만'),
 ('kobc_wing_2440', '날개(아주 좁은 세로)', 500, 2440, MAP+'날개_BMFW_2440.png', ORD+'등록데스크_발주.ai', '날개_BMFW_2440', '사용자 최종', 'BMFW 워드마크 → 영문 풀네임을 길이 방향 세로, 50%, 가운데'),
 ('kobc_photozone_bmfw', '포토존 넓은 판', 8000, 3000, MAP+'포토존1.png', ORD+'포토존_발주.ai', '포토존1', '사용자 최종', '타이틀 위 1/3, DAY 국문, 로고 줄, 크레인·도시 아래'),
 ('kobc_photozone_kobc', '포토존 넓은 판(밝은 얼굴)', 6200, 3000, MAP+'포토존2.png', ORD+'포토존_발주.ai', '포토존2', '사용자 최종', '1일차 얼굴: 흰 하늘 + 사진, 남색 글자'),
 ('kobc_wing_3000', '날개(아주 좁은 세로)', 500, 3000, MAP+'날개_BMFW_3000.png', ORD+'포토존_발주.ai', '날개_BMFW_3000', '사용자 최종', '등록 날개와 같은 꼴을 높이만 늘림'),
 ('kobc_stage_side', '무대 좌우 판(가로 2:1)', 4000, 2000, MAP+'메인무대_목공.png', ORD+'메인무대_발주.ai', '메인무대_목공', '사용자 최종', '타이틀 크게 가운데 + 세계지도·항로, DAY 없음'),
 ('kobc_led_band', 'LED 하단 띠(아주 넓은 띠)', 9000, 700, MAP+'메인무대_LED하단띠.png', ORD+'메인무대_발주.ai', '메인무대_LED하단띠', '사용자 최종', '로고 줄만 가운데 4,000 폭'),
 ('kobc_lobby_led', 'LED 옆 세로판', 2440, 3000, MAP+'로비LED목공.png', ORD+'로비LED_발주.ai', '로비LED목공', '사용자 최종', '타이틀 → DAY 국문 → 날짜 → 로고 가운데 축, 그래픽 아래'),
 ('dt_stage_left', '무대 좌우 판(가로 2:1)', 4000, 2000, DT+'(KOBC)무대_좌.jpg', DT+'(KOBC)무대.ai', '좌', '디자인팀', '좌판: 타이틀만, 크레인·배를 왼쪽 아래(바깥)'),
 ('dt_stage_right', '무대 좌우 판(가로 2:1)', 4000, 2000, DT+'(KOBC)무대_우.jpg', DT+'(KOBC)무대.ai', '우', '디자인팀', '우판: 타이틀 + DAY, 도시를 오른쪽 아래(바깥)'),
 ('dt_panel_left', 'LED 옆 세로판', 2440, 3000, DT+'(KOBC)주제판넬_좌.jpg', DT+'(KOBC)주제판넬.ai', '좌', '디자인팀', '날짜 + DAY 둥근 상자 + 로고, 크레인 왼쪽 아래'),
 ('dt_panel_right', 'LED 옆 세로판', 2440, 3000, DT+'(KOBC)주제판넬_우.jpg', DT+'(KOBC)주제판넬.ai', '우', '디자인팀', '같은 정보, 도시 오른쪽 아래'),
 ('dt_photozone_bmfw', '포토존 넓은 판', 8000, 3000, DT+'(KOBC)포토존_BMFW.jpg', DT+'(KOBC)포토존.ai', 'BMFW', '디자인팀', '가로 조합 타이틀, 날짜와 DAY 한 줄, 로고 날짜 밑'),
 ('dt_photozone_kobc', '포토존 넓은 판(밝은 얼굴)', 6200, 3000, DT+'(KOBC)포토존_KOBC.jpg', DT+'(KOBC)포토존.ai', 'KOBC', '디자인팀', 'KOBC BADA + Conference 한 줄, 사진 아래'),
 ('dt_wing_bmfw', '날개(아주 좁은 세로)', 300, 3000, DT+'(KOBC)포토존_BMFW_날개.jpg', DT+'(KOBC)포토존.ai', 'BMFW_날개', '디자인팀', '풀네임 한 줄 세로, 작게'),
 ('dt_wing_kobc', '날개(아주 좁은 세로)', 300, 3000, DT+'(KOBC)포토존_KOBC_날개.jpg', DT+'(KOBC)포토존.ai', 'KOBC_날개', '디자인팀', '흰→파랑 + 네트워크 선, 행사명 세로'),
 ('dt_xbanner_dark', 'X배너 안내 사인(세로 1:3)', 600, 1800, DT+'(KOBC)X배너_01.jpg', DT+'(KOBC)X배너.ai', '01', '디자인팀', '안내어 영문 크게 + 국문, 화살표, 4F 배지, 로고 흰 띠'),
 ('dt_xbanner_light', 'X배너 안내 사인(세로 1:3)', 600, 1800, DT+'(KOBC)X배너_05.jpg', DT+'(KOBC)X배너.ai', '05', '디자인팀', '밝은 얼굴 + 시간 알약'),
 ('dt_banner_big', '대형 세로 현수막', 6000, 7000, DT+'(KOBC)대형현수막_01.jpg', DT+'(KOBC)대형현수막.ai', '01', '디자인팀', '타이틀 위 1/3, 구분선 위 날짜, 로고 바닥'),
 ('dt_banner_big_day1', '대형 세로 현수막', 6000, 7000, DT+'(KOBC)대형현수막_02.jpg', DT+'(KOBC)대형현수막.ai', '02', '디자인팀', '1일차 얼굴, BMFW 왼쪽 위 작게'),
 ('dt_banner_big_day2', '대형 세로 현수막', 6000, 7000, DT+'(KOBC)대형현수막_03.jpg', DT+'(KOBC)대형현수막.ai', '03', '디자인팀', '2일차 얼굴, 영문 큰 제목 왼쪽 정렬 블록'),
 ('dt_tongcheon', '통천(가로 1.4:1)', 5000, 3600, DT+'(KOBC)통천현수막_01.jpg', DT+'(KOBC)통천현수막.ai', '01', '디자인팀', '넓은 판: 로고가 날짜 바로 밑'),
 ('dt_round_column', '원형 기둥(정사각)', 3020, 3160, DT+'(KOBC)원형 기둥 현수막_01.jpg', DT+'(KOBC)원형 기둥 현수막.ai', '01', '디자인팀', '글자 블록은 가운데 35~40% 폭만'),
 ('dt_column_pet', '기둥 세로(1:2.5)', 1250, 3160, DT+'(KOBC)기둥패트지-01.jpg', DT+'(KOBC)기둥패트지.ai', '대지 1', '디자인팀', '쌓기, 날짜·장소 2줄, 로고 2×2 바닥'),
 ('dt_podium', '포디움(가로 2.7:1, 작은 판)', 640, 240, DT+'(KOBC)포디움폼보드_01.jpg', DT+'(KOBC)포디움폼보드.ai', '01', '디자인팀', '이름 하나로 판을 채움 + 로고 줄'),
 ('dt_round_sticker', '원형 스티커', 210, 210, DT+'(KOBC)포디움폼보드_04.jpg', DT+'(KOBC)포디움폼보드.ai', '04', '디자인팀', '둘레 글자 + 가운데 워드마크'),
]
os.makedirs(OUT, exist_ok=True)
rows, miss = [], []
for e in ENTRIES:
    gid, kind, w, h, img, ai, panel, src, why = e
    if not os.path.exists(img):
        miss.append(gid); continue
    im = Image.open(img); im.draft('RGB', (1600, 1600)); im = im.convert('RGB'); im.thumbnail((1000, 1000))
    fn = gid + '.jpg'; im.save(os.path.join(OUT, fn), quality=82)
    rows.append(dict(id=gid, kind=kind, w=w, h=h, aspect=round(w / h, 3), image=fn, ai=ai, panel=panel, source=src, why=why))
json.dump(rows, open(os.path.join(OUT, 'gold.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GOLD_OK', len(rows), 'missing', miss)
