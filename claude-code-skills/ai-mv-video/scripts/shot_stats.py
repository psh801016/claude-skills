# 컷 감지(히스토그램 차) → 컷 수·평균/중앙 컷 길이·2초 이하 비율·움직임
import cv2, numpy as np, sys
for v in sys.argv[1:]:
    cap=cv2.VideoCapture(v); fps=cap.get(5) or 24; prev=None; ph=None; cuts=[0]; i=0; mot=[]
    step=max(1,int(round(fps/12)))
    while True:
        ok=cap.grab()
        if not ok: break
        if i%step==0:
            ok,f=cap.retrieve(); g=cv2.cvtColor(cv2.resize(f,(160,90)),cv2.COLOR_BGR2HSV)
            h=cv2.calcHist([g],[0,1],None,[16,8],[0,180,0,256]); cv2.normalize(h,h)
            gr=g[:,:,2].astype(float)
            if ph is not None:
                d=cv2.compareHist(ph,h,cv2.HISTCMP_BHATTACHARYYA)
                if d>0.35 and (i-cuts[-1])/fps>0.3: cuts.append(i)
                mot.append(np.mean(np.abs(gr-prev)))
            ph=h; prev=gr
        i+=1
    cuts.append(i); L=np.diff(cuts)/fps
    print(f"{v.split('/')[-1][:30]:30s} 길이 {i/fps:6.1f}s 컷 {len(L):3d} 평균 {L.mean():.2f}s 중앙 {np.median(L):.2f}s 2초이하 {np.mean(L<=2)*100:3.0f}% 4초이상 {np.mean(L>=4)*100:3.0f}% 움직임 {np.mean(mot):.1f}")
