# Higgsfield 제작 표준 (2026-11-24 재학습, 26편 원본 판독)

> 이미지·영상 생성 단계(본인 시트·장소·컷)를 시작하기 전에 이 문서를 끝까지 읽고, 계획에 "이 단계 = 이 문서 몇 절 몇 번"을 적어 보여준 뒤 진행한다(SKILL.md 점검 73).
> 원본 노트: `G:\내 드라이브\AUSURA\AI-Sessions\raw\2026-11-24_힉스필드_재학습\<id>\notes.md` 27개 + `D_묶음_요약.md`. 이전판(2026-11-22) 중 아직 맞는 것은 부록 A에 남겼다.
> 근거 표기: `id mm:ss`(필요하면 프레임 f번호). **[추정]** = 영상에 직접 없고 내가 이어 붙인 것. Higgsfield 사용은 매번 허락(SKILL.md 0절, rules.md).
> 영어 프롬프트·화면 글자는 영상에 보인 그대로 옮겼다. `<…>` 는 우리가 채울 자리.

## 0. 출처 성격

| 구분 | id | 성격 |
|---|---|---|
| 실제 사람 + 사진·영상 기반 | oqtXc0yI1S8 | 실존 인물(Iman) 사진 1장 + 의상 사진 + 제품 사진 → 시트 4장 중 "가장 닮은 것" 고름 |
| | X7Uw_cWBpzs | 진행자 본인 얼굴을 **180° 회전 영상**으로 등록, 몸·옷·동작은 실촬영 대역에서 |
| | wFbgrPmVXb0 | 본인 사진 1장 → GPT Image 시트. 단 일부러 다른 사람(알비노)으로 바꿈 — "본인과 똑같이"를 증명하지 않음 |
| | 6e7ly85bZB8, ECS0rouFyqg, G3Blhpev-Q0 | 실촬영 원본 1개에서 각도·장소·빛 바꾸기(도구·프롬프트 화면 없음) |
| 가상 인물(튜토리얼, 화면 설정·프롬프트 있음) | FRukXPBqlNo, kFKpcCHkuPI, ktGkJfxNN9M, sCukTWZEt7Q, cBxKZcalwkM, 1BzzdY-nK9A, reFzEtCG_m8(3D 애니 스타일) | 시트·장소·Seedance 2.5 흐름 |
| 쇼츠(방법 짧게) | 08RrfcoLKsg, JLEZSpDj4rA, iPZlaTa4UWo, fFYIn6rG3GM, 6TZn1dSR3dg, fHxNbhwN41M, ZcAgCL79D9c, xP8GNKtML0s, vFXWLI5Ks7g | 크리처 파이프라인·초안·부분 수정·연기 |
| 결과물·광고만(방법 없음) | UQDM-ZigvGo(완성 단편, 관찰만), jJhfBevWZdE, o9zVslma8zg, cTHeTWQJ0tg(무제한 광고) | |
| 외부 한국어 가이드 | tA3ad8v6OQw(AI 아스트라, Higgsfield 공식 아님) | 드래프트·피드백·목소리 이어붙이기 |

**영상에 없던 것**(지어내지 말 것): ① 실제 인물 닮음을 수치로 맞추는 법 ② 사람이 배경보다 커지는 문제의 직접 해법(공룡 크기만 X7Uw) ③ 회색 더미로 사람 연기를 성공시킨 예(reFz는 실패라고 말함) ④ 4K 확정 비용 ⑤ 영상 생성 대기 시간 ⑥ 설명란의 스킬 파일 원문.

## 1. 공통 규칙

1. **자산 먼저, 컷은 나중.** 인물·장소·소품을 먼저 만들고 Element(`@char_…`, `@loc_…`, `@prop_…`)로 저장, Claude에도 같은 이름으로 준다 — reFz 04:10, ktGk 02:59, wFbg 06:09, vFXW 0:49.
2. **두 번 이상 나오는 것은 전부 자산**(팀·공·소품·엑스트라 그룹). 없으면 모델이 엉뚱한 사람·물건을 지어낸다 — ktGk 13:27·23:15, reFz 22:00(빈 택시에 랜덤 승객), kFKp 6:48.
3. **캐릭터 시트 = 회색 배경 + 큰 얼굴 1칸 + 목 아래 몸 앞·뒤.** 얼굴은 한 칸에만 — ktGk 03:10(f0120), kFKp 2:08, cBxK 05:10("ONE CLEAR FACE REFERENCE"), tA3a 3:40.
4. **시트의 배경·조명·자세는 영상에 물려주지 않는다고 매번 적는다**: `Backdrop, lighting and poses of the reference are not inherited.` — wFbg 15:06(f_0454), sCuk 07:29(f_0258), 1Bzz f0362.
5. **기준 사진은 지루하게**(플래시·회색 배경·강한 그림자, 멋진 조명·안개·멋진 각도 금지). 분위기는 영상 단계에서 — fFYI 0:26, FRuk 06:35.
6. **소스 이미지의 결함은 영상에서 커진다**: 이마 하이라이트 날림 → 플라스틱 피부, 가는 줄무늬 옷 → 슬롭 — 1Bzz 07:40·11:38.
7. **장소는 사람 없이, 정면이 아니라 3/4 시점, 행동할 빈 자리를 남겨서** 만든다 — cBxK 06:53, 1Bzz 05:11, kFKp 3:53("Always go for a three-quarter angle"), oqtX 03:20("space … for the action").
8. **인물을 장소 사진에 붙여 넣지 않는다.** 시트 + 빈 장소를 Seedance에 같이 넣어 장면을 한 번에 그리게 한다 — FRuk 07:46·10:26, wFbg 06:44, kFKp 8:53.
9. **장소 참조는 '무엇만' 쓰는지 적는다**: `Geometry only; camera angle and any people in it are ignored.` — kFKp f_0300 / `NOT a keyframe: framing and camera moves come from this prompt` — sCuk f_0426.
10. **크기·위치는 말이 아니라 그림으로.** 말로 "사람 키"를 적어도 지켜지지 않았다 → 크기·흐림이 이미 들어간 배치 스틸을 `placement and scale only`로 — X7Uw 03:57·04:11(f0131, f0208).
11. **맨 앞에 와이드 1개.** 클로즈업으로 시작하면 모델이 몸 전체를 못 봐 자세·자리를 틀린다(편집에서 뺀다) — ktGk 06:39, kFKp 9:34·10:31, oqtX 10:05.
12. **3D 프리비즈는 카메라·리듬·크롭·타이밍·해 방향만.** 색·재질·회색 배경·박스 모양·컷은 베끼지 않는다. 더미를 자세히 만들수록 모델이 더미 모양을 베끼고 캐릭터 시트를 무시한다 — reFz 16:22·20:12(f618)·26:24.
13. **프리비즈 카메라가 너무 가까우면 모델이 배치를 못 알아본다 → 한 단계 뒤로** — reFz 23:05.
14. **섬세한 인물 연기는 3D 더미로 넘기지 않는다**(실패 사례) — reFz 25:04~27:12.
15. **동작은 글로, 물리 순서·초 단위로.** 연기는 GOAL·MOTIVE·OBSTACLE·TACTIC + 눈에 보이는 행동 — xP8G 0:18, sCuk 08:04, X7Uw f0305.
16. **말로 안 되는 동작은 실제 사람 영상을 `MOVEMENT REFERENCE ONLY`로**(사람·옷·방·빛·카메라는 가져오지 않음) — ktGk 09:28(f0304), oqtX 21:41(춤 영상), ktGk 17:36(친구 춤을 분석한 dance skill).
17. **480p 초안 → 고르고 → 같은 테이크를 1080p/4K로.** 새로 뽑는 게 아니라 같은 카메라·타이밍·소리 그대로 커진다 — 6TZn 0:06~0:27, wFbg 07:02(`Recreate`), ktGk 10:53(`Generate in 1080p`), tA3a 5:42.
18. **같은 샷 세트로 여러 테이크 → 컷마다 베스트를 골라 잇는다** — 1Bzz 14:44, ktGk 05:27, wFbg 14:13(6번 생성에서 골라 붙임).
19. **틀리면 프롬프트 말고 참조부터 의심하고 고친다**(핸들 위치, 이빨 색, 글자) — 1Bzz 19:44·10:29·13:31.
20. **부분만 고친다**: `Keep the rest the same.` / `Rewrite only the … camera direction` / 프레임 1장을 뽑아 그 부분만 고쳐 다시 참조 — fHxN 0:14, ktGk 15:50(f0484), 1Bzz 13:31.
21. **조명이 틀리면 다시 뽑지 말고 relight, 색은 HEX로 옮긴다** — wFbg 12:20(f_0371), fHxN 0:34, sCuk 07:08(f_0216).
22. **단어는 글자 그대로 과반영된다**("very white teeth" → 빛나는 이, "mushroom-shaped" → 버섯) — 1Bzz 10:14, reFz 14:20.
23. **수정 지시는 숫자로**(몇 초·어떤 앵글·무슨 대사). "멋있게"는 아무것도 안 바꾼다 — tA3a 6:02~7:02.
24. **연기 먼저, 목소리 나중** — xP8G 0:49, sCuk 08:44.

