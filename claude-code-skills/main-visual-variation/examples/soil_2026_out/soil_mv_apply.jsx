app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 토양 원본에 최신 메인비주얼(메인비주얼_CMYK.ai, 2026-11-20) 적용 — 사본(soil_fix)에서만:
for(var i=app.documents.length-1;i>=0;i--){ try{ if(app.documents[i].fullName.fsName.indexOf("soil_fix")>=0) app.documents[i].close(SaveOptions.DONOTSAVECHANGES); }catch(e){} } // 지난 실패로 열린 사본만 닫음
// ① 색: 원본 CMYK 값 중 메인에 없는 값을 메인 팔레트에서 가장 가까운 값(CMYK 차이 합 ≤15)으로 바꿈(채움·선·글자)
// ② 로고: 기후부(별색 든 묶음)·KEITI 를 메인 로고로 교체(기후부 높이 기준 배율, 떨어져 있으면 각각·붙어 있으면 줄째 가운데)
var MM=72/25.4, D="C:/mvv/tmp/soil_fix/", F=["포토존","등록데스크","무대디자인"], L=new File(D+"apply.txt"); L.encoding="UTF-8"; L.open("w");
function key(c){ return (c&&c.typename=="CMYKColor")?[Math.round(c.cyan),Math.round(c.magenta),Math.round(c.yellow),Math.round(c.black)].join(","):null; }
function gb(it){ return it.geometricBounds; } function H(it){ var b=gb(it); return b[1]-b[3]; } function W(it){ var b=gb(it); return b[2]-b[0]; }
var md=app.open(new File(D+"메인비주얼_CMYK.ai")), M={}, ML=[];
function addM(c){ var k=key(c); if(k&&!(k in M)){ M[k]=1; ML.push(k.split(",")); } }
for(var i=0;i<md.pathItems.length;i++){ var p=md.pathItems[i]; if(p.filled) addM(p.fillColor); if(p.stroked) addM(p.strokeColor); }
for(var t=0;t<md.textFrames.length;t++){ var tr=md.textFrames[t].textRanges; for(var r=0;r<tr.length;r++) addM(tr[r].characterAttributes.fillColor); }
L.writeln("메인 색 "+ML.length+"개");
var mLogo=md.layers[0].pageItems[md.layers[0].pageItems.length-1]; // 아래에서 다시 찾음
function findLogo(d){ var out=[]; function hasSpot(g){ for(var j=0;j<g.pathItems.length;j++) if(g.pathItems[j].filled&&g.pathItems[j].fillColor.typename=="SpotColor") return true; for(var j=0;j<g.compoundPathItems.length;j++){ var cp=g.compoundPathItems[j]; if(cp.pathItems.length&&cp.pathItems[0].filled&&cp.pathItems[0].fillColor.typename=="SpotColor") return true; } for(var j=0;j<g.groupItems.length;j++) if(hasSpot(g.groupItems[j])) return true; return false; }
 var Y=d.layers[0]; for(var k=0;k<Y.pageItems.length;k++){ var g=Y.pageItems[k]; if(g.typename=="GroupItem"&&!g.clipped&&hasSpot(g)&&W(g)/H(g)>4) out.push(g); } return out; }
var ML0=findLogo(md); if(ML0.length!=1) throw "메인 로고 "+ML0.length; var mRow=ML0[0], mGov=null, mKei=null;
for(var j=0;j<mRow.groupItems.length;j++){ var g=mRow.groupItems[j]; if(findSpotIn(g)) mGov=g; else mKei=g; }
function findSpotIn(g){ var r=false; for(var j=0;j<g.pathItems.length;j++) if(g.pathItems[j].filled&&g.pathItems[j].fillColor.typename=="SpotColor") r=true; for(var j=0;j<g.groupItems.length;j++) if(findSpotIn(g.groupItems[j])) r=true; for(var j=0;j<g.compoundPathItems.length;j++){ var cp=g.compoundPathItems[j]; if(cp.pathItems.length&&cp.pathItems[0].filled&&cp.pathItems[0].fillColor.typename=="SpotColor") r=true; } return r; }
L.writeln("메인 로고 줄 "+(W(mRow)/MM).toFixed(1)+"x"+(H(mRow)/MM).toFixed(1)+" 기후부 "+(H(mGov)/MM).toFixed(1)+" KEITI "+(H(mKei)/MM).toFixed(1));
function place(src,d,ref,s,ax,ay,mode){ var n=src.duplicate(d.layers[0],ElementPlacement.PLACEATBEGINNING); n.move(ref,ElementPlacement.PLACEBEFORE); n.resize(s*100,s*100,true,true,true,true,s*100); var b=gb(n);
 if(mode=="lt") n.translate(ax-b[0],ay-b[1]); else if(mode=="rt") n.translate(ax-b[2],ay-b[1]); else n.translate(ax-(b[0]+b[2])/2,ay-(b[1]+b[3])/2); return n; }
