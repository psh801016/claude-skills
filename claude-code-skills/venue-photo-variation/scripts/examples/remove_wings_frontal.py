# 정면 투시에서 보일 수 없는 옆판(날개)을 지운다 — 카메라가 판 폭 안쪽 정면이면 옆면은 안 보인다(2026-11-22 "날개가 왜 나와, 정면으로 보는 투시인데").
# 날개 띠를 바깥쪽 바로 옆 벽·바닥 픽셀로 행마다 이어 채운다(벽 줄눈은 가로라 행 복사가 자연스럽다; inpaint·옆밀기는 판 색 번짐·집기 복제가 생겼다).
import numpy as np, cv2
from PIL import Image
im=np.asarray(Image.open('gen/c/c_lock2.png').convert('RGB')).astype(np.float32); out=im.copy()
ppl=cv2.erode((np.asarray(Image.open("gen/c/ppl.png").convert("L"))>127).astype(np.uint8),np.ones((5,5),np.uint8))>0   # 사람 윤곽 2px 은 날개색이 섞여 있어 같이 덮는다
rng=np.random.default_rng(0)
for (a,b,src) in ((714,766,[706,712]),(1793,1832,[1833,1838])):
    for y in range(380,1075):
        s=im[y,src[0]:src[1]].mean(0)
        for x in range(a,b):
            if not ppl[y,x]: out[y,x]=s+rng.normal(0,1.2,3)
m=np.zeros(im.shape[:2],np.float32); m[380:1075,714:766]=1; m[380:1075,1793:1832]=1
m=cv2.GaussianBlur(m,(0,0),0.8)[...,None]
Image.fromarray(np.clip(im*(1-m)+out*m+.5,0,255).astype(np.uint8)).save('gen/c/c_lock3.png'); print('WINGS_REMOVED')
