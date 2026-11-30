// D-2 중소기업기술마켓 간판: 이름 아래에 한국발명진흥회 로고를 크게 (고객 2026-11-24 "중소기업기술마켓 네이밍 밑으로 진흥회로고를 크게")
// 로고 = 그 간판 오른쪽 위 작은 '로고R'(벡터)을 옮겨 키운다 — 한 간판에 같은 로고 두 번 안 되게 모서리 것은 없어진다.
// 흰 판 260x37mm 안: 위 여백 4 / 이름 높이 15 / 간격 3 / 로고 높이 11 (처음 이름 11·로고 15 → "로고를 좀더 작게 타이틀 크게" 2026-11-24) / 아래 여백 4. 가로는 흰 판 가운데.
// 이름 = 아이콘+글자 묶음(바깥 것). 안쪽 글자 묶음만 잡으면 아이콘이 제자리에 남는다(2026-11-24 첫 실행 실패) → 먼저 찾은 것만.
// 입력·출력 = C:/ip26/out/서울국제발명전시회_특별부스간판_D.ai (수정 전 사본 C:/ip26/D_before_logo.ai)
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, out = [];
var doc = app.open(File("C:/ip26/out/서울국제발명전시회_특별부스간판_D.ai"));
try {
    var L = doc.layers[0], top = [];
    for (var i = 0; i < L.pageItems.length; i++) { var it = L.pageItems[i]; if (it.parent === L && it.typename == "GroupItem" && Math.abs((it.geometricBounds[2] - it.geometricBounds[0]) / MM - 361) < 5) top.push(it); }
    top.sort(function (a, b) { return a.geometricBounds[0] - b.geometricBounds[0]; });
    var G = top[1], logo = null, nmG = null, panel = null;
    (function walk(x) { for (var q = 0; q < x.pageItems.length; q++) { var y = x.pageItems[q], b = y.geometricBounds, w = (b[2] - b[0]) / MM, h = (b[1] - b[3]) / MM;
        if (y.typename == "GroupItem" && y.name == "로고R") { logo = y; continue; }
        if (y.typename == "PathItem" && Math.abs(w - 260) < 3 && Math.abs(h - 37) < 2) panel = y;
        if (!nmG && y.typename == "GroupItem" && !y.clipped && y.parent.typename == "GroupItem" && !y.parent.clipped && h > 10 && h < 20 && w > 60 && w < 200) nmG = y;
        if (y.typename == "GroupItem") walk(y); } })(G);
    if (!logo || !nmG || !panel) throw new Error("못 찾음 logo" + !!logo + " name" + !!nmG + " panel" + !!panel);
    var P = panel.geometricBounds, cx = (P[0] + P[2]) / 2;
    function place(g, h, yTop) {
        var b = g.geometricBounds, k = h * MM / (b[1] - b[3]) * 100;
        g.resize(k, k, true, true, true, true, k, Transformation.CENTER);
        b = g.geometricBounds; g.translate(cx - (b[0] + b[2]) / 2, yTop - b[1]);
        b = g.geometricBounds; return Math.round((b[2] - b[0]) / MM * 10) / 10 + "x" + Math.round((b[1] - b[3]) / MM * 10) / 10;
    }
    out.push("이름 " + place(nmG, 15, P[1] - 4 * MM));
    out.push("로고 " + place(logo, 11, P[1] - 22 * MM));
    var o = new ExportOptionsJPEG(); o.qualitySetting = 85; o.artBoardClipping = true; o.horizontalScale = o.verticalScale = 100;
    doc.exportFile(File("C:/ip26/out/서울국제발명전시회_특별부스간판_D.jpg"), ExportType.JPEG, o);
    doc.save(); out.push("OK");
} catch (e) { out.push("ERROR " + e.message + " line " + e.line); }
doc.close(SaveOptions.DONOTSAVECHANGES);
var lf = File("C:/ip26/fix_D_logo.txt"); lf.encoding = "UTF-8"; lf.open("w"); lf.write(out.join("\n")); lf.close();
