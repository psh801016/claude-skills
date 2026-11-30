#include "C:/mvv/jsx/hwh_out_lib.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 1단계: 사본에서 굳힐 것만 보이게 → 렌더용 r_*.ai + 판 위치 tsv. (작업 폴더 사본만 연다)
var LOG=new File(DIR+"/_out1.txt"); LOG.encoding="UTF-8"; LOG.open("w");
for(var q=0;q<DOCS.length;q++){ var nm=DOCS[q], d=null; try{ d=app.open(new File(DIR+"/"+nm+".ai")); var ps=panels(d), C=classify(d,ps,sheetBg(d)), allR=[];
 for(var i=0;i<ps.length;i++){ allR=allR.concat(C.ras[i]); LOG.writeln(nm+" "+ps[i].k+" "+ps[i].rw+"x"+ps[i].rh+" "+ps[i].ppi+"ppi 남김="+C.keep[i].length+" 굳힘="+C.ras[i].length); }
 if(C.warn.length) LOG.writeln(nm+" 겹침경고 "+C.warn.join(" | "));
 var anc=[]; for(var r=0;r<allR.length;r++){ var p=allR[r].parent; while(p&&p.typename=="GroupItem"){ if(!has(anc,p)) anc.push(p); p=p.parent; } }
 function vis(c){ for(var j=0;j<c.pageItems.length;j++){ var it=c.pageItems[j]; if(has(allR,it)) continue; if(it.clipping) continue; if(has(anc,it)){ vis(it); continue; } it.hidden=true; } }
 for(var l=0;l<d.layers.length;l++) vis(d.layers[l]);
 var u=[ps[0].L,ps[0].T,ps[0].R,ps[0].B]; for(var i=1;i<ps.length;i++){ u[0]=Math.min(u[0],ps[i].L); u[1]=Math.max(u[1],ps[i].T); u[2]=Math.max(u[2],ps[i].R); u[3]=Math.min(u[3],ps[i].B); }
 u=[u[0]-MM,u[1]+MM,u[2]+MM,u[3]-MM]; d.artboards.add(u); while(d.artboards.length>1) d.artboards.remove(0);
 var T=new File(DIR+"/"+nm+"_pos.tsv"); T.encoding="UTF-8"; T.open("w"); T.writeln("AB\t"+(u[2]-u[0])+"\t"+(u[1]-u[3]));
 for(var i=0;i<ps.length;i++){ var p=ps[i]; T.writeln(p.k+"\t"+p.ppi+"\t"+p.rw+"\t"+p.rh+"\t"+(p.L-u[0])+"\t"+(u[1]-p.T)+"\t"+(p.R-u[0])+"\t"+(u[1]-p.B)); } T.close();
 var so=new IllustratorSaveOptions(); so.pdfCompatible=true; d.saveAs(new File(DIR+"/r_"+nm+".ai"),so); d.close(SaveOptions.DONOTSAVECHANGES); LOG.writeln(nm+" OK");
}catch(e){ LOG.writeln("ERR "+nm+" "+e+" "+e.line); try{d.close(SaveOptions.DONOTSAVECHANGES);}catch(e2){} } }
LOG.close();
