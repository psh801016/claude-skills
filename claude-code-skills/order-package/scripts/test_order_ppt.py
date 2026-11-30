"""회귀: 발주 PPT 가 표지 + 품목 수만큼 나오고, 표지 문구가 설정대로 바뀌는지(2026-11-18 KOBC 공감발주 첫 제작에서 나온 형식).
임시 폴더에서만 돈다 — 실제 행사 폴더를 건드리지 않는다."""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
from pptx import Presentation

HERE = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    for n, size in [("A_출", (400, 300)), ("B_출", (1000, 200))]:
        Image.new("RGB", size, "white").save(d / f"{n}.jpg")
    cfg = {"folder": str(d), "out": "T_공감발주.pptx", "title": ["테스트", "행사"], "order": "2026. 1. 1.(목) 공감 발주",
           "contact": "담당자 : 홍길동 파트장 (010-0000-0000)", "due": "3일(토)까지 사무실로 부탁드립니다.", "note": "", "items": ["A_출", "B_출"]}
    (d / "c.json").write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([sys.executable, "-X", "utf8", str(HERE / "order_ppt.py"), str(d / "c.json")], capture_output=True, text=True, encoding="utf-8")
    assert "ORDER_PPT_OK 3" in r.stdout, r.stdout + r.stderr
    p = Presentation(d / "T_공감발주.pptx")
    txt = p.slides[0].shapes[1].text_frame.text
    assert "홍길동" in txt and "3일(토)" in txt and "정소연" not in txt and "28일" not in txt, txt
    assert str(Path(d)) in r.stdout and not (HERE.parent / "assets" / "T_공감발주.pptx").exists()
    # 기존 PPT 에 추가 발주(2026-11-24 토양: 표지 없이 2D팀 표지 뒤에 끼워 넣어 반려 "표지도 새로 넣어야지 / 이거 학습시켜놨잖아")
    # 새 표지(기존 표지 복제, 날짜 줄만) + 품목이 맨 앞, 기존 표지는 그 뒤. 표지 문구 없으면 멈춤. BOM 설정도 읽힘.
    Image.new("RGB", (300, 300), "white").save(d / "C_출.jpg")
    base = {"folder": str(d), "existing": "T_공감발주.pptx", "items": ["C_출"]}
    (d / "i.json").write_text(json.dumps(base, ensure_ascii=False), encoding="utf-8-sig")
    r = subprocess.run([sys.executable, "-X", "utf8", str(HERE / "order_ppt.py"), str(d / "i.json")], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode != 0 and "새 표지" in r.stderr and len(Presentation(d / "T_공감발주.pptx").slides) == 3, r.stdout + r.stderr
    (d / "i.json").write_text(json.dumps({**base, "order": "2026. 1. 2.(금) 공감 발주"}, ensure_ascii=False), encoding="utf-8-sig")
    r = subprocess.run([sys.executable, "-X", "utf8", str(HERE / "order_ppt.py"), str(d / "i.json")], capture_output=True, text=True, encoding="utf-8")
    assert "ORDER_PPT_OK 5" in r.stdout, r.stdout + r.stderr
    p = Presentation(d / "T_공감발주.pptx")
    t0, t2 = p.slides[0].shapes[1].text_frame.text, p.slides[2].shapes[1].text_frame.text
    assert "1. 2.(금)" in t0 and "홍길동" in t0 and "1. 1.(목)" in t2, (t0, t2)
    s1 = p.slides[1]; pic = s1.shapes[0]
    assert len(s1.placeholders) == 0 and pic.width == pic.height == p.slide_height, (pic.width, pic.height)
print("TEST_ORDER_PPT_OK")
