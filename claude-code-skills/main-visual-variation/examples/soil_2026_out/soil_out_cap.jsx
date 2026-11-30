app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 출력 _출.ai 를 열어 시트 대지를 가로 6000px 로 다시 캡처(1/100 축척 문서는 300ppi 상한 때문에 jpg 가 400px 로 작아짐). 저장 안 함.
var O="X:/[07.07. 10시] 2026 세계 토양의 날 기념행사/실행/01 3D/발주/출력/", F=["포토존","등록데스크","무대디자인"], D="C:/mvv/tmp/soil_out/";
var LG=new File(D+"cap_log.txt"); LG.encoding="UTF-8"; LG.open("w"); try{
for(var q=0;q<F.length;q++){ var d=app.open(new File(O+F[q]+"_출.ai")), r=d.artboards[0].artboardRect, o=new ImageCaptureOptions(); o.resolution=Math.min(2400,6000/(r[2]-r[0])*72); o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(D+"O_"+F[q]+".png"),r,o); d.close(SaveOptions.DONOTSAVECHANGES); }
var s=app.open(new File(D+"등록데스크.ai")); s.artboards.add([s.artboards[0].artboardRect[0]-5,s.artboards[0].artboardRect[1]+20,s.artboards[0].artboardRect[2]+5,s.artboards[0].artboardRect[3]-10]); var r=s.artboards[1].artboardRect, o=new ImageCaptureOptions(); o.resolution=Math.min(2400,6000/(r[2]-r[0])*72); o.antiAliasing=true; o.transparency=false; s.imageCapture(new File(D+"C_등록데스크.png"),r,o); s.close(SaveOptions.DONOTSAVECHANGES);
}catch(e){ LG.writeln("ERR "+e+" "+e.line); } LG.writeln("END"); LG.close();
