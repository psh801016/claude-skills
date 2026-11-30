app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 환황해 주최·주관/후원 로고 줄 정리(ASURA님 2026-11-22 "메인비주얼로 맞춰, 홍보부스 백월도 포토존처럼 주최주관 오른쪽 상단"):
// ① 등록앞판: 순서 틀리고 과기정통부 빠진 로고 줄(자식 8) → 등록백월의 메인비주얼 순서 로고 줄 복제, 옛 줄 높이에 맞춰 같은 가운데에 둠
// ② 홍보부스백월: 하단 로고 줄 → 포토존과 같은 오른쪽·위 여백으로 이동, 겹치는 가운데 제목 묶음은 그만큼 아래로
// 대상은 클립 크기·자식 크기로만 특정(묶음 가운데 판정 금지). 열린 문서에 저장 안 된 변경 있으면 손대지 않음.
var MM=72/25.4, D="C:/mvv/tmp/hwh_wood", R="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/원본/", MAP="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File(D+"/logo_fix.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function W(b){ return (b[2]-b[0])/MM; } function H(b){ return (b[1]-b[3])/MM; }
function near(v,x){ return Math.abs(v-x)<0.6; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function panel(d,w,h){ var Y=d.layers[0], r=null; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped&&clipOf(g)){ var c=gb(clipOf(g)); if(near(W(c),w)&&near(H(c),h)){ if(r) throw "판 "+w+"x"+h+" 둘 이상"; r=g; } } } if(!r) throw "판 "+w+"x"+h+" 없음"; return r; }
function kid(g,test,what){ var r=[]; for(var j=0;j<g.pageItems.length;j++){ var it=g.pageItems[j]; if(!it.clipping&&test(it,gb(it))) r.push(it); } if(r.length!=1) throw what+" "+r.length+"개"; return r[0]; }
function isRow(it,b){ return it.typename=="GroupItem"&&W(b)>150&&W(b)<260&&H(b)<8; }
function getDoc(n){ for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name==n+".ai"&&x.fullName.fsName.indexOf("환황해")>=0&&x.fullName.fsName.indexOf("원본")>=0){ if(!x.saved) throw n+" 열린 문서에 저장 안 된 변경 — 손대지 않음"; return [x,false]; } } return [app.open(new File(R+n+".ai")),true]; }
function marksOf(d){ var m=[], Y=d.layers[0]; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped) for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].name=="여유 표시") m.push(g.pageItems[j]); } return m; }
function cap(d,n,mapAb,bleed){ var ms=marksOf(d);
 for(var a=0;a<d.artboards.length;a++){ var nm=d.artboards[a].name, r=d.artboards[a].artboardRect, o=new ImageCaptureOptions(); o.antiAliasing=true; o.transparency=false;
  if(nm=="시트"){ o.resolution=Math.max(72,Math.min(300,12000/(r[2]-r[0])*72)); d.imageCapture(new File(D+"/cf_"+n+".png"),r,o); L.writeln("  컨펌 cf_"+n+".png"); }
  else if(nm==mapAb){ var b=bleed?10*MM:0; for(var m=0;m<ms.length;m++) ms[m].hidden=true; o.resolution=144; d.imageCapture(new File(MAP+"목_"+nm+".png"),[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); for(var m=0;m<ms.length;m++) ms[m].hidden=false; L.writeln("  맵 목_"+nm+".png"); } } }
try{
 // ① 등록데스크
 var t=getDoc("등록데스크"), d=t[0];
 var bw=panel(d,720,270), fr=panel(d,725,75);
 var src=kid(bw,isRow,"등록백월 로고 줄"), old=kid(fr,isRow,"앞판 로고 줄");
 var ob=gb(old), cx=(ob[0]+ob[2])/2, cy=(ob[1]+ob[3])/2, oh=ob[1]-ob[3];
 L.writeln("앞판 옛 줄 W"+W(ob).toFixed(1)+" H"+H(ob).toFixed(1)+" 자식"+old.pageItems.length+" / 백월 줄 자식"+src.pageItems.length);
 var nw=src.duplicate(old,ElementPlacement.PLACEBEFORE), sb=gb(nw), p=oh/(sb[1]-sb[3])*100;
 nw.resize(p,p,true,true,true,true,p);
 sb=gb(nw); nw.translate(cx-(sb[0]+sb[2])/2, cy-(sb[1]+sb[3])/2); old.remove();
 sb=gb(nw); var fc=gb(clipOf(fr));
 L.writeln("앞판 새 줄 L"+(sb[0]/MM).toFixed(1)+" W"+W(sb).toFixed(1)+" H"+H(sb).toFixed(1)+" 판안="+(sb[0]>fc[0]&&sb[2]<fc[2]&&sb[3]>fc[3]));
 d.save(); L.writeln("등록데스크 SAVED"); cap(d,"등록데스크","등록앞판",false); if(t[1]) d.close(SaveOptions.DONOTSAVECHANGES);
 // ② 포토존_홍보부스
 t=getDoc("포토존_홍보부스"); d=t[0];
 var pz=panel(d,820,270), hb=panel(d,420,270), pc=gb(clipOf(pz)), hc=gb(clipOf(hb)), B=10*MM;
 var pr=gb(kid(pz,isRow,"포토존 로고 줄")), offR=(pc[2]-B)-pr[2], offT=(pc[1]-B)-pr[1];
 L.writeln("포토존 로고 줄 오른쪽여백 "+(offR/MM).toFixed(1)+" 위여백 "+(offT/MM).toFixed(1));
 var hr=kid(hb,isRow,"홍보 로고 줄"), rb=gb(hr);
 hr.translate(((hc[2]-B)-offR)-rb[2], ((hc[1]-B)-offT)-rb[1]); rb=gb(hr);
 // 겹치는 가운데 제목 묶음(제목·슬로건·줄·날짜): 판 안, 로고 줄·엠블럼·배경 아닌 것 중 x가 가운데 영역에 드는 것
 var GAP=8*MM, mv=[], top=-1e9;
 for(var j=0;j<hb.pageItems.length;j++){ var it=hb.pageItems[j], b=gb(it); if(it.clipping||it===hr||it.name=="여유 표시") continue;
  if(W(b)>200||W(b)<30) continue; if(b[0]<hc[0]||b[2]>hc[2]) continue; mv.push(it); if(b[1]>top) top=b[1]; }
 var dy=(rb[3]-GAP)-top; if(dy>0) dy=0;
 for(var m=0;m<mv.length;m++) mv[m].translate(0,dy);
 L.writeln("홍보 로고 줄 → L"+(rb[0]/MM).toFixed(1)+" T"+(rb[1]/MM).toFixed(1)+" / 제목 묶음 "+mv.length+"개 "+(dy/MM).toFixed(1)+"mm");
 d.save(); L.writeln("포토존_홍보부스 SAVED"); cap(d,"포토존_홍보부스","홍보부스백월",true); if(t[1]) d.close(SaveOptions.DONOTSAVECHANGES);
}catch(e){ L.writeln("ERR "+e+" "+(e.line||"")); }
L.close();
