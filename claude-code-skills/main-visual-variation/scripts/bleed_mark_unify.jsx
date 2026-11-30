app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// ┌ 여유 표시 통일(ASURA님 2026-11-22 "ㄱ 자표시 왜 사이즈가 다 틀려 동일하게 넣어"):
// 날개에 2D 히스토리월에서 딸려온 ┌(19.5x19.5, 0.11pt)가 우리 표시(10x10, 0.25pt, 모서리 10)와 겹쳐 있음 → 2D 것만 지움.
// 콘솔 등 이름 없는 10x10 표시는 '여유 표시'로 이름만 붙임. 저장 후 날개 맵(여유 뺀 면·표시 숨김)·컨펌 그림 다시.
var MM=72/25.4, D="C:/mvv/tmp/hwh_wood", R="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/원본/", MAP="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File(D+"/mark_unify.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function sz(it){ var b=gb(it); return [(b[2]-b[0])/MM,(b[1]-b[3])/MM]; }
function scan(c,cb,dep){ for(var j=c.pageItems.length-1;j>=0;j--){ var it=c.pageItems[j]; if(it.typename=="GroupItem"&&dep<5) scan(it,cb,dep+1); else cb(it); } }
function isMark(it){ if(it.typename!="PathItem"||it.clipping||it.filled||!it.stroked||it.pathPoints.length!=3) return false; var s=sz(it); return s[0]<25&&s[1]<25&&Math.abs(s[0]-s[1])<0.6; }
var FS=["포토존_홍보부스","등록데스크","콘솔가림막"];
for(var q=0;q<FS.length;q++){ var d=null, op=false;
 for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name==FS[q]+".ai"&&x.fullName.fsName.indexOf("환황해")>=0&&x.fullName.fsName.indexOf("원본")>=0) d=x; }
 try{ if(d&&!d.saved) throw "열린 문서에 저장 안 된 변경 — 손대지 않음";
  if(!d){ d=app.open(new File(R+FS[q]+".ai")); op=true; }
  var del=0, nm=0, keep=[], Y=d.layers[0];
  scan(Y,function(it){ if(!isMark(it)) return; var s=sz(it);
    if(Math.abs(s[0]-10)<0.6&&Math.abs(it.strokeWidth-0.25)<0.01){ if(it.name!="여유 표시"){ it.name="여유 표시"; nm++; } keep.push(it); }
    else { L.writeln("  지움 "+s[0].toFixed(1)+"x"+s[1].toFixed(1)+" "+it.strokeWidth.toFixed(2)+"pt"); it.remove(); del++; } },0);
  L.writeln(FS[q]+": 지움 "+del+" / 이름붙임 "+nm+" / 남은 표시 "+keep.length+"개(전부 10x10 0.25pt)");
  if(del||nm){ d.save(); L.writeln("  SAVED"); }
  for(var a=0;a<d.artboards.length;a++){ var n=d.artboards[a].name, r=d.artboards[a].artboardRect, o=new ImageCaptureOptions(); o.antiAliasing=true; o.transparency=false;
   if(n=="시트"){ o.resolution=Math.max(72,Math.min(300,12000/(r[2]-r[0])*72)); d.imageCapture(new File(D+"/cf_"+FS[q]+".png"),r,o); continue; }
   if(n.indexOf("날개")<0) continue;
   for(var m=0;m<keep.length;m++) keep[m].hidden=true; o.resolution=144; var b=10*MM; d.imageCapture(new File(MAP+"목_"+n+".png"),[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); for(var m=0;m<keep.length;m++) keep[m].hidden=false; L.writeln("  맵 목_"+n+".png"); }
  if(op) d.close(SaveOptions.DONOTSAVECHANGES); else if(del||nm) d.save();
 }catch(e){ L.writeln("ERR "+FS[q]+" "+e+" "+(e.line||"")); } }
L.close();
