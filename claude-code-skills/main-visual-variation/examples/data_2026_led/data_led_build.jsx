app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 데이터 진흥주간 메인무대 LED 맵(2026-11-23 ASURA님 요청서 [3D] 디자인요청서(긴급)): 기둥 2.44 + 중앙 12 + 기둥 2.44 = 16.88 x 4m, 1/10 시트.
// 대지1 메인(연결 디자인), 대지2 인사말씀(중앙 3분할: 연사|타이틀|연사, 기둥: 타이틀). 키비주얼 사본(kv.ai)에서 요소 복제.
var MM=72/25.4, D="C:/mvv/tmp/data_led", L=new File(D+"/build.txt"); L.encoding="UTF-8"; L.open("w");
var W=1688, H=400, PL=244, C0=244, C1=1444;
try{
var d=app.open(new File(D+"/kv.ai"));
function gb(it){ return it.geometricBounds; } function w(b){ return (b[2]-b[0])/MM; } function h(b){ return (b[1]-b[3])/MM; }
function find(wd,ht){ var r=[]; for(var l=0;l<d.layers.length;l++){ var Y=d.layers[l]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k], b=gb(it); if(Math.abs(w(b)-wd)<0.6&&Math.abs(h(b)-ht)<0.6) r.push(it); } } if(r.length!=1) throw "항목 "+wd+"x"+ht+" "+r.length+"개"; return r[0]; }
var E={mesh:find(420,297),ras:find(381.1,285.8),glow:find(284.8,291.1),curve:find(293.9,109.2),tag:find(203,5),y26:find(53.3,18.8),title:find(194.1,60.8),sub:find(160.5,10.2),logo:find(347.9,12.8)};
var rr=E.ras; L.writeln("그림 픽셀폭≈"+Math.round(w(gb(rr))*MM/Math.sqrt(rr.matrix.mValueA*rr.matrix.mValueA+rr.matrix.mValueB*rr.matrix.mValueB)));
var KL=-1134*MM, KT=1651.1*MM; // 키비주얼 대지 왼쪽 위
var LY=d.layers.add(); LY.name="LED";
// 변환: 원래 점(x,y pt) → 새 점. sx,sy 배율(1=100%)
function put(G,it,sx,sy,fx,fy){ var c=it.duplicate(G,ElementPlacement.PLACEATEND); var b=gb(it); c.resize(sx*100,sy*100,true,true,true,true,Math.sqrt(sx*sy)*100,Transformation.TOPLEFT); var nb=gb(c); c.translate(fx(b[0])-nb[0], fy(b[1])-nb[1]); return c; }
function rect(G,x,y,ww,hh,cmyk,op){ var r=G.pathItems.rectangle(-y*MM+OT, x*MM, ww*MM, hh*MM); var c=new CMYKColor(); c.cyan=cmyk[0]; c.magenta=cmyk[1]; c.yellow=cmyk[2]; c.black=cmyk[3]; r.fillColor=c; r.stroked=false; if(op!=null) r.opacity=op; r.move(G,ElementPlacement.PLACEATEND); return r; }
// 블록(여러 항목 상대 위치 유지) 배율 k, 블록 왼쪽 위 → (x,y) 시트mm(대지 기준, y 아래로 +)
function block(G,items,k,x,y){ var bl=1e9,bt=-1e9; for(var i=0;i<items.length;i++){ var b=gb(items[i]); bl=Math.min(bl,b[0]); bt=Math.max(bt,b[1]); }
  var out=[]; for(var i=0;i<items.length;i++) out.push(put(G,items[i],k,k,function(px){return x*MM+(px-bl)*k;},function(py){return OT-y*MM+(py-bt)*k;})); return out; }
