# 실사감 진단·수정·검수 기준 (architectural-photo-realism v5 학습본, 2026-11-24)

출처: ASURA님 제공 `architectural-photo-realism-v5.zip`(외부 Codex용 SKILL.md 1개 + 사용방법.txt 1개, 그림 없음). 원본: vault `AI-Sessions/raw/architectural-photo-realism-v5.zip`.
**출처 성격: 남이 쓴 일반 지침(현장 사진 근거 없음).** 우리 규칙(`kr-arch-photographer-look.md`·`as-built-reality.md`·구도 보존 원칙)이 항상 이긴다. 별도 스킬로 설치하지 않고 여기로 흡수했다(기능 중복).

## 0. v5 판정 — 맞는 것 / 틀린 것
| 구분 | 내용 | 처리 |
|---|---|---|
| 맞음 | 노출 위계(그늘은 어둡되 읽힘, 하늘이 파사드보다 밝아도 됨, 모든 창을 켜지 않음) | §1-1 흡수 |
| 맞음 | 마모는 노출 모서리·물튀김·배수 경로에만, 전면 먼지 덮기 금지 | §1-2 흡수 + SKILL.md 7·8단계 기본 문구 교정 |
| 맞음 | 흐린 날도 빛에 방향이 있고 처마·차양 밑이 더 어둡다 | §1-3 흡수 + `time-and-weather.md` 흐림 문구 교정 |
| 맞음 | 하늘을 바꾸면 그림자 경도·유리 반사·먼 공기·바닥이 같이 바뀐다 | §1-4 흡수 |
| 맞음 | 입력부터 진단하고 해당 결함만 고친다 / 수정은 한 번에 한 문제 | §2·§3 흡수 |
| 맞음 | 결과는 전체 + 같은 위치 확대 크롭(지붕 모서리·창 무리·접지부)으로 대조, 어긋남은 숨기지 않고 적는다 | §5 흡수 |
| 맞음 | 전후 비교는 '편집 시연'이지 독립 A/B 실험이 아니다 | §4 (SNS 게시용) |
| 틀림 | 문서 구조 깨짐: `Execute and review`·`When a comparison is requested` 제목이 비어 있고, 비교 절 내용이 `Korean context` 밑에 섞여 있다 | 흡수 시 재정렬 |
| 충돌 | "35–50 mm impression" — 우리 규칙은 PROMPT 에 mm 숫자 금지(구도 틀어짐 원인) | 화각 키워드만 쓴다 |
| 충돌 | "Generate one image" — 우리 규칙은 프롬프트 먼저, 생성은 지시 있을 때만 | 버림 |
| 빠짐 | 종횡비 사전 크롭·글자/로고 픽셀 보존·수직 검사(`check_verticals.py`)·GPT 부정문 금지가 없다 | 우리 규칙 유지 |

## 1. 공통 규칙 (프롬프트에 반영)
1. **노출 위계** — 한 장 안의 밝기 차를 살린다. 깊은 오목부·캐노피 밑은 어둡되 디테일이 읽히고, 하늘은 파사드보다 밝아도 된다. 그늘을 다 들어 올리거나 모든 면을 똑같이 선명하게 만들면 렌더다. 주간에 모든 창이 켜져 있으면 실패.
2. **국소 마모** — 신축(기본)은 거의 깨끗하다. 마모·얼룩은 노출 모서리, 빗물 튀는 하단, 배수·물 흐름 경로, 타이어 궤적에만. 화면 전체 먼지 덮기·회색 오염 필터는 금지.
3. **흐린 날 방향성** — 흐림은 '그림자 없음'이 아니다. 하늘 밝은 쪽이 있고 처마·발코니·캐노피 밑은 확실히 더 어둡다. 사방 균일 앰비언트 = CG GI.
4. **대기 연동** — 하늘·날씨를 바꾸면 그림자 경도, 유리 반사, 먼 거리 공기, 바닥 젖음을 같이 바꾼다. 하늘만 갈아끼우면 합성티. 어둡게·탁하게 만든 것을 '더 사실적'이라 하지 않는다(맑은 날이 기본, `kr-arch-photographer-look.md`).
5. **재료는 스케일·조립이 먼저, 미세 질감은 나중** — 벽돌 단위·얇은 줄눈, 콘크리트 타설·패널 줄눈, 석재 두께·접지, 유리 두께·각도별 반사·선택적 실내 투시.
6. **초점 위계** — 주 피사체가 가장 또렷하고 먼 곳은 자연히 부드럽다. HDR 후광·플라스틱 광택·반복 텍스처·전면 샤프닝 금지. (단 준공 기록 컷은 팬포커스가 기본 — `kr-arch-photographer-look.md` §4 우선)
7. **생활 흔적은 이유가 있을 때 몇 개만** — 사람·물건은 거기 있을 이유·정확한 스케일·접지가 있을 것. 모든 컷에 포즈 인물·모션 블러를 넣지 않는다.
8. **한국 맥락은 조건이지 소품 목록이 아니다** — 전신주·한글 간판·때를 '한국 같아 보이라고' 일부러 넣지 않는다. 원본에 있는 맥락은 지우지 않는다(기존 규칙과 같음).

