// 2026 지식재산대전 기본부스 간판 틀 만들기 — 올해 틀 사본(C:/ip26/tpl2026.ai) → C:/ip26/틀.ai (원본 X: 불변)
// 틀: 틀_A(국문|영문) · 틀_A_국문(영문 없음) · 틀_A_로고(로고+국문|영문, 나우메이드) · 틀_B · 틀_B_로고(WIPO) · 틀_C · 틀_C_로고만(대만관 TIA)
// 위 검정 번호 라벨 = 부산 2026 wrap(): 라벨 오른쪽 끝 = 배지 오른쪽 끝, 간판 위 3mm (ASURA님 2026-11-23 '최근 방식').
// 바미싱: 올해 틀은 배지 위 끝 112·흰 판 278~649mm 라 위아래 100mm 이미 비어 있음 — 로고·글자 상자도 흰 판 안(y 30~62 시트mm)에만 둔다.
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, log = [];
function kids(g) { var a = []; for (var i = 0; i < g.pageItems.length; i++) if (g.pageItems[i].parent === g) a.push(g.pageItems[i]); return a; }
function clipRect(g) { for (var i = 0; i < g.pathItems.length; i++) if (g.pathItems[i].clipping && g.pathItems[i].parent === g) return g.pathItems[i].geometricBounds; }
function findText(g, s) {
    for (var i = 0; i < g.textFrames.length; i++) if (g.textFrames[i].contents == s) return g.textFrames[i];
    return null;
}
function box(parent, name, cr, x, y, w, h) {      // cr 기준 상대 시트mm (간판 왼쪽 위 원점)
    var r = parent.pathItems.rectangle(cr[1] - y * MM, cr[0] + x * MM, w * MM, h * MM);
    r.filled = false; r.stroked = false; r.name = name; return r;
}
function cx(it) { var b = it.visibleBounds; return (b[0] + b[2]) / 2; }
function moveCx(it, cr, rel) { it.translate(cr[0] + rel * MM - cx(it), 0); }

var doc = app.open(File("C:/ip26/tpl2026.ai"));
doc.saveAs(File("C:/ip26/틀.ai"));
var L = doc.layers[0];
var top = kids(L), sA = null, sB = null, sC = null, nameA = null, other = [];
for (var i = 0; i < top.length; i++) {
    var g = top[i];
    if (g.typename == "GroupItem" && g.clipped && findText(g, "A-01")) sA = g;
    else if (g.typename == "GroupItem" && g.clipped && findText(g, "B-01")) sB = g;
    else if (g.typename == "GroupItem" && g.clipped && findText(g, "C-01")) sC = g;
    else if (g.typename == "GroupItem" && findText(g, "makesoon")) nameA = g;
    else other.push(g);
}
if (!sA || !sB || !sC || !nameA) throw new Error("틀 간판을 못 찾음 A" + !!sA + " B" + !!sB + " C" + !!sC + " 이름" + !!nameA);
for (i = 0; i < other.length; i++) other[i].remove();                       // 켈지 4·D 간판은 이 틀 파일에서만 치움
for (i = doc.artboards.length - 1; i > 0; i--) doc.artboards.remove(i);    // 대지는 부스간판1 하나만
// C·D 간판 클리핑 안에 캔버스 폭(5779mm) 가는 선이 하나 들어 있다 → 묶음 크기가 캔버스 전체로 잡히지 않게 지운다
function dropLongLines(g) { var p = g.pathItems; for (var k = p.length - 1; k >= 0; k--) if (!p[k].clipping && p[k].parent === g && (p[k].geometricBounds[2] - p[k].geometricBounds[0]) > 1000 * MM) p[k].remove(); }
dropLongLines(sA); dropLongLines(sB); dropLongLines(sC);

// 바뀌는 글자에 CSV 칸 이름
findText(sA, "A-01").name = "부스번호"; findText(sB, "B-01").name = "부스번호"; findText(sC, "C-01").name = "부스번호";
findText(nameA, "㈜메이크순").name = "국문"; findText(nameA, "makesoon").name = "영문";
findText(sB, "Company Name").name = "이름"; findText(sC, "Country Name").name = "이름";

