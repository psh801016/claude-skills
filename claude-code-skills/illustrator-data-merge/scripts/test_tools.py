"""일러 없이 도는 회귀 테스트 — 2026-10-21 부산 부스간판 32장 작업에서 터진 것들.

사고 배경:
- 한 줄 코드 중간에 `//` 주석을 넣어 그 뒤 `}` 까지 주석이 됐고, 일러에서 'catch/finally without try' 로
  스크립트가 아예 안 돌았다(fix_wing.jsx). 일러를 띄우기 전에 잡았어야 했다 → 모든 .jsx 문법 검사.
- ExtendScript 에 없는 `Array.indexOf` 를 써서 reorder.jsx 가 'is not a function' 으로 멈췄다 → 배열 indexOf 금지 검사.
- 다른 파일 날개 디자인을 벡터 복제하면 반투명·겹침이 빠져서 대지를 CMYK TIFF 로 뽑기로 했다
  → render_artboard_tif.py 가 실물 픽셀 수·CMYK·축척 dpi 를 맞게 쓰는지.
실행: py -3 test_tools.py   (node 필요 — 없으면 문법 검사만 건너뛰고 알린다)
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz
from PIL import Image

HERE = Path(__file__).resolve().parent
JSX = sorted(list(HERE.glob("*.jsx")) + list((HERE.parent / "examples").rglob("*.jsx")))


def test_jsx_syntax():
    node = shutil.which("node")
    if not node:
        print("SKIP 문법 검사: node 없음")
        return
    bad = []
    for f in JSX:
        src = f.read_text(encoding="utf-8-sig")
        r = subprocess.run([node, "-e", "new Function(require('fs').readFileSync(process.argv[1],'utf8').replace(/^\\uFEFF/,''))", str(f)],
                           capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            bad.append(f"{f.name}: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.returncode}")
    assert not bad, "문법 오류:\n" + "\n".join(bad)
    print(f"OK 문법 {len(JSX)}개")


def test_no_array_indexof():
    # 문자열 indexOf 는 ES3 에도 있다. 배열에 쓰던 꼴(tops.indexOf / arr.indexOf(숫자변수))만 막는다.
    pat = re.compile(r"\b(tops|arr|list|names|seen)\.indexOf\(")
    hits = [f"{f.name}:{i}" for f in JSX for i, line in enumerate(f.read_text(encoding="utf-8-sig").splitlines(), 1)
            if pat.search(line) and "//" not in line.split("indexOf")[0]]
    assert not hits, "배열 indexOf (ExtendScript 에 없음): " + ", ".join(hits)
    print("OK 배열 indexOf 없음")


def test_render_artboard_tif():
    sys.path.insert(0, str(HERE))
    import render_artboard_tif as rt
    d = Path(tempfile.mkdtemp())
    pdf = d / "face.pdf"
    doc = fitz.open()
    pg = doc.new_page(width=45 * 72 / 25.4, height=323 * 72 / 25.4)       # 1/10 축척 날개 한 면 45x323mm
    pg.draw_rect(pg.rect, color=None, fill=(0.0, 0.3, 0.7))
    pg.insert_text((20, 400), "2026", fontsize=40, color=(1, 1, 1))
    doc.save(pdf)
    out = d / "face.tif"
    size, w, h = rt.render(str(pdf), 1, 450, 120, 10, str(out))
    im = Image.open(out)
    assert im.mode == "CMYK", im.mode
    assert abs(im.size[0] - round(450 / 25.4 * 120)) <= 1, im.size
    assert abs(im.size[1] / im.size[0] - 323 / 45) < 0.01, im.size
    assert round(im.info["dpi"][0]) == 1200, im.info.get("dpi")             # 1/10 문서에 넣으면 45mm 로 들어간다
    assert abs(im.size[0] / im.info["dpi"][0] * 25.4 - 45) < 0.2
    print(f"OK 대지 TIFF {im.size} CMYK dpi {float(im.info['dpi'][0]):.0f}")


def test_two_line_leading():
    """지식재산대전 2026-11-23: 두 줄 이름이 틀의 한 줄용 줄 간격을 물려받아 흰 판·바미싱 여백을 넘었다.
    setText 가 두 줄일 때 줄 간격을 크기×1.05 로 고정하는지, ExtendScript 예약 전역 name 을 예시에서 안 쓰는지 본다."""
    import re
    src = (HERE / "fill_template.jsx").read_text(encoding="utf-8-sig")
    body = src[src.index("function setText"):src.index("function canvasBounds")]
    assert "ca.leading = ca.size * 1.2" in body, "여러 줄 줄 간격(1.2배) 고정이 빠짐"
    ex = HERE.parent / "examples" / "ip_fair_2026" / "run_fill.jsx"
    if ex.exists():
        assert not re.search(r"\bvar[^;]*\bname\s*=", ex.read_text(encoding="utf-8-sig")), "전역 name 변수 사용 (Adobe Illustrator 로 바뀜)"
    print("OK 두 줄 줄 간격 고정")


def test_line_break_rules():
    """지식재산대전 2026-11-23 반려: 긴 이름 41장이 한 줄로 작게, 두 줄은 'Korea / Fire Industry…'처럼 쏠림.
    setText 가 띄어쓰기마다 실측 + 같은 크기면 고른 줄 + 세 줄 후보를 갖는지, 예전 BREAK_RATIO 규칙이 돌아오지 않았는지 본다."""
    body = (HERE / "fill_template.jsx").read_text(encoding="utf-8-sig")
    body = body[body.index("function setText"):body.index("function canvasBounds")]
    assert "BREAK_RATIO" not in body, "예전 '절반 넘게 줄 때만 두 줄' 규칙이 돌아옴"
    assert "oneLine" in body and "NOBREAK" in body and "outlineBounds(tf)" in body, "작년 관행 규칙(한줄 칸·줄 끝 금지어·윤곽 기준 가운데) 빠짐"
    assert "r2 < 0.5 && words.length >= 4" not in body and "p1 + \"\r\" + p2 + \"\r\" + p3" not in body, "세 줄 나눔이 돌아옴 (반려)"
    print("OK 줄 나눔 규칙")


if __name__ == "__main__":
    test_jsx_syntax()
    test_no_array_indexof()
    test_render_artboard_tif()
    test_two_line_leading()
    test_line_break_rules()
    print("전부 통과")
