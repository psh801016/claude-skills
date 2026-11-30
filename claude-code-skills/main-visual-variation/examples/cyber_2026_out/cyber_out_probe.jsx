app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 환황해 원본 3개 구조(대지·판·판 안 항목·라벨·여유표시·글자) — 출력(_출) 준비용. 저장 안 함.
var MM=72/25.4, R="C:/mvv/tmp/cyber_out/", L=new File("C:/mvv/tmp/cyber_out/probe.txt"); Folder("C:/mvv/tmp/hwh_out").create(); L.encoding="UTF-8"; L.open("w");
function gb(it){ return it.geometricBounds; } function W(b){ return (b[2]-b[0])/MM; } function H(b){ return (b[1]-b[3])/MM; }
function f(b){ return "L"+(b[0]/MM).toFixed(1)+" T"+(b[1]/MM).toFixed(1)+" "+W(b).toFixed(1)+"x"+H(b).toFixed(1); }
function clipOf(g){ for(var j=0;j<g.pageItems.length;j++) if(g.pageItems[j].clipping) return g.pageItems[j]; return null; }
var FS=["SETEC_등록데스크_3m","SETEC_포토존3m","엘타워_등록데스크","엘타워_무대백월","엘타워_콘솔가림막","엘타워_포토존5m","SETEC_팀부스"];
for(var q=0;q<FS.length;q++){ var d=null, op=false;
 for(var i=0;i<app.documents.length;i++){ var x=app.documents[i]; if(x.name==FS[q]+".ai"&&x.fullName.fsName.indexOf("cyber_out")>=0) d=x; }
 try{ if(d&&!d.saved){ L.writeln("SKIP "+FS[q]+" 열린 문서 미저장"); continue; } if(!d){ d=app.open(new File(R+FS[q]+".ai")); op=true; }
  L.writeln("=== "+FS[q]+" 색="+d.documentColorSpace+" 래스터효과="+d.rasterEffectSettings.resolution+" 글자="+d.textFrames.length+" 그림="+d.rasterItems.length+" 링크="+d.placedItems.length+" 레이어="+d.layers.length);
  for(var a=0;a<d.artboards.length;a++){ var r=d.artboards[a].artboardRect; L.writeln(" 대지 "+d.artboards[a].name+" "+f(r)); }
  for(var l=0;l<d.layers.length;l++){ var Y=d.layers[l]; L.writeln(" 레이어 "+Y.name+" 항목="+Y.pageItems.length+" 숨김="+(!Y.visible)+" 잠금="+Y.locked);
   for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k], b=gb(it), s=" ["+k+"] "+it.typename+" '"+it.name+"' "+f(b);
    if(it.typename=="TextFrame") s+=" 글:"+it.contents.replace(/[\r\n]+/g," / ").substr(0,60);
    if(it.typename=="GroupItem"&&it.clipped&&clipOf(it)){ var c=gb(clipOf(it)); s+=" 클립 "+f(c)+" 자식="+it.pageItems.length; L.writeln(s);
      for(var j=0;j<it.pageItems.length;j++){ var ch=it.pageItems[j], cb=gb(ch), ar=W(cb)*H(cb)/(W(c)*H(c));
        L.writeln("    - "+ch.typename+" '"+ch.name+"' "+f(cb)+" 면적비="+ar.toFixed(2)+(ch.clipping?" CLIP":"")+" op="+ch.opacity+" bm="+ch.blendingMode+(ch.typename=="GroupItem"?" 자식="+ch.pageItems.length+(ch.clipped?" clipped":""):"")+(ch.typename=="TextFrame"?" 글:"+ch.contents.substr(0,30):"")); }
      continue; }
    L.writeln(s); } }
  if(op) d.close(SaveOptions.DONOTSAVECHANGES); }catch(e){ L.writeln("ERR "+FS[q]+" "+e+" "+e.line); try{ if(op) d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} } }
L.close();
