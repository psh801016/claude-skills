# 2026-11-18 환황해 홍보월 — "가운데 LED 인데 LED 발광 느낌이 안 남 / LED 같지도 않어". 렌더 픽셀로 잠근 LED 는 인쇄물처럼 배너보다 어둡게 남는다(측정: LED 112 < 배너 160).
# 사용: python led_emissive.py <판> <출력> [사람마스크] [P=4] [새화면.png] [새화면 하단y]  (작업 폴더에 mask.png·render_white.png; LED = 노란 기둥 사이 면, 장면마다 박스 지정 부분 확인)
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
gaps = sorted(np.split(xs, np.where(np.diff(xs) > 1)[0]+1), key=lambda g: g.mean())
# 2026-11-19 "LED 테두리 뭐냐고": 기둥 중심 ±8px 로 안쪽만 잡아 판의 옛 화면 가장자리(어두운 2~3px 줄)가 테두리처럼 남았다 → 기둥 안쪽 면·벽 밑선까지 꽉 채운다
x0 = int(gaps[1].max()) + 1; x1 = int(gaps[2].min())
ys = np.where(al[:, (x0+x1)//2])[0]; y0, y1 = ys.min(), ys.max()
fg = f.mean(2); wall = fg[y0-12:y0-6, x0:x1].mean()
while y0 > 0 and fg[y0-1, x0:x1].mean() < 0.85*wall: y0 -= 1      # 벽 밑의 어두운 옛 화면 윗줄까지 포함
print("LED box", x0, y0, x1, y1)
led = np.zeros((H,W), np.float32); led[y0:y1, x0:x1] = 1
ppl = (np.asarray(Image.open(sys.argv[3]).convert("L"))>127).astype(np.uint8) if len(sys.argv)>3 else np.zeros((H,W),np.uint8)
# 2026-11-19 "LED 사람 서 있는 거 주변 테두리 어떻게 할 건데 / 이따구로 합성할래": 사람 마스크를 7px 넓혀 보호했더니 그 고리에 옛 화면·발광 안 된 색이 남아 후광이 됐다.
#   → 사람 가장자리 2px(옛 화면 색이 섞인 띠)를 깎고 1px 로만 부드럽게 — 고리 없이 새 화면이 사람 윤곽에 바로 닿는다
pm = cv2.GaussianBlur(cv2.erode(ppl, np.ones((5,5),np.uint8)).astype(np.float32),(0,0),0.9)
if len(sys.argv) > 5:   # 2026-11-19 "LED 화면 이걸로 교체": 새 화면을 LED 칸에 꽉 채워(가운데 기준 잘라) 넣고, 앞에 선 사람은 그대로 둔다
    cy1 = int(sys.argv[6]) if len(sys.argv) > 6 else y1          # 화면 아래 인쇄 띠(슬로건) 등은 남긴다: 새 화면 하단 y
    c = Image.open(sys.argv[5]).convert("RGB"); bw, bh = x1-x0, cy1-y0
    s = max(bw/c.width, bh/c.height); c = c.resize((round(c.width*s), round(c.height*s)), Image.LANCZOS)
    l, t = (c.width-bw)//2, (c.height-bh)//2
    m = pm[y0:cy1, x0:x1, None]
    f[y0:cy1, x0:x1] = f[y0:cy1, x0:x1]*m + np.asarray(c.crop((l, t, l+bw, t+bh))).astype(np.float32)*(1-m)
x = f/255.0
# 1) 발광 톤: 흑 들뜸 + 밝기 커브 + 채도
x = 0.045 + 0.955*(1 - (1 - x)**1.9)
g = x @ np.array([0.299,0.587,0.114]); x = g[...,None] + (x - g[...,None])*1.30
# 2) LED 망점 = RGB 서브픽셀 줄무늬(2026-11-19 ASURA님 참고 이미지: 세로 R·G·B 줄이 번갈아, 가로로 아주 옅은 줄). 둥근 점·칸 양자화·모듈 격자 아님.
#    화면 해상도는 그대로 두고 무늬만 곱한다. P = 한 화소(R+G+B) 폭 px — 기본 3(서브픽셀 1px).
P = int(sys.argv[4]) if len(sys.argv) > 4 else 3
reg = x[y0:y1, x0:x1]; hh, ww = reg.shape[:2]
xx = np.arange(ww)[None, :]; yy = np.arange(hh)[:, None]
sub = ((xx % P) * 3 // P)                                            # 0=R 1=G 2=B 줄
mask = np.full((hh, ww, 3), 0.52, np.float32)                        # 참고 이미지: 제 색 246, 다른 색 ~129 → 0.52
for c in range(3): mask[..., c][np.broadcast_to(sub == c, (hh, ww))] = 1.0
mask *= (1 - 0.12*((yy % P) == P-1))[..., None]                      # 가로로 옅은 줄(참고 이미지 108~136 차)
mask /= mask.reshape(-1, 3).mean(0)                                  # 색·밝기 평균은 그대로
mix = float(sys.argv[7]) if len(sys.argv) > 7 else 0.6               # 무늬 세기(0=없음, 1=참고 이미지만큼)
reg2 = reg * (1 - mix + mix*mask)
x[y0:y1, x0:x1] = reg2
emis = np.clip(x,0,1)*255
w_led = (led*(1-pm))[...,None]
out = f*(1-w_led) + emis*w_led
# 3) 테두리 선은 그리지 않는다 — 2026-11-19 "테두리 그리고 왜 있는데" 로 반려(렌더에 없는 선을 만들지 않는다)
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