## 2. 이 프로젝트의 단계별 표준 순서 (본인 178cm 보통 체형 실사 뮤비)

### ① 본인 캐릭터 시트
- **이미 확정 시트가 있으면 새로 만들지 않는다.** 확정본(작업 폴더 `확정기록.md`의 confirmed_sheet)을 Element로 쓰고, 옷만 바꿀 때는 Seedream 편집으로 "얼굴 그대로" — ktGk 04:20(f0138 `keep his exact face from @char…`), cBxK 05:52(f_0182).
- 처음 만들 때의 입력·순서(실제 인물 근거는 oqtX·wFbg·X7Uw):
  1. 본인 사진(얼굴·머리 기준) + 의상 사진(남의 얼굴은 잘라 낸 것) + 소품 사진을 한 요청에 넣고 **역할을 그림마다 하나씩** 적는다 — oqtX 02:23, FRuk 05:05(`Image 1 is … Image 2 is …`).
  2. 4장 뽑아 **가장 닮은 1장을 사람이 고른다.** 룩이 바뀌면 다시 4장 → "closest" — oqtX 02:38·03:52·06:32.
  3. 모델: Soul은 i2i가 안 돼 실제 인물엔 못 쓴다 — wFbg 01:33. 영상은 GPT Image 2.5 Sunburst(3:2, 4K, 4/4) — wFbg 01:40(f_0051). 우리 실측은 Nano Banana Pro가 본인 닮음이 낫다(SKILL 점검 62, 2026-11-24 사용자 판정). → **Nano Banana Pro 먼저, 안 닮으면 GPT Image 최신(2.6)** [추정: 영상은 2.5, 우리 규칙은 최신판].
  4. 피부·머리가 플라스틱이면 Seedream 5.0 Pro에 시트 + 머리카락·피부·원단·배경 참고사진을 같이 넣고 "무엇을 어디서 가져올지" 지정 — wFbg 02:08~02:41(f_0073).
  5. 목 아래 크롭은 Seedream 편집으로(얼굴은 초상 칸 하나만) — kFKp 1:52(f_0061).
  6. (선택) 비디오 엘리먼트: 시트 + 본인 목소리 짧은 녹음 → `Create video element` → `Generate 160` — wFbg 03:45~04:38(f_0140). 얼굴 움직임·목소리까지 고정.
- **몸·키 문장**: 키·체형을 숫자로 시트 프롬프트에 — wFbg 01:02(`about 180 cm tall …`), cBxK 05:28(`Give her a slim, 175 cm body`). 우리 값: `178 cm, slim average build, shoulders about 46 cm` (SKILL 점검 66·50). 볼살·얼굴 넓이 형용사("soft full cheeks")는 **얼굴 클로즈업 프롬프트에만**, 전신에 쓰면 몸 전체가 통통해진다(점검 66). 편집 때는 `Do not reshape, slim, widen` — 1Bzz 17:50(f0539). 시트 두 몸 칸은 `identical scale, feet on the same ground line` — kFKp f_0060, FRuk 10:06.
- **닮음 판정**: ① 확정 사진과 **나란히** 보여 사용자 확인(점검 49) ② `face_score.py`로 확정 얼굴 대비 0.6 미만 반려(점검 66) ③ 눈은 따로(점검 52) ④ 선글라스 없이 판정(점검 62). 영상 쪽 기준은 "사람이 4장 중 고름"뿐이다 — oqtX 02:38. 공식 단편도 얼굴 인상이 컷마다 흔들린다 — UQDM 5:58·9:26·13:36.

