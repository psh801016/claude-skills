# -*- coding: utf-8 -*-
"""흰색(또는 지정색) 롤러 도장 벽 맵 + 범프 — 사진 없이 계산으로(AI 생성 아님). 한 장 = 1.0m 기준(알갱이 3~5mm).
사용: python tex_paint.py <out.png> [--rgb 240,239,235] [--size 2048] → <out>.png + <out>_bump.png. 끝 줄 TEX_PAINT_OK
배경(2026-11-18 aT 5층 "벽 외벽은 흰색으로" + "색으로만 들어간 게 아니라 재질감"): 단색만 넣으면 반려 — 얼룩·입자 + 범프."""
import argparse, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tex_finish import blur


def paint(out, rgb=(240, 239, 235), n=2048, seed=7):
    rng = np.random.default_rng(seed); r = rng.standard_normal((n, n))
    z = lambda x: (x - x.mean()) / max(x.std(), 1e-9)          # 평균을 빼고 나눈다(작은 크기에서 흐림 뒤 평균만 남아 값이 넘쳤음)
    peel = z(blur(r, 3.0)) + 0.5 * z(blur(r, 9.0))
    tone = z(blur(rng.standard_normal((n, n)), min(120, n / 8)))
    a = np.array(rgb, float)[None, None] + tone[..., None] * 1.2 + (peel / peel.std())[..., None] * 1.5
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(out)
    h = (peel - peel.mean()) / peel.std()
    Image.fromarray((128 + h * 38).clip(0, 255).astype("uint8")).save(out[:-4] + "_bump.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--rgb", default="240,239,235"); ap.add_argument("--size", type=int, default=2048)
    a = ap.parse_args(); paint(a.out, tuple(int(v) for v in a.rgb.split(",")), a.size); print("TEX_PAINT_OK")
