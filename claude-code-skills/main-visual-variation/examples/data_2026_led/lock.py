# 아웃페인팅 결과 위에 원본 LED 사진 픽셀을 그대로 덮는다(포즈 1픽셀도 안 바뀌게). 2026-11-23 "led 화면이랑 틀리게 포즈잡고".
# 사용: python lock.py 원본.png 아웃페인팅.png 출력.png   → LOCK_OK <출력> <크기> 맞춤점수
import sys, cv2, numpy as np
from PIL import Image
src=np.array(Image.open(sys.argv[1]).convert("RGB")); gen=np.array(Image.open(sys.argv[2]).convert("RGB"))
H,W=src.shape[:2]; best=None
q=4; gs=cv2.resize(gen,(gen.shape[1]//q,gen.shape[0]//q),interpolation=cv2.INTER_AREA)  # 빠르게: 1/4 로 찾고
for wpx in range(int(gs.shape[1]*0.80), gs.shape[1]+1):
    s=wpx/W; t=cv2.resize(src,(wpx,max(1,int(H*s))),interpolation=cv2.INTER_AREA)
    if t.shape[0]>gs.shape[0] or t.shape[1]>gs.shape[1]: continue
    r=cv2.matchTemplate(gs,t,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
    if not best or mv>best[0]: best=(mv,s*q,(ml[0]*q,ml[1]*q))
mv,s,(x,y)=best
k=1/s; big=cv2.resize(gen,(int(gen.shape[1]*k),int(gen.shape[0]*k)),interpolation=cv2.INTER_LANCZOS4)
X,Y=int(round(x*k)),int(round(y*k)); out=big.copy()
h=min(H,out.shape[0]-Y); w=min(W,out.shape[1]-X)
a=np.ones((h,w,1),np.float32); f=min(80,h//6); a[h-f:,:,0]=np.linspace(1,0,f)[:,None]  # 아래 가장자리만 부드럽게
out[Y:Y+h,X:X+w]=(src[:h,:w]*a+out[Y:Y+h,X:X+w]*(1-a)).astype(np.uint8)
Image.fromarray(out).save(sys.argv[3]); print("LOCK_OK",sys.argv[3],out.shape[1],"x",out.shape[0],"맞춤점수",round(float(mv),3),"원본위치",X,Y)
