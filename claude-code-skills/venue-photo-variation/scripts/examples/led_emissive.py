# 2026-11-18 환황해 홍보월 — "가운데 LED 인데 LED 발광 느낌이 안 남 / LED 같지도 않어". 렌더 픽셀로 잠근 LED 는 인쇄물처럼 배너보다 어둡게 남는다(측정: LED 112 < 배너 160).
# 사용: python led_emissive.py <판> <출력> [사람마스크]  (작업 폴더에 mask.png·render_white.png; LED = 노란 기둥 사이 면, 장면마다 박스 지정 부분 확인)
# 2026-11-18 2차 정정 — "LED 저런 표현이 아닌데, LED 망점 같은 표현, 판을 나누는 게 아니라": 모듈 격자·모듈별 밝기차 삭제 → 화면 전체를 작은 발광 점(칸마다 한 색, 점 사이 어둡게)으로. 점 간격 4px 기본(5번째 인자).
# LED 면을 발광 화면처럼: 밝기·채도 올림(배너보다 밝게), 흑 들뜸, LED 망점(발광 점), 블룸·주변 빛 번짐, 유광 바닥 반사. 사람은 건드리지 않는다.
import sys, numpy as np, cv2
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
f = np.asarray(Image.open(src).convert("RGB")).astype(np.float32); H,W = f.shape[:2]
al = np.asarray(Image.open("mask.png"))>127
n, lab, st, _ = cv2.connectedComponentsWithStats(al.astype(np.uint8))
r = np.asarray(Image.open("render_white.png").convert("RGB")).astype(int)
hsv = cv2.cvtColor(r.astype(np.uint8), cv2.COLOR_RGB2HSV)
yel = (hsv[...,0]>20)&(hsv[...,0]<36)&(hsv[...,1]>170)&(hsv[...,2]>200)
cols = yel[450:950].mean(0) > 0.6; xs = np.where(cols)[0]
# LED = 가운데 두 노란 기둥 사이
gaps = np.split(xs, np.where(np.diff(xs) > 1)[0]+1); centers = sorted(int(g.mean()) for g in gaps)
x0 = centers[1] + 8; x1 = centers[2] - 8
ys = np.where(al[:, (x0+x1)//2])[0]; y0, y1 = ys.min()+1, ys.max()
print("LED box", x0, y0, x1, y1)
led = np.zeros((H,W), np.float32); led[y0:y1, x0:x1] = 1
ppl = (np.asarray(Image.open(sys.argv[3]).convert("L"))>127).astype(np.uint8) if len(sys.argv)>3 else np.zeros((H,W),np.uint8)
pm = cv2.GaussianBlur(cv2.dilate(ppl, np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.5)
x = f/255.0
# 1) 발광 톤: 흑 들뜸 + 밝기 커브 + 채도
x = 0.045 + 0.955*(1 - (1 - x)**1.9)
g = x @ np.array([0.299,0.587,0.114]); x = g[...,None] + (x - g[...,None])*1.30
# 2) LED 망점: 판 나누기(모듈 격자) 없이, 화면 전체를 작은 발광 점(픽셀)으로 — 칸마다 한 색, 점 사이는 어둡게(스크린도어)
P = int(sys.argv[4]) if len(sys.argv) > 4 else 4                  # 점 간격(px)
reg = x[y0:y1, x0:x1]
hh, ww = reg.shape[:2]; gh, gw = hh//P + 1, ww//P + 1
cell = cv2.resize(cv2.resize(reg, (gw, gh), interpolation=cv2.INTER_AREA), (gw*P, gh*P), interpolation=cv2.INTER_NEAREST)[:hh, :ww]
yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
cx = (xx % P) - (P-1)/2; cy = (yy % P) - (P-1)/2
dot = np.exp(-(cx**2 + cy**2) / (2*(0.42*P)**2))                    # 둥근 발광 점
dot = dot / dot.mean()
mix = 0.55                                                          # 망점 세기(0=없음, 1=점만)
reg2 = cell * (1 - mix + mix*dot)[...,None]
reg2 = 0.78*reg2 + 0.22*cv2.GaussianBlur(reg2, (0,0), 1.2)           # 점이 살짝 번져 빛나는 느낌
x[y0:y1, x0:x1] = reg2
emis = np.clip(x,0,1)*255
w_led = (led*(1-pm))[...,None]
out = f*(1-w_led) + emis*w_led
# 3) 테두리(캐비닛 가장자리) 얇은 어두운 선
edge = np.zeros((H,W),np.float32); cv2.rectangle(edge,(x0,y0),(x1-1,y1-1),1,2)
out = out*(1-0.35*(edge*(1-pm))[...,None])
# 4) 블룸·주변 빛 번짐(LED 밖으로)
src_led = emis*led[...,None]
bloom = cv2.GaussianBlur(src_led,(0,0),30)*0.30 + cv2.GaussianBlur(src_led,(0,0),7)*0.10
outside = (1-led)[...,None]*(1-pm[...,None])
out = out + bloom*outside
# 5) 유광 바닥 반사(LED 아래로 뒤집어, 세로로 번지고 감쇠)
fy = 993; hgt = y1-y0
refl = np.zeros_like(out)
seg = emis[y0:y1, x0:x1][::-1]
L = min(hgt, H-fy)
refl[fy:fy+L, x0:x1] = seg[:L]
refl = cv2.GaussianBlur(refl, (0,0), sigmaX=5, sigmaY=18)
fall = np.zeros((H,1),np.float32); yy = np.arange(H)
fall[fy:,0] = np.clip(1 - (yy[fy:]-fy)/320.0, 0, 1)**1.6
k = (0.42*fall)[...,None]*(1-pm[...,None])
out = 255 - (255-out)*(1 - k*refl/255.0)
Image.fromarray(np.clip(out+0.5,0,255).astype(np.uint8)).save(dst)
