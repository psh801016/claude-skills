# 배경 판 관문 — 사람 넣기 전·납품 전에 배경의 수직·수평·바닥 소실점·바닥 울렁거림을 한 번에 잰다.
# 사고 배경(2026-11-18 환황해 포토존): 세로선만 재고 "맞췄다"고 냈다가 벽 가로 줄눈(+2°/-4°), 바닥 줄눈 소실점(렌더 (1285,717) vs 사진 (1687,614)),
#   바닥 줄눈 울렁거림이 차례로 반려됐다 — "수직수평 맞춘 거 맞아?", "바닥 라인 봐", "지금도 바닥 울렁거림이 있어, 다음부터 배경 확실히 맞추고 해".
#   눈으로 통과시키지 않는다. 이 토큰 없이는 사람 추가·납품으로 넘어가지 않는다.
# 사용: python plate_gate.py --img 판.png --floor-y <벽·바닥 경계 y> [--obj-mask 렌더물체.png] [--vp X,Y] [--oblique]
#   --vp      : 렌더 카메라의 깊이 소실점(1점 투시면 화면 가운데 근처). 주면 바닥 깊이 줄눈이 그 점으로 모이는지 잰다.
#   --oblique : 벽을 비스듬히 보는 구도(벽 가로선 수평 검사 생략).
# 성공 토큰: PLATE_GATE_OK ...   실패: PLATE_GATE_FAIL <걸린 항목> (exit 1)
import argparse, sys
import numpy as np, cv2
from PIL import Image


def segs(gray, excl, minlen, thr=50):
    e = cv2.Canny(cv2.GaussianBlur(gray, (3, 3), 0), 20, 60)
    if excl is not None:
        e[excl] = 0
    L = cv2.HoughLinesP(e, 1, np.pi / 1440, thr, minLineLength=minlen, maxLineGap=8)
    return np.zeros((0, 4)) if L is None else L[:, 0].astype(float)


def ang_h(L):
    a = np.degrees(np.arctan2(L[:, 3] - L[:, 1], L[:, 2] - L[:, 0])); return (a + 90) % 180 - 90


def ang_v(L):
    a = np.degrees(np.arctan2(L[:, 2] - L[:, 0], L[:, 3] - L[:, 1])); return (a + 90) % 180 - 90


def wmean(a, L):
    w = np.hypot(L[:, 2] - L[:, 0], L[:, 3] - L[:, 1]); return float((a * w).sum() / w.sum())


