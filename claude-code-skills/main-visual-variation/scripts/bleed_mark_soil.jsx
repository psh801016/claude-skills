app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 토양 2026 목공 불칼질 판에 ┌ 여유 표시(2026-11-24 ASURA님 "무대 목공백월 ㄱ 표시 왜 안넣어") — 사본만 연다.
// 실물 기준: 판 끝에서 100mm 안쪽, 한 변 100mm, K40 0.25pt, 이름 '여유 표시', 판 클립 묶음 안 클립패스 바로 위.
var MM=72/25.4, W="C:/mvv/tmp/soil_mark/", L=new File(W+"mark_log.txt"); L.encoding="UTF-8"; L.open("w");
var T={"무대디자인":{s:10,ab:["01"]}}; // 2026-11-24 "목공 백월만 ㄱ 자 넣으라고 다른건 아녀" — 슬로프·등록데스크 빼기
var K40=new CMYKColor(); K40.cyan=0; K40.magenta=0; K40.yellow=0; K40.black=40;
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function near(a,b){ for(var i=0;i<4;i++) if(Math.abs(a[i]-b[i])>0.5) return false; return true; }
for(var k0=app.documents.length-1;k0>=0;k0--){ var n0=app.documents[k0].fullName.fsName; if(n0.indexOf("soil_mark")>=0) app.documents[k0].close(SaveOptions.DONOTSAVECHANGES); }
for(var nm in T){ var d=null; try{ d=app.open(new File(W+nm+".ai")); var c=T[nm], e=100/c.s*MM, add=0;
  for(var a=0;a<d.artboards.length;a++){ var A=d.artboards[a]; if((","+c.ab.join(",")+",").indexOf(","+A.name+",")<0) continue; var r=A.artboardRect, g=null;
   for(var l=0;l<d.layers.length;l++) for(var q=0;q<d.layers[l].pageItems.length;q++){ var it=d.layers[l].pageItems[q]; if(it.typename=="GroupItem"&&it.clipped&&clipOf(it)&&near(gb(clipOf(it)),r)) g=it; }
   if(!g) throw new Error("판 클립 묶음 없음 "+A.name);
   for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].name=="여유 표시") throw new Error("이미 있음 "+A.name);
   var x=r[0]+e, y=r[1]-e, m=g.pathItems.add(); var s=e/3; m.setEntirePath([[x,y-s],[x,y],[x+s,y]]); /* 2026-11-24 "너무 커 / 3/1 사이즈로 줄여": 한 변 100→33mm, 모서리는 여유선 그대로 */ m.closed=false; m.filled=false; m.stroked=true; m.strokeColor=K40; m.strokeWidth=0.05; m.opacity=30; /* 2026-11-24 ASURA님 "두께 0.05 투명도 30% 로 만들어 항상" */ m.name="여유 표시";
   m.move(clipOf(g),ElementPlacement.PLACEAFTER); add++;
   L.writeln(nm+" 대지 "+A.name+" 실물 "+Math.round((r[2]-r[0])/MM*c.s)+"x"+Math.round((r[1]-r[3])/MM*c.s)+" ┌ 안쪽 "+(e/MM*c.s).toFixed(0)+"mm 한변 "+(e/3/MM*c.s).toFixed(1)+"mm"); }
  d.save(); L.writeln(nm+" 넣음="+add+" SAVED"); d.close(SaveOptions.DONOTSAVECHANGES);
 }catch(er){ L.writeln("ERR "+nm+" "+er+" "+er.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} } }
L.close();
