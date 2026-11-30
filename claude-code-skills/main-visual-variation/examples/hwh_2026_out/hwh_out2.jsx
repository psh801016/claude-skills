#include "C:/mvv/jsx/hwh_out_lib.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 2단계: 사본에서 판마다 [판 클립 + 남긴 벡터 + TIFF] 한 묶음 → 글자깨기 → 검사 → 바탕 포함 그림(o_) → 시트 바탕 지우고 CS6 저장(출력 폴더)
var OUT=(typeof OUT_OVR!="undefined")?OUT_OVR:"X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/02 3D/발주/출력/"; Folder(OUT).create();
var LOG=new File(DIR+"/_out2.txt"); LOG.encoding="UTF-8"; LOG.open("w");
function cap(d,f){ var r=sheetRect(d), o=new ImageCaptureOptions(); o.resolution=Math.max(72,Math.min(2400,6000/(r[2]-r[0])*72)); /* 72 미만은 일러가 거부(사이버전 팀부스 2026-11-26: 시트 폭 2m 넘으면 "less than minimum") */ /* 1/100 문서도 가로 6000px(토양 2026-11-23: 300 상한이면 400px) */ o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(f),r,o); }
function fontsMiss(d){ var miss=[]; for(var t=0;t<d.textFrames.length;t++){ var tr=d.textFrames[t].textRanges; for(var q=0;q<tr.length;q++){ var tf=tr[q].characterAttributes.textFont, fn=tf.name; try{ app.textFonts.getByName(fn); if(fontPlaceholder(fn,tf.family,tf.style)) throw 0; }catch(e){ if(("|"+miss.join("|")+"|").indexOf("|"+fn+"|")<0) miss.push(fn); } } } return miss; }
for(var q=0;q<DOCS.length;q++){ var nm=DOCS[q], d=null; try{ d=app.open(new File(DIR+"/"+nm+".ai")); LOG.writeln("== "+nm);
 cap(d,DIR+"/c_"+nm+".png");
 var bg=sheetBg(d), ps=panels(d), C=classify(d,ps,bg), Y=d.layers[0], allok=true, Gs=[];
 for(var i=0;i<ps.length;i++){ var p=ps[i], K=C.keep[i], Rs=C.ras[i]; if(!Rs.length) throw new Error("굳힐 것 없음 "+p.k);
  var top=Rs[0]; while(top.parent.typename=="GroupItem") top=top.parent;
  var G=Y.groupItems.add(); G.move(top,ElementPlacement.PLACEBEFORE); Gs.push(G);
  for(var j=0;j<K.length;j++) K[j].move(G,ElementPlacement.PLACEATEND);
  var pre=[]; for(var j=0;j<d.rasterItems.length;j++) pre.push(d.rasterItems[j]);
  var pi=G.placedItems.add(); pi.file=new File(DIR+"/t_"+nm+"_"+p.k+".tif"); pi.embed();
  var Rr=null; for(var j=0;j<d.rasterItems.length;j++){ var c=d.rasterItems[j]; if(!has(pre,c)) Rr=c; } if(!Rr) throw new Error("그림 못 찾음 "+p.k);
  Rr.move(G,ElementPlacement.PLACEATEND); Rr.width=p.R-p.L; Rr.height=p.T-p.B; Rr.left=p.L; Rr.top=p.T;
  for(var j=0;j<Rs.length;j++) Rs[j].remove();
  var u=[p.L,p.T,p.R,p.B]; if(typeof EXPAND!="undefined"&&EXPAND[nm+"/"+p.k]) for(var j=0;j<K.length;j++){ var kb=gb(K[j]); u=[Math.min(u[0],kb[0]),Math.max(u[1],kb[1]),Math.max(u[2],kb[2]),Math.min(u[3],kb[3])]; } // 불칼질 판에서 판 밖으로 튀어나온 로고(토양 등록데스크 2026-11-23)는 클립을 넓혀 살림 — 그림은 판 크기 그대로
  var cp=G.pathItems.rectangle(u[1],u[0],u[2]-u[0],u[1]-u[3]); if(u[1]-p.T>0.01||p.B-u[3]>0.01||p.L-u[0]>0.01||u[2]-p.R>0.01) LOG.writeln(p.k+" 클립 넓힘(불칼질 튀어나옴) 위 "+((u[1]-p.T)/MM*scl(d)).toFixed(0)+"mm 아래 "+((p.B-u[3])/MM*scl(d)).toFixed(0)+"mm"); cp.move(G,ElementPlacement.PLACEATBEGINNING); cp.filled=false; cp.stroked=false; cp.clipping=true; G.clipped=true; G.name=p.k;
  var rb=Rr.geometricBounds, off=Math.max(Math.abs(rb[0]-p.L),Math.abs(rb[1]-p.T),Math.abs(rb[2]-p.R),Math.abs(rb[3]-p.B))/MM;
  var mk=0; for(var j=0;j<G.pageItems.length;j++) if(G.pageItems[j].name=="여유 표시") mk++;
  if(off>0.05) allok=false; LOG.writeln(p.k+" 실물 "+p.rw+"x"+p.rh+" "+p.ppi+"ppi 남김="+K.length+" 지움="+Rs.length+" 여유표시="+mk+" 그림 어긋남="+off.toFixed(3)); }
 var em=0; for(var c=C.cont.length-1;c>=0;c--){ try{ var g=C.cont[c], n=g.pageItems.length, onlyClip=(n==1&&g.pageItems[0].clipping); if(n==0||onlyClip){ g.remove(); em++; } }catch(e){} }
 if(typeof CUTLINES!="undefined"&&CUTLINES[nm]){ var cu=CUTLINES[nm], cg=Y.groupItems.add(), nc=0, kc=new CMYKColor(); kc.black=cu.k||30; cg.name="재단선"; // 2026-11-23 동아시아 기업간판: 붙은 판 경계마다 희미한 선(간판 높이와 똑같이, 판 위에 얹어 줄 그룹 안) + 그룹 밖에 떨어뜨린 빨간 "재단선대로" 문구
  for(var i=0;i<ps.length;i++) for(var j=0;j<ps.length;j++){ var a=ps[i], b=ps[j]; if(i==j||Math.abs(a.R-b.L)>0.1*MM||Math.min(a.T,b.T)<=Math.max(a.B,b.B)) continue;
   var ln=cg.pathItems.add(); ln.setEntirePath([[a.R,Math.min(a.T,b.T)],[a.R,Math.max(a.B,b.B)]]); ln.filled=false; ln.stroked=true; ln.strokeWidth=cu.w||0.05; ln.strokeColor=kc; ln.name="재단선"; nc++; }
  var lb=null; for(var t=0;t<d.textFrames.length;t++) if(/mm/.test(d.textFrames[t].contents)) lb=d.textFrames[t];
  var bt=ps[0].B; for(var i=1;i<ps.length;i++) bt=Math.min(bt,ps[i].B); var lx=ps[0].L; for(var i=1;i<ps.length;i++) lx=Math.min(lx,ps[i].L);
  var nt=Y.textFrames.add(); nt.contents=cu.note||"재단선대로 재단해 주세요"; if(lb){ nt.textRange.characterAttributes.textFont=lb.textRange.characterAttributes.textFont; nt.textRange.characterAttributes.size=lb.textRange.characterAttributes.size; } var rc=new CMYKColor(); rc.magenta=100; rc.yellow=100; nt.textRange.characterAttributes.fillColor=rc;
  nt.left=lx; nt.top=bt-10*MM; nt.name="재단 안내";
  var rg=Y.groupItems.add(); rg.name="줄1"; for(var i=0;i<Gs.length;i++) Gs[i].move(rg,ElementPlacement.PLACEATEND); cg.move(rg,ElementPlacement.PLACEATBEGINNING);
  LOG.writeln("재단선="+nc+" K"+kc.black+" "+(cu.w||0.05)+"pt 간판높이 그대로 안내문구=빨강 따로 줄그룹=1"); }
 var miss=fontsMiss(d); if(miss.length) throw new Error("글꼴 없음 "+miss.join(","));
 var tfs=[]; for(var t=0;t<d.textFrames.length;t++) tfs.push(d.textFrames[t]); for(var t=0;t<tfs.length;t++) tfs[t].createOutline();
 var rgb=0; for(var r=0;r<d.rasterItems.length;r++) if(d.rasterItems[r].imageColorSpace!=ImageColorSpace.CMYK) rgb++;
 var opOff=overprintOff(d), opLeft=overprintOff(d);
 var ok=allok&&opLeft==0&&d.textFrames.length==0&&rgb==0&&d.placedItems.length==0&&d.documentColorSpace==DocumentColorSpace.CMYK;
 LOG.writeln("빈 묶음 지움="+em+" 글자깨기="+tfs.length+" 남은글자="+d.textFrames.length+" 그림="+d.rasterItems.length+" RGB="+rgb+" 링크="+d.placedItems.length+ " 오버프린트끔="+opOff+" 남은오버프린트="+opLeft+" 겹침경고="+C.warn.length+" 검사="+(ok?"통과":"불통과"));
 if(!ok) throw new Error("검사 불통과 — 저장 안 함");
 cap(d,DIR+"/o_"+nm+".png");
 for(var b=0;b<bg.length;b++) bg[b].remove(); LOG.writeln("시트 바탕 지움="+bg.length);
 for(var a=d.artboards.length-1;a>=0;a--) if(d.artboards[a].name!="시트") d.artboards.remove(a); LOG.writeln("대지="+d.artboards.length+" (시트만)"); // 2026-11-23 "출력용은 전체대지 빼고 다 지워"
 var so=new IllustratorSaveOptions(); so.compatibility=Compatibility.ILLUSTRATOR16; so.pdfCompatible=true; so.embedICCProfile=false; so.compressed=true;
 d.saveAs(new File(OUT+nm+"_출.ai"),so); LOG.writeln("SAVED "+nm+"_출.ai");
 try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(ec){ for(var z=app.documents.length-1;z>=0;z--) if(app.documents[z].name==nm+"_출.ai"&&app.documents[z].saved) app.documents[z].close(SaveOptions.DONOTSAVECHANGES); LOG.writeln("닫기 재시도(저장 뒤 참조 무효)"); } // 2026-11-23 지식재산대전: saveAs 뒤 d 가 무효("Object is invalid")라 _출.ai 가 일러에 열린 채 남았음 — 이름으로 찾아 닫는다
}catch(e){ LOG.writeln("ERR "+nm+" "+e+" "+e.line); try{d.close(SaveOptions.DONOTSAVECHANGES);}catch(e2){} } }
// 이름으로 닫기 대체 경로는 saved 문서만(사용자가 같은 이름 출력본을 저장 안 한 채 열어 둔 상태에서 실행됨, 2026-11-23 동아시아)
LOG.close();
