# 영상 첫 프레임이 시작 사진과 같은지(=모델이 시작 사진을 무시하지 않았는지) 잰다.
# 배경: 2026-11-28 720p 가까운 컷이 시작 사진을 무시하고 다른 스튜디오·리더 맨 앞으로 나옴(2회, SKILL 222행),
#       사용자 "또 틀리기 전에 확실히 하라고, 일관성 유지".
# 사용: python start_match_check.py <start.jpg> <clip.mp4>  → 끝 줄 START_MATCH_OK r=.. / START_MATCH_FAIL r=..
import sys, subprocess, tempfile, os
import numpy as np
from PIL import Image

LIMIT = 0.6


def corr(a, b):
    a = (a - a.mean()) / (a.std() + 1e-6); b = (b - b.mean()) / (b.std() + 1e-6)
    return float((a * b).mean())


def gray(img, size=(160, 90)):
    return np.asarray(img.convert("L").resize(size, Image.BILINEAR), np.float32)


def check(start, clip):
    tmp = os.path.join(tempfile.mkdtemp(), "f0.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-frames:v", "1", tmp], check=True)
    return corr(gray(Image.open(start)), gray(Image.open(tmp)))


if __name__ == "__main__":
    r = check(sys.argv[1], sys.argv[2])
    print(f"START_MATCH_OK r={r:.2f}" if r >= LIMIT else f"START_MATCH_FAIL r={r:.2f}")
