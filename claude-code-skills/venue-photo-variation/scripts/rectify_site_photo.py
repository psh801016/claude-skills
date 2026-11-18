# 현장 사진 수직·수평 보정 — 밑그림으로 깔기 '전에' 벽을 정면으로 편다.
# 사고 배경(2026-11-18 환황해 포토존): 휴대폰 현장 사진을 그대로 렌더 뒤에 깔았더니 세로선 -3.5°/+1.25°, 벽 가로 줄눈 +2°/-4°,
#   바닥 줄눈 소실점까지 렌더와 어긋나 "기울기 보정해 / 우측 왜 기울어 보여 / 바닥 라인 봐" 로 다섯 번 되돌아왔다.
#   생성 '뒤'에 펴면 카펫이 이중으로 찍히는 등 부작용이 난다 → 생성 '전'에 사진부터 편다.
# 방법: 직선 검출 → 세로선·가로선 두 무리의 소실점 → 세로 소실점은 (0,1,0), 가로 소실점은 (1,0,0) 으로 보내는 호모그래피(화면 중심 고정).
# 사용: python rectify_site_photo.py --img 현장.jpg --out 현장_정면.png [--mask 제외영역.png] [--vertical-only]
#   --vertical-only: 벽을 비스듬히 보는 구도가 의도일 때(가로선은 그대로, 세로선만 수직으로).
# 성공 토큰: RECTIFY_OK <out> vert=<deg> horiz=<deg>   실패: RECTIFY_FAIL <사유> (exit 1)
import argparse, sys
import numpy as np, cv2
from PIL import Image


