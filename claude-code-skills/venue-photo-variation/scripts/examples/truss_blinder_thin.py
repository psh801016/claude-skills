# 트러스 블라인더(사각 조명) 절반 이하로 — 7칸 중 1·3·5칸만 남김(2026-11-23 "좌우 LED 너무 많다, 절반 이하로")
import sys, numpy as np, cv2
from PIL import Image
f=np.asarray(Image.open(sys.argv[1]).convert('RGB')).copy()
face=cv2.dilate((np.asarray(Image.open('facemask.png'))>127).astype(np.uint8),np.ones((5,5),np.uint8))
mn=f.min(2).astype(np.int32); m=np.zeros(mn.shape,np.uint8)
for x0,x1 in ((576,664),(1935,2026)):
    for y0,y1 in ((675,700),(739,764),(801,828),(834,864)):
        m[y0:y1,x0:x1]=(mn[y0:y1,x0:x1]>95)
m&=(1-face)
m=cv2.dilate(m,np.ones((7,7),np.uint8))&(1-face)
# 칸의 어두운 패널 색(램프 사이 하위 25%)으로 채움 — 인페인트는 배너 파랑을 끌어와 반려
out=f.astype(np.float32); rng=np.random.default_rng(0)
for x0,x1 in ((576,664),(1935,2026)):
    for y0,y1 in ((675,700),(739,764),(801,828),(834,864)):
        reg=out[y0:y1,x0:x1]; mm=m[y0:y1,x0:x1]>0; ok=(face[y0:y1,x0:x1]==0)&~mm
        if ok.sum()<10: ok=face[y0:y1,x0:x1]==0
        col=np.percentile(reg,12,axis=0)[None]
        fill=np.repeat(col,reg.shape[0],0)*(0.92+0.08*np.linspace(0,1,reg.shape[0])[:,None,None])+rng.normal(0,1.5,reg.shape)
        a=cv2.GaussianBlur(mm.astype(np.float32),(0,0),0.8)[...,None]
        out[y0:y1,x0:x1]=reg*(1-a)+fill*a
out=np.clip(out+.5,0,255).astype(np.uint8)
Image.fromarray(out).save(sys.argv[2]); print('DECLUTTER_OK px',int(m.sum()))


