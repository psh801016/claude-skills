# 확정 배경을 정말 썼는지 잰다: 기준 배경판과 생성 스틸을 같은 크기로 맞춰, 인물이 서는 세로 띠를 뺀 나머지의 구조 유사도(SSIM).
# 사고 배경(2026-11-24 Rewind 브레이크): 실사_B_고가밑을 '참고'로만 넣어 컷마다 다른 거리가 새로 지어짐 —
#   "배경 만들어놓고 저따구로 쓰면 뭔소용이여". 배경판을 바탕에 깔고 인물만 넣었는지 숫자로 막는다.
# 사용: python bg_keep_check.py 배경판.png 스틸.png [인물띠 시작 0~1] [인물띠 끝 0~1] [기준 0.55]
#   끝 줄 BG_KEEP_OK 또는 BG_KEEP_FAIL
import sys, numpy as np
from PIL import Image
from skimage.metrics import structural_similarity as ssim

def score(base, still, x0=0.35, x1=0.65):
    a = np.asarray(Image.open(base).convert("L").resize((512, 288)), float)
    b = np.asarray(Image.open(still).convert("L").resize((512, 288)), float)
    _, m = ssim(a, b, data_range=255, full=True)
    keep = np.ones_like(m, bool); keep[:, int(512 * x0):int(512 * x1)] = False
    return float(m[keep].mean())

if __name__ == "__main__":
    base, still = sys.argv[1], sys.argv[2]
    x0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
    x1 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.65
    th = float(sys.argv[5]) if len(sys.argv) > 5 else 0.55
    s = score(base, still, x0, x1)
    print(f"bg_ssim_outside_person={s:.3f} (기준 {th})")
    print("BG_KEEP_OK" if s >= th else "BG_KEEP_FAIL")
