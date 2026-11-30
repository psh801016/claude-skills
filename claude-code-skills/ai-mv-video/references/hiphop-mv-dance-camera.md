# 힙합·뉴잭스윙 뮤비 — 춤 동작·카메라·편집 기준 (2026-11-24 학습)

> 언제 읽나: 춤·퍼포먼스 컷의 프롬프트를 쓰기 전, "춤이 약해", "카메라 무빙이 약해" 반려를 받았을 때.
> 배경: 2026-11-23 Rewind 시험 — 10초 한 테이크에 동작 8개·무빙 8개를 넣어 "카메라 무빙이 저게 뭐냐, 춤이 너무 약한 거 같은데". ASURA님 "힙합 뮤직 비디오 참고해, 듀스 같은 거, 음악에 맞게".

## 출처 성격
- **실제 촬영 뮤비 6편**(AI 영상 아님). 템포를 librosa 로 실측해 우리 곡 117.5 BPM 에 맞는 것만 골랐다:
  Michael Jackson "Jam"(117.5, JbHI1yI1Ndk) · Janet Jackson "Miss You Much"(117.5, IVF0zcqr9Dg) · Mark Ronson "Uptown Funk"(117.5, OPf0YbXqDm0) · Bell Biv DeVoe "Poison"(112, hgnhVcyLy1I) · Bobby Brown "My Prerogative"(112, 5cDLZqe735k) · 서태지와 아이들 "난 알아요"(112, OEDHEzs5kyk).
  후보였다가 템포가 안 맞아 뺀 곡: Rhythm Nation·Remember the Time 107.7, Every Little Step 99, Finesse 103. 듀스 '나를 돌아봐'·'우리는'도 117.5였지만 영상을 그대로 쓰지 않는다는 지시에 따라 이번 학습에서는 뺐다.
- **어휘 학습 전용이다.** 영상을 동작·카메라 소스(motion_control·video_references)로 넣지 않고, 프롬프트에 사람 이름도 넣지 않는다.
- 본 범위: 뮤비마다 4초 간격 전체 그리드 1장 + 0.25초(≈반 박) 간격 춤 구간 2~4장, 총 그리드 25장. 판독 원문은 vault `AI-Sessions/raw/2026-11-24_힙합뮤비_학습/판독/*.md`(근거 프레임 시각 포함).
- 숫자 측정은 `scripts/mv_measure.py` 로 했다. 박자마다 컷을 바꾼 합성 영상에서 98%가 나와 컷 위치 측정은 검증됐다. 다만 어둡거나 흑백이거나 흰 배경인 장면에서는 컷을 놓쳐 샷 길이를 길게 잡는다. 춤-박자 지표(히트 정점, beat_lock)는 실제 뮤비에서도 무작위 수준으로 나와 **판정에 쓰지 않는다**.

