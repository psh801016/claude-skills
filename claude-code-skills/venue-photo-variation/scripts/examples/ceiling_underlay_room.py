# 방 렌더(천장 투명) → 렌더 카메라에 정확히 맞춘 실제 천장 밑그림. 2026-11-19 토양의 날 aT센터 5층 502·504 회의실.
# 사고 배경: 천장을 AI 에 맡기면 소실점이 어긋난다(Kofpi 점검표 14·15). 렌더의 벽 윗선(알파 경계)으로 카메라를 풀고
#   현장 사진의 천장 구성(원목 루버·흰 띠·선형 LED·평판등·카세트 에어컨·프로젝터)을 층고대로 투영해 GPT 에 밑그림으로 준다.
# 사용: python ceiling_underlay_room.py --render 렌더.png(RGBA) --out 밑그림.png --W 8.19 [--D 11] [--ceil 2.6]
#         --L x0-x1 --F x0-x1 --R x0-x1 [--f 1727]
#   L/F/R = 왼벽·정면벽·오른벽 윗선이 보이는 x 범위(기둥 모서리 제외). 정면 1점 구도는 --f 를 준다(직교 소실점이 없어서).
# 성공 토큰: CEIL_UNDERLAY_OK <경로> f=… hc=… eye=… yaw=… perp=…(정면벽 방향 오차°)
import argparse, sys
import numpy as np
from PIL import Image


def boundary(a):
    top = np.zeros(a.shape[1])
    for x in range(a.shape[1]):
        c = a[:, x].astype(float); i = int(np.argmax(c >= 128))
        top[x] = i - 1 + (128 - c[i - 1]) / (c[i] - c[i - 1] + 1e-9) if i > 0 else 0
    return top


def fit(top, rng):
    x0, x1 = map(int, rng.split("-")); xs = np.arange(x0, x1); ys = top[x0:x1]
    A = np.c_[xs, np.ones_like(xs)]; m, b = np.linalg.lstsq(A, ys, rcond=None)[0]
    return m, b  # y = m x + b


def meet(l1, l2):
    x = (l2[1] - l1[1]) / (l1[0] - l2[0]); return np.array([x, l1[0] * x + l1[1]])


