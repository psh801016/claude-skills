# 글자 덩어리만 렌더 픽셀로 직접 교체(저주파 섞기 없음 → 둘레 음영·번짐 없음). 2026-11-18 환황해 등록데스크 "음영생기고 뭉개진다" 반려 뒤 도입.
# 사용: python lock_text_blocks.py <AI판(렌더에 정합된, 사람 없는)>.png <출력>.png  — 작업 폴더에 render_white.png, mask.png, blocks 좌표는 파일 안 dict 를 장면마다 고친다.
import numpy as np, cv2, sys
from PIL import Image
H,W=1440,2560
c = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32)
r = np.asarray(Image.open("render_white.png")).astype(np.float32)
al = np.asarray(Image.open("mask.png"))>127
gc = cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_RGB2GRAY); gr = cv2.cvtColor(r.astype(np.uint8), cv2.COLOR_RGB2GRAY)
Y = lambda x: x @ np.array([0.299,0.587,0.114])
out = c.copy(); orb = cv2.ORB_create(5000); bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
medr = cv2.medianBlur(gr, 31).astype(np.float32)
txt_all = (np.abs(gr.astype(np.float32)-medr) > 14) & al
# 글자 덩어리(텍스트 블록) 단위로 처리
blocks = {"title":(780,860,1500,1050),"lefttop_logo":(352,830,420,900),"bwL":(840,520,1240,640),"bwR":(1320,470,1900,640),"nL":(752,560,812,830),"nR":(1940,450,2060,840)}
for name,(x0,y0,x1,y1) in blocks.items():
    box = np.zeros((H,W),bool); box[y0:y1,x0:x1] = True
    t = (txt_all & box).astype(np.uint8)
    reg = cv2.dilate(t, np.ones((21,21),np.uint8)).astype(bool) & box
    mr = (cv2.dilate(t,np.ones((9,9),np.uint8))*255).astype(np.uint8); mc = cv2.dilate(mr, np.ones((61,61),np.uint8))
    k1,d1 = orb.detectAndCompute(gr,mr); k2,d2 = orb.detectAndCompute(gc,mc)
    h = np.eye(3); ni = 0
    if d1 is not None and d2 is not None:
        mt = bf.match(d1,d2)
        if len(mt) >= 8:
            hh,inl = cv2.findHomography(np.float32([k1[m.queryIdx].pt for m in mt]),np.float32([k2[m.trainIdx].pt for m in mt]),cv2.RANSAC,2)
            if hh is not None and inl.sum() >= 8: h, ni = hh, int(inl.sum())
    if ni < 12:   # 특징점 부족: 이동만(템플릿)
        tt = gr[y0:y1,x0:x1].astype(np.float32); ss = gc[max(0,y0-40):y1+40, max(0,x0-40):x1+40].astype(np.float32)
        res = cv2.matchTemplate(ss, tt, cv2.TM_CCOEFF_NORMED); _,_,_,l = cv2.minMaxLoc(res)
        h = np.float32([[1,0,l[0]-min(40,x0)],[0,1,l[1]-min(40,y0)],[0,0,1]])
    print(name, "inl", ni, "shift", np.round(cv2.perspectiveTransform(np.float32([[[ (x0+x1)/2,(y0+y1)/2 ]]]),h)[0,0]-[(x0+x1)/2,(y0+y1)/2],1))
    rw = cv2.warpPerspective(r, h, (W,H), flags=cv2.INTER_CUBIC)
    rg = cv2.warpPerspective(reg.astype(np.float32), h, (W,H))
    # 배경 이득: 영역 주변 띠(글자 아님)에서
    Yr, Yc = Y(rw), Y(c)
    ring = (cv2.dilate((rg>0.5).astype(np.uint8),np.ones((41,41),np.uint8)).astype(bool)) 
    nt = lambda Yi: np.abs(Yi-cv2.medianBlur(np.clip(Yi,0,255).astype(np.uint8),31).astype(np.float32)) < 8
    wgt = (ring & nt(Yr) & nt(Yc) & (cv2.warpPerspective(al.astype(np.float32),h,(W,H))>0.99)).astype(np.float32); s=18
    den = np.maximum(cv2.GaussianBlur(wgt,(0,0),s),1e-3)
    gain = np.clip((cv2.GaussianBlur(Yc*wgt,(0,0),s)/den)/np.maximum(cv2.GaussianBlur(Yr*wgt,(0,0),s)/den,10),0.5,1.6)
    sel = wgt>0; cr = c[sel].mean(0)/np.maximum(rw[sel].mean(0),1); cr = cr/(cr@np.array([0.299,0.587,0.114]))
    new = np.clip(rw*gain[...,None]*cr,0,255)
    ww = cv2.GaussianBlur(rg,(0,0),6)[...,None]
    out = out*(1-ww) + new*ww
Image.fromarray(np.clip(out+0.5,0,255).astype(np.uint8)).save(sys.argv[2])
