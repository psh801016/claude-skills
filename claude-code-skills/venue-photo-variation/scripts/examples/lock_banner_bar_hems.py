# 옥타 프레임 상하단 바미싱 현수막: 렌더 글자 잠금 + 옅은 천 명암(K배) + 위·아래 바 단(띠·박음선)·당김 결을 절차적으로 넣는다(생성 없음).
# 2026-11-18 환황해 홍보월 — "현수막 느낌 조금 줘봐" → 바 단 추가, 이어서 "바미싱 자리가 너무 도드라진다, 약하게" → 기본 세기 S=0.45 가 확정 수위.
# 사용: python lock_banner_bar_hems.py <AI판(렌더 정합)> <출력> <K=1.8> <S=0.45> [새시안렌더.png]  (작업 폴더에 render_white.png, mask.png)
# 2026-11-19 "좌측 현수막 바꼈다 반영해서 다시줘": 5번째 인자 = 옛 렌더에 정합한 새 시안. 천 명암·색은 옛 렌더↔AI판 짝에서 재고 글자·그림만 새 시안으로(재생성 없음).
# 현수막 '조금' — 렌더 글자 + AI 사진의 천 명암(잔결)을 k 배로, 위·아래 바 단 박음선을 옅게.
import sys, numpy as np, cv2
from PIL import Image
src, dst, K = sys.argv[1], sys.argv[2], float(sys.argv[3])
S = float(sys.argv[4]) if len(sys.argv) > 4 else 0.45   # 바 단 세기(1.0 = 2026-11-18 1차, 0.45 = 확정 수위)
c = np.asarray(Image.open(src).convert("RGB")).astype(np.float32); H,W = c.shape[:2]
r = np.asarray(Image.open("render_white.png")).astype(np.float32)
rn = np.asarray(Image.open(sys.argv[5]).convert("RGB")).astype(np.float32) if len(sys.argv) > 5 else r
al = (np.asarray(Image.open("mask.png"))>127)
hsv = cv2.cvtColor(r.astype(np.uint8), cv2.COLOR_RGB2HSV)
yel = (hsv[...,0]>20)&(hsv[...,0]<36)&(hsv[...,1]>170)&(hsv[...,2]>200)
cols = yel[450:950].mean(0) > 0.6; bar = np.zeros((H,W),bool); bar[:, cols] = True
bar = cv2.dilate(bar.astype(np.uint8), np.ones((1,9),np.uint8)).astype(bool)
n, lab, st, _ = cv2.connectedComponentsWithStats((al & ~bar).astype(np.uint8))
Y = lambda x: x @ np.array([0.299,0.587,0.114]); out = c.copy(); Yc, Yr = Y(c), Y(r)
def nblur(v, w, s):
    return cv2.GaussianBlur(v*w,(0,0),s)/np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3)
for i in np.argsort(-st[1:,4])[:3]+1:
    x,y,w,h,a = st[i]; m = (lab==i)
    if w > 900:
        g = np.median(Yc[m])/max(np.median(Yr[m]),1); new = np.clip(rn*g,0,255)
    else:
        nt = lambda Yi: np.abs(Yi-cv2.medianBlur(np.clip(Yi,0,255).astype(np.uint8),21).astype(np.float32)) < 8
        wgt = (m & nt(Yc) & nt(Yr)).astype(np.float32)
        ratio = lambda s: np.clip(nblur(Yc,wgt,s)/np.maximum(nblur(Yr,wgt,s),10),0.4,1.7)
        g_lo, g_hi = ratio(30), ratio(3.5)
        g = g_lo * (1 + K*(g_hi/g_lo - 1))                    # 천 잔결(고주파 명암)을 K 배
        cr = c[wgt>0].mean(0)/np.maximum(r[wgt>0].mean(0),1); cr = cr/(cr@np.array([0.299,0.587,0.114]))
        new = rn*g[...,None]*cr
        # 위·아래 바 단(납작한 직사각형 바가 든 단): 도톰한 띠 + 윗선 하이라이트 + 박음선 + 박음선 아래 옅은 그늘
        hem = 14; xs = slice(x+2, x+w-2); rng = np.random.default_rng(int(x))
        for top in (True, False):
            ya, yb = (y+1, y+1+hem) if top else (y+h-1-hem, y+h-1)
            new[ya:yb, xs] *= 1 + 0.035*S                                   # 바가 든 띠가 살짝 밝게 뜬다
            new[ya:ya+2, xs] *= 1 + 0.05*S; new[yb-2:yb, xs] *= 1 - 0.035*S        # 바 윗모서리 하이라이트 / 아랫모서리 그늘
            yl = yb if top else ya-2                                   # 박음선(면 쪽)
            new[yl:yl+2, xs] *= 1 - 0.14*S
            for d in range(1, 9):                                      # 박음선에서 면 쪽으로 옅은 그늘
                yy = yl+1+d if top else yl-d
                new[yy:yy+1, xs] *= 1 - 0.045*S*(1 - d/9)
            # 바가 당기며 생기는 옅은 세로 당김 결(단에서 110px 안에서 사라짐)
            n1 = cv2.GaussianBlur(rng.normal(0,1,(1,w)).astype(np.float32),(0,0),9)[0]; n1 /= (np.abs(n1).max()+1e-6)
            for d in range(0, 110):
                yy = yb+2+d if top else ya-3-d
                new[yy, x:x+w] *= (1 + 0.022*min(1.0, S+0.25)*n1*(1-d/110)**1.5)[:,None]
        new = np.clip(new,0,255)
    mm = cv2.GaussianBlur(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),0.8)[...,None]
    out = out*(1-mm) + new*mm
Image.fromarray(np.clip(out+0.5,0,255).astype(np.uint8)).save(dst)
