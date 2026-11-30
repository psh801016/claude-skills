// 2026 지식재산대전 A·B·C 간판 파일마다 구역 켈지(950x200) + 라벨 '그레이켈지 / 950 x 200 / 켈지 / nEA' 넣기
// ASURA님 2026-11-23 "켈지 띠지는?" — 요청서에 없다고 뺐다가 지적. 작년 발주 시트처럼 간판 옆(첫 줄 오른쪽)에 켈지 1장 + 수량.
// 수량 = 구역 간판 합계 (작년 A 154+3 · B 50 · C 210 · D 5EA 가 간판 장수와 같았다). 켈지 디자인 = 올해 틀(C:/ip26/tpl2026.ai) 구역 색.
// ASURA님 2026-11-23 "띠지는 한 군데 몰아 각 A B C D 에 하나에만" → 구역 첫 파일(…(01~…) 또는 나뉘지 않은 파일)에만, 합계는 C:/ip26/keldi_total.txt (구역|장수)
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
$.global.FT_NO_MAIN = true;
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/fill_template.jsx"));
var out = [];
var files = Folder("C:/ip26/out").getFiles(function (f) { return /\.ai$/i.test(f.name) && /기본부스간판_[ABC]/.test(decodeURI(f.name)); });
function clipOf(g) { for (var i = 0; i < g.pathItems.length; i++) if (g.pathItems[i].clipping && g.pathItems[i].parent === g) return g.pathItems[i].geometricBounds; return null; }
// 틀 켈지 3종: 클리핑 95x20, 배경 C 값으로 구역 구분 (A 파랑 C93 / B 주황 C6.3 / C 초록 C68.4)
var tdoc = app.open(File("C:/ip26/tpl2026.ai")), tk = {}, tt = kids(tdoc.layers[0]);
for (var i = 0; i < tt.length; i++) {
    var g = tt[i]; if (g.typename != "GroupItem" || !g.clipped) continue;
    var cr = clipOf(g); if (!cr || Math.abs((cr[2] - cr[0]) / MM - 95) > 1) continue;
    var c = g.pathItems[g.pathItems.length - 1].fillColor.cyan, txt = g.textFrames[0].contents;
    if (Math.abs(c - 93) < 1 && /발명특허/.test(txt)) tk.A = g;
    else if (Math.abs(c - 6.3) < 1 && /Seoul/.test(txt)) tk.B = g;
    else if (Math.abs(c - 68.4) < 1 && /Seoul/.test(txt)) tk.C = g;
}
if (!tk.A || !tk.B || !tk.C) throw new Error("틀 켈지를 못 찾음 A" + !!tk.A + " B" + !!tk.B + " C" + !!tk.C);
var black = new CMYKColor(); black.black = 100;
var TOT = {}, tf0 = File("C:/ip26/keldi_total.txt"); tf0.encoding = "UTF-8"; tf0.open("r");
var tl = tf0.read().split(String.fromCharCode(10)); tf0.close();
for (i = 0; i < tl.length; i++) { var pp = tl[i].split("|"); if (pp.length == 2) TOT[pp[0]] = parseInt(pp[1], 10); }
files = (function () { var o = []; for (var q = 0; q < files.length; q++) { var d0 = decodeURI(files[q].name); if (/_(A\(1~31\)|B|C\(1~40\))\.ai$/.test(d0)) o.push(files[q]); } return o; })();
for (var f = 0; f < files.length; f++) {
    var nm = decodeURI(files[f].name), z = nm.match(/기본부스간판_([ABC])/)[1];
    var doc = app.open(files[f]);
    try {
        var L = doc.layers[0], res = doc.pageItems.getByName("자동생성"), cards = kids(res), n = TOT[z], R = -1e9, T = -1e9, font = null;
        for (i = 0; i < cards.length; i++) { var b = bounds(cards[i]); if (b[2] > R) R = b[2]; }
        for (i = 0; i < cards.length; i++) {   // 첫 줄 간판 위 끝 = 가장 높은 클리핑 위 끝
            var gs = kids(cards[i]);
            for (var j = 0; j < gs.length; j++) if (gs[j].typename == "GroupItem" && gs[j].clipped) { var cb = clipOf(gs[j]); if (cb && cb[1] > T) T = cb[1]; }
            for (j = 0; j < cards[i].textFrames.length && !font; j++) if (/^[A-D]-\d/.test(cards[i].textFrames[j].contents)) font = cards[i].textFrames[j].textRange.characterAttributes.textFont;
        }
        try { doc.pageItems.getByName("켈지_" + z).remove(); } catch (e) {}
        var kg = L.groupItems.add(); kg.name = "켈지_" + z;
        var d = tk[z].duplicate(L, ElementPlacement.PLACEATEND); d.move(kg, ElementPlacement.PLACEATEND); var dc = clipOf(d);   // 다른 문서에서 묶음 안으로 바로 복제하면 PARM (함정 10)
        d.translate(R + 60 * MM - dc[0], T - dc[1]);
        var lines = ["그레이켈지", "950 x 200 / 켈지", n + "EA"], y = T + 6 * MM;
        for (j = lines.length - 1; j >= 0; j--) {   // 켈지 위에 아래부터 쌓기
            var t = kg.textFrames.add(); t.contents = lines[j];
            if (font) t.textRange.characterAttributes.textFont = font;
            t.textRange.characterAttributes.size = 26; t.textRange.characterAttributes.fillColor = black;
            var tb = t.visibleBounds; t.translate(R + 60 * MM - tb[0], y - tb[3]); y = t.visibleBounds[1] + 2 * MM;
        }
        var ab = doc.artboards[0], ar = ab.artboardRect, kb = kg.visibleBounds, m = 20 * MM;
        ab.artboardRect = [ar[0], Math.max(ar[1], kb[1] + m), Math.max(ar[2], kb[2] + m), ar[3]];
        var o = new ExportOptionsJPEG(); o.qualitySetting = 85; o.artBoardClipping = true; o.horizontalScale = o.verticalScale = 100;
        doc.exportFile(File("C:/ip26/out/" + nm.replace(/\.ai$/, ".jpg")), ExportType.JPEG, o);
        doc.save();
        out.push(nm + " 켈지 " + z + " " + n + "EA");
    } catch (e) { out.push("ERROR " + nm + ": " + e.message + " line " + e.line); }
    doc.close(SaveOptions.DONOTSAVECHANGES);
}
tdoc.close(SaveOptions.DONOTSAVECHANGES);
out.push("files " + files.length + " f=" + f);
var lf = File("C:/ip26/keldi_one.txt"); lf.encoding = "UTF-8"; lf.open("w"); lf.write(out.join("\n")); lf.close();
