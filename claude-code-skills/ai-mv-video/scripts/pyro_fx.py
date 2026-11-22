# 폭죽(컨페티 캐논·연기) 구간을 실제 공연 촬영처럼: 터지는 순간 카메라가 놀라 흔들림 + 노출이 순간 튐,
# 밝은 부분 주변으로 번지는 따뜻한 할레이션(필름·렌즈 산란), 화면 가장자리 약한 색수차, 그리고 전 구간 채널별 미세 그레인.
# 2026-11-19 "폭죽 터질 때도 필터 같은 거 넣어서 AI 티 좀 안 나게, 웹으로 효과 학습해서" — 웹 정리:
#   번짐은 균일한 글로우가 아니라 밝은 부분에서만, 흔들림·깜빡임은 약하게·타이밍 맞춰, 그레인은 채널별로 따로.
#   꿈/현실 색 구분은 사용자 지시로 뺌. 사용: python pyrofx.py <in.mp4> <out.mp4>
import sys, subprocess, numpy as np, cv2
src, out = sys.argv[1:3]
FPS = 24
PYRO = [(20.16, 23.04), (31.68, 32.40)]           # 드론 스타디움 컷(컨페티 캐논)
BURST = [20.16, 21.60, 31.68]                       # 마디 시작 = 터지는 박자
cap = cv2.VideoCapture(src); W, H = int(cap.get(3)), int(cap.get(4)); N = int(cap.get(7))
rng = np.random.default_rng(7)
walk = rng.normal(0, 1.0, (N, 2))                                                 # 손떨림 기본: 부드럽게 이은 무작위 흔들림
walk = np.array([np.convolve(walk[:, k], np.ones(7) / 7, "same") for k in (0, 1)]).T * 2.2
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); cx, cy = W / 2, H / 2
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17", "-bf", "0", "-pix_fmt", "yuv420p",
                      "-c:a", "copy", out], stdin=subprocess.PIPE)
for i in range(N):
    ok, f = cap.read()
    if not ok: break
    t = i / FPS
    x = f.astype(np.float32) / 255
    if any(a <= t < b for a, b in PYRO):
        imp = sum(np.exp(-(t - s) / 0.18) for s in BURST if t >= s)                 # 터짐 충격(0.18초 감쇠)
        # 1) 할레이션: 밝은 곳만 넓게 번지고 붉게 물듦
        lum = x.mean(2); m = np.clip((lum - 0.72) / 0.28, 0, 1)[..., None] * x
        glow = cv2.GaussianBlur(m, (0, 0), 18) * 0.7 + cv2.GaussianBlur(m, (0, 0), 55) * 0.5
        glow *= np.array([0.45, 0.65, 1.0], np.float32)                             # BGR: 따뜻한 쪽
        x = 1 - (1 - x) * (1 - glow * (0.35 + 0.25 * imp))                           # screen
        # 2) 노출 튐
        x = x * (1 + 0.10 * imp)
        # 3) 색수차(가장자리일수록 R·B 가 반대로 1~2px 벌어짐)
        for ch, s in ((2, 1.0015), (0, 0.9985)):
            mx = (xx - cx) * s + cx; my = (yy - cy) * s + cy
            x[..., ch] = cv2.remap(x[..., ch], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # 4) 흔들림: 기본 손떨림 + 터질 때 큰 흔들림
        dx = walk[i, 0] * 1.5 + rng.normal(0, 9) * imp; dy = walk[i, 1] * 1.5 + rng.normal(0, 9) * imp
        M = np.float32([[1.03, 0, -W * 0.015 + dx], [0, 1.03, -H * 0.015 + dy]])
        x = cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # 5) 채널별 미세 그레인(전 구간, 어두운 곳 조금 더)
    g = rng.normal(0, 1, (H // 2, W // 2, 3)).astype(np.float32)
    g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR) * np.array([0.020, 0.016, 0.018], np.float32)
    x = x + g * (1.3 - x.mean(2, keepdims=True) * 0.6)
    p.stdin.write((np.clip(x, 0, 1) * 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("PYROFX_OK", out)
