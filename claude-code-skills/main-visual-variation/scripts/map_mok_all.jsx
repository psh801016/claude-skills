app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 환황해 목공 원본 3개(포토존_홍보부스·등록데스크·콘솔가림막) → map 폴더 "목_<대지>.png" 전부 다시(여유 사방 10시트mm 뺀 면, 144dpi, ┌ 여유 표시 숨김). 원본은 저장 안 함.
var MM=72/25.4, R="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/원본/", MAP="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File("C:/mvv/tmp/hwh_wood/mok_all.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
var FS=["포토존_홍보부스","등록데스크","콘솔가림막"];
for(var q=0;q<FS.length;q++){ var d=null, op=false;
 for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name==FS[q]+".ai"&&x.fullName.fsName.indexOf("환황해")>=0) d=x; }
 try{ if(!d){ d=app.open(new File(R+FS[q]+".ai")); op=true; }
  var marks=[], Y=d.layers[0];
  function scan(c,dep){ for(var j=0;j<c.pageItems.length;j++){ var it=c.pageItems[j];
    if(it.typename=="PathItem"&&!it.clipping&&it.stroked&&!it.filled&&(gb(it)[2]-gb(it)[0])<12*MM&&(gb(it)[1]-gb(it)[3])<12*MM&&!it.hidden) marks.push(it);
    if(it.typename=="GroupItem"&&dep<3) scan(it,dep+1); } }
  scan(Y,0); for(var m=0;m<marks.length;m++) marks[m].hidden=true;
  for(var a=0;a<d.artboards.length;a++){ var n=d.artboards[a].name; if(n=="시트"||/^Artboard|^대지/.test(n)) continue; var r=d.artboards[a].artboardRect, b=10*MM, o=new ImageCaptureOptions(); o.resolution=144; o.antiAliasing=true; o.transparency=false;
   var f=new File(MAP+"목_"+n+".png"); d.imageCapture(f,[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); L.writeln("목_"+n+".png "+((r[2]-r[0])/MM*10-200).toFixed(0)+"x"+((r[1]-r[3])/MM*10-200).toFixed(0)+"mm "+(f.exists?"OK":"없음")); }
  for(var m=0;m<marks.length;m++) marks[m].hidden=false; L.writeln(FS[q]+" 표시숨김="+marks.length);
  if(op) d.close(SaveOptions.DONOTSAVECHANGES); }catch(e){ L.writeln("ERR "+FS[q]+" "+e+" "+e.line); } }
L.close();
