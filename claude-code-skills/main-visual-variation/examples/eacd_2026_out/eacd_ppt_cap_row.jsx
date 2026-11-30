app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 기업간판 출력본 사본에서 10장 붙은 한 줄(재단선 포함) 그대로 캡처 — "따로 떼지 말고 연결된 거 넣어"(2026-11-23). 저장 안 함.
var MM=72/25.4, D="C:/mvv/tmp/eacd_out/ppt/", s=app.open(new File(D+"s.ai")), o=new ImageCaptureOptions(); o.resolution=100; o.antiAliasing=true; o.transparency=false;
s.imageCapture(new File(D+"p_간판줄.png"),[5.1*MM,-195.1*MM,(5.1+1940)*MM,-235.1*MM],o); s.close(SaveOptions.DONOTSAVECHANGES);
