// 사이버전 포토존: 로고 키워 슬로건 아래 가운데(요청서 11.18 그림 비율: 로고 묶음 폭 = 제목 폭 x0.575, 로고 사이 13%)
// MODE="ELT": 엘타워 5m 로고만 / MODE="SETEC": 엘타워 최신 디자인으로 3m(2940x2480) 만들기
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM=72/25.4, W="C:/mvv/tmp/cyber/", L=new File(W+"pz2_"+MODE+".txt"); L.encoding="UTF-8"; L.open("w");
var d=app.open(new File(W+"엘타워_포토존5m.ai")); var Y=d.layers[0];
function g(it){ var b=it.geometricBounds; return {l:b[0]/MM,t:-b[1]/MM,w:(b[2]-b[0])/MM,h:(b[1]-b[3])/MM}; }
function mv(it,dx,dy){ it.translate(dx*MM,-dy*MM); }   // 시트 mm, 아래가 +
function has(it,s){ if(it.typename=="TextFrame") return it.contents.indexOf(s)>=0; if(it.typename=="GroupItem") for(var k=0;k<it.pageItems.length;k++) if(has(it.pageItems[k],s)) return true; return false; }
function scaleAbout(it,f,ax,ay){ var q=g(it), cx=q.l+q.w/2, cy=q.t+q.h/2; it.resize(f*100,f*100,true,true,true,true,true,Transformation.CENTER); var q2=g(it); mv(it, ax+(cx-ax)*f-(q2.l+q2.w/2), ay+(cy-ay)*f-(q2.t+q2.h/2)); }
function logos(title,slogan,lg,cx,PH){ var T=g(title), S=g(slogan), tw=T.w*0.575, gap=tw*0.13;
  var a=lg.pageItems[0], b=lg.pageItems[1]; if(g(a).l>g(b).l){ var x=a;a=b;b=x; }
  var k=(tw-gap)/(g(a).w+g(b).w); a.resize(k*100,k*100,true,true,true,true,true,Transformation.CENTER); b.resize(k*100,k*100,true,true,true,true,true,Transformation.CENTER);
  var A=g(a), B=g(b), hh=Math.max(A.h,B.h), top=S.t+S.h+PH*0.025, left=cx-tw/2;
  mv(a,left-A.l, top+(hh-A.h)/2-A.t); mv(b,left+A.w+gap-B.l, top+(hh-B.h)/2-B.t);
  L.writeln("로고 x"+k.toFixed(2)+" 묶음 "+tw.toFixed(2)+"x"+hh.toFixed(2)+" 위="+top.toFixed(2)+" (슬로건 아래 "+(S.t+S.h).toFixed(2)+")"); }
function parts(cont){ var r={}; for(var k=0;k<cont.pageItems.length;k++){ var it=cont.pageItems[k]; if(it.parent!=cont) continue; var q=g(it);
   if(it.typename=="GroupItem"&&it.clipped) r.clip=it;
   else if(it.typename=="GroupItem"&&q.w>50&&has(it,"AX시대")) r.copy=it;
   else if(has(it,"AX시대")) r.slogan=it;
   else if(it.typename=="GroupItem"&&q.w>30&&q.h<2) r.logos=it;
   else if(it.typename=="TextFrame"&&it.contents=="WHITEHAT 2026"){ if(it.textRange.characterAttributes.size>5) r.title=it; else r.wingT=it; }
   else if(it.typename=="TextFrame"&&it.contents.indexOf("포토존\r현수막")==0) r.lab=it;
   else if(it.typename=="TextFrame"&&it.contents.indexOf("포토존 날개")==0) r.wingL=it;
   else if(it.typename=="TextFrame"&&it.contents.indexOf("포토존")>=0) r.head=it;
   else if(it.typename=="PathItem"&&q.w<6&&q.h>20) r.wingP=it; else if(it.typename=="PathItem") r.junk=it; } return r; }
var P=parts(Y); var C=g(P.clip.pageItems[0]), cx=C.l+C.w/2;
L.writeln("찾음 "+[!!P.clip,!!P.copy,!!P.slogan,!!P.logos,!!P.title,!!P.wingT,!!P.lab,!!P.wingL,!!P.head,!!P.wingP,!!P.junk].join(","));
if(MODE=="ELT"){
  logos(P.title,P.slogan,P.logos,cx,C.h);
  var Q=parts(P.copy); var C2=g(Q.clip.pageItems[0]); logos(Q.title,Q.slogan,Q.logos,C2.l+C2.w/2,C2.h);
  d.save();
} else {
  P.copy.remove(); d.artboards.remove(1); if(P.junk && g(P.junk).l<250) P.junk.remove();
  var NW=29.4, sh=(C.w-NW)/2, ax=cx, ay=C.t+C.h;
  for(var k=P.clip.pageItems.length-1;k>=0;k--){ var it=P.clip.pageItems[k], q=g(it);
    if(it.typename=="PathItem"&&Math.abs(q.w-C.w)<0.05) it.resize(NW/C.w*100,100,true,false,false,false,false,Transformation.CENTER);
    else if(q.w<16&&q.l+q.w/2<cx-8) mv(it,sh,0); else if(q.w<16&&q.l+q.w/2>cx+8) mv(it,-sh,0);
    /* 가운데 그림은 그대로(0.85 축소 시 자물쇠 고리 효과가 깨짐 — 2026-11-24) */ }
  var f=0.6*NW/g(P.title).w; var T0=g(P.title), S0=g(P.slogan), gp=S0.t-(T0.t+T0.h);
  P.title.resize(f*100,f*100,true,true,true,true,true,Transformation.TOP); var T=g(P.title); mv(P.title,cx-(T.l+T.w/2),0); T=g(P.title);
  P.slogan.resize(f*100,f*100,true,true,true,true,true,Transformation.TOP); var S=g(P.slogan); mv(P.slogan,cx-(S.l+S.w/2),T.t+T.h+gp*f-S.t);
  L.writeln("제목·슬로건 x"+f.toFixed(2)+" 제목폭="+g(P.title).w.toFixed(2)+"/판 "+NW);
  logos(P.title,P.slogan,P.logos,cx,C.h);
  P.lab.contents="포토존\r현수막\r상하단 바미싱\r2940x2480mm\r1ea"; mv(P.lab,sh,0); P.head.contents="포토존";
  mv(P.wingT,-sh,0); mv(P.wingP,-sh,0); mv(P.wingL,-sh,0); var r=d.artboards[1].artboardRect; d.artboards[1].artboardRect=[r[0]-sh*MM,r[1],r[2]-sh*MM,r[3]];
  d.saveAs(new File(W+"SETEC_포토존3m.ai"));
}
var r=d.artboards[0].artboardRect, o=new ImageCaptureOptions(); o.resolution=Math.min(2400,8000/(r[2]-r[0])*72); o.antiAliasing=true; o.transparency=false;
d.imageCapture(new File(W+"cf_pz_"+MODE+".png"),r,o); d.close(SaveOptions.DONOTSAVECHANGES); L.writeln("SAVED"); L.close();
