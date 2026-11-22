# 완성 영상의 컷 밀도·움직임·반복을 재서 '정적이고 밋밋한 편집'을 납품 전에 막는다.
# 사고 배경(2026-11-19 「5분만」 45초 릴스): 43초 21컷(평균 2.0초), 앞 11.5초가 거의 움직임 없는 4컷,
#   후렴은 1.44초(1마디) 똑같은 간격, 무대 기타·웜즈아이·폭죽 컷 재사용, 끝 9초에 2컷 →
#   "카메라 무빙이랑 컷변경 너무 부족하다". 눈대중 대신 수치로 반려한다.
# 사용: python cut_pacing.py <video> [--avg 1.5] [--max 3.0] [--end-hold 3.5]
#       python cut_pacing.py --selftest
# 성공 토큰: PACING_OK / 실패: PACING_FAIL + 사유
import argparse, re, subprocess, sys
import numpy as np
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # 윈도 콘솔(cp949)에서 ≈ 등 출력 시 UnicodeEncodeError 방지

STILL = 1.5   # 프레임 차이 중앙값이 이보다 작으면 '거의 정지' 샷

def judge(shots, avg_max=1.5, max_len=3.0, end_hold=3.5):
    """shots: [(start, end, motion, hash_int)]. 반환: (실패 사유, 주의) 목록."""
    bad, warn = [], []
    L = [e - s for s, e, _, _ in shots]
    if sum(L) / len(L) > avg_max:
        bad.append(f"평균 샷 {sum(L)/len(L):.2f}s > {avg_max}s (컷 더 잘게)")
    for i, (s, e, m, _) in enumerate(shots):
        lim = end_hold if i == len(shots) - 1 else max_len
        if e - s > lim:
            bad.append(f"{s:.2f}-{e:.2f} 한 샷 {e-s:.2f}s > {lim}s")
    if sum(1 for s, *_ in shots if 0 < s <= 3.0) < 2 and not any(m >= 6 for s, e, m, _ in shots if s < 3.0):
        bad.append("첫 3초 안에 컷 2개 이상 또는 큰 움직임 없음(훅 약함)")
    run = 0.0
    for s, e, m, _ in shots:
        run = run + (e - s) if m < STILL else 0.0
        if run > 4.0:
            bad.append(f"~{e:.2f}s 까지 거의 정지 화면 {run:.1f}s 연속 (>4s)"); run = 0.0
    same = 1
    for a, b in zip(L, L[1:]):
        same = same + 1 if abs(a - b) < 0.08 else 1
        if same == 4:
            bad.append("같은 길이 컷 4개 연속(기계적 박자) — 반박·두박·한 마디를 섞을 것")
    for i in range(len(shots)):
        for j in range(i + 2, len(shots)):
            if bin(shots[i][3] ^ shots[j][3]).count("1") <= 9:   # 실측: 같은 클립 재사용 7~9, 다른 컷 12+
                warn.append(f"재사용: {shots[i][0]:.2f}s 컷 ≈ {shots[j][0]:.2f}s 컷 (의도한 같은 카메라 자리가 아니면 새 앵글로)")
    return bad, warn

def measure(v):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                               capture_output=True, text=True, encoding="utf-8", errors="replace").stdout)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-vf", "select='gt(scene,0.3)',showinfo", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    cuts = [0.0]
    for t in map(float, re.findall(r"pts_time:([0-9.]+)", log)):
        if t - cuts[-1] > 0.2: cuts.append(t)   # 플래시 1~2프레임은 한 컷으로
    cuts.append(dur)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", "fps=12,scale=64:112,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 112, 64).astype(float)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    shots = []
    for s, e in zip(cuts, cuts[1:]):
        i, j = int(s * 12) + 1, max(int(s * 12) + 2, int(e * 12) - 1)
        mid = a[min(len(a) - 1, int((s + e) / 2 * 12))]
        sm = mid.reshape(8, 14, 8, 8).mean(axis=(1, 3))          # 8x8 평균
        h = int("".join("1" if x else "0" for x in (sm[:, 1:] > sm[:, :-1]).ravel()), 2)
        shots.append((s, e, float(np.median(d[i:j])) if j > i else 0.0, h))
    return shots

def selftest():
    t = 0; good = []
    for k, ln in enumerate([0.7, 1.0, 1.4, 0.7, 1.0, 1.4, 0.7, 1.0]):
        good.append((t, t + ln, 5.0, (0xFF << (k * 8)))); t += ln
    assert judge(good) == ([], []), judge(good)
    slow = [(0, 2.9, 0.5, 1), (2.9, 4.3, 0.4, 2 << 20), (4.3, 8.6, 0.5, 3 << 40)]
    r = judge(slow)[0]
    assert any("평균" in x for x in r) and any("정지" in x for x in r) and any("훅" in x for x in r), r
    mech = [(i * 1.44, i * 1.44 + 1.44, 5.0, 0xF << (i * 4)) for i in range(5)]
    assert any("기계적" in x for x in judge(mech)[0]), judge(mech)
    rep = [(0, 1, 5, 0xABCDEF), (1, 2, 5, 0), (2, 3, 5, 0xABCDEF)]
    assert any("재사용" in x for x in judge(rep, avg_max=9)[1])
    print("SELFTEST_OK")

if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit(0)
    ap = argparse.ArgumentParser(); ap.add_argument("video")
    ap.add_argument("--avg", type=float, default=1.5); ap.add_argument("--max", type=float, default=3.0)
    ap.add_argument("--end-hold", type=float, default=3.5)
    o = ap.parse_args()
    sh = measure(o.video)
    for s, e, m, _ in sh: print(f"{s:6.2f}-{e:6.2f} {e-s:4.2f}s 움직임 {m:5.1f}{'  (정지)' if m < STILL else ''}")
    bad, warn = judge(sh, o.avg, o.max, o.end_hold)
    for w in warn: print("주의:", w)
    print(f"컷 {len(sh)}개 / 평균 {sum(e-s for s,e,_,_ in sh)/len(sh):.2f}s")
    if bad: print("PACING_FAIL"); [print(" -", b) for b in bad]; sys.exit(1)
    print("PACING_OK")