for(var q=0;q<F.length;q++){ var d=app.open(new File(D+F[q]+".ai")), cnt={}, n=0;
 function rm(c){ var k=key(c); if(!k||(k in M)) return null; var o=k.split(","), best=null, bd=1e9; for(var i=0;i<ML.length;i++){ var s=0; for(var z=0;z<4;z++) s+=Math.abs(o[z]-ML[i][z]); if(s<bd){bd=s;best=ML[i];} } if(bd>15) return null; var nc=new CMYKColor(); nc.cyan=+best[0]; nc.magenta=+best[1]; nc.yellow=+best[2]; nc.black=+best[3]; var lab=k+"→"+best.join(","); cnt[lab]=(cnt[lab]||0)+1; n++; return nc; }
 for(var i=0;i<d.pathItems.length;i++){ var p=d.pathItems[i], c; if(p.filled&&(c=rm(p.fillColor))) p.fillColor=c; if(p.stroked&&(c=rm(p.strokeColor))) p.strokeColor=c; }
 for(var t=0;t<d.textFrames.length;t++){ var tr=d.textFrames[t].textRanges; for(var r=0;r<tr.length;r++){ var c=rm(tr[r].characterAttributes.fillColor); if(c) tr[r].characterAttributes.fillColor=c; } }
 L.writeln("=== "+F[q]+" 색 바꿈 "+n); for(var k in cnt) L.writeln("  "+k+" x"+cnt[k]);
 var lg=findLogo(d); for(var g=0;g<lg.length;g++){ var G=lg[g], gov=null, kei=null; for(var j=0;j<G.groupItems.length;j++){ if(G.groupItems[j].parent!==G) continue; if(findSpotIn(G.groupItems[j])) gov=G.groupItems[j]; else kei=G.groupItems[j]; }
  var ob=gb(G);
  if(gov&&kei&&G.pageItems.length==2){ var s=H(gov)/H(mGov), gap=gb(kei)[0]-gb(gov)[2];
    if(gap>3*H(gov)){ var a=place(mGov,d,G,s,gb(gov)[0],gb(gov)[1],"lt"); var b2=place(mKei,d,G,s,gb(kei)[2],gb(a)[1],"rt"); L.writeln("  로고 따로: 기후부 "+(H(gov)/MM).toFixed(2)+"mm 배율 "+(s*100).toFixed(1)+"% KEITI 오른쪽 끝 맞춤"); }
    else { var a=place(mRow,d,G,s,(ob[0]+ob[2])/2,(gb(gov)[1]+gb(gov)[3])/2,"c"); L.writeln("  로고 줄(가운데): 예전 "+(W(G)/MM).toFixed(2)+"x"+(H(G)/MM).toFixed(2)+" → "+(W(a)/MM).toFixed(2)+"x"+(H(a)/MM).toFixed(2)); } }
  else { var s=H(G)/H(mRow), a=place(mRow,d,G,s,(ob[0]+ob[2])/2,(ob[1]+ob[3])/2,"c"); L.writeln("  로고 줄(풀린 묶음, 가운데): 예전 "+(W(G)/MM).toFixed(1)+"x"+(H(G)/MM).toFixed(1)+" → "+(W(a)/MM).toFixed(1)+"x"+(H(a)/MM).toFixed(1)); }
  G.remove(); }
 L.writeln("  로고 교체 "+lg.length+"곳");
 var so=new IllustratorSaveOptions(); so.pdfCompatible=true; d.saveAs(new File(D+"new_"+F[q]+".ai"),so);
 var r=null; for(var a=0;a<d.artboards.length;a++){ var ar=d.artboards[a].artboardRect; r=r?[Math.min(r[0],ar[0]),Math.max(r[1],ar[1]),Math.max(r[2],ar[2]),Math.min(r[3],ar[3])]:[ar[0],ar[1],ar[2],ar[3]]; }
 var o=new ImageCaptureOptions(); o.resolution=Math.min(2400,5000/(r[2]-r[0])*72); o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(D+"pv_new_"+F[q]+".png"),r,o); d.close(SaveOptions.DONOTSAVECHANGES);
 var d0=app.open(new File(D+F[q]+".ai")); d0.imageCapture(new File(D+"pv_old_"+F[q]+".png"),r,o); d0.close(SaveOptions.DONOTSAVECHANGES); }
md.close(SaveOptions.DONOTSAVECHANGES); L.close();
