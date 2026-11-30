# 참고 뮤비 실측(생성 0): 컷 위치·컷 길이(박 단위)·컷-박자 일치·컷별 카메라 무빙 종류·동작 히트-박자 일치. 끝 줄 MV_MEASURE_OK
# 2026-11-24 Rewind — "카메라 무빙이 저게 뭐냐, 춤이 너무 약해" → 템포 맞는 힙합 뮤비를 숫자로 뜯어 지시문 기준을 만든다.
# 사용: python mv_measure.py 영상.mp4 출력.csv   (librosa·cv2 있는 파이썬. ffmpeg 는 PATH)
import sys, subprocess, csv, numpy as np, cv2, librosa

vid, out = sys.argv[1], sys.argv[2]
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-ac", "1", "-ar", "22050", "-f", "f32le", "-"], capture_output=True).stdout
y = np.frombuffer(pcm, np.float32)
tempo, bf = librosa.beat.beat_track(y=y, sr=22050)
beats = librosa.frames_to_time(bf, sr=22050); bp = 60 / float(np.atleast_1d(tempo)[0])

cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS)
prev = None; hist_prev = None; diff, hc, flow, res = [], [], [], []
H, W = 180, 320; yy, xx = np.mgrid[0:H, 0:W]; rx, ry = xx - W / 2, yy - H / 2; rn = np.hypot(rx, ry) + 1e-6
while True:
    ok, f = cap.read()
    if not ok: break
    s = cv2.resize(f, (W, H)); g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)
    h = cv2.calcHist([g], [0], None, [64], [0, 256]); cv2.normalize(h, h)   # 회색 히스토그램(흑백 뮤비도 잡힘)
    if prev is None:
        diff.append(0); hc.append(1); flow.append((0, 0, 0)); res.append(0)
    else:
        diff.append(np.abs(g.astype(float) - prev).mean()); hc.append(cv2.compareHist(h, hist_prev, cv2.HISTCMP_CORREL))
        fl = cv2.calcOpticalFlowFarneback(prev.astype(np.uint8), g, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        dx, dy = np.median(fl[..., 0]), np.median(fl[..., 1])
        zoom = np.median((fl[..., 0] * rx + fl[..., 1] * ry) / rn)       # +: 밀고 들어감(확대), -: 빠짐
        flow.append((dx, dy, zoom)); res.append(float(np.mean(np.hypot(fl[..., 0] - dx, fl[..., 1] - dy))))  # 카메라 뺀 몸 움직임
    prev, hist_prev = g.astype(float), h
diff, hc, flow, res = np.array(diff), np.array(hc), np.array(flow), np.array(res); n = len(diff)
cut = [i for i in range(1, n) if (hc[i] < 0.7 and diff[i] > 3 * np.median(diff[max(1, i - 12):i + 12])) or diff[i] > diff.mean() + 5 * diff.std()]
cut = [c for k, c in enumerate(cut) if k == 0 or c - cut[k - 1] > 3]   # 디졸브 중복 제거
bounds = [0] + cut + [n]
acc = np.abs(np.diff(diff, prepend=diff[0]))
rows = []
for a, b in zip(bounds[:-1], bounds[1:]):
    if b - a < 3: continue
    seg = flow[a + 1:b]; ta, tb = a / fps, b / fps
    dx, dy, zm = (np.abs(seg.mean(0)) * fps if len(seg) else (0, 0, 0))     # 픽셀/초(320폭 기준)
    zsign = np.sign(seg[:, 2].mean()) if len(seg) else 0
    shake = (np.std(seg[:, 0]) + np.std(seg[:, 1])) * fps if len(seg) > 2 else 0
    kind = []
    if zm > 4: kind.append("push-in" if zsign > 0 else "pull-out")
    if dx > 12: kind.append("pan/truck")
    if dy > 8: kind.append("tilt/crane")
    if shake > 40: kind.append("handheld")
    if not kind: kind.append("locked")
    off = beats[np.abs(beats - ta).argmin()] - ta if a else 0
    m = diff[a + 1:b]
    rows.append(dict(start=round(ta, 2), end=round(tb, 2), beats=round((tb - ta) / bp, 2), cut_off=round(-off, 3),
                     camera="+".join(kind), pan=round(dx, 1), tilt=round(dy, 1), zoom=round(zm, 1), shake=round(shake, 1),
                     motion=round(float(m.mean()) if len(m) else 0, 2)))
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
L = np.array([r["beats"] for r in rows]); offs = np.array([r["cut_off"] for r in rows[1:]])
peaks = [i / fps for i in range(2, n - 2) if acc[i] == acc[i - 2:i + 3].max() and acc[i] > acc.mean() + acc.std() and i not in cut and i - 1 not in cut]
hoff = np.array([p - beats[np.abs(beats - p).argmin()] for p in peaks])
cams = {}
for r in rows: cams[r["camera"]] = cams.get(r["camera"], 0) + 1
print(f"tempo={60 / bp:.1f} shots={len(rows)} shot_len_beats median={np.median(L):.1f} p25={np.percentile(L, 25):.1f} p75={np.percentile(L, 75):.1f}")
print(f"cuts_on_beat(<0.08s)={np.mean(np.abs(offs) < 0.08):.0%} (random~{0.16 / bp:.0%})  hits_on_beat(<0.1s)={np.mean(np.abs(hoff) < 0.1):.0%} (random~{0.2 / bp:.0%})")
def phase(o):                       # 박자 위상 오차(영상·음성 지연) 보정 뒤 일치율
    best = min(np.arange(-bp / 2, bp / 2, 0.01), key=lambda d: np.mean(np.abs(((o - d) + bp / 2) % bp - bp / 2)))
    return best, np.mean(np.abs(((o - best) + bp / 2) % bp - bp / 2) < 0.08)
pc, pa = phase(offs); ph, ha = phase(hoff)
print(f"after phase fix: cuts {pa:.0%} (shift {pc:+.2f}s)  hits {ha:.0%} (shift {ph:+.2f}s)  half-beat cuts={np.mean(np.abs(((offs - pc) % (bp / 2)) - bp / 4) > bp / 4 - 0.08):.0%}")
# 춤-박자 고정도: 4박 이상 컷에서 몸 움직임의 박자 주파수 성분. ratio=박자 주파수 세기/주변 주파수(2↑ 박자 리듬 뚜렷)
# R=컷들끼리 박자 대비 위상이 같은 정도(0.5↑ 매번 같은 박 위치에 히트 = 음악에 맞춰 춤). 2026-11-24 히트 정점법이 실제 뮤비도 무작위로 나와 교체.
fb = 1 / bp; vec = []; ratios = []
for a, b in zip(bounds[:-1], bounds[1:]):
    if (b - a) / fps < 4 * bp: continue
    tt = np.arange(a + 1, b) / fps - beats[0]; m = res[a + 1:b] - res[a + 1:b].mean()
    pw = lambda f: np.abs(np.sum(m * np.exp(-2j * np.pi * f * tt)))
    ratios.append(pw(fb) / (np.median([pw(fb * k) for k in (0.6, 0.7, 0.8, 1.25, 1.4, 1.6)]) + 1e-9))
    c = np.sum(m * np.exp(-2j * np.pi * fb * tt)); vec.append(c / (abs(c) + 1e-9) * min(ratios[-1], 5))
R = abs(np.sum(vec)) / (np.sum(np.abs(vec)) + 1e-9) if vec else float("nan")
print(f"dance_beat_lock: shots>=4beats={len(ratios)} ratio median={np.median(ratios) if ratios else float('nan'):.2f} phase_R={R:.2f}")
print("camera:", dict(sorted(cams.items(), key=lambda x: -x[1])))
print("MV_MEASURE_OK")
