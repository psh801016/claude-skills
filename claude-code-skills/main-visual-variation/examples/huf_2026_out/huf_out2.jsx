#include "C:/mvv/jsx/huf_out_lib.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var LOG=new File(DIR+"/_out2.txt"); LOG.encoding="UTF-8"; LOG.open("w");
function cap(d,rect,f){ var o=new ImageCaptureOptions(); o.resolution=Math.min(600,4000/(rect[2]-rect[0])*72); o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(f),rect,o); }
function capRect(d){ var u=null; function add(b){ if(!u) u=[b[0],b[1],b[2],b[3]]; else { u[0]=Math.min(u[0],b[0]); u[1]=Math.max(u[1],b[1]); u[2]=Math.max(u[2],b[2]); u[3]=Math.min(u[3],b[3]); } }
 for(var a=0;a<d.artboards.length;a++) add(d.artboards[a].artboardRect);
 for(var t=0;t<d.textFrames.length;t++) if(/mm/.test(d.textFrames[t].contents)) add(d.textFrames[t].geometricBounds);
 var m=(u[2]-u[0])*0.03; return [u[0]-m,u[1]+m,u[2]+m,u[3]-m]; }
function fontsOK(d){ var miss=[]; for(var t=0;t<d.textFrames.length;t++){ var tr=d.textFrames[t].textRanges; for(var q=0;q<tr.length;q++){ var fn=tr[q].characterAttributes.textFont.name; try{ app.textFonts.getByName(fn); }catch(e){ if(("|"+miss.join("|")+"|").indexOf("|"+fn+"|")<0) miss.push(fn); } } } return miss; }
function finish(d,nm,extra){ var cr=capRect(d); var miss=fontsOK(d); if(miss.length) throw new Error("글꼴 없음 "+miss.join(","));
 var tfs=[]; for(var t=0;t<d.textFrames.length;t++) tfs.push(d.textFrames[t]); for(var t=0;t<tfs.length;t++) tfs[t].createOutline();
 var rgb=0; for(var r=0;r<d.rasterItems.length;r++) if(d.rasterItems[r].imageColorSpace!=ImageColorSpace.CMYK) rgb++;
 var ok=d.textFrames.length==0&&rgb==0&&d.placedItems.length==0&&d.documentColorSpace==DocumentColorSpace.CMYK&&extra.ok;
 LOG.writeln("글자깨기="+tfs.length+" 남은글자="+d.textFrames.length+" 래스터="+d.rasterItems.length+" RGB="+rgb+" 링크="+d.placedItems.length+" 검사="+(ok?"통과":"불통과"));
 if(ok){ cap(d,cr,DIR+"/o_"+nm+".png"); var so=new IllustratorSaveOptions(); so.compatibility=Compatibility.ILLUSTRATOR16; so.pdfCompatible=true; so.embedICCProfile=false; so.compressed=true;
   d.saveAs(new File(DIR+"/out/"+nm+"_출.ai"),so); LOG.writeln("SAVED "+nm+"_출.ai"); } }
Folder(DIR+"/out").create();
for(var nm in SPEC){ var d=null; try{ d=app.open(new File(DIR+"/"+nm+".ai")); LOG.writeln("== "+nm);
 cap(d,capRect(d),DIR+"/c_"+nm+".png");
 var ps=[]; for(var i=0;i<SPEC[nm].length;i++) ps.push(P(SPEC[nm][i])); var C=classify(d,ps), Y=d.layers[0], allok=true;
 for(var i=0;i<ps.length;i++){ var p=ps[i], K=C.keep[i], Rs=C.ras[i]; if(!Rs.length) throw new Error("굳힐 것 없음 "+p.k);
  // 판 묶음: 굳힐 것 중 가장 위 항목의 최상위 조상 바로 위에
  var top=Rs[0]; while(top.parent.typename=="GroupItem") top=top.parent;
  var G=Y.groupItems.add(); G.move(top,ElementPlacement.PLACEBEFORE);
  for(var j=0;j<K.length;j++) K[j].move(G,ElementPlacement.PLACEATEND);
  var pre=[]; for(var j=0;j<d.rasterItems.length;j++) pre.push(d.rasterItems[j]);
  var pi=G.placedItems.add(); pi.file=new File(DIR+"/t_"+nm+"_"+p.k+".tif"); pi.embed();
  var Rr=null; for(var j=0;j<d.rasterItems.length;j++){ var c=d.rasterItems[j]; if(!has(pre,c)) Rr=c; } if(!Rr) throw new Error("그림 못 찾음 "+p.k);
  Rr.move(G,ElementPlacement.PLACEATEND); Rr.width=p.R-p.L; Rr.height=p.T-p.B; Rr.left=p.L; Rr.top=p.T;
  for(var j=0;j<Rs.length;j++) Rs[j].remove();
  var cp=G.pathItems.rectangle(p.T,p.L,p.R-p.L,p.T-p.B); cp.move(G,ElementPlacement.PLACEATBEGINNING); cp.filled=false; cp.stroked=false; cp.clipping=true; G.clipped=true; G.name=p.k;
  var rb=Rr.geometricBounds, off=Math.max(Math.abs(rb[0]-p.L),Math.abs(rb[1]-p.T),Math.abs(rb[2]-p.R),Math.abs(rb[3]-p.B))/MM;
  var gbb=cp.geometricBounds, sw=((gbb[2]-gbb[0])/(p.R-p.L)*p.rw).toFixed(0), sh=((gbb[1]-gbb[3])/(p.T-p.B)*p.rh).toFixed(0);
  if(off>0.05) allok=false; LOG.writeln(p.k+" 실물 "+p.rw+"x"+p.rh+" 판 "+sw+"x"+sh+" 남김="+K.length+" 지움="+Rs.length+" 그림 어긋남="+off.toFixed(3)); }
 // 비어 버린 묶음 정리(깊은 것부터)
 var em=0; for(var c=C.cont.length-1;c>=0;c--){ try{ var g=C.cont[c], n=g.pageItems.length, onlyClip=(n==1&&g.pageItems[0].clipping); if(n==0||onlyClip){ g.remove(); em++; } }catch(e){} }
 LOG.writeln("빈 묶음 지움="+em+" 겹침경고="+C.warn.length);
 finish(d,nm,{ok:allok}); d.close(SaveOptions.DONOTSAVECHANGES);
}catch(e){ LOG.writeln("ERR "+nm+" "+e+" "+e.line); try{d.close(SaveOptions.DONOTSAVECHANGES);}catch(e2){} } }
// 콘솔가림막: 이미 굳힌 파일 → 글자깨기·CS6 만
try{ var d=app.open(new File(DIR+"/콘솔가림막_출.ai")); LOG.writeln("== 콘솔가림막"); cap(d,capRect(d),DIR+"/c_콘솔가림막.png");
 var rr=[]; for(var r=0;r<d.rasterItems.length;r++){ var b=d.rasterItems[r].geometricBounds; rr.push(((b[2]-b[0])/MM*10).toFixed(0)+"x"+((b[1]-b[3])/MM*10).toFixed(0)); } LOG.writeln("그림 "+rr.join(", "));
 finish(d,"콘솔가림막",{ok:true}); d.close(SaveOptions.DONOTSAVECHANGES); }catch(e){ LOG.writeln("ERR 콘솔 "+e+" "+e.line); }
LOG.close();