// 위 검정 번호 라벨 + 바깥 묶음 (간판 + [이름 묶음] + 라벨)
function wrap(sign, extra, name) {
    var w = L.groupItems.add(); w.name = name;
    sign.move(w, ElementPlacement.PLACEATEND);
    if (extra) extra.move(w, ElementPlacement.PLACEATBEGINNING);
    var badge = null, tf = sign.textFrames;
    for (var i = 0; i < tf.length; i++) if (tf[i].name == "부스번호") badge = tf[i];
    var crw = clipRect(sign), bb = badge.visibleBounds;
    var t = w.textFrames.add(); t.contents = badge.contents; t.name = "라벨";   // 위 검정 라벨 = CSV '라벨' 칸 (B13-1 처럼 자리 구분, 없으면 부스번호와 같게)
    t.textRange.characterAttributes.textFont = badge.textRange.characterAttributes.textFont;
    t.textRange.characterAttributes.size = badge.textRange.characterAttributes.size;
    var k = new CMYKColor(); k.black = 100; t.textRange.characterAttributes.fillColor = k;
    t.textRange.paragraphAttributes.justification = Justification.RIGHT;
    var tb = t.visibleBounds;
    t.translate(bb[2] - tb[2], crw[1] + 3 * MM - tb[3]);
    return w;
}
var crA = clipRect(sA), crB = clipRect(sB), crC = clipRect(sC);
// 흰 판(시트mm, 간판 왼쪽 위 기준): x 16.4~276.6, y 27.8~64.9. 글자 영역은 판 안쪽 6mm 띄움
var tA = wrap(sA, nameA, "틀_A");
box(tA, "영역", crA, 22, 28, 118, 37);     // 국문 (가운데 80.5)
box(tA, "영역", crA, 153, 28, 118, 37);    // 영문 (가운데 212.6)

function dup(w, name, dy) { var d = w.duplicate(L, ElementPlacement.PLACEATEND); d.name = name; d.translate(0, -dy * MM); return d; }
function named(g, n) { var out = []; (function walk(x) { var k = kids(x); for (var i = 0; i < k.length; i++) { if (k[i].name == n) out.push(k[i]); if (k[i].typename == "GroupItem") walk(k[i]); } })(g); return out; }
function divider(g) { var p = g.pathItems; for (var i = 0; i < p.length; i++) { var b = p[i].geometricBounds; if (b[2] - b[0] < 2 * MM && b[1] - b[3] > 10 * MM) return p[i]; } return null; }

// 틀_A_국문: 영문·구분선 빼고 국문을 판 가운데
var tAk = dup(tA, "틀_A_국문", 600), crAk = [crA[0], crA[1] - 600 * MM, crA[2], crA[3] - 600 * MM];
named(tAk, "영문")[0].remove();
var ng = named(tAk, "국문")[0].parent; var dv = divider(ng); if (dv) dv.remove();
var ar = named(tAk, "영역"); for (i = 0; i < ar.length; i++) ar[i].remove();
moveCx(named(tAk, "국문")[0], crAk, 146.5);
box(tAk, "영역", crAk, 22, 28, 249, 37);

// 틀_A_로고: 로고(왼쪽) + 국문 | 영문 — 나우메이드 A21 '로고 추가'
var tAl = dup(tA, "틀_A_로고", 1200), crAl = [crA[0], crA[1] - 1200 * MM, crA[2], crA[3] - 1200 * MM];
ar = named(tAl, "영역"); for (i = 0; i < ar.length; i++) ar[i].remove();
var ngl = named(tAl, "국문")[0].parent;
moveCx(named(tAl, "국문")[0], crAl, 126); moveCx(named(tAl, "영문")[0], crAl, 229);
var dvl = divider(ngl); if (dvl) moveCx(dvl, crAl, 177.5);
box(tAl, "로고", crAl, 22, 31, 56, 30);
box(tAl, "영역", crAl, 82, 28, 89, 37);
box(tAl, "영역", crAl, 184, 28, 89, 37);

var tB = wrap(sB, null, "틀_B");
box(tB, "영역_한줄", crB, 22, 28, 249, 37);   // B·C 폭 전체 칸 = 작년처럼 한 줄
var tBl = dup(tB, "틀_B_로고", 600), crBl = [crB[0], crB[1] - 600 * MM, crB[2], crB[3] - 600 * MM];
ar = named(tBl, "영역_한줄"); for (i = 0; i < ar.length; i++) ar[i].remove();
moveCx(named(tBl, "이름")[0], crBl, 169);
box(tBl, "로고", crBl, 24, 31, 40, 30);
box(tBl, "영역_한줄", crBl, 70, 28, 199, 37);

var tC = wrap(sC, null, "틀_C");
box(tC, "영역_한줄", crC, 22, 28, 249, 37);
var tCl = dup(tC, "틀_C_로고만", 600), crCl = [crC[0], crC[1] - 600 * MM, crC[2], crC[3] - 600 * MM];
ar = named(tCl, "영역_한줄"); for (i = 0; i < ar.length; i++) ar[i].remove();
named(tCl, "이름")[0].remove();
box(tCl, "로고", crCl, 60, 31, 173, 30);

var all = kids(L); for (i = 0; i < all.length; i++) log.push(all[i].name + " " + all[i].typename);
doc.save();
doc.close(SaveOptions.DONOTSAVECHANGES);
var f = File("C:/ip26/make_tpl.txt"); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
