"""KOBC 출력 2단계: 렌더용 사본(r_*.ai)에서 판 영역만 실물 ppi CMYK TIFF(Japan Color 2001, dpi=ppi×10 → 1/10 시트에 제 크기)."""
import sys, time
from pathlib import Path
import fitz
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = Path(r"C:\mvv\tmp\kobc_out_140615")
ICC = open(r"C:\Windows\System32\spool\drivers\color\JapanColor2001Coated.icc", "rb").read()
MM = 72 / 25.4
for nm in ["등록데스크_발주", "콘솔가림막_목공_발주"]:
    rows = [l.split("\t") for l in (D / f"{nm}_pos.tsv").read_text(encoding="utf-8").splitlines()]
    pg = fitz.open(D / f"r_{nm}.ai")[0]
    aw, ah = float(rows[0][1]), float(rows[0][2])
    assert abs(pg.rect.width - aw) < 1 and abs(pg.rect.height - ah) < 1, (nm, pg.rect, aw, ah)
    dl = pg.get_displaylist()
    for k, ppi, *xy in rows[1:]:
        x0, y0, x1, y1 = map(float, xy); ppi = int(ppi)
        rw, rh = (x1 - x0) / MM * 10, (y1 - y0) / MM * 10
        px = round(rw / 25.4 * ppi); z = px / (x1 - x0); t = time.time()
        pix = dl.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(x0, y0, x1, y1), colorspace=fitz.csCMYK, alpha=False)
        im = Image.frombytes("CMYK", (pix.width, pix.height), pix.samples); del pix
        dst = D / f"t_{nm[:4]}_{k}.tif"
        im.save(dst, compression="tiff_adobe_deflate", icc_profile=ICC, dpi=(ppi * 10, ppi * 10))
        real_ppi = im.size[0] / (rw / 25.4)
        print(f"{nm} {k} 실물 {rw:.0f}x{rh:.0f}mm → {im.size[0]}x{im.size[1]}px 실물 {real_ppi:.1f}ppi {dst.stat().st_size/2**20:.0f}MB {time.time()-t:.0f}s", flush=True)
        del im
