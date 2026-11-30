# 사람이 손에 든 물건(책자·폰·가방)이 사람 마스크에서 빠지면 판 복원이 그 위를 덮어 흐린 유령이 된다(2026-11-22 "여기 블러처럼 된 거 뭐냐").
# 사람 둘레(60px) 안에서 AI 사진과 복원본이 크게 다른 덩어리를 손에 든 물건으로 보고 AI 픽셀로 되돌린다.
import sys, numpy as np, cv2
from PIL import Image
ai=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
lk=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(np.float32)
ppl=(np.asarray(Image.open(sys.argv[3]).convert('L'))>127).astype(np.uint8)
near=cv2.dilate(ppl,np.ones((121,121),np.uint8))>0
d=np.abs(cv2.GaussianBlur(ai,(0,0),2)-cv2.GaussianBlur(lk,(0,0),2)).max(2)
m=((d>18)&near).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m)
keep=np.zeros_like(m)
for i in range(1,n):
    comp=(lab==i).astype(np.uint8)
    if st[i,4]>150 and (cv2.dilate(comp,np.ones((7,7),np.uint8))&ppl).any(): keep|=comp   # 사람에 붙은 덩어리만
keep=cv2.dilate(keep,np.ones((7,7),np.uint8))
a=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.5)[...,None]
Image.fromarray(np.clip(lk*(1-a)+ai*a+.5,0,255).astype(np.uint8)).save(sys.argv[4])
print('HELD_OK px',int(keep.sum()), [tuple(st[i,:4]) for i in range(1,n) if st[i,4]>150][:8])
