"""기존 환황해 공감발주 PPT 맨 앞에 3D 목공 차수(표지 1 + 품목 3) 넣기. 표지는 기존 1번 표지 서식을 그대로 복제하고 날짜·품목 줄만 바꾼다."""
import copy, sys
from pptx import Presentation
from pptx.util import Emu
from PIL import Image
P = r"X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/05 현장설치물/★발주파일/"
F = P + "환황해포럼(공감발주).pptx"
ITEMS = ["포토존_홍보부스", "등록데스크", "콘솔가림막"]
prs = Presentation(F)
n0 = len(prs.slides)
assert prs.slides[0].shapes[1].text_frame.text.startswith("2026. 11. 22."), "기존 맨 앞 표지가 예상과 다름"
src = prs.slides[0]
def new_slide(layout):
    s = prs.slides.add_slide(layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    return s
# 표지
cov = new_slide(src.slide_layout)
for sh in src.shapes: cov.shapes._spTree.append(copy.deepcopy(sh._element))
tf = cov.shapes[1].text_frame
p0 = tf.paragraphs[0]; r0 = p0.runs
p0.runs[0].text = "2026. 11. 23.(월) 공감 발주"
for r in r0[1:]: r.text = ""
# 품목 줄(3D 목공) — '현수막 돌돌' 줄 서식 복제해 그 아래에
pr = tf.paragraphs[2]; newp = copy.deepcopy(pr._p); pr._p.addnext(newp)
from pptx.text.text import _Paragraph
np_ = _Paragraph(newp, pr._parent); np_.runs[0].text = "3D 목공 출력물 : 포토존·홍보부스 / 등록데스크 / 콘솔가림막"
for r in np_.runs[1:]: r.text = ""
# 품목 장
lay = prs.slides[1].slide_layout
SW, SH = prs.slide_width, prs.slide_height
for n in ITEMS:
    s = new_slide(lay); jp = P + n + "_출.jpg"; w, h = Image.open(jp).size
    sc = min(SW / w, SH / h); pw, ph = int(w * sc), int(h * sc)
    s.shapes.add_picture(jp, (SW - pw) // 2, (SH - ph) // 2, pw, ph)
# 새 4장을 맨 앞으로
lst = prs.slides._sldIdLst; ids = list(lst)[n0:]
for i, e in enumerate(ids): lst.remove(e); lst.insert(i, e)
prs.save(F)
q = Presentation(F)
print("장수", n0, "→", len(q.slides))
for i, s in enumerate(q.slides, 1):
    t = " / ".join(sh.text_frame.text.replace("\n", " | ") for sh in s.shapes if sh.has_text_frame)
    im = [sh.image.size for sh in s.shapes if sh.shape_type == 13]
    print(i, t[:150], im)