function stretchBg(G){ var sx=W/420, sy=H/297; put(G,E.curve,sx,sy,function(px){return (px-KL)*sx;},function(py){return OT+(py-KT)*sy;}); put(G,E.mesh,sx,sy,function(px){return (px-KL)*sx;},function(py){return OT+(py-KT)*sy;}); }
function clipAB(G,name){ var cp=G.pathItems.rectangle(OT,0,W*MM,H*MM); cp.move(G,ElementPlacement.PLACEATBEGINNING); cp.filled=false; cp.stroked=false; cp.clipping=true; G.clipped=true; G.name=name; d.artboards.add([0,OT,W*MM,OT-H*MM]); d.artboards[d.artboards.length-1].name=name; }
// ===== 대지1 메인 =====
var OT=-1000*MM, G=LY.groupItems.add();
block(G,[E.tag,E.y26,E.title,E.sub],1.8,C0+100,37);
var lg=block(G,[E.logo],1.3,C0+100,347);
// 장면(구름) 그림: 배율 2.16, 오른쪽 끝 = 대지 오른쪽, 구름 가운데 높이 ≈ 위에서 190
var s=2.16, rb=gb(E.ras), rx=W*MM-(rb[2]-rb[0])*s, ry=OT+77*MM;
put(G,E.glow,s,s,function(px){return rx+(px-rb[0])*s;},function(py){return ry+(py-rb[1])*s;});
put(G,E.ras,s,s,function(px){return rx+(px-rb[0])*s;},function(py){return ry+(py-rb[1])*s;});
stretchBg(G); clipAB(G,"무대LED_메인");
// ===== 대지2 인사말씀 =====
OT=-1500*MM; G=LY.groupItems.add();
// 가운데 타이틀 칸(644~1044)
var mid=(C0+400+C0+800)/2, k2=1.5; block(G,[E.y26,E.title,E.sub],k2,mid-194.1*k2/2,62);
block(G,[E.logo],0.95,mid-347.9*0.95/2,335);
// 기둥 좌우
var kp=1.05; block(G,[E.y26,E.title,E.sub],kp,(PL-194.1*kp)/2,95); block(G,[E.y26,E.title,E.sub],kp,C1+(PL-194.1*kp)/2,95);
block(G,[E.logo],0.6,(PL-347.9*0.6)/2,355); block(G,[E.logo],0.6,C1+(PL-347.9*0.6)/2,355);
// 연사 칸 2개(244~644, 1044~1444): 사진 300 + 아래 띠 100
var SP=[C0, C0+800];
for(var q=0;q<2;q++){ var x0=SP[q];
  block(G,[E.logo],0.45,x0+(400-347.9*0.45)/2,376);
  block(G,[E.title],0.95,x0+(400-194.1*0.95)/2,309);
  rect(G,x0,300,400,100,[100,88,30,25],100);
  var pi=G.placedItems.add(); pi.file=new File(D+"/speaker_tmp.png"); pi.embed(); var ph=null; for(var j=0;j<G.rasterItems.length;j++) if(G.rasterItems[j].name==""||1){} 
  ph=G.pageItems[0]; // 방금 넣은 그림은 맨 앞 → 띠·글자보다 뒤로 보내기
  var sc=Math.max(400*MM/ph.width,300*MM/ph.height); ph.width*=sc; ph.height*=sc; ph.left=x0*MM+(400*MM-ph.width)/2; ph.top=OT; ph.name="임시_연사사진";
  // 사진 칸 클립
  var pg=G.groupItems.add(); ph.move(pg,ElementPlacement.PLACEATEND); var pc=pg.pathItems.rectangle(OT,x0*MM,400*MM,300*MM); pc.move(pg,ElementPlacement.PLACEATBEGINNING); pc.filled=false; pc.stroked=false; pc.clipping=true; pg.clipped=true;
  pg.move(G,ElementPlacement.PLACEATEND);
  rect(G,x0,0,400,300,[80,45,0,0],100);
}
stretchBg(G); clipAB(G,"무대LED_인사말씀");
// 원래 키비주얼 항목·대지 정리
for(var l=d.layers.length-1;l>=0;l--){ var Y=d.layers[l]; if(Y===LY) continue; Y.locked=false; Y.visible=true; while(Y.pageItems.length) Y.pageItems[0].remove(); Y.remove(); }
d.artboards.remove(0);
L.writeln("대지="+d.artboards.length+" 그림="+d.rasterItems.length+" 링크="+d.placedItems.length);
// 내보내기
var MAP="X:/[07.31. 11시] 2026년 데이터 진흥주간 행사 대행/04 3D/map/";
function cap(r,f,res){ var o=new ImageCaptureOptions(); o.resolution=res; o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(f),r,o); }
var res=8440/(W/25.4);
for(var a=0;a<d.artboards.length;a++){ var nm=d.artboards[a].name, r=d.artboards[a].artboardRect;
  cap(r,D+"/"+nm+".png",res);
  cap([r[0],r[1],r[0]+PL*MM,r[3]],D+"/"+nm+"_기둥좌.png",res); cap([r[0]+C0*MM,r[1],r[0]+C1*MM,r[3]],D+"/"+nm+"_중앙.png",res); cap([r[0]+C1*MM,r[1],r[2],r[3]],D+"/"+nm+"_기둥우.png",res); L.writeln("그림 "+nm); }
var so=new IllustratorSaveOptions(); so.pdfCompatible=true; d.saveAs(new File(D+"/무대LED.ai"),so); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED");
}catch(e){ L.writeln("ERR "+e+" "+e.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} }
L.close();
