# 렌더 무대 외곽 바깥으로 AI 가 더 그린 판 두께·옥타 기둥(이중 기둥)을 지운다: 외곽 띠(30px)를 빈 홀판으로 채우되 톤은 AI 저주파 비로 맞춤
import numpy as np, cv2, sys
from PIL import Image
img=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
h=Image.new('RGBA',(2560,1440),(0,0,0,255)); h.alpha_composite(Image.open('L1_358_184.png').convert('RGBA'),(358,184)); h.alpha_composite(Image.open('L2_0_0.png').convert('RGBA'))
hall=np.asarray(h.convert('RGB')).astype(np.float32)
st=(np.asarray(Image.open('stagemask.png'))>127).astype(np.uint8)
t=Image.new('RGBA',(2560,1440),(0,0,0,0)); t.alpha_composite(Image.open('L5_-154_872.png').convert('RGBA').crop((154,0,154+2560,568)),(0,872))
tab=(np.asarray(t)[...,3]>127).astype(np.uint8)
full=st|tab
band=(cv2.dilate(st,np.ones((61,61),np.uint8))>0)&(full==0)
band[:430]=False; band[835:]=False                     # 바닥(무대 밑단·무빙라이트 접지)은 AI 것 그대로 — 2026-11-19 "공중에 붕 뜨냐": 옛 홀 무대턱이 채워져 무대가 떠 보였다
ref=((cv2.dilate(st,np.ones((121,121),np.uint8))>0)&(full==0)&~band).astype(np.float32)
def nb(x,m,s): return cv2.GaussianBlur(x*m[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-3)[...,None]
G=np.clip(nb(img,ref,25)/np.maximum(nb(hall,ref,25),5),0.3,2.5)
fill=np.clip(hall*G,0,255)
a=cv2.GaussianBlur(band.astype(np.float32),(0,0),2.0)[...,None]*(1-cv2.GaussianBlur(st.astype(np.float32),(0,0),0.8))[...,None]
out=img*(1-a)+fill*a
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save(sys.argv[2]); print('EDGE_OK')
