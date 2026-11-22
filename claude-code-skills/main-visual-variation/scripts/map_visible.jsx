app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 환황해 목공 판 3D 맵 PNG: 판 대지에서 여유(사방 10 시트mm=실물 100) 뺀 보이는 면만, 0.567px/실물mm(=시트 144dpi)
var D="C:/mvv/tmp/hwh_wood", OUT=D+"/map", L=new File(D+"/map.txt"); L.encoding="UTF-8"; L.open("w"); var MM=72/25.4;
Folder(OUT).create();
var FS=["포토존_홍보부스","등록데스크","콘솔가림막"];
for(var q=0;q<FS.length;q++){ try{ var d=app.open(new File(D+"/"+FS[q]+".ai"));
 for(var a=0;a<d.artboards.length;a++){ var n=d.artboards[a].name; if(n=="시트"||n=="등록앞판") continue; var r=d.artboards[a].artboardRect, b=10*MM;
  var o=new ImageCaptureOptions(); o.resolution=144; o.antiAliasing=true; o.transparency=false;
  d.imageCapture(new File(OUT+"/"+n+".png"),[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); L.writeln(n+" "+((r[2]-r[0])/MM-20).toFixed(0)+"x"+((r[1]-r[3])/MM-20).toFixed(0)); }
 d.close(SaveOptions.DONOTSAVECHANGES); }catch(e){ L.writeln("ERR "+FS[q]+" "+e+" "+e.line); } }
L.close();
