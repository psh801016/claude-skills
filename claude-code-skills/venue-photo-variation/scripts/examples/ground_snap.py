# 무대 판·데크 밑단을 실사(AI) 바닥 접지선까지 내린다 — 렌더 밑단과 AI 판 밑단이 4~12px 어긋나 판 밑에 밝은 띠·두 겹 밑선이 생겨 떠 보였다
# (2026-11-19 "아 왜 이래 진짜", 바깥 백월 밑단). 열마다: 렌더 물체 최하단 rb → AI 사진에서 바닥이 시작되는 y(밝기 급상승) 까지 판 밑단 행을 늘이고 접지 그림자.
import numpy as np, cv2, sys
from PIL import Image
f=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
ai=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(np.float32)
st=np.asarray(Image.open('stagemask.png'))>127
skip=[(600,690),(715,805),(1735,1830),(1855,1945)]          # 무빙라이트 열은 그대로
lum=ai.mean(2); out=f.copy(); H,W=st.shape; n=0
for x in range(W):
    if any(a<=x<=b for a,b in skip) or not st[600:900,x].any(): continue
    rb=int(np.where(st[600:900,x])[0].max()+600)
    ref=lum[rb-6:rb-1,x].mean()
    yf=None
    for y in range(rb+1,min(rb+26,H)):
        if lum[y,x]>ref+22 and lum[y:y+3,x].min()>ref+15: yf=y; break
    if yf is None or yf-rb<2: continue
    src=f[rb-6,x]                                          # 렌더 밑단 1~3px 의 밝은 모서리선은 덮는다
    for y in range(rb-3,yf): out[y,x]=src*(1-0.25*max(y-rb,0)/(yf-rb))
    for y in range(yf,min(yf+8,H)): out[y,x]*=0.6+0.4*(y-yf)/8
    n+=1
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save(sys.argv[3]); print('GROUND_SNAP_OK cols',n)
