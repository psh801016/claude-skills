# 무대 세트 전체를 렌더 픽셀로 덮고 빛(밝기·색 저주파 비)만 AI 사진에서 — 사각형 잠금 경계 없음
import numpy as np, cv2
from PIL import Image
ai=np.asarray(Image.open('gen/b/b_al.png').convert('RGB')).astype(np.float32)
r=np.asarray(Image.open('render_white.png').convert('RGB')).astype(np.float32)
m=(np.asarray(Image.open('stagemask.png'))>127).astype(np.uint8)
m[452:781,785:1759]=0                                  # LED 는 따로
pass
m=cv2.erode(m,np.ones((3,3),np.uint8))
mf=m.astype(np.float32)
def nb(x,s):
    return cv2.GaussianBlur(x*mf[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(mf,(0,0),s),1e-3)[...,None]
G=np.clip(nb(ai,22)/np.maximum(nb(r,22),8),0.35,1.25)
# 채도 튐 억제: 비율을 휘도 비 쪽으로 70% 당김
Y=G.mean(2,keepdims=True); G=Y+(G-Y)*0.3
new=np.clip(r*G,0,255)
a=cv2.GaussianBlur(mf,(0,0),1.0)[...,None]
out=ai*(1-a)+new*a
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save('gen/b/b_rs.png'); print('ok')
