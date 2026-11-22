app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 열린 환황해 원본 2개: 목공 판마다 왼쪽 위 여유 표시(┌, 판 끝에서 10 시트mm 안쪽, 한 변 10 = 실물 100mm, K40 가는 선)를 클립 안 맨 위에 넣고,
// 맵 PNG(목_<대지>.png)는 표시를 숨긴 채 다시 뽑은 뒤 저장(ASURA님 "니가 고친거 저장하고 고쳐")
var MM=72/25.4, OUT="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File("C:/mvv/tmp/hwh_wood/mark_add.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
var K40=new CMYKColor(); K40.cyan=0; K40.magenta=0; K40.yellow=0; K40.black=40;
for(var i=0;i<app.documents.length;i++){ var d=app.documents[i], Y=d.layers[0];
 if(!(d.fullName.fsName.indexOf("환황해")>=0&&d.fullName.fsName.indexOf("원본")>=0)) continue;
 var marks=[];
 for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(!(g.typename=="GroupItem"&&g.clipped&&clipOf(g))) continue; var cp=clipOf(g), r=gb(cp);
  var x=r[0]+10*MM, y=r[1]-10*MM, s=10*MM;
  var m=g.pathItems.add(); m.setEntirePath([[x,y-s],[x,y],[x+s,y]]); m.closed=false; m.filled=false; m.stroked=true; m.strokeColor=K40; m.strokeWidth=0.25; m.name="여유 표시";
  m.move(cp,ElementPlacement.PLACEAFTER); marks.push(m);
  L.writeln(d.name+" 판 L"+(r[0]/MM).toFixed(1)+" "+((r[2]-r[0])/MM).toFixed(0)+"x"+((r[1]-r[3])/MM).toFixed(0)+" ┌ 넣음"); }
 for(var j=0;j<marks.length;j++) marks[j].hidden=true;
 for(var a=0;a<d.artboards.length;a++){ var n=d.artboards[a].name; if(n=="시트") continue; var r=d.artboards[a].artboardRect, b=10*MM, o=new ImageCaptureOptions(); o.resolution=144; o.antiAliasing=true; o.transparency=false;
  var f=new File(OUT+"목_"+n+".png"); d.imageCapture(f,[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); L.writeln("  목_"+n+".png "+(f.exists?"OK":"없음")); }
 for(var j=0;j<marks.length;j++) marks[j].hidden=false;
 d.save(); L.writeln(d.name+" SAVED saved="+d.saved); }
L.close();
