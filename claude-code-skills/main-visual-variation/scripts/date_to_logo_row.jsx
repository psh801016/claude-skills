app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 홍보부스백월 재배치(박다희 2026-11-22 17:48 "일자 장소 빼고 그 자리에 로고들, 타이틀·슬로건·로고 다 좀더 위쪽으로"):
// 날짜 글상자 지움 → 로고 줄을 날짜 가운데 자리로 → 제목·슬로건·구분선·로고 묶음을 위로(제목 위끝 = 엠블럼 위끝). 포토존은 손대지 않음.
// 이 판 안 요소만, 크기로 특정. 저장 후 컨펌 그림 + 목_홍보부스백월.png(여유 뺀 면, ┌ 숨김)
var MM=72/25.4, D="C:/mvv/tmp/hwh_wood", R="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/원본/포토존_홍보부스.ai", MAP="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/map/", L=new File(D+"/promo.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; } function W(b){ return (b[2]-b[0])/MM; } function H(b){ return (b[1]-b[3])/MM; }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function one(a,what){ if(a.length!=1) throw what+" "+a.length+"개"; return a[0]; }
try{ var d=null, op=false;
 for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name=="포토존_홍보부스.ai"&&x.fullName.fsName.indexOf("환황해")>=0&&x.fullName.fsName.indexOf("원본")>=0) d=x; }
 if(d&&!d.saved) throw "열린 문서에 저장 안 된 변경 — 손대지 않음";
 if(!d){ d=app.open(new File(R)); op=true; }
 var Y=d.layers[0], hb=[];
 for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped&&clipOf(g)){ var c=gb(clipOf(g)); if(Math.abs(W(c)-420)<0.6&&Math.abs(H(c)-270)<0.6) hb.push(g); } }
 hb=one(hb,"홍보부스 판"); var hc=gb(clipOf(hb));
 var row=[], date=[], emb=[], blk=[];
 for(var j=0;j<hb.pageItems.length;j++){ var it=hb.pageItems[j], b=gb(it); if(it.clipping||it.name=="여유 표시") continue; if(b[0]<hc[0]||b[2]>hc[2]) continue;
  if(it.typename=="GroupItem"&&W(b)>150&&W(b)<260&&H(b)<8) row.push(it);
  else if(it.typename=="TextFrame"&&W(b)<120&&H(b)<10) date.push(it);
  else if(it.typename=="GroupItem"&&W(b)<30&&H(b)<30) emb.push(it);
  else if(W(b)>=30&&W(b)<=200) blk.push(it); }
 row=one(row,"로고 줄"); date=one(date,"날짜 글상자"); emb=one(emb,"엠블럼");
 L.writeln("날짜 '"+date.contents+"' / 제목 묶음 "+blk.length+"개");
 var db=gb(date), rb=gb(row); row.translate((db[0]+db[2])/2-(rb[0]+rb[2])/2, (db[1]+db[3])/2-(rb[1]+rb[3])/2); date.remove();
 blk.push(row); var top=-1e9; for(var m=0;m<blk.length;m++){ var b=gb(blk[m]); if(b[1]>top) top=b[1]; }
 var dy=gb(emb)[1]-top; for(var m=0;m<blk.length;m++) blk[m].translate(0,dy);
 rb=gb(row); L.writeln("묶음 위로 "+(dy/MM).toFixed(1)+"mm, 로고 줄 L"+(rb[0]/MM).toFixed(1)+" T"+(rb[1]/MM).toFixed(1)+" W"+W(rb).toFixed(1));
 var bot=1e9; for(var m=0;m<blk.length;m++){ var b=gb(blk[m]); if(b[3]<bot) bot=b[3]; } L.writeln("묶음 위끝 "+((hc[1]-10*MM-(top+dy))/MM*10).toFixed(0)+"mm / 아래끝 "+((hc[1]-10*MM-bot)/MM*10).toFixed(0)+"mm (보이는 면 위에서, 실제)");
 d.save(); L.writeln("SAVED");
 var ms=[]; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped) for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].name=="여유 표시") ms.push(g.pageItems[j]); }
 for(var a=0;a<d.artboards.length;a++){ var n=d.artboards[a].name, r=d.artboards[a].artboardRect, o=new ImageCaptureOptions(); o.antiAliasing=true; o.transparency=false;
  if(n=="시트"){ o.resolution=Math.max(72,Math.min(300,12000/(r[2]-r[0])*72)); d.imageCapture(new File(D+"/cf_포토존_홍보부스.png"),r,o); }
  else if(n=="홍보부스백월"){ var b=10*MM; for(var m=0;m<ms.length;m++) ms[m].hidden=true; o.resolution=144; d.imageCapture(new File(MAP+"목_"+n+".png"),[r[0]+b,r[1]-b,r[2]-b,r[3]+b],o); for(var m=0;m<ms.length;m++) ms[m].hidden=false; L.writeln("맵 목_"+n+".png"); } }
 // 포토존 제목 높이(읽기만): 보이는 면 위에서 실제 mm
 var pz=null; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&g.clipped&&clipOf(g)&&Math.abs(W(gb(clipOf(g)))-820)<0.6) pz=g; }
 if(pz){ var pc=gb(clipOf(pz)), vt=pc[1]-10*MM; for(var j=0;j<pz.pageItems.length;j++){ var it=pz.pageItems[j], b=gb(it); if(it.clipping||it.name=="여유 표시"||W(b)>300||b[0]<pc[0]) continue; L.writeln("포토존 ["+j+"] "+it.typename+" W"+(W(b)*10).toFixed(0)+" 위끝 "+((vt-b[1])/MM*10).toFixed(0)+" 아래끝 "+((vt-b[3])/MM*10).toFixed(0)+" (바닥에서 "+(2500-(vt-b[3])/MM*10).toFixed(0)+")"); } }
 if(op) d.close(SaveOptions.DONOTSAVECHANGES);
}catch(e){ L.writeln("ERR "+e+" "+(e.line||"")); }
L.close();
