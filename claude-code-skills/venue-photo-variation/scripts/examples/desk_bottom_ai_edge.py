# 데스크 앞판 밑단 = AI 사진의 밑단(이음 없는 한 줄)을 그대로 쓴다. 렌더 잠금은 밑단 50px 위까지만.
# 사고: 렌더 밑선으로 맞추려다 판 밑에 회색 띠·계단이 생겼다(2026-11-22 "하단부 합성이 이상하다고") — AI 밑단은 원래 깨끗했다.
import numpy as np, cv2
from PIL import Image
L=np.asarray(Image.open('gen/c/c_lock.png').convert('RGB')).astype(np.float32)
A=np.asarray(Image.open('gen/c/c_al.png').convert('RGB')).astype(np.float32)
ppl=cv2.dilate((np.asarray(Image.open('gen/c/ppl3.png').convert('L'))>127).astype(np.uint8),np.ones((21,21),np.uint8))>0
g=cv2.GaussianBlur(cv2.cvtColor(A.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(float),(0,0),1.5)
fl=lambda x:964+0.1107*(x-240)
xs=[];ys=[]
for x in range(260,2170,4):
    y0=int(fl(x)-70); y1=int(fl(x)+40); d=np.diff(g[y0:y1,x])
    if not ppl[y0:y1,x].any() and d.min()<-8: xs.append(x); ys.append(y0+int(np.argmin(d)))
xs=np.array(xs); ys=np.array(ys)
p=np.polyfit(xs,ys,1)
for _ in range(3):
    r=np.abs(ys-np.polyval(p,xs)); keep=r<np.percentile(r,70)+2; p=np.polyfit(xs[keep],ys[keep],1)
print('AI 밑단 직선', p.round(4), '잔차', np.abs(ys[keep]-np.polyval(p,xs[keep])).mean().round(2))
H,W=L.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; edge=np.polyval(p,xx)
w=np.clip((yy-(edge-55))/25,0,1)            # 밑단 55px 위부터 AI 로 넘어감
w[(xx<240)|(xx>2200)]=0
out=L*(1-w[...,None])+A*w[...,None]
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save('gen/c/c_lock2.png'); print('DESK_BOTTOM_OK')
