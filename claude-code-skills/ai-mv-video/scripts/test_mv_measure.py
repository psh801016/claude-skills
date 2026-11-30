# 회귀: mv_measure.py 가 박자 위 컷을 박자 위로 잰다(2026-11-24 — 실제 뮤비 컷이 무작위 수준으로 나와 측정기부터 검증).
# 117.5BPM 클릭 + 2박마다 컷 합성 영상 → cuts_on_beat 90% 이상이어야 통과. 임시 폴더만 쓴다. 끝 줄 TEST_MV_MEASURE_OK
import os, re, subprocess, sys, tempfile, wave, numpy as np, cv2

d = tempfile.mkdtemp(); bp = 60 / 117.5; sr = 22050; dur = 30
a = np.zeros(sr * dur, np.float32); beats = np.arange(0.5, dur - 0.5, bp)
for b in beats:
    i = int(b * sr); a[i:i + 800] += np.sin(np.arange(800) * 2 * np.pi * 1000 / sr) * np.exp(-np.arange(800) / 150)
with wave.open(f"{d}/a.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 20000).astype(np.int16).tobytes())
fps = 30; vw = cv2.VideoWriter(f"{d}/v.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (640, 360)); rng = np.random.default_rng(1); col = rng.integers(0, 255, 3)
for k in range(dur * fps):
    if np.any(np.abs(beats[::2] - k / fps) < 0.5 / fps): col = rng.integers(0, 255, 3)
    vw.write(np.full((360, 640, 3), col, np.uint8))
vw.release()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/v.mp4", "-i", f"{d}/a.wav", "-c:v", "libx264", "-c:a", "aac", "-shortest", f"{d}/av.mp4"], check=True)
out = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "mv_measure.py"), f"{d}/av.mp4", f"{d}/o.csv"], capture_output=True, text=True).stdout
m = re.search(r"after phase fix: cuts (\d+)%", out); assert m and int(m.group(1)) >= 90, out
print("cuts_on_beat_after_phase", m.group(1), "%"); print("TEST_MV_MEASURE_OK")
