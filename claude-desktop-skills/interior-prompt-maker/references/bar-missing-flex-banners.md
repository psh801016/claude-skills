# 바미싱 PVC 플렉스 현수막

사용자가 `바미싱`, `상하단 바미싱`, `프레임 안 보이는 현수막`, `프레임 없는 플렉스`를 선언하면 이 문서를 전시부스 분류기와 함께 읽는다.

## 판정과 우선순위

1. 사용자의 바미싱 선언은 해당 그래픽면의 시공 사실이다. CGI에서 프레임처럼 보이는 약한 선보다 우선한다.
2. 바미싱은 독립 그래픽면 마감이다. 해당 면을 옥타늄 인필, 블럭 패널, 목공벽으로 재분류하지 않는다.
3. 상·하단 장력 바는 숨겨진 시공 방식일 뿐 화면에 보이는 물체가 아니다. 프롬프트에 바·레일·프레임을 그리게 하지 않는다.
4. 현수막 면과 구조 빔은 반드시 별도 구역으로 판정한다. 원본 또는 사용자 선언에서 보이는 맥시마 세로 빔만 별도 `maxima` 구역으로 남길 수 있다.

## 그래픽면 표현 계약

바미싱 그래픽면에만 다음 앵커를 쓴다.

`the source-confirmed graphic zone reads as one continuous full-bleed opaque PVC flex banner face tensioned by flat rectangular tension bars sewn into the top and bottom hems, the bars fully hidden inside the hems; the visible graphic face remains smooth, near-planar and uniformly taut across its exact source-defined rectangle, with realism limited to fine low-sheen vinyl-scrim microtexture and soft even grazing-light response, while the exact original artwork and every source-visible division remain preserved`

`bar-missing`은 한국 현장어 `바미싱`을 영어 단어처럼 옮긴 표현이라 생성 모델 입력에 쓰지 않는다. 생성 프롬프트에서는 실제 제작 방식을 뜻하는 `flat rectangular tension bars sewn into the top and bottom hems`만 사용한다. **봉(rod·pole)이라고 쓰지 않는다 — 둥근 봉이 아니라 납작한 직사각형 바다**(2026-11-18 ASURA님 정정).

바미싱 그래픽면에는 다음을 넣지 않는다.

- visible top bar, bottom bar, side rail, base rail, aluminum perimeter frame, exposed Octanorm post, silver edge profile
- block-panel seam, rigid panel thickness, recessed joint, screw, rivet, grommet, eyelet, visible stitch line, deep fold, sharp wrinkle, or any new division not present in the source
- graphic-face border를 만드는 새 포털·캐노피·벽체·기둥

## 맥시마 빔과의 결합

이 사용자의 전시 작업에서 `맥시마 빔`은 항상 내부발광 구조 부재다. 그것을 바미싱 그래픽면의 프레임이나 별도 라이트박스로 재설계하지 않고, **그래픽면과 인접한 별도 발광 골격 구역**으로 표현한다.

맥시마가 있는 이미지에서는 현수막 재질 보정 문단을 단독 출력하거나 단독 입력하라고 안내하지 않는다. 현수막만 다루는 짧은 문장이 발광·빔 형상 지시를 밀어내면 모델이 맥시마를 비발광 청색 구조 또는 일반 패널 테두리로 바꾸기 때문이다. 복사용 Magnific 문장은 항상 `모든 원본 맥시마 빔의 내부발광·형상·코어 폭·위치 고정` 문장과 `현수막 평면 재질` 문장을 하나의 연속 프롬프트에 함께 넣는다.

`each source-visible Maxima beam remains the exact original internally illuminated structural member, consisting only of an opaque deep-cobalt low-sheen aluminum casing and the single narrow flush translucent opal diffuser core already visible in Image 1; preserve the exact source casing-to-core ratio, luminous-pixel footprint, beam silhouette and junctions, with controlled local cyan spill limited to only the immediately adjacent banner edge and floor already affected in Image 1`

빔 라이트를 강화하라는 요청이 있으면, 원본 코어 폭을 유지한 채 코어 휘도와 원본에 이미 존재하는 인접 반사만 강화한다. 코어 폭·발광 픽셀 면적·케이싱 폭·개구부 면적은 바꾸지 않는다.

사용자 실사 시공사진 전수판독 결과, 현수막과 맥시마는 다음처럼 분리한다.

- 맥시마: 실제 두께와 측면 리턴이 있는 발광 구조빔. 불투명 청색 케이싱과 같은 실루엣 안의 연속 오팔 확산 발광면으로 읽고, 반복 LED 점 없이 완만한 실사 밝기 편차만 허용한다.
- 현수막: 맥시마 안쪽 또는 뒤쪽의 별도 불투명 PVC 플렉스 인쇄면. 상·하단 숨은 바미싱 장력으로 팽팽하고 거의 평면인 인쇄면을 유지하며, 저광택 비닐 스크림과 균일한 사광 반응만 미세하게 표현한다. 프린트 면 자체는 발광시키지 않는다.
- 상부 집게형 스포트라이트, 레드카펫, 모니터, 카운터 구성, 은색 시스템 프로파일은 참조사진의 별도 시공요소다. Image 1에 이미 있는 요소만 유지하고 다른 장면으로 가져오지 않는다.

## 혼합부스 조립 게이트

1. 바미싱 현수막 면: 위 바미싱 앵커 하나만.
2. 맥시마 빔 면: 원본에서 보이는 빔에만 맥시마 앵커 하나만.
3. 옥타늄 또는 블럭 표현은 해당 구조 증거 또는 사용자 선언이 있는 별도 구역에만 쓴다.
4. 프롬프트 전 확인: 바미싱 면에 `frame`, `rail`, `base rail`, `post`, `panel seam`, `joint`가 남아 있으면 반려하고 다시 조립한다.
5. 원본 그래픽·텍스트·로고는 최종 후보 위에 원본 아트워크로 복원한다.