### ② 장소 자산
- 사람 없는 빈 장소, 3/4 시점, 행동할 빈 바닥 — cBxK 06:50(f_0206 `with no people … three-quarter view`), wFbg 04:54(`Empty location, no people or cars.`), 1Bzz f0147.
- 출발은 실제 사진(한국이면 한국 사진) → Seedream 편집 "Edit the reference photograph and keep it a real photograph … Change only: …"(SKILL 점검 56, 우리 검증 경로). 영상에서도 실제 레퍼런스 사진 6장으로 장소 조명·분위기를 먼저 고정 — kFKp 3:18(f_0105~0126).
- 이야기 동선이 보여야 한다(회사 뒷문에서 나오는 장면이면 그 건물 외벽이 보이게). 생성 전에 동선(입구·행동 자리)을 평면에 정하고 프롬프트에 넣는다 — cBxK 06:39(f_0203~0210 Table/Runway/entrance). 사용자 승인 전 스틸에 쓰지 않는다(점검 71).
- 어둡지만 구석까지 읽히게: `no fully black crushed areas anywhere`, 장면 속 광원만 — wFbg 04:54(f_0148), 06:54(`practical light only`).
- 잡동사니·반복되는 얇은 구조물 최소화(움직이면 녹아 뭉개짐) — sCuk 05:42, 점검 57.
- **같은 장소 여러 각도 얻는 법**:
  1. 역방향 뷰를 "identical to the approved main location" 조건으로 따로 만든다 — wFbg 12:34(f_0378).
  2. [2026-11-24 실측] 5초 480p 한 번에 "앞으로 → 오른쪽 → 위로" 세 무빙을 넣으면 오른쪽으로 조금 도는 것만 나왔다(각도 차이 작음) → 무빙은 투어 영상 1개에 하나씩, 또는 10초 이상으로.
  2-1. 장소 1장 → Seedance로 **빈 방 짧은 투어 영상**(wide·medium·overhead) → 프레임을 떠 각도판·블로킹 탑뷰로 — wFbg 15:34(f_0468).
  3. 마스터 하나에서 파생하면 방 요소가 유지된다 — ECS0 0:01~0:21.
  4. 좋은 결과의 첫 프레임을 다음 생성의 start frame으로 — X7Uw 12:26(f0372).
- **장소 잠금 문장**: `@loc_… — LOCATION LOCK: the exact room from this image, unchanged.` — cBxK f_0248. 인물마다 뒤 랜드마크 `WHAT IS BEHIND EACH OF THEM` — kFKp 10:00(f_0302). 리버스 앵글은 전역 배경 규칙을 지우고 샷마다 배경을 따로 + 앵커(건물 모서리) 기준 카메라 — kFKp 12:00(f_0363).
- 장소 안 기존 물체와 지시가 충돌하면 그 자리를 단색 덩어리로 표시한 판(MARKED)을 만든다 — oqtX 09:16.
- 한 번만 쓰는 장소는 이미지 없이 글로 — oqtX 17:22, sCuk 12:31. **우리 장소는 여러 컷에 반복되므로 해당 없음**(점검 67·72).

### ③ 씬 생성 (Seedance 2.5 + Elements)
- **모드·설정**: `Seedance 2.5`, `References`, 16:9 또는 21:9, 길이 4~30초, 배치 `1/4`~`4/4`, `High`, 소리 `On` — reFz f618, kFKp f_0265, wFbg f_0208. 한 번에 최대 30초 — tA3a 4:28. 출력 최소 4초, 입력 영상 최소 2초 — X7Uw 05:54.
- **길이 고르기**: 같은 장소·같은 인물 컷은 한 생성에 묶을수록 일관(여러 샷 + 하드컷) — tA3a 4:58, wFbg 15:54(15샷 × 2초 하드컷 30초). 춤 클립은 우리 실측상 4~5초·큰 동작 1~2개(점검 59). 감정 장면은 롱테이크 — tA3a 3:00.
- **프롬프트 블록 순서**(앞 20%를 모델이 가장 지킨다 — reFz 16:22):
  1. `[Generation Goal]` 길이·샷 수·컷 수 — tA3a f_0169, wFbg f_0478(`FIFTEEN shots joined by FOURTEEN HARD CUTS`)
  2. `SCENE CONTEXT` + 스타일 — reFz f618, X7Uw f0118
  3. `ACTIVE REFERENCES` — 그림마다 역할만 + `100% matches the reference` + 물려주지 않을 것 — reFz f498, wFbg f_0454, sCuk f_0258
  4. `LOCATION LOCK` + `WHAT IS BEHIND HIM` — cBxK f_0248, kFKp f_0473
  5. `CAMERA / OPTICS` — 렌즈 mm·화각·카메라 높이 — wFbg f_0203(`Close-ups: 47° … wide: 84°`), reFz f542(`about 25 cm above the asphalt`)
  6. `ACTION TIMING` 초 단위 — 08Rr 0:41, kFKp f_0258
  7. `LIGHTING` 장면 광원·방향·색온도 숫자 — X7Uw f0126(`6500 K`), sCuk f_0258
  8. `LOCKS & CONSTRAINTS` — reFz f546
  9. `SOUND` — FRuk f0247(`No music, no dialogue, no text.`)
- **움직임 참조**: 춤·동작 영상은 `MOVEMENT REFERENCE ONLY. … Take nothing else from the clip: not its person, clothes, room, light or camera.` — ktGk f0304.
- **3D 프리비즈 쓰는 법**: 프리비즈 mp4를 `@Video 1`로, `camera movement, rhythm, and sun direction` 만 — reFz f618. 같이 적을 것: `Retain no environmental elements from the original video.` `Do not reproduce the reference's multiple cuts.` — reFz f618. **우리 추가[추정]**: `@Video 1 is a grey dummy: take only camera, framing, his screen position and size; do not copy the dummy's body shape or pose.` 블로킹 그림은 `only for the characters' starting positions, not as a keyframe` — wFbg 15:48(f_0475).
- **가져올 것 / 버릴 것(프리비즈)**: 가져올 것 = 카메라 자리·렌즈·높이·무빙·타이밍·인물 위치·화면 크기·해 방향. 버릴 것 = 더미 자세·몸 모양·회색 질감·컷 나눔 — reFz 16:22·26:24, SKILL 점검 70.
- 원하는 앵글이 테이크마다 바뀌면 잘 나온 테이크 스크린샷을 `COMPOSITION KEY` 참조로 추가. 단 그 스크린샷이 시트와 다르면(소품 누락) 먼저 고친다 — reFz 23:43~25:03(f498 image_7).

### ④ 수정
- 좋은 점(연기·카메라)은 남기고 고칠 점만 적어 재생성, 두 테이크 비교 — cBxK 09:16·14:25.
- 원인이 참조면 참조를 고친다(프롬프트 반복 수정 금지) — 1Bzz 19:44~20:10.
- 부분 수정 한 문장: `Replace … Keep the rest the same.` — fHxN 0:19 / Kling Image 4.0 `Swap the laptop for a book` — ZcAg 0:03.
- 프레임 1장 뽑기 → 그 부분만 고침 → 다시 참조: "GRAB A FRAME / FIX IT / FEED IT BACK" — 1Bzz 13:31.
- 카메라만: `Rewrite only the … camera direction.` — ktGk f0484. 조명만: `change ONLY the lighting` — wFbg f_0371.
- 동작이 짧게 끝나면 `Extend`(Sequel/Prequel) — wFbg 16:36(1080p `Generate 192`).
- 좋은 테이크를 다른 앵글로: video-to-video `show the same fight from alternative camera angles. Preserve the choreography` — wFbg 16:16.
- 새 인물·소품은 기존 영상에 Genjutsu `Objects swap`으로 먼저 시험 — sCuk 10:09.

