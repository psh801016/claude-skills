# 장관 포디움 전신(흰 배경) → ① 배경 뺀 전신 PNG ② 같은 그림에서 상반신 잘라 LED 파란 배경에 얹은 speaker.png(4:3). LED·전신 포즈 동일 보장.
import sys, numpy as np
from PIL import Image
from rembg import remove, new_session
src=Image.open(sys.argv[1]).convert("RGB"); W,H=src.size
cut=remove(src, session=new_session("isnet-general-use"))           # RGBA
a=np.asarray(cut)[:,:,3]; ys,xs=np.where(a>20); top,bot,l,r=ys.min(),ys.max(),xs.min(),xs.max()
cut.save(sys.argv[2]); print("전신 RGBA",cut.size,"내용",l,top,r,bot)
# 상반신: 머리 위 여백 6% ~ 포디움 윗판 아래(사람 키의 52% 지점)까지, 4:3
ph=bot-top; y0=max(0,int(top-ph*0.04)); y1=int(top+ph*0.50); h=y1-y0; w=int(h*4/3); cx=(l+r)//2; x0=cx-w//2
crop=cut.crop((x0,y0,x0+w,y1))  # 그림 밖은 투명 → 사람 가운데 유지
bg=Image.new("RGB",crop.size); g=np.zeros((crop.size[1],crop.size[0],3),np.uint8)
t=np.linspace(0,1,crop.size[0])[None,:,None]; c0=np.array([31,95,191]); c1=np.array([42,122,216]); g[:]=(c0*(1-t)+c1*t).astype(np.uint8)
bg=Image.fromarray(g); bg.paste(crop,(0,0),crop); bg=bg.resize((1920,1440),Image.LANCZOS); bg.save(sys.argv[3]); print("LED 상반신",bg.size)
