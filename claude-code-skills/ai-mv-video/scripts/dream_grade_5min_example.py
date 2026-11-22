# 5분만 후보정(실사 유지): 현실 = 살짝 차갑고 바랜 폰카, 꿈 = 살짝 따뜻하고 선명한 햇빛. 색 차이는 작게.
# 꿈으로 들어갈 때는 카메라 노출이 하얗게 넘쳤다 돌아오고(0.35~0.45초), 깰 때는 짧은 흰 섬광(0.12~0.15초).
# 2026-11-19 반려: ① "꿈속으로 들어가는 느낌이 안 나" ② 1차 판은 colorbalance 를 yuv 에서 걸어 화면 전체가 보라색,
#   글로우로 뿌옇게 → "실사처럼 만들어야 한다". ③ gbrp 변환이 1080폭에서 오른쪽 8픽셀을 검게 만듦(ffmpeg swscale) → rgb24 사용 →
#   구간을 프레임 번호로 잘라 따로 보정하고 concat(blend 안 씀). 경계 프레임 = 편집과 같은 round(t*24).
# 사용: python dreamgrade.py <in.mp4> <out.mp4>
import subprocess, sys
src, out = sys.argv[1:3]
REAL = "eq=saturation=0.88,colorbalance=bs=0.03:bm=0.015"
DREAM = "eq=saturation=1.08:contrast=1.03,colorbalance=rs=0.02:bs=-0.02:rm=0.015:bm=-0.015"
# (시작프레임, 끝프레임, 보정, 흰 페이드인 초)
SEG = [(0, 276, REAL, 0), (276, 553, DREAM, 0.45), (553, 622, REAL, 0.12), (622, 899, DREAM, 0.35), (899, 1032, REAL, 0.15)]
parts = []; labels = ""
for i, (a, b, g, f) in enumerate(SEG):
    fade = f",fade=t=in:st=0:d={f}:color=white" if f else ""
    parts.append(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,format=rgb24,{g},format=yuv420p{fade}[s{i}]")
    labels += f"[s{i}]"
fc = ";".join(parts) + f";{labels}concat=n={len(SEG)}:v=1:a=0,noise=c0s=5:c0f=t,format=yuv420p[v]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "0:a",
                "-c:v", "libx264", "-crf", "17", "-bf", "0", "-r", "24", "-c:a", "copy", out], check=True)
print("OK", out)
