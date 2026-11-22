# 조명만 옮기기 — AI 조명본(GPT·Magnific·포토샵 생성형)을 원본 위에 올리면 글자·그래픽이 두 겹으로 어긋나는 문제를 구조적으로 없앤다.
# 사고 배경(2026-11-19 토양 메인무대): "항상 조명 합성하면 저렇게 어긋나는데 어떻게 좀 안 되냐, 항상 그래" — 무대 가림막 글자가 두 줄 겹침.
#   원인: AI 조명본은 화면 전체를 다시 그려 몇 px 밀리고 글자도 바꿔 그린다. 그걸 Screen/오버레이로 얹거나 (조명본−원본) 차이를 빛으로 쓰면
#   AI 쪽 글자·모서리가 같이 묻어 이중선이 된다.
# 방법: ① AI 조명본을 원본에 SIFT 호모그래피로 정합 ② 빛 = 저주파 비(정합본 블러 / 원본 블러, σ 기본 18) ③ 결과 = 원본 × 비.
#   글자·모서리는 원본 픽셀에서만 오므로 이중선이 원리상 생기지 않는다. 날카로운 빔 가장자리는 σ 만큼 부드러워진다(빔은 조명 스킬 레이어로).
# 사용:
#   python light_transfer.py --base 원본.png --lit AI조명본.png --out 결과.png [--sigma 18] [--gain-max 3]
#   python light_transfer.py --check --base 원본.png --final 납품본.png     # 이미 만든 합성본의 이중선 검사만
# 성공 토큰: LIGHT_TRANSFER_OK … / GHOST_OK … (실패: GHOST_FAIL, exit 1)
import argparse, sys
import numpy as np, cv2
from PIL import Image


def load(p, size=None):
    im = Image.open(p).convert("RGB")
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im).astype(np.float32)


def align(base, lit):
    g1 = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g2 = cv2.cvtColor(lit.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g1 = cv2.createCLAHE(2.0, (8, 8)).apply(g1); g2 = cv2.createCLAHE(2.0, (8, 8)).apply(g2)   # 조명 차이에도 특징점이 맞게
    s = cv2.SIFT_create(8000)
    k1, d1 = s.detectAndCompute(g1, None); k2, d2 = s.detectAndCompute(g2, None)
    mt = [m for m, n in cv2.BFMatcher().knnMatch(d2, d1, k=2) if m.distance < 0.75 * n.distance]
    if len(mt) < 20:
        return lit, None, len(mt)
    p2 = np.float32([k2[m.queryIdx].pt for m in mt]); p1 = np.float32([k1[m.trainIdx].pt for m in mt])
    Hm, inl = cv2.findHomography(p2, p1, cv2.RANSAC, 2.0)
    r = np.linalg.norm(cv2.perspectiveTransform(p2[inl[:, 0] > 0].reshape(-1, 1, 2), Hm).reshape(-1, 2) - p1[inl[:, 0] > 0], axis=1)
    out = cv2.warpPerspective(lit, Hm, (base.shape[1], base.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return out, float(r.mean()), int(inl.sum())


def ghost(base, final):
    """원본에 없는 날카로운 선(이중 글자·밀린 모서리)이 결과에 얼마나 생겼나. 0 에 가까울수록 좋다."""
    def hp(x):
        g = cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        return g - cv2.GaussianBlur(g, (0, 0), 1.0)
    hb, hf = hp(base), hp(final)
    gain = cv2.GaussianBlur(cv2.cvtColor(np.clip(final, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) + 4, (0, 0), 6) / \
           cv2.GaussianBlur(cv2.cvtColor(np.clip(base, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) + 4, (0, 0), 6)
    extra = np.abs(hf - hb * gain)                     # 원본 선을 밝기 비만큼 키운 것과의 차이 = 새로 생긴 선
    strong = (np.abs(hb) > 6).astype(np.uint8)        # 원본에 선이 있는 곳(글자·모서리) 근처만 본다 — 어긋남이 생기는 곳
    zone = cv2.dilate(strong, np.ones((9, 9), np.uint8)) > 0
    newline = (extra > 12) & zone
    return float(newline.sum() / max(zone.sum(), 1))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True); ap.add_argument("--lit"); ap.add_argument("--out"); ap.add_argument("--final")
    ap.add_argument("--check", action="store_true"); ap.add_argument("--sigma", type=float, default=18.0)
    ap.add_argument("--gain-max", type=float, default=3.0)
    ap.add_argument("--exclude", help="빛 비를 재지 않을 곳(흰색) — 조명본과 원본의 디자인이 다른 곳(옛 무대·새 무대). 둘레 빛으로 메운다")
    ap.add_argument("--keep", help="빛을 바꾸지 않을 곳(흰색) — 발광 LED 등"); ap.add_argument("--max-ghost", type=float, default=0.03)  # 실측: 이중 글자 0.049 / 깨끗한 전달 0.0003 / 레이어 빔 합성 0.020
    a = ap.parse_args()
    base = load(a.base); size = (base.shape[1], base.shape[0])
    if a.check:
        g = ghost(base, load(a.final, size))
        print(("GHOST_OK" if g <= a.max_ghost else "GHOST_FAIL") + f" ghost={g:.4f} (기준 ≤{a.max_ghost})")
        sys.exit(0 if g <= a.max_ghost else 1)
    lit, res, n = align(base, load(a.lit, size))
    # 2026-11-19: 화각이 다른 옛 조명본(트러스까지 보이는 넓은 컷)을 옮겼더니 판이 검게 뭉개지고 색이 번졌는데 ghost 는 0.006 으로 통과했다.
    #   같은 카메라에서 나온 조명본만 받는다 — 정합점 100 이상·잔차 1.5px 이하가 아니면 거부.
    if res is None or n < 100 or res > 1.5:
        print(f"TRANSFER_REFUSED 같은 카메라의 조명본이 아니다(inliers={n}, res={res}) — 조명 스킬 레이어로 새로 만든다"); sys.exit(2)
    if res is None:
        print(f"정합 실패(매칭 {n}) — 정합 없이 진행, 결과 검사로 판정")
    nb = lambda x: cv2.GaussianBlur(x, (0, 0), a.sigma)
    ratio = np.clip((nb(lit) + 3) / (nb(base) + 3), 1 / a.gain_max, a.gain_max)
    if a.exclude:   # 2026-11-19: 옛 무대 디자인이 다른 조명본 — 무대 안쪽 비는 둘레에서 정규화 블러로 메워 옛 글자·판 모양이 묻지 않게
        ex = (load(a.exclude, size)[..., 0] > 127).astype(np.float32); w = 1 - ex
        big = lambda x: cv2.GaussianBlur(x, (0, 0), 3 * a.sigma)
        fill = big(ratio * w[..., None]) / np.maximum(big(w), 1e-3)[..., None]
        ratio = ratio * w[..., None] + fill * ex[..., None]
    if a.keep:
        kp = cv2.GaussianBlur((load(a.keep, size)[..., 0] > 127).astype(np.float32), (0, 0), 2)[..., None]
        ratio = ratio * (1 - kp) + kp
    out = np.clip(base * ratio, 0, 255)
    Image.fromarray((out + 0.5).astype(np.uint8)).save(a.out)
    g = ghost(base, out)
    tag = "LIGHT_TRANSFER_OK" if g <= a.max_ghost else "GHOST_FAIL"
    print(f"{tag} {a.out} align_res={res if res is None else round(res, 2)}px inliers={n} ghost={g:.4f}")
    sys.exit(0 if g <= a.max_ghost else 1)


if __name__ == "__main__":
    main()
