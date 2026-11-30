# 눈동자 크기·밝기, 윗눈썹 라인 진하기 비교(eye_compare.py 짝). 2026-11-23 "눈이 좀 안닮은거 같어" — 모양 수치는 3% 안인데 눈으로 보면 다름.
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp
for p in sys.argv[1:]:
    img = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR); h, w = img.shape[:2]
    P = np.array([(q.x * w, q.y * h) for q in LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB))).face_landmarks[0]])
    d = lambda a, b: float(np.linalg.norm(P[a] - P[b]))
    ew = (d(33, 133) + d(362, 263)) / 2
    ir = (d(469, 471) + d(474, 476)) / 2                       # 홍채 지름
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[:, :, 0].astype(float)
    def ring(c, r):
        m = np.zeros((h, w), np.uint8); cv2.circle(m, tuple(map(int, P[c])), max(1, int(r * .8)), 255, -1); return L[m > 0].mean()
    iris_L = (ring(468, ir / 2) + ring(473, ir / 2)) / 2
    # 홍채가 윗꺼풀에 가려진 정도: 홍채 위끝 - 윗꺼풀(159/386) 높이 / 홍채 지름
    cover = ((P[159][1] - (P[468][1] - ir / 2)) + (P[386][1] - (P[473][1] - ir / 2))) / 2 / ir
    # 윗속눈썹 라인 진하기: 윗꺼풀 점 3개 아래 2px 의 밝기
    lash = np.mean([L[int(P[i][1]) + 1, int(P[i][0])] for i in (160, 159, 158, 385, 386, 387)])
    skin = L[int(P[6][1]), int(P[6][0])]
    print("%-22s 홍채/눈가로 %.3f  홍채밝기 %.0f  홍채가림 %+.2f  속눈썹라인/피부 %.2f" % (p.split("/")[-1], ir / ew, iris_L, cover, lash / skin))
