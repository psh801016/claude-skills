// 출력본(_출) 그룹 정리 — 2026-11-25 ASURA님 "뭐는 그룹 따로 하고 뭐는 10개 묶고 뭐냐, 그룹핑 다시"
// 1차 출력: A 는 간판(라벨+그림) 안에 그림이 빈 그룹으로 한 번 더 싸였고, D 는 라벨·켈지 설명·제목이 낱개로 흩어져 있었다.
// 규칙(모든 파일 같게): 간판 한 장 = [위 번호 라벨 + 그림] 한 그룹 → 한 줄(최대 10장) 한 그룹 '줄_n'
//                     켈지 = [그림 + 설명 글자] 한 그룹 '켈지' · 제목 글자 = 한 그룹 '제목' · 레이어 바로 아래 낱개 0.
// 방법: 묶음을 전부 풀어 '글자 덩어리'(글자깨기로 생긴 윤곽 묶음)와 그림만 남긴 뒤 자리로 다시 묶는다.
// 단독 실행 = C:/ip26/final 의 *_출.ai 전부 고쳐 CS6 저장 + _출.jpg. build_out_ad.jsx 는 RG_NO_MAIN 으로 rgFix 만 쓴다.
var RG_MM = 72 / 25.4;
function rgKids(x) { var o = []; for (var i = 0; i < x.pageItems.length; i++) if (x.pageItems[i].parent === x) o.push(x.pageItems[i]); return o; }
function rgIsAtom(g) {   // 글자 윤곽 묶음 = 자식이 전부 윤곽·패스
    if (g.typename != "GroupItem") return false;
    var k = rgKids(g); if (!k.length) return false;
    for (var i = 0; i < k.length; i++) if (k[i].typename != "CompoundPathItem" && k[i].typename != "PathItem") return false;
    return true;
}
function rgRelease(L) {  // 레이어 바로 아래를 그림·글자 덩어리·패스만 남을 때까지 푼다
    var again = true, n = 0;
    while (again) {
        again = false;
        var k = rgKids(L);
        for (var i = 0; i < k.length; i++) {
            var g = k[i];
            if (g.typename != "GroupItem" || rgIsAtom(g) || g.clipped) continue;
            var c = rgKids(g);
            for (var j = 0; j < c.length; j++) c[j].move(g, ElementPlacement.PLACEBEFORE);
            g.remove(); again = true; n++;
        }
    }
    return n;
}
function rgFix(doc) {
    var L = doc.layers[0], log = [];
    if (doc.layers.length != 1) throw new Error("레이어 " + doc.layers.length + "개");
    log.push("푼 묶음 " + rgRelease(L));
    var k = rgKids(L), signs = [], keldis = [], atoms = [], other = [], i, j;
    for (i = 0; i < k.length; i++) {
        var it = k[i], b = it.geometricBounds, w = (b[2] - b[0]) / RG_MM;
        if (it.typename == "RasterItem" && Math.abs(w - 293) < 1) signs.push(it);
        else if (it.typename == "RasterItem" && Math.abs(w - 95) < 1) keldis.push(it);
        else if (rgIsAtom(it)) atoms.push(it);
        else other.push(it);
    }
    if (other.length) throw new Error("모르는 낱개 " + other.length + " (" + other[0].typename + ")");
    var used = [];
    for (i = 0; i < atoms.length; i++) used.push(false);
    // 간판 = 그림 + 그 위 8mm 안, 왼쪽 끝~60mm 안의 번호 라벨
    var cards = [];
    for (i = 0; i < signs.length; i++) {
        var sb = signs[i].geometricBounds, g = L.groupItems.add(), lab = 0;
        g.name = "간판";
        for (j = 0; j < atoms.length; j++) {
            if (used[j]) continue;
            var ab = atoms[j].geometricBounds;
            if (ab[3] >= sb[1] - 0.5 * RG_MM && ab[3] <= sb[1] + 15 * RG_MM && ab[0] >= sb[0] - RG_MM && ab[0] <= sb[0] + 60 * RG_MM) { atoms[j].move(g, ElementPlacement.PLACEATEND); used[j] = true; lab++; }
        }
        signs[i].move(g, ElementPlacement.PLACEATEND);
        if (lab != 1) throw new Error("간판 " + i + " 라벨 " + lab + "개");
        cards.push(g);
    }
    // 켈지 = 그림 + 그 위 100mm 안, 왼쪽 끝 ±5mm 의 설명 글자
    for (i = 0; i < keldis.length; i++) {
        var kb = keldis[i].geometricBounds, kg = L.groupItems.add(), kn = 0;
        kg.name = "켈지";
        for (j = 0; j < atoms.length; j++) {
            if (used[j]) continue;
            var a2 = atoms[j].geometricBounds;
            if (a2[3] >= kb[1] - 0.5 * RG_MM && a2[3] <= kb[1] + 100 * RG_MM && Math.abs(a2[0] - kb[0]) < 5 * RG_MM) { atoms[j].move(kg, ElementPlacement.PLACEATEND); used[j] = true; kn++; }
        }
        keldis[i].move(kg, ElementPlacement.PLACEATEND);
        log.push("켈지 설명 " + kn + "줄");
    }
    // 남은 글자 = 제목 한 그룹
    var tg = null, tn = 0;
    for (j = 0; j < atoms.length; j++) if (!used[j]) { if (!tg) { tg = L.groupItems.add(); tg.name = "제목"; } atoms[j].move(tg, ElementPlacement.PLACEATEND); tn++; }
    log.push("제목 글자 " + tn + "줄");
    var nRows = stGroupRows(cards, "줄");
    var top = rgKids(L), loose = 0;
    for (i = 0; i < top.length; i++) if (!(top[i].typename == "GroupItem" && /^(줄_\d+|켈지|제목)$/.test(top[i].name))) loose++;
    log.push("간판 " + cards.length + " · 줄 그룹 " + nRows + " · 켈지 " + keldis.length + " · 낱개 " + loose);
    if (loose) throw new Error("낱개 " + loose + "개 남음");
    return log.join(" · ");
}

