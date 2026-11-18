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
import json, sys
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


if __name__ == "__main__":
    build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
