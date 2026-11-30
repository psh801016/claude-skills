// 구역 색 교체 (2026-11-25 고객 확정: A 파랑·B 초록·C 보라·D 주황 — 틀이 B 주황·C 초록·D 보라로 잘못 체크돼 옴)
// run_fill·keldi_one 뒤에 C:/ip26/out 의 B·C·D 파일에서 바탕·배지·켈지 단색(과 같은 값의 그라디언트 정지점·글자색)만 바꾼다
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var OR = [6, 59, 83, 0], ORB = [42, 86, 98, 8], GR = [68, 8, 72, 0], GRB = [89, 48, 100, 12], PU = [57, 75, 8, 0], PUB = [78, 100, 13, 0];
var MAP = { B: [[OR, GR], [ORB, GRB]], C: [[GR, PU], [GRB, PUB]], D: [[PU, OR], [PUB, ORB]] };
function same(c, v) { return c && c.typename == "CMYKColor" && Math.abs(c.cyan - v[0]) < 0.6 && Math.abs(c.magenta - v[1]) < 0.6 && Math.abs(c.yellow - v[2]) < 0.6 && Math.abs(c.black - v[3]) < 0.6; }
function mk(v) { var c = new CMYKColor(); c.cyan = v[0]; c.magenta = v[1]; c.yellow = v[2]; c.black = v[3]; return c; }
function swap(c, m) { for (var k = 0; k < m.length; k++) if (same(c, m[k][0])) return mk(m[k][1]); return null; }
var out = [], files = Folder("C:/ip26/out").getFiles(function (f) { return /간판_(B|C\(.*\)|D)\.ai$/.test(decodeURI(f.name)); });
var lst = File("C:/ip26/recolor_list.txt");   // 있으면 그 파일 이름만 (남은 것만 다시 돌릴 때)
if (lst.exists) { lst.encoding = "UTF-8"; lst.open("r"); var want = lst.read().replace(/^﻿/, ""); lst.close();
    files = (function () { var o = []; for (var q = 0; q < files.length; q++) if (want.indexOf(decodeURI(files[q].name)) >= 0) o.push(files[q]); return o; })(); }
for (var f = 0; f < files.length; f++) {
    var nm = decodeURI(files[f].name), z = nm.match(/간판_([BCD])/)[1], m = MAP[z], n = 0, doc = app.open(files[f]);
    try {
        // 간판·켈지 묶음의 얕은 층(바탕·배지)만 본다 — doc.pathItems 전체를 돌면 파일당 5분, 4번째 파일에서 멈춤(2026-11-25)
        var left = 0, LIM = z == "D" ? 7 : 3;   // D 는 5장뿐이라 깊이 봐도 빠름
        function walk(x, d) { for (var i = 0; i < x.pageItems.length; i++) { var p = x.pageItems[i]; if (p.parent !== x) continue;
            if (p.typename == "PathItem" && p.filled) { var c = swap(p.fillColor, m); if (c) { p.fillColor = c; n++; } }
            else if (p.typename == "GroupItem" && d < LIM) walk(p, d + 1); } }
        function check(x, d) { for (var i = 0; i < x.pageItems.length; i++) { var p = x.pageItems[i]; if (p.parent !== x) continue;
            if (p.typename == "PathItem" && p.filled) { for (var k = 0; k < m.length; k++) if (same(p.fillColor, m[k][0])) left++; }
            else if (p.typename == "GroupItem" && d < LIM) check(p, d + 1); } }
        walk(doc.layers[0], 0); check(doc.layers[0], 0);
        var o = new ExportOptionsJPEG(); o.qualitySetting = 85; o.artBoardClipping = true; o.horizontalScale = o.verticalScale = 100;
        doc.exportFile(File("C:/ip26/out/" + nm.replace(/\.ai$/, ".jpg")), ExportType.JPEG, o);
        doc.save(); out.push(nm + " " + z + " 바꿈 " + n + " 남은옛색 " + left);
    } catch (e) { out.push("ERROR " + nm + ": " + e.message + " line " + e.line); }
    // 사용자 문서가 열려 있으면 doc.close 가 PARM 오류를 낸 적 있음(2026-11-25) → 같은 경로 문서를 찾아 닫는다. 남의 문서는 건드리지 않는다
    try { doc.close(SaveOptions.DONOTSAVECHANGES); } catch (e) {
        for (var q = app.documents.length - 1; q >= 0; q--) if (app.documents[q].fullName.fsName == files[f].fsName) { app.documents[q].close(SaveOptions.DONOTSAVECHANGES); out.push("  (경로로 찾아 닫음)"); } }
    var lf0 = File("C:/ip26/recolor.txt"); lf0.encoding = "UTF-8"; lf0.open("w"); lf0.write(out.join(String.fromCharCode(10))); lf0.close();
}
var lf = File("C:/ip26/recolor.txt"); lf.encoding = "UTF-8"; lf.open("w"); lf.write(out.join("\n")); lf.close();
