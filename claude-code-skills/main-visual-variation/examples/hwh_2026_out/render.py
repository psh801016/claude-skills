"""HUF 출력 2단계: 렌더용 사본(r_*.ai)에서 판 영역만 실물 ppi CMYK TIFF(Japan Color 2001). dpi=ppi*실물/시트 → 일러에서 판 크기에 맞춰 다시 맞춤."""
import os, sys, time
from pathlib import Path
import fitz
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = Path(os.environ.get("OUT_DIR", r"C:\mvv\tmp\hwh_out"))  # 다른 행사: OUT_DIR=작업폴더
ICC = open(r"C:\Windows\System32\spool\drivers\color\JapanColor2001Coated.icc", "rb").read()
for nm in sys.argv[1:] or ["포토존_홍보부스", "등록데스크", "콘솔가림막"]:
    rows = [l.split("\t") for l in (D / f"{nm}_pos.tsv").read_text(encoding="utf-8").splitlines()]
    pg = fitz.open(D / f"r_{nm}.ai")[0]
    aw, ah = float(rows[0][1]), float(rows[0][2]); s = pg.rect.width / aw
    assert abs(pg.rect.height / ah - s) < 0.01 * s, (nm, pg.rect, aw, ah)
    dl = pg.get_displaylist()
    pg.get_pixmap(matrix=fitz.Matrix(1200 / pg.rect.width, 1200 / pg.rect.width)).save(D / f"prev_r_{nm}.png")
    for k, ppi, rw, rh, *xy in rows[1:]:
        x0, y0, x1, y1 = (float(v) * s for v in xy); ppi = int(ppi); rw, rh = float(rw), float(rh)
        px = round(rw / 25.4 * ppi); z = px / (x1 - x0); t = time.time()
        pix = dl.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(x0, y0, x1, y1), colorspace=fitz.csCMYK, alpha=False)
        im = Image.frombytes("CMYK", (pix.width, pix.height), pix.samples); del pix
        dst = D / f"t_{nm}_{k}.tif"
        im.save(dst, compression="tiff_adobe_deflate", icc_profile=ICC, dpi=(ppi, ppi))
        print(f"{nm} {k} 실물 {rw:.0f}x{rh:.0f}mm → {im.size[0]}x{im.size[1]}px 실물 {im.size[0]/(rw/25.4):.1f}x{im.size[1]/(rh/25.4):.1f}ppi {dst.stat().st_size/2**20:.0f}MB {time.time()-t:.0f}s", flush=True)
        del im
