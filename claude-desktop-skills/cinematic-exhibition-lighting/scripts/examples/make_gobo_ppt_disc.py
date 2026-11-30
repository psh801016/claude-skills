# PPT 슬라이드2 타원 시안 그대로: 속이 찬 원 + 가운데 'CLOUD/DATA/WEEK'(페이퍼로지 6 SemiBold, 글자 폭 = 원 지름의 약 38%)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F=r"C:\Users\PSH\AppData\Local\Microsoft\Windows\Fonts\Paperlogy-6SemiBold.ttf"; S=1200; c=S/2
t=Image.new('L',(S,S),0); d=ImageDraw.Draw(t); f=ImageFont.truetype(F,120); lines=['CLOUD','DATA','WEEK']; lh=120*1.12
y0=c-lh*len(lines)/2-10
for i,s in enumerate(lines): w=d.textlength(s,font=f); d.text((c-w/2,y0+i*lh),s,font=f,fill=255)
t.filter(ImageFilter.GaussianBlur(1.0)).save('light/gobo_ppt_text.png')
k=Image.new('L',(S,S),0); ImageDraw.Draw(k).ellipse((10,10,S-10,S-10),fill=255); k.filter(ImageFilter.GaussianBlur(4)).save('light/gobo_ppt_disk.png')
print('GOBO_PPT_OK', d.textlength('CLOUD',font=f)/S)

