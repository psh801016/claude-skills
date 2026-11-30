app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 출력본 사본에서 판마다 캡처(발주 PPT 그림용). 저장 안 함.
var MM=72/25.4, D="C:/mvv/tmp/eacd_out/ppt/";
function cap(d,L,T,W,H,res,f){ var o=new ImageCaptureOptions(); o.resolution=res; o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(D+f),[L*MM,T*MM,(L+W)*MM,(T-H)*MM],o); }
var d=app.open(new File(D+"d.ai")); cap(d,54.0,-329.1,392,40,200,"p_상단.png"); cap(d,54.0,-472.4,392,100,200,"p_하단.png"); cap(d,608.3,-92.3,45.5,494,200,"p_날개.png"); d.close(SaveOptions.DONOTSAVECHANGES);
var s=app.open(new File(D+"s.ai")); for(var i=0;i<10;i++) cap(s,5.1+194*i,-195.1,194,40,250,"p_간판"+(i<9?"0":"")+(i+1)+".png"); s.close(SaveOptions.DONOTSAVECHANGES);
