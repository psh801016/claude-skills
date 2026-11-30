from PIL import Image, ImageChops
import shutil, os
M="X:/[07.07. 10시] 2026 세계 토양의 날 기념행사/실행/01 3D/map/그랜드홀/"; B="C:/mvv/tmp/soil_fix/bak_map_1119/"; os.makedirs(B,exist_ok=True)
J=[("m_포토존","전시디자인_포토존.jpg"),("m_포토존날개","전시디자인_백월날개.jpg"),("m_등록데스크","전시디자인_등록데스크.jpg"),
   ("m_목공","목공좌.png"),("m_목공","목공우.png"),("m_하단백월","하단백월_좌.png"),("m_하단백월","하단백월_우.png"),("m_슬로프","슬로프.png"),("m_백월날개","백월날개.png")]
for src,dst in J:
    if not os.path.exists(B+dst): shutil.copy2(M+dst,B+dst)
    old=Image.open(B+dst); new=Image.open(src+".png").convert("RGB").resize(old.size,Image.LANCZOS)
    d=ImageChops.difference(old.convert("RGB"),new).convert("L"); h=d.histogram(); tot=sum(h)
    big=sum(h[40:])/tot; bb=d.point(lambda v:255 if v>40 else 0).getbbox()
    if old.mode=="RGBA":
        a=old.getchannel("A"); out=new.convert("RGBA"); out.putalpha(a); out.save(M+dst); am=a.getextrema()
    else: new.save(M+dst,quality=95); am="-"
    print(f"{dst} {old.size} 차이40↑ {big*100:.2f}% 영역 {bb} 알파 {am}")