### ⑤ 비용 (초안 → 고르기 → 확정)
- 순서: 흑백 스토리보드(Seedream)로 프롬프트 검증 → 480p 초안 여러 테이크 → 고른 것만 1080p — 1Bzz 02:12, 6TZn 0:06, ktGk 10:53.
- 4K는 질감이 꼭 필요한 컷만(4K 한 테이크를 크롭해 와이드+클로즈업 2컷) — FRuk 08:38.
- 실측 숫자는 3절 표. 무제한 모드는 웹 생성 화면 `Unlimited mode` 토글 — tA3a f_0169, 사용 조건은 SKILL 점검 62(버튼 글자가 `무제한`일 때만).

## 3. 항목 표

| 모델·도구 | 용도 | 설정(화면) | 크레딧·시간(화면) | 근거 |
|---|---|---|---|---|
| Soul 2.0 / Soul Cinema | 가상 인물·장소 후보 대량 | 16:9, 2k, 4/4, Color transfer, Camera Lens Auto | 0.125/장, 4장 0.5, "8 IMAGES · 1 CREDIT" | wFbg f_0105·f_0150, kFKp f_0084, 1Bzz 03:49 |
| Soul 2.0(3:4) | 얼굴 후보 | 3:4 | 0.25 | cBxK f_0126 |
| Soul (i2i 불가) | 실제 인물엔 못 씀 | — | — | wFbg 01:33 |
| GPT Image 2.5 Sunburst | 본인 사진 → 2칸 시트 | 3:2, Max, 4K, 4/4 | 화면에 숫자 없음 | wFbg f_0051 |
| GPT Image 2.6 Sunburst/Flare | 시트(아스트라) | Auto, High, 2K, PNG | 10장 27.5(장당 약 2.75) | tA3a f_0161 |
| Nano Banana Pro | 본인 닮음(우리 실측) | 2K 무제한 | 무제한 시 0 | SKILL 점검 62 |
| Seedream 5.0 Pro | 시트 편집·옷 갈아입히기·장소 편집·색 맞춤 | 16:9, 2K, 1/4 | 3/장(3.5 표시도 있음), 2.5 | reFz f425, kFKp f_0142·f_0177, wFbg f_0073 |
| Kling Image 4.0 | 한 물건만 교체·색 변경 | — | 화면에 없음 | ZcAg 0:03 |
| Video element | 얼굴 움직임·목소리 고정 | Source frames + Add voice + prompt | 160 | wFbg f_0140 |
| Seedance 2.5 Draft | 초안 | 480p, 4~30s | 3/초(8초 24, 30초×4 = 360, 5초 15) | 6TZn 0:11, wFbg f_0210, tA3a f_0171 |
| Seedance 2.5 1080p | 확정 | References, High, 소리 On | 대개 16/초(5초 80, 11초 176, 30초 480, 30초×4 = 1,920). kFKp는 12/초(17초 204, 21초 252) | tA3a f_0171, ktGk f0197, wFbg f_0301, kFKp f_0265 |
| Seedance 2.5 720p | 기본값 | 21:9, 15s | 105 | X7Uw f0035 |
| Seedance 2.5 4K | 질감 컷 | — | 8초 224(직행) | 6TZn 0:14, FRuk 08:07 |
| Extend | 짧은 샷 이어 늘리기 | 480/720/1080p | 1080p 192 | wFbg f_0504 |
| Voice Change | 목소리 고르기 | 프리셋 | 1 | sCuk f_0268 |
| Genjutsu Objects swap | 새 인물 싸게 시험 | 1080p | 화면에 없음 | sCuk 10:09 |
| 작품 총액 | 참고 | — | 1분16초 드라마 1,730 / 광고 2,100 / 5,800 / 6,000 미만 / 8,500 | tA3a 9:20, kFKp f_0494, 1Bzz 21:28, oqtX 26:39, ktGk 26:55 |
| 시간 | 참고 | — | 이미지 11~37초 / 단편 2일 / VFX 8시간 / 18장면 3일. 영상 대기 시간은 화면에 없음 | cBxK f_0126~0182, wFbg 00:38, X7Uw 14:46, reFz 27:13 |

## 4. 레시피 표 (우리 샷 종류)

| 샷 | 참조(순서) | 카메라 | 동작·연기 문장 | 확인 | 근거 |
|---|---|---|---|---|---|
| 춤 히트-홀드 풀샷 | 장소 각도판 → 본인 시트 → (선택) 춤 영상 MOVEMENT ONLY → 프리비즈 @Video 1 | 와이드부터, 렌즈 mm·높이 숫자, 무빙 1개 | 박자 단위: 위치 → 동작(어느 팔·다리) → 정지. `holds still between hits`, `no wind-up`. 스텝 이름으로("two side steps, a quarter turn, a low drop") | 스케일 막대 SCALE_OK, 배경 BG_KEEP_OK | wFbg 10:24(f_0313 beat 구조)·11:30, ktGk 17:36, 점검 59·65·69 |
| 립싱크 클로즈업 | 본인 시트(또는 비디오 엘리먼트) → 장소 | 얼굴이 화면 1/4 이상, 아주 느린 푸시인 | 가사를 따옴표로 초 단위, `generate_audio` 켬 + 보컬 스템 오디오 참조 | lipsync_check 상관 0.4↑ | tA3a 7:16(오디오 참조), wFbg 03:45, 점검 39·58 |
| 카메라 쪽으로 걸어옴 | 장소 → 본인 시트 | 잔디·바닥 높이 24mm, 카메라가 낮게 다가가며 멈춤 | `starts far away … walks straight toward the camera … the camera rushes low toward him, rising slightly, then slows and settles … framing him from the knees up` | 정면 달리기는 얼굴이 바뀜 → 걷기·측면 우선 | ktGk f0304, SKILL 4절 |
| 웜즈아이 킥 | 장소 → 본인 시트 → 프리비즈 | `about 25 cm above the asphalt`, 위로 올려봄 | 차기 순서를 물리 단계로, 착지 후 정지 | 머리 크기(로우앵글에서 머리가 다리보다 작게) | reFz f542, 점검 38(GPT 로우앵글 머리) |
| 장소 와이드 | 장소 각도판만(사람 없으면 생성 없음) | 3/4, 와이드 | 환경 물리(비·김·젖은 바닥) | 장소판 승인 | wFbg f_0148, 점검 71·72 |

## 5. 실제 사용 예시 프롬프트

### (a) 본인 캐릭터 시트 (실제 인물)
영상 문장(wFbg f_0032, ktGk f0120, kFKp f_0060, 1Bzz f0539)을 조립했다. 굵은 숫자는 우리 값.

