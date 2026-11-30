app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 좌우 작은 LED(1x4, 1x3) 맵(ASURA님 2026-11-23 "좌우에 작은 led 는?"): 2D팀 현장설치물 LED 디자인(4m 슬로건 / 3m 타이틀 좌·우)을 그대로 쓰고 망점 덮개만 같은 방식으로.
var MM=72/25.4, D="C:/mvv/tmp/data_led", L=new File(D+"/side.txt"); L.encoding="UTF-8"; L.open("w");
try{
var d=app.open(new File(D+"/무대LED.ai")), Y=d.layers[0], tile=null;
for(var k=0;k<Y.groupItems.length;k++){ var G=Y.groupItems[k]; for(var j=0;j<G.groupItems.length;j++) if(G.groupItems[j].name=="LED 망점"&&!tile) tile=G.groupItems[j].pageItems[0]; }
if(!tile) throw "망점 없음";
var tw=tile.width, th=tile.height;
var S=[["무대LED_사이드4m_좌","side4_L.jpg",100,400],["무대LED_사이드4m_우","side4_R.jpg",100,400],["무대LED_사이드3m_좌","side3_L.jpg",100,300],["무대LED_사이드3m_우","side3_R.jpg",100,300]];
// 기존 같은 이름 대지·묶음 있으면 지움(다시 돌릴 때)
for(var a=d.artboards.length-1;a>=0;a--) for(var q=0;q<S.length;q++) if(d.artboards[a].name==S[q][0]) d.artboards.remove(a);
for(var k=Y.groupItems.length-1;k>=0;k--) for(var q=0;q<S.length;q++) if(Y.groupItems[k].name==S[q][0]) Y.groupItems[k].remove();
var x0=0, top=-2000*MM;
for(var q=0;q<S.length;q++){ var nm=S[q][0], w=S[q][2]*MM, h=S[q][3]*MM, G=Y.groupItems.add(); G.name=nm;
  var og=G.groupItems.add(); var ny=Math.ceil(h/th), nx=Math.ceil(w/tw); for(var yy=0;yy<ny;yy++) for(var xx=0;xx<nx;xx++){ var t=tile.duplicate(og,ElementPlacement.PLACEATEND); t.left=x0+xx*tw; t.top=top-yy*th; }
  og.blendingMode=BlendModes.OVERLAY; og.opacity=60; og.name="LED 망점";
  var pi=G.placedItems.add(); pi.file=new File(D+"/"+S[q][1]); pi.move(G,ElementPlacement.PLACEATEND); pi.width=w; pi.height=h; pi.left=x0; pi.top=top; pi.embed();
  var cp=G.pathItems.rectangle(top,x0,w,h); cp.move(G,ElementPlacement.PLACEATBEGINNING); cp.filled=false; cp.stroked=false; cp.clipping=true; G.clipped=true;
  d.artboards.add([x0,top,x0+w,top-h]); d.artboards[d.artboards.length-1].name=nm;
  var o=new ImageCaptureOptions(); o.resolution=5*25.4; o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(D+"/"+nm+".png"),[x0,top,x0+w,top-h],o);
  L.writeln(nm+" OK"); x0+=w+40*MM; }
d.save(); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED");
}catch(e){ L.writeln("ERR "+e+" "+e.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} }
L.close();
