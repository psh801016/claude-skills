app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 환황해 옥타→목공(2026-11-22 박다희, ASURA님 "디자인은 원래 했던 걸로 유지"):
// 기존 판 요소를 판 끝 거리 유지(왼쪽·가운데·오른쪽 기준)로 넓어진 판에 다시 놓기. 크기는 그대로, 바탕·클립만 새 크기.
// 포토존 8200x2700·홍보부스 4200x2700·등록백월 7200x2700(기존 2940 판 디자인)·날개 800x2700(기존 등록 날개 디자인)·콘솔 7400x1200+옆 1200x1200(회사 방식: 바탕+물결+작은 행사명)
var D="C:/mvv/tmp/hwh_wood", MM=72/25.4, LOG=new File(D+"/keep.txt"); LOG.encoding="UTF-8"; LOG.open("w"); var BL=10*MM;
function gb(it){ return it.geometricBounds; }
function w(it){ var b=gb(it); return b[2]-b[0]; } function h(it){ var b=gb(it); return b[1]-b[3]; }
function near(v,x,t){ return Math.abs(v/MM-x)<(t||0.6); }
function rect(p,L,T,W,H){ p.setEntirePath([[L,T],[L+W,T],[L+W,T-H],[L,T-H]]); }
function moveLT(it,x,y){ var b=gb(it); it.translate(x-b[0], y-b[1]); }
function findTop(L,f){ for(var k=0;k<L.pageItems.length;k++) if(f(L.pageItems[k])) return L.pageItems[k]; return null; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function inR(b,R){ var cx=(b[0]+b[2])/2, cy=(b[1]+b[3])/2; return cx>R.L-0.5*MM&&cx<R.L+R.W+0.5*MM&&cy<R.T+0.5*MM&&cy>R.T-R.H-0.5*MM; }
function Rm(L,T,W,H){ return {L:L*MM,T:T*MM,W:W*MM,H:H*MM}; }
function collect(doc,R){ var out=[], Y=doc.layers[0]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename=="TextFrame"&&(isLbl(it)||h(it)>25*MM)) continue;
  if(it.typename=="GroupItem"&&it.clipped){ var cp=clipOf(it); if(cp&&inR(gb(cp),R)&&w(cp)<R.W*1.05){ out.push(it); continue; } }
  if(inR(gb(it),R)&&w(it)<R.W*3) out.push(it); } return out; }
function hasText(it){ if(it.typename=="TextFrame") return true; if(it.typename!="GroupItem") return false; for(var j=0;j<it.pageItems.length;j++) if(hasText(it.pageItems[j])) return true; return false; }
function isArt(e,Ro){ if(hasText(e)) return false; return Math.round(e.opacity)<100||w(e)>0.35*Ro.W||h(e)>0.6*Ro.H; }
function place(e,Ro,Rn,b){ var B=gb(e), ex=Rn.W-2*b-Ro.W, ey=Rn.H-2*b-Ro.H;
 if(e.typename=="PathItem"&&Math.abs(w(e)-Ro.W)<0.6*MM&&Math.abs(h(e)-Ro.H)<0.6*MM){ rect(e,Rn.L,Rn.T,Rn.W,Rn.H); return; }
 var cx=(B[0]+B[2])/2, cy=(B[1]+B[3])/2, fx=(cx-Ro.L)/Ro.W, fy=(Ro.T-cy)/Ro.H;
 if(isArt(e,Ro)){ var ncx=Rn.L+b+fx*(Rn.W-2*b), ncy=Rn.T-b-fy*(Rn.H-2*b); e.translate(ncx-cx,ncy-cy); return; } // 지도·원·물결: 원래 위치 비율
 var ax=(w(e)>0.6*Ro.W)?0.5:(fx<0.33?0:(fx>0.67?1:0.5)), ay=(h(e)>0.6*Ro.H)?0.5:(fy<0.4?0:(fy>0.7?1:0.5));
 e.translate((Rn.L-Ro.L)+b+ex*ax, (Rn.T-Ro.T)-b-ey*ay); }