def ceiling_tex(X, Y, W, D):
    """방 좌표(X: 가로 -W/2..W/2, Y: 정면벽 0 → 카메라 쪽 음수, m) → RGB. 현장 사진(aT 5층 회의실) 구성."""
    white = np.array([232, 231, 226.]); wood = np.array([200, 152, 98.]); groove = np.array([120, 84, 52.])
    led = np.array([255, 255, 252.]); gray = np.array([205, 205, 200.])
    out = np.broadcast_to(white, X.shape + (3,)).copy()
    ax = np.abs(X); band = 0.6
    field = (ax < W / 2 - band) & (Y < -0.9) & (Y > -(D - 0.6))
    out[field] = wood
    gv = field & ((X % 0.065) < 0.014)                       # 루버 홈: 앞뒤 방향
    out[gv] = groove
    edge = (np.abs(ax - (W / 2 - band)) < 0.025) & (Y < -0.9) & (Y > -(D - 0.6))
    edge |= ((np.abs(Y + 0.9) < 0.025) | (np.abs(Y + D - 0.6) < 0.025)) & (ax < W / 2 - band)
    out[edge] = groove * 0.8                                  # 우물 단 그림자선
    ledm = (np.abs(ax - (W / 2 - 0.36)) < 0.06) & (Y < -0.5) & (Y > -(D - 0.3))
    out[ledm] = led                                           # 양옆 흰 띠의 선형 LED
    for py in np.arange(-2.7, -(D - 1.0), -2.9):             # 평판등 1.2×0.6 두 줄, 2.9m 간격
        for px in (-W / 4, W / 4):
            out[(np.abs(X - px) < 0.6) & (np.abs(Y - py) < 0.3)] = led
    ac = (np.abs(X) < 0.47) & (np.abs(Y + 4.1) < 0.47)       # 4방향 카세트 에어컨
    out[ac] = gray
    out[(np.abs(X) < 0.3) & (np.abs(Y + 4.1) < 0.3)] = gray * 0.8
    out[(np.abs(X) < 0.32) & (np.abs(Y + 7.0) < 0.28)] = gray * 0.9   # 프로젝터 리프트
    for (px, py, r, c) in [(-W / 4, -0.45, 0.09, led), (0, -0.45, 0.09, led), (W / 4, -0.45, 0.09, led),
                           (0, -2.6, 0.1, gray), (0, -9.6, 0.1, gray), (-W / 4, -4.1, 0.07, gray), (W / 4, -7.0, 0.07, gray)]:
        out[(X - px) ** 2 + (Y - py) ** 2 < r * r] = c
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    for n in ("--render", "--out", "--L", "--F", "--R"): ap.add_argument(n, required=True)
    # --D: 렌더 카메라가 방 끝선 뒤(벽 없이 잘린 쪽)에 있으면 실제 깊이(11m)로 자르면 천장이 화면 위에서 끊긴다 → 20 처럼 크게
    ap.add_argument("--W", type=float, required=True); ap.add_argument("--D", type=float, default=20.0)
    ap.add_argument("--ceil", type=float, default=2.6); ap.add_argument("--f", type=float, default=0)
    a = ap.parse_args()
    rgba = Image.open(a.render).convert("RGBA"); Wd, Hd = rgba.size; cx = Wd / 2
    al = np.asarray(rgba)[..., 3]; top = boundary(al)
    L, F, R = fit(top, a.L), fit(top, a.F), fit(top, a.R)
    vp = meet(L, R); cy = vp[1]
    tan_a = (vp[0] - cx)
    if a.f:
        f = a.f
    else:
        uF = (cy - F[1]) / F[0]                                # 정면벽 방향 소실점 x
        f = float(np.sqrt(-(vp[0] - cx) * (uF - cx)))
    al_ = np.arctan2(vp[0] - cx, f)                            # 방 깊이축이 광축에서 오른쪽으로 돈 각
    ey = np.array([np.sin(al_), np.cos(al_)]); ex = np.array([np.cos(al_), -np.sin(al_)])
    FL, FR = meet(F, L), meet(F, R)
    unit = lambda p: np.array([(p[0] - cx) / (cy - p[1]), f / (cy - p[1])])   # hc=1 일 때 천장점 (x_c, y_c)
    d = unit(FR) - unit(FL); hc = a.W / np.linalg.norm(d)
    perp = np.degrees(np.arctan2(d @ ey, d @ ex))
    o = unit(FL) * hc
    S = 2; us, vs = np.meshgrid((np.arange(Wd * S) + 0.5) / S, (np.arange(Hd * S) + 0.5) / S)
    dv = np.maximum(cy - vs, 1e-3); xc = hc * (us - cx) / dv; yc = hc * f / dv
    rel = np.stack([xc - o[0], yc - o[1]], -1)
    X = -a.W / 2 + rel @ ex; Y = rel @ ey
    tex = ceiling_tex(X, Y, a.W, a.D)
    tex[vs >= cy - 1] = 230
    tex = tex.reshape(Hd, S, Wd, S, 3).mean((1, 3))
    rgb = np.asarray(rgba.convert("RGB")).astype(float); w = (al.astype(float) / 255)[..., None]
    out = rgb * w + tex * (1 - w)
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(a.out)
    print(f"CEIL_UNDERLAY_OK {a.out} f={f:.0f} hc={hc:.3f} eye={a.ceil - hc:.2f} yaw={np.degrees(al_):.1f} "
          f"perp={perp:.2f} vp=({vp[0]:.0f},{cy:.0f}) FL=({FL[0]:.0f},{FL[1]:.0f}) FR=({FR[0]:.0f},{FR[1]:.0f})")


if __name__ == "__main__":
    main()
