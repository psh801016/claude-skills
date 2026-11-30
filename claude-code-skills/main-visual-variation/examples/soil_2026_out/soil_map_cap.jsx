app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 토양 3D 맵 갱신용: 고친 원본 사본(soil_fix/new_*.ai)에서 대지 영역을 크게 캡처(저장 안 함). 목공·슬로프는 불칼질 여유 100mm(1/10 시트 10mm) 뺀 면.
var MM=72/25.4, D="C:/mvv/tmp/soil_fix/", J=[["new_포토존","포토존",0,"m_포토존"],["new_포토존","포토존 날개",0,"m_포토존날개"],["new_등록데스크","등록데스크",0,"m_등록데스크"],["new_무대디자인","01",10,"m_목공"],["new_무대디자인","02",0,"m_하단백월"],["new_무대디자인","03",10,"m_슬로프"],["new_무대디자인","04",0,"m_백월날개"]];
var L=new File(D+"map_cap.txt"); L.encoding="UTF-8"; L.open("w");
for(var i=0;i<J.length;i++){ var d=app.open(new File(D+J[i][0]+".ai")), r=null; for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name==J[i][1]) r=d.artboards[a].artboardRect;
 var b=J[i][2]*MM; r=[r[0]+b,r[1]-b,r[2]-b,r[3]+b]; var o=new ImageCaptureOptions(); o.resolution=Math.min(2400,4000/(r[2]-r[0])*72); o.antiAliasing=true; o.transparency=false;
 d.imageCapture(new File(D+J[i][3]+".png"),r,o); L.writeln(J[i][3]+" OK"); d.close(SaveOptions.DONOTSAVECHANGES); }
L.close();