def waviness(L, gray, excl):
    """가로 줄눈을 줄별로 묶고, 그 줄을 따라 실제 줄눈 위치를 6px 마다 다시 재서 직선에서 벗어난 정도(px, 물결 진폭 추정) — 울렁거림."""
    if len(L) == 0:
        return 0.0, 0
    gy = np.abs(cv2.Sobel(cv2.GaussianBlur(gray, (3, 3), 0).astype(np.float32), cv2.CV_32F, 0, 1, ksize=3))
    H, W = gray.shape
    my = (L[:, 1] + L[:, 3]) / 2; order = np.argsort(my); worst = 0.0; n = 0
    groups, cur = [], [order[0]]
    for i in order[1:]:
        if my[i] - np.mean(my[cur]) < 9:
            cur.append(i)
        else:
            groups.append(cur); cur = [i]
    groups.append(cur)
    for g in groups:
        G = L[g]; x0, x1 = int(G[:, [0, 2]].min()), int(G[:, [0, 2]].max())
        if x1 - x0 < 300:
            continue
        xs = np.r_[G[:, 0], G[:, 2]]; ys = np.r_[G[:, 1], G[:, 3]]
        a, b = np.linalg.lstsq(np.c_[xs, np.ones_like(xs)], ys, rcond=None)[0]
        px, py = [], []
        for x in range(x0, x1, 6):
            yc = int(round(a * x + b)); r0, r1 = max(0, yc - 10), min(H, yc + 11)
            if r1 - r0 < 12 or (excl is not None and excl[r0:r1, x].any()):
                continue
            w = gy[r0:r1, x].copy()
            if w.max() < 12:
                continue
            w[w < 0.5 * w.max()] = 0
            px.append(x); py.append(float((np.arange(r0, r1) * w).sum() / w.sum()))
        if len(px) < 30:
            continue
        px, py = np.array(px, float), np.array(py)
        A = np.c_[px, np.ones_like(px)]; coef = np.linalg.lstsq(A, py, rcond=None)[0]
        res = py - A @ coef; keep = np.abs(res) < 3 * max(1.0, np.median(np.abs(res)))      # 깊이 줄눈과 만나는 자리는 제외
        coef = np.linalg.lstsq(A[keep], py[keep], rcond=None)[0]
        worst = max(worst, float(np.median(np.abs(py - A @ coef)) * 1.41)); n += 1                     # 중앙값×1.41 ≈ 물결 진폭
    return worst, n


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--img", required=True); ap.add_argument("--floor-y", type=int, required=True)
    ap.add_argument("--obj-mask"); ap.add_argument("--vp"); ap.add_argument("--oblique", action="store_true")
    ap.add_argument("--max-vert", type=float, default=0.3); ap.add_argument("--max-wall", type=float, default=0.4)
    ap.add_argument("--max-floor", type=float, default=0.3); ap.add_argument("--max-vp", type=float, default=1.0)
    ap.add_argument("--max-wave", type=float, default=0.6)   # 2026-11-18 확정본 0.9px 를 사용자가 "지금도 울렁거림 있다"고 봄 → 0.6
    ap.add_argument("--grid", help="수평·수직 격자를 얹은 확인용 이미지를 저장(벽 가로선이 n/a 일 때 눈 확인용)")
    a = ap.parse_args()
    im = np.asarray(Image.open(a.img).convert("RGB")); H, W = im.shape[:2]; g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
    obj = np.zeros((H, W), bool)
    if a.obj_mask:
        obj = cv2.dilate((cv2.resize(np.asarray(Image.open(a.obj_mask).convert("L")), (W, H)) > 127).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    fy = a.floor_y; fails, rep = [], []; need_eye = []
    wall_ex = obj.copy(); wall_ex[fy:] = True
    floor_ex = obj.copy(); floor_ex[:fy + 6] = True
    # 1) 세로선
    Lw = segs(g, wall_ex, max(60, H // 12))
    v = ang_v(Lw); kv = np.abs(v) < 8
    if kv.sum() >= 5:
        vm = float(np.median(np.abs(v[kv]))); vx = float(np.abs(v[kv]).max())
        rep.append(f"vert={vm:.2f}(max {vx:.2f})")
        if vm > a.max_vert or vx > 1.5:
            fails.append("세로선")
    else:
        rep.append("vert=n/a")
    # 2) 벽 가로선(좌·우 따로 — 원근으로 벌어지면 좌우가 다르게 기운다). 대리석 결이 섞이지 않게 긴 직선(화면 폭 1/10 이상)만, 중앙값.
    #    긴 직선이 3개 미만이면 n/a — 통과로 치지 않고 --grid 오버레이로 눈 확인하라고 알린다.
    need_eye = []
    if not a.oblique:
        J = segs(g, wall_ex, max(120, W // 10), thr=60); h = ang_h(J)
        for name, sel in (("wallL", J[:, [0, 2]].min(1) < W / 2), ("wallR", J[:, [0, 2]].max(1) > W / 2)):
            k = sel & (np.abs(h) < 6)
            if k.sum() >= 3:
                m = float(np.median(h[k])); rep.append(f"{name}={m:+.2f}({int(k.sum())}선)")
                if abs(m) > a.max_wall:
                    fails.append(name)
            else:
                rep.append(f"{name}=n/a"); need_eye.append(name)
    # 3) 바닥 가로 줄눈 + 울렁거림
    Lf = segs(g, floor_ex, max(80, W // 16))
    hf = ang_h(Lf); kh = np.abs(hf) < 6
    if kh.sum() >= 3:
        m = wmean(np.abs(hf[kh]), Lf[kh]); rep.append(f"floorH={m:.2f}")
        if not a.oblique and m > a.max_floor:
            fails.append("바닥 가로 줄눈")
        wv, n = waviness(Lf[kh], g, floor_ex); rep.append(f"wave={wv:.1f}px/{n}줄")
        if wv > a.max_wave:
            fails.append("바닥 울렁거림")
    else:
        rep.append("floorH=n/a")
    # 4) 바닥 깊이 줄눈 → 렌더 소실점
    if a.vp:
        vp = np.array(list(map(float, a.vp.split(","))))
        kd = (np.abs(hf) > 12) & (np.abs(hf) < 80)
        if kd.sum() >= 4:
            D = Lf[kd]; mid = np.c_[(D[:, 0] + D[:, 2]) / 2, (D[:, 1] + D[:, 3]) / 2]
            to = vp[None] - mid; sg = np.c_[D[:, 2] - D[:, 0], D[:, 3] - D[:, 1]]
            cs = np.abs((to * sg).sum(1)) / (np.linalg.norm(to, axis=1) * np.linalg.norm(sg, axis=1) + 1e-9)
            miss = float(np.median(np.degrees(np.arccos(np.clip(cs, 0, 1))))); rep.append(f"floorVP={miss:.2f}")
            if miss > a.max_vp:
                fails.append("바닥 소실점")
        else:
            rep.append("floorVP=n/a")
    if a.grid:
        v_ = im.copy()
        for y in range(0, H, max(40, H // 24)):
            cv2.line(v_, (0, y), (W, y), (0, 255, 0), 1)
        for x in range(0, W, max(40, W // 32)):
            cv2.line(v_, (x, 0), (x, H), (0, 255, 255), 1)
        Image.fromarray(v_).save(a.grid)
    if fails:
        print(f"PLATE_GATE_FAIL {', '.join(fails)} | " + " ".join(rep)); sys.exit(1)
    eye = f" | 눈확인 필요: {', '.join(need_eye)} (--grid 로 격자 얹어 벽 줄눈·문틀·모니터 윗선이 초록선과 나란한지 본다)" if need_eye else ""
    print("PLATE_GATE_OK " + " ".join(rep) + eye)


if __name__ == "__main__":
    main()