```
Image 1 is the strict identity reference: his face. Image 2 is a back-of-head photo of the same man. Image 3 is the outfit reference only (clothing, no face, no skin).
Use Image 1 as the strict identity reference for the man's facial structure: bone structure, face shape, eyes, nose, lips, haircut and facial proportions must stay clearly recognizable as the same person. Reproduce the face EXACTLY as it is — no beautifying, no re-lighting. Do not reshape, slim, widen.
Three panels side by side on one flat seamless neutral mid-grey studio backdrop. LEFT: a large head-and-shoulders portrait, the ONLY head on the sheet, no sunglasses. MIDDLE: full-body FRONT view from the base of the neck to the feet, no head. RIGHT: full-body BACK view framed the same way, no head. Both body panels at identical scale, feet on the same ground line.
BODY: a Korean man about 178 cm tall, slim average build, shoulders about 46 cm wide, flat stomach, natural healthy proportions. No gym build, no chubby body.
WARDROBE: exactly the clothes from Image 3.
Soft, even, flat diffuse light like a large broad softbox — no hard shadows, no hotspots, no blown highlights. Realistic natural skin with visible fine pores, completely matte — no beauty filter, no digital smoothing, no plastic or waxy look. No text, no labels.
```
모델: Nano Banana Pro → 안 되면 GPT Image 2.6 → 피부만 Seedream(1절 ① 4번). 4장 뽑아 확정 사진과 나란히.

### (b) 장소 3/4 자산 (비 오는 골목, 회사 뒷문)
실제 한국 사진을 첫 이미지로(점검 56) + 영상 문장(wFbg f_0148, 1Bzz f0147, kFKp f_0126).

```
Edit the reference photograph and keep it a real photograph. Change only: <바꿀 것>.
An empty narrow Korean back alley behind an office building at night in steady rain, the building's grey back door with a small lit sign on the left wall, one wide clear stretch of wet asphalt in the middle left open for the action. No people or cars.
CAMERA: wide 24mm, three-quarter angle looking diagonally down the alley from about head height, showing the door, both walls and the far end in depth.
LIGHT: practical light only — one sodium street lamp at the far end, the lit door sign, a vending machine glow; a soft, low ambient fill so that even the shadowed corners and far end retain readable detail, with no fully black crushed areas anywhere.
Realistic environment physics — rain streaks, puddles reflecting the lamps, light steam from a vent, dripping gutters. Natural true-to-life color, fine film grain, indistinguishable from a real photograph, absolutely no CGI or render look. No readable text.
```
그다음 같은 장소로 역방향 뷰(`identical to the approved main location`)와 Seedance 빈 골목 투어 영상(wide·medium·overhead)을 만들어 각도판으로 뗀다 — 2절 ②.

### (c) Seedance 씬: 비 오는 골목, 문을 박차고 나와 춤 (블록 순서 그대로)
```
[Generation Goal] 10-second photoreal live-action music-video sequence, 16:9, three shots joined by two hard cuts at 3.0s and 6.5s.

SCENE CONTEXT: At night in heavy rain, a young office worker bursts out of the back door of his office building into the alley behind it and starts to dance. Gritty, real, documentary-style music video. Nobody looks into the lens except where written.

ACTIVE REFERENCES
@loc_alley_wide — THE ALLEY: geometry, materials, wet asphalt, the grey back door and the light only. LOCATION LOCK: the exact alley from this image, unchanged. Camera angle and any people in it are ignored.
@char_asura — HIM: identity, face, hair, build (178 cm, slim average build) and wardrobe 100% match the reference at every distance. Take his face only from the portrait panel and his body proportions and clothes from the neck-down panels; never reproduce a cropped head. Backdrop, lighting and poses of the reference are not inherited.
@Video 1 — grey 3D previs: camera position, lens, framing, his screen position and size, and timing only. Retain no environmental elements from it. Do not copy the dummy's body shape or pose. Do not reproduce its cuts.

WHAT IS BEHIND HIM: in shot 1 the back door and the lit sign; in shots 2 and 3 the far end of the alley with the sodium lamp. He stays on the open wet asphalt in front of the door.

CAMERA / OPTICS: shot 1 wide 24mm at head height; shot 2 low camera about 25 cm above the asphalt, 24mm, looking up; shot 3 medium 35mm, slow push-in. Camera always moving, physically real.

ACTION TIMING
0.0–3.0s, SHOT 1 (wide): the door slams open, he steps out into the rain, stops, looks up at the rain for one beat, shoulders drop.
3.0–6.5s, SHOT 2 (low): on the beat he drops his weight onto his left leg, right foot slides out, torso twists toward the lens, both fists close — then he holds completely still for two beats, rain running off his hair.
6.5–10.0s, SHOT 3 (medium): two side steps, a quarter turn, a low drop, and a hard stop; breathing hard through his nose, jaw set.

LIGHTING: the scene's own light only — the sodium lamp from behind at upper right (warm, about 2000 K), the cool sign light from the left; his face half in shadow, no frontal fill. He is lit by the same light as the alley, rain on him, contact shadow and reflection on the wet asphalt. No glow, no beauty lighting.

LOCKS & CONSTRAINTS: one man only, no extra people, no added objects. Same clothes in every shot, soaked and fully opaque. No slow motion, no speed ramps. No text, no logos, no subtitles.

SOUND: rain, the door bang, his footsteps on wet asphalt. No music, no dialogue.
```
초안은 `Seedance 2.5 Draft` 480p `4/4`(10초×4 = 약 120크레딧) → 고른 1개만 `Generate in 1080p`(약 160). 히트 프레임은 편집에서 박자 경계에 놓는다(점검 58). 실제 사용 전 컷별 숫자는 프리비즈·콘티 값으로 바꾼다.

## 6. 오늘 문제별 답