## 공통 규칙 (번호는 반려 점검에서 인용)
1. **춤 장면의 카메라는 대부분 고정이다**(Jam 249컷 중 184개, Miss You Much 64컷 중 48개, Prerogative 거의 전부). 힘은 무빙이 아니라 다음 네 가지에서 나온다: ① 화면 크기와 거리(가슴 위 클로즈에서 손이 렌즈까지 온다) ② 낮은 각도와 광각 ③ 전경이 화면을 가렸다 걷히는 와이프 ④ 짧은 컷 몰아치기.
2. **카메라가 움직일 때는 크게 움직인다.** 바닥 높이로 돌진, 정면에서 뒤로 물러나며 따라가기, 휙 넘기기(whip), 크래시 줌, 360° 롤, 위·아래 앵글 뒤집기. 잔잔한 드리프트는 어느 영상에도 없다.
3. **큰 동작 하나 = 준비 1박 → 반 박 만에 히트 → 1.5~2박 완전 정지 → 1박 복귀**(Jam 6:04–6:07 실측). 16박(8초)에 큰 히트는 2~3개뿐이고, 동작 사이에 1~1.5박 서 있는 '숨'이 있다. 동작을 빽빽하게 채우면 오히려 약해 보인다.
4. **편집 골격은 "긴 주인공 샷 4~13박 + 1~1.5박 인서트"**(Uptown 4박+1박, Prerogative 13.5박 고정 클로즈, Jam 8.4박 고정 + 1박 컷 6개). 빠른 쪽 극단은 난 알아요(8초에 12컷, 평균 1.2박, whip 으로 연결)다.
5. **컷이 박자에 딱 맞지는 않는다.** 6편 모두 컷 위치가 박자 0.08초 안에 드는 비율이 26~48%로, 무작위(30%)와 크게 다르지 않다. 박자감은 컷 위치가 아니라 동작 히트와 컷 길이 리듬에서 나온다. 우리 편집은 히트 프레임을 박에 두되, 컷 경계를 기계처럼 박에 맞출 필요는 없다.
6. **반 박 교차 편집**(Uptown 1:00.50–1:04.75 리드↔무리)과 1박 몽타주는 생성으로 만들지 않는다. 4~5초 클립 여러 개를 편집에서 잘라 붙인다.
7. **전환 장치**: 흰 플래시·플레어 0.5~1박(Jam·Miss You Much), whip(Uptown·난 알아요·Poison), 전경 행인·기둥 와이프(Poison·Miss You Much), 롤 착지(Uptown), 크래시 줌(난 알아요).
8. **주인공 세우기**: 가운데 + 대칭(양옆 빛기둥·연주자), 관객 높이 low angle 에 손을 전경으로, 역광 실루엣 등장, 깊이 웅크렸다 4박에 걸쳐 일어서기(Prerogative).
9. **조명은 단일 강한 빛이다**: 위쪽 대각선 스포트라이트 + 푸른 연무(Jam), 높은 창 역광 + 긴 그림자(Miss You Much), 보라 색조명 + 바닥 안개 + 젖은 노면(Poison), 과노출 흰 스튜디오(난 알아요).

