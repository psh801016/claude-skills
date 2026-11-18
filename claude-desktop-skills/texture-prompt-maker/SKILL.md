---
name: texture-prompt-maker
description: "마감재·표면·재질 사진을 3D 소프트웨어(3DS Max·Blender·SketchUp·D5·Lumion·Enscape)용 심리스 타일링 알베도/PBR 텍스처 생성 프롬프트로 변환한다. 재질 이미지와 함께 '텍스처 만들어줘', '심리스 텍스처', '타일링/알베도/PBR/3D 텍스처', '마감재 텍스처', '이 재질로 텍스처', 'seamless texture', '노멀맵/러프니스맵'이라고 하면 사용한다. 클로즈업 1장(모드 A)과 장면+재질 지정(모드 B)을 자동 판단한다."
---

# 심리스 텍스처(알베도/PBR) 프롬프트 메이커

마감재·표면 사진을, 3D 소프트웨어에 바로 import 할 수 있는 **평탄하고(de-lit, 탈조명), 이음새 없이 타일링되는(seamless) 알베도(albedo/diffuse) 텍스처**를 만드는 image 프롬프트로 변환한다.

## ★ 현장 사진 여러 장 → 텍스처 맵 폴더 납품
"사진으로 심리스 텍스처 만들어줘"는 **GPT 이미지 생성으로 만든다** — 사진을 직접 잘라 이어 붙이면 음영·반복 패턴이 남아 반려됐다
("음영있음 패턴 지잖아", "1:1 사이즈로 저장하라고"). 사용자가 생성을 지시한 경우에만(미디어 생성 가드).
- **표준 도구(2026-11-18, `scripts\`)** — 현장 폴더 복사 대신 이것을 쓴다:
  1. `python scripts\tex_gen.py <table.json> <출력>` — 크롭 사진마다 개인 GPT(codex exec)로 원본 `raw_<이름>.png`. 모델은 models_cache 1순위를 믿지 않고 목록의 `-sol` 을 높은 판부터, `model_not_found` 면 다음 판(1순위 `gpt-6.2-sol` 이 계정에서 거부됐다). codex 저장 실패면 세션 폴더에서 회수.
  2. `python scripts\tex_finish.py raw.png <최종>.png [--flat 5|14] [--fade 0.15|0.25]` — 큰 음영 평탄화 → 가장자리 섞기(대비 복원) → **감싼 리사이즈** 2048 → `_bump.png`·`_check3x3.png`. `TEX_FINISH_OK` = 이음 ≤1.5(축마다 따로) · 가장자리 입자 대비 0.9~1.1. 무지 원단·패널 `--flat 14`, 목재 결 `--fade 0.25`.
  3. 도장 벽(흰색 등)은 사진·생성 없이 `python scripts\tex_paint.py <out>.png --rgb 240,239,235` (롤러 입자 + 범프).
  4. 회귀 `python scripts\test_tex_finish.py` → `TEST_TEX_FINISH_OK`.
- 수치 함정(2026-11-18 aT 5층): ① 이음을 두 축 평균으로 나누면 목재가 틀리게 나온다 → 축마다 ② 크로스페이드 띠는 입자 대비가 줄어 바닥에 깔면 1m 격자 → 섞은 뒤 `÷ √(w²+(1-w)²)` ③ **그냥 LANCZOS 로 키우면 이음이 다시 생긴다**(납품 맵 1.6~1.9 로 재발견) → 감싸서 키우고 **최종 파일로** 잰다 ④ 수치가 낮아도 GPT 가장자리 1~2px 밝은 줄이 있어 항상 가장자리 처리 ⑤ 3×3 축소 그림으로는 대비 격자가 안 보인다 → 실제 크기로 깐 렌더(plan2max `preview_tex.py`)로 확인.
- **Max 에 재질까지 넣는 작업이면 범프를 같이 납품한다**(2026-11-18 반려 "색으로만 들어간 게 아니라 재질감이 들어가야지"). 기둥·이동벽·문틀처럼 빠진 부위가 단색으로 남지 않게 레이어 전부를 표로 점검. 넣는 방법은 plan2max '마감·재질 입히기' 절.
- 원본 = 재질 영역을 원근 보정해 자른 크롭(`*_source.jpg`). 프롬프트 = 아래 PROMPT 작성 순서 + "가장자리·구석 밝기 동일, 비네팅 없음" + 1:1.
- 후처리: 가운데 정사각 → 큰 음영만 평탄화 → 이음매 → wrap 패딩 리사이즈 2048×2048 → 3×3 검수.
  - **무늬·결 재질(카펫 꽃무늬·목재·석재 결)은 십자 다시 그리기**(`fix_cross.py`): 반 칸 굴려 이음매를 가운데 십자로 모음 → GPT 에 "가운데 십자 띠만 다시 그려" 편집 → 십자 마스크 안만 GPT 결과, 바깥은 원본 그대로(가장자리가 원래 연속이라 이음매 정확).
    ⚠️ 크로스페이드는 무늬를 겹쳐 '유령 꽃·줄'을 만들고(2026-10-26 카펫·포인트벽 반려), 줄눈 없는 방향으로 주기를 잘못 잡으면 목재에 가로 톤 띠가 생긴다(같은 날 반려). 크로스페이드(`reseam_gpt.py`)는 무늬 없는 균일 재질에만 쓴다.
  - **엇갈림 타일 바닥**: GPT 는 "반장 엇갈림" 지시를 무시하고 바둑판으로 그리는 경우가 많다 → GPT 타일을 낱장으로 떼어 섞은 뒤 직접 엇갈림 조립(`build_floor.py`). 줄눈 = 타일 경계라 이음매 문제 없음.
  - 원본이 위·아래 성격이 다르게 나오면(매끈/얼룩) 어떤 이음 처리도 반복이 보인다 → 다시 생성하거나, 아트월이면 1회 매핑 권고.
- 검수: 3×3 + 흐림(가늘게 뜬 눈) 보기 → 이음선·톤 띠·유령 무늬·반복 얼룩 하나라도 보이면 재작업. 통과 못 한 것을 통과라고 납품하지 않는다.

### ★ 납품 형태
- **albedo 만**, 사용자가 준 `map\` 폴더에 **하위 폴더 없이** 바로 넣는다. 이름 = `<공간>_<부위>_<재질>.png` (예: `볼룸_바닥_카펫.png`, `로비_벽_통합.png`).
- normal·roughness·height·원본 크롭·GPT 원본·미리보기는 map 에 넣지 않는다 → `AI-작업기록\...\재질별_원본_보관\` 로 옮긴다(지우지 않음). **범프(`_bump.png`)는 Max 재질까지 넣는 작업이면 함께 넣는다**(2026-11-18), 맵만 달라는 작업이면 요청할 때만. check3x3 은 map 에 넣지 않는다.
- 기존 map 파일과 이름이 겹치면 덮어쓰지 말고 보고.

### ★ 벽은 부위 단위 한 장
- 현장 벽이 위·아래 재질이 다르면(웨인스코트+도장, 석재+상부 도장 등) **재질별로 따로 납품하지 말고 WALL_SECTION 한 장**으로 묶는다(아래 '통합 원칙'). **결과는 1:1 정사각**(2026-11-09 반려 — 아래 '반려 점검표 — 벽 섹션').
- 만드는 법(`build_walls.py`): 재질별 심리스 albedo 를 먼저 만든 뒤 **실제 높이 비율로 세로로 쌓는다**. 폭 = 아래 재질 타일 정수배이면서 벽 높이와 같게 골라 정사각 → 좌우 이음 자동. 세로는 1회.
  - 높이는 사진에서 문 높이 2.1m 등 기준물로 환산하고, 모듈 간격(목재 줄눈·석재 줄 높이)도 같은 기준으로 맞춘다. 결과 파일의 **실제 폭×높이(m)를 보고**한다(맥스 UVW 입력값). 도면 높이가 있으면 그 값 우선.
  - 경계 몰딩·캡 띠는 사진 색으로 얇게 넣는다. 작은 도장 띠를 늘려 쓰면 가로 줄무늬가 생긴다 → 평균색 + 고운 입자로 균일면.
- **문·아트월·벽화 같은 단일 사물은 반복 텍스처가 아니라 '통짜' 한 장**: 사진에서 문짝 네 모서리를 잡아 정면 투영(손잡이·클로저 포함 그대로), 모듈(퀼팅 칸 등)이 정사각이 되도록 비율 보정. 생성하지 않는다.

- 옛 정본 스크립트(2026-10-26 판, **2026-11-18 확인 결과 그 폴더에 .py 가 없다** — 무늬 이음 `fix_cross`·엇갈림 바닥 `build_floor`·벽 섹션 `build_walls` 가 필요하면 위 표준 도구 옆에 새로 만든다): `G:\내 드라이브\AI-작업기록\claude\2026-10-26_INWEPF_심리스텍스처\` — `texture_maps.py`(재질 표·크롭) → `gpt_textures.py`(생성) → `fix_cross.py`(무늬 이음) / `build_floor.py`(엇갈림 바닥) / `build_walls.py`(벽 섹션·문 통짜). 새 현장은 이 폴더를 복사해 SRC·OUT·재질 표만 바꾼다(경로는 슬래시 `/` 로 — 역슬래시+숫자가 널 문자로 깨진 사고 있음).
- 시간: GPT 1장 2~3분, 결과 감지 때문에 순차 실행. 원본은 1254px 이라 2048 은 업스케일임을 보고.

### ★ VR 투어(Matterport·Roovook) 자료일 때 (2026-11-09 레이더 워크숍 하모니스홀)
- 화면 캡처(800px)를 쓰지 않는다. 모델 id(`m=...`, 투어 iframe src)로 `curl https://my.matterport.com/api/player/models/<id>/` → `images[].signed_src` 에 **7680×4320 원본 스냅샷**이 있다 → 전부 내려받아 모음으로 홀 사진을 고른다.
- 제원: 판매 페이지(roovook sales-engine)에 면적·수용인원만 있고 층고는 없다 → 정면 사진에서 **손잡이 중심 1.0m** 등 기준물로 px/m 를 잡아 벽 높이·띠 높이를 잰다(근거를 파일 머리 주석에 남김). 요청서 PPT 의 홀 치수(예 14.8×25m)도 대조.
- Matterport 스냅샷은 수평이라 **세로선이 곧다** → 벽은 가로선(바닥선·줄눈) 4점 호모그래피만으로 정면화된다.
- **벽 섹션은 사진 직접 사용이 GPT 보다 낫다**(아치 몰딩·그릴·기둥 형상 보존): 기둥 LED 홈 중심~다음 기둥 중심으로 자르면 좌우 이음 자동. 감지기·콘센트는 inpaint, 크림 면 세로 조명 그라데이션은 행 평균 보정(그릴 띠는 제외).
- 이동식 파티션처럼 같은 판이 반복되면 **서로 다른 판 2장 이상**을 이어 한 장으로(띠 무늬 반복 방지). 사진 밖으로 잘린 윗부분은 바로 아래 같은 면으로 채우고 경계 40행을 섞는다(안 섞으면 가로선).
- GPT 는 사진으로 못 얻는 면(카펫처럼 원근이 심한 바닥)에만 쓴다. 정본 스크립트: `G:\내 드라이브\AI-작업기록\claude\2026-11-09_레이더워크숍_심리스텍스처\build_hall.py`.

### ★ 반려 점검표 — 벽 섹션 (2026-11-09 "3D에서 쓸 수 있게, 직사각형 말고, 좌우 삐뚤게 하면 안 돼")
납품 전 항목마다 예/아니오로 채워 보고에 붙인다. 하나라도 아니오면 내지 않는다.
1. **정사각 1:1 인가** — 벽도 정사각. 모듈(기둥 칸·판)을 정수 개 붙여 폭 ≈ 벽 높이가 되게 고른다(예 기둥 2칸 5.0m ≈ 높이 4.95m, 파티션 판 5장). 남는 차이는 3% 이내만 늘림. (2026-10-26 '벽은 실제 비율' 규칙은 이걸로 대체)
2. **세로선이 수직인가** — 사진의 0.1~0.3° 기울기도 3D 에선 비뚤어 보인다. 기준 세로선(기둥 홈 등) x 를 위·아래에서 재서 행마다 보정(`LEAN`).
3. **좌우 대칭인가** — 비스듬한 사진은 기둥 노출폭이 좌우 다르다(97 vs 69px). [홈|기둥면|기둥면|홈] 을 대칭 위치로 펴는 구간별 선형 맵으로 맞춘다. 칸 폭도 두 칸 평균으로 같게.
4. **좌우 끝이 같은 지점(기둥 홈 중심)에서 끝나는가** — 자른 끝이 홈과 15px 어긋나도 이음이 틀어진다. 홈 위치는 눈대중 말고 열 밝기 최소값으로 잰다.
5. **설비 자국이 없는가** — 감지기·CCTV·스위치는 inpaint 하면 뿌연 자국이 남는다 → 같은 디자인의 다른 칸/같은 패널 다른 높이에서 **옮겨 붙이기(clone)**.
6. **색 띠가 없는가** — 세로 조명 보정은 행 **중앙값**으로(평균은 비상구 표시등 같은 색 물체에 끌려 붉은 띠 생김).
7. 문(한 번만 붙이는 사물)만 예외로 문짝 비율 유지 — 보고에 그 이유를 한 줄로.

## 입력 모드와 라우팅

- **모드 A** — 마감재·표면 클로즈업 1장 → 그 표면 전체를 텍스처로.
- **모드 B** — 공간·장면 이미지 1장 + 재질 지정(예: "파란 카펫", "벽돌 벽") → 해당 재질 영역만 추출.

출력은 텍스처 생성용 PROMPT + NEGATIVE이며, 나노바나나 · Gemini 이미지 ·
Stable Diffusion 등에 그대로 쓴다.
공간 전체 실사화는 `interior-prompt-maker` / `arch-prompt-maker`,
포토샵 합성 배경 준비는 `magnific-compositing-prep`.

**출력 타입 2종 (먼저 결정):**
- **MATERIAL_TILE (기본):** 1:1 정사각, 상하좌우 4방향 심리스 — 단일 재질 면.
- **WALL_SECTION:** 여러 구역으로 구성된 벽(투톤·웨인스코트·띠 구성) — 그 면의 비율 보존, **가로만** 심리스, 세로 구성은 한 섹션 유지 (아래 "통합 원칙" 참조). 1:1을 강제하지 않는다.

## ★ as-built 재질 규칙 — 전시 출력물이면 필수

추출 대상이 **현수막·후렉스·패트지·켈지·포맥스·텐션 패브릭** 등 전시 출력물이면 읽는다:

```
C:\Users\PSH\.agents\skills\interior-prompt-maker\references\as-built-reality.md
```
(§3 출력물 재질 표가 정본. **사본을 만들지 않는다 — 이 경로 하나만 본다.**)

이름만 다르고 표현이 같으면 틀린 것이다. 자주 뒤바뀌는 것:
**현수막천 = 무광** · **패트지 = 유광 PET** · **후렉스 = 반광 PVC 타포린, 발색 강함** ·
**켈지 = 무광 점착 시트** · **텐션 패브릭 = 직조 텍스처 + 미세 투광**.

## 핵심 원칙

**임무 = 사진 속 재질을 "순수 베이스 컬러 + 무한 반복 가능한 평면"으로 추출하는 것.**
재질의 색·패턴은 그대로 보존하고, 거기 박혀 있던 조명·그림자·원근만 걷어낸다. 새로운 디자인·색·아트 효과를 더하는 일이 아니다.

**자재 사이트에서 소스를 가져올 때 (2026-11-09 휴플로우 자재 크롤링 12,476개 규칙 차용)**: 연출된 **시공 사진이 아니라 평면 원본 맵**만 텍스처 소스로 쓴다 · 실제 타일/판재 **mm 크기**(예 600×1200, 맵 1200×600)를 함께 기록해 3D 매핑 배율의 근거로 남긴다 · 확인 안 되는 값은 추정하지 말고 **'미확인'** 으로 적는다 · 같은 제품은 **제품코드 하나**로 묶어 견적·모델이 같은 항목을 가리키게 한다.

### ⭐ 0순위 원칙 — 원본 변환(img2img)이지 새 창작이 아니다 (실전 검증됨)

가장 흔한 실패: 생성기가 **원본을 안 보고 글만 보고 새 텍스처를 창작** → 패널 배치·비율·색이 매번 달라짐. 막는 법은 두 가지를 항상 함께 지키는 것:

1. **프롬프트를 "첨부 이미지 변환" 명령으로 작성한다.** 첫 문장은 반드시:
   > `"Use the ATTACHED reference image as the exact source and transform THAT SAME surface — do not invent, redesign, or re-imagine. Preserve precisely as in the source: [패널 배치/모듈 크기·위치/색/결/줄눈]. Change ONLY: (1) DELIGHT, (2) RECTIFY to orthographic, (3) make edges seamlessly tileable."`
   - (3)의 심리스 문구는 출력 타입에 따라 분기: **MATERIAL_TILE** = `"make all four edges seamlessly tileable"` / **WALL_SECTION** = `"make it horizontally seamless left-to-right only; preserve the top and bottom boundaries; not vertically tileable"`
   - 변하는 건 **조명·원근·이음새 3가지뿐.** 배치·비율·색·재질은 원본 고정.
   - 불필요 요소(글자·사이니지·배너·가구 등)는 "remove ... so only the [면] remains" 로 제거 지시.
2. **사용자에게 실행법을 반드시 안내한다:** ⓐ **원본 사진 첨부 필수**(텍스트만 ❌) ⓑ **img2img / 이미지 편집 모드**로 실행 ⓒ 엔진별 설정 — **Magnific이면 Creativity 0.1~0.2 / Resemblance 0.8~0.9 (0~1 스케일)**, **SD 계열(A1111/ComfyUI img2img)이면 denoising strength 0.3~0.45 낮게**, 나노바나나·Gemini면 "이 이미지를 편집" 형태 ⓓ **모드 B(장면+재질 지정)는 장면 전체를 첨부하지 말고 대상 재질 영역을 먼저 크롭한 이미지를 첨부 원본으로 쓴다(사전 크롭 필수)** — 고정 유사도 img2img는 장면 전체(가구·벽·천장)를 그대로 재현하므로 프롬프트의 isolate 문구만으로는 영역 추출이 안 된다. 크롭이 불가하면 편집형 생성기(나노바나나/Gemini) 경로로 안내 ⓔ 생성기가 출력 비율을 강제(1:1 등)하면 프롬프트로 비율을 요구하지 말고 **원본을 대상 면 비율로 크롭해 첨부**한다.

> 패널 크기가 제각각인 벽(불규칙 구성)은 **격자를 새로 규칙화하지 말고 원본 배치를 그대로 보존**한다 — 규칙화는 균일 그리드 재질에만.

이 네 가지가 빠지면 3D에서 못 쓰는 텍스처가 된다. 그래서 프롬프트의 뼈대도 이 넷이다:

1. **Delighting(탈조명)** — 그림자·하이라이트·반사·방향성 조명을 0%로. 가상 라이트에만 반응하는 평평한 색 데이터만 남긴다.
2. **Orthographic(정면 평탄화)** — 원근·렌즈 왜곡을 제거해 카메라를 표면 정면에 수직으로 둔 듯한 정사 투영 평면으로.
3. **Seamless(무봉제)** — 상하좌우 가장자리가 완벽히 맞물린다(WALL_SECTION은 좌우만).
4. **Anti-Repetition(반복 패턴 방지)** — **재질 불문 전 재질 공통 필수.** 목재·콘크리트·석재·패브릭·타일·금속·벽돌 어느 것이든, 큰 면에 반복 적용했을 때 주기성이 보이면 실패다. 아래 "다중 스케일 랜덤화" 절이 정본이며, 3·4번은 **별개 요구사항**이라 3번만 만족해도 통과가 아니다.

> ⚠️ **비반복(stochastic)은 "표면 질감"에만 적용한다. "구조(그리드·줄눈·모듈)"에는 절대 적용하지 않는다.**
> 패널·타일·벽돌처럼 **규칙적 모듈** 재질에서 stochastic을 구조에까지 걸면, 모델이 줄눈을 일부러 어긋나게 만들어 격자가 깨진다(실제 실패 사례 있음). 그래서 두 층을 분리해 지시한다:
> - **구조 층 = 완벽 규칙 고정:** `"keep the panel/tile grid perfectly regular and uniform — evenly sized modules, crisp straight continuous aligned joint lines, identical spacing; do NOT randomize, offset, stagger, break, shift, or distort the grid."`
> - **표면 층 = 미세 변화만:** `"apply subtle natural variation ONLY within the surface texture (fiber/grain/weave), never in the joint grid."`
> 콘크리트·석재·흙처럼 **모듈이 없는 유기적 재질**일 때만 stochastic을 표면 전체에 자유롭게 적용한다.

### ⭐ 반복 패턴 방지 = 다중 스케일 랜덤화 (이음매 맞추기와 별개 요구사항) ★★★

**적용 범위 = 모든 재질, 예외 없음.** 유기적이든 모듈형이든, 어떤 마감재든 아래 문구를 반드시 프롬프트에 넣는다. "이 재질은 원래 균일하니까 생략"은 금지 — 균일한 재질일수록 반복이 더 잘 보인다.

"가장자리가 맞물린다"와 "반복해도 티가 안 난다"는 **다른 문제**다. 이음매만 맞춘 타일은 큰 벽에 3×3로 깔면 같은 나뭇결·매듭·얼룩·하이라이트가 일정 간격으로 되돌아와 격자 리듬이 보인다. 그래서 프롬프트에 **아래 5축 변화를 명시적으로 요구**한다(하나라도 빠지면 주기성이 남는다):

1. 색상·명도 미세 변화 (tonal / value drift)
2. 결·무늬의 길이와 위치 변화 (grain run length, feature placement)
3. 얼룩·매듭·스크래치의 위치와 강도 변화 (blemish position + intensity)
4. 홈 깊이·표면 거칠기 변화 (groove depth, micro-roughness)
5. 반사 하이라이트 분포 변화 (sheen distribution) — 단, 방향성 조명은 금지(2단계 delight 유지)

추가로 **두 가지 금지**를 항상 넣는다:
- **랜드마크 금지:** 큰 얼룩·독특한 매듭·진한 선·특정 색 패치 같은 "눈에 띄는 기준점"을 한 곳에 만들지 않는다 — 그게 반복의 눈금이 된다.
- **대칭/미러 금지:** 가장자리를 접어 맞추는 mirror-tiling·좌우 대칭 배치·체커보드 교대·줄무늬 리듬 금지.

영어 문구(4단계에 삽입):
> `"Introduce natural irregular multi-scale variation across the whole tile — subtle drift in tone and value, varied grain run length and feature placement, blemishes/knots/scratches differing in position and intensity, varying groove depth and micro-roughness, uneven sheen distribution — so that at 3x3 or larger tiling no periodicity, checkerboard rhythm, banding, or mirrored symmetry is perceivable. Do NOT mirror or flip edges to achieve seamlessness, and do NOT place any single dominant landmark feature."`

> ⚠️ 이 랜덤화는 **표면 층에만** 적용한다. 구조 층(그리드·줄눈·모듈 정렬)은 위 규칙대로 여전히 완벽 규칙 고정이다. 단 **목재·루버는 예외 처리** — 아래 전용 절 참조.

## 빠른 흐름

1. **모드 판단**: 클로즈업 1장 → 모드 A / 장면 + 재질 지정 → 모드 B
2. **재질 파악**: 종류(콘크리트·벽돌·목재·패브릭·석재·금속·타일 등), 색, 패턴 스케일
3. **PROMPT + NEGATIVE 작성** (아래 순서) — 재질이 무엇이든 **다중 스케일 랜덤화 문구를 반드시 포함**하고, 출력 전 3×3 게이트 체크리스트를 통과시킨다
4. **PROMPT + NEGATIVE 두 섹션만** 출력 — 설명·분석·주석 없음 (단, 두 섹션이 끝난 **뒤에** 실행법 안내를 덧붙이는 것은 허용·필수)

카메라 브랜드(Sony, Canon 등) 절대 명시하지 않는다 — 텍스처에는 카메라 자체가 없어야 한다.
MJ 파라미터(`--v`, `--ar` 등) 포함하지 않는다.

## 출력 원칙

- **PROMPT와 NEGATIVE 두 섹션만** 출력 — 두 섹션 앞·사이에는 설명을 넣지 않으며, 실행법 안내(원본 첨부·img2img 모드·설정값)는 두 섹션이 모두 끝난 **이후에만** 덧붙인다
- 단, 사용자가 "프롬프트만 줘"라고 엄격 출력을 요구하면 실행법 안내를 생략한다 — **사용자의 출력 계약이 우선**
- **NEGATIVE 사용처:** NEGATIVE 섹션은 **항상 출력**(조건부 생략 금지)하되, 제목을 `NEGATIVE (SD/ComfyUI 디퓨전 전용 — gpt-image·나노바나나에는 입력하지 않음)`으로 표기한다. gpt-image·나노바나나(Gemini) 등 negative 입력 필드가 없는 의미기반 생성기 대상이면 이 섹션은 입력하지 않고, 핵심 억제 항목을 긍정형으로 PROMPT에 흡수한다(예: baked shadows 억제 → `"perfectly even shadowless lighting"`, seams 억제 → `"perfectly continuous edges"`)
- PROMPT는 **하나의 연속된 영어 단락**, NEGATIVE도 **하나의 연속된 영어 단락**
- 사용자가 PBR 맵(노멀/러프니스/AO)을 요청하면 그때만 추가 섹션을 붙인다 (아래 "PBR 맵 확장")

---

## 모드 판단

**모드 A — 마감재/표면 클로즈업 1장:** 그 이미지의 표면 전체가 타겟 재질. 화면을 꽉 채운 콘크리트·벽돌·러그 등.

**모드 B — 공간/장면 이미지 1장 + 재질 지정:** 이미지 안에서 사용자가 말한 재질 영역(예: "파란 카펫", "왼쪽 벽돌 벽")만 식별해 그 부분으로 텍스처를 만든다. 반드시 어느 재질인지 사용자에게 확인된 상태에서 진행한다.

### 통합 원칙 ★ (한 재질 = 한 장)

사용자가 **하나의 대상("벽체", "바닥", "이 벽")** 을 지정하면, 그 안에 색·톤·구역이 여러 개여도 **절대 여러 장으로 쪼개지 않는다.** 항상 **한 장의 텍스처로 합쳐서** 출력한다 — 3D에서 한 번에 매핑해 쓰는 게 목적이기 때문이다.

- **단일 톤 면:** 그대로 사방 심리스 정사각 텍스처.
- **여러 구역으로 구성된 면(예: 상단 베이지 + 중간 띠 + 하단 그레이, 웨인스코트, 투톤 벽):** 그 면의 **세로 구성(composition)을 그대로 보존한 "벽 섹션 텍스처" 한 장**으로 만든다.
  - **가로(좌우) 방향만 심리스 타일링** — 긴 벽을 감싸도록.
  - **세로 구성은 전체 높이 한 섹션으로 유지** — 세로로는 타일링하지 않는다.
  - 1:1 강제하지 말고 **그 면의 비율(wall-section aspect)을 보존**한다.
  - 첫 문장에 `"capture the entire [면] as a single unified wall-section texture that can be applied at once, preserving its full vertical composition — [상단 구역], [중간 띠/구분 요소], [하단 구역]"` 를 명시한다.
  - Seamless 4단계는 `"horizontally seamless and tileable left-to-right ... keep the vertical composition intact as one full wall-height section"` 로 바꿔 쓴다.

여러 재질을 **각각 따로** 원하실 때만(사용자가 명시적으로 "따로", "각각", "분리해서" 라고 할 때) 분할 출력한다.

---

## PROMPT 작성 순서

### 1. 출력물 성격 선언 (첫 문장) ★★★

**기본(권장) — img2img 변환 프레이밍** (위 ⭐0순위 원칙): 원본 첨부 + 이미지 편집으로 쓸 때.
> `"Use the ATTACHED reference image as the exact source and transform THAT SAME [면/재질] into a flat orthographic seamless tileable PBR albedo texture — do not invent, redesign, or re-imagine. Preserve precisely as in the source: [배치/모듈/색/결/줄눈]."`

**대안 — 설명 프레이밍** (텍스트 전용 생성기에서만): 원본을 못 첨부할 때.
> `"A flat orthographic seamless tileable PBR albedo (base color / diffuse) texture map of [재질 구체적 묘사 — 색상값·패턴 스케일·모듈 치수까지 직접 서술] for direct use in 3D software."`

> ⚠️ **텍스트 전용 경로에서는 "extracted faithfully from the reference image" 같은 참조 문구를 절대 넣지 않는다** — 첨부되지 않은 이미지를 참조시키면 환각을 유발한다(아래 예시들의 해당 구문도 텍스트 전용으로 복사할 때는 제거하고 Claude가 원본 분석에서 뽑은 구체 묘사로 대체한다).

**모드 B는 영역 한정을 추가:**
> `"...isolate only the [지정 재질, 예: blue low-pile carpet] region from the scene and generate its texture, ignoring all other surfaces."`

예:
- `"A flat orthographic seamless tileable PBR albedo texture map of weathered exposed concrete with fine aggregate grain, extracted faithfully from the reference image for direct use in 3D software."`
- `"A flat orthographic seamless tileable PBR albedo texture map of red clay running-bond brick wall with mortar joints, extracted faithfully from the reference image for 3D use."`

### 2. Delighting(탈조명) — 가장 중요 ★★★

조명 정보를 완전히 제거한다고 강하게 명시한다. 이게 약하면 3D에서 그림자가 두 번 생긴다.

> `"Completely delit: neutralize all direct and indirect lighting to zero, erase every cast shadow, self-shadow, specular highlight, glare, hotspot, and lighting gradient. Leave only the pure even base-color albedo data that will react solely to virtual lights in 3D software. Uniform neutral studio illumination, perfectly flat and dry color."`

### 3. Orthographic(정면 평탄화)

> `"Perfectly flattened straight-on orthographic front view as if photographed exactly perpendicular to the surface; correct all perspective, foreshortening, and lens distortion while strictly preserving the material's inherent structural forms (brick coursing, plank layout, weave direction, tile grid) without warping."`

### 4. Seamless + Stochastic(무봉제 + 비반복)

**유기적 재질(콘크리트·석재·흙 등, 모듈 없음):**
> `"Perfectly seamless and tileable across all four edges with no visible seam lines; ensure natural continuity and stochastic non-repeating variation so the texture never looks artificially repeated when tiled over a large surface; disperse or remove any distinct landmark feature — isolated stains, standout marks, single eye-catching spots — that would reveal the repetition."`

**규칙적 모듈 재질(패널·타일·벽돌 등) — 구조/표면 분리 필수 ★:**
> `"CRITICAL — keep the [panel/tile] grid perfectly regular and uniform: evenly sized modules with crisp, straight, continuous, consistently aligned joint lines and identical spacing across the entire texture; do NOT randomize, offset, stagger, break, shift, or distort the grid. Perfectly seamless and tileable across all four edges with no visible seam lines; apply subtle natural variation ONLY within the surface texture (fiber/grain/weave) so it does not look mechanically cloned, but NEVER vary, offset, or break the joint grid; remove any isolated stain, hardware fitting, or standout mark."`

**공통 필수 — 두 경우 모두 위 "다중 스케일 랜덤화" 문구를 이어 붙인다:**
> `"Introduce natural irregular multi-scale variation across the whole tile — subtle drift in tone and value, varied grain run length and feature placement, blemishes/knots/scratches differing in position and intensity, varying groove depth and micro-roughness, uneven sheen distribution — so that at 3x3 or larger tiling no periodicity, checkerboard rhythm, banding, or mirrored symmetry is perceivable. Do NOT mirror or flip edges to achieve seamlessness, and do NOT place any single dominant landmark feature."`

### 4-W. 목재 · 루버 전용 규칙 ★ (구조 유지 + 판재 개체차)

목재·우드 루버·플랭크·슬랫은 "모듈 재질"이면서 동시에 "판재마다 달라야 자연스러운" 재질이라 위 두 원칙이 충돌한다. 분기 기준:

- **유지(구조):** 가로/세로 루버 진행 방향, 판재 정렬·직선성, 줄눈(홈) 연속성, 전체 리듬. 무너뜨리지 않는다.
- **차등(개체):** 판재마다 나뭇결 패턴, 매듭 위치·개수, 톤(명도·채도), 홈 그림자 강도, 미세 음영을 **눈에 띄게 다르게** 한다. 모든 판재가 복제된 클론처럼 보이면 실패.
- **폭:** 원본이 균일 폭이면 폭 자체는 유지하되 결·톤·매듭으로 차이를 만든다. 원본이 불규칙 폭이면 그 불규칙 리듬을 보존한다. 어느 쪽이든 **폭을 무작위로 흩뜨려 판재 구조를 무너뜨리지 않는다.**
- 과도한 랜덤으로 지저분해지지 않게 — 실제 목재처럼 **정돈된 랜덤성**.

> `"Keep the louver/plank direction, alignment, straightness, and groove continuity exactly as in the source. But make each individual board distinct — every plank must have its own wood grain pattern, knot placement and count, tonal value, groove shadow depth, and subtle shading, so no two boards look cloned or mirrored. Keep the randomness orderly and realistic like real timber; do not scatter plank widths or break the board structure."`

### 5. 재질 충실도 + 사양

재질 고유의 색과 미세 디테일은 살린다.

> `"Strictly photorealistic and faithful to the original material — preserve exact base-color values and micro-detail (pores, grain, fiber, micro-scratches, surface roughness texture). 4K ultra-high resolution (3840px or higher), 1:1 square aspect ratio, no watermark, no text. No artistic photography effects."`
>
> ※ 비율 분기: 위 `1:1 square aspect ratio`는 일반 타일링 텍스처 기본값이다. **통합 모드(WALL_SECTION)에서는 1:1을 강제하지 않고** `preserve the wall-section aspect proportion`으로 대체한다(예시 참조).

재질별 디테일 키워드는 아래 "재질별 키워드" 참고.

---

## NEGATIVE 작성

카테고리 순서대로, 하나의 영어 단락으로:

**탈조명 실패 억제 (최우선):**
```
baked shadows, cast shadows, self-shadows, drop shadows, specular highlights, glare, hotspots,
directional lighting, lighting gradient, baked ambient occlusion, uneven illumination, shiny reflections
```

**원근/왜곡 억제:**
```
perspective distortion, lens distortion, vanishing point, angled view, tilted surface,
foreshortening, warped structure, skewed pattern
```

**타일링 실패 억제:**
```
visible seams, seam lines, tiling seams, obvious repeating pattern, repetition artifacts,
mirrored edges, distinct landmark features, isolated stains, standout marks, single eye-catching spot,
mirrored symmetry, flipped edges, kaleidoscope symmetry, checkerboard rhythm, striped banding,
periodic pattern, regularly spaced knots, identical cloned planks, uniform repeated grain
```

**그리드 붕괴 억제 (모듈/패널/타일/벽돌 재질 필수 — 재질별 취사 규칙 준수):**
```
irregular grid, broken grid, misaligned joints, shifted rows, randomized layout,
distorted grid, warped joints, wavy seam lines,
inconsistent module size, discontinuity band, mismatched rows
```
- **정렬형 그리드 재질에만 추가**(타일·패널·커튼월 등 줄눈이 상하좌우 일직선인 경우): `staggered joints, offset panels, running-bond offset`
- **어긋쌓기가 정상 패턴인 재질에는 위 3개 토큰 금지**(벽돌 running bond, 헤링본 등) — PROMPT의 `running-bond coursing`과 충돌해 정상 패턴 자체를 억제한다. 대신 `inconsistent coursing, uneven course height`를 쓴다.

**재질 정체성 상실 억제 (원본 재질을 다른 재질로 바꾸지 않게):**
```
lost original texture, flat smooth stone, ceramic tile look, plain concrete, polished surface,
smeared texture, wrong material, generic surface
```

**아트 효과/스타일화 억제:**
```
artistic effects, photo filters, vignetting, chromatic aberration, color grading, HDR,
oversaturation, stylized, illustration, painterly, bokeh, depth of field, blur
```

**색·재질 오염 억제:**
```
color shift, recolored, altered material color, inaccurate base color, fake material,
plastic look, procedural look, AI texture artifacts
```

**품질 억제:**
```
low resolution, blurry, soft focus, noise, jpeg artifacts, watermark, text, logo, border, frame
```

---

## 재질별 키워드 (PROMPT 5단계에 섞어 사용)

- **콘크리트:** `fine aggregate grain, subtle tonal mottling, form-tie marks, micro-pores, matte cement surface, hairline variation`
- **벽돌:** `clay brick texture, mortar joint depth, slight color variation per brick, surface pitting, running-bond coursing`
- **목재:** `natural wood grain, pore texture, plank seams, knots, directional fiber, low-sheen satin grain`
- **패브릭/카펫:** `woven fiber texture, visible weave, pile direction, thread variation, soft matte absorption`
- **석재/대리석:** `mineral veining, stone porosity, soft vein transition, micro roughness, honed surface`
- **금속:** `brushed metal grain, micro scratches, subtle anisotropic direction, matte metallic base color`
- **타일:** `ceramic surface, grout line grid, slight glaze variation, edge bevel, uniform module`

---

## 출력 전후 검수 — 3×3 타일 게이트 ★ (건너뛰지 않는다)

프롬프트를 내기 **전**과 결과 이미지를 받은 **후**, 두 번 다 "대형 3D 벽면에 반복 적용" 기준으로 판정한다.

**프롬프트 검수(작성 직후, 출력 전):** 아래가 프롬프트에 전부 들어갔는지 확인 — 빠졌으면 보강 후 출력.
- [ ] 4방향(또는 WALL_SECTION은 좌우) 심리스 명시
- [ ] 다중 스케일 랜덤화 5축(톤·결 길이/위치·얼룩 위치/강도·홈 깊이/거칠기·하이라이트 분포)
- [ ] 미러/플립/체커/줄무늬 리듬 금지, 단일 랜드마크 금지
- [ ] 구조 층(그리드·줄눈) 고정 — 목재/루버면 4-W 개체차 규칙
- [ ] delight · orthographic · 테두리/그림자/글자/워터마크 제거

**결과 검수(이미지 수령 후):** 3×3 이상으로 깔아 본 기준으로 판정한다.
- 타일 경계선이 보이는가 / 같은 매듭·얼룩·진한 선이 일정 간격으로 되돌아오는가 / 좌우·상하 대칭(미러)이 보이는가 / 체커보드·줄무늬 리듬이 생기는가
- 하나라도 보이면 **통과시키지 않는다.** 랜덤화 문구를 더 강하게(변화 폭 확대 + 랜드마크 제거 명시) 고쳐 재생성한다.
- 사용자에게 안내: 포토샵 `필터 > 기타 > 오프셋`(가로/세로 50% 이동)으로 이음매를 즉시 확인할 수 있고, 3D에서는 UV 타일링 3×3으로 미리보기.

## PBR 맵 확장 (옵션 — 요청 시에만)

사용자가 "노멀맵", "러프니스맵", "AO맵", "PBR 풀세트"를 요청하면, 같은 재질에 대해 추가 섹션을 출력한다. 각 맵은 albedo와 동일한 구도·타일링을 공유해야 한다.

> ⚠️ 이미지 생성기로 만든 노멀/러프니스/AO는 **물리 측정 기반 PBR이 아니라 시각적 추정 맵**이다. 3D에 바로 넣지 말고 Substance/Materialize/렌더러 프리뷰에서 검수·보정 후 사용하도록 안내를 덧붙인다.

- **NORMAL MAP PROMPT:** `"Tangent-space normal map of the same [재질] texture, same seamless tiling and alignment as the albedo, dominant blue/purple palette, encoding surface height as RGB normals, no color/albedo information, no lighting."`
- **ROUGHNESS MAP PROMPT:** `"Grayscale roughness map of the same [재질] texture, same tiling, white = rough and black = smooth, representing micro-surface variation only, no color, no lighting."`
- **AO MAP PROMPT:** `"Grayscale ambient occlusion map of the same [재질] texture, same tiling, soft contact shadows in crevices and joints only, white = exposed, dark = occluded, no albedo color."`

---

## 예시

→ **`references/examples.md` 에 있다.** 작성 형식이 헷갈리거나 완성본 참고가 필요할 때 읽는다.
해당 상황이면 넘기지 말고 그 파일을 반드시 읽는다.

