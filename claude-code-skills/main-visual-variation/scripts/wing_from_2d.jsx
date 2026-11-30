app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 날개 = 2D팀 히스토리월 목공 날개와 동일 디자인(ASURA님 2026-11-22 "날개는 이걸로 디자인 동일하게"):
// hist_out.ai(2D _출 사본) 레이어1의 80x270 묶음 → 원본 포토존_홍보부스·등록데스크의 날개 판(클립 폭 80) 안 내용 교체. 클립패스·┌ 여유 표시는 유지.
// 저장 후 날개 맵(목_*날개*.png, 여유 뺀 면·표시 숨김)과 컨펌 그림 다시.
var MM=72/25.4, D="C:/mvv/tmp/hwh_wood", R="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/원본/", MAP="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File(D+"/wing2d.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
try{
 var H=app.open(new File(D+"/hist_out.ai")), src=null, HY=H.layers[H.layers.length-1];
 for(var l=0;l<H.layers.length;l++){ var Y=H.layers[l]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k], b=gb(it); if(it.typename=="GroupItem"&&Math.abs((b[2]-b[0])/MM-80)<0.6&&Math.abs((b[1]-b[3])/MM-270)<0.6) src=it; } }
 if(!src) throw "2D 날개 묶음 못 찾음"; L.writeln("2D 날개 자식="+src.pageItems.length);
 var FS=["포토존_홍보부스","등록데스크"];
 for(var q=0;q<FS.length;q++){ var d=null, op=false;
  for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name==FS[q]+".ai"&&x.fullName.fsName.indexOf("환황해")>=0&&x.fullName.fsName.indexOf("원본")>=0) d=x; }
  if(d&&!d.saved){ L.writeln("SKIP 저장 안 된 변경 "+FS[q]); continue; }
  if(!d){ d=app.open(new File(R+FS[q]+".ai")); op=true; }
  var Y=d.layers[0], n=0;
  for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(!(g.typename=="GroupItem"&&g.clipped&&clipOf(g))) continue; var cp=clipOf(g), c=gb(cp);
   if(Math.abs((c[2]-c[0])/MM-80)>0.6||Math.abs((c[1]-c[3])/MM-270)>0.6) continue;
   var mark=null; for(var j=g.pageItems.length-1;j>=0;j--){ var it=g.pageItems[j]; if(it===cp) continue; if(it.name=="여유 표시"){ mark=it; continue; } it.remove(); }
   var w=src.duplicate(d.layers[0],ElementPlacement.PLACEATBEGINNING); w.move(g,ElementPlacement.PLACEATEND); var wb=gb(w); w.translate(c[0]-wb[0],c[1]-wb[1]);
   if(mark) mark.move(cp,ElementPlacement.PLACEAFTER);
   n++; L.writeln(FS[q]+" 날개 L"+(c[0]/MM).toFixed(1)+" 교체 (┌ "+(mark?"유지":"없음")+")"); }
  d.save();
  var marks=[]; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped) for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].name=="여유 표시") marks.push(g.pageItems[j]); }
  for(var a=0;a<d.artboards.length;a++){ var nm=d.artboards[a].name, r=d.artboards[a].artboardRect, o=new ImageCaptureOptions(); o.antiAliasing=true; o.transparency=false;
   if(nm=="시트"){ o.resolution=Math.max(72,Math.min(300,12000/(r[2]-r[0])*72)); d.imageCapture(new File(D+"/cf_"+FS[q]+".png"),r,o); continue; }
   if(nm.indexOf("날개")<0) continue;
   for(var m=0;m<marks.length;m++) marks[m].hidden=true; o.resolution=144; var bb=10*MM; d.imageCapture(new File(MAP+"목_"+nm+".png"),[r[0]+bb,r[1]-bb,r[2]-bb,r[3]+bb],o); for(var m=0;m<marks.length;m++) marks[m].hidden=false; L.writeln("  맵 목_"+nm+".png"); }
  if(op) d.close(SaveOptions.DONOTSAVECHANGES); else d.save(); L.writeln(FS[q]+" SAVED 날개 "+n); }
 H.close(SaveOptions.DONOTSAVECHANGES);
}catch(e){ L.writeln("ERR "+e+" "+(e.line||"")); }
L.close();
