// 지식재산대전 2026 A·D 간판 출력(_출) 조립 — 2026-11-25 고객 "간판 A랑 D 먼저 발주" (B·C 는 재확인 중이라 보류)
// C:/ip26/outA/job.txt 한 줄 = "<키>|<원본 이름>" (파일마다 따로 돌린다 — 여러 파일 한 번에 돌리면 첫 파일 뒤 멈춘 이력, 12-19)
// 원본 사본(C:/ip26/out) → C:/ip26/final/<이름>_출.ai. 간판(293x75)·켈지(95x20) 클리핑 묶음을 render_ad.py 의 72ppi CMYK 그림으로 바꾸고
// 위 번호 라벨·제목·켈지 설명은 글자깨기, 오버프린트 끔, 한 줄(10장)씩 그룹, CS6 저장 + _출.jpg. 다른 문서(ASURA님 작업 문서)는 건드리지 않는다.
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
$.global.FT_NO_MAIN = true;
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/fill_template.jsx"));
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/scripts/sign_tools.jsx"));
$.global.RG_NO_MAIN = true;
$.evalFile(File("C:/Users/PSH/.agents/skills/illustrator-data-merge/examples/ip_fair_2026/regroup_out.jsx"));
$.global.RG_NO_MAIN = false;   // 일러 엔진 전역은 다음 스크립트까지 남는다 — 안 끄면 뒤에 단독 실행한 regroup_out.jsx 가 아무것도 안 하고 끝난다 (2026-11-26 실측: 3초, 로그 그대로)
var out = [], W = "C:/ip26/outA/";
var jf = File(W + "job.txt"); jf.encoding = "UTF-8"; jf.open("r"); var job = jf.read().replace(/^\uFEFF/, "").replace(/\s+$/, "").split("|"); jf.close();
var KEY = job[0], ONAME = job[1];
var SRC = File("C:/ip26/out/" + ONAME + ".ai"), DST = File("C:/ip26/final/" + ONAME + "_출.ai"), JPG = File("C:/ip26/final/" + ONAME + "_출.jpg");
Folder("C:/ip26/final").create();

function sizeOk(b, w, h) { return Math.abs((b[2] - b[0]) / MM - w) < 0.3 && Math.abs((b[1] - b[3]) / MM - h) < 0.3; }
function findClips(x, d, acc) {
    var k = kids(x);
    for (var i = 0; i < k.length; i++) {
        var it = k[i];
        if (it.typename != "GroupItem") continue;
        if (it.clipped) {
            var cp = stClipPathOf(it);
            if (cp) { var b = cp.geometricBounds; if (sizeOk(b, 293, 75) || sizeOk(b, 95, 20)) { acc.push({ g: it, b: b }); continue; } }
        }
        if (d < 6) findClips(it, d + 1, acc);
    }
    return acc;
}

