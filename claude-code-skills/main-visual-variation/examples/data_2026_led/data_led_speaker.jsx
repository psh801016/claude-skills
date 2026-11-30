app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 인사말씀 LED 연사 사진 교체: 임시 아바타 → 생성한 장관 발표 상반신(speaker.png, 4:3). 사진 칸 클립 안에서 꽉 채움. 그다음 인사말씀 맵 다시 내보내기.
var MM=72/25.4, D="C:/mvv/tmp/data_led", L=new File(D+"/speaker.txt"); L.encoding="UTF-8"; L.open("w");
try{
var d=app.open(new File(D+"/무대LED.ai")), n=0, olds=[];
for(var r=0;r<d.rasterItems.length;r++) if(d.rasterItems[r].name=="임시_연사사진"||d.rasterItems[r].name=="연사사진") olds.push(d.rasterItems[r]);
for(var i=0;i<olds.length;i++){ var o=olds[i], pg=o.parent, cp=null; for(var j=0;j<pg.pageItems.length;j++) if(pg.pageItems[j].clipping) cp=pg.pageItems[j];
  var b=cp.geometricBounds, w=b[2]-b[0], h=b[1]-b[3]; o.remove();
  var pi=pg.placedItems.add(); pi.file=new File(D+"/speaker.png"); var sc=Math.max(w/pi.width,h/pi.height); pi.width*=sc; pi.height*=sc; pi.left=b[0]+(w-pi.width)/2; pi.top=b[1];
  pi.embed(); var nr=null; for(var r=0;r<pg.rasterItems.length;r++) nr=pg.rasterItems[r]; nr.name="연사사진"; n++; }
L.writeln("교체 "+n);
var ab=null; for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name=="무대LED_인사말씀") ab=d.artboards[a].artboardRect;
var W=1688, PL=244, C0=244, C1=1444, res=8440/(W/25.4), nm="무대LED_인사말씀", r=ab;
function cap(rr,f){ var o=new ImageCaptureOptions(); o.resolution=res; o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(f),rr,o); }
cap(r,D+"/"+nm+".png"); cap([r[0],r[1],r[0]+PL*MM,r[3]],D+"/"+nm+"_기둥좌.png"); cap([r[0]+C0*MM,r[1],r[0]+C1*MM,r[3]],D+"/"+nm+"_중앙.png"); cap([r[0]+C1*MM,r[1],r[2],r[3]],D+"/"+nm+"_기둥우.png");
d.save(); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED");
}catch(e){ L.writeln("ERR "+e+" "+e.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} }
L.close();
