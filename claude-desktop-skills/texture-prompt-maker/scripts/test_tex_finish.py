# -*- coding: utf-8 -*-
"""회귀 — python test_tex_finish.py → TEST_TEX_FINISH_OK
배경(2026-11-18 aT 5층): 이음 있는 원본이 평탄화·가장자리 처리 뒤 이음 ≤1.5, 가장자리 입자 대비 0.9~1.1(바닥 1m 격자 재발 방지), 범프·도장 맵이 생기는지."""
import os, sys, tempfile
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tex_finish, tex_paint

d = tempfile.mkdtemp(); rng = np.random.default_rng(1); n = 512
a = 128 + 18 * rng.standard_normal((n, n, 3)) + np.linspace(-30, 30, n)[None, :, None]     # 입자 + 좌→우 음영(이음 생김)
Image.fromarray(a.clip(0, 255).astype("uint8")).save(os.path.join(d, "raw.png"))
s0, s1, c = tex_finish.finish(os.path.join(d, "raw.png"), os.path.join(d, "t.png"), size=512)
assert s0 > 1.5 and s1 <= 1.5 and 0.9 <= c <= 1.1, (s0, s1, c)
s0, s1, c = tex_finish.finish(os.path.join(d, "raw.png"), os.path.join(d, "t2.png"), size=1024)     # 키울 때도 이음이 안 생겨야(감싼 리사이즈)
assert s1 <= 1.5, s1
assert os.path.exists(os.path.join(d, "t_bump.png")) and os.path.exists(os.path.join(d, "t_check3x3.png"))
tex_paint.paint(os.path.join(d, "w.png"), n=256)
w = np.asarray(Image.open(os.path.join(d, "w.png")), float)
assert abs(w.mean() - 238) < 4 and tex_finish.seam(w) <= 1.5, (w.mean(), tex_finish.seam(w))
print("TEST_TEX_FINISH_OK")
