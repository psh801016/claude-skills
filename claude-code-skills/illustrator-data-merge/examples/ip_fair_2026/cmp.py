"""원본 사본과 _출.ai 를 같은 배율로 그려 차이 비교 + PDF 층에 글자·RGB 그림 수 확인."""
import fitz, sys, numpy as np
from PIL import Image
a, b = sys.argv[1], sys.argv[2]
pa, pb = fitz.open(a)[0], fitz.open(b)[0]
assert abs(pa.rect.width - pb.rect.width) < 1 and abs(pa.rect.height - pb.rect.height) < 1, (pa.rect, pb.rect)
z = 1600 / pa.rect.width
ia = np.asarray(Image.frombytes("RGB", *(lambda p: ((p.width, p.height), p.samples))(pa.get_pixmap(matrix=fitz.Matrix(z, z))))).astype(int)
ib = np.asarray(Image.frombytes("RGB", *(lambda p: ((p.width, p.height), p.samples))(pb.get_pixmap(matrix=fitz.Matrix(z, z))))).astype(int)
d = np.abs(ia - ib).max(2)
big = (d > 60).mean() * 100
txt = len(pb.get_text().strip())
rgb = sum(1 for i in pb.get_image_info() if "RGB" in str(i.get("cs-name")))
print(f"CMP {b.split('/')[-1]} 차이>60 픽셀 {big:.2f}% · 평균차 {d.mean():.1f} · 출력 글자 {txt} · RGB 그림 {rgb}")
Image.fromarray(np.hstack([ia, ib]).astype("uint8")).save(sys.argv[3])
