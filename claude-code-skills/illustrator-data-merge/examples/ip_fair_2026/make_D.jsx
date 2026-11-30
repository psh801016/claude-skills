// 2026 지식재산대전 D 특별부스 간판 (서울전 D 기본부스) — 작년 D 파일 사본(C:/ip26/D2025.ai) → C:/ip26/out/서울국제발명전시회_특별부스간판_D.ai
// ASURA님 2026-11-23: "작년꺼에 년도 바꾸고 상하단 할 때 안 걸리게 조절하고 내용은 거기 나온대로"
// 요청서 (04. D 라인 간판 요청서.pptx): D-1 지식재산공제 작년 그대로 1장 / D-2 = 작년 D-03 중소기업기술마켓 + 한국발명진흥회 로고 1개 1장
//   / D-3 = 작년 D-02 직무발명제도 홍보관 번호만 1장 / D-4 발명•IP 팝업존 + 한국발명진흥회 로고 2장. 작년 D-04·D-05 내용은 뺌.
// 바미싱: 작년 배지 위 끝 49·흰 판 229~696mm → 올해 틀 치수(배지 112~210, 위 띠 111~222, 흰 판 278~649)로 옮기고 판 안 내용은 같은 비율(37.1/46.7)로 줄인다.
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, log = [];
function kids(g) { var a = []; for (var i = 0; i < g.pageItems.length; i++) if (g.pageItems[i].parent === g) a.push(g.pageItems[i]); return a; }
function clipOf(g) { for (var i = 0; i < g.pathItems.length; i++) if (g.pathItems[i].clipping && g.pathItems[i].parent === g) return g.pathItems[i].geometricBounds; return null; }
function W(b) { return (b[2] - b[0]) / MM; }
function H(b) { return (b[1] - b[3]) / MM; }
function ctr(b) { return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; }
function moveCenterTo(it, x, y) { var c = ctr(it.geometricBounds); it.translate(x - c[0], y - c[1]); }
function cmyk(c, m, y, k) { var o = new CMYKColor(); o.cyan = c; o.magenta = m; o.yellow = y; o.black = k; return o; }
var fTitle = app.textFonts.getByName("GmarketSansBold"), fNo = app.textFonts.getByName("S-CoreDream-7ExtraBold");
function text(parent, s, font, pt, color) {
    var t = parent.textFrames.add(); t.contents = s;
    var a = t.textRange.characterAttributes; a.textFont = font; a.size = pt; a.fillColor = color;
    t.textRange.paragraphAttributes.justification = Justification.CENTER;
    return t;
}
var WHITE = cmyk(0, 0, 0, 0), INK = cmyk(90.6, 87.9, 87.1, 78.9), BLACK = cmyk(0, 0, 0, 100);

var doc = app.open(File("C:/ip26/D2025.ai"));
doc.saveAs(File("C:/ip26/out/서울국제발명전시회_특별부스간판_D.ai"));
var L = doc.layers[0];

// 간판 5장 찾기: 맨 위 묶음 중 [흰 판 + 안쪽 클리핑 간판] 을 가진 것. 왼쪽부터 작년 D-01~D-05
var signs = [], top = kids(L);
for (var i = 0; i < top.length; i++) {
    var g = top[i]; if (g.typename != "GroupItem") continue;
    var ks = kids(g), clipG = null, panel = null;
    for (var j = 0; j < ks.length; j++) {
        if (ks[j].typename == "GroupItem" && ks[j].clipped && clipOf(ks[j]) && Math.abs(W(clipOf(ks[j])) - 293) < 1) clipG = ks[j];
        else if (ks[j].typename == "PathItem" && Math.abs(W(ks[j].geometricBounds) - 260.2) < 1) panel = ks[j];
    }
    if (clipG && panel) signs.push({ g: g, clipG: clipG, panel: panel, cr: clipOf(clipG) });
}
signs.sort(function (a, b) { return a.cr[0] - b.cr[0]; });
if (signs.length != 5) throw new Error("작년 D 간판 5장을 못 찾음: " + signs.length);
var slotX = []; for (i = 0; i < 5; i++) slotX.push(signs[i].cr[0]);
function rel(s, b) { return [(b[0] - s.cr[0]) / MM, (s.cr[1] - b[1]) / MM]; }
function contentOf(s) { var ks = kids(s.g), o = []; for (var j = 0; j < ks.length; j++) if (ks[j] !== s.clipG && ks[j] !== s.panel) o.push(ks[j]); return o; }

