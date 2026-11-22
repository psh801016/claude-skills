// 2026-11-19 ASURA님 "환황해 엠블럼 들어가는 거 이걸로 다 고쳐": 옛 엠블럼(벡터 고리 + 162px 지구본 그림, 391개 묶음)을
// 공식상표등록 엠블럼(벡터)으로 바꾼다. 원 크기·중심 그대로. 대상 파일은 C:/mvv/out/hwh_emb_targets.txt (한 줄 한 파일).
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM=72/25.4, ROOT="X:/[08.31. 17시] 제11회 환황해 포럼 행사 대행 용역/";
var L=new File("C:/mvv/out/hwh_embswap.txt"); L.encoding="UTF-8"; L.open("a");
var tf=new File("C:/mvv/out/hwh_emb_targets.txt"); tf.encoding="UTF-8"; tf.open("r"); var T=tf.read().split(/\r?\n/); tf.close();
function W(g){return g[2]-g[0];} function H(g){return g[1]-g[3];}
var e=app.open(new File(ROOT+"엠블럼(공식상표등록).ai")); var SRC=e.layers[0].pageItems[0]; var sg=SRC.geometricBounds;
for (var k=0;k<T.length;k++){ if(!T[k]) continue; var d=null;
 try{ d=app.open(new File(ROOT+T[k])); var Es=[], done=0;
  for (var i=0;i<d.rasterItems.length;i++){ var g=d.rasterItems[i]; for (var lv=0; lv<6 && g.parent.typename=="GroupItem"; lv++){ g=g.parent; if (g.pageItems.length>=300 && g.pageItems.length<=500){ var dup=false; for (var q=0;q<Es.length;q++) if (Es[q]==g) dup=true; if(!dup) Es.push(g); break; } } }
  for (var j=0;j<Es.length;j++){ var E=Es[j], best=null, bw=0;
    for (var c=0;c<E.pageItems.length;c++){ var b=E.pageItems[c].geometricBounds; if (Math.abs(W(b)-H(b))<W(b)*0.05 && H(b)>bw){bw=H(b);best=b;} }
    if(!best){ L.writeln("  원 못찾음 "+j); continue; }
    var cx=(best[0]+best[2])/2, cy=(best[1]+best[3])/2, lay=E.layer, lk=lay.locked; lay.locked=false;
    app.activeDocument=d; var N=SRC.duplicate(d.layers[0], ElementPlacement.PLACEATEND); N.move(E, ElementPlacement.PLACEBEFORE);
    var s=bw/W(sg)*100; N.resize(s,s); var nb=N.geometricBounds; N.position=[cx-W(nb)/2, cy+H(nb)/2]; nb=N.geometricBounds;
    L.writeln("  "+j+" 원 "+Math.round(bw/MM*10)+"mm 중심 "+Math.round(cx)+","+Math.round(cy)+" → 새 "+Math.round(W(nb)/MM*10)+"x"+Math.round(H(nb)/MM*10)+" 중심 "+Math.round((nb[0]+nb[2])/2)+","+Math.round((nb[1]+nb[3])/2));
    E.remove(); lay.locked=lk; done++; }
  d.save(); L.writeln(T[k]+" 교체 "+done+"/"+Es.length+" SAVED"); d.close(SaveOptions.DONOTSAVECHANGES);
 }catch(x){ L.writeln("ERR "+T[k]+" "+x.message+" line "+x.line); try{ if(d) d.close(SaveOptions.DONOTSAVECHANGES);}catch(y){} } }
e.close(SaveOptions.DONOTSAVECHANGES); L.close();