| 문제 | 영상의 답(근거) | 영상에 없음 → 우리 대책 |
|---|---|---|
| (a) 거인처럼 보임 | 말로 크기를 적어도 무시됨 → 크기가 들어간 배치 스틸 `placement and scale only`(X7Uw 03:57·04:11·f0208), 기준 인물 스크린샷을 크기 가이드로(X7Uw 04:57), 같은 깊이 물체에 묶기 `stays at the far snag's depth`(X7Uw f0126), 키 cm·렌즈 화각·카메라 높이 숫자(wFbg f_0032·f_0203·f_0265), 크기를 아는 물체를 인물 옆에(UQDM 0:54·8:38), 와이드부터(ktGk 06:39), 프리비즈 카메라 너무 가깝지 않게(reFz 23:05) | 사람 스케일 직접 해법은 없음 → 생성 전 `person-layer-maker/scripts/scale_bars.py` 178cm 막대 승인, 그 그림을 배치 가이드로 넣고, 결과 `check_scale.py` SCALE_OK(점검 69) |
| (b) 얼굴이 아님·몸 통통 | 실존 인물은 사진+의상+제품으로 4장 → 가장 닮은 것 선택(oqtX 02:23), 180° 회전 영상 엘리먼트(X7Uw 02:41), 몸은 숫자로(wFbg 01:02, cBxK 05:28), 얼굴은 초상 칸에서만·몸은 목 아래 칸에서(kFKp f_0265), `Do not reshape, slim, widen`(1Bzz f0539) | 닮음 수치 기준은 영상에 없음 → `face_score.py` 0.6, 확정본과 나란히(점검 49·66). 180° 영상·직접 촬영은 2026-11-22 "시키지 않은 촬영 제안" 반려 이력 → 사용자가 먼저 원할 때만 |
| (c) 장소가 매 컷 새로 지어짐 | 3/4 빈 장소(cBxK 06:53), LOCATION LOCK(cBxK f_0248), 역방향 뷰·룸 투어 영상(wFbg 12:34·15:34), 뒤 랜드마크(kFKp 10:00), 리버스는 앵커 기준(kFKp 12:00), 한 생성에 여러 샷(tA3a 4:58) | 컷마다 가장 가까운 각도판을 첫 장소 이미지로, `bg_keep_check.py` BG_KEEP_OK(점검 67·72) |
| (d) 합성 티·빛 틀림 | 붙이지 않고 영상 모델이 한 번에 그림(FRuk 07:46, wFbg 06:44), 시트 빛 상속 금지(wFbg f_0454), 장면 광원만(wFbg f_0208), 빛을 숫자로·같은 깊이 물체와 같은 빛·접지 그림자·`No hard cut-out edges`(X7Uw f0126·f0228), relight(wFbg 12:20), HEX 색 맞춤(fHxN 0:34), 광원을 화면 안에(UQDM 1:24) | 정지 스틸이 필요하면 배경판 편집 방식(점검 67), 960px 확대로 테두리·밝기 확인 |
| (e) 회색 더미 자세 베낌 | 프리비즈는 카메라·리듬·해 방향만(reFz f618), 더미 자세하면 베낌·섬세한 연기 실패(reFz 26:24), 블로킹은 시작 위치만 `not as a keyframe`(wFbg f_0475), 동작은 실제 사람 영상 MOVEMENT ONLY(ktGk f0304)·춤 영상(oqtX 21:41)·스텝 단위 글(ktGk 17:36) | 자세는 `hiphop-mv-dance-camera.md` 어휘 + 점검 65(비대칭 홀드)로 다시 씀. 레퍼런스 MV 춤 클립을 MOVEMENT ONLY로 쓰는 것은 [추정] — 사용자 확인 후 |
| (f) 크레딧·시간 낭비 | 흑백 스토리보드 선검증(1Bzz 02:12), 480p 3/초 초안(6TZn 0:11), 같은 테이크 확정(wFbg 07:02), 참조를 고침(1Bzz 19:44), 부분 수정·relight·Extend(fHxN, wFbg 12:20·16:36), 위치를 먼저 보여 줌(X7Uw 05:11), 테스트 4개를 첨부해 원인 설명 후 재작성(X7Uw f0269) | 생성 전 원인·지시·합격선을 정하고 한 번만(점검 50), 견적 보고(SKILL 0-1) |
| 계획·프리비즈 안 따름 | 스토리보드 잠금 `Keep the camera angles and shot sizes from our locked storyboard`(1Bzz f0320) | 계획에 "이 단계 = 이 문서 몇 절" 기록(점검 73), 프리비즈와 50% 겹침 대조(점검 68) |

## 7. 반려 점검 목록 (생성 버튼 누르기 전, 예/아니오)

1. 이 문서를 끝까지 읽고 계획에 따를 절 번호를 적었는가(점검 73).
2. `확정기록.md`를 읽었고 확정본 위에서 하는가(점검 63).
3. Higgsfield 사용 허락·견적(초안/확정 크레딧)을 받았는가(SKILL 0절).
4. 본인 시트 = 확정본 Element인가. 새로 만들면 4장 중 고르고 확정본과 나란히 보였는가(2절 ①).
5. 시트에 얼굴이 한 칸뿐이고 몸 칸은 목 아래·같은 축척인가(1절 3).
6. 전신 프롬프트에 178cm·체형 숫자가 있고 볼살 형용사가 없는가(2절 ①).
7. 모든 참조 줄에 역할만 적고 `not inherited`를 붙였는가(1절 4).
8. 장소판이 사람 없는 3/4, 이야기 동선이 보이고 승인됐는가(2절 ②, 점검 71).
9. 컷마다 가장 가까운 각도판을 첫 장소 이미지로 넣었는가(점검 72).
10. LOCATION LOCK + 뒤 랜드마크 문장이 있는가(2절 ②).
11. 맨 앞에 와이드가 있는가(1절 11).
12. 프리비즈는 카메라·위치·크기만, 더미 자세 금지 문장이 있는가(2절 ③).
13. 전신이면 스케일 막대 승인 + 배치 가이드를 넣었는가(6절 a).
14. 조명이 장면 광원·방향·색온도로 적혀 있고 정면 보조광이 없는가(1절 5, 6절 d).
15. 블록 순서(목표 → 맥락 → 참조 → 장소 잠금 → 카메라 → 초 단위 동작 → 조명 → 잠금 → 소리)를 지켰는가(2절 ③).
16. 480p 초안부터인가, 확정은 `Generate in 1080p`로 같은 테이크인가(1절 17).
17. 고칠 때 원인이 참조인지 먼저 봤는가(1절 19).
18. 소스 이미지에 이마 날림·가는 줄무늬·빈 공간이 없는가(1절 6).

## 부록 A. 이전판(2026-11-22)에서 유지하는 것

- **비디오 엘리먼트 웹 경로**(2026-11-22~23 실측): higgsfield.ai/ko → Cinema Studio 4.0 → 왼쪽 '내 요소' → '새로 추가' → 시트 업로드 → 카테고리 캐릭터·이름(요소 ID 자동 `char_<이름>`) → 만들기. 요소 상세 → '영상 Element 생성하기' → 소스 프레임·음성·프롬프트 → **생성하기 160크레딧**(wFbg f_0140과 같은 값). 약 6분, 결과 창에서 '요소 만들기'를 눌러야 저장, 원래 요소에 붙지 않고 새 요소로 생김 → MCP `manage_reference_elements list`에서 video_medias가 있는 UUID 기록. MCP `manage_reference_elements` create는 이미지만 받는다. `/elements` 주소는 404. 크롬 file_upload는 사용자 명시 승인 뒤. 음성 업로드는 `button[aria-label="오디오 업로드"]`가 숨은 file input을 만든다.
- **하지 말 것**(2026-11-22 반려): 사진만으로 Soul 학습(얼굴만 꽉 찬 사진 → 어좁이·AI 티), 머리 고정 후 몸만 덧그리기(핀머리), 시키지 않은 실제 촬영 제안.
- **대사·노래**: 대사는 따옴표로 `Iman says, "…"`, 끼어드는 시점은 초 단위. 노래 장면은 허밍 음성메모를 오디오 참조로(같은 음정). 씬 사이 목소리는 앞 씬 대사 구간을 잘라 오디오 참조로 — tA3a 7:16. 시트 표정(웃음)은 연기로 이어진다 — 1Bzz 08:38. 억양은 소리 특징으로(`soft uvular "r"`) — cBxK f_0292.
- **컷 프롬프트 기타**(이전 학습, 출처 vUYq38wC_xI·NuvA32_dmtg·OiULPvTJ-0E·GNxmt_4IifA·CHHH8tNioSc — 이번 26편 범위 밖): 컷이 넘치면 `Exactly five shots and four cuts. No extra inserts.`, 날아가는 소품은 떨어지는 곳까지, 화면을 좁게 잡을수록 덜 깨짐, 작은 글씨 소품은 미리 흐리게, 6인 대화를 블로킹 없이 돌려 약 5,000크레딧 실패 → 블로킹 넣고 한 번에 성공.
- **Blender 플레이블라스트**: 1920×1080·24fps·MPEG-4, Seedance 길이를 블로킹 길이와 같게 — reFz f592·f618.
- **편집**: 같은 박자끼리 컷, 다음 장소 환경음을 먼저(kFKp 13:10), 휩팬·인물 등으로 컷 숨기기(wFbg 11:44, kFKp 12:31), 팩샷은 작은 무빙 뒤 정지(1Bzz 21:00).

