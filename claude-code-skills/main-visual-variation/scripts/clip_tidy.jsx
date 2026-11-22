app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 클리핑 정리(2026-11-22 ASURA님 "클리핑마스크 정리 잘 해라, 홍보부스 물결이 밑으로 빠졌다"):
// 판(클립 묶음) 밖 최상위에 떠 있는 항목을 겹치는 면적이 가장 큰 판의 클립 묶음 안으로. 위아래 순서 유지(묶음보다 위 → 클립패스 바로 아래, 아래 → 묶음 맨 끝).
// 시트 바탕(모든 판을 감싸는 것)·판 밖 라벨은 제외. 저장 안 된 문서는 건드리지 않음.
var MM=72/25.4, L=new File("C:/mvv/tmp/hwh_wood/clip_tidy.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function ov(b,r){ var w=Math.min(b[2],r[2])-Math.max(b[0],r[0]), h=Math.min(b[1],r[1])-Math.max(b[3],r[3]); return (w>0&&h>0)?w*h:0; }
for(var i=0;i<app.documents.length;i++){ var d=app.documents[i], Y=d.layers[0];
 if(!(d.fullName.fsName.indexOf("환황해")>=0&&d.fullName.fsName.indexOf("원본")>=0)) continue;
 if(!d.saved){ L.writeln("SKIP 저장 안 된 변경 "+d.name); continue; }
 var items=[], P=[]; for(var k=0;k<Y.pageItems.length;k++) items.push(Y.pageItems[k]);
 for(var k=0;k<items.length;k++){ var it=items[k]; if(it.typename=="GroupItem"&&it.clipped&&clipOf(it)) P.push({g:it,k:k,r:gb(clipOf(it)),up:[],dn:[]}); }
 var all=[P[0].r[0],P[0].r[1],P[0].r[2],P[0].r[3]]; for(var p=1;p<P.length;p++){ var r=P[p].r; all=[Math.min(all[0],r[0]),Math.max(all[1],r[1]),Math.max(all[2],r[2]),Math.min(all[3],r[3])]; }
 for(var k=0;k<items.length;k++){ var it=items[k], isP=false; for(var p=0;p<P.length;p++) if(P[p].k==k) isP=true; if(isP) continue;
  var b=gb(it); if(b[0]<=all[0]&&b[1]>=all[1]&&b[2]>=all[2]&&b[3]<=all[3]) continue; // 시트 바탕
  var best=-1, bo=0; for(var p=0;p<P.length;p++){ var o=ov(b,P[p].r); if(o>bo){ bo=o; best=p; } }
  if(best<0) continue; var area=(b[2]-b[0])*(b[1]-b[3]); if(area>0&&bo/area<0.3) continue;
  if(k<P[best].k) P[best].up.push(it); else P[best].dn.push(it); }
 for(var p=0;p<P.length;p++){ var cp=clipOf(P[p].g), prev=cp, n=0;
  for(var j=0;j<P[p].up.length;j++){ P[p].up[j].move(prev,ElementPlacement.PLACEAFTER); prev=P[p].up[j]; n++; }
  for(var j=0;j<P[p].dn.length;j++){ P[p].dn[j].move(P[p].g,ElementPlacement.PLACEATEND); n++; }
  var r=P[p].r, gbb=gb(clipOf(P[p].g)); L.writeln(d.name+" 판 L"+(r[0]/MM).toFixed(1)+" "+((r[2]-r[0])/MM).toFixed(0)+"x"+((r[1]-r[3])/MM).toFixed(0)+" 넣음="+n+" (위 "+P[p].up.length+" 아래 "+P[p].dn.length+") 클립 그대로="+(Math.abs(gbb[0]-r[0])<0.1&&Math.abs(gbb[3]-r[3])<0.1)); }
 var left=0; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename=="GroupItem"&&it.clipped) continue; var b=gb(it); for(var p=0;p<P.length;p++) if(ov(b,P[p].r)>0&&!(b[0]<=all[0]&&b[2]>=all[2])) left++; }
 L.writeln(d.name+" 판과 겹친 채 클립 밖에 남은 것="+left); d.save(); L.writeln(d.name+" SAVED"); }
L.close();
