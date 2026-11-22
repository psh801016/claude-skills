// HUF 출력 공용: 판 표(COM mm 단위 = geometricBounds/MM), 분류(판 안 작은 것·글자 = 벡터 남김, 큰 그림·바탕 = 굳힘)
var MM=72/25.4, DIR="C:/mvv/tmp/huf_out";
// [이름, L, T, W, H, 실물W, 실물H, ppi]
var SPEC={
 "등록데스크":[["무인등록데스크",269.02,-437.54,492,248,4920,2480,72],["등록상단",309.87,0,392,50,3920,500,150],["등록하단",309.87,-148,392,100,3920,1000,72],
   ["등록날개",742.11,248,45,496,450,4960,150],["무인하단",892.78,-585.54,491,100,4910,1000,72],["LED측면",1116.08,0,95,248,950,2480,150],
   ["LED정면",1216.22,0,95,248,950,2480,150],["무인날개",782.18,-437.54,45,248,450,2480,150]],
 "소회의실백월":[["백월",279.90,-35.85,39.3,24.8,3930,2480,72],["날개",332.90,-35.85,4.5,24.8,450,2480,150]],
 "포토존":[["포토존",-720.45,-806.32,393,248,3930,2480,72],["좌",-810.26,-806.32,45,248,450,2480,150],["우",-277.13,-806.32,45,248,450,2480,150],
   ["날개",-122.54,-806.32,45,248,450,2480,150],["프레스월",-27.22,-806.32,393,248,3930,2480,72]]};
function P(s){ return {k:s[0],L:s[1]*MM,T:s[2]*MM,R:(s[1]+s[3])*MM,B:(s[2]-s[4])*MM,area:s[3]*s[4]*MM*MM,rw:s[5],rh:s[6],ppi:s[7]}; }
function gb(it){ return it.geometricBounds; }
function ctr(b){ return [(b[0]+b[2])/2,(b[1]+b[3])/2]; }
function inP(pt,p){ return pt[0]>=p.L&&pt[0]<=p.R&&pt[1]<=p.T&&pt[1]>=p.B; }
function panelOf(it,ps){ var c=ctr(gb(it)); for(var i=0;i<ps.length;i++) if(inP(c,ps[i])) return i; return -1; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function near(b,p,tol){ tol=tol*MM; return Math.abs(b[0]-p.L)<tol&&Math.abs(b[1]-p.T)<tol&&Math.abs(b[2]-p.R)<tol&&Math.abs(b[3]-p.B)<tol; }
// 결과: keeps[i], rasters[i] (z 순서 위→아래), conts(내려간 묶음, 깊은 것 먼저 지우려고), warn
function classify(d,ps){ var R={keep:[],ras:[],cont:[],warn:[]}; for(var i=0;i<ps.length;i++){ R.keep.push([]); R.ras.push([]); }
 function item(it,pi,dep){ var b=gb(it), a=(b[2]-b[0])*(b[1]-b[3]), t=it.typename;
   if(t=="TextFrame"){ R.keep[pi].push(it); return; }
   if(t=="PathItem"&&it.stroked&&!it.filled&&!it.clipping){ R.keep[pi].push(it); return; }
   if(a<0.45*ps[pi].area){ R.keep[pi].push(it); return; }
   if(t=="GroupItem"&&!it.clipped&&dep<4&&it.opacity>99.9&&it.blendingMode==BlendModes.NORMAL){ R.cont.push(it); for(var j=0;j<it.pageItems.length;j++) item(it.pageItems[j],pi,dep+1); return; }
   R.ras[pi].push(it); }
 for(var l=0;l<d.layers.length;l++){ var Y=d.layers[l]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k];
   if(it.typename=="GroupItem"&&it.clipped){ var cp=clipOf(it), hit=-1; if(cp) for(var i=0;i<ps.length;i++) if(near(gb(cp),ps[i],1.2)) hit=i;
     if(hit>=0){ R.cont.push(it); for(var j=0;j<it.pageItems.length;j++){ var ch=it.pageItems[j]; if(!ch.clipping) item(ch,hit,1); } continue; } }
   var pi=panelOf(it,ps); if(pi>=0){ item(it,pi,0); continue; }
   // 판 밖 중심인데 판과 겹치면 경고
   var b=gb(it); for(var i=0;i<ps.length;i++){ var p=ps[i]; if(b[0]<p.R-MM&&b[2]>p.L+MM&&b[1]>p.B+MM&&b[3]<p.T-MM&&it.typename!="TextFrame") R.warn.push(ps[i].k+":"+it.typename+"@"+(b[0]/MM).toFixed(1)+","+(b[1]/MM).toFixed(1)); } } }
 return R; }
function has(arr,x){ for(var i=0;i<arr.length;i++) if(arr[i]===x) return true; return false; }
