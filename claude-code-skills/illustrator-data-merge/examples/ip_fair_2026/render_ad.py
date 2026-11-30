"""A·D 간판 출력 그림: 원본(.ai 의 PDF 층)에서 간판 293x75·켈지 95x20 클리핑 상자만 실물 72ppi CMYK TIFF 로 뽑는다(일러 없이).
72ppi = 작년 이 행사 간판 출력(기본부스_블랙옥타간판_출 8306px/2931mm) 그대로. 위치표 pos_<키>.tsv 는 build_out_ad.jsx 가 대조한다."""
import fitz, sys, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
MM, SCALE, PPI = 72 / 25.4, 10, 72
ICC = open(r"C:\Windows\System32\spool\drivers\color\JapanColor2001Coated.icc", "rb").read()
SIZES = [(293, 75, "S"), (95, 20, "K")]
FILES = {"A1": "대한민국발명특허대전_기본부스간판_A(1~31)", "A2": "대한민국발명특허대전_기본부스간판_A(32~58)",
         "A3": "대한민국발명특허대전_기본부스간판_A(59~91)", "D": "서울국제발명전시회_특별부스간판_D",
         "B": "서울국제발명전시회_기본부스간판_B", "C1": "서울국제발명전시회_기본부스간판_C(1~40)", "C2": "서울국제발명전시회_기본부스간판_C(41~82)",
         "C3": "서울국제발명전시회_기본부스간판_C(83~134)", "C4": "서울국제발명전시회_기본부스간판_C(135~173)", "C5": "서울국제발명전시회_기본부스간판_C(174~212)"}
EXPECT = {"A1": (58, 1), "A2": (52, 0), "A3": (48, 0), "D": (5, 1),   # B·C = 2026-11-26 고객 최종 수량 (B 59, C 258)
          "B": (59, 1), "C1": (51, 1), "C2": (47, 0), "C3": (61, 0), "C4": (48, 0), "C5": (51, 0)}

def boxes(pg):
    s = {}
    for d in pg.get_drawings(extended=True):
        if d.get("type") != "clip": continue
        r = d["scissor"]
        for w, h, k in SIZES:
            if abs(r.width / MM - w) < 0.3 and abs(r.height / MM - h) < 0.3:
                s[(round(r.x0, 1), round(r.y0, 1))] = (k, r)
    return sorted(s.values(), key=lambda t: (t[0], round(t[1].y0), t[1].x0))

for key in (sys.argv[1:] or FILES):
    src = f"C:/ip26/out/{FILES[key]}.ai"; od = f"C:/ip26/outA/{key}"; os.makedirs(od, exist_ok=True)
    pg = fitz.open(src)[0]; bx = boxes(pg)
    ns, nk = sum(k == "S" for k, _ in bx), sum(k == "K" for k, _ in bx)
    assert (ns, nk) == EXPECT[key], (key, ns, nk)
    dl = pg.get_displaylist(); rows = [f"AB\t{pg.rect.width}\t{pg.rect.height}"]
    cnt = {"S": 0, "K": 0}
    for k, r in bx:
        i = cnt[k]; cnt[k] += 1
        px = round(r.width / MM * SCALE / 25.4 * PPI); z = px / r.width
        pix = dl.get_pixmap(matrix=fitz.Matrix(z, z), clip=r, colorspace=fitz.csCMYK, alpha=False)
        im = Image.frombytes("CMYK", (pix.width, pix.height), pix.samples)
        im.save(f"{od}/{k}{i}.tif", compression="tiff_adobe_deflate", icc_profile=ICC, dpi=(PPI * SCALE, PPI * SCALE))
        rows.append(f"{k}{i}\t{r.x0}\t{r.y0}\t{r.x1}\t{r.y1}")
    open(f"{od}/pos.tsv", "w", encoding="utf-8").write("\n".join(rows))
    print("RENDER_OK", key, ns, nk, im.size, flush=True)
