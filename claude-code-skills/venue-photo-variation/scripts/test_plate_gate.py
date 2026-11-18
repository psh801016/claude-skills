"""plate_gate · rectify_site_photo 회귀 테스트.
사고 배경(2026-11-18 환황해 포토존): 세로선만 재고 납품 → 벽 가로 줄눈·바닥 소실점·바닥 울렁거림이 차례로 반려
  ("수직수평 맞춘 거 맞아?", "바닥 라인 봐", "지금도 바닥 울렁거림이 있어 다음부터 배경 확실히 맞추고 해").
지킬 것: ① 곧은 판은 통과 ② 벽 가로선 1.5° 기울면 실패 ③ 바닥 줄눈이 울렁거리면 실패 ④ 바닥 깊이선이 다른 소실점이면 실패
        ⑤ 원근으로 찍힌 현장 사진을 rectify 하면 수직·수평 0.3°/0.4° 안.
"""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np, cv2
from PIL import Image

HERE = Path(__file__).parent
W, H, FY, VP = 1600, 900, 520, (800, 380)


def scene(wall_tilt=0.0, wave=0.0, vp=VP):
    im = np.full((H, W, 3), 60, np.uint8); im[FY:] = (190, 180, 160)
    for x in range(100, W, 200):                                   # 벽 세로 줄눈
        cv2.line(im, (x, 0), (x, FY), (220, 220, 220), 2)
    for y in range(80, FY - 20, 110):                              # 벽 가로 줄눈
        dy = int(np.tan(np.radians(wall_tilt)) * W)
        cv2.line(im, (0, y), (W, y + dy), (220, 220, 220), 2)
    for y in (580, 660, 760, 860):                                 # 바닥 가로 줄눈
        pts = np.array([[x, y + wave * np.sin(x / 90.0)] for x in range(0, W, 4)], np.int32)
        cv2.polylines(im, [pts], False, (90, 85, 75), 2)
    for x in range(-800, W + 800, 260):                            # 바닥 깊이 줄눈
        t = (FY - vp[1]) / (H - vp[1]); xt = vp[0] + (x - vp[0]) * t
        cv2.line(im, (int(xt), FY), (x, H), (90, 85, 75), 2)
    return im


def gate(path, extra=()):
    r = subprocess.run([sys.executable, str(HERE / "plate_gate.py"), "--img", path, "--floor-y", str(FY), "--vp", f"{VP[0]},{VP[1]}", *extra],
                       capture_output=True, text=True, encoding="utf-8")
    return r.stdout.strip()


def main():
    with tempfile.TemporaryDirectory() as td:
        cases = {"ok": scene(), "wall": scene(wall_tilt=1.5), "wave": scene(wave=6), "vp": scene(vp=(1150, 300))}
        for k, v in cases.items():
            Image.fromarray(v).save(f"{td}/{k}.png")
        out = {k: gate(f"{td}/{k}.png") for k in cases}
        assert out["ok"].startswith("PLATE_GATE_OK"), out["ok"]
        assert out["wall"].startswith("PLATE_GATE_FAIL") and "wall" in out["wall"], out["wall"]
        assert out["wave"].startswith("PLATE_GATE_FAIL") and "울렁" in out["wave"], out["wave"]
        assert out["vp"].startswith("PLATE_GATE_FAIL") and "소실점" in out["vp"], out["vp"]
        # ⑤ 원근으로 찍힌 벽 사진 → 정면으로
        wall = np.full((H, W, 3), 70, np.uint8)
        for x in range(80, W, 160):
            cv2.line(wall, (x, 0), (x, H), (230, 230, 230), 2)
        for y in range(60, H, 120):
            cv2.line(wall, (0, y), (W, y), (230, 230, 230), 2)
        src = np.float32([[0, 0], [W, 0], [W, H], [0, H]]); dst = np.float32([[40, 30], [W - 10, 0], [W, H], [0, H - 50]])
        skew = cv2.warpPerspective(wall, cv2.getPerspectiveTransform(src, dst), (W, H), borderValue=(70, 70, 70))
        Image.fromarray(skew).save(f"{td}/skew.png")
        r = subprocess.run([sys.executable, str(HERE / "rectify_site_photo.py"), "--img", f"{td}/skew.png", "--out", f"{td}/rect.png"],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.stdout.startswith("RECTIFY_OK"), r.stdout + r.stderr
    print("TEST_OK test_plate_gate")


if __name__ == "__main__":
    main()
