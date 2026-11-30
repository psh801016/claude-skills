app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 주최·주관 로고 줄 키우기(ASURA님 2026-11-22 "더 키워줘, 홍보부스 1500·포토존 1800 아래로 내려오면 안 됨, 등록 하단은 빽빽하지 않게 적당히"):
// 포토존 +40%(오른쪽·위 고정), 홍보부스 +40%·등록백월 +30%·등록앞판 +20%(위·가운데 고정). 판마다 바닥 제한선 검사 — 넘으면 저장 안 하고 멈춤.
// 저장 후 맵(목_*, 앞판은 판 전체) + 장면 쓰는 이름 복사는 파이썬, 컨펌 그림 12000px.
var MM=72/25.4, D="C:/mvv/tmp/hwh_wood", R="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/원본/", MAP="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File(D+"/logo_grow.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; } function W(b){ return (b[2]-b[0])/MM; } function H(b){ return (b[1]-b[3])/MM; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function panel(d,w,h){ var Y=d.layers[0], r=[]; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped&&clipOf(g)){ var c=gb(clipOf(g)); if(Math.abs(W(c)-w)<0.6&&Math.abs(H(c)-h)<0.6) r.push(g); } } if(r.length!=1) throw "판 "+w+"x"+h+" "+r.length+"개"; return r[0]; }
function row(g){ var r=[]; for(var j=0;j<g.pageItems.length;j++){ var it=g.pageItems[j], b=gb(it); if(!it.clipping&&it.typename=="GroupItem"&&W(b)>100&&W(b)<300&&H(b)<10) r.push(it); } if(r.length!=1) throw "로고 줄 "+r.length+"개"; return r[0]; }
function getDoc(n){ for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name==n+".ai"&&x.fullName.fsName.indexOf("환황해")>=0&&x.fullName.fsName.indexOf("원본")>=0){ if(!x.saved) throw n+" 열린 문서에 저장 안 된 변경 — 손대지 않음"; return [x,false]; } } return [app.open(new File(R+n+".ai")),true]; }
// g판, 배율, 고정점('rt' 오른쪽위 / 'ct' 위가운데), 바닥제한(mm, 0=없음), 판 실제높이(보이는 면), 여유뺌 여부
function grow(name,g,pct,anchor,floorMin,visH,bleed){ var c=gb(clipOf(g)), rw=row(g), b=gb(rw), vt=c[1]-(bleed?10*MM:0), ow=W(b)*10, oh=H(b)*10;
 var ax=(anchor=="rt")?b[2]:(b[0]+b[2])/2, ay=b[1];
 rw.resize(pct,pct,true,true,true,true,pct); var n=gb(rw);
 rw.translate((anchor=="rt")?ax-n[2]:ax-(n[0]+n[2])/2, ay-n[1]); n=gb(rw);
 var bottomFloor=visH-(vt-n[3])/MM*10, inP=n[0]>c[0]&&n[2]<c[2];
 var over=[]; for(var j=0;j<g.pageItems.length;j++){ var it=g.pageItems[j], q=gb(it); if(it===rw||it.clipping||it.name=="여유 표시"||W(q)>300||W(q)<30) continue; if(q[0]<n[2]&&q[2]>n[0]&&q[3]<n[1]&&q[1]>n[3]) over.push(it.typename); }
 L.writeln(name+": "+ow.toFixed(0)+"x"+oh.toFixed(0)+" → "+(W(n)*10).toFixed(0)+"x"+(H(n)*10).toFixed(0)+"mm, 아래끝 바닥에서 "+bottomFloor.toFixed(0)+"mm"+(floorMin?" (제한 "+floorMin+")":"")+" 판안="+inP+" 겹침="+over.length);
 if(floorMin&&bottomFloor<floorMin) throw name+" 제한선 아래로 내려옴"; if(!inP||over.length) throw name+" 판 밖이거나 다른 요소와 겹침"; }
function cap(d,n,list){ var ms=[], Y=d.layers[0]; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped) for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].name=="여유 표시") ms.push(g.pageItems[j]); }
 for(var a=0;a<d.artboards.length;a++){ var nm=d.artboards[a].name, r=d.artboards[a].artboardRect, o=new ImageCaptureOptions(); o.antiAliasing=true; o.transparency=false;
  if(nm=="시트"){ o.resolution=Math.max(72,Math.min(300,12000/(r[2]-r[0])*72)); d.imageCapture(new File(D+"/cf_"+n+".png"),r,o); continue; }
  if(!(nm in list)) continue; var b=list[nm]?10*MM:0; for(var m=0;m<ms.length;m++) ms[m].hidden=true; o.resolution=144; d.imageCapture(new File(MAP+"목_"+nm+".png"),[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); for(var m=0;m<ms.length;m++) ms[m].hidden=false; L.writeln("  맵 목_"+nm+".png"); } }
try{
 var t=getDoc("포토존_홍보부스"), d=t[0];
 grow("포토존",panel(d,820,270),140,"rt",1800,2500,true);
 grow("홍보부스백월",panel(d,420,270),140,"ct",1500,2500,true);
 d.save(); L.writeln("포토존_홍보부스 SAVED"); cap(d,"포토존_홍보부스",{"포토존":true,"홍보부스백월":true}); if(t[1]) d.close(SaveOptions.DONOTSAVECHANGES);
 t=getDoc("등록데스크"); d=t[0];
 grow("등록백월",panel(d,720,270),130,"ct",0,2500,true);
 grow("등록앞판",panel(d,725,75),120,"ct",0,750,false);
 d.save(); L.writeln("등록데스크 SAVED"); cap(d,"등록데스크",{"등록백월":true,"등록앞판":false}); if(t[1]) d.close(SaveOptions.DONOTSAVECHANGES);
}catch(e){ L.writeln("ERR "+e+" "+(e.line||"")); try{ if(t&&t[1]) d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} }
L.close();