// 한국발명진흥회 로고 = 작년 D-02 아래 로고 묶음(지식재산처 | 한국발명진흥회)의 오른쪽
var pair = null, c2 = contentOf(signs[1]);
for (i = 0; i < c2.length; i++) if (c2[i].typename == "GroupItem" && Math.abs(W(c2[i].geometricBounds) - 66.5) < 2) pair = c2[i];
var pk = kids(pair); pk.sort(function (a, b) { return a.geometricBounds[0] - b.geometricBounds[0]; });
var kipa = pk[pk.length - 1];
var oldTxt02 = null; for (i = 0; i < c2.length; i++) if (c2[i] !== pair) oldTxt02 = c2[i];
var t02 = rel(signs[1], oldTxt02.geometricBounds), t02h = H(oldTxt02.geometricBounds), pairTop = rel(signs[1], pair.geometricBounds)[1];
log.push("D-02 글자 top " + t02[1].toFixed(1) + " h " + t02h.toFixed(1) + " / 로고 묶음 top " + pairTop.toFixed(1) + " / 진흥회 로고 w " + W(kipa.geometricBounds).toFixed(1));

// 로고 자리 = D-1 지식재산공제 간판의 위쪽 좌·우 로고 자리 (ASURA님 2026-11-23 "로고가 하단에 들어가니 이상한데 우측상단으로, 가운데 텍스트랑 좌우 로고 떨어트려")
// D-1 내용 묶음 중 가장 왼쪽(지식재산처)·가장 오른쪽(KIBO) 것의 왼쪽 위 / 오른쪽 위 꼭짓점을 잰다.
var c1 = contentOf(signs[0]), gL = c1[0], gR = c1[0];
for (i = 1; i < c1.length; i++) { if (c1[i].geometricBounds[0] < gL.geometricBounds[0]) gL = c1[i]; if (c1[i].geometricBounds[2] > gR.geometricBounds[2]) gR = c1[i]; }
var TL = rel(signs[0], gL.geometricBounds), TRx = (gR.geometricBounds[2] - signs[0].cr[0]) / MM, TRy = rel(signs[0], gR.geometricBounds)[1];
gL.name = "로고L"; gR.name = "로고R";
log.push("D-1 로고 자리: 왼쪽 x" + TL[0].toFixed(1) + " y" + TL[1].toFixed(1) + " / 오른쪽 끝 x" + TRx.toFixed(1) + " y" + TRy.toFixed(1));
var MAINY = 48;   // 가운데 이름 중심 높이(시트mm, 작년 판 기준) — 위 로고 줄(약 27~36)과 떨어지게 판 가운데(46.3)보다 조금 아래
function addKipa(s) {   // 오른쪽 위 (D-1 KIBO 자리)
    var d = kipa.duplicate(s.g, ElementPlacement.PLACEATBEGINNING), b = d.geometricBounds; d.name = "로고R";
    d.translate(s.cr[0] + TRx * MM - b[2], (s.cr[1] - TRy * MM) - b[1]);
}
function addGov(s) {    // 왼쪽 위 (D-1 지식재산처 자리)
    var d = pk[0].duplicate(s.g, ElementPlacement.PLACEATBEGINNING), b = d.geometricBounds; d.name = "로고L";
    d.translate(s.cr[0] + TL[0] * MM - b[0], (s.cr[1] - TL[1] * MM) - b[1]);
}
function mainTo(s, it) {  // 이름(글자·로고 묶음)을 작년 D-02 글자 높이로, 가운데·MAINY
    var b = it.geometricBounds, k = t02h / H(b) * 100;
    if (k < 100) it.resize(k, k, true, true, true, true, k, Transformation.CENTER);
    moveCenterTo(it, s.cr[0] + 146.5 * MM, s.cr[1] - MAINY * MM);
}

// 내용 바꾸기 (자리 옮기기 전)
// D-2 ← 작년 D-03 (중소기업기술마켓) + 진흥회 로고
var s3 = signs[2], c3 = contentOf(s3);
if (c3.length != 1) throw new Error("작년 D-03 내용 묶음 수 " + c3.length);
mainTo(s3, c3[0]); addKipa(s3);
// D-4 ×2 ← 작년 D-04·D-05 자리: 내용 지우고 '발명•IP 팝업존' + 진흥회 로고
for (var q = 3; q < 5; q++) {
    var cq = contentOf(signs[q]); for (i = 0; i < cq.length; i++) cq[i].remove();
    var t = text(signs[q].g, "발명•IP 팝업존", fTitle, 72, INK);
    t.move(signs[q].g, ElementPlacement.PLACEATBEGINNING);
    var tol = t.duplicate(); var ol = tol.createOutline();   // 글자 높이를 윤곽으로 재서 작년 D-02 글자 높이에 맞춤
    var kk = t02h / H(ol.geometricBounds) * 100; ol.remove();
    t.textRange.characterAttributes.size = 72 * kk / 100;
    var o2 = t.duplicate().createOutline(), ob = o2.geometricBounds; o2.remove();
    var tb = t.geometricBounds;
    t.translate(signs[q].cr[0] + 146.5 * MM - ctr(ob)[0], (signs[q].cr[1] - MAINY * MM) - ctr(ob)[1]);
    addKipa(signs[q]);
}

