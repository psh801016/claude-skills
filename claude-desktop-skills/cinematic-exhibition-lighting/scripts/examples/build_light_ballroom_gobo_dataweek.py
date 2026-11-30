# 2026-11-23 데이터 진흥주간 메인무대 조명 — 요청서 슬라이드2 조명 합성본(옛 무대) 구성을 새 무대에 맞춰 레이어로 재구성
# 천장 트러스 무빙 4, 좌우 천장 무빙 2+2, 바닥 무빙 2+2(새 배너 바깥·안쪽), 벽 업라이트, 양 벽 고보 CLOUD/DATA/WEEK
import sys, json, numpy as np, cv2
from PIL import Image
src8=np.asarray(Image.open(sys.argv[1]).convert('RGB')); OUT=sys.argv[2]
src=src8.astype(np.float32); H,W=src.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def noise(scale,seed):
    n=np.random.default_rng(seed).random((H//scale+2,W//scale+2)).astype(np.float32)
    return cv2.resize(cv2.GaussianBlur(n,(0,0),1.2),(W,H),interpolation=cv2.INTER_CUBIC)
u8=lambda a: np.clip(a,0,255).astype(np.uint8)
face=(np.asarray(Image.open('facemask.png'))>127).astype(np.float32)          # LED·배너 면(글자) — 빛을 얹지 않음
stage=(np.asarray(Image.open('render.png'))[...,3]>60).astype(np.float32)
chair=(np.asarray(Image.open('chair.png'))>127).astype(np.float32)
hsv=cv2.cvtColor(src8,cv2.COLOR_RGB2HSV); navy=((yy>826)&(hsv[...,0]>100)&(hsv[...,0]<135)&(hsv[...,1]>60)).astype(np.float32)
lum=cv2.cvtColor(src8,cv2.COLOR_RGB2GRAY).astype(np.float32)/255
face_soft=np.clip(cv2.GaussianBlur(face,(0,0),30)*1.5,0,1)
BLUE=np.array([25,85,255],np.float32); COOL=np.array([200,220,255],np.float32); CYAN=np.array([95,225,255],np.float32)
def beam(S,L,w0,w1,k,col,seed,fade=0.5,reach=1.0,att=0.5):
    sx,sy=S; lx,ly=L; v=np.array([lx-sx,ly-sy],np.float32); Ln=np.hypot(*v); v/=Ln
    t=((xx-sx)*v[0]+(yy-sy)*v[1])/Ln; d=np.abs((xx-sx)*v[1]-(yy-sy)*v[0]); w=1.8*(w0+(w1-w0)*np.clip(t,0,1))
    al=(1-0.5*t)*np.clip(t/0.02,0,1)*np.clip((1-t)/fade,0,1)
    if reach<1: al*=np.clip((reach-t)/(0.7*reach),0,1)
    pr=np.exp(-2*(d/w)**2)*(0.6+0.4*np.exp(-7*(d/w)**2))+0.3*np.exp(-0.5*(d/(2.2*w))**2)*np.clip(1-d/(2.6*w),0,1)
    den=np.where((t>=0)&(t<=1),al,0)*pr*(0.65+0.7*noise(60,seed))*(1-(1-att)*face_soft)
    o=den[...,None]*col*1.05*k
    o+=np.exp(-((xx-sx)**2+(yy-sy)**2)/(2*8**2))[...,None]*col*1.5*k                     # 렌즈 글로우
    return o
shafts=np.zeros((H,W,3),np.float32)
# 1) 천장 트러스 무빙 4(렌즈 실측, 참고본 위치) → 무대 쪽 아래로 짧게, 바깥으로 살짝 벌어짐(교차 없음)
TRUSS=[((1047,510),(975,700),6,60,0.9),((1220,512),(1195,720),6,60,1.0),((1337,510),(1362,720),6,60,1.0),((1510,512),(1585,700),6,60,0.9)]
for i,(S,L,w0,w1,k) in enumerate(TRUSS): shafts+=beam(S,L,w0,w1,k,COOL,11+i,fade=0.45,att=0.35)
# 2) 좌우 천장 무빙(참고본 렌즈) → 무대 양옆으로
SIDE=[((520,435),(690,620),5,40,0.40),((640,487),(800,650),5,40,0.45),((1907,487),(1750,650),5,40,0.45),((1990,445),(1860,620),5,40,0.40)]
for i,(S,L,w0,w1,k) in enumerate(SIDE): shafts+=beam(S,L,w0,w1,k,COOL,21+i,fade=0.45,att=0.4)
# 3) 바닥 무빙 4 — 새 무대: 바깥 배너 밖·안쪽 배너와 데크 사이(의자 등받이 위로 렌즈). 좌는 좌·우는 우로 부채꼴
FLOOR=[((452,846),(410,420),5,55,0.75),((452,846),(500,410),5,50,0.6),((768,846),(690,450),5,60,0.85),((768,846),(610,500),5,60,0.75),
       ((2148,840),(2190,420),5,55,0.75),((2148,840),(2100,410),5,50,0.6),((1828,846),(1906,450),5,60,0.85),((1828,846),(1986,500),5,60,0.75)]
for i,(S,L,w0,w1,k) in enumerate(FLOOR): shafts+=beam(S,L,w0,w1,k,COOL,31+i,fade=0.4,att=0.45)
# 4) 벽 업라이트(파랑) — 양 벽 바닥에서 위로, 의자에 가림
wall=(((xx<480)|(xx>2120))&(yy>360)&(yy<880)).astype(np.float32)*(1-stage)
up=np.zeros((H,W),np.float32)
for x in (35,128,220,312,400,2160,2248,2340,2432,2525):
    g=np.exp(-((xx-x)/26)**2)*np.clip((yy-430)/420,0,1)**1.3+0.35*np.exp(-((xx-x)/70)**2)*np.clip((yy-380)/480,0,1)
    up=np.maximum(up,g)
alb=np.clip(cv2.GaussianBlur(lum,(0,0),1.0)/0.25,0.4,1.4)
uplight=(up*wall*alb*1.25*(1-0.95*np.maximum(chair,navy)))[...,None]*BLUE
uplight+=(cv2.GaussianBlur(wall,(0,0),40)*0.10*np.clip((yy-360)/500,0,1))[...,None]*BLUE           # 벽 전체 푸른 기
# 5) 고보 CLOUD/DATA/WEEK — 양 벽(참고본 위치), 벽 원근 쐐기
GT=np.asarray(Image.open('light/gobo_CLOUD_DATA_WEEK.png'))[...,3].astype(np.float32)/255; S0=GT.shape[0]   # 2026-11-23 '이거 하나로' = 문구는 CLOUD DATA WEEK 하나, 디자인은 링 장식 그대로(PPT 원 모양으로 바꿨다 반려)
def proj(quad,g):
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(S0,0),(S0,S0),(0,S0)]),np.float32(quad))
    sharp=cv2.warpPerspective(g,M,(W,H),flags=cv2.INTER_AREA)
    disk=cv2.warpPerspective(cv2.circle(np.zeros((S0,S0),np.float32),(S0//2,S0//2),S0//2-40,1,-1),M,(W,H))
    return sharp,disk
gs=np.zeros((H,W),np.float32); gd=np.zeros((H,W),np.float32)
# 벽 평면 원근(2026-11-23 "고보 각도가 벽체 각도와 안 맞아"): 소실점 = 좌우 벽 윗선 교점, f≈1500(화각 약 80°). 벽 좌표 (Z,Y)에서 원 → 투영
CX,CY,FL=1307.7,691.0,1500.0
def wall_quad(xg,yg,rpx,side):
    Zg=FL/abs(xg-CX); Yg=(CY-yg)*Zg/FL; R=rpx*Zg/FL
    def P(Z,Y): return (CX+side*FL/Z, CY-FL*Y/Z)
    zl,zr=(Zg-R,Zg+R) if side<0 else (Zg+R,Zg-R)       # 화면 왼쪽 끝 = 왼벽은 가까운 쪽, 오른벽은 먼 쪽(글자가 바로 읽힘)
    return [P(zl,Yg+R),P(zr,Yg+R),P(zr,Yg-R),P(zl,Yg-R)]
QUADS=[wall_quad(258,642,150,-1),wall_quad(2300,648,150,1)]
print('gobo quads',[[tuple(int(v) for v in p) for p in q] for q in QUADS])
for q in QUADS:
    s_,d_=proj(q,GT); gs=np.maximum(gs,s_); gd=np.maximum(gd,d_)
gs=cv2.GaussianBlur(gs,(0,0),1.4); tex=np.clip(0.55+0.45*cv2.GaussianBlur(lum,(0,0),0.8)/max(lum[480:800,100:400].mean(),1e-3),0.3,1.4)
gobo=((gs*1.8+cv2.GaussianBlur(gd,(0,0),18)*0.45+cv2.GaussianBlur(gs,(0,0),10)*0.8)*tex)[...,None]*CYAN
# 6) 공기 헤이즈(객석 위 무대 쪽)
vy=np.clip((yy-380)/200,0,1)*np.clip((900-yy)/160,0,1); hz=(0.07*vy*(0.6+0.8*noise(90,3))*(1-0.7*face_soft))[...,None]*np.array([140,180,245],np.float32)
layers={'L1_beams.png':u8(shafts),'L2_wall_uplight.png':u8(uplight),'L3_gobo.png':u8(gobo),'L4_haze.png':u8(hz)}
def screen(b,p): b=b.astype(np.int32); p=p.astype(np.int32); return b+(255-b)*p//255
plate=np.zeros((H,W,3),np.int32)
for n,a in layers.items(): Image.fromarray(a).save('light/'+n); plate=screen(plate,a)
wallf=1-0.22*cv2.GaussianBlur(wall,(0,0),25)
f=0.86+0.14*np.maximum(face,cv2.GaussianBlur(stage,(0,0),6))
f=f*wallf
base=u8(src*f[...,None])
comp=screen(base,plate.astype(np.uint8)).astype(np.uint8)
Image.fromarray(base).save('light/base_dimmed.png'); Image.fromarray(plate.astype(np.uint8)).save('light/조명판.png'); Image.fromarray(comp).save(OUT)
print('BUILD_OK',W,H)





