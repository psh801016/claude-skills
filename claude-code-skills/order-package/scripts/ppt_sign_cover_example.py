"""간판 6장(14~19번)을 따로 표지(오늘 표지 복제) 아래로 맨 앞에 — ASURA님 2026-11-26 "표지를 하나 더 하고 그담에 내 걸 넣어, 섞인다고"."""
import copy
from pptx import Presentation
F = r"X:\[09.22. 10시] 2026 대한민국 지식재산대전\실행\13 현장설치물\★발주파일\★공감 발주\지식재산대전(공감).pptx"
p = Presentation(F); n0 = len(p.slides)
txt = lambda s: "".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
pic = lambda s: [sh for sh in s.shapes if sh.shape_type == 13]
assert n0 == 42 and "2026. 11. 26" in txt(p.slides[0]) and "2026. 11. 25" in txt(p.slides[19])
signs = list(range(13, 19))                       # 0 기준 13~18 = 14~19번
assert all(len(pic(p.slides[i])) == 1 and not txt(p.slides[i]).strip() for i in signs)
src = p.slides[0]; cov = p.slides.add_slide(src.slide_layout)
for ph in list(cov.placeholders): ph._element.getparent().remove(ph._element)
for sh in src.shapes: cov.shapes._spTree.append(copy.deepcopy(sh._element))
for rel in src.part.rels.values():               # 표지에 그림 등이 있으면 관계도 복사
    if "image" in rel.reltype: cov.part.rels.get_or_add(rel.reltype, rel._target)
lst = p.slides._sldIdLst; ids = list(lst)
order = [ids[-1]] + [ids[i] for i in signs]       # 새 표지 + 간판 6장
for e in order: lst.remove(e)
for i, e in enumerate(order): lst.insert(i, e)
p.save(F)
q = Presentation(F)
print("COVER_OK", n0, "->", len(q.slides), "| 1번:", txt(q.slides[0])[:40].replace("\n", " "), "| 2~7번 그림:", [len(pic(q.slides[i])) for i in range(1, 7)], "| 8번 표지:", "2026. 11. 26" in txt(q.slides[7]))