var busy = false;
for (var q = 0; q < app.documents.length; q++) if (app.documents[q].name == ONAME + ".ai" || app.documents[q].name == ONAME + "_출.ai") busy = true;
if (busy) out.push("같은 이름 문서가 열려 있음 — 중단");
else {
    var doc = app.open(SRC);
    try {
        var tf = File(W + KEY + "/pos.tsv"); tf.encoding = "UTF-8"; tf.open("r"); var rows = tf.read().split("\n"); tf.close();
        var ab = doc.artboards[0].artboardRect, h0 = rows[0].split("\t");
        if (Math.abs(ab[2] - ab[0] - parseFloat(h0[1])) > 1 || Math.abs(ab[1] - ab[3] - parseFloat(h0[2])) > 1) throw new Error("대지 크기 다름 " + (ab[2] - ab[0]) + "x" + (ab[1] - ab[3]) + " / " + h0[1] + "x" + h0[2]);
        var found = [];
        for (var l = 0; l < doc.layers.length; l++) findClips(doc.layers[l], 0, found);
        if (found.length != rows.length - 1) throw new Error("클리핑 " + found.length + " / 위치표 " + (rows.length - 1));
        var plan = [], used = {};
        for (var r = 1; r < rows.length; r++) {
            var c = rows[r].split("\t"), x0 = ab[0] + parseFloat(c[1]), y0 = ab[1] - parseFloat(c[2]), hit = -1;
            for (var f = 0; f < found.length; f++) if (!used[f] && Math.abs(found[f].b[0] - x0) < 1 && Math.abs(found[f].b[1] - y0) < 1) { hit = f; break; }
            if (hit < 0) throw new Error(c[0] + " 자리에 클리핑 없음");
            used[hit] = true;
            var img = File(W + KEY + "/" + c[0] + ".tif"); if (!img.exists) throw new Error("그림 없음 " + c[0]);
            plan.push({ id: c[0], g: found[hit].g, b: found[hit].b, img: img });
        }

        doc.saveAs(DST);                                            // 여기부터 출력 파일만 고친다 (원본 사본은 그대로)
        var cards = [];
        for (var p = 0; p < plan.length; p++) {
            var P = plan[p], par = P.g.parent, it2 = stEmbed(par, P.img), b = P.b;
            it2.width = b[2] - b[0]; it2.height = b[1] - b[3]; it2.left = b[0]; it2.top = b[1];
            it2.move(P.g, ElementPlacement.PLACEBEFORE); it2.name = "출력그림_" + P.id;
            for (var an = it2.parent; an && an.typename == "GroupItem"; an = an.parent) an.note = "keep_out";
            P.g.remove();
            if (P.id.charAt(0) == "S") cards.push(par.typename == "GroupItem" && par.name != "자동생성" ? par : it2);
        }
        // 클리핑 묶음 밖에 따로 놓인 간판 내용(D: 이름·로고가 바탕 클리핑의 형제)은 그림에 이미 들어갔다 → 간판 자리 안에 통째로 든 조각은 지운다 (2026-11-25 D 1차: 그림 위에 벡터가 겹쳐 남음)
        var rects = []; for (p = 0; p < plan.length; p++) rects.push(plan[p].b);
        var E = 0.5 * MM, wiped = 0;
        function inside(b) { for (var q2 = 0; q2 < rects.length; q2++) { var R = rects[q2]; if (b[0] >= R[0] - E && b[2] <= R[2] + E && b[1] <= R[1] + E && b[3] >= R[3] - E) return true; } return false; }
        function wipe(x, d) {
            var k = kids(x);
            for (var i = k.length - 1; i >= 0; i--) {
                var it3 = k[i]; if (it3.typename == "RasterItem" || /^출력그림_/.test(it3.name)) continue;   // embed 결과가 그룹으로 감싸일 때가 있다(함정 11) → 이름표로 거른다
                if (it3.note == "keep_out") { if (it3.typename == "GroupItem") wipe(it3, d + 1); continue; }   // 그림을 품은 간판 묶음(D 는 라벨까지 판 안)은 지우지 말고 안으로
                if (inside(it3.geometricBounds)) { it3.remove(); wiped++; }
                else if (it3.typename == "GroupItem" && d < 6) wipe(it3, d + 1);
            }
        }
        for (l = 0; l < doc.layers.length; l++) wipe(doc.layers[l], 0);
        var tfs = []; for (var t = 0; t < doc.textFrames.length; t++) tfs.push(doc.textFrames[t]);
        for (t = 0; t < tfs.length; t++) tfs[t].createOutline();
        var op = 0;
        for (t = 0; t < doc.pathItems.length; t++) { var pi = doc.pathItems[t]; if (pi.fillOverprint) { pi.fillOverprint = false; op++; } if (pi.strokeOverprint) { pi.strokeOverprint = false; op++; } }
        var nR = doc.rasterItems.length, rgb = 0, ropl = 0;
        for (t = 0; t < nR; t++) { var ri = doc.rasterItems[t]; if (ri.imageColorSpace != ImageColorSpace.CMYK) rgb++; try { if (ri.overprint) { ri.overprint = false; ropl++; } } catch (e) {} }
        var left = []; for (l = 0; l < doc.layers.length; l++) findClips(doc.layers[l], 0, left);
        out.push(KEY + " 그림 " + plan.length + "(간판 " + cards.length + ") · 문서 그림 " + nR + " · RGB " + rgb + " · 남은 글자 " + doc.textFrames.length + " · 남은 클리핑 " + left.length + " · 끈 오버프린트 " + (op + ropl) + " · 지운 겹침 조각 " + wiped);
        if (nR == plan.length && rgb == 0 && doc.textFrames.length == 0 && left.length == 0) {
            var nRows = rgFix(doc);                                 // 그룹 규칙 통일(간판=그림+라벨 / 줄_n 10장 / 켈지 / 제목, 낱개 0) — 2026-11-25 "그룹핑 다시"
            rgFitView(doc);                                         // 열면 대지가 화면 가운데 — "간판이 위로 쭉 가 있어서 어딨는지 찾잖아"
            doc.saveAs(DST, stCS6Options());
            var o = new ExportOptionsJPEG(); o.artBoardClipping = true; o.qualitySetting = 80; o.horizontalScale = o.verticalScale = 100;
            doc.exportFile(JPG, ExportType.JPEG, o);
            out.push("BUILD_OK " + DST.fsName + " 줄 그룹 " + nRows);
        } else out.push("검사 불통과 — CS6 저장 안 함");
    } catch (e) { out.push("ERROR " + e.message + " line " + e.line); }
    try { doc.close(SaveOptions.DONOTSAVECHANGES); } catch (e) {
        for (q = app.documents.length - 1; q >= 0; q--) { var fn = app.documents[q].fullName.fsName; if (fn == SRC.fsName || fn == DST.fsName) app.documents[q].close(SaveOptions.DONOTSAVECHANGES); } }
}
var g = File(W + "build_" + KEY + ".txt"); g.encoding = "UTF-8"; g.open("w"); g.write(out.join("\n")); g.close();
