# 세로 백월(2·6번)을 바닥까지 내린다 — 렌더에서 무대 높이에서 끝나 떠 보였다(2026-11-19 "2·6 휘었어 / 무대가 공중에 뜬다 / 합성이 이상해")
import numpy as np, cv2, sys
from PIL import Image
f=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
st=np.asarray(Image.open('stagemask.png'))>127
Y0,Y1=786,861
out=f.copy()
for x0,x1 in ((574,786),(1757,1970)):
    for y in range(Y0,Y1):
        ys=784-((y-Y0)%40)                                  # 판 밑단 무늬를 거울로 이어 붙임
        k=1.0-0.16*(y-Y0)/(Y1-Y0)                            # 아래로 갈수록 살짝 어둡게(바닥 근처 차광)
        row=f[ys,x0:x1]*k
        m=~st[y,x0:x1]                                       # 앞에 있는 것(데크·무빙·바깥 백월)은 그대로
        out[y,x0:x1][m]=row[m]
    # 바닥 접지 그림자
    for y in range(Y1,Y1+14):
        a=0.62+0.38*(y-Y1)/14; m=~st[y,x0:x1]
        out[y,x0:x1][m]*=a
a=np.zeros(f.shape[:2],np.float32)
for x0,x1 in ((574,786),(1757,1970)): a[Y0-1:Y1+14,x0:x1]=1
a=cv2.GaussianBlur(a,(0,0),0.7)[...,None]
res=f*(1-a)+out*a
Image.fromarray(np.clip(res+.5,0,255).astype(np.uint8)).save(sys.argv[2]); print('WALL_FLOOR_OK')
