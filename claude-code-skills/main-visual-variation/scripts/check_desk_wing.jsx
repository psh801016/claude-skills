// 데스크 날개 점검(2026-11-24 사이버전 반려 "안쪽으로 들어가는데는 저렇게 하면 안되잖아"):
// 둥글게 양면 날개(대지 세로 = 가로x11 정도, 1/10 시트)에서 이음매(가운데)부터 잰 글자 위치가
//  - 위쪽 절반(뒤/안쪽면): 이음매에서 500~1480mm 안 (머리판 500·앞판 1000 사이 보이는 창)
//  - 아래 절반: 안쪽면이면 같은 창 안, 바깥면이면 어디든(세로 큰 글)
// 결과 C:/mvv/tmp/check_desk_wing.txt 마지막 줄 DESK_WING_OK / DESK_WING_FAIL
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
function win(x){ for(var i=0;i<x.length;i++) if(x[i][0]<500||x[i][1]>1480) return false; return x.length>0; }
var MM=72/25.4, L=new File("C:/mvv/tmp/check_desk_wing.txt"); L.encoding="UTF-8"; L.open("w"); var bad=0;
for(var f=0;f<FILES.length;f++){ var d=app.open(new File(FILES[f])); d.activate(); app.redraw(); L.writeln("== "+d.name);
  for(var a=0;a<d.artboards.length;a++){ var r=d.artboards[a].artboardRect, w=(r[2]-r[0])/MM*10, h=(r[1]-r[3])/MM*10; if(h<w*8) continue;
    var mid=(r[1]+r[3])/2, tA=[], bA=[];
    for(var k=0;k<d.textFrames.length;k++){ var t=d.textFrames[k], b=t.geometricBounds, cx=(b[0]+b[2])/2, cy=(b[1]+b[3])/2; if(cx<r[0]||cx>r[2]||cy>r[1]||cy<r[3]) continue;
      var near=Math.abs(cy>mid? b[3]-mid : b[1]-mid)/MM*10, far=Math.abs(cy>mid? b[1]-mid : b[3]-mid)/MM*10; (cy>mid?tA:bA).push([near,far]); }
    var okTop=win(tA), botInner=win(bA);
    L.writeln(" 대지 "+d.artboards[a].name+" "+w.toFixed(0)+"x"+h.toFixed(0)+" 위쪽(안쪽면) 글="+tA.length+(okTop?" 창 안 OK":" 창 밖 FAIL")+" / 아래 글="+bA.length+(botInner?" (안쪽면)":" (바깥면)"));
    if(!okTop||bA.length==0) bad++; }
  d.close(SaveOptions.DONOTSAVECHANGES); }
L.writeln(bad?"DESK_WING_FAIL":"DESK_WING_OK"); L.close();
