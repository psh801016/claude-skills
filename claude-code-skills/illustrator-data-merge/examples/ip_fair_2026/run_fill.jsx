// 2026 지식재산대전 기본부스 간판 채우기 — C:/ip26/job.txt 한 줄 = "CSV 경로|결과 이름|제목"
// 결과는 매번 틀(C:/ip26/틀.ai)에서 새로: 틀 열기 → C:/ip26/out/<이름>.ai 로 저장 → fillTemplate → 틀 지우기 → 묶음 제목 → 덤프·jpg → 저장
// (긴 한글 경로 saveAs 오류 8700 회피 — X: 납품은 bash 로 복사)
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
$.global.FT_NO_MAIN = true;
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/fill_template.jsx"));
var ST_MM = MM;
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/sign_tools.jsx"));
var jf = File("C:/ip26/job.txt"); jf.encoding = "UTF-8"; jf.open("r"); var jobs = jf.read().replace(/^\uFEFF/, "").split(/\r?\n/); jf.close();
var out = [];
Folder("C:/ip26/out").create();
for (var j = 0; j < jobs.length; j++) {
    if (!jobs[j]) continue;
    var p = jobs[j].split("|"), csv = File(p[0]), oname = p[1], title = p[2];
    var doc = app.open(File("C:/ip26/틀.ai"));
    try {
        doc.saveAs(File("C:/ip26/out/" + oname + ".ai"));
        var t0 = new Date(), n = fillTemplate(doc, csv);
        out.push("== " + oname + " n=" + n + " sec=" + (new Date() - t0) / 1000);
        var L = doc.layers[0], top = kids(L);
        for (var i = 0; i < top.length; i++) if (/^틀/.test(top[i].name)) top[i].remove();
        var res = doc.pageItems.getByName("자동생성"), cards = kids(res);
        // 로고 간판: 로고 + 이름(+ 구분선 + 영문)을 한 덩어리로 흰 판 가운데에, 사이 간격 일정 (ASURA님 2026-11-23 "로고 들어간 거 너무 좌측 쏠림 아녀?")
        for (var lc = 0; lc < cards.length; lc++) {
            var logo = null, parts = [], clipB = null;
            (function walk(x) { var k = kids(x); for (var q = 0; q < k.length; q++) {
                var it = k[q];
                if (it.typename == "GroupItem") { if (it.clipped && !clipB) for (var z = 0; z < it.pathItems.length; z++) if (it.pathItems[z].clipping) clipB = it.pathItems[z].geometricBounds; walk(it); }
                else if (it.typename == "RasterItem" && (it.geometricBounds[2] - it.geometricBounds[0]) < 240 * MM) logo = it;   // 대만관 로고 105mm — 100 미만 조건이라 빠졌다
                else if (it.typename == "TextFrame" && !/^[A-D]-\d/.test(it.contents) && !/^2026 /.test(it.contents) && it.contents) parts.push(it);
                else if (it.typename == "PathItem" && (it.geometricBounds[2] - it.geometricBounds[0]) < 2 * MM && (it.geometricBounds[1] - it.geometricBounds[3]) > 10 * MM) parts.push(it);
            } })(cards[lc]);
            if (logo && clipB && !parts.length) {
                // 로고만 들어가는 간판(대만관 TIA): 왼쪽 위 깃발 심볼 때문에 로고 전체를 가운데 두면 'Taiwan' 글자가 오른쪽으로 쏠려 보였다
                // (ASURA님 2026-11-23) → 'Taiwan' 글자 가운데(로고 폭의 62.46%, tia.tif 실측)를 흰 판 가운데(146.5)에. 세로는 심볼이 판 밖으로 나가므로 그대로.
                var tb0 = logo.geometricBounds;
                logo.translate(clipB[0] + 146.5 * MM - (tb0[0] + (tb0[2] - tb0[0]) * 0.6246), 0);
                continue;
            }
            if (!logo || !parts.length || !clipB) continue;
            // 로고를 흰 판(높이 37) 안에서 키운다: 국문|영문 있는 A 는 높이 26·폭 95 이하, 이름 한 줄(B) 은 높이 31 이하 — 작으면 묶음 가운데여도 쏠려 보였다
            var lb = logo.geometricBounds, lw = lb[2] - lb[0], lh = lb[1] - lb[3], tH = (parts.length > 1 ? 26 : 31) * MM, kk = Math.min(tH / lh, 95 * MM / lw) * 100;
            logo.resize(kk, kk, true, true, true, true, kk, Transformation.CENTER);
            lb = logo.geometricBounds; logo.translate(0, (clipB[1] - 46.35 * MM) - (lb[1] + lb[3]) / 2);   // 판 세로 가운데
            var seq = [logo].concat(parts), ws = [], bs = [];
            seq.sort(function (a, b) { return a.geometricBounds[0] - b.geometricBounds[0]; });
            for (var si = 0; si < seq.length; si++) {
                var gb = seq[si].typename == "TextFrame" ? (function (t) { var o = t.duplicate().createOutline(), b = o.geometricBounds; o.remove(); return b; })(seq[si]) : seq[si].geometricBounds;
                bs.push(gb); ws.push(gb[2] - gb[0]);
            }
            var tot = 0;
            for (si = 0; si < seq.length; si++) tot += ws[si] + (si == 0 ? 0 : (si == 1 ? 12 : 8) * MM);
            // 묶음이 흰 판(260) 안 244mm 를 넘으면 로고·글자를 같은 비율로 줄인다(구분선·간격은 그대로).
            // 2026-11-24 A-5 조폐공사(가로 3:1)·A-24 오가노플러스(8:1) 로고가 판 밖으로 나가 반려 — 나우메이드(244)는 딱 맞아 안 걸렸다
            var MAXW = 244 * MM;
            if (tot > MAXW) {
                var wsum = 0; for (si = 0; si < seq.length; si++) if (seq[si].typename != "PathItem") wsum += ws[si];
                var sc = (wsum - (tot - MAXW)) / wsum * 100;
                for (si = 0; si < seq.length; si++) if (seq[si].typename != "PathItem") seq[si].resize(sc, sc, true, true, true, true, sc, Transformation.CENTER);
                tot = 0;
                for (si = 0; si < seq.length; si++) {
                    var gb2 = seq[si].typename == "TextFrame" ? (function (t) { var o = t.duplicate().createOutline(), b = o.geometricBounds; o.remove(); return b; })(seq[si]) : seq[si].geometricBounds;
                    bs[si] = gb2; ws[si] = gb2[2] - gb2[0]; tot += ws[si] + (si == 0 ? 0 : (si == 1 ? 12 : 8) * MM);
                }
            }
            var x = clipB[0] + 146.5 * MM - tot / 2;
            for (si = 0; si < seq.length; si++) {
                if (si) x += (si == 1 ? 12 : 8) * MM;
                seq[si].translate(x - bs[si][0], 0); x += ws[si];
            }
        }
        // 덤프: 장마다 글자(위 띠 행사명 제외) + 그림 수
        var font = null;
        for (var c = 0; c < cards.length; c++) {
            var s = [], imgs = 0;
            (function walk(x) { var k = kids(x); for (var q = 0; q < k.length; q++) {
                if (k[q].typename == "GroupItem") walk(k[q]);
                else if (k[q].typename == "TextFrame") { if (!/^2026 /.test(k[q].contents)) s.push(k[q].contents.replace(/\r/g, "/")); if (!font && /^[A-D]-\d/.test(k[q].contents)) font = k[q].textRange.characterAttributes.textFont; }
                else if (k[q].typename == "RasterItem") imgs++; } })(cards[c]);
            out.push((c + 1) + ") " + s.join(" | ") + (imgs ? " | 그림" + imgs : ""));
        }
        // 묶음 제목: 첫 줄 위. fillTemplate 는 캔버스 왼쪽 위 끝에 간판을 깔아(10장 폭이 틀 자리에서 넘침) 제목 자리가 없다 → 150mm 내리고 제목.
        // 대지 = 간판 전체 + 제목만 (fillTemplate 대지는 원래 틀 자리까지 4700mm 로 넓어짐, 2026-11-23 실측)
        res.translate(0, -150 * MM);
        var U = null; for (c = 0; c < cards.length; c++) { var cb = bounds(cards[c]); U = U ? [Math.min(U[0], cb[0]), Math.max(U[1], cb[1]), Math.max(U[2], cb[2]), Math.min(U[3], cb[3])] : cb; }
        var tg = stTitle(L, title, ["2930 x 750 / 현수막 / 상하단 바미싱", "총 " + n + "EA"], U[0], U[1] + 15 * MM, font);
        var tb = tg.visibleBounds, m = 20 * MM;
        doc.artboards[0].artboardRect = [U[0] - m, tb[1] + m, U[2] + m, U[3] - m];
        var cc = 0; for (i = 0; i < doc.rasterItems.length; i++) if (/RGB/.test(String(doc.rasterItems[i].imageColorSpace))) cc++;
        out.push("RGB 그림 " + cc + " / 문서 " + doc.documentColorSpace);
        var o = new ExportOptionsJPEG(); o.qualitySetting = 85; o.artBoardClipping = true; o.horizontalScale = o.verticalScale = 100;
        doc.exportFile(File("C:/ip26/out/" + oname + ".jpg"), ExportType.JPEG, o);
        doc.save();
    } catch (e) { out.push("ERROR " + oname + ": " + e.message + " line " + e.line); }
    doc.close(SaveOptions.DONOTSAVECHANGES);
}
var f = File("C:/ip26/run_fill.txt"); f.encoding = "UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
