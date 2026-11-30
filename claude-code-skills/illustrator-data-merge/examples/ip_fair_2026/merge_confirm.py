# 컨펌용 jpg = 납품 폴더의 시트 jpg 전체를 번호 순서대로 한 장에 이어 붙인다 (같은 배율, 왼쪽 맞춤).
# ASURA님 2026-11-24 "따로 컴펌용 jpg 만들 필요 없어 전체적으로 볼꺼여 따로 빼진말고 그냥 합쳐서 순서대로" — 바뀐 간판만 오려 모은 jpg 는 반려.
# 순서: 구역 A→B→C→D, 같은 구역은 범위 첫 번호 순 (이름순이면 C(135~)가 C(41~) 앞에 온다).
# 사용: python merge_confirm.py <납품 폴더> <결과 jpg> [배율=0.6]
import re, sys, glob, os
from PIL import Image

def key(p):
    n = os.path.basename(p)
    m = re.search(r"_([A-D])(?:\((\d+)~)?", n)
    return (m.group(1), int(m.group(2) or 0)) if m else ("Z", 0)

def sheets(folder):
    ps = [os.path.join(folder, n) for n in os.listdir(folder) if n.lower().endswith(".jpg") and re.search(r"(기본|특별)부스간판_[A-D]", n)]   # glob 금지: 폴더명 [09.22. 10시] 를 문자 묶음으로 읽어 0개
    return sorted(ps, key=key)

if __name__ == "__main__":
    assert [key(x) for x in ["x_C(135~173).jpg", "x_C(41~82).jpg", "x_B.jpg", "x_D.jpg"]] == [("C", 135), ("C", 41), ("B", 0), ("D", 0)]
    assert sorted(["_C(135~1)", "_C(41~2)", "_C(1~3)", "_B", "_A(32~5)"], key=key) == ["_A(32~5)", "_B", "_C(1~3)", "_C(41~2)", "_C(135~1)"]
    # Git Bash→python argv 의 한글 경로가 cp949 로 깨진다(빈 목록) → 인자 없으면 기본 경로를 glob 으로
    folder = sys.argv[1] if len(sys.argv) > 1 else glob.glob("X:/*지식재산대전/실행/07 3D/발주/원본/간판")[0]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/Downloads/지식재산대전_간판_전체컨펌.jpg")
    k = float(sys.argv[3]) if len(sys.argv) > 3 else 0.6
    if not sheets(folder): sys.exit("시트 jpg 없음: " + folder)
    ims = [Image.open(p).convert("RGB") for p in sheets(folder)]
    ims = [im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS) for im in ims]
    gap = 60
    o = Image.new("RGB", (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), "white")
    y = 0
    for im in ims: o.paste(im, (0, y)); y += im.height + gap
    o.save(out, quality=88)
    print("MERGE_OK", len(ims), o.size, [os.path.basename(p) for p in sheets(folder)])
