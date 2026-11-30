// 지식재산대전 2026 국민안전발명챌린지 부스 — 발주 원본에 판마다 라벨 5줄 + 제목 + 시트(회색 바탕) 넣기 (2026-11-23 ASURA님 "발주출력용으로 사이즈랑 해서 문구 넣고 갯수 파악해서 원본수정")
// 사본(C:/mvv/tmp/safe_booth/src.ai)만 연다. 옥타 현수막 상하단 바미싱("블럭부스 아녀 저건 / 현수막 옥타여 상하단 바미싱").
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM = 72 / 25.4, W = "C:/mvv/tmp/safe_booth/";
var LOG = new File(W + "label_log.txt"); LOG.encoding = "UTF-8"; LOG.open("w");
for (var k0 = app.documents.length - 1; k0 >= 0; k0--) { var nm0 = app.documents[k0].name; if (nm0 == "src.ai" || nm0 == "work.ai") app.documents[k0].close(SaveOptions.DONOTSAVECHANGES); }
// 수량 = 렌더 5장(정면·투시·측면·조감·평면)에서 센 값. 기둥 8개(모서리 4 + 게이트 4), 기둥마다 950면 2·450면 2.
var J = { "01": ["게이트 상단", 4], "02": ["기둥 정면 A", 4], "03": ["기둥 측면", 16], "04": ["기둥 정면 B", 4],
          "05": ["기둥 안쪽", 8], "06": ["측면 백월", 2], "07": ["정면 백월", 4], "08": ["안내데스크", 1] };
