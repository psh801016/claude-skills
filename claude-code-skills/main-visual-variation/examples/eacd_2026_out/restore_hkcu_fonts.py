"""2026-11-23 사고 복구: install_fonts.ps1 의 New-Item -Force 가 HKCU\...\Fonts 키를 다시 만들어 사용자 글꼴 등록이 지워짐.
%LOCALAPPDATA%\Microsoft\Windows\Fonts 의 모든 글꼴 파일을 '전체이름 (TrueType)' → 경로 로 다시 등록한다(기존 값은 건드리지 않음)."""
import os, sys, winreg
from fontTools.ttLib import TTFont, TTCollection

D = os.path.join(os.environ["LOCALAPPDATA"], r"Microsoft\Windows\Fonts")
K = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts"

def names(p):
    ext = p.lower().rsplit(".", 1)[-1]
    if ext in ("ttc", "otc"):
        fs = TTCollection(p, lazy=True).fonts
    elif ext in ("ttf", "otf"):
        fs = [TTFont(p, lazy=True)]
    else:
        return None
    full = [f["name"].getDebugName(4) or f["name"].getDebugName(1) for f in fs]
    return " & ".join(n for n in full if n) + " (TrueType)"

key = winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, K, 0, winreg.KEY_ALL_ACCESS)
have = set()
i = 0
while True:
    try:
        have.add(winreg.EnumValue(key, i)[0]); i += 1
    except OSError:
        break
ok = skip = bad = 0
for fn in sorted(os.listdir(D)):
    p = os.path.join(D, fn)
    try:
        n = names(p)
    except Exception as e:
        print("읽기실패", fn, e); bad += 1; continue
    if not n:
        skip += 1; continue
    if n in have:  # 같은 이름(복사본 _0 등)이면 원래 파일 쪽을 남긴다
        skip += 1; continue
    winreg.SetValueEx(key, n, 0, winreg.REG_SZ, p); have.add(n); ok += 1
print(f"RESTORE_OK 등록={ok} 건너뜀={skip} 실패={bad} 키값총={len(have)}")
