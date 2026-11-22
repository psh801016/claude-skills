# 원통 데스크 띠: 렌더 띠를 AI 띠 윤곽(좌우 끝·위아래 곡선)에 열 단위로 펴서 통째 교체 — 호모그래피는 원통 끝에서 어긋나 삐져나옴(2026-11-19 토양 등록데스크)
import sys, numpy as np, cv2
from PIL import Image
cand, base, ppl_p, out = sys.argv[1:5]
xl_a, xr_a, top_a = map(float, sys.argv[5:8])          # AI 띠 좌·우 끝 x, 윗선 y
bot_pts = [tuple(map(float, p.split(','))) for p in sys.argv[8].split(';')]   # AI 띠 아랫선 점들 "x,y;..."
r = np.asarray(Image.open('render_white.png').convert('RGB')).astype(np.float32)
bm = (np.asarray(Image.open('bandmask.png')) > 0)
c = np.asarray(Image.open(cand).convert('RGB')).astype(np.float32); b = np.asarray(Image.open(base).convert('RGB')).astype(np.float32)
ppl = np.asarray(Image.open(ppl_p).convert('L')) > 127
H, W = bm.shape
cols = [x for x in range(W) if bm[820:940, x].mean() > 0.95]; xl_r, xr_r = cols[0], cols[-1]
xs = np.arange(xl_r, xr_r + 1); botr = np.array([np.where(bm[:, x])[0].max() for x in xs]); pr = np.polyfit(xs, botr, 2)
topr = np.median([np.where(bm[800:, x])[0].min() + 800 if bm[800:, x].any() else 767 for x in xs[20:-20]])
topr = float(np.median([np.where(bm[:, x])[0].min() for x in xs[40:-40]]))
pa = np.polyfit([p[0] for p in bot_pts], [p[1] for p in bot_pts], 2)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
xr_map = xl_r + (XX - xl_a) * (xr_r - xl_r) / (xr_a - xl_a)
bota = np.polyval(pa, XX); botr_m = np.polyval(pr, xr_map)
t = (YY - top_a) / (bota - top_a); yr_map = topr + t * (botr_m - topr)
rw = cv2.remap(r, xr_map, yr_map.astype(np.float32), cv2.INTER_CUBIC)
mw = cv2.remap(bm.astype(np.float32), xr_map, yr_map.astype(np.float32), cv2.INTER_LINEAR) > 0.5
# AI 띠 영역(좌우 끝·위아래) 안에서 렌더 띠가 덮지 못한 곳 = 렌더 띠 바깥 → AI 그대로
keep = mw & (t >= -0.01) & ~cv2.dilate(ppl.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
lr = cv2.cvtColor(np.clip(rw, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32); lc = cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
sel = cv2.erode(keep.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
for i in range(3):
    mr, sr = lr[..., i][sel].mean(), lr[..., i][sel].std(); m2, s2 = lc[..., i][sel].mean(), lc[..., i][sel].std()
    lr[..., i] = (lr[..., i] - mr) * (s2 / sr) + m2 if i == 0 else lr[..., i] - mr + m2
ys, xs2 = np.where(sel); u, v = xs2 / W, ys / H; A = np.c_[np.ones_like(u), u, v, u*u, v*v, u*v]
lb = cv2.GaussianBlur(lc[..., 0], (0, 0), 6); rb = cv2.GaussianBlur(lr[..., 0], (0, 0), 6)
co = np.linalg.lstsq(A, (lb - rb)[ys, xs2], rcond=None)[0]; U, V = XX / W, YY / H
lr[..., 0] += co[0] + co[1]*U + co[2]*V + co[3]*U*U + co[4]*V*V + co[5]*U*V
new = cv2.cvtColor(np.clip(lr, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
a = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 1.0)[..., None]
res = b * (1 - a) + new * a
Image.fromarray(np.clip(res + 0.5, 0, 255).astype(np.uint8)).save(out); print('BAND_STRIP_OK', out, 'render x', xl_r, xr_r, 'top', topr)
