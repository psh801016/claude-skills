# 2칸 시트 양쪽 얼굴 안쪽(눈썹~턱)을 확정 정면 픽셀로 맞춘다(faceonly.py, 푸아송 합성). 머리·윤곽·귀·몸은 시트 그대로. 생성 없음·크레딧 0.
# 2026-11-23 "얼굴좀 더 다듬어봐 전체적으로 나랑 더 비슷하게 늙게는 하지말고" — 시트가 눈썹 진하고 각짐·입술 두껍고 붉음·모공·잡티·수염 자국으로 나이 들어 보였음.
# 사용: python face_fix_sheet.py 확정정면.png 시트.png 출력.png
import sys, os, subprocess, numpy as np, cv2
rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
ref_p, sheet_p, out_p = sys.argv[1:4]
FO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "faceonly.py")
S = rd(sheet_p); H, W = S.shape[:2]
g = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY).astype(int); fg = np.abs(g - np.median(g[:20])) > 30
cols = fg.sum(0); gap = min(range(int(W * .3), int(W * .6)), key=lambda x: cols[x])
def fo(img):
    a, b = out_p + ".in.png", out_p + ".out.png"; cv2.imencode(".png", img)[1].tofile(a)
    subprocess.run([sys.executable, FO, ref_p, a, b], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)  # 뒤쪽 어깨 비율 출력은 얼굴 칸(몸 없음)에서 범위 밖 오류 — 결과 파일은 그 전에 저장됨
    r = rd(b); os.remove(a); os.remove(b); return r
S[:, gap:] = fo(S[:, gap:].copy())                         # 오른쪽 얼굴 칸
fL = fg[:, :gap]; top = np.where(fL.sum(1) > 3)[0][0]       # 왼쪽 전신: 머리 둘레 4배 확대 후 이식(fix_sheet.py 와 같음)
c = np.where(fL[top:top + int(H * .2)].any(0))[0]
x0, y0, x1, y1 = max(0, c.min() - 40), max(0, top - 20), c.max() + 40, top + int(H * .2)
big = fo(cv2.resize(S[y0:y1, x0:x1], None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC))
S[y0:y1, x0:x1] = cv2.resize(big, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
cv2.imencode(".png", S)[1].tofile(out_p); cv2.imencode(".png", S[:, gap:])[1].tofile(out_p[:-4] + "_face.png"); print("SAVED", out_p)
