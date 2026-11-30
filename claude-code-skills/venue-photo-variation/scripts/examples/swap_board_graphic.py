# 실사 완성본 속 판(백월·홍보부스) 그래픽만 새 시안으로 교체 — 생성 없음. 2026-11-24 환황해 "2번으로 홍보부스판 변경 실사화".
# 사용: python swap_board_graphic.py 사진.png 새시안_RGBA.png 사람마스크.png 출력.png "TLx,y TRx,y BRx,y BLx,y" [inset=4] [옛판_로고줄_y]
# 판 빛·색 = 사진 판 ÷ 새 시안(둘 다 무채색 바탕인 곳, σ40). 사람 가장자리 = P + (새판-옛판추정)(1-α). 판 테두리 inset px 는 사진 그대로.
# 바닥: 옛 판 로고 반사는 AI 가 흐리게 그린 잔상(거울상 일치 0.17)이라 빼기로 안 지워진다 → 옛 로고 위치를 거울로 옮긴 구역만 인페인트, 새 판 반사는 약하게(0.16).
import sys, numpy as np, cv2
from PIL import Image
P = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32); H, W = P.shape[:2]
D = np.asarray(Image.open(sys.argv[2]).convert("RGBA")).astype(np.float32)
ppl = (np.asarray(Image.open(sys.argv[3]).convert("L")) > 127).astype(np.uint8)
quad = np.float32([list(map(float, p.split(","))) for p in sys.argv[5].split()])
inset = int(sys.argv[6]) if len(sys.argv) > 6 else 4
ys, xs = np.where(D[..., 3] > 0); D = D[ys.min():ys.max()+1, xs.min():xs.max()+1, :3]
h, w = D.shape[:2]
Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad)
Dw = cv2.warpPerspective(D, Hm, (W, H), flags=cv2.INTER_AREA if w > quad[1, 0]-quad[0, 0] else cv2.INTER_CUBIC)
board = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(board, quad.astype(np.int32), 1)
inner = cv2.erode(board, np.ones((2*inset+1, 2*inset+1), np.uint8))      # 판 테두리 가장자리 빛·밑 그림자는 사진 그대로
# 옛 판(사람 뒤) 추정: 사람 영역 인페인트
pd = cv2.dilate(ppl, np.ones((7, 7), np.uint8))
old = cv2.inpaint(np.clip(P, 0, 255).astype(np.uint8), pd, 9, cv2.INPAINT_TELEA).astype(np.float32)
# 빛·색 이득: 무채색 밝은 바탕끼리
def plain(I):
    hsv = cv2.cvtColor(np.clip(I, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    return (hsv[..., 1] < 40) & (hsv[..., 2] > 170)
wgt = (inner.astype(bool) & ~pd.astype(bool) & plain(P) & plain(Dw)).astype(np.float32)
nb = lambda v, s: cv2.GaussianBlur(v*wgt, (0, 0), s) / np.maximum(cv2.GaussianBlur(wgt, (0, 0), s), 1e-4)
gain = np.stack([nb(P[..., c], 40) / np.maximum(nb(Dw[..., c], 40), 1) for c in range(3)], -1)
cov = cv2.GaussianBlur(wgt, (0, 0), 40)
g0 = (P[wgt > 0].mean(0) / np.maximum(Dw[wgt > 0].mean(0), 1))           # 바탕이 안 잡힌 곳은 전체 평균 이득
gain = np.where(cov[..., None] > 0.02, gain, g0); gain = np.clip(gain, 0.55, 1.25)
print("wgt px", int(wgt.sum()), "gain mean", gain[inner > 0].mean(0).round(3))
new = Dw * gain
new = cv2.GaussianBlur(new, (0, 0), 0.4)                                  # 사진 선명도에 맞춤(A4 확대본)
hp = P - cv2.GaussianBlur(P, (0, 0), 1.5); nz = hp[(wgt > 0)].std(0)      # 사진 잡음 세기
rng = np.random.default_rng(7); new += rng.normal(0, 1, new.shape[:2])[..., None] * nz * 0.3
# 판 안: 사람 보존 delta 합성
a = cv2.GaussianBlur(cv2.dilate(ppl, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)
bfe = cv2.GaussianBlur(inner.astype(np.float32), (0, 0), 1.0)[..., None]
delta = (new - old) * (1 - a[..., None]) * bfe
out = P + delta
# 바닥 반사
yb = int(round(max(quad[2, 1], quad[3, 1]))); x0, x1 = int(quad[3, 0]), int(quad[2, 0]); L = 260
# 사람 반사 구역(발 아래 거울상) 제외
n, lab, st, _ = cv2.connectedComponentsWithStats(ppl)
prefl = np.zeros((H, W), np.uint8)
for i in range(1, n):
    x, y, ww, hh, ar = st[i]
    if ar < 2000: continue
    comp = lab == i
    for cx in range(x, x+ww):
        col = np.where(comp[:, cx])[0]
        if len(col): f = col.max(); prefl[f:min(H, f + int(hh*0.7)), cx] = 1
prefl = cv2.dilate(prefl | ppl, np.ones((25, 25), np.uint8))
# 반사 원근: 바닥 yb+d 의 반사 = 판 yb-d/k (k<1, 카메라가 위에서 봄). k·a 를 옛 판 반사로 회귀.
src = slice(yb, yb+L); blur = lambda I: cv2.GaussianBlur(I, (0, 0), 4)
hpf = lambda I: blur(I) - cv2.GaussianBlur(I, (0, 0), 30)
fl = P[src]; dfl = hpf(fl).mean(-1)
okm = (prefl[src] == 0); okm[:, :x0] = False; okm[:, x1:] = False
dd = np.arange(L, dtype=np.float32)
def mirror(I, k):
    yy = np.clip(yb - 1 - dd / float(k), 0, H-1).astype(np.float32)
    mx, my = np.meshgrid(np.arange(W, dtype=np.float32), yy)
    return cv2.remap(I, mx, my, cv2.INTER_LINEAR)
best = None
for k in np.arange(0.70, 1.01, 0.02):
    X = hpf(mirror(old, k)).mean(-1)
    c = np.corrcoef(X[okm], dfl[okm])[0, 1]
    if best is None or c > best[0]: best = (c, k)
kc = best[1]
# 옛 반사는 AI 가 흐리게 그린 잔상(템플릿 일치 0.17)이라 빼기로 안 지워진다 → 옛 로고 반사 띠의 잔상 덩어리만 찾아 인페인트.
ylog = int(sys.argv[7]) if len(sys.argv) > 7 else 0                      # 옛 판 로고 줄 y (없으면 생략)
if ylog:
    yr = int(yb + (yb - ylog) * kc); b0, b1 = yr - 45, yr + 45
    band = out[b0:b1].astype(np.uint8)
    dif = np.abs(band.astype(np.float32) - cv2.medianBlur(band, 31).astype(np.float32)).max(-1)
    cand = (dif > 5).astype(np.uint8); cand[:, :x0] = 0; cand[:, x1:] = 0; cand[cv2.dilate(ppl, np.ones((13, 13), np.uint8))[b0:b1] > 0] = 0
    # 옛 판 로고 덩어리 위치를 거울로 옮긴 구역(넉넉히 팽창) 안의 튀는 픽셀만 — 줄눈과 붙어 있어도 로고만 잡힌다
    lg = P[ylog-40:ylog+40].astype(np.uint8)
    ld = (np.abs(lg.astype(np.float32) - cv2.medianBlur(lg, 31).astype(np.float32)).max(-1) > 25).astype(np.uint8)
    lmask = np.zeros((H, W), np.uint8); lmask[ylog-40:ylog+40] = ld; lmask[:, :x0] = 0; lmask[:, x1:] = 0
    lmask = cv2.dilate(lmask, np.ones((9, 9), np.uint8))
    yy2 = np.arange(b0, b1, dtype=np.float32); srcy = (yb - 1 - (yy2 - yb) / kc).astype(np.float32)
    mx2, my2 = np.meshgrid(np.arange(W, dtype=np.float32), srcy)
    zone_g = cv2.remap(lmask, mx2, my2, cv2.INTER_NEAREST)
    zone_g = cv2.dilate(zone_g, np.ones((15, 21), np.uint8))
    gm = (cand & zone_g); gm = cv2.dilate(gm, np.ones((5, 5), np.uint8))
    out[b0:b1] = cv2.inpaint(band, gm, 6, cv2.INPAINT_TELEA).astype(np.float32)
    print("ghost logos removed rows", b0, b1, "px", int(gm.sum()))
# 새 판 반사: 약하게(세기 0.16, 거리 감쇠 90px), 판 무늬 + 색만
sh = lambda I: cv2.GaussianBlur(I, (0, 0), 2.0)
av = (0.16 * np.exp(-dd / 90.0)).astype(np.float32)
mn, mo = mirror(P + delta, kc), mirror(old, kc)
rd = ((sh(mn) - cv2.GaussianBlur(mn, (0, 0), 25)) + (cv2.GaussianBlur(mn, (0, 0), 25) - cv2.GaussianBlur(mo, (0, 0), 25))) * av[:, None, None]
colm = np.zeros((L, W), np.float32); colm[:, x0:x1] = 1
colm = cv2.GaussianBlur(colm, (0, 0), 6) * cv2.GaussianBlur((prefl[src] == 0).astype(np.float32), (0, 0), 4)
out[src] += rd * colm[..., None]
out = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(out).save(sys.argv[4])
chg = np.abs(out.astype(np.float32) - P).max(-1) > 2
zone = cv2.dilate(board, np.ones((3, 3), np.uint8)).astype(bool); zone[yb:yb+L, x0-30:x1+30] = True
print("SWAP_OK", sys.argv[4], "changed outside zone px:", int((chg & ~zone).sum()))