// 열었을 때 간판이 화면 가운데 딱 뜨게: 대지를 창에 맞춘 보기로 저장한다 (2026-11-25 "파일 열었을 때 간판이 위로 쭉 가 있어서 어딨는지 찾잖아")
// 보기 상태(%AI9_OpenToView)는 파일에 같이 저장된다. 앞에 떠 있는 문서에만 먹으니 activate 먼저.
function rgFitView(doc) {
    doc.activate(); app.executeMenuCommand("fitin"); app.redraw();
    var ab = doc.artboards[0].artboardRect, v = doc.views[0];
    v.centerPoint = [(ab[0] + ab[2]) / 2, (ab[1] + ab[3]) / 2];
}

if (!$.global.RG_NO_MAIN) {
    app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
    $.global.FT_NO_MAIN = true;
    $.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/fill_template.jsx"));
    $.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/sign_tools.jsx"));
    var out = [], F = Folder("C:/ip26/final").getFiles(function (f) { return /_출\.ai$/.test(decodeURI(f.name)); });
    for (var f = 0; f < F.length; f++) {
        var nm = decodeURI(F[f].name), busy = false;
        for (var q = 0; q < app.documents.length; q++) if (app.documents[q].name == nm) busy = true;
        if (busy) { out.push(nm + " 열려 있음 — 건너뜀"); continue; }
        var doc = app.open(F[f]), nR = doc.rasterItems.length;
        try {
            var msg = rgFix(doc);
            if (doc.rasterItems.length != nR) throw new Error("그림 수 바뀜 " + nR + "→" + doc.rasterItems.length);
            rgFitView(doc);
            doc.saveAs(F[f], stCS6Options());
            var o = new ExportOptionsJPEG(); o.artBoardClipping = true; o.qualitySetting = 80; o.horizontalScale = o.verticalScale = 100;
            doc.exportFile(File(F[f].fsName.replace(/\.ai$/, ".jpg")), ExportType.JPEG, o);
            out.push("REGROUP_OK " + nm + " · " + msg);
        } catch (e) { out.push("ERROR " + nm + ": " + e.message + " line " + e.line); }
        try { doc.close(SaveOptions.DONOTSAVECHANGES); } catch (e) {
            for (q = app.documents.length - 1; q >= 0; q--) if (app.documents[q].fullName.fsName == F[f].fsName) app.documents[q].close(SaveOptions.DONOTSAVECHANGES); }
        var lf = File("C:/ip26/outA/regroup.txt"); lf.encoding = "UTF-8"; lf.open("w"); lf.write(out.join("\n")); lf.close();
    }
}
