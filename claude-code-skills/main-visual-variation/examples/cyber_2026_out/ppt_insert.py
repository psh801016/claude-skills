"""사이버전 공감발주 PPT 맨 앞에 3D 차수(표지 1 + 품목 7) 넣기 — 기존 1번 표지 복제, 날짜·품목 줄만 바꿈(2026-11-26)."""
import copy
from pptx import Presentation
from PIL import Image
P = r"X:\[07.24. 11시] 26년 사이버전 콘퍼런스\실행\08 현장설치물\★발주파일" + "\\"
F = P + "사이버전_공감발주.pptx"
ITEMS = ["엘타워_무대백월", "엘타워_포토존5m", "SETEC_포토존3m", "SETEC_팀부스", "엘타워_등록데스크", "SETEC_등록데스크_3m", "엘타워_콘솔가림막"]
prs = Presentation(F); n0 = len(prs.slides); src = prs.slides[0]
assert src.shapes[1].text_frame.text.startswith("2026. 11. 25."), "맨 앞 표지가 예상과 다름"
def new_slide(layout):
    s = prs.slides.add_slide(layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    return s
cov = new_slide(src.slide_layout)
for sh in src.shapes: cov.shapes._spTree.append(copy.deepcopy(sh._element))
def setp(shape, text):
    r = shape.text_frame.paragraphs[0].runs; r[0].text = text
    for x in r[1:]: x.text = ""
setp(cov.shapes[1], "2026. 11. 26.(목) 공감 발주")
setp(cov.shapes[3], "11/27(금)까지 사무실로 보내주시면 감사하겠습니다")
setp(cov.shapes[4], "3D 출력물 : 무대백월 / 포토존 / 팀부스 / 등록데스크 / 콘솔가림막")
lay = prs.slides[1].slide_layout; SW, SH = prs.slide_width, prs.slide_height
for n in ITEMS:
    s = new_slide(lay); jp = P + "(사이버전)" + n + "_출.jpg"; w, h = Image.open(jp).size
    sc = min(SW / w, SH / h); pw, ph = int(w * sc), int(h * sc)
    s.shapes.add_picture(jp, (SW - pw) // 2, (SH - ph) // 2, pw, ph)
lst = prs.slides._sldIdLst; ids = list(lst)[n0:]
for i, e in enumerate(ids): lst.remove(e); lst.insert(i, e)
prs.save(F)
q = Presentation(F); print("장수", n0, "->", len(q.slides))
for i, s in enumerate(q.slides, 1):
    t = " / ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame and sh.text_frame.text)
    print(i, t[:120], [sh.image.size for sh in s.shapes if sh.shape_type == 13])
