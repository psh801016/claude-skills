// 출력 3단계: 원본 사본 → 비교 jpg → 판 안을 TIFF로(글자·로고·여유표시는 벡터로 남김) → 판 위 로고 묶기 → 글자깨기 → 검사 → CS6 저장 + _출.jpg
#include "C:/mvv/jsx/kobc_out_lib.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var dir=readDir(), LOG=new File(dir+"/_out2.txt"); LOG.encoding="UTF-8"; LOG.open("w");
var OUTNM={"등록데스크_발주":"등록데스크_출","콘솔가림막_목공_발주":"콘솔가림막_목공_출"};
function jpg(d,f){ var e=new ExportOptionsJPEG(); e.qualitySetting=90; e.horizontalScale=e.verticalScale=150; e.artBoardClipping=true; d.exportFile(new File(f), ExportType.JPEG, e); }
function inside(b,r){ return b[0]>=r[0]-0.5&&b[2]<=r[2]+0.5&&b[1]<=r[1]+0.5&&b[3]>=r[3]-0.5; }
for (var nm in PANELS){ var d=null; try{ d=app.open(new File(dir+"/"+nm+".ai")); jpg(d,dir+"/c_"+nm+".jpg");
  var pan=findPanels(d,PANELS[nm]); if (pan.length!=PANELS[nm].length) throw new Error("판 "+pan.length);
  // 글꼴 확인(없으면 글자깨기가 다른 글꼴로 바뀜 → 중단)
  var miss=[]; for (var t=0;t<d.textFrames.length;t++){ var tr=d.textFrames[t].textRanges; for (var q=0;q<tr.length;q++){ var fn=tr[q].characterAttributes.textFont.name; try{ app.textFonts.getByName(fn); }catch(e){ if (("|"+miss.join("|")+"|").indexOf("|"+fn+"|")<0) miss.push(fn); } } }
  if (miss.length) throw new Error("글꼴 없음 "+miss.join(","));
  var rast0=d.rasterItems.length, rep=[], remR=0;
  for (var i=0;i<pan.length;i++){ var P=pan[i], g=P.g, rm=[], keep=[];
    for (var j=0;j<g.pageItems.length;j++){ var ch=g.pageItems[j], k=isKeep(ch); if (k) keep.push(k); else rm.push(ch); }
    var c1=d.rasterItems.length; for (var j=0;j<rm.length;j++) rm[j].remove(); remR+=c1-d.rasterItems.length;
    var tif=new File(dir+"/t_"+nm.substr(0,4)+"_"+P.p.k+".tif"); if (!tif.exists) throw new Error("TIFF 없음 "+tif.fsName);
    var pre=[]; for (var j=0;j<d.rasterItems.length;j++) pre.push(d.rasterItems[j]);
    var pi=g.placedItems.add(); pi.file=tif; pi.embed();
    var R=null; for (var j=0;j<d.rasterItems.length;j++){ var c=d.rasterItems[j], nw=true; for (var m=0;m<pre.length;m++) if (pre[m]===c) nw=false; if (nw) R=c; }
    if (!R) throw new Error("그림 못 찾음 "+P.p.k); R.move(g, ElementPlacement.PLACEATEND);
    var b=P.cp.geometricBounds; R.width=b[2]-b[0]; R.height=b[1]-b[3]; R.left=b[0]; R.top=b[1];
    R.zOrder(ZOrderMethod.SENDTOBACK); var rb=R.geometricBounds;
    rep.push(P.p.k+" 지움="+rm.length+" 남김="+keep.join("/")+" 그림="+((rb[2]-rb[0])/MM*10).toFixed(0)+"x"+((rb[1]-rb[3])/MM*10).toFixed(0)+"mm 어긋남="+(Math.max(Math.abs(rb[0]-b[0]),Math.abs(rb[1]-b[1]),Math.abs(rb[2]-b[2]),Math.abs(rb[3]-b[3]))/MM).toFixed(2)+"mm");
  }
  // 판 위에 따로 놓인 로고·배지(최상위 묶음)는 그 판 묶음 안으로
  var L=d.layers[0], mv=[], tops=[]; for (var k2=0;k2<L.pageItems.length;k2++) tops.push(L.pageItems[k2]);
  for (var k2=0;k2<tops.length;k2++){ var it=tops[k2]; if (it.typename=="TextFrame"||isPanel(it,pan)||containsPanel(it,pan)) continue;
    for (var i=0;i<pan.length;i++){ var w=pan[i].g.parent; if (w.typename=="GroupItem" && inside(it.geometricBounds,pan[i].b)){ it.move(w, ElementPlacement.PLACEATBEGINNING); mv.push(pan[i].p.k); break; } } }
  // 글자깨기
  var tfs=[]; for (var t=0;t<d.textFrames.length;t++) tfs.push(d.textFrames[t]); for (var t=0;t<tfs.length;t++) tfs[t].createOutline();
  // 검사
  var rgb=0; for (var r=0;r<d.rasterItems.length;r++) if (d.rasterItems[r].imageColorSpace!=ImageColorSpace.CMYK) rgb++;
  var pan2=findPanels(d,PANELS[nm]), sz=[]; for (var i=0;i<pan2.length;i++){ var b=pan2[i].b; sz.push(pan2[i].p.k+" "+((b[2]-b[0])/MM*10).toFixed(0)+"x"+((b[1]-b[3])/MM*10).toFixed(0)); }
  var ok=(d.textFrames.length==0 && rgb==0 && d.placedItems.length==0 && pan2.length==pan.length && d.rasterItems.length==rast0-remR+pan.length && d.documentColorSpace==DocumentColorSpace.CMYK);
  LOG.writeln("== "+nm+"\n"+rep.join("\n")+"\n로고 묶음 이동="+mv.join(",")+"\n글자깨기="+tfs.length+" 남은글자="+d.textFrames.length+" 래스터="+d.rasterItems.length+"(전 "+rast0+" 판안 지운 그림 "+remR+") RGB="+rgb+" 링크="+d.placedItems.length+" 판="+sz.join(" | ")+"\n검사="+(ok?"통과":"불통과"));
  if (ok){ var so=new IllustratorSaveOptions(); so.compatibility=Compatibility.ILLUSTRATOR16; so.pdfCompatible=true; so.embedICCProfile=false; so.compressed=true;
    d.saveAs(new File(dir+"/"+OUTNM[nm]+".ai"), so); jpg(d,dir+"/"+OUTNM[nm]+".jpg"); LOG.writeln("SAVED"); }
  d.close(SaveOptions.DONOTSAVECHANGES);
 }catch(e){ LOG.writeln("ERR "+nm+" "+e.message+" "+e.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} } }
LOG.close();
