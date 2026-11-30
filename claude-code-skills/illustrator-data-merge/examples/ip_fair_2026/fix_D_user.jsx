// X: 의 D(누군가 2026-11-24 12:40 직접 고친 판: 팝업존 문구 '발명·지식재산(IP) 굿즈 팝업존', 순서 공제·기술마켓·팝업존·팝업존·직무발명)를
// 다시 만들지 않고 사본(C:/ip26/D_user.ai)에서 순서·번호만 고친다. 고객(2026-11-24): D1 지식재산공제 · D2 기술마켓 · D3 직무발명 · D4 팝업존, 숫자 앞 0 없음.
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, log = [];
var doc = app.open(File("C:/ip26/D_user.ai")), L = doc.layers[0], g = {};
var top = []; for (var i = 0; i < L.groupItems.length; i++) if (/^D-0\d$/.test(L.groupItems[i].name)) top.push(L.groupItems[i]);
if (top.length != 5) throw new Error("간판 묶음 수 " + top.length);
top.sort(function (a, b) { return a.geometricBounds[0] - b.geometricBounds[0]; });   // 왼쪽부터 자리1~5
var x0 = [], k; for (k = 0; k < 5; k++) x0.push(top[k].geometricBounds[0]);
function hasText(G, re) { for (var t = 0; t < G.textFrames.length; t++) ; var all = G.pageItems; for (t = 0; t < all.length; t++) if (all[t].typename == "TextFrame" && re.test(all[t].contents)) return true; return false; }
// 자리 그대로 확인: 5번째 = 직무발명(D-04), 3·4번째 = 팝업존(D-03)
if (top[4].name != "D-04" || top[2].name != "D-03" || top[3].name != "D-03") throw new Error("예상과 다른 순서 " + top[0].name + top[1].name + top[2].name + top[3].name + top[4].name);
var order = [top[0], top[1], top[4], top[2], top[3]], no = ["D-1", "D-2", "D-3", "D-4", "D-4"];
for (k = 0; k < 5; k++) {
    var G = order[k]; G.translate(x0[k] - G.geometricBounds[0], 0); G.name = no[k];
    var it = []; (function walk(x) { for (var q = 0; q < x.pageItems.length; q++) { var y = x.pageItems[q]; if (y.typename == "GroupItem") walk(y); else if (y.typename == "TextFrame") it.push(y); } })(G);   // 배지는 안쪽 묶음에 있다 (pageItems 는 바로 아래만)
    for (var j = 0; j < it.length; j++) if (/^D-?\d+$/.test(it[j].contents)) {
        var b = it[j].geometricBounds, cx = (b[0] + b[2]) / 2;
        it[j].contents = no[k];
        b = it[j].geometricBounds; it[j].translate(cx - (b[0] + b[2]) / 2, 0);   // 글자 짧아져도 배지·라벨 가운데 유지
    }
    log.push("자리" + (k + 1) + " " + no[k]);
}
var o = new ExportOptionsJPEG(); o.qualitySetting = 85; o.artBoardClipping = true; o.horizontalScale = o.verticalScale = 100;
doc.saveAs(File("C:/ip26/out/서울국제발명전시회_특별부스간판_D.ai"));
doc.exportFile(File("C:/ip26/out/서울국제발명전시회_특별부스간판_D.jpg"), ExportType.JPEG, o);
doc.close(SaveOptions.DONOTSAVECHANGES);
var f = File("C:/ip26/fix_D_user.txt"); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
