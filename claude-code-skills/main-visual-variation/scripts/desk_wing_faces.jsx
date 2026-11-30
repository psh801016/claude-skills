// 엘타워 등록데스크 정리: 5줄 라벨 + 날개 둥글게 양면(양끝 = 바깥면/안쪽면, 가운데 = 안쪽면/안쪽면) (2026-11-24)
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM=72/25.4, W="C:/mvv/tmp/cyber/", L=new File(W+"desk_log.txt"); L.encoding="UTF-8"; L.open("w");
var d=app.open(new File(W+"엘타워_등록데스크.ai")); var Y=d.layers[0];
function g(it){ var b=it.geometricBounds; return {l:b[0]/MM,t:-b[1]/MM,w:(b[2]-b[0])/MM,h:(b[1]-b[3])/MM}; }
function mv(it,dx,dy){ it.translate(dx*MM,-dy*MM); }
function ab(name){ for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name==name) return a; return -1; }
var r3=d.artboards[ab("데스크3")].artboardRect, A3={l:r3[0]/MM,t:-r3[1]/MM};
var inn=[], out=[];
for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.parent!=Y) continue; var q=g(it), cx=q.l+q.w/2, cy=q.t+q.h/2;
  if(cx>A3.l && cx<A3.l+45 && cy>A3.t && cy<A3.t+250) inn.push(it);
  else if(cx>A3.l+60 && cx<A3.l+140 && cy>A3.t && cy<A3.t+250) out.push(it); }
L.writeln("안쪽면 항목="+inn.length+" 바깥면 항목="+out.length);
function grp(a){ var G=Y.groupItems.add(); for(var k=0;k<a.length;k++) a[k].move(G,ElementPlacement.PLACEATEND); return G; }
function mainPath(G){ var best=null; for(var k=0;k<G.pathItems.length;k++){ var q=g(G.pathItems[k]); if(Math.abs(q.w-45)<0.5&&Math.abs(q.h-248)<0.5){ if(!best||q.t<g(best).t) best=G.pathItems[k]; } } return best; }
// 위쪽: 안쪽면을 180° 돌려 판 사각형이 (l,t) 에 오게
function topRot(src,l,t){ var u=src.duplicate(); u.rotate(180,true,true,true,true,Transformation.CENTER); var p=g(mainPath(u)); mv(u,l-p.l,t-p.t); return u; }
function bottomAt(G,l,t){ var p=g(mainPath(G)); mv(G,l-p.l,t-p.t); }
var Gin=grp(inn), Gout=grp(out);
var pin=g(mainPath(Gin)), pout=g(mainPath(Gout)); L.writeln("판 안쪽 "+pin.w.toFixed(1)+"x"+pin.h.toFixed(1)+" 바깥 "+pout.w.toFixed(1)+"x"+pout.h.toFixed(1));
// 가운데 날개: 데스크3 자리, 아래 = 안쪽면, 위 = 안쪽면 180°
var Lc=A3.l, Tc=A3.t; var top1=topRot(Gin,Lc,Tc); var bot1=Gin.duplicate(); bottomAt(bot1,Lc,Tc+248);
var GC=Y.groupItems.add(); top1.move(GC,ElementPlacement.PLACEATEND); bot1.move(GC,ElementPlacement.PLACEATEND); GC.name="가운데 날개";
d.artboards[ab("데스크3")].artboardRect=[Lc*MM,-Tc*MM,(Lc+45)*MM,-(Tc+496)*MM]; d.artboards[ab("데스크3")].name="가운데 날개";
// 양끝 날개: 오른쪽 옆, 아래 = 바깥면, 위 = 안쪽면 180°
var Le=Lc+130, Te=Tc; var top2=topRot(Gin,Le,Te); bottomAt(Gout,Le,Te+248);
var GE=Y.groupItems.add(); top2.move(GE,ElementPlacement.PLACEATEND); Gout.move(GE,ElementPlacement.PLACEATEND); GE.name="양끝 날개";
var abE=d.artboards.add([Le*MM,-Te*MM,(Le+45)*MM,-(Te+496)*MM]); abE.name="양끝 날개";
Gin.remove();
// 라벨
var F=app.textFonts.getByName("GmarketSansMedium");
function lab(s,abn){ var r=d.artboards[ab(abn)].artboardRect; var t=Y.textFrames.add(); t.contents=s; t.textRange.characterAttributes.textFont=F; t.textRange.characterAttributes.size=34.67;
  var b=t.geometricBounds; t.translate(r[0]-b[0], (r[1]+8*MM)-b[3]); L.writeln("라벨 "+abn+" → "+s.replace(/\r/g," / ")); }
lab("등록데스크 상단\r현수막\r상하단 바미싱\r2930x500mm\r1ea","데스크1");
lab("등록데스크 하단\r현수막\r상하단 바미싱\r2930x1000mm\r1ea","데스크2");
lab("안내데스크 상단\r현수막\r상하단 바미싱\r1940x500mm\r1ea","데스크1 사본");
lab("안내데스크 하단\r현수막\r상하단 바미싱\r1940x1000mm\r1ea","데스크2 사본");
lab("데스크 가운데 날개\r현수막\r둥글게 양면\r450x4960mm\r1ea","가운데 날개");
lab("데스크 양끝 날개\r현수막\r둥글게 양면\r450x4960mm\r2ea","양끝 날개");
for(var a=0;a<d.artboards.length;a++){ var r=d.artboards[a].artboardRect; L.writeln("대지 "+d.artboards[a].name+" "+((r[2]-r[0])/MM*10).toFixed(0)+"x"+((r[1]-r[3])/MM*10).toFixed(0)); }
var V=null; for(var a=0;a<d.artboards.length;a++){ var b=d.artboards[a].artboardRect; if(!V) V=b.slice(); else {V[0]=Math.min(V[0],b[0]);V[1]=Math.max(V[1],b[1]);V[2]=Math.max(V[2],b[2]);V[3]=Math.min(V[3],b[3]);} }
for(var k=0;k<Y.textFrames.length;k++){ var b=Y.textFrames[k].geometricBounds; if(Y.textFrames[k].parent!=Y) continue; V[0]=Math.min(V[0],b[0]);V[1]=Math.max(V[1],b[1]);V[2]=Math.max(V[2],b[2]); }
var m=0.04*Math.max(V[2]-V[0],V[1]-V[3]); V=[V[0]-m,V[1]+m,V[2]+m,V[3]-m];
var o=new ImageCaptureOptions(); o.resolution=Math.max(72,Math.min(300,12000/(V[2]-V[0])*72)); o.antiAliasing=true; o.transparency=false;
d.save(); d.imageCapture(new File(W+"cf_desk.png"),V,o); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED"); L.close();
