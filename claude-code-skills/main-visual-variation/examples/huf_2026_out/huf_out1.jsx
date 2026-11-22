#include "C:/mvv/jsx/huf_out_lib.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var LOG=new File(DIR+"/_out1.txt"); LOG.encoding="UTF-8"; LOG.open("w");
for(var nm in SPEC){ var d=null; try{ d=app.open(new File(DIR+"/"+nm+".ai")); var ps=[]; for(var i=0;i<SPEC[nm].length;i++) ps.push(P(SPEC[nm][i]));
 var C=classify(d,ps), allR=[]; for(var i=0;i<ps.length;i++){ allR=allR.concat(C.ras[i]); LOG.writeln(nm+" "+ps[i].k+" 남김="+C.keep[i].length+" 굳힘="+C.ras[i].length); }
 if(C.warn.length) LOG.writeln(nm+" 겹침경고 "+C.warn.join(" | "));
 // 굳힐 것과 그 조상만 보이게
 var anc=[]; for(var r=0;r<allR.length;r++){ var q=allR[r].parent; while(q&&q.typename=="GroupItem"){ if(!has(anc,q)) anc.push(q); q=q.parent; } }
 function vis(c){ for(var j=0;j<c.pageItems.length;j++){ var it=c.pageItems[j]; if(has(allR,it)) continue; if(it.clipping) continue; if(has(anc,it)){ vis(it); continue; } it.hidden=true; } }
 for(var l=0;l<d.layers.length;l++) vis(d.layers[l]);
 // 판 전체를 덮는 대지 하나만 남김
 var u=[ps[0].L,ps[0].T,ps[0].R,ps[0].B]; for(var i=1;i<ps.length;i++){ u[0]=Math.min(u[0],ps[i].L); u[1]=Math.max(u[1],ps[i].T); u[2]=Math.max(u[2],ps[i].R); u[3]=Math.min(u[3],ps[i].B); }
 u=[u[0]-MM,u[1]+MM,u[2]+MM,u[3]-MM]; d.artboards.add(u); while(d.artboards.length>1) d.artboards.remove(0);
 var T=new File(DIR+"/"+nm+"_pos.tsv"); T.encoding="UTF-8"; T.open("w"); T.writeln("AB\t"+(u[2]-u[0])+"\t"+(u[1]-u[3]));
 for(var i=0;i<ps.length;i++){ var p=ps[i]; T.writeln(p.k+"\t"+p.ppi+"\t"+p.rw+"\t"+p.rh+"\t"+(p.L-u[0])+"\t"+(u[1]-p.T)+"\t"+(p.R-u[0])+"\t"+(u[1]-p.B)); } T.close();
 var so=new IllustratorSaveOptions(); so.pdfCompatible=true; d.saveAs(new File(DIR+"/r_"+nm+".ai"),so); d.close(SaveOptions.DONOTSAVECHANGES); LOG.writeln(nm+" OK");
}catch(e){ LOG.writeln("ERR "+nm+" "+e+" "+e.line); try{d.close(SaveOptions.DONOTSAVECHANGES);}catch(e2){} } }
LOG.close();
