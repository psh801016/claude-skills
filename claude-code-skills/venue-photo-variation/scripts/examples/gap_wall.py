# 측면 백월 밑~바닥 사이 뚫린 공간(무대 뒤 빈 곳)을 검은 무광 가림벽으로 막는다 — 2026-11-19 "공간 뜨는데 벽으로 막던가 해"
import numpy as np, cv2, sys
from PIL import Image
f=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); H,W=f.shape[:2]
st=(np.asarray(Image.open('stagemask.png'))>127)
reg=np.zeros((H,W),bool)
for x0,x1 in ((560,1010),(1530,1995)): reg[766:866,x0:x1]=True
reg&=~cv2.dilate(st.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool) | (np.arange(H)[:,None]<0)
reg=reg&~st
glow=cv2.GaussianBlur(f,(0,0),30)
base=np.array([30,25,28],np.float32)
yy=np.arange(H)[:,None,None]; g=np.clip((yy-766)/100,0,1)
wall=base+np.clip(glow-base,0,None)*(0.25+0.35*g)          # 바닥 쪽으로 LED·바닥 빛이 조금 묻음
rng=np.random.default_rng(1); wall+=rng.normal(0,1.6,wall.shape)
a=cv2.GaussianBlur(reg.astype(np.float32),(0,0),1.2)[...,None]*(~st)[...,None]
out=f*(1-a)+wall*a
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save(sys.argv[2]); print('GAP_OK')
