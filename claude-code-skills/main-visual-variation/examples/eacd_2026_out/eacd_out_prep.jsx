app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 0단계(작업 사본만): 판 대지가 없는 원본(대지 1개=전체 시트) → 그 대지를 '시트'로, 판마다 이름 붙인 대지 추가,
// 판을 감싼 바깥 묶음을 풀어(판 크기 클립 묶음이 맨 위로 오게) hwh_out_lib 분류가 판을 찾게 한다. 시트 밖 떠돌이 항목은 지운다.
var MM=72/25.4, R="C:/mvv/tmp/eacd_out/", L=new File(R+"_prep.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function sz(b,w,h){ return Math.abs((b[2]-b[0])/MM-w)<0.6&&Math.abs((b[1]-b[3])/MM-h)<0.6; }
function ungroup(g){ while(g.pageItems.length) g.pageItems[0].move(g,ElementPlacement.PLACEBEFORE); g.remove(); }
function outside(b,s){ return b[2]<s[0]||b[0]>s[2]||b[3]>s[1]||b[1]<s[3]; }
function prep(nm,fn){ var d=app.open(new File(R+nm+".ai")); try{ if(d.artboards.length!=1) throw new Error("대지 "+d.artboards.length+"개 — 이미 준비됐거나 다른 구조");
  d.artboards[0].name="시트"; var s=d.artboards[0].artboardRect, Y=d.layers[0];
  for(var k=Y.pageItems.length-1;k>=0;k--){ var it=Y.pageItems[k]; if(outside(gb(it),s)){ L.writeln(nm+" 시트 밖 지움 "+it.typename+" @"+(gb(it)[0]/MM).toFixed(0)); it.remove(); } }
  var P=fn(d,Y); for(var i=0;i<P.length;i++){ var ab=d.artboards.add(P[i].r); ab.name=P[i].k; L.writeln(nm+" 판 "+P[i].k+" "+((P[i].r[2]-P[i].r[0])/MM*10).toFixed(0)+"x"+((P[i].r[1]-P[i].r[3])/MM*10).toFixed(0)+"mm"); }
  d.save(); L.writeln(nm+" OK 대지="+d.artboards.length); }catch(e){ L.writeln("ERR "+nm+" "+e+" "+e.line); } d.close(SaveOptions.DONOTSAVECHANGES); }
prep("등록데스크",function(d,Y){ var P=[], wing=null, wr=[];
  for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename=="GroupItem"&&!it.clipped&&sz(gb(it),45.5,494)) wing=it; else if(it.typename=="GroupItem"&&!it.clipped) wr.push(it); }
  if(!wing) throw new Error("날개 못 찾음"); P.push({k:"날개",r:gb(wing)});
  for(var w=0;w<wr.length;w++) ungroup(wr[w]); // 상단(글자+클립)·하단(로고글+클립) 바깥 묶음 풀기
  for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename!="GroupItem"||!it.clipped) continue; var c=gb(clipOf(it));
   if(sz(c,392,40)) P.push({k:"상단",r:c}); else if(sz(c,392,100)) P.push({k:"하단",r:c}); }
  if(P.length!=3) throw new Error("판 "+P.length+"개"); return P; });
prep("기업간판",function(d,Y){ var row=null; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename=="GroupItem"&&sz(gb(it),1940,40)) row=it; }
  if(!row) throw new Error("간판 줄 못 찾음"); var gs=[]; for(var j=0;j<row.pageItems.length;j++) gs.push(row.pageItems[j]);
  gs.sort(function(a,b){ return gb(a)[0]-gb(b)[0]; }); var P=[];
  for(var j=0;j<gs.length;j++){ if(!sz(gb(gs[j]),194,40)) throw new Error("간판 크기 다름 "+j); P.push({k:(j<9?"0":"")+(j+1),r:gb(gs[j])}); }
  ungroup(row); return P; });
L.close();
