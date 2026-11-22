app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 환황해 콘솔가림막 = 회사 콘솔(KOBC 콘솔가림막_목공_발주: MEC&WIP 로고 + 어두운 무늬) 7400x1200 + 옆마감 1200x1200 2ea. KOBC 행사 로고(BMFW) 뺌.
var D="C:/mvv/tmp/hwh_wood", MM=72/25.4, L=new File(D+"/kc.txt"); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; } function w(it){ var b=gb(it); return b[2]-b[0]; } function h(it){ var b=gb(it); return b[1]-b[3]; }
function rect(p,Lx,T,W,H){ p.setEntirePath([[Lx,T],[Lx+W,T],[Lx+W,T-H],[Lx,T-H]]); }
function resizePanel(cg,Lx,T,W0,H0,W,H){ for(var j=0;j<cg.pageItems.length;j++){ var c=cg.pageItems[j]; if(Math.abs(w(c)-W0*MM)<0.5*MM&&Math.abs(h(c)-H0*MM)<0.5*MM) rect(c,Lx*MM,T*MM,W*MM,H*MM); } }
try{
 var d=app.open(new File(D+"/콘솔가림막.ai")), Y=d.layers[0];
 var front=null, side=null; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.typename=="GroupItem"&&Math.abs(w(it)-720*MM)<0.5*MM) front=it; if(it.typename=="GroupItem"&&it.clipped&&Math.abs(w(it)-120*MM)<0.5*MM) side=it; }
 // BMFW(앞판 오른쪽 작은 로고) 지움
 var cg=null; for(var j=front.pageItems.length-1;j>=0;j--){ var c=front.pageItems[j]; if(c.clipped) cg=c; else if(gb(c)[0]>-200*MM) { c.remove(); L.writeln("BMFW 지움"); } }
 resizePanel(cg,-770.4,-325.6,720,142,740,120);
 side.translate(20*MM,0); resizePanel(side,-0.4,-325.6,120,142,120,120);
 for(var t=0;t<d.textFrames.length;t++){ var tf=d.textFrames[t];
   for(var p=0;p<tf.paragraphs.length;p++){ var pr=tf.paragraphs[p];
     if(pr.contents=="7200x1420mm"){ pr.characters[2].contents="4"; pr.characters[6].contents="2"; pr.characters[7].contents="0"; }
     else if(pr.contents=="1200x1420mm"){ pr.characters[6].contents="2"; pr.characters[7].contents="0"; } }
   if(/옆마감/.test(tf.contents)) tf.translate(20*MM,0); }
 var r=d.artboards[0].artboardRect; d.artboards[0].artboardRect=[r[0],r[1],r[2]+20*MM,r[3]+22*MM]; d.artboards[0].name="시트";
 d.artboards.add([-770.4*MM,-325.6*MM,-30.4*MM,-445.6*MM]).name="콘솔가림막"; d.artboards.add([-0.4*MM,-325.6*MM,119.6*MM,-445.6*MM]).name="콘솔_옆판";
 var chk=[]; for(var t=0;t<d.textFrames.length;t++) chk.push(d.textFrames[t].contents.replace(/[\r\n]+/g,"|"));
 L.writeln("앞판 "+(w(cg)/MM).toFixed(1)+"x"+(h(cg)/MM).toFixed(1)+" 옆 "+(w(side)/MM).toFixed(1)+"x"+(h(side)/MM).toFixed(1)+" | "+chk.join(" / "));
 d.save(); L.writeln("SAVED");
}catch(e){ L.writeln("ERR "+e+" "+e.line); }
L.close();
