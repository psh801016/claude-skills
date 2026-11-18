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
print("TEST_ORDER_PPT_OK")
