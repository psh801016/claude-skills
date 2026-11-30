app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 동아시아 기후대화 사본 구조를 깊이 4까지(판 대지가 없는 원본 — 판 모양 찾기). 저장 안 함.
var MM=72/25.4, R="C:/mvv/tmp/eacd_out/", L=new File(R+"probe2.txt"); L.encoding="UTF-8"; L.open("w");
function f(b){ return "L"+(b[0]/MM).toFixed(1)+" T"+(b[1]/MM).toFixed(1)+" "+((b[2]-b[0])/MM).toFixed(1)+"x"+((b[1]-b[3])/MM).toFixed(1); }
function walk(c,ind,dep){ for(var j=0;j<c.pageItems.length;j++){ var it=c.pageItems[j]; if(it.parent!==c&&c.typename!="Layer") continue;
  var s=ind+it.typename+" '"+it.name+"' "+f(it.geometricBounds)+(it.clipping?" CLIP":"")+(it.hidden?" HID":"")+" op="+it.opacity;
  if(it.typename=="PathItem") s+=" fill="+it.filled+" stroke="+it.stroked;
  if(it.typename=="GroupItem") s+=" 자식="+it.pageItems.length+(it.clipped?" clipped":"");
  if(it.typename=="TextFrame") s+=" 글:"+it.contents.replace(/[\r\n]+/g," / ").substr(0,40);
  if(it.typename=="RasterItem") s+=" cs="+it.imageColorSpace;
  L.writeln(s); if(it.typename=="GroupItem"&&dep<4&&it.pageItems.length<40) walk(it,ind+"  ",dep+1); } }
var FS=["등록데스크","기업간판"];
for(var q=0;q<FS.length;q++){ var d=app.open(new File(R+FS[q]+".ai")); L.writeln("=== "+FS[q]); try{ for(var l=0;l<d.layers.length;l++) walk(d.layers[l],"",0); }catch(e){ L.writeln("ERR "+e+" "+e.line); } d.close(SaveOptions.DONOTSAVECHANGES); }
L.close();