## 부록 B. 이전판과 달라진 점

1. 이전판 0절은 wFbg가 `gpt_image_2_6`·`seedream_5_5`를 썼다고 적었다 → 화면은 **GPT Image 2.5 Sunburst**(01:40 f_0051)와 **Seedream 5.0 Pro**(02:24 f_0073)였다. 우리 규칙상 최신판을 쓰는 것은 그대로지만 영상 근거는 2.5/5.0 Pro다.
2. 이전판 0절은 GPT Image 시트를 본인 시트 기본 경로로 적었다 → 실제 인물 근거는 oqtX(사진+의상+4장 중 고르기)와 X7Uw(180° 영상)이고, 우리 실측은 Nano Banana Pro가 더 닮았다(점검 62). 순서를 Nano Banana Pro 먼저로 바꿨다.
3. 이전판 3절 "큰 무빙에서는 장소 이미지가 방해 → 글로" 는 **한 번만 쓰는 장소에만** 해당한다(oqtX 17:22 원문 단서). 여러 컷에 반복되는 우리 장소는 항상 각도판을 넣는다.
4. 이전판에 없던 것: 인물을 장소 스틸에 넣지 않고 Seedance가 시트+빈 장소로 장면을 그리는 것이 기본 흐름(1절 8), 크기는 말 대신 배치 스틸(1절 10), 프리비즈는 카메라·위치만(1절 12~14), 1080p 실측 단가 16/초(12/초 표시도 있음).
5. 이전판의 "Seedance 2.5 480p 약 3/초", "입력 2초·출력 4초", "8장 약 1크레딧", 작품 총액들은 이번 원본과 일치해 유지했다.

## 갱신 2026-11-30 (mu_8D93Dkik, S5fMIf3RQ2U, GrFez9F0TF4, 4Km5UtY701Y, E2MMW7BHYxQ, NTLetJ32XPE, __cMZ9LKjAg, zIhZ3r0VJ6Q)

> 출처 성격: mu_8D = HexCode Animation 단편 「Below the Surface」 한 장면 제작 과정(방법 있음, 화면 판독 없이 자동자막만). S5fM = **신모델 MAGI-2 출시 소개**(결과물 위주, 프롬프트 원문 없음). 쇼츠 5편(4Km5·E2MM·NTLe·__cM·zIhZ)은 S5fM 발췌라 새 내용 없음. GrFe = 바이럴 교육 쇼츠 수익화(대부분 홍보·일반론, 방법은 3줄만).

### [신모델] MAGI-2 (S5fM, Higgsfield 독점)
- 400B 파라미터, **1080p + 소리, 한 번에 최대 30초, $0.08/초**(5초 $0.40, 30초 $2.40). 입력 = 글·이미지·영상. 웹·Higgsfield API, 오픈 웨이트 "곧" — S5fM 0:40~1:20. 크레딧 환산은 영상에 없음(쓰기 전 `estimate_video_cost`로 확인).
- 비교: Seedance 2.5 1080p 대개 16크레딧/초(3절 표)보다 싸 보이나 달러↔크레딧 환산 미확인 **(불확실)**.
- 근거는 결과물뿐이고 화면 설정·프롬프트는 없다 → 우리 작업에 쓰기 전 5초 480p/저가 시험 1회로 얼굴 유지부터 확인.

### 1. 캐릭터 일관성
1. **사진 대신 턴어라운드 영상을 캐릭터 참조로**: 회색 스튜디오에서 도는 영상을 넣으면 매 샷 같은 기계·같은 얼굴(클로즈업 6초도 유지). 부품(피스톤 스파이크 주먹)도 따로 참조 영상 — S5fM(mech·rifle 구간), NTLe. 6명 12초·각자 참조 → 서로 섞이지 않음, 3장(주인공·헬멧 무리·방) 30초 싸움에서 쓰러진 사람이 같은 자리 유지 — S5fM.
2. **Seedance 2.5로 '비디오 캐릭터 시트' 만들기**(mu_8D 06:00~): 시트 이미지 2장(바이저 on/off) → 프롬프트 "가슴 위 클로즈업으로 시작 → 전신 360° 회전 → 자기소개 한 줄 → 헬멧 툭 쳐 바이저 끄기 → 헬멧 벗기". 이 클립을 이후 모든 씬의 video input으로 넣어 얼굴·움직임·목소리를 고정. 2절 ①-6 비디오 엘리먼트(160크레딧)와 같은 목적의 다른 경로.
3. **참조에 없는 부분은 모델이 지어낸다**: 헬멧 쓴 그림만 주니 벗긴 머리가 이상 → 머리 참조 추가 → 그래도 실패 → **스크린샷 위에 손으로 머리를 그린 스틸을 그 비디오 끝에 붙여** 하나의 참조로 — mu_8D 07:30~08:40. 어떤 모습이 화면에 나올지(모자 벗기·재킷 벗기)를 미리 참조에 다 넣는다.
4. **같은 배치 안에서 부분을 골라 합친다**: 4장 중 얼굴은 A, 옷은 B → Seedream 5.0 "face from image 1, body and outfit from image 2, same style across all three views" → 사람이 덧그림. 더 뽑지 않는다 — mu_8D 03:30·17:00.
5. **소품·탈것도 영상 참조 3단계**(mu_8D 10:00~13:30): ① 디자인 시트 ② 실내·발 공간 등 부족한 정보를 정지 뷰 5개짜리 영상 1개로 한꺼번에 만들어 스크린샷(시간 절약) ③ 360° 소품 영상(덮개 열기·웅크렸다 서기, 프롬프트에 "추가 이미지에서는 실내만 쓰고 사람·홀로그램은 빼라") ④ 동작 영상(드릴, 카메라 고정 12초). 테스트 영상에서 콕핏 정보가 없어 **다리가 사라짐** → 발 공간 참조로 해결.
6. **자산은 영상으로 같이 시험**(25초 시험): 스틸에서 못 보는 문제(앉는 자리·크기)가 영상에서 보인다 — mu_8D 10:20.
7. 화면 속 작은 것(통화 화면 연락처 사진, 가족사진 위치, 통화 상대 뒤 병원)은 **따로 이미지로 만들어 위치를 보여 준다** — mu_8D 19:00·27:00.

