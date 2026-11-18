# -*- coding: utf-8 -*-
"""GPT 원본 → 3D 에 바로 쓰는 심리스 알베도 + 범프 + 3x3 검수 그림. 직접 계산(AI 생성 아님).
사용: python tex_finish.py <raw.png> <최종.png> [--flat 5] [--fade 0.15] [--bump 5] [--size 2048]
  --flat : 큰 음영 흐림 = 한 변/flat (무지 원단·도장은 14 처럼 크게 → 약한 톤 띠까지 평탄)
  --fade : 가장자리 섞는 폭(한 변 비율). 결 재질(목재)은 0.25
  --bump : 범프 고역 통과 반경(px). <최종>_bump.png 로 저장
수치: 이음 = 축마다 (맞닿는 가장자리 차이 ÷ 같은 축 이웃 차이) ≤ 1.5, 대비 = 가장자리 띠/가운데 입자 표준편차 0.9~1.1. 둘 다 통과해야 TEX_FINISH_OK.
배경(2026-11-18 aT 5층): ① 두 축 평균으로 나누면 목재 이음이 틀리게 나옴 → 축별 ② 크로스페이드 띠는 입자 대비가 줄어 바닥에 깔면 1m 격자가 보임
  → 섞은 뒤 √(w²+(1-w)²) 로 나눠 대비 복원 ③ 수치가 낮아도 GPT 가장자리 1~2px 밝은 줄이 3x3 에서 보여 항상 가장자리 처리
  ④ 알베도만 넣으면 "색으로만 들어갔다" 반려 → 범프 같이."""
import argparse, sys
import numpy as np
from PIL import Image


def seam(a):
    g = a.mean(2) if a.ndim == 3 else a
    return max(np.abs(g[:, 0] - g[:, -1]).mean() / max(np.abs(np.diff(g, axis=1)).mean(), 1e-6),
               np.abs(g[0] - g[-1]).mean() / max(np.abs(np.diff(g, axis=0)).mean(), 1e-6))


def contrast(a):
    g = a.mean(2); hp = g - (g + np.roll(g, 4, 0) + np.roll(g, -4, 0) + np.roll(g, 4, 1) + np.roll(g, -4, 1)) / 5
    n = g.shape[0]; e = n // 10
    edge = np.concatenate([hp[:e].ravel(), hp[-e:].ravel(), hp[:, :e].ravel(), hp[:, -e:].ravel()]).std()
    return edge / max(hp[n // 3:2 * n // 3, n // 3:2 * n // 3].std(), 1e-6)


def blur(a, sig):   # FFT 가우시안 = 감싸며 흐림(이음 없음)
    f = np.fft.fftfreq(a.shape[0]); g = np.exp(-2 * (np.pi * sig) ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))
    return np.fft.ifft2(np.fft.fft2(a) * g).real


def flatten(a, d):
    n = a.shape[0]; low = np.stack([blur(a[..., c], n / d) for c in range(3)], 2)
    return a * (a.mean((0, 1)) / np.maximum(low, 1))


def crossfade(a, k):
    n = a.shape[0]; r = np.roll(a, (n // 2, n // 2), (0, 1)); t = np.minimum(np.arange(n), n - 1 - np.arange(n)) / (k * n)
    w = np.clip(t, 0, 1); w = w * w * (3 - 2 * w); w = np.minimum.outer(w, w)[..., None]; m = a.mean((0, 1))
    return m + ((a - m) * w + (r - m) * (1 - w)) / np.sqrt(w * w + (1 - w) ** 2)


def bump(a, hp=5):
    g = a.mean(2); h = g - blur(g, hp); h = (h - h.mean()) / max(h.std(), 1e-6)
    return (128 + h * 42).clip(0, 255).astype("uint8")


def resize_wrap(im, size, pad=16):
    """감싸서 키운다 — 그냥 LANCZOS 로 키우면 가장자리가 반대편을 모르고 다시 이음이 생긴다(2026-11-18 납품 맵 이음 1.6~1.9 로 재발견)."""
    a = np.asarray(im); n = a.shape[0]; P = np.pad(a, ((pad, pad), (pad, pad), (0, 0)), mode="wrap")
    k = size / n; big = Image.fromarray(P).resize((round(P.shape[1] * k), round(P.shape[0] * k)), Image.LANCZOS)
    o = round(pad * k); return big.crop((o, o, o + size, o + size))


def finish(raw, out, flat=5, fade=0.15, hp=5, size=2048):
    im = Image.open(raw).convert("RGB"); s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    a = np.asarray(im, float); s0 = seam(a); a = crossfade(flatten(a, flat), fade)
    o = resize_wrap(Image.fromarray(a.clip(0, 255).astype("uint8")), size); o.save(out); A = np.asarray(o, float)
    Image.fromarray(bump(A, hp)).save(str(out)[:-4] + "_bump.png")
    t = o.resize((400, 400)); g = Image.new("RGB", (1200, 1200))
    for i in range(9): g.paste(t, (i % 3 * 400, i // 3 * 400))
    g.save(str(out)[:-4] + "_check3x3.png")
    return s0, seam(A), contrast(A)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(); ap.add_argument("raw"); ap.add_argument("out"); ap.add_argument("--flat", type=float, default=5)
    ap.add_argument("--fade", type=float, default=0.15); ap.add_argument("--bump", type=float, default=5); ap.add_argument("--size", type=int, default=2048)
    a = ap.parse_args()
    s0, s1, c = finish(a.raw, a.out, a.flat, a.fade, a.bump, a.size); ok = s1 <= 1.5 and 0.9 <= c <= 1.1
    print("이음 %.2f → %.2f · 가장자리 대비 %.2f · 검수 그림 %s_check3x3.png (눈으로 보고 이음선·톤 띠·유령 무늬 없을 때만 납품. check3x3 은 map 에 넣지 않음)" % (s0, s1, c, a.out[:-4]))
    print("TEX_FINISH_OK" if ok else "TEX_FINISH_FAIL"); sys.exit(0 if ok else 1)