var PT = 34, TITLE_PT = 150, GAP = 4, SPREAD07 = 30, MARGIN = 35;
function k(v) { var c = new CMYKColor(); c.cyan = 0; c.magenta = 0; c.yellow = 0; c.black = v; return c; }
function font(ns) { for (var i = 0; i < ns.length; i++) { try { return app.textFonts.getByName(ns[i]); } catch (e) {} } throw new Error("글꼴 없음 " + ns.join(",")); }
function gb(it) { return it.visibleBounds; }
function clipOf(g) { for (var q = 0; q < g.pageItems.length; q++) if (g.pageItems[q].clipping) return g.pageItems[q]; return null; }
var d = null;
try {
  d = app.open(new File(W + "src.ai"));
  var fM = font(["GmarketSansMedium", "GmarketSansTTFMedium"]), fB = font(["GmarketSansBold", "GmarketSansTTFBold"]);
  var Y = d.layers.getByName("레이어 1");
  // 1) 대지에서 4m 떨어진 찌꺼기(오타 'ㅈ' 글자·빈 사각형)만 든 'Layer 1' 정리
  try { var S = d.layers.getByName("Layer 1"); LOG.writeln("찌꺼기 레이어 'Layer 1' 항목=" + S.pageItems.length); for (var s = S.pageItems.length - 1; s >= 0; s--) S.pageItems[s].remove(); S.remove(); } catch (e) { LOG.writeln("Layer 1 없음"); }
  // 2) 07(정면 백월)을 30mm 내려 06과의 틈(79mm)에 라벨 자리 확보 — 라벨을 옮기지 말고 판 사이를 벌린다
  var ab7 = null; for (var a = 0; a < d.artboards.length; a++) if (d.artboards[a].name == "07") ab7 = d.artboards[a];
  var r7 = ab7.artboardRect, mv = 0;
  for (var i = 0; i < Y.pageItems.length; i++) { var it = Y.pageItems[i], b = gb(it), cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2;
    if (cx > r7[0] && cx < r7[2] && cy < r7[1] && cy > r7[3]) { it.translate(0, -SPREAD07 * MM); mv++; } }
  ab7.artboardRect = [r7[0], r7[1] - SPREAD07 * MM, r7[2], r7[3] - SPREAD07 * MM];
  LOG.writeln("07 내림 " + SPREAD07 + "mm 항목=" + mv);
  // 3) 라벨 5줄 (판 왼쪽 위에 붙여 위로)
  var LB = d.layers.add(); LB.name = "발주 라벨";
  var labTop = -1e9, minL = 1e9;
  for (var a = 0; a < d.artboards.length; a++) { var A = d.artboards[a], j = J[A.name]; if (!j) { LOG.writeln("라벨 없음 대지 " + A.name); continue; }
    var r = A.artboardRect, w = Math.round((r[2] - r[0]) / MM) * 10, h = Math.round((r[1] - r[3]) / MM) * 10;
    var tf = LB.textFrames.add(); tf.contents = j[0] + "\r현수막\r상하단 바미싱\r" + w + "x" + h + "mm\r" + j[1] + "ea";
    var ca = tf.textRange.characterAttributes; ca.textFont = fM; ca.size = PT; ca.fillColor = k(100); ca.autoLeading = true;
    tf.left = r[0]; tf.top = r[1] + GAP * MM + tf.height;
    labTop = Math.max(labTop, tf.top); minL = Math.min(minL, r[0]);
    LOG.writeln("대지 " + A.name + " " + j[0] + " " + w + "x" + h + "mm " + j[1] + "ea 라벨 " + (tf.width / MM).toFixed(1) + "x" + (tf.height / MM).toFixed(1) + "mm"); }
  // 4) 제목
  var T = LB.textFrames.add(); T.contents = "국민안전발명챌린지"; var tc = T.textRange.characterAttributes; tc.textFont = fB; tc.size = TITLE_PT; tc.fillColor = k(100);
  T.left = minL; T.top = labTop + 25 * MM + T.height;
  // 5) 시트 대지 + 회색 바탕(K25, 판이 밝은 백월이라 회색)
  var u = null;
  for (var l = 0; l < d.layers.length; l++) { var L = d.layers[l]; for (var q = 0; q < L.pageItems.length; q++) { var p = L.pageItems[q]; if (p.hidden) continue; var bb = gb(p);
    if (p.typename == "GroupItem" && p.clipped && clipOf(p)) bb = gb(clipOf(p));
    u = u ? [Math.min(u[0], bb[0]), Math.max(u[1], bb[1]), Math.max(u[2], bb[2]), Math.min(u[3], bb[3])] : bb; } }
  var sr = [u[0] - MARGIN * MM, u[1] + MARGIN * MM, u[2] + MARGIN * MM, u[3] - MARGIN * MM];
  var SA = d.artboards.add(sr); SA.name = "시트";
  var BG = d.layers.add(); BG.name = "시트 바탕"; BG.move(d, ElementPlacement.PLACEATEND);
  var bg = BG.pathItems.rectangle(sr[1], sr[0], sr[2] - sr[0], sr[1] - sr[3]); bg.stroked = false; bg.filled = true; bg.fillColor = k(25);
  LOG.writeln("시트 " + ((sr[2] - sr[0]) / MM).toFixed(0) + "x" + ((sr[1] - sr[3]) / MM).toFixed(0) + "mm 대지=" + d.artboards.length);
  // 6) 겹침 검사: 라벨끼리, 라벨과 판(대지)
  var bad = 0, tfs = []; for (var t = 0; t < LB.textFrames.length; t++) tfs.push(LB.textFrames[t]);
  function ov(a, b) { return a[0] < b[2] && b[0] < a[2] && a[3] < b[1] && b[3] < a[1]; }
  for (var x = 0; x < tfs.length; x++) { var bx = tfs[x].geometricBounds;
    for (var y2 = x + 1; y2 < tfs.length; y2++) if (ov(bx, tfs[y2].geometricBounds)) { bad++; LOG.writeln("겹침 라벨 " + tfs[x].contents.split("\r")[0] + " / " + tfs[y2].contents.split("\r")[0]); }
    for (var a = 0; a < d.artboards.length; a++) { if (d.artboards[a].name == "시트") continue; var ar = d.artboards[a].artboardRect; if (ov(bx, [ar[0], ar[1], ar[2], ar[3]])) { bad++; LOG.writeln("겹침 라벨-판 " + tfs[x].contents.split("\r")[0] + " / 대지 " + d.artboards[a].name); } } }
  LOG.writeln("겹침 검사 " + bad + "건");
  var so = new IllustratorSaveOptions(); so.pdfCompatible = true; so.compressed = true;
  d.saveAs(new File(W + "work.ai"), so);
  var o = new ImageCaptureOptions(); o.resolution = 150; o.antiAliasing = true; o.transparency = false;
  d.imageCapture(new File(W + "work_prev.png"), sr, o);
  LOG.writeln("SAVED work.ai");
  d.close(SaveOptions.DONOTSAVECHANGES);
} catch (e) { LOG.writeln("ERR " + e + " " + e.line); try { d.close(SaveOptions.DONOTSAVECHANGES); } catch (e2) {} }
LOG.close();
