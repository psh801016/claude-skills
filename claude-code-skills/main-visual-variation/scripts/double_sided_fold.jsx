// 둥글게 양면: 울타리 앞판 5장(앞뒤 같은 팀 디자인)·가림막(앞 국문/뒤 영문) — 위쪽 절반 180° 돌려 한 묶음, 대지 세로 2배 (2026-11-24 "울타리는 전부 둥글게 양면 … 하나그룹으로")
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM=72/25.4, W="C:/mvv/tmp/cyber/", L=new File(W+"dbl_log.txt"); L.encoding="UTF-8"; L.open("w");
var d=app.open(new File(W+"SETEC_팀부스.ai")); var Y=d.layers[0];
function inR(it,r){ var b=it.geometricBounds,cx=(b[0]+b[2])/2,cy=(b[1]+b[3])/2; return cx>r[0]&&cx<r[2]&&cy<r[1]&&cy>r[3]; }
function grab(r){ var g=Y.groupItems.add(), a=[]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.parent==Y&&it!=g&&inR(it,r)) a.push(it);} for(var k=0;k<a.length;k++) a[k].move(g,ElementPlacement.PLACEATEND); return g; }
function clipRect(g){ for(var k=0;k<g.pageItems.length;k++){ var it=g.pageItems[k]; if(it.typename=="GroupItem"){ if(it.clipped) return it.pageItems[0].geometricBounds; var r=clipRect(it); if(r) return r; } } return null; }
// top 그룹을 180° 돌려 그 판 사각형이 [l,t,r,b] 에 오게
function rotTo(g,l,t){ g.rotate(180,true,true,true,true,Transformation.CENTER); var c=clipRect(g); g.translate(l-c[0], t-c[1]); }
var n=0;
for(var a=d.artboards.length-1;a>=0;a--){ var ab=d.artboards[a], nm=ab.name; if(nm.indexOf("울타리_")!=0) continue;
  var r=ab.artboardRect, H=r[1]-r[3]; var g=grab(r); g.translate(0,-H); var u=g.duplicate(); rotTo(u,r[0],r[1]);
  var G=Y.groupItems.add(); g.move(G,ElementPlacement.PLACEATEND); u.move(G,ElementPlacement.PLACEATEND); G.name=nm;
  ab.artboardRect=[r[0],r[1],r[2],r[3]-H]; n++; }
L.writeln("울타리 양면 "+n);
// 가림막: 대지 0 = 국문, 1 = 영문
var r0=d.artboards[0].artboardRect, r1=d.artboards[1].artboardRect, H=r0[1]-r0[3];
var kr=grab(r0), en=grab(r1); kr.translate(0,-H); rotTo(en,r0[0],r0[1]);
var G=Y.groupItems.add(); kr.move(G,ElementPlacement.PLACEATEND); en.move(G,ElementPlacement.PLACEATEND); G.name="가림막_둥글게양면";
d.artboards[0].artboardRect=[r0[0],r0[1],r0[2],r0[3]-H]; d.artboards[0].name="가림막"; d.artboards.remove(1);
L.writeln("가림막 양면 묶음");
for(var k=0;k<d.textFrames.length;k++){ var t=d.textFrames[k]; if(t.contents.indexOf("울타리")>=0&&t.contents.indexOf("2435x1000mm")>0){ t.contents=t.contents.replace("상하단 바미싱","둥글게 양면").replace("2435x1000mm","2435x2000mm"); L.writeln("라벨 "+t.contents.replace(/\r/g," / ")); } }
// 검사: 양면 대지 = 가로 2435/1940, 세로 2000
for(var a=0;a<d.artboards.length;a++){ var r=d.artboards[a].artboardRect, w=(r[2]-r[0])/MM*10, h=(r[1]-r[3])/MM*10; if(d.artboards[a].name.indexOf("울타리")==0||d.artboards[a].name=="가림막") L.writeln("대지 "+d.artboards[a].name+" "+w.toFixed(0)+"x"+h.toFixed(0)); }
var U=null; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.parent!=Y) continue; var b=it.visibleBounds;
  if(!U) U=b.slice(); else { U[0]=Math.min(U[0],b[0]);U[1]=Math.max(U[1],b[1]);U[2]=Math.max(U[2],b[2]);U[3]=Math.min(U[3],b[3]); } }
// 캡처는 대지 전체 범위 기준(클립 밖 넘침 제외)
var V=null; for(var a=0;a<d.artboards.length;a++){ var b=d.artboards[a].artboardRect; if(!V) V=b.slice(); else {V[0]=Math.min(V[0],b[0]);V[1]=Math.max(V[1],b[1]);V[2]=Math.max(V[2],b[2]);V[3]=Math.min(V[3],b[3]);} }
for(var k=0;k<d.textFrames.length;k++){ var t=d.textFrames[k]; if(t.parent!=Y) continue; var b=t.geometricBounds; V[0]=Math.min(V[0],b[0]);V[1]=Math.max(V[1],b[1]); }
var m=0.03*Math.max(V[2]-V[0],V[1]-V[3]); V=[V[0]-m,V[1]+m,V[2]+m,V[3]-m];
var o=new ImageCaptureOptions(); o.resolution=Math.max(72,Math.min(300,12000/(V[2]-V[0])*72)); o.antiAliasing=true; o.transparency=false;
d.save(); d.imageCapture(new File(W+"cf_팀부스.png"),V,o); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED"); L.close();
