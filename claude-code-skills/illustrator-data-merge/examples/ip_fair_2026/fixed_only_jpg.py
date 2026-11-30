# 고친 간판만 모은 확인용 jpg (ASURA님이 요청할 때만 — 전체 컨펌 jpg 는 merge_confirm.py 로 따로 항상 만든다, SKILL 12-17)
# 시트 jpg(C:/ip26/out, 72ppi)에서 간판 칸을 오려 2열로 붙인다. 칸 위치 = CSV 순서(행 우선, 한 줄 10장), 행 높이는 파란 띠로 찾는다.
# 2026-11-24 '간판 확인 사항.pptx' 반영분(A 이름 4건 + 로고 2건)에 처음 씀.
import csv, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/ip26/out"
PER_ROW = 10

def runs(ix, gap=3):
    o, s, p = [], ix[0], ix[0]
    for v in ix[1:]:
        if v > p + gap: o.append((s, p)); s = v
        p = v
    return o + [(s, p)]

def grid(img):
    a = np.asarray(img).astype(int)
    m = (a.max(2) - a.min(2)) > 80          # 띠 = 채도 높은 색(A 파랑·B 주황·C 초록 공통, 2026-11-25 B·C 에 처음 씀)
    R = runs(np.where(m.sum(1) > img.size[0] * 0.2)[0])
    rows = [(R[i][0], R[i + 1][1]) for i in range(0, len(R) - 1, 2)]        # 띠 위·아래 한 쌍 = 간판 한 줄
    y0, y1 = R[0]                                                           # 위 띠만 (흰 판 포함하면 열을 못 찾음)
    c0, c1 = max(runs(np.where(m[y0:y1].sum(0) > (y1 - y0) * 0.5)[0], gap=40), key=lambda r: r[1] - r[0])   # C 초록 띠는 무늬로 군데군데 끊겨 첫 조각만 잡혔다(2026-11-25) → 가장 긴 덩어리
    return rows, c0, (c1 - c0 + 1) / PER_ROW

def crop(sheet, booth):
    rs = list(csv.DictReader(open(os.path.join(W, "csv", sheet + ".csv"), encoding="utf-8-sig")))
    i = [r["부스번호"] for r in rs].index(booth); n = sum(r["부스번호"] == booth for r in rs)
    img = Image.open(os.path.join(OUT, sheet + ".jpg")).convert("RGB")
    rows, c0, pitch = grid(img)
    assert len(rows) == (len(rs) + PER_ROW - 1) // PER_ROW, (sheet, len(rows), len(rs))
    y0, y1 = rows[i // PER_ROW]; x0 = c0 + pitch * (i % PER_ROW)
    return img.crop((int(x0) - 4, y0 - 30, int(x0 + pitch) + 4, y1 + 6)), n

def build(items, out, k=1.4, cols=2):
    font = ImageFont.truetype("C:/Windows/Fonts/malgunbd.ttf", 30)
    tiles = []
    for sheet, booth, note in items:
        im, n = crop(sheet, booth)
        im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        t = Image.new("RGB", (im.width, im.height + 50), "white"); t.paste(im, (0, 50))
        ImageDraw.Draw(t).text((4, 6), "%s  %s  (%d장)" % (booth, note, n), fill=(200, 0, 0), font=font)
        tiles.append(t)
    tw, th, g = max(t.width for t in tiles), max(t.height for t in tiles), 40
    nr = (len(tiles) + cols - 1) // cols
    o = Image.new("RGB", (cols * tw + (cols + 1) * g, nr * th + (nr + 1) * g), "white")
    for j, t in enumerate(tiles): o.paste(t, (g + (j % cols) * (tw + g), g + (j // cols) * (th + g)))
    o.save(out, quality=90)
    return o.size

if __name__ == "__main__":
    assert runs([1, 2, 3, 10, 11]) == [(1, 3), (10, 11)]
    A1, A2, A3 = ("대한민국발명특허대전_기본부스간판_A(%s)" % s for s in ("1~31", "32~58", "59~91"))
    items = [(A1, "A-5", "한국조폐공사 로고 추가"), (A1, "A-24", "오가노플러스 로고 추가"),
             (A1, "A-27", "영문 수정"), (A2, "A-33", "K-water"),
             (A2, "A-40", "LiMAX Co., Ltd."), (A3, "A-88", "영문 수정")]
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Downloads/지식재산대전_간판_수정분_1124_2.jpg")
    print("FIXED_OK", build(items, out), out)
