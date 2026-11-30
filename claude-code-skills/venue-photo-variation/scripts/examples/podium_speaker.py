# 무대 가운데 포디움 + 장관(투명 PNG) — 키 1.75m = LED 4m(251px) 축척, 데크 윗면 발 접지, 무대 조명 톤
import sys, numpy as np, cv2
from PIL import Image, ImageFilter
base=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); H,W=base.shape[:2]
p=Image.open('x3d/인사말씀_장관전신_포디움(투명).png').convert('RGBA')
a0=np.asarray(p)[...,3]; ys=np.where(a0.max(1)>20)[0]; xs=np.where(a0.max(0)>20)[0]; p=p.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
PXM=251/4.0*1.03; Hpx=int(round(1.75*PXM)); s=Hpx/p.size[1]; w=max(1,int(round(p.size[0]*s)))
p=p.resize((w,Hpx),Image.LANCZOS); P=np.asarray(p).astype(np.float32); rgb=P[...,:3]; al=P[...,3:]/255
cx,fy=1297,814; x0=cx-w//2; y0=fy-Hpx
# 톤: 무대 밝기에 맞춤(스튜디오 회색 → 약간 어둡게·푸른 기), 뒤 LED 파란 테두리광
lum=rgb.mean(2,keepdims=True); rgb=rgb*0.78+np.array([-6,0,10],np.float32); rgb=np.clip(rgb,0,255)
edge=np.clip(al[...,0]-cv2.erode(al[...,0],np.ones((3,3),np.uint8)),0,1)[...,None]
rgb=rgb*(1-0.5*edge)+np.array([120,170,255],np.float32)*0.5*edge
out=base.copy()
# 접지 그림자(데크 윗면, 납작한 타원)
sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(cx,fy),(int(w*0.55),3),0,0,360,1,-1); sh=cv2.GaussianBlur(sh,(0,0),2.0)
out*= (1-0.55*sh)[...,None]
reg=out[y0:fy,x0:x0+w]; out[y0:fy,x0:x0+w]=reg*(1-al)+rgb*al
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save(sys.argv[2]); print('PODIUM_OK',w,Hpx,(x0,y0))
