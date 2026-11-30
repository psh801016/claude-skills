# 렌더 LED(무대LED_메인 맵이 곡면에 입혀진 것) ↔ 맵 좌표 대응을 SIFT 로 풀어 인사말씀 맵으로 교체
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=np.asarray(Image.open('render.png')).astype(np.float32); H,W=R.shape[:2]
s=0.25
Mm=np.asarray(Image.open('x3d/무대LED_메인.png').convert('RGB').resize((int(8440*s),int(2000*s)),Image.LANCZOS))
g1=cv2.cvtColor(np.clip(R[...,:3],0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY); g2=cv2.cvtColor(Mm,cv2.COLOR_RGB2GRAY)
roi=np.zeros_like(g1); roi[555:815,805:1790]=255
sf=cv2.SIFT_create(6000); k1,d1=sf.detectAndCompute(g1,roi); k2,d2=sf.detectAndCompute(g2,None)
mt=[m for m,n in cv2.BFMatcher().knnMatch(d1,d2,k=2) if m.distance<0.75*n.distance]
P=np.float32([k1[m.queryIdx].pt for m in mt]); Q=np.float32([k2[m.trainIdx].pt for m in mt])/s
print('matches',len(mt))
def feats(x,y):
    x=(x-1300)/500; y=(y-690)/130
    return np.stack([np.ones_like(x),x,y,x*x,x*y,y*y,x**3,x*x*y,x**4],1)
keep=np.ones(len(P),bool)
for it in range(5):
    A=feats(P[keep,0],P[keep,1]); cu=np.linalg.lstsq(A,Q[keep,0],rcond=None)[0]; cv_=np.linalg.lstsq(A,Q[keep,1],rcond=None)[0]
    Af=feats(P[:,0],P[:,1]); e=np.hypot(Af@cu-Q[:,0],Af@cv_-Q[:,1]); keep=e<max(np.percentile(e[keep],80),15)
print('kept',keep.sum(),'median err(map px)',np.median(e[keep]).round(1))
np.save('ledmap_coef.npy',np.stack([cu,cv_]))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
F=feats(xx.ravel(),yy.ravel()); U=(F@cu).reshape(H,W).astype(np.float32); V=(F@cv_).reshape(H,W).astype(np.float32)
led=(U>=0)&(U<8440)&(V>=0)&(V<2000)&(R[...,3]>127)
led&=(yy>=550)&(yy<=815)&(xx>=805)&(xx<=1790)
Image.fromarray(led.astype(np.uint8)*255).save('ledmask_uv.png')
def sample(path):
    m=np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    return cv2.remap(m,U,V,cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# 검산: 메인 맵을 다시 입혀 렌더와 비교
chk=sample('x3d/무대LED_메인.png'); d=np.abs(chk-R[...,:3]).mean(2)[led]; print('메인 재투영 평균차',d.mean().round(1))
# 맵→렌더 톤(채널별 2차식, 같은 자리 화소로 적합)
def tone(x):
    o=np.empty_like(x)
    for c in range(3):
        a=chk[...,c][led]; b=R[...,c][led]; p=np.polyfit(a,b,2); o[...,c]=np.polyval(p,x[...,c])
    return np.clip(o,0,255)
print('톤 적합 후 메인 평균차',np.abs(tone(chk)-R[...,:3]).mean(2)[led].mean().round(1))
raw=sample('x3d/무대LED_인사말씀.png'); new=0.55*raw+0.45*tone(raw); rC=R.copy(); rC[...,:3][led]=new[led]
Image.fromarray(np.clip(rC+.5,0,255).astype(np.uint8)).save('render_C.png')
Image.fromarray(np.clip(chk,0,255).astype(np.uint8)).crop((790,540,1810,830)).save('chk_main.png')
Image.fromarray(np.clip(rC[...,:3],0,255).astype(np.uint8)).crop((790,540,1810,830)).save('chk_C.png')
print('LEDMAP_OK')


