import numpy as np
from PIL import Image
from scipy import ndimage
D=r"C:\mvv\tmp\kobc_out_140615"; S=r"C:\Users\PSH\AppData\Local\Temp\claude\13fdfddf9d444636\5ff41d52-e5fa-4cf0-98cf-1a46509b1358\scratchpad"
for a,b in [("c_등록데스크_발주","등록데스크_출"),("c_콘솔가림막_목공_발주","콘솔가림막_목공_출")]:
    A=Image.open(f"{D}\{a}.jpg").convert("RGB"); B=Image.open(f"{D}\{b}.jpg").convert("RGB")
    print(b, A.size, B.size)
    if A.size!=B.size: B=B.resize(A.size)
    x=np.asarray(A).astype(int); y=np.asarray(B).astype(int); df=np.abs(x-y).max(2)
    m=ndimage.uniform_filter(df.astype(float),9)
    lab,n=ndimage.label(m>25); sizes=ndimage.sum(np.ones_like(m),lab,range(1,n+1)) if n else []
    big=sorted([(int(s),ndimage.find_objects(lab)[i]) for i,s in enumerate(sizes)],reverse=True)[:5]
    print(f"  평균차 {df.mean():.2f}  99%={np.percentile(df,99):.0f}  덩어리(9px평균>25) {n}개  큰것 {[ (s,(sl[1].start,sl[0].start,sl[1].stop,sl[0].stop)) for s,sl in big]}")
    v=np.clip(df*4,0,255).astype(np.uint8); W=1600; h=int(A.height*W/A.width)
    c=Image.new("RGB",(W,h*3+20),"white"); c.paste(A.resize((W,h)),(0,0)); c.paste(B.resize((W,h)),(0,h+10)); c.paste(Image.fromarray(v).convert("RGB").resize((W,h)),(0,2*h+20)); c.save(f"{S}\cmp_{b}.jpg",quality=85)
