app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// LED 망점 덮개(ASURA님 2026-11-23 "led 앞에 일러스트 보면 망점 덮은거 그것도 넣으라고"): 토양의 날 무대디자인 LED 덮개 그림(1597px, 703x436)을 가져와
// 무대LED 대지마다 가로로 이어 붙이고 묶음 = 오버레이·불투명 OP. 대지 클립 안 맨 위. 그다음 맵 다시 내보내기.
var MM=72/25.4, D="C:/mvv/tmp/data_led", OP=60, L=new File(D+"/dots.txt"); L.encoding="UTF-8"; L.open("w");
try{
var s=app.open(new File(D+"/soil_stage.ai")), src=s.layers[0].pageItems[0].pageItems[0]; // 덮개 그림 한 장
var d=app.open(new File(D+"/무대LED.ai")), Y=d.layers[0];
var tile=src.duplicate(Y,ElementPlacement.PLACEATBEGINNING); s.close(SaveOptions.DONOTSAVECHANGES);
var tw=tile.width, th=tile.height; L.writeln("덮개 "+(tw/MM).toFixed(1)+"x"+(th/MM).toFixed(1));
var names=["무대LED_메인","무대LED_인사말씀"];
for(var n=0;n<names.length;n++){ var G=null; for(var k=0;k<Y.groupItems.length;k++) if(Y.groupItems[k].name==names[n]) G=Y.groupItems[k]; if(!G) throw "묶음 없음 "+names[n];
  var ab=null; for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name==names[n]) ab=d.artboards[a].artboardRect;
  var og=G.groupItems.add(); og.move(G.pageItems[1],ElementPlacement.PLACEBEFORE); // 클립 바로 뒤 = 맨 위
  var ny=Math.ceil((ab[1]-ab[3])/th), nx=Math.ceil((ab[2]-ab[0])/tw);
  for(var y=0;y<ny;y++) for(var x=0;x<nx;x++){ var t=tile.duplicate(og,ElementPlacement.PLACEATEND); t.left=ab[0]+x*tw; t.top=ab[1]-y*th; }
  og.blendingMode=BlendModes.OVERLAY; og.opacity=OP; og.name="LED 망점";
  L.writeln(names[n]+" 덮개 "+nx+"x"+ny+"장, 맨위="+(G.pageItems[0].clipping?"클립 다음":"?")); }
tile.remove();
var MAP="X:/[07.31. 11시] 2026년 데이터 진흥주간 행사 대행/04 3D/map/", W=1688, PL=244, C0=244, C1=1444, res=8440/(W/25.4);
function cap(r,f){ var o=new ImageCaptureOptions(); o.resolution=res; o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(f),r,o); }
for(var a=0;a<d.artboards.length;a++){ var nm=d.artboards[a].name, r=d.artboards[a].artboardRect;
  cap(r,D+"/"+nm+".png"); cap([r[0],r[1],r[0]+PL*MM,r[3]],D+"/"+nm+"_기둥좌.png"); cap([r[0]+C0*MM,r[1],r[0]+C1*MM,r[3]],D+"/"+nm+"_중앙.png"); cap([r[0]+C1*MM,r[1],r[2],r[3]],D+"/"+nm+"_기둥우.png"); }
d.save(); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED");
}catch(e){ L.writeln("ERR "+e+" "+e.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} }
L.close();
