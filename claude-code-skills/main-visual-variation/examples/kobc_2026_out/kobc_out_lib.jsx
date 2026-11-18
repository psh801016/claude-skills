// KOBC 출력(_출) 공용: 판(클립) 찾기, 판 안에서 벡터로 남길 것(글자·로고·여유표시) 판정
var MM=72/25.4;
var PANELS={
 "등록데스크_발주":[{k:"백월",w:720,h:264,l:239,t:351,ppi:72},{k:"앞판",w:720,h:125,l:25,t:-32,ppi:72},{k:"옆가림막",w:120,h:125,l:817.1,t:-32,ppi:150},{k:"날개",w:70,h:264,l:74.5,t:351,ppi:150}],
 "콘솔가림막_목공_발주":[{k:"가림막",w:740,h:120,l:-760.4,t:-335.6,ppi:72},{k:"옆마감",w:120,h:120,l:19.6,t:-335.6,ppi:150}]};
var KEEPNAME={"로고":1,"세로 타이틀":1};
function clipPathOf(g){ for (var j=0;j<g.pageItems.length;j++) if (g.pageItems[j].clipping) return g.pageItems[j]; return null; }
function findPanels(d,spec){ var out=[];
  function walk(c){ var n=0; try{ n=c.pageItems.length; }catch(e){ return; } for (var i=0;i<n;i++){ var it; try{ it=c.pageItems[i]; if (it.typename!="GroupItem") continue; }catch(e){ continue; }
    var cp=null,b=null; try{ if (it.clipped){ cp=clipPathOf(it); if (cp) b=cp.geometricBounds; } }catch(e){ cp=null; }
    if (cp&&b){ {
      for (var s=0;s<spec.length;s++){ var p=spec[s]; if (Math.abs((b[2]-b[0])/MM-p.w)<0.5&&Math.abs((b[1]-b[3])/MM-p.h)<0.5&&Math.abs(b[0]/MM-p.l)<0.5&&Math.abs(b[1]/MM-p.t)<0.5){ out.push({g:it,cp:cp,b:b,p:p}); } } } }
    walk(it); } }
  for (var l=0;l<d.layers.length;l++) walk(d.layers[l]); return out; }
function hasText(it){ try{ if (it.typename=="TextFrame") return true; if (it.typename!="GroupItem") return false; var n=it.pageItems.length; }catch(e){ return false; } for (var j=0;j<n;j++){ var c=null; try{ c=it.pageItems[j]; }catch(e){ continue; } if (hasText(c)) return true; } return false; }
function isKeep(it){ if (it.typename=="PathItem"){ if (it.clipping) return "clip"; if (it.stroked&&!it.filled) return "mark"; }
  if (KEEPNAME[it.name]) return "logo"; if (hasText(it)) return "text"; return null; }
function isPanel(it,pan){ for (var i=0;i<pan.length;i++) if (pan[i].g===it) return true; return false; }
function containsPanel(it,pan){ if (it.typename!="GroupItem") return false; for (var j=0;j<it.pageItems.length;j++){ var c=it.pageItems[j]; if (isPanel(c,pan)||containsPanel(c,pan)) return true; } return false; }
function readDir(){ var cf=new File("C:/mvv/out/hs_dir.txt"); cf.open("r"); var s=cf.read().replace(/[\r\n]/g,""); cf.close(); return s; }
