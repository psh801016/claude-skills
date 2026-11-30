# 클립 이어붙이기 — 이음새를 곡 박자(박자격자.csv)에 맞추고 반 박 디졸브로 붙인다.
# 2026-11-27 Rewind 인트로 반려 "영상과 영상 사이 연결이 매끄럽지 않고 강제 이어 붙인거 같아":
# 4초 클립을 4초마다 그냥 잘라 붙여 이음새가 박과 어긋나고 뚝 끊김. → 이음새 = 지정 박, 디졸브 중심 = 그 박.
# 사용: python beat_join.py 박자격자.csv 곡.wav 시작박번호 박수목록(8,8,8,8) 디졸브초 출력.mp4 클립1 클립2 ...
#   시작박번호 = 0부터 센 격자 행 번호. 클립이 짧으면 최대 15% 느리게 늘린다. 끝 줄 BEAT_JOIN_OK
import sys, csv, subprocess, json


def plan(T, b0, beats, x):
    """각 클립의 (재생 길이, 다음 디졸브 시작 오프셋) — 디졸브 중심이 박에 오도록."""
    idx = [b0]
    for n in beats:
        idx.append(idx[-1] + n)
    d = [T[idx[i + 1]] - T[idx[i]] for i in range(len(beats))]
    lens = [d[i] + (x / 2 if i > 0 else 0) + (x / 2 if i < len(d) - 1 else 0) for i in range(len(d))]
    offs = [T[idx[k + 1]] - T[idx[0]] - x / 2 for k in range(len(d) - 1)]
    return T[idx[0]], T[idx[-1]] - T[idx[0]], lens, offs


def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


def main(a):
    grid, song, b0, beats, x, out, clips = a[0], a[1], int(a[2]), [int(v) for v in a[3].split(",")], float(a[4]), a[5], a[6:]
    assert len(clips) == len(beats), "클립 수와 박수목록 수가 다름"
    T = [float(r["time_s"]) for r in csv.DictReader(open(grid, encoding="utf-8"))]
    t0, total, lens, offs = plan(T, b0, beats, x)
    fl, inp = [], []
    for i, (c, L) in enumerate(zip(clips, lens)):
        inp += ["-i", c]
        k = max(1.0, L / dur(c))
        assert k <= 1.15, f"{c} 가 {L:.2f}초에 비해 너무 짧음(x{k:.2f})"
        fl.append(f"[{i}:v]fps=24,scale=1280:720,setsar=1,setpts={k:.4f}*(PTS-STARTPTS),trim=0:{L:.4f},setpts=PTS-STARTPTS[v{i}]")
    last = "v0"
    for k, o in enumerate(offs):
        fl.append(f"[{last}][v{k + 1}]xfade=transition=fade:duration={x}:offset={o:.4f}[x{k}]")
        last = f"x{k}"
    inp += ["-ss", f"{t0:.4f}", "-t", f"{total:.4f}", "-i", song]
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inp, "-filter_complex", ";".join(fl),
                    "-map", f"[{last}]", "-map", f"{len(clips)}:a", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-t", f"{total:.4f}", out], check=True)
    print(f"이음새(곡 초): {[round(t0 + o + x / 2, 3) for o in offs]}  길이 {total:.2f}초\nBEAT_JOIN_OK")


if __name__ == "__main__":
    main(sys.argv[1:])