// D-3 ← 작년 D-02 (직무발명제도 홍보관): 아래 로고 묶음을 풀어 지식재산처 왼쪽 위 · 진흥회 오른쪽 위, 글자는 MAINY
addGov(signs[1]); addKipa(signs[1]); pair.remove(); mainTo(signs[1], oldTxt02);
// 새 순서: 자리1 D-1(작년 D-01) · 자리2 D-2(작년 D-03) · 자리3 D-3(작년 D-02) · 자리4·5 D-4
var order = [{ s: signs[0], no: "D-1" }, { s: signs[2], no: "D-2" }, { s: signs[1], no: "D-3" }, { s: signs[3], no: "D-4" }, { s: signs[4], no: "D-4" }];
var K = 37.1 / 46.7;
for (q = 0; q < 5; q++) {
    var s = order[q].s, dx = slotX[q] - s.cr[0];
    // 1) 흰 판 + 판 안 내용: 판 안 비율 그대로 K 배, 판 = 올해 틀 자리 (y 27.8~64.9)
    var pb = s.panel.geometricBounds, pcx = ctr(pb)[0], pcyOld = ctr(pb)[1], pcyNew = s.cr[1] - (27.8 + 37.1 / 2) * MM;
    var cs = contentOf(s);
    for (i = 0; i < cs.length; i++) {
        var cb = ctr(cs[i].geometricBounds);
        cs[i].resize(K * 100, K * 100, true, true, true, true, K * 100, Transformation.CENTER);
        moveCenterTo(cs[i], pcx + (cb[0] - pcx) * K, pcyNew + (cb[1] - pcyOld) * K);
    }
    // 좌우 로고는 비율 축소로 가운데 쪽으로 당겨진다 → 흰 판 좌우 끝 안쪽 5mm 에 다시 붙인다 (ASURA님 2026-11-23 "좌우 로고 너무 가깝다, 가운데 텍스트에서 좌우로 더 벌려")
    for (i = 0; i < cs.length; i++) {
        var lb0 = cs[i].geometricBounds;
        if (cs[i].name == "로고L") cs[i].translate(s.cr[0] + (16.4 + 5) * MM - lb0[0], 0);
        if (cs[i].name == "로고R") cs[i].translate(s.cr[0] + (276.6 - 5) * MM - lb0[2], 0);
    }
    s.panel.resize(100, K * 100, true, true, true, true, 100, Transformation.CENTER);
    moveCenterTo(s.panel, pcx, pcyNew);
    // 2) 배지·번호·위 띠 (클리핑 안)
    var ks = kids(s.clipG), badge = null;
    for (i = 0; i < ks.length; i++) if (ks[i].typename == "PathItem" && !ks[i].clipping && W(ks[i].geometricBounds) > 25 && W(ks[i].geometricBounds) < 35) badge = ks[i];
    var bb0 = badge.geometricBounds, bc = ctr(bb0);
    for (i = 0; i < ks.length; i++) {
        if (ks[i].typename != "GroupItem") continue;
        var gb = ks[i].geometricBounds, gc = ctr(gb), inBadge = gc[0] > bb0[0] && gc[0] < bb0[2] && gc[1] < bb0[1] && gc[1] > bb0[3];
        if (inBadge || rel(s, gb)[1] < 20) ks[i].remove();     // 작년 번호(윤곽)·'2025 대한민국발명특허대전'(윤곽)
    }
    badge.resize(26.1 / W(bb0) * 100, 9.8 / H(bb0) * 100, true, true, true, true, 100, Transformation.CENTER);
    var nb = badge.geometricBounds; badge.translate(s.cr[0] + 16.4 * MM - nb[0], s.cr[1] - 11.2 * MM - nb[1]);
    nb = badge.geometricBounds;
    var no = text(s.clipG, order[q].no, fNo, 18.1, WHITE); no.move(s.clipG, ElementPlacement.PLACEATBEGINNING);
    var nob = no.duplicate().createOutline(), nobb = nob.geometricBounds; nob.remove();
    no.translate(ctr(nb)[0] - ctr(nobb)[0], ctr(nb)[1] - ctr(nobb)[1]);
    var ti = text(s.clipG, "2026 대한민국발명특허대전", fTitle, 27.4, WHITE); ti.move(s.clipG, ElementPlacement.PLACEATBEGINNING);
    var tio = ti.duplicate().createOutline(), tib = tio.geometricBounds; tio.remove();
    ti.translate(s.cr[0] + 146.5 * MM - ctr(tib)[0], s.cr[1] - (11.1 + 11.1 / 2) * MM - ctr(tib)[1]);   // 올해 틀 위 띠 자리
    // 3) 자리 옮기기 + 위 검정 번호 라벨 (부산 방식: 라벨 오른쪽 끝 = 배지 오른쪽 끝, 간판 위 3mm)
    s.g.translate(dx, 0);
    var crn = clipOf(s.clipG), bn = badge.geometricBounds;
    var lab = s.g.parent.textFrames.add(); lab.contents = order[q].no; lab.name = "부스번호";
    lab.textRange.characterAttributes.textFont = fNo; lab.textRange.characterAttributes.size = 18.1; lab.textRange.characterAttributes.fillColor = BLACK;
    var lb = lab.visibleBounds; lab.translate(bn[2] - lb[2], crn[1] + 3 * MM - lb[3]);
    var w = L.groupItems.add(); w.name = order[q].no; lab.move(w, ElementPlacement.PLACEATEND); s.g.move(w, ElementPlacement.PLACEATEND);
    order[q].w = w;
    // 4) 바미싱 검사: 배지·위 띠·흰 판·판 안 내용 모두 y 10~65 시트mm (실물 100~650)
    var lo = 99, hi = 0, chk = [badge, ti, no, s.panel].concat(contentOf(s));
    for (i = 0; i < chk.length; i++) { var r = rel(s, chk[i].geometricBounds), bot = (crn[1] - chk[i].geometricBounds[3]) / MM; lo = Math.min(lo, r[1]); hi = Math.max(hi, bot); }
    s.cr = crn;
    log.push(order[q].no + " 자리" + (q + 1) + " 위끝 " + (lo * 10).toFixed(0) + "mm / 아래끝 " + (hi * 10).toFixed(0) + "mm " + (lo >= 10 && hi <= 65 ? "OK" : "바미싱 침범"));
}

