# 사용: python finish2.py <AI후보> <출력> — 글자·그래픽 면(LED·세로배너)만 렌더 픽셀 × AI 저주파 색·빛, 나머지 무대 구조는 AI 사진 그대로
import sys,numpy as np,cv2
from PIL import Image
comp=np.asarray(Image.open('comp.png').convert('RGB')); ai0=np.asarray(Image.open(sys.argv[1]).convert('RGB'))
o=cv2.ORB_create(6000); k1,d1=o.detectAndCompute(cv2.cvtColor(comp,6),None); k2,d2=o.detectAndCompute(cv2.cvtColor(ai0,6),None)
m=cv2.BFMatcher(cv2.NORM_HAMMING,True).match(d1,d2)
a=np.float32([k1[x.queryIdx].pt for x in m]); b=np.float32([k2[x.trainIdx].pt for x in m])
M,inl=cv2.estimateAffinePartial2D(b,a,ransacReprojThreshold=2); print('ALIGN inl',int(inl.sum()))
ai=cv2.warpAffine(ai0,M,(2560,1440),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
Ra=np.asarray(Image.open('render.png')).astype(np.float32); r=Ra[...,:3]; al=Ra[...,3]>200
hsv=cv2.cvtColor(r.astype(np.uint8),cv2.COLOR_RGB2HSV)
blue=al&(hsv[...,0]>85)&(hsv[...,0]<135)&(hsv[...,1]>90)&(hsv[...,2]>90)
# 면 = 파란 화소 덩어리의 외접 사각형(LED 는 곡면이라 열마다 위·아래 끝)
n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(blue.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)))
face=np.zeros(al.shape,np.uint8)
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar<4000: continue
    sub=(lab[y:y+h,x:x+w]==i)
    for c in range(w):
        ys=np.where(sub[:,c])[0]
        if len(ys): face[y+ys.min():y+ys.max()+1,x+c]=1
    print('face',x,y,w,h)
face&=al.astype(np.uint8); face=cv2.erode(face,np.ones((5,5),np.uint8))     # 가장자리 2px 는 AI(렌더 밝은 테 제거)
if len(sys.argv)>4: face=face|cv2.erode(((np.asarray(Image.open(sys.argv[4]))>127)&al).astype(np.uint8),np.ones((5,5),np.uint8))
ch=(np.asarray(Image.open('chair.png'))>127); face[ch]=0
ff=face.astype(np.float32)
def nb(x,s): return cv2.GaussianBlur(x*ff[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(ff,(0,0),s),1e-3)[...,None]
G=np.clip(nb(ai,18)/np.maximum(nb(r,18),8),0.5,1.35)
if len(sys.argv)>4: Y=G.mean(2,keepdims=True); G=np.clip(Y,0.55,1.12)+(G-Y)*0.3
rA=np.asarray(Image.open(sys.argv[3]).convert('RGB')).astype(np.float32) if len(sys.argv)>3 else r
new=np.clip(rA*G,0,255)
a=cv2.GaussianBlur(ff,(0,0),1.0)[...,None]
out=ai*(1-a)+new*a
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save(sys.argv[2]); Image.fromarray(face*255).save('facemask.png')
e1=cv2.dilate(cv2.Canny(rA.astype(np.uint8),60,150),np.ones((3,3),np.uint8))>0; e2=cv2.Canny(np.clip(out,0,255).astype(np.uint8),60,150)>0
mm=cv2.erode(face,np.ones((5,5),np.uint8))>0; g=(e2&mm&~e1).sum()/max((e2&mm).sum(),1)
print('GHOST(면)',round(float(g),3),'PASS' if g<=0.03 else 'FAIL')



