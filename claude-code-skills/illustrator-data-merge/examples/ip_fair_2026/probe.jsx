// 틀 사본 구조 덤프 (읽기만, 저장 안 함) — C:/ip26/<파일> 의 대지별 맨 위 묶음과 그 안 글자·클리핑·그림
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, out = [];
var files = ["tpl2026.ai", "D2025.ai"];
function kids(g) { var a = []; for (var i = 0; i < g.pageItems.length; i++) if (g.pageItems[i].parent === g) a.push(g.pageItems[i]); return a; }
function r(v) { return Math.round(v * 10) / 10; }
for (var f = 0; f < files.length; f++) {
    var doc = app.open(File("C:/ip26/" + files[f]));
    out.push("==== " + files[f] + " color " + doc.documentColorSpace + " layers " + doc.layers.length + " artboards " + doc.artboards.length);
    for (var l = 0; l < doc.layers.length; l++) out.push("layer " + l + " " + doc.layers[l].name + " locked " + doc.layers[l].locked + " items " + doc.layers[l].pageItems.length);
    for (var a = 0; a < doc.artboards.length; a++) {
        var ab = doc.artboards[a].artboardRect;
        out.push("-- AB " + a + " " + doc.artboards[a].name + " x" + r(ab[0] / MM) + " y" + r(-ab[1] / MM) + " " + r((ab[2] - ab[0]) / MM) + "x" + r((ab[1] - ab[3]) / MM));
    }
    function walk(it, depth, ab0) {
        var b = it.geometricBounds, s = "";
        for (var d = 0; d < depth; d++) s += "  ";
        s += it.typename + (it.name ? "[" + it.name + "]" : "") + " x" + r(b[0] / MM) + " y" + r(-b[1] / MM) + " w" + r((b[2] - b[0]) / MM) + " h" + r((b[1] - b[3]) / MM);
        if (it.typename == "GroupItem") s += it.clipped ? " CLIP" : "";
        if (it.typename == "PathItem") s += (it.clipping ? " clipping" : "") + (it.filled ? " fill=" + col(it.fillColor) : "");
        if (it.typename == "TextFrame") { var ca = it.textRange.characterAttributes; s += " '" + it.contents.replace(/\r/g, "/") + "' " + ca.textFont.name + " " + r(ca.size) + "pt fill=" + col(ca.fillColor); }
        if (it.typename == "RasterItem") s += " " + it.imageColorSpace;
        if (it.typename == "PlacedItem") s += " placed " + it.file.name;
        out.push(s);
        if (it.typename == "GroupItem" && depth < 5) { var k = kids(it); if (k.length < 40) for (var i = 0; i < k.length; i++) walk(k[i], depth + 1); else out.push(s.replace(/./g, " ") + " (" + k.length + " items)"); }
    }
    function col(c) {
        if (c.typename == "CMYKColor") return "C" + r(c.cyan) + "M" + r(c.magenta) + "Y" + r(c.yellow) + "K" + r(c.black);
        if (c.typename == "RGBColor") return "R" + r(c.red) + "G" + r(c.green) + "B" + r(c.blue);
        if (c.typename == "SpotColor") return "spot " + c.spot.name;
        return c.typename;
    }
    for (l = 0; l < doc.layers.length; l++) { var k = kids(doc.layers[l]); for (var i = 0; i < k.length; i++) walk(k[i], 0); }
    doc.close(SaveOptions.DONOTSAVECHANGES);
}
var o = File("C:/ip26/probe.txt"); o.encoding = "UTF-8"; o.open("w"); o.write(out.join("\n")); o.close();