## 동작 어휘 표 (프롬프트에 그대로 붙인다)
| # | 동작 | 박 | 히트 | 세기 | 영문 | 근거 |
|---|---|---|---|---|---|---|
| D1 | 와이드 플리에 + 팔 뻗기 ⚠️스틸 첫 프레임으로 얼리면 촌스러움(SKILL 점검 65) | 5 (하강1·뻗기½·정지2·복귀1) | 팔이 다 펴질 때 | 강 | sinks over one beat into a wide open-knee squat, torso upright, snaps one arm straight out to the side on the beat and holds dead still for two beats before rising | Jam 6:04–6:07 실측 |
| D2 | 점프 아웃 와이드 스쿼트 | 2.5 | 착지 | 강 | hops both feet out from together into a low wide squat in half a beat, shirt flaring, holding low | Jam 4:37 실측 |
| D3 | 셔츠 펼치기 | 1 | 가장 넓게 | 중 | swings both arms wide so the open shirt fans out like wings, then snaps it closed | Jam 4:36.5 실측 |
| D4 | 플라밍고 무릎 | 2 | 무릎 최고점 | 중 | balances on one leg and lifts the other knee to hip height, one arm bent up, the other flung low | Jam 4:38.5 실측 |
| D5 | 스텝 아웃 + 고개 꺾기 | 2 | 발 닿을 때 | 중 | steps out sharply into a wide stance, palms spread low, head snapping to profile, and holds | Jam 4:39.5 실측 |
| D6 | 깊은 쪼그림 튕기기 | <1 | 바닥 | 강 | drops into a full deep squat, knees out, and springs straight back up within one beat | Jam 4:43 실측 |
| D7 | 프런트 하이킥 | ½ | 최고점 | 강 | runs in and snaps a front kick up past waist height, freezing at the top | Jam 4:43.75 실측 |
| D8 | 렌즈 손짓 | 2~3 | 손이 렌즈 가장 가까이 | 중~강 | swipes an open palm right in front of the lens, shoulders bouncing, eyes locked on camera | Prerogative 2:35 |
| D9 | 고개 옆으로 꺾고 정지 | 1 | 옆얼굴 | 강 | snaps his head sharply to a side profile on the beat and freezes | Prerogative 2:36.75 |
| D10 | 웅크렸다 4박에 일어서기 | 4 | 다 일어선 끝 | 중→강 | crouches all the way down, then rises slowly to full height over four beats, ending with one arm thrown high | Prerogative 3:26–3:28 |
| D11 | 와이드 스탠스 낮추기 | 2 | 최저점 | 강 | drops into a deep wide-legged stance, knees bent, torso upright, arms out to the sides | Prerogative 3:52 |
| D12 | 렌즈 찌르기 | 1 | 손가락 최근접 | 강 | jabs his index finger straight at the lens, leaning in, hand huge in the wide-angle frame | 난 알아요 0:56·2:34.5 |
| D13 | 킥 앤 크라우치 | 2 | 웅크림 착지 | 강 | kicks one knee high with a fist punched up, then lands into a low bent-knee crouch and freezes | 난 알아요 2:30.25–2:31 |
| D14 | 어깨 으쓱 바운스 | 1 반복 | 어깨 최고점 | 중 | knees bent, shrugs both shoulders up with elbows flared out, bouncing on each beat | 난 알아요 2:32.25 |
| D15 | 스트럿 워크 | 1보/박 | 발 딛을 때 | 중 | confident strut toward the camera, chest out, shoulders rocking side to side on every step | Uptown 0:18.75 |
| D16 | 낮게 앉아 바운스 | 1 반복 | 최저점 | 강 | drops into a deep squat with torso leaning forward, bouncing down hard on every beat | Uptown 1:01 |
| D17 | 양팔 활짝 정지 | 1~2 | 다 펴질 때 | 강 | throws both arms wide open at shoulder height, chest lifted, holding the pose for one beat | Uptown 1:05 |
| D18 | 하늘 찌르기 | 1+1 | 팔 끝 | 강 | snaps one arm straight up diagonally pointing at the sky, other hand on hip | Uptown 0:32·Jam 6:40 |
| D19 | 웅크림 → 손 머리로 | 1 | 손이 머리에 | 강 | crouches low with hands on knees, then pops up and slaps both hands to the sides of the head | Miss You Much 2:20.5–2:20.75 |
| D20 | 손가락 얼굴 프레임 | ½ | 멈출 때 | 중 | brings both hands up with fingers spread wide right in front of the face, head snapping to the side | Miss You Much 2:18.25 |
| D21 | 낮은 자세 전진 | 반 박마다 | 디딜 때 | 중 | stalks toward the camera in a low bent-knee crouch, torso forward, arms pumping alternately on every step | Miss You Much 3:45.5–3:48.5 |
| D22 | 양손 골반 파워 스탠스 | 1~4 | 자세 잡힐 때 | 약(정지) | plants feet shoulder-width, both hands on hips, chest up, staring into the lens, completely still | Miss You Much 3:49.5·Jam 6:07.75 |
| D23 | 무릎 들고 주먹 하늘 | 1+1 | 최고점 | 강 | lifts one knee high, leans back, then thrusts his fist straight up to the sky and holds it | Poison 2:53.75–2:54 |
| D24 | 두 발 점프 전진 | 1/박 | 착지 | 강 | small two-footed hops forward on every beat, landing on bent knees, arms flung up | Poison 2:56.25 |
| D25 | 스무스 투스텝 | 2 | 무릎 굽힐 때 | 약 | smooth two-step, shifting weight side to side with soft knee bends, hands loose near the hips | Poison 0:23.75 |

## 카메라 어휘 표
| # | 무빙 | 쓰는 곳 | 영문 | 근거 |
|---|---|---|---|---|
| C1 | 고정 full 스포트라이트 | 큰 히트 홀드 8박 | locked-off full shot, slightly low angle, single hard spotlight cutting diagonally through blue haze | Jam 4:36·6:04 |
| C2 | 정면 후진 로우 광각 | 걸어오기·거리 | camera held low at waist height with a wide lens dollies backward at his walking pace | Uptown 0:18.75 |
| C3 | 느린 후진(따라잡힘) | 얼굴로 들어오기 | the low camera backs away slower than he moves, so he grows from medium to chest-up close | Uptown 0:17 |
| C4 | 바닥 높이 돌진 → 급정지 | 오프닝·전환 | camera skims fast just above the floor, rushing toward him, then stops abruptly at full shot | Jam 0:35–0:55 |
| C5 | whip pan | 컷 연결 | the camera whip-pans sharply into a motion-blur streak | 난 알아요 2:33·Poison 3:27.5 |
| C6 | 크래시 줌 | 마지막 박 | fast crash zoom into his face on the final beat | 난 알아요 2:48 |
| C7 | 360° 롤 착지 | 후렴 진입 | full 360-degree barrel roll with motion blur, landing perfectly upright in a low wide shot | Uptown 2:36 |
| C8 | 핸드헬드 후진 클로즈 | 랩·노래 | handheld wide-lens close shot walking backward in front of him | Poison 1:02–1:07 |
| C9 | 전경 와이프 + 고정 와이드 | 장면 넘김 | a dark out-of-focus pillar slides past the lens in the foreground | Miss You Much 2:19·Poison 0:20 |
| C10 | 웜즈아이 → 크레인업 | 파워 포즈 | extreme low angle from the ground looking up against the sky, camera slowly cranes up | Poison 3:30·Uptown 1:28 |
| C11 | 핸드헬드 더치 기울기 | 바운스 | handheld at knee height, slowly tilting into a strong dutch angle | Uptown 1:06.5 |
| C12 | 흰 플래시 반 박 | 클라이맥스 앞 | a bright white flare washes the frame for half a beat, then reveals the shot | Miss You Much 3:49.25·Jam 0:52 |

