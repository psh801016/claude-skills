# 사용: 작업 폴더에 render_white.png 와 bars.py(feet=[(x발,y발,키mm)...], k, yh — 판 두 개 실치수로 푼 원근식) 를 두고 python examples_mannequins.py → mannequin.png
# 원근 키에 맞춘 회색 사람 실루엣(머리·몸통·다리)을 렌더에 직접 그린다 — GPT 는 막대보다 '이미 있는 물체 크기'를 지킨다
from PIL import Image, ImageDraw
from bars import feet, k, yh
im=Image.open('render_white.png').convert('RGB'); d=ImageDraw.Draw(im)
order=sorted(feet,key=lambda f:f[1])          # 뒤 → 앞
for x,y,mm in order:
    h=mm*k*(y-yh); u=h/8                       # 8등신
    col=(150,150,150) if mm>1650 else (165,160,158)
    hw=0.45*u; d.ellipse([x-hw,y-h,x+hw,y-h+u],fill=col)                     # 머리
    d.rectangle([x-0.18*u,y-h+0.9*u,x+0.18*u,y-h+1.25*u],fill=col)           # 목
    sw=0.85*u if mm>1650 else 0.75*u
    d.rounded_rectangle([x-sw,y-h+1.2*u,x+sw,y-h+4.1*u],radius=0.35*u,fill=col)   # 몸통·팔
    d.rectangle([x-0.75*u,y-h+3.9*u,x-0.08*u,y-0.12*u],fill=col); d.rectangle([x+0.08*u,y-h+3.9*u,x+0.75*u,y-0.12*u],fill=col)  # 다리
    d.ellipse([x-0.95*u,y-0.25*u,x-0.05*u,y+0.05*u],fill=(90,90,90)); d.ellipse([x+0.05*u,y-0.25*u,x+0.95*u,y+0.05*u],fill=(90,90,90))  # 신발
im.save('mannequin.png'); im.resize((1280,720)).save('mannequin_s.jpg')