### 2. 립싱크·목소리 (mu_8D 22:00~ — 이번 핵심)
1. **25초 8샷 대화를 한 번에 → 대사가 바뀌고(Germany→Austria) 연기 부족** → 장면을 두 부분으로 나눠 각각 배치 4개 — mu_8D 18:30.
2. **듣는 사람 반응을 프롬프트에 적는다**: 말이 끝나도 반응이 멈추지 않게, 상대가 말하는 동안 `small head movements, blinks, changes in her expression while she listens` — mu_8D 20:00·27:40. 적지 않으면 사진처럼 굳는다.
3. **목소리 확정 순서**: 480p 초안으로 샷·페이싱 편집 확정 → Higgsfield `Audio → Text to speech → ElevenLabs`로 대사 녹음 → 그 녹음을 Seedance 오디오 입력으로 재생성. (1절 24 "연기 먼저, 목소리 나중"과 충돌 아님: 연기·페이싱 초안이 먼저, 최종 연기는 확정 목소리를 따라 다시 뽑는다.)
   - 목소리 만들기: 이전 Seedance 생성에서 마음에 든 그 인물의 대사 구간으로 **커스텀 보이스**(주인공·로봇), 또는 라이브러리 목소리(Holly).
   - 대사 안에 **대괄호 연기 노트** — 감정·속도·숨·쉼을 단어 사이에(예: 시작에 작은 숨, 서두르다 끊김).
   - **길이를 고정하지 않는다**: 샷 길이에 맞추면 급하게 들린다. 숨·쉼 여유를 두고 먼저 듣는다.
   - 같은 대사 배치 4(필요하면 +2) → 비교 → 좋아요 표시 → 두 인물 대사를 이어 들어 "자매처럼" 들리는지.
4. **Recreate 버튼으로 기존 프롬프트·입력을 그대로 불러와** 오디오만 추가하고, 프롬프트의 연기 노트를 목소리에 맞게 고친다. 오디오마다 "몇 번째 샷·누구"를 목록으로 Claude에 주고, 태그가 맞는지 확인 — mu_8D 30:00.
5. 끼어드는 말("Wait, Jenny" 를 상대가 말하는 중에)도 오디오 파일 + 프롬프트에 시점으로 — mu_8D 33:00.
6. Seedance는 녹음을 그대로 두지 않고 쉼을 더하거나 조금 빠르게 바꾼다(장면에 맞추려는 듯). 이번엔 결과가 더 자연스러웠다 — mu_8D 37:00. 정확한 립싱크가 필요한 노래 컷은 우리 `lipsync_check`로 따로 확인.
7. MAGI-2 마이크로드라마: 사진 1장 → 세로 30초, 립싱크·억양 맞고 대사 순간 음악이 뚝 끊기는 연출까지 — S5fM 끝, 4Km5.

### 3. 컷·카메라 프롬프트 구조
1. **좋은 부분을 짧은 클립으로 잘라 다음 생성의 시작 video reference로**: 4초 클립(상대 대사) + 캐릭터 비디오를 넣고 "클립으로 시작 → 주인공 클로즈업으로 컷 → 반응 한 박자 → 변명" — mu_8D 34:00. 컷 위치만 바꾸고 싶을 때 전체를 다시 뽑지 않는다.
2. **MAGI-2는 Blender 박스 프리비즈의 앵글·무빙·컷을 그대로 따른다**(박스 머리가 돌면 실제 사람도 돎, 위에서 본 색 블록 3개 → 같은 자리 차 3대). 카메라 경로만 있는 빈 방 프리비즈로 30초 노컷, 거울 반사도 맞음 — S5fM, E2MM. **Seedance 규칙(1절 12: 컷은 베끼지 말라, 더미 자세하면 베낌)과 다름** → 모델별로 따로 판단 **(결과물만 봄, 불확실)**.
3. **원테이크 경로는 그림 순서로**: 4장(나방·아파트·방·노트) → 30초 한 샷으로 나방을 따라 벽→환기구→팬→방→노트 착지 — S5fM.
4. 폰 촬영 느낌(UGC): 첫 1초를 어수선하게(폰을 집어 들며 흔들림, 탁자보를 비추다 돌림), 폰 줌은 끊기는 단계 줌 — S5fM. 사람·제품 2장으로 셀카 광고, 글자만으로 15초 커플 영상($1.20).
5. 버튼 누르기 같은 작은 행동은 틀리기 쉽다(accept 대신 decline) → 같은 배치 다른 테이크에서 그 샷을 고른다 — mu_8D 20:40.

### 4. 비용 절약
1. **글자 한 자가 틀리면 다시 뽑지 않는다**: 영상을 Claude에 주고 "city의 s를 t로, 나머지는 그대로" → 프레임마다 덮어 그리는 스크립트로 수정, 떨어지는 글자도 따라감, 크레딧 0 — S5fM(모션 디자인 구간).
2. 480p 초안 배치 4 → 샷별 베스트로 편집 → 목소리 입혀 480p 다시 → 만족하면 1080p — mu_8D 끝 정리(1절 17·18과 같음, 목소리 단계가 추가됨).
3. 교육 쇼츠 3편(애니·3D·8비트) 합계 1,200크레딧 + Claude 구독 — GrFe.

### 5. 기타
- 바이럴 교육 쇼츠(GrFe): 스타일 규칙 "2D 캐릭터는 평면·항상 카메라 정면, 나머지는 진짜 3D, **빛·그림자·블러가 캐릭터에도 닿게**, 카메라는 멈추지 않음", 약 10초마다 리훅, 61초 이상(30초짜리는 안 됐다는 관찰, 인과 미확인). 8비트는 이미지 생성 없이 코드로 픽셀. Higgsfield MCP + Claude 스킬로 음성·자막까지 한 요청.
- S5fM: 자체 프로젝트는 log로 생성해 직접 그레이딩(별도 영상 예고, 방법 미공개 **(불확실)**).
- 이미 있는 내용(중복이라 뺌): 480p 초안·Recreate·같은 테이크 업스케일, 배치에서 샷별 베스트, 회색 배경 시트, 잔 디테일 장소 피하기.
