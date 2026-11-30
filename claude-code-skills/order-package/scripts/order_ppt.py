"""발주 PPT 만들기 — 표지 1장(템플릿 서식 그대로) + 품목 jpg 한 장씩(슬라이드에 꽉 맞춰 가운데).

사용: python -X utf8 order_ppt.py <설정.json>
설정 = {
  "folder":  "<행사>\09 현장설치물\★발주파일",      # jpg 를 읽고 pptx 를 저장할 곳
  "out":     "<행사약칭>_공감발주.pptx",
  "title":   ["2026 KOBC BADA", "컨퍼런스"],        # 표지 제목 두 줄
  "order":   "2026. 11. 18.(수) 공감 발주",
  "contact": "담당자 : 정소연 파트장 (010-4596-1668)",
  "due":     "20일(금)까지 사무실로 부탁드립니다.",
  "note":    "스카시는 가능한 한 빠르게 제작 부탁드립니다.",   # 없으면 "" (빈 줄로 남음)
  "items":   ["등록데스크_출", "콘솔가림막_목공_출", "스카시_출"]  # 슬라이드 순서, 확장자 없이(.jpg)
}
표지 노란 강조 안내문("※저희 행사가 많이 겹쳐서 …")은 템플릿 그대로 둔다.
성공 시 마지막 줄 ORDER_PPT_OK <슬라이드 수> <경로>. 실패는 예외로 멈춘다(빈 파일 저장 안 함).
"""
import copy, json, sys
from pathlib import Path
from pptx import Presentation
from PIL import Image

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "order_template.pptx"


def setp(par, text):
    rs = par.runs
    rs[0].text = text
    for r in rs[1:]:
        r._r.getparent().remove(r._r)


def build(cfg):
    folder = Path(cfg["folder"])
    jpgs = [folder / f"{n}.jpg" for n in cfg["items"]]
    miss = [str(j) for j in jpgs if not j.exists()]
    if miss:
        raise SystemExit("jpg 없음: " + ", ".join(miss))
    p = Presentation(TEMPLATE)
    if len(p.slides) != 1:
        raise SystemExit(f"템플릿 슬라이드 {len(p.slides)}장 — 표지 1장이어야 함")
    s = p.slides[0]
    t = [sh for sh in s.shapes if sh.name == "제목 1"][0].text_frame.paragraphs[0].runs
    t[0].text, t[1].text = cfg["title"]
    ps = [sh for sh in s.shapes if sh.name == "부제목 2"][0].text_frame.paragraphs
    setp(ps[0], cfg["order"]); setp(ps[1], cfg["contact"]); setp(ps[3], cfg["due"])
    if cfg.get("note"):
        setp(ps[4], cfg["note"])
    else:
        for r in list(ps[4].runs):
            r._r.getparent().remove(r._r)
    blank = [l for l in p.slide_layouts if l.name == "빈 화면"][0]
    SW, SH = p.slide_width, p.slide_height
    for j in jpgs:
        w, h = Image.open(j).size
        sc = min(SW / w, SH / h)
        pw, ph = int(w * sc), int(h * sc)
        p.slides.add_slide(blank).shapes.add_picture(str(j), (SW - pw) // 2, (SH - ph) // 2, pw, ph)
    out = folder / cfg["out"]
    p.save(out)
    n = len(Presentation(out).slides)
    if n != 1 + len(jpgs):
        raise SystemExit(f"슬라이드 수 {n} ≠ {1 + len(jpgs)}")
    print(f"ORDER_PPT_OK {n} {out}")


def insert(cfg):
    """기존 PPT 에 품목 장 끼워 넣기(2026-11-23 환황해 "기존에 있을꺼야", 11-24 토양 3D 추가).
    설정 = {"folder", "existing": "<기존.pptx>", "after": 1(이 장 뒤에, 표지=1), "items": [...]} — 원본 백업은 호출 전에."""
    folder = Path(cfg["folder"]); out = folder / cfg["existing"]
    jpgs = [folder / f"{n}.jpg" for n in cfg["items"]]
    miss = [str(j) for j in jpgs if not j.exists()]
    if miss:
        raise SystemExit("jpg 없음: " + ", ".join(miss))
    p = Presentation(out); n0 = len(p.slides)
    lay = p.slides[-1].slide_layout  # 기존 품목 장과 같은 레이아웃, 자리표시자는 지움
    SW, SH = p.slide_width, p.slide_height
    ids = p.slides._sldIdLst
    pos = cfg.get("after", 1)
    if not cfg.get("order") and not cfg.get("no_cover"):  # 2026-11-24 토양: 표지 없이 기존 표지 뒤에 끼워 넣어 반려("이거 학습시켜놨잖아")
        raise SystemExit("추가 발주는 새 표지 필수 — 설정에 \"order\": \"YYYY. MM. DD.(요일) 공감 발주\" (ASURA님이 표지 없이 넣으라 할 때만 \"no_cover\": true)")
    if cfg.get("order"):  # 새 차수: 기존 표지를 복제해 '공감 발주' 줄만 바꾸고 맨 앞에(2026-11-24 토양 "표지도 새로 넣어야지")
        src = p.slides[0]; c = p.slides.add_slide(src.slide_layout)
        for ph in list(c.placeholders):
            ph._element.getparent().remove(ph._element)
        for el in src.shapes._spTree.iterchildren():
            if el.tag.split("}")[-1] in ("sp", "grpSp", "cxnSp"):
                c.shapes._spTree.append(copy.deepcopy(el))
        hit = [par for sh in c.shapes if sh.has_text_frame for par in sh.text_frame.paragraphs if "공감 발주" in par.text]
        if len(hit) != 1:
            raise SystemExit(f"표지에 '공감 발주' 줄 {len(hit)}개")
        setp(hit[0], cfg["order"])
        el = ids[-1]; ids.remove(el); ids.insert(0, el); pos = 1; n0 += 1
    for k, j in enumerate(jpgs):
        s = p.slides.add_slide(lay)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
        w, h = Image.open(j).size
        sc = min(SW / w, SH / h); pw, ph_ = int(w * sc), int(h * sc)
        s.shapes.add_picture(str(j), (SW - pw) // 2, (SH - ph_) // 2, pw, ph_)
        el = ids[-1]; ids.remove(el); ids.insert(pos + k, el)
    p.save(out)
    n = len(Presentation(out).slides)
    if n != n0 + len(jpgs):
        raise SystemExit(f"슬라이드 수 {n} ≠ {n0 + len(jpgs)}")
    print(f"ORDER_PPT_OK {n} {out}")


if __name__ == "__main__":
    c = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))  # PowerShell Set-Content utf8 는 BOM 을 붙임
    insert(c) if c.get("existing") else build(c)
