// 출력 1단계(렌더용 사본): 판 밖 개체·판 안 글자/로고/여유표시를 숨기고 PDF 호환 저장 + 판 위치 tsv(페이지 pt)
#include "C:/mvv/jsx/kobc_out_lib.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var dir=readDir(), LOG=new File(dir+"/_out1.txt"); LOG.encoding="UTF-8"; LOG.open("w");
for (var nm in PANELS){ try{ var d=app.open(new File(dir+"/"+nm+".ai")), pan=findPanels(d,PANELS[nm]);
  if (pan.length!=PANELS[nm].length) throw new Error("판 "+pan.length+"/"+PANELS[nm].length);
  var hid=0, kept=[];
  function hide(c){ for (var i=0;i<c.pageItems.length;i++){ var it=c.pageItems[i];
      if (isPanel(it,pan)){ for (var j=0;j<it.pageItems.length;j++){ var ch=it.pageItems[j], k=isKeep(ch); if (k&&k!="clip"){ try{ ch.hidden=true; }catch(e){ LOG.writeln("판안 숨김 실패 "+ch.typename+" "+e.message); } hid++; kept.push(k+":"+(ch.name||ch.typename)); } } }
      else if (containsPanel(it,pan)) hide(it); else { try{ it.hidden=true; hid++; }catch(e){ LOG.writeln("숨김 실패 "+it.typename+" "+it.name+" "+e.message); } } } }
  for (var l=0;l<d.layers.length;l++) hide(d.layers[l]);
  var ab=d.artboards[0].artboardRect, T=new File(dir+"/"+nm+"_pos.tsv"); T.encoding="UTF-8"; T.open("w");
  T.writeln("AB\t"+(ab[2]-ab[0])+"\t"+(ab[1]-ab[3]));
  for (var i=0;i<pan.length;i++){ var b=pan[i].b; T.writeln(pan[i].p.k+"\t"+pan[i].p.ppi+"\t"+(b[0]-ab[0])+"\t"+(ab[1]-b[1])+"\t"+(b[2]-ab[0])+"\t"+(ab[1]-b[3])); }
  T.close();
  var so=new IllustratorSaveOptions(); so.pdfCompatible=true; d.saveAs(new File(dir+"/r_"+nm+".ai"), so); d.close(SaveOptions.DONOTSAVECHANGES);
  LOG.writeln(nm+" 판="+pan.length+" 숨김="+hid+" 판안남김="+kept.join(", "));
 }catch(e){ LOG.writeln("ERR "+nm+" "+e.message+" "+e.line); try{ d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} } }
LOG.close();
