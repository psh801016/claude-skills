# 립싱크 실측(생성 0·크레딧 0): 프레임별 입 벌림(mediapipe 13-14 / 얼굴 높이) vs 보컬 RMS 시차별 상관. 끝 줄 LIPSYNC_MEASURED
# 2026-11-23 Rewind 반려표 58 — Seedance audio_references 립싱크 상관 0.00 실측. 사용: python lipsync_check.py 영상.mp4 보컬.mp3
import sys, subprocess, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp

vid, aud = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS)
mo = []
while True:
    ok, f = cap.read()
    if not ok: break
    r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: mo.append(np.nan); continue
    p = r.face_landmarks[0]
    mo.append(abs(p[14].y - p[13].y) / abs(p[152].y - p[10].y))
mo = np.array(mo); n = len(mo)
pcm = subprocess.run([r"C:/Users/PSH/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe", "-v", "error", "-i", aud, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(pcm, np.int16).astype(float)
hop = 16000 / fps; n = min(n, int(len(a) // hop)); mo = mo[:n]
rms = np.array([np.sqrt(np.mean(a[int(i*hop):int((i+1)*hop)]**2) + 1e-9) for i in range(n)])
ok = ~np.isnan(mo)
z = lambda x: (x - x[ok].mean()) / (x[ok].std() + 1e-9)
m, v = z(mo), z(rms)
best = []
for lag in range(-24, 25):          # +lag: 입이 소리보다 늦음
    if lag >= 0: x, y, k = m[lag:], v[:n-lag], ok[lag:]
    else: x, y, k = m[:n+lag], v[-lag:], ok[:n+lag]
    best.append((np.corrcoef(x[k], y[k])[0, 1], lag))
best.sort(reverse=True)
print(f"frames={n} fps={fps} face_found={ok.mean():.2f}")
print("corr@lag0 =", round([c for c, l in best if l == 0][0], 3))
print("best lags:", [(round(c, 3), l, round(l/fps, 2)) for c, l in best[:3]])
# 소리 있는 구간 vs 없는 구간 입 벌림 평균
loud = v > 0
print("mouth open loud/quiet:", round(np.nanmean(mo[loud & ok]), 4), round(np.nanmean(mo[~loud & ok]), 4))
print("LIPSYNC_MEASURED")
