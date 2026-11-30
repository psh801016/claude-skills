# 포디움 앞판에 포디움폼보드(타이틀) — 무대 포디움 PNG 와 LED 맵 속 연사자 포디움 2곳
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
fb=Image.open('pod/바레이션(가로형)_포디움폼보드_타이틀.jpg').convert('RGB')
def fit(box_w,box_h,inset=0.06):
    h=int(box_h*(1-2*inset)); w=int(h*fb.size[0]/fb.size[1])
    if w>box_w*(1-2*inset): w=int(box_w*(1-2*inset)); h=int(w*fb.size[1]/fb.size[0])
    return np.asarray(fb.resize((w,h),Image.LANCZOS)).astype(np.float32)
# 1) 무대 포디움 PNG
p=np.asarray(Image.open('x3d/인사말씀_장관전신_포디움(투명).png')).astype(np.float32)
x0,x1,y0,y1=10,571,582,681; s=np.asarray(fb.resize((x1-x0,y1-y0),Image.LANCZOS)).astype(np.float32); h,w=s.shape[:2]; ox,oy=x0,y0
p[oy:oy+h,ox:ox+w,:3]=s; Image.fromarray(np.clip(p+.5,0,255).astype(np.uint8)).save('pod/장관_포디움_명판.png')
# 2) LED 맵(연사자 2곳) — 화면 색 틴트 + 원래 LED 결(고주파) 유지
m=np.asarray(Image.open('x3d/무대LED_인사말씀.png').convert('RGB')).astype(np.float32)
for X0,X1 in ((1718,2723),(5719,6723)):
    Y0,Y1=1102,1279; reg=m[Y0:Y1,X0:X1]; tint=reg.reshape(-1,3).mean(0); tint=tint/tint.mean()
    hf=reg-cv2.GaussianBlur(reg,(0,0),3)
    s=np.asarray(fb.resize((X1-X0,Y1-Y0),Image.LANCZOS)).astype(np.float32); h,w=s.shape[:2]; ox,oy=X0,Y0
    m[oy:oy+h,ox:ox+w]=np.clip(s*tint+hf[oy-Y0:oy-Y0+h,ox-X0:ox-X0+w]*0.8,0,255)
Image.fromarray(np.clip(m+.5,0,255).astype(np.uint8)).save('pod/무대LED_인사말씀_명판.png')
Image.fromarray(np.clip(m+.5,0,255).astype(np.uint8)).crop((1600,600,2850,1500)).resize((625,450)).save('pod_chk.png'); print('NAMEPLATE_OK')

