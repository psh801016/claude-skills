// 간판 전수 측정 (읽기만): 장마다 이름 글자·로고의 흰 판 기준 위치·크기·줄 수 → C:/ip26/audit.tsv
// 흰 판(시트mm, 간판 왼쪽 위 기준) x 16.4~276.6, y 27.8~64.9. ASURA님 2026-11-23 "텍스트 전체 흰색 칸 안에 잘 배치돼야 해"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
$.global.FT_NO_MAIN = true;
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/fill_template.jsx"));
function clipOf(g) { for (var i = 0; i < g.pathItems.length; i++) if (g.pathItems[i].clipping && g.pathItems[i].parent === g) return g.pathItems[i].geometricBounds; return null; }
function r1(v) { return Math.round(v * 10) / 10; }
var out = ["file\tno\tkind\ttext\tpt\tlines\tx0\tx1\ty0\ty1"];
var files = Folder("C:/ip26/out").getFiles(function (f) { return /기본부스간판_[ABC].*\.ai$/.test(decodeURI(f.name)); });
for (var f = 0; f < files.length; f++) {
    var nm = decodeURI(files[f].name), doc = app.open(files[f]);
    try {
        var cards = kids(doc.pageItems.getByName("자동생성"));
        for (var c = 0; c < cards.length; c++) {
            var cr = null, gs = kids(cards[c]);
            for (var j = 0; j < gs.length; j++) if (gs[j].typename == "GroupItem" && gs[j].clipped && clipOf(gs[j])) cr = clipOf(gs[j]);
            var no = "", items = [];
            (function walk(x) { var k = kids(x); for (var q = 0; q < k.length; q++) {
                var it = k[q];
                if (it.typename == "GroupItem") { walk(it); continue; }
                if (it.typename == "TextFrame") {
                    if (/^[A-D]-\d+$/.test(it.contents)) { no = it.contents; continue; }
                    if (/^2026 /.test(it.contents)) continue;
                    items.push(["text", it]);
                } else if (it.typename == "RasterItem") items.push(["logo", it]);
            } })(cards[c]);
            for (j = 0; j < items.length; j++) {
                var it = items[j][1], b = it.typename == "TextFrame" ? it.duplicate().createOutline() : null, gb;
                if (b) { gb = b.geometricBounds; b.remove(); } else gb = it.geometricBounds;
                var txt = it.typename == "TextFrame" ? it.contents.replace(/\r/g, "/") : "";
                var pt = it.typename == "TextFrame" ? r1(it.textRange.characterAttributes.size) : "";
                var ln = it.typename == "TextFrame" ? it.contents.split("\r").length : "";
                out.push([nm, no, items[j][0], txt, pt, ln, r1((gb[0] - cr[0]) / MM), r1((gb[2] - cr[0]) / MM), r1((cr[1] - gb[1]) / MM), r1((cr[1] - gb[3]) / MM)].join("\t"));
            }
        }
    } catch (e) { out.push("ERROR\t" + nm + "\t" + e.message + " line " + e.line); }
    doc.close(SaveOptions.DONOTSAVECHANGES);
}
var lf = File("C:/ip26/audit.tsv"); lf.encoding = "UTF-8"; lf.open("w"); lf.write(out.join("\n")); lf.close();
