# 컷 경계 앞 0.5초 움직임이 컷 중간보다 크게 줄면 '끝에서 멈춤' 표시
import cv2, numpy as np, sys
cap=cv2.VideoCapture(sys.argv[1]); prev=None; m=[]
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(160,90)),cv2.COLOR_BGR2GRAY).astype(float)
    m.append(0 if prev is None else np.mean(np.abs(g-prev))); prev=g
m=np.array(m); cuts=[i for i in range(1,len(m)) if m[i]>25]
cuts=[0]+cuts+[len(m)]
for a,b in zip(cuts[:-1],cuts[1:]):
    if b-a<20: continue
    mid=np.median(m[a+3:b-12]) if b-a>20 else 0; end=np.median(m[b-12:b-1])
    flag="  <- 끝에서 멈춤" if mid>0.4 and end<mid*0.4 else ""
    print(f"{a/24:6.2f}-{b/24:6.2f}  중간 {mid:.2f}  끝 {end:.2f}{flag}")