## 레시피 (우리 4~5초 클립 = 8~10박)
| 클립 종류 | 동작 | 카메라 | 편집에서 |
|---|---|---|---|
| A. 히트 홀드 | D1/D10/D11/D22 중 **1개** | C1 고정 또는 C10 | 8박 그대로 둔다 |
| B. 몽타주 재료 | D2·D6·D7·D12·D13·D19 중 **1개** | 컷마다 앵글을 바꾼다(low/high/문틀 너머) | 히트 앞뒤 1박만 잘라 4~6개 잇는다(Jam 4:40–4:44) |
| C. 걸어오기 | D15/D21/D24 | C2/C3/C8 | 4박, 사이에 1박 인서트 |
| D. 전환 | D6/D17 | C4/C5/C7/C12 | 컷 경계에 둔다 |
| 후렴 16박 | A(8박) → B 컷 4~6개(1박씩) → A로 복귀 | — | 히트 프레임을 박에 맞춘다 |

## 프롬프트 쓰는 법 (Seedance 2.0)
- **클립 하나에 큰 동작 1개(최대 2개) + 카메라 무빙 1개.** 동작 8개, 무빙 8개를 한 클립에 넣지 않는다.
- 동작은 '준비 → 히트 → 정지 몇 박 → 복귀' 순서로 쓴다("holds dead still for two beats").
- 카메라 무빙은 시작과 끝 상태를 함께 쓴다("from full shot to chest-up close", "stops abruptly at full shot").
- 무빙이 꼭 필요하면 **start_image 와 end_image 를 서로 다른 화면 크기·각도로 준다**(Seedance 2.0 은 end_image 를 받는다). 처음과 끝이 다르면 모델이 그 사이를 움직일 수밖에 없다.
- 박자 정렬은 생성에 기대지 않는다. 편집에서 히트 프레임을 박에 놓는다(규칙 5·6).

### 예시 (우리 곡 후렴, 빨간 벽 앞 솔로)
`Full shot, locked-off camera at slightly low angle, a single hard spotlight cutting diagonally through blue haze onto a red brick wall. The young man in thin metal sunglasses stands still for a beat, sinks into a wide open-knee squat with torso upright, snaps one arm straight out to the side and holds dead still for two beats, then slowly rises.`
`Camera skims fast just above the wet asphalt, rushing toward him, then stops abruptly at a low full shot as he drops into a full deep squat with knees out and springs straight back up.` (start_image = 먼 와이드, end_image = 로우 풀샷)

## 반려 점검 (어기면 실패)
- [ ] 클립 하나에 큰 동작이 2개를 넘지 않는가(규칙 3)
- [ ] 클립마다 카메라 무빙이 하나로 정해져 있고, 그 무빙이 잔잔한 드리프트가 아니라 C1~C12 중 하나인가(규칙 2)
- [ ] 큰 히트 뒤에 1.5~2박 정지가 있는가
- [ ] 반 박·1박 몽타주를 생성 한 번으로 만들려 하지 않았는가(규칙 6)
- [ ] 강한 무빙 컷은 start_image 와 end_image 의 화면 크기·각도가 다른가
- [ ] 참고 뮤비 영상을 motion 소스로 넣거나 프롬프트에 실존 인물 이름을 넣지 않았는가
