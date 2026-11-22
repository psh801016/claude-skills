# 회귀 테스트(2026-11-19 "조명 합성하면 항상 어긋나"): 밀린 조명본을 섞으면 GHOST_FAIL, light_transfer 결과는 통과해야 한다.
import subprocess, sys, tempfile, os
import numpy as np
from PIL import Image, ImageDraw
d = tempfile.mkdtemp(); S = os.path.join(os.path.dirname(__file__), "light_transfer.py")
rng = np.random.default_rng(0)
base = Image.fromarray((rng.random((720, 1280, 3)) * 40 + 60).astype(np.uint8)); dr = ImageDraw.Draw(base)
for i in range(12): dr.rectangle([60 + i * 95, 200, 120 + i * 95, 520], fill=(240, 220, 40))
for i in range(30): dr.text((40 + i * 40, 600), "TEXT", fill=(255, 255, 255))
base.save(f"{d}/b.png")
lit = Image.fromarray(np.clip(np.asarray(base).astype(np.float32) * 1.35, 0, 255).astype(np.uint8)).transform(base.size, Image.AFFINE, (1, 0, -5, 0, 1, -3))
lit.save(f"{d}/l.png")
bad = Image.blend(base, lit, 0.5); bad.save(f"{d}/bad.png")
r1 = subprocess.run([sys.executable, S, "--check", "--base", f"{d}/b.png", "--final", f"{d}/bad.png"], capture_output=True, text=True, encoding="utf-8")
r2 = subprocess.run([sys.executable, S, "--base", f"{d}/b.png", "--lit", f"{d}/l.png", "--out", f"{d}/o.png"], capture_output=True, text=True, encoding="utf-8")
assert r1.returncode == 1 and "GHOST_FAIL" in r1.stdout, r1.stdout
assert r2.returncode == 0 and "LIGHT_TRANSFER_OK" in r2.stdout, r2.stdout + r2.stderr
print("TEST_OK")