## 2. 입력 진단표 — 보이는 결함만 고친다
| 진단 (입력에서 보이는 것) | 고칠 방향 | PROMPT 에 붙일 영문 |
|---|---|---|
| 유리가 균일하게 밝거나 다 투명 | 각도별 반사 + 일부만 실내 투시 | `glazing with real thickness and angle-dependent reflections of the sky and neighbors, interior visible only in some panes` |
| 모든 면이 같은 밝기(평평한 노출) | 노출 위계 | `a true brightness hierarchy: recesses and soffits stay dark but readable, the sky may be brighter than the facade` |
| 주간인데 창이 전부 켜짐 | 대부분 소등 | `most windows unlit in daylight, only a few interiors faintly visible` |
| 나무가 똑같은 공 모양·균등 배치 | 수종 구조·나이·불규칙 간격 | `species-specific tree structure with varied age and irregular spacing, planting clustered by soil and shelter` (수종명은 `urban-planting-atlas.md`) |
| 재료가 매끈한 단일면 | 단위·줄눈·조립 | `brick units with thin mortar joints, concrete with formwork and panel joints, stone with depth at contact edges` |
| 전체에 먼지·때 | 국소 마모로 축소 | `weathering limited to exposed edges, splash zones and drainage paths` |
| 깊이감 약함 | 전경 살짝 + 먼 곳 공기 | `restrained foreground depth and natural softening of distant detail` (전경이 건물을 가리지 않게) |
| 흐림인데 그림자 0 | 방향 있는 흐림 | `directional overcast light from the brighter part of the sky, noticeably darker under eaves and balconies` |

진단에 없는 항목은 프롬프트에 넣지 않는다 — 13단계 전부를 최대치로 채우면 결과가 과해진다.

## 3. 수정 요청 레시피 — 한 번에 한 문제
반려된 결과를 다시 돌릴 때 "사진처럼 다시"로 전부 재생성하지 않는다.
1. 실패 하나를 이름으로 특정(예: "실내가 바깥보다 너무 밝다").
2. 그 요소만 바꾸는 문장 1~2개 + 나머지 전부 유지 선언.
3. 바뀐 범위만 확대 크롭으로 확인.

예시(GPT 긍정형): `Keep the camera, framing, massing, openings, materials and every other area exactly as in the input. Change only the glazing exposure: interiors read dimmer than the daylit exterior, panes mostly reflect the sky and neighboring buildings, with only a few rooms faintly visible.`

## 4. 전후 비교 정직성 (SNS·보고용)
- 원본 = BEFORE, 그 편집 결과 = AFTER. 이것은 **편집 시연**이다. "스킬 없이 vs 스킬로 독립 생성 A/B"라고 부르지 않는다.
- 재료·디테일 비교면 날씨·시간·하늘·바닥 젖음·전체 노출·빛 방향까지 잠근다. 날씨 바꾸기·전체 어둡게로 '개선'을 대신하지 않는다.
- 카메라를 바꾼 결과는 '구도 대안'으로 따로 표기. 같은 구도 전후 비교라고 하지 않는다.
- 같은 위치·같은 크기의 확대 크롭(식생·파사드·유리) 3개를 나란히. 좋아진 것과 나빠진 것을 따로 적는다. 차이가 약하면 약하다고 쓴다.
- 일부러 못난 원본을 만들어 비교하지 않는다. AI 로 만든 CG풍 입력이면 그렇다고 밝힌다.

## 5. 반려 점검 (이 기준을 어기면 실패)
| # | 반려 기준 | 통과 조건 |
|---|---|---|
| 1 | 노출 평탄 | 그늘·오목부가 밝은 면보다 확실히 어둡고, 주간에 켜진 창이 소수 |
| 2 | 전면 오염 | 마모·얼룩이 모서리·하단·배수 경로에만 있다 |
| 3 | 하늘만 바뀜 | 하늘을 바꿨으면 그림자 경도·유리 반사·바닥이 같은 날씨로 바뀌었다 |
| 4 | 진단 없이 전부 손댐 | 고친 항목이 §2 진단표에서 입력에 실제 보인 결함과 1:1 |
| 5 | 확대 미확인 | 지붕 모서리·창 무리·접지부를 원본과 같은 위치 크롭으로 대조했고, 어긋남은 보고에 적었다 |
| 6 | 비교 과장 | 편집 시연을 독립 A/B 로, 구도 대안을 같은 구도 비교로 부르지 않았다 |