function reflow(items,Ro,Rn,b){ for(var i=0;i<items.length;i++){ var it=items[i], cp=(it.typename=="GroupItem"&&it.clipped)?clipOf(it):null;
  if(cp&&Math.abs(w(cp)-Ro.W)<0.6*MM){ for(var j=0;j<it.pageItems.length;j++){ var c=it.pageItems[j]; if(c===cp) continue; place(c,Ro,Rn,b); } rect(cp,Rn.L,Rn.T,Rn.W,Rn.H); }
  else place(it,Ro,Rn,b); } }
function xcopy(items,doc){ var out=[]; for(var i=items.length-1;i>=0;i--) out.unshift(items[i].duplicate(doc.layers[0],ElementPlacement.PLACEATBEGINNING)); return out; }
function isLbl(it){ return it.typename=="TextFrame"&&(/mm$/.test(it.contents)||/^\d*ea$/.test(it.contents)||/바미싱|불칼질/.test(it.contents)||/^0\d$/.test(it.contents)); }
// 라벨 틀 3개를 문서 밖에 떼어 두고 기존 라벨은 지움
function prepLabels(doc,f){ var Y=doc.layers[0], s=[null,null,null];
 for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(!isLbl(it)||!f(it)) continue; var r=/mm$/.test(it.contents)?1:(/ea$/.test(it.contents)?2:0); if(!s[r]) s[r]=it.duplicate(Y,ElementPlacement.PLACEATBEGINNING); }
 for(var r=0;r<3;r++) s[r].translate(-5000*MM,0);
 for(var k=Y.pageItems.length-1;k>=0;k--){ var it=Y.pageItems[k]; if(isLbl(it)&&it!==s[0]&&it!==s[1]&&it!==s[2]&&gb(it)[0]>-4000*MM&&f2(it)) it.remove(); }
 return s; }
