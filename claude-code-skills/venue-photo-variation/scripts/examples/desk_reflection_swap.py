# 예시(2026-11-24 환황해 등록데스크): 판 로고 교체 뒤 유광 바닥의 실제 거울 반사도 교체. 밑선 점(pts)·x 범위·k 는 장면마다 실측해 바꾼다.
# k(반사 깊이/판 높이)는 반사 글자 띠에서 격자 탐색(k 0.8~1.5 × 가로 이동)으로 — 이 장면 1.12(1보다 큼). 옛 반사는 거울상보다 흐려서 빼기만 하면 흰 고리가 남는다
#  → 옛 로고 반사 덩어리만 인페인트(줄눈 보존) + 새 판 거울상 고주파 x A(0.22).
# 입력: photo.png, out_f.npy(판 교체 결과 float), people.png  출력: rd_out2.png
# 데스크 앞판 반사 교체: 판에서 바뀐 픽셀을 거울(k=1.12, 밑선 기준) 위치로 옮긴 구역만 인페인트 → 새 판 거울상 고주파 × a 를 더한다.
import numpy as np, cv2
from PIL import Image
P = np.asarray(Image.open('photo.png').convert('RGB')).astype(np.float32); Hh, Ww = P.shape[:2]
O = np.load('out_f.npy'); ppl = (np.asarray(Image.open('people.png').convert('L')) > 127).astype(np.uint8)
pts = np.array([[1150,1654],[1550,1690],[1950,1728],[2470,1774],[2950,1819]], float); a1, b1 = np.polyfit(pts[:, 0], pts[:, 1], 1)
K, A = 1.12, 0.22
X = np.tile(np.arange(Ww, dtype=np.float32), (Hh, 1)); Yg = np.tile(np.arange(Hh, dtype=np.float32)[:, None], (1, Ww))
yb = a1 * X + b1
below = (Yg > yb + 2) & (Yg < yb + 330) & (X > 740) & (X < 1960)
sy = np.where(below, yb - (Yg - yb) / K, -10).astype(np.float32)          # 바닥 픽셀의 원천 판 y
mir = lambda I: cv2.remap(I, X, sy, cv2.INTER_LINEAR, borderValue=0)
chg = (np.abs(O - P).max(-1) > 12).astype(np.uint8); chg[ppl > 0] = 0; chg[:1400] = 0
zone = (mir(cv2.dilate(chg, np.ones((7, 7), np.uint8)).astype(np.float32)) > 0.3) & below
# 사람·사람 반사 제외
n, lab, st, _ = cv2.connectedComponentsWithStats(ppl); prefl = ppl.copy()
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < 2000: continue
    comp = lab == i
    for cx in range(x, x + w):
        c = np.where(comp[:, cx])[0]
        if len(c): f = c.max(); prefl[f:min(Hh, f + int(h * 0.8)), cx] = 1
prefl = cv2.dilate(prefl, np.ones((15, 15), np.uint8)) > 0
zone = cv2.dilate(zone.astype(np.uint8), np.ones((9, 9), np.uint8)) & ~prefl
old = cv2.inpaint(P.astype(np.uint8), cv2.dilate(ppl, np.ones((7, 7), np.uint8)), 9, cv2.INPAINT_TELEA).astype(np.float32)
def ink(I):
    hsv = cv2.cvtColor(np.clip(I, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV); Yv = I @ [.299, .587, .114]
    return ((Yv < 170) | (hsv[..., 1] > 90)).astype(np.uint8)
big = (np.abs(O - P).max(-1) > 40).astype(np.uint8); big[ppl > 0] = 0; big[:1400] = 0
mz = lambda m, r: (mir(cv2.dilate(m, np.ones((r, r), np.uint8)).astype(np.float32)) > 0.3) & below & ~prefl
z_old = mz(ink(old) & cv2.dilate(big, np.ones((5, 5), np.uint8)), 9)
z_new = mz(ink(O) & cv2.dilate(big, np.ones((5, 5), np.uint8)), 13)
# 1) 옛 로고 반사 덩어리만 인페인트 (줄눈은 길어서 덩어리 조건 밖)
fl = np.clip(O, 0, 255).astype(np.uint8)
dif = np.abs(fl.astype(np.float32) - cv2.medianBlur(fl, 31).astype(np.float32)).max(-1)
gm = ((dif > 4) & z_old).astype(np.uint8); gm = cv2.dilate(gm, np.ones((5, 5), np.uint8))
clean = cv2.inpaint(fl, gm, 6, cv2.INPAINT_TELEA).astype(np.float32)
# 2) 새 로고 반사: 거울상 고주파 × A
hp = lambda I: cv2.GaussianBlur(I, (0, 0), 2.0) - cv2.GaussianBlur(I, (0, 0), 25)
d = np.clip(Yg - yb, 0, 330); fall = A * np.exp(-d / 400.0)
zf = cv2.GaussianBlur(z_new.astype(np.float32), (0, 0), 4)
out = clean + hp(mir(O)) * (fall * zf)[..., None]
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save('rd_out2.png'); print('REFL2_OK ghost px', int(gm.sum()), 'new zone px', int(z_new.sum()))