## ★★ 상하단 바미싱의 실제 — ASURA님 직접 정정 (2026-11-18)

사고: 에이전트가 바미싱을 "위아래 봉집에 둥근 봉을 끼워 늘어뜨린 족자"로 잘못 배워, 현수막을 헐렁하게 늘어지고 바닥에서 뜬 모습으로 그렸다.
ASURA님: "봉이 아니라고", "직사각형 바가 들어간다고 상하단에, 근데 그게 빳빳하게 땡겨준다고", "바닥에 뜨고 하지 않는다고", "옥타늄 학습하라고".

1. **봉이 아니다.** 현수막 위·아래 단에 **납작한 직사각형 바**를 넣어 박는다(바 + 미싱). 족자봉(둥근 봉에 늘어뜨림)과 다른 물건이다.
2. **그 바가 위·아래에서 현수막을 빳빳하게 당긴다.** 면은 팽팽하고 반듯하다 — 늘어짐·깊은 주름·출렁임이 없다. 위·아래 가장자리는 바 때문에 **자를 댄 듯 곧은 직선**이다.
3. **바닥에서 뜨지 않는다.** 아래 바는 옥타 하단 빔 자리에 앉아 프레임 아래끝까지 내려온다. 밑으로 틈·그늘 띠를 만들지 않는다.
4. **좌우는 옥타 폴 사이를 꽉 채운다.** 헐렁한 옆 틈, 안으로 휜 가장자리를 만들지 않는다(가로 +10mm 발주 여유가 이 당김 때문).
5. 그래도 **판재가 아니라 얇은 천**이다: 두께·측면 리턴 없음, 무광 잉크, 넓고 약한 하이라이트, 아주 옅은 당김 결 정도만. 큰 면이면 가로 이음선 1줄.
   → '목공 켈지(두꺼운 평판·균일 발광)'도 틀리고 '헐렁한 족자'도 틀리다. **얇은 천이 위아래 바에 당겨져 빳빳한 것**이 정답.

### 생성 프롬프트 블록(옥타 프레임 + 상하단 바미싱 현수막)
`each printed graphic is a thin matte PVC flex banner mounted on the octanorm frame: a flat rectangular tension bar is sewn into the hem at the very top and at the very bottom, and these two bars pull the banner drum-tight between the top beam and the bottom beam, so the face is crisp, flat and taut with perfectly straight top and bottom edges; the banner fills the full width between the upright posts and its bottom bar sits right at the bottom of the frame at floor level; it is thin fabric with no board thickness, matte ink, a broad weak highlight, only the faintest tension lines, and one faint horizontal seam across the middle on large faces`

쓰지 않는 말: `rod`, `pole pocket`, `hanging`, `scroll`, `ripples`, `sagging`, `gap under`, `loose edge` / `panel`, `board`, `rigid`, `lightbox`, `evenly lit`.
검수(확대): ① 위·아래 가장자리가 곧은 직선(바) ② 면이 팽팽 ③ 바닥·폴과 틈 없음 ④ 판 두께 없음 ⑤ 무광·넓은 하이라이트. 늘어진 주름·밑 틈·옆 틈이 보이면 반려.
참고 사진 주의: CSK `MIN_0018`(APEX25 포토월)은 세로 주름이 뚜렷한 컷이라 '헐렁한 현수막'으로 과하게 읽었다 — 그 컷의 주름을 표준으로 삼지 않는다.

### ★ 납품 이미지에서는 현수막 티를 약하게 (ASURA님 2026-11-18 "현수막 느낌 너무 강해, 실제론 이미지 그렇게 주면 안 좋아해")
- 고객에게 가는 이미지는 **깨끗하고 반듯한 면**이 기본이다. 주름·이음선·단·가장자리 틈을 눈에 띄게 그리지 않는다.
- 현수막임은 **얇음(두께 없음) · 무광 · 넓고 약한 하이라이트 · 아주 옅은 당김 결** 정도로만 드러낸다. 100% 크기에서 한눈에 주름이 보이면 과하다.
- 프롬프트 수위: `crisp, flat and taut … only the faintest tension lines` 까지만. `ripples / seam / hem band / creases` 를 강조하는 문장은 넣지 않는다.
- 한 줄 기준: **목공 켈지(두꺼운 판)도 아니고, 주름진 현수막도 아니다 — 빳빳하게 당겨진 얇은 인쇄면.**
- **수위 확정(같은 날, 환황해 홍보월)**: 티가 아예 없어도 반려("현수막 느낌 조금 줘봐, 지금은 아예 없네 / 상하단 바미싱된 거 느낌 주라고"). 통과한 수위 = 빳빳한 면 + **위·아래 바 단이 보임**(높이 약 6cm 띠가 살짝 밝게 뜨고 박음선 한 줄, 그 아래 옅은 그늘) + 단에서 40~50cm 안에서 사라지는 옅은 세로 당김 결. 생성 모델에 맡기면 과하거나 없으므로 `venue-photo-variation/scripts/examples/lock_banner_bar_hems.py` 로 절차적으로 넣는다.
- **수위 재조정(같은 날)**: 바 단을 넣은 1차가 "바미싱 자리가 너무 도드라지게 보인다, 약하게"로 반려 → 띠 밝기 +1.6%, 박음선 -6%, 그늘 -2% 수준(스크립트 S=0.45)이 확정 수위. 100% 크기에서 '자세히 보면 단이 있구나' 정도. 표현 방식(빳빳한 면 + 위아래 바 단)은 칭찬받았다.