var f2=function(){ return true; };
function lbl(doc,src,Lm,Tm,lines){ var off=[40.9,28.3,15.6]; for(var r=0;r<3;r++){ var x=src[r].duplicate(doc.layers[0],ElementPlacement.PLACEATBEGINNING); x.contents=lines[r]; moveLT(x,Lm*MM,(Tm+off[r])*MM); } }
function abs(doc,list){ var n=doc.artboards.length; for(var i=0;i<list.length;i++) doc.artboards.add(list[i].r).name=list[i].n; for(var i=0;i<n;i++) doc.artboards.remove(0); }
function R2ab(R){ return [R.L,R.T,R.L+R.W,R.T-R.H]; }
function sheetRect(p,L,T,R,B){ rect(p,L*MM,T*MM,(R-L)*MM,(T-B)*MM); p.zOrder(ZOrderMethod.SENDTOBACK); }
var LB="현수막 불칼질";
var REG=app.open(new File(D+"/bak/등록데스크.ai"));
var RwL=Rm(593.07,-723.75,45,248), RwR=Rm(1073.24,-723.75,45,248), RbW=Rm(717.49,-723.75,294,248);
var wL=collect(REG,RwL), wR=collect(REG,RwR);
LOG.writeln("등록 날개 좌="+wL.length+" 우="+wR.length);
try{
 // ===== A. 포토존·홍보부스 =====
 var A=app.open(new File(D+"/포토존_홍보부스.ai")), AY=A.layers[0];
 var aG=findTop(AY,function(it){ return it.typename=="PathItem"&&near(w(it),1273.4); });
 var aT1=findTop(AY,function(it){ return it.typename=="TextFrame"&&it.contents=="포토존"; }), aT2=findTop(AY,function(it){ return it.typename=="TextFrame"&&it.contents=="홍보부스백월"; });
 var LS=prepLabels(A,function(it){ return near(gb(it)[0],-51.26); });
 var Rp=Rm(-51.26,-15.7,593,248), Rh=Rm(648.23,-15.7,393,248);
 var ip=collect(A,Rp), ih=collect(A,Rh); LOG.writeln("포토존 요소="+ip.length+" 홍보="+ih.length);
 var x0=-51.26, T0=-15.7, x=x0, AB=[], N;
 N=Rm(x,T0,820,270); reflow(ip,Rp,N,BL); AB.push({n:"포토존",r:R2ab(N)}); lbl(A,LS,x,T0,[LB,"8200x2700mm","1ea"]); moveLT(aT1,x*MM,(T0+100.8)*MM);
 x+=820+40; N=Rm(x,T0,80,270); reflow(xcopy(wL,A),RwL,N,BL); AB.push({n:"포토존_날개좌",r:R2ab(N)}); lbl(A,LS,x,T0,[LB,"800x2700mm","좌·우 각 1ea"]);
 x+=80+20; N=Rm(x,T0,80,270); reflow(xcopy(wR,A),RwR,N,BL); AB.push({n:"포토존_날개우",r:R2ab(N)});
 x+=80+110; N=Rm(x,T0,420,270); reflow(ih,Rh,N,BL); AB.push({n:"홍보부스백월",r:R2ab(N)}); lbl(A,LS,x,T0,[LB,"4200x2700mm","1ea"]); moveLT(aT2,x*MM,(T0+100.8)*MM);
 x+=420+40; N=Rm(x,T0,80,270); reflow(xcopy(wL,A),RwL,N,BL); AB.push({n:"홍보부스_날개좌",r:R2ab(N)}); lbl(A,LS,x,T0,[LB,"800x2700mm","좌·우 각 1ea"]);
 x+=80+20; N=Rm(x,T0,80,270); reflow(xcopy(wR,A),RwR,N,BL); AB.push({n:"홍보부스_날개우",r:R2ab(N)}); x+=80;
 sheetRect(aG,x0-61.7,236.3,x+61.7,T0-270-85); AB.push({n:"시트",r:[(x0-61.7)*MM,236.3*MM,(x+61.7)*MM,(T0-270-85)*MM]}); abs(A,AB);
 for(var r=0;r<3;r++) LS[r].remove(); A.save(); LOG.writeln("A SAVED ab="+A.artboards.length);

 // ===== B. 등록데스크 =====
 var B=app.open(new File(D+"/등록데스크.ai")), BY=B.layers[0];
 var bT=findTop(BY,function(it){ return it.typename=="TextFrame"&&it.contents=="등록데스크"; });
 var bG=findTop(BY,function(it){ return it.typename=="PathItem"&&near(w(it),950.03); });
 var LSb=prepLabels(B,function(it){ return near(gb(it)[0],717.49); }); // 백월 라벨 서식
 // 앞판 라벨은 남김: prepLabels 가 지운 것 중 앞판 라벨 다시
 var bw=collect(B,RbW), bwl=collect(B,RwL), bwr=collect(B,RwR);
 LOG.writeln("등록 백월="+bw.length+" 날개좌="+bwl.length+" 우="+bwr.length);
 var rT=-701.75, rx0=385.36, rx=rx0, AB2=[];
 N=Rm(rx,rT,80,270); reflow(bwl,RwL,N,BL); AB2.push({n:"등록_날개좌",r:R2ab(N)}); lbl(B,LSb,rx,rT,[LB,"800x2700mm","좌·우 각 1ea"]);
 rx+=80+20; N=Rm(rx,rT,720,270); reflow(bw,RbW,N,BL); AB2.push({n:"등록백월",r:R2ab(N)}); lbl(B,LSb,rx,rT,[LB,"7200x2700mm","1ea"]);
 rx+=720+20; N=Rm(rx,rT,80,270); reflow(bwr,RwR,N,BL); AB2.push({n:"등록_날개우",r:R2ab(N)}); rx+=80;
 lbl(B,LSb,482.86,-1021.57,[LB,"7250x750mm","1ea"]);
 AB2.push({n:"등록앞판",r:[482.86*MM,-1034.22*MM,(482.86+725)*MM,(-1034.22-75)*MM]});
 moveLT(bT,rx0*MM,(rT+91.86)*MM); sheetRect(bG,rx0-60,rT+128.8,rx+60,-1162.89);
 AB2.push({n:"시트",r:[(rx0-60)*MM,(rT+128.8)*MM,(rx+60)*MM,-1162.89*MM]}); abs(B,AB2);
 for(var r=0;r<3;r++) LSb[r].remove(); B.save(); LOG.writeln("B SAVED ab="+B.artboards.length);

}catch(e){ LOG.writeln("ERR "+e+" "+e.line); }
try{ REG.close(SaveOptions.DONOTSAVECHANGES); }catch(e){}
LOG.close();
