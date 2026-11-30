app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 사이버전 2026 출력 0단계(작업 사본만): 큰 캔버스 원본(포토존·무대백월)과 콘솔은 판 대지가 없거나 엉뚱한 자리에 있음 →
// 전체 대지를 '시트'로, 나머지 대지 삭제, 시트 밖 떠돌이 지움, 판(클립·날개·그림)마다 이름 붙인 대지 추가
var MM=72/25.4, R="C:/mvv/tmp/cyber_out/", L=new File(R+"_prep.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function outside(b,s){ return b[2]<s[0]||b[0]>s[2]||b[3]>s[1]||b[1]<s[3]; }
function prep(nm,sheetName,fn){ var d=app.open(new File(R+nm+".ai")); try{ var si=-1; for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name==sheetName) si=a; if(si<0) throw new Error("시트 대지 못 찾음");
  d.artboards[si].name="시트"; var s=d.artboards[si].artboardRect; for(var a=d.artboards.length-1;a>=0;a--) if(d.artboards[a].name!="시트") d.artboards.remove(a);
  var Y=d.layers[0]; for(var k=Y.pageItems.length-1;k>=0;k--){ var it=Y.pageItems[k]; if(outside(gb(it),s)){ L.writeln(nm+" 시트 밖 지움 "+it.typename+" '"+it.name+"'"); it.remove(); } }
  var P=fn(d,Y); for(var i=0;i<P.length;i++){ var ab=d.artboards.add(P[i].r); ab.name=P[i].k; L.writeln(nm+" 판 "+P[i].k+" "+((P[i].r[2]-P[i].r[0])/MM).toFixed(1)+"x"+((P[i].r[1]-P[i].r[3])/MM).toFixed(1)); }
  d.save(); L.writeln(nm+" OK 대지="+d.artboards.length); }catch(e){ L.writeln("ERR "+nm+" "+e+" "+e.line); } d.close(SaveOptions.DONOTSAVECHANGES); }
function photo(d,Y){ var P=[]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k];
   if(it.typename=="GroupItem"&&it.clipped&&clipOf(it)) P.push({k:"메인",r:gb(clipOf(it))});
   else if(it.typename!="TextFrame"){ var b=gb(it), w=(b[2]-b[0])/MM, h=(b[1]-b[3])/MM; if(Math.abs(w-4.5)<0.2&&Math.abs(h-24.8)<0.2) P.push({k:"날개",r:b}); } }
  if(P.length!=2) throw new Error("판 "+P.length+"개"); return P; }
prep("SETEC_포토존3m","대지 1",photo);
prep("엘타워_포토존5m","대지 1",photo);
prep("엘타워_무대백월","대지 1",photo);
prep("엘타워_콘솔가림막","Artboard 12",function(d,Y){ var P=[]; for(var k=0;k<Y.rasterItems.length;k++){ var b=gb(Y.rasterItems[k]); P.push({k:((b[2]-b[0])/MM>200?"3m":"1m"),r:b}); } if(P.length!=2) throw new Error("판 "+P.length); return P; });
L.close();