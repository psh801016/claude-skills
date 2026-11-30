# 생성 영상의 자체 노래(소리 켬) vs 원곡 보컬: 소리끼리 시차, 입-원곡 보컬 상관. 끝 줄 SYNC_REPORT
import sys, subprocess, numpy as np
FF = r"C:/Users/PSH/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe"
vid, voc = sys.argv[1], sys.argv[2]


def env(path, fps=24):
    pcm = subprocess.run([FF, "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-af", "highpass=f=300,lowpass=f=3000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(float); hop = 16000 // fps
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-9) for i in range(0, len(a) - hop, hop)])
    return (e - e.mean()) / (e.std() + 1e-9)


g, o = env(vid), env(voc)
n = min(len(g), len(o))
res = []
for lag in range(-36, 37):          # +lag: 생성 노래가 원곡보다 늦음
    x, y = (g[lag:n], o[:n - lag]) if lag >= 0 else (g[:n + lag], o[-lag:n])
    res.append((np.corrcoef(x, y)[0, 1], lag))
res.sort(reverse=True)
print("gen-vs-orig corr@0 =", round([c for c, l in res if l == 0][0], 3), "best =", [(round(c, 3), round(l / 24, 2)) for c, l in res[:3]])
print("SYNC_REPORT")
