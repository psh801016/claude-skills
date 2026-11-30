app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 출력 _출.ai 를 열어 시트 대지를 가로 6000px 로 다시 캡처(1/100 축척 문서는 300ppi 상한 때문에 jpg 가 400px 로 작아짐). 저장 안 함.
var O="X:/[11.25.~27.] 동아시아 기후대화 2026 & 한·중·일 저탄소 청년 포럼/07 3D/발주/출력/", F=["등록데스크","기업간판"], D="C:/mvv/tmp/eacd_out/";
var LG=new File(D+"cap_log.txt"); LG.encoding="UTF-8"; LG.open("w"); try{
for(var q=0;q<F.length;q++){ var d=app.open(new File(O+F[q]+"_출.ai")), r=d.artboards[0].artboardRect, o=new ImageCaptureOptions(); o.resolution=Math.min(2400,6000/(r[2]-r[0])*72); o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(D+"O_"+F[q]+".png"),r,o); d.close(SaveOptions.DONOTSAVECHANGES); }
}catch(e){ LG.writeln("ERR "+e+" "+e.line); } LG.writeln("END"); LG.close();
