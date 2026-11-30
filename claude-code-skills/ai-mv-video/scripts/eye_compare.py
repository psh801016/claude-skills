# 눈 부위만 확정 정면과 나란히 놓고 모양 수치(가로/세로·눈꼬리 각도·눈 폭/눈 사이)를 비교. 생성 전 분석용, 크레딧 0.
# 2026-11-23 "나 얼굴에서 눈이 좀 안닮은거 같어" — arcface 닮음 0.84·눈 뜬 정도 1.01 로는 눈 모양 차이를 못 잡음.
# 사용: python eye_compare.py 기준정면.png 후보1.png [후보2.png ...] 출력.png
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp
rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)


def pts(img):
    r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
    h, w = img.shape[:2]
    return np.array([(p.x * w, p.y * h) for p in r.face_landmarks[0]], np.float32)


def metrics(P):
    d = lambda a, b: float(np.linalg.norm(P[a] - P[b]))
    io = d(133, 362)                                      # 눈 안쪽끝 사이
    # 사진 기준 왼쪽 눈(33 바깥·133 안쪽), 오른쪽 눈(362 안쪽·263 바깥)
    tilt = lambda o, i: float(np.degrees(np.arctan2(P[i][1] - P[o][1], abs(P[o][0] - P[i][0]))))  # +면 눈꼬리 올라감
    return {"눈 가로/눈 사이": (d(33, 133) + d(362, 263)) / 2 / io,
            "눈 세로/가로": ((d(159, 145) / d(33, 133)) + (d(386, 374) / d(362, 263))) / 2,
            "눈꼬리 각도(도)": (tilt(33, 133) + tilt(263, 362)) / 2,
            "눈썹-눈/눈 사이": (d(105, 159) + d(334, 386)) / 2 / io}


def strip(img, P):
    # 눈 안쪽끝 사이를 200px 로 맞춰 수평 정렬 후 눈 띠만 자름
    a, b = P[133], P[362]; c = (a + b) / 2
    ang = np.degrees(np.arctan2(b[1] - a[1], b[0] - a[0])); s = 200 / np.linalg.norm(b - a)
    M = cv2.getRotationMatrix2D(tuple(map(float, c)), ang, s); M[:, 2] += [400 - c[0], 120 - c[1]]
    return cv2.warpAffine(img, M, (800, 220), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


paths, out = sys.argv[1:-1], sys.argv[-1]
rows, ref = [], None
for p in paths:
    img = rd(p)
    if img.shape[0] < 900:                                # 전신 칸처럼 얼굴이 작으면 키워서 찾기
        img = cv2.resize(img, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    P = pts(img); m = metrics(P); ref = ref or m
    print(p.split("\\")[-1].split("/")[-1])
    for k, v in m.items():
        print("   %-12s %.3f  (기준 대비 %+.0f%%)" % (k, v, (v / ref[k] - 1) * 100 if "각도" not in k else 0) + ("  차이 %+.1f도" % (v - ref[k]) if "각도" in k else ""))
    s = strip(img, P); cv2.putText(s, p.replace("\\", "/").split("/")[-1], (10, 25), cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 255), 2)
    rows.append(s)
cv2.imencode(".png", np.vstack(rows))[1].tofile(out); print("SAVED", out)