// 발주 시트 정리: 작년 간판 위 가운데 'D-1'~'D-5' 라벨(윤곽) 지우기, 켈지 연도 2026
top = kids(L);
for (i = 0; i < top.length; i++) {
    var it = top[i]; if (it.typename != "GroupItem" || /^D-0/.test(it.name)) continue;
    var b = it.geometricBounds;
    if (Math.abs(H(b) - 14) < 1 && W(b) < 34 && (-b[1] / MM) > -2432 && (-b[1] / MM) < -2428) { it.remove(); continue; }   // D-1~D-5 라벨
    if (Math.abs(W(b) - 112.9) < 1) {   // 켈지 묶음: '2025' + '대한민국 발명특허 대전'(윤곽) → 글자로
        var kc = null, kks = kids(it);
        for (j = kks.length - 1; j >= 0; j--) {
            if (kks[j].typename == "GroupItem" && kks[j].clipped) { kc = kks[j]; continue; }
            if (kks[j].typename == "GroupItem" || kks[j].typename == "CompoundPathItem") kks[j].remove();
        }
        var kcr = clipOf(kc) || kc.geometricBounds;
        var kt = text(it, "2026 대한민국 발명특허 대전", fTitle, 17.4, WHITE);
        var kto = kt.duplicate().createOutline(), ktb = kto.geometricBounds; kto.remove();
        kt.translate(ctr(kcr)[0] - ctr(ktb)[0], ctr(kcr)[1] - ctr(ktb)[1]);
        log.push("켈지 글자 2026 으로");
    }
}
// ── 바탕을 올해 틀의 보라 D 로 (ASURA님 2026-11-23 "D 저거 보라색 이란다") ──────────────────────────
// 작년 주황 바탕(그림)·배지·위 띠 대신 올해 틀(C:/ip26/tpl2026.ai = X: 기본부스_간판.ai 사본)의 D 간판 클리핑 묶음을 통째로 쓰고,
// 그 안 예시 내용(로고 + Company Name)만 지운다. 판 안 로고·이름(위에서 배치)은 그대로 위에 남는다. 켈지도 틀의 보라 켈지로.
var tdoc = app.open(File("C:/ip26/tpl2026.ai")), tD = null, tK = null, tt = kids(tdoc.layers[0]);
for (i = 0; i < tt.length; i++) {
    var g2 = tt[i]; if (g2.typename != "GroupItem" || !g2.clipped) continue;
    var tf2 = g2.textFrames, hasD = false, hasK = false;
    for (j = 0; j < tf2.length; j++) { if (tf2[j].contents == "D-01") hasD = true; if (tf2[j].contents == "2026 대한민국 발명특허 대전") hasK = true; }
    var cr2 = clipOf(g2);
    if (hasD) tD = g2;
    else if (hasK && W(cr2) < 100 && g2.pathItems.length && Math.abs(g2.pathItems[g2.pathItems.length - 1].fillColor.cyan - 57.4) < 1) tK = g2;   // 보라 켈지 (C57.4 M75.4 Y8.2)
}
if (!tD || !tK) throw new Error("올해 틀 D 간판/보라 켈지를 못 찾음 " + !!tD + " " + !!tK);
var nD = tD.duplicate(L, ElementPlacement.PLACEATEND), nK = tK.duplicate(L, ElementPlacement.PLACEATEND);
tdoc.close(SaveOptions.DONOTSAVECHANGES);
app.activeDocument = doc;
(function () {   // 틀 D: 예시 내용 묶음(로고 + Company Name)·캔버스 폭 가는 선 지우기
    var k = kids(nD);
    for (var a = 0; a < k.length; a++) {
        if (k[a].typename == "GroupItem" && !k[a].clipped && k[a].textFrames.length && /Company Name/.test(k[a].textFrames[0].contents)) k[a].remove();
        else if (k[a].typename == "PathItem" && !k[a].clipping && W(k[a].geometricBounds) > 1000) k[a].remove();
    }
})();
for (q = 0; q < 5; q++) {
    var wq = order[q].w, sg = null, wk = kids(wq);
    for (i = 0; i < wk.length; i++) if (wk[i].typename == "GroupItem") sg = wk[i];
    var sk = kids(sg), oldClip = null, oldPanel = null;
    for (i = 0; i < sk.length; i++) {
        if (sk[i].typename == "GroupItem" && sk[i].clipped && clipOf(sk[i]) && Math.abs(W(clipOf(sk[i])) - 293) < 1) oldClip = sk[i];
        else if (sk[i].typename == "PathItem" && Math.abs(W(sk[i].geometricBounds) - 260.2) < 1) oldPanel = sk[i];
    }
    var ocr = clipOf(oldClip), nc = nD.duplicate(sg, ElementPlacement.PLACEATEND), ncr = clipOf(nc);
    nc.translate(ocr[0] - ncr[0], ocr[1] - ncr[1]);
    for (i = 0; i < nc.textFrames.length; i++) if (nc.textFrames[i].contents == "D-01") nc.textFrames[i].contents = order[q].no;
    oldClip.remove(); oldPanel.remove();
}
nD.remove();
top = kids(L);
for (i = 0; i < top.length; i++) {   // 주황 켈지 → 보라 켈지 (같은 95x20 자리)
    var it2 = top[i]; if (it2.typename != "GroupItem" || it2 === nK) continue;
    if (Math.abs(W(it2.geometricBounds) - 112.9) < 1 || (it2.textFrames.length && it2.textFrames[0].contents == "2026 대한민국 발명특허 대전" && W(it2.geometricBounds) > 100)) {
        var kc2 = null, kk2 = kids(it2); for (j = 0; j < kk2.length; j++) if (kk2[j].typename == "GroupItem" && kk2[j].clipped) kc2 = kk2[j];
        var kcr2 = clipOf(kc2), nkr = clipOf(nK);
        nK.translate(kcr2[0] - nkr[0], kcr2[1] - nkr[1]);
        it2.remove(); log.push("켈지 보라로"); break;
    }
}
log.push("바탕 보라(올해 틀 D) 5장");
var o = new ExportOptionsJPEG(); o.qualitySetting = 85; o.artBoardClipping = true; o.horizontalScale = o.verticalScale = 200;
doc.artboards.setActiveArtboardIndex(1);
doc.exportFile(File("C:/ip26/out/서울국제발명전시회_특별부스간판_D.jpg"), ExportType.JPEG, o);
doc.save();
doc.close(SaveOptions.DONOTSAVECHANGES);
var f = File("C:/ip26/make_D.txt"); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
