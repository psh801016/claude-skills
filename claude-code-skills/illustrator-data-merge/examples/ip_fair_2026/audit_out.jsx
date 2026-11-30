// 출력본(_출) 전수 검수 — 읽기만, 저장 안 함. C:/ip26/final/*_출.ai → C:/ip26/outA/audit_out.txt
// 글자 0 · RGB 0 · 오버프린트(칠·선·그림) 0 · 대지 1 · 레이어 바로 아래 = 줄_n/켈지/제목만 · 줄 ≤10장 · 간판 = 그림 1 + 라벨 1
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, out = [];
function kidsOf(x) { var o = []; for (var i = 0; i < x.pageItems.length; i++) if (x.pageItems[i].parent === x) o.push(x.pageItems[i]); return o; }
var F = Folder("C:/ip26/final").getFiles(function (f) { return /_출\.ai$/.test(decodeURI(f.name)); });
for (var f = 0; f < F.length; f++) {
    var nm = decodeURI(F[f].name), doc = app.open(F[f]), bad = [];
    try {
        var fo = 0, so = 0, ro = 0, rgb = 0, i, j;
        for (i = 0; i < doc.pathItems.length; i++) { if (doc.pathItems[i].fillOverprint) fo++; if (doc.pathItems[i].strokeOverprint) so++; }
        for (i = 0; i < doc.compoundPathItems.length; i++) { var cp = doc.compoundPathItems[i]; if (cp.pathItems.length && cp.pathItems[0].fillOverprint) fo++; }
        for (i = 0; i < doc.rasterItems.length; i++) { var r = doc.rasterItems[i]; if (r.imageColorSpace != ImageColorSpace.CMYK) rgb++; try { if (r.overprint) ro++; } catch (e) {} }
        var top = kidsOf(doc.layers[0]), rows = 0, cards = 0, maxRow = 0;
        for (i = 0; i < top.length; i++) {
            var t = top[i];
            if (t.typename != "GroupItem") { bad.push("낱개 " + t.typename); continue; }
            if (/^줄_\d+$/.test(t.name)) {
                rows++; var cs = kidsOf(t); if (cs.length > maxRow) maxRow = cs.length;
                for (j = 0; j < cs.length; j++) {
                    cards++; var k = kidsOf(cs[j]), nr = 0, na = 0;
                    for (var q = 0; q < k.length; q++) { if (k[q].typename == "RasterItem") nr++; else if (k[q].typename == "GroupItem") na++; }
                    if (cs[j].name != "간판" || nr != 1 || na != 1 || k.length != 2) bad.push(t.name + " " + (j + 1) + "번째 간판 구성 이상");
                }
            } else if (t.name != "켈지" && t.name != "제목") bad.push("모르는 그룹 " + t.name);
        }
        if (maxRow > 10) bad.push("한 줄 " + maxRow + "장");
        out.push(nm + "\t대지 " + doc.artboards.length + " · 레이어 " + doc.layers.length + " · 글자 " + doc.textFrames.length + " · 그림 " + doc.rasterItems.length + " · RGB " + rgb +
            " · 오버프린트 칠" + fo + "/선" + so + "/그림" + ro + " · 줄 " + rows + " · 간판 " + cards + " · 문제 " + bad.length + (bad.length ? " (" + bad.slice(0, 3).join(", ") + ")" : ""));
    } catch (e) { out.push("ERROR " + nm + ": " + e.message + " line " + e.line); }
    try { doc.close(SaveOptions.DONOTSAVECHANGES); } catch (e) {
        for (var d = app.documents.length - 1; d >= 0; d--) if (app.documents[d].fullName.fsName == F[f].fsName) app.documents[d].close(SaveOptions.DONOTSAVECHANGES); }
}
var lf = File("C:/ip26/outA/audit_out.txt"); lf.encoding = "UTF-8"; lf.open("w"); lf.write(out.join("\n")); lf.close();