def segments(gray, excl=None):
    h = gray.shape[0]
    e = cv2.Canny(cv2.GaussianBlur(gray, (3, 3), 0), 40, 120)
    if excl is not None:
        e[excl] = 0
    L = cv2.HoughLinesP(e, 1, np.pi / 1440, 60, minLineLength=max(40, h // 12), maxLineGap=6)
    return np.zeros((0, 4)) if L is None else L[:, 0].astype(float)


def tilt_v(L):   # 수직 기준 기울기(도)
    a = np.degrees(np.arctan2(L[:, 2] - L[:, 0], L[:, 3] - L[:, 1]))
    return (a + 90) % 180 - 90


def tilt_h(L):   # 수평 기준 기울기(도)
    a = np.degrees(np.arctan2(L[:, 3] - L[:, 1], L[:, 2] - L[:, 0]))
    return (a + 90) % 180 - 90


def vanish(L):
    """선분 무리의 소실점(동차 좌표). 잔차 큰 선을 두 번 걸러 낸다."""
    ln = np.cross(np.c_[L[:, :2], np.ones(len(L))], np.c_[L[:, 2:], np.ones(len(L))])
    ln /= np.linalg.norm(ln[:, :2], axis=1, keepdims=True)
    w = np.hypot(L[:, 2] - L[:, 0], L[:, 3] - L[:, 1])
    keep = np.ones(len(L), bool)
    for _ in range(3):
        _, _, Vt = np.linalg.svd(ln[keep] * w[keep, None])
        v = Vt[-1]
        mid = np.c_[(L[:, 0] + L[:, 2]) / 2, (L[:, 1] + L[:, 3]) / 2, np.ones(len(L))]
        d = v[None] * 1.0 - mid * v[2]                       # 중점 → 소실점 방향
        seg = np.c_[L[:, 2] - L[:, 0], L[:, 3] - L[:, 1]]
        cosang = np.abs((d[:, :2] * seg).sum(1)) / (np.linalg.norm(d[:, :2], axis=1) * np.linalg.norm(seg, axis=1) + 1e-9)
        miss = np.degrees(np.arccos(np.clip(cosang, 0, 1)))
        k2 = miss < max(0.6, np.percentile(miss[keep], 70))
        if k2.sum() < 4:
            break
        keep = k2
    return v


def homography(vV, vH, W, H):
    c = np.array([W / 2, H / 2, 1.0]); q = np.array([W / 2 + W / 4, H / 2 + H / 4, 1.0])
    src = [c, q]; dst = [c, q]
    if vV is not None:
        src.append(vV); dst.append(np.array([0, 1.0, 0]))
    if vH is not None:
        src.append(vH); dst.append(np.array([1.0, 0, 0]))
    A = []
    for s, d in zip(src, dst):
        s = s / np.linalg.norm(s); d = d / np.linalg.norm(d); x, y, w = s; u, v, t = d
        A.append([0, 0, 0, -t * x, -t * y, -t * w, v * x, v * y, v * w])
        A.append([t * x, t * y, t * w, 0, 0, 0, -u * x, -u * y, -u * w])
        A.append([-v * x, -v * y, -v * w, u * x, u * y, u * w, 0, 0, 0])   # 무한원점(t=0) 대응에는 이 식이 있어야 한다
    if len(src) == 3:   # 세로만: 가로 방향 무한원점은 그대로
        s = np.array([1.0, 0, 0]); x, y, w = s; u, v, t = s
        A.append([0, 0, 0, -t * x, -t * y, -t * w, v * x, v * y, v * w])
        A.append([-v * x, -v * y, -v * w, u * x, u * y, u * w, 0, 0, 0])
    _, _, Vt = np.linalg.svd(np.array(A)); Hm = Vt[-1].reshape(3, 3)
    return Hm / Hm[2, 2]


def measure(gray, excl=None):
    L = segments(gray, excl)
    if len(L) < 6:
        return None, None, 0
    tv, th = tilt_v(L), tilt_h(L); w = np.hypot(L[:, 2] - L[:, 0], L[:, 3] - L[:, 1])
    kv, kh = np.abs(tv) < 12, np.abs(th) < 12
    v = float(np.median(np.abs(tv[kv]))) if kv.sum() >= 4 else None
    h = float(np.median(np.abs(th[kh]))) if kh.sum() >= 4 else None
    return v, h, len(L)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--img", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--mask"); ap.add_argument("--vertical-only", action="store_true")
    ap.add_argument("--max-vert", type=float, default=0.3); ap.add_argument("--max-horiz", type=float, default=0.4)
    a = ap.parse_args()
    im = np.asarray(Image.open(a.img).convert("RGB")); H, W = im.shape[:2]
    excl = None
    if a.mask:
        excl = cv2.resize(np.asarray(Image.open(a.mask).convert("L")), (W, H)) > 127
    cur = im
    for _ in range(3):                                      # 한 번에 안 펴지면 남은 기울기로 다시
        g = cv2.cvtColor(cur, cv2.COLOR_RGB2GRAY); L = segments(g, excl)
        if len(L) < 8:
            print(f"RECTIFY_FAIL 직선 부족(lines={len(L)}) — 벽 줄눈·문틀이 보이는 사진이 필요"); sys.exit(1)
        tv, th = tilt_v(L), tilt_h(L)
        Lv, Lh = L[np.abs(tv) < 12], L[np.abs(th) < 12]
        if len(Lv) < 4 or (not a.vertical_only and len(Lh) < 4):
            print(f"RECTIFY_FAIL 세로선 {len(Lv)}개·가로선 {len(Lh)}개 — 부족"); sys.exit(1)
        Hm = homography(vanish(Lv), None if a.vertical_only else vanish(Lh), W, H)
        cur = cv2.warpPerspective(cur, Hm, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if excl is not None:
            excl = cv2.warpPerspective(excl.astype(np.uint8), Hm, (W, H)) > 0
        v, h, _ = measure(cv2.cvtColor(cur, cv2.COLOR_RGB2GRAY), excl)
        if v is not None and v <= a.max_vert and (a.vertical_only or (h is not None and h <= a.max_horiz)):
            break
    Image.fromarray(cur).save(a.out)
    ok = v is not None and v <= a.max_vert and (a.vertical_only or (h is not None and h <= a.max_horiz))
    hs = "n/a" if h is None else f"{h:.2f}"
    print(f"{'RECTIFY_OK' if ok else 'RECTIFY_FAIL 잔여 기울기'} {a.out} vert={v:.2f} horiz={hs}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
