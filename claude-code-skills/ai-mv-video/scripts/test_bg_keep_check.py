# 회귀: bg_keep_check 가 배경을 지킨 스틸은 통과, 배경을 새로 지은 스틸은 막는다(2026-11-24 Rewind 브레이크 반려
#   "배경 만들어놓고 저따구로 쓰면 뭔소용이여"). 합성 이미지만 쓰고 임시 폴더만 쓴다. 끝 줄 TEST_BG_KEEP_OK
import os, sys, tempfile, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from bg_keep_check import score

d = tempfile.mkdtemp(); rng = np.random.default_rng(3)
base = (rng.random((288, 512, 3)) * 255).astype(np.uint8)
for x in range(0, 512, 40): base[:, x:x + 6] = 30                       # 기둥 같은 세로 구조
Image.fromarray(base).save(f"{d}/base.png")
kept = Image.fromarray(base.copy()); ImageDraw.Draw(kept).rectangle((200, 40, 310, 288), fill=(240, 240, 240))  # 가운데 인물만 넣음
kept.save(f"{d}/kept.png")
Image.fromarray((rng.random((288, 512, 3)) * 255).astype(np.uint8)).save(f"{d}/new.png")  # 배경을 새로 지음
s_keep, s_new = score(f"{d}/base.png", f"{d}/kept.png"), score(f"{d}/base.png", f"{d}/new.png")
assert s_keep >= 0.9, s_keep
assert s_new < 0.55, s_new
print(f"kept {s_keep:.2f} / new {s_new:.2f}"); print("TEST_BG_KEEP_OK")
