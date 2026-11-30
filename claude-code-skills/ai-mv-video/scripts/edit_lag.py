# 편집본 전체에서 립싱크 구간만 모아 입벌림-보컬RMS 시차 측정: python edit_lag.py 편집.mp4 보컬.wav 시작초 "s,e;s,e..."
import sys, subprocess, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp
vid, voc, t0, segs = sys.argv[1], sys.argv[2], float(sys.argv[3]), [tuple(map(float,x.split(','))) for x in sys.argv[4].split(';')]
cap=cv2.VideoCapture(vid); fps=cap.get(5); mo=[]
while True:
    ok,f=cap.read()
    if not ok: break
    r=LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: mo.append(np.nan); continue
    p=r.face_landmarks[0]; mo.append(abs(p[14].y-p[13].y)/abs(p[152].y-p[10].y))
mo=np.array(mo); n=len(mo)
pcm=subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t",str(n/fps+1),"-i",voc,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
a=np.frombuffer(pcm,np.int16).astype(float); hop=16000/fps
rms=np.array([np.sqrt(np.mean(a[int(i*hop):int((i+1)*hop)]**2)+1e-9) for i in range(n)])
for name,sel in [("all",segs)]+[(f"{s}",[ (s,e) ]) for s,e in segs]:
    res=[]
    for lag in range(-10,11):  # +lag: 입이 소리보다 늦음
        xs=[];ys=[]
        for s,e in sel:
            for i in range(int(s*fps)+3,int(e*fps)-3):
                j=i+lag
                if 0<=j<n and not np.isnan(mo[j]): xs.append(mo[j]); ys.append(rms[i])
        if len(xs)>8: res.append((round(np.corrcoef(xs,ys)[0,1],2),lag))
    res.sort(reverse=True); z=[r for r in res if r[1]==0]
    print(name, "lag0", z, "best", res[:3])
