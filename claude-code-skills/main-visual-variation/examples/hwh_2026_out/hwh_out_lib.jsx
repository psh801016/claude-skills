// 환황해 출력 공용(huf_out_lib 기반): 판 = '시트' 아닌 대지. 판 안 작은 것·글자·선 = 벡터로 남김, 큰 그림·바탕 = 굳힘. 시트 바탕 사각형은 분류에서 뺀다.
var MM=72/25.4, DIR=(typeof DIR_OVR!="undefined")?DIR_OVR:"C:/mvv/tmp/hwh_out", DOCS=(typeof DOCS_OVR!="undefined")?DOCS_OVR:["포토존_홍보부스","등록데스크","콘솔가림막"]; // 다른 행사는 래퍼(soil_out1.jsx 등)에서 *_OVR 로 넘긴다
function scl(d){ return (typeof SCALES!="undefined"&&SCALES[d.name.replace(/\.ai$/,"")])||10; } // 시트 축척(1/10 기본, 토양 포토존·등록은 1/100)
// 없는 글꼴은 일러가 자리표시(family="<PS이름> <인코딩>", style="<인코딩>")로 글꼴 목록에 넣어 getByName 이 성공한다
// (동아시아 기후대화 2026-11-23: 나눔바른고딕 미설치인데 검사 통과 → 대체 글꼴로 글자깨기됨). 테스트: fontcheck_test.jsx
function fontPlaceholder(n,fam,sty){ return fam.indexOf(n+" ")==0&&fam.substr(n.length+1)==sty; }
// 출력본은 오버프린트(Fill·Stroke) 전부 끔(2026-11-23 ASURA님 "저 창이 다 꺼져있어야 해, 파일 다 선택했을 때 체크 해제") — 끈 수를 돌려준다, 두 번 부르면 0
function overprintOff(d){ var n=0; for(var i=0;i<d.pathItems.length;i++){ var p=d.pathItems[i]; if(p.fillOverprint){ p.fillOverprint=false; n++; } if(p.strokeOverprint){ p.strokeOverprint=false; n++; } } for(var i=0;i<d.rasterItems.length;i++){ var r=d.rasterItems[i]; try{ if(r.overprint){ r.overprint=false; n++; } }catch(e){} } return n; }
function gb(it){ return it.geometricBounds; }
function ctr(b){ return [(b[0]+b[2])/2,(b[1]+b[3])/2]; }
function inP(pt,p){ return pt[0]>=p.L&&pt[0]<=p.R&&pt[1]<=p.T&&pt[1]>=p.B; }
function panelOf(it,ps){ var c=ctr(gb(it)); for(var i=0;i<ps.length;i++) if(inP(c,ps[i])) return i; return -1; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function near(b,p,tol){ tol=tol*MM; return Math.abs(b[0]-p.L)<tol&&Math.abs(b[1]-p.T)<tol&&Math.abs(b[2]-p.R)<tol&&Math.abs(b[3]-p.B)<tol; }
function has(arr,x){ for(var i=0;i<arr.length;i++) if(arr[i]===x) return true; return false; }
function sheetRect(d){ for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name=="시트") return d.artboards[a].artboardRect; return addSheet(d); }
// '시트'(전체) 대지가 없는 원본(토양 2026-11-23): 모든 항목(클립 묶음은 클립 크기) 둘레 + 3% 여백으로 새로 만든다 — 출력본은 이 대지 하나만 남김
function addSheet(d){ var u=null; for(var l=0;l<d.layers.length;l++){ var Y=d.layers[l]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.hidden) continue; var b=gb(it); if(it.typename=="GroupItem"&&it.clipped&&clipOf(it)) b=gb(clipOf(it));
   if(!u) u=[b[0],b[1],b[2],b[3]]; else { u[0]=Math.min(u[0],b[0]); u[1]=Math.max(u[1],b[1]); u[2]=Math.max(u[2],b[2]); u[3]=Math.min(u[3],b[3]); } } }
 var m=0.03*Math.max(u[2]-u[0],u[1]-u[3]), r=[u[0]-m,u[1]+m,u[2]+m,u[3]-m]; var ab=d.artboards.add(r); ab.name="시트"; return r; }
function panels(d){ var ps=[]; for(var a=0;a<d.artboards.length;a++){ var n=d.artboards[a].name; if(n=="시트") continue; var r=d.artboards[a].artboardRect;
  var rw=Math.round((r[2]-r[0])/MM*scl(d)), rh=Math.round((r[1]-r[3])/MM*scl(d)), px=(rw/25.4*150)*(rh/25.4*150);
  ps.push({k:n,L:r[0],T:r[1],R:r[2],B:r[3],area:(r[2]-r[0])*(r[1]-r[3]),rw:rw,rh:rh,ppi:px>1.2e8?72:150}); } return ps; }
function sheetBg(d){ var s=sheetRect(d), out=[]; if(!s) return out; var p={L:s[0],T:s[1],R:s[2],B:s[3]};
  for(var l=0;l<d.layers.length;l++){ var Y=d.layers[l]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename=="PathItem"&&near(gb(it),p,1)) out.push(it); } } return out; }
function classify(d,ps,skip){ var R={keep:[],ras:[],cont:[],warn:[]}; for(var i=0;i<ps.length;i++){ R.keep.push([]); R.ras.push([]); }
 function item(it,pi,dep){ var b=gb(it), a=(b[2]-b[0])*(b[1]-b[3]), t=it.typename;
   if(t=="TextFrame"){ R.keep[pi].push(it); return; }
   if(t=="PathItem"&&it.stroked&&!it.filled&&!it.clipping){ R.keep[pi].push(it); return; }
   if(a<0.45*ps[pi].area){ R.keep[pi].push(it); return; }
   if(t=="GroupItem"&&it.clipped&&dep<4){ var cq=clipOf(it); if(cq&&near(gb(cq),ps[pi],1.2)){ R.cont.push(it); for(var j=0;j<it.pageItems.length;j++) if(!it.pageItems[j].clipping) item(it.pageItems[j],pi,dep+1); return; } } // 판 크기 클립 묶음이 안쪽에 있으면(콘솔) 들어가 여유 표시를 벡터로
   if(t=="GroupItem"&&!it.clipped&&dep<4&&it.opacity>99.9&&it.blendingMode==BlendModes.NORMAL){ R.cont.push(it); for(var j=0;j<it.pageItems.length;j++) item(it.pageItems[j],pi,dep+1); return; }
   R.ras[pi].push(it); }
 for(var l=0;l<d.layers.length;l++){ var Y=d.layers[l]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(has(skip,it)) continue;
   if(it.typename=="GroupItem"&&it.clipped){ var cp=clipOf(it), hit=-1; if(cp) for(var i=0;i<ps.length;i++) if(near(gb(cp),ps[i],1.2)) hit=i;
     if(hit>=0){ R.cont.push(it); for(var j=0;j<it.pageItems.length;j++){ var ch=it.pageItems[j]; if(!ch.clipping) item(ch,hit,1); } continue; } }
   var pi=panelOf(it,ps); if(pi>=0){ item(it,pi,0); continue; }
   var b=gb(it); for(var i=0;i<ps.length;i++){ var p=ps[i]; if(b[0]<p.R-MM&&b[2]>p.L+MM&&b[1]>p.B+MM&&b[3]<p.T-MM&&it.typename!="TextFrame") R.warn.push(ps[i].k+":"+it.typename+"@"+(b[0]/MM).toFixed(1)+","+(b[1]/MM).toFixed(1)); } } }
 return R; }
