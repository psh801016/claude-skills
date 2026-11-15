// 참고 발주 실측 도구 — 남(디자인팀·이전 행사)의 발주 .ai **사본** 폴더를 열어 대지(판)별 글자 위치(%)·크기(pt)·색(CMYK)·자간·투명도, 큰 요소(워드마크·로고·사진) 위치, 시트 라벨(Paperlogy 7)을 기록한다. 읽기만(저장 안 함).
// 배경: 2026-11-12 사용자 "발주용 만들 때 디자인팀 발주처럼 — 텍스트 위치·색상·사이즈". 입력 C:/mvv/out/hs_dir.txt 1줄 = 사본 폴더. 결과 <폴더>/_measure.txt. 원본 폴더를 직접 넣지 말고 사본을 만든 뒤 쓴다.
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var cf=new File("C:/mvv/out/hs_dir.txt"); cf.open("r"); var dir=cf.read().replace(/[\r\n]/g,""); cf.close();
var MM=72/25.4, out=[], fs=new Folder(dir).getFiles("*.ai");
function col(c){ if(!c) return "none"; var t=c.typename; if(t=="CMYKColor") return "C"+Math.round(c.cyan)+"M"+Math.round(c.magenta)+"Y"+Math.round(c.yellow)+"K"+Math.round(c.black);
  if(t=="RGBColor") return "R"+Math.round(c.red)+"G"+Math.round(c.green)+"B"+Math.round(c.blue); if(t=="SpotColor") return "spot:"+c.spot.name+"("+col(c.spot.color)+")"+Math.round(c.tint);
  if(t=="GradientColor") { var g=c.gradient, s=[]; for (var i=0;i<g.gradientStops.length;i++) s.push(col(g.gradientStops[i].color)); return "grad["+s.join(">")+"]"; } if(t=="GrayColor") return "K"+Math.round(c.gray); return t; }
function opa(it){ var o=1, p=it; try{ while(p && p.typename!="Layer" && p.typename!="Document"){ if (p.opacity!=undefined) o*=p.opacity/100; p=p.parent; } }catch(e){} return Math.round(o*100); }
function inAB(b,r){ var cx=(b[0]+b[2])/2, cy=(b[1]+b[3])/2; return cx>=r[0]&&cx<=r[2]&&cy<=r[1]&&cy>=r[3]; }
for (var fi=0; fi<fs.length; fi++){ var d=app.open(fs[fi]), fname=decodeURI(fs[fi].name); var scale=(fname.indexOf("포디움")>=0)?1:10;
  out.push("===== "+fname+" scale=1/"+scale);
  for (var a=0;a<d.artboards.length;a++){ var r=d.artboards[a].artboardRect, W=r[2]-r[0], H=r[1]-r[3], nm=d.artboards[a].name;
    out.push("## AB '"+nm+"' "+(W/MM*scale).toFixed(0)+"x"+(H/MM*scale).toFixed(0)+"mm(real)");
    if (nm=="00"||nm.indexOf("아트보드")==0&&a==d.artboards.length-1) { // 시트 라벨
      for (var i=0;i<d.textFrames.length;i++){ var t=d.textFrames[i]; var fn=""; try{fn=t.textRange.characterAttributes.textFont.name;}catch(e){} if (fn.indexOf("Paperlogy-7")<0) continue; var b=t.geometricBounds;
        out.push("  LABEL '"+t.contents.replace(/[\r\n]+/g," / ").substr(0,60)+"' pt="+t.textRange.characterAttributes.size.toFixed(1)+" h="+((b[1]-b[3])/MM).toFixed(1)+"mm(sheet) col="+col(t.textRange.characterAttributes.fillColor)+" x="+((b[0]-r[0])/MM).toFixed(0)+" y="+((r[1]-b[1])/MM).toFixed(0)+" just="+t.textRange.paragraphAttributes.justification); }
      continue; }
    for (var i=0;i<d.textFrames.length;i++){ var t=d.textFrames[i], b=t.geometricBounds; if (!inAB(b,r)) continue; var ca=t.textRange.characterAttributes, fn=""; try{fn=ca.textFont.name;}catch(e){}
      if (fn.indexOf("Paperlogy-7")>=0) continue;
      var capmm=ca.size/MM*scale*0.72; // 대략 대문자 높이
      out.push("  T '"+t.contents.replace(/[\r\n]+/g," / ").substr(0,50)+"' "+fn+" "+ca.size.toFixed(1)+"pt(~"+(ca.size/MM*scale).toFixed(0)+"mm em) track="+ca.tracking+" col="+col(ca.fillColor)+" op="+opa(t)
        +" | cx="+(((b[0]+b[2])/2-r[0])/W*100).toFixed(1)+"% top="+((r[1]-b[1])/H*100).toFixed(1)+"% w="+((b[2]-b[0])/W*100).toFixed(1)+"% h="+((b[1]-b[3])/H*100).toFixed(1)+"% just="+String(t.textRange.paragraphAttributes.justification).replace("Justification.","")); }
    for (var l=0;l<d.layers.length;l++){ var L=d.layers[l]; for (var i=0;i<L.pageItems.length;i++){ var it=L.pageItems[i], b=it.visibleBounds; if (!inAB(b,r)) continue; if (it.typename=="TextFrame") continue;
        var w=(b[2]-b[0])/W, h=(b[1]-b[3])/H; if (w<0.08 && h<0.08) continue;
        var extra=""; if (it.typename=="GroupItem") extra=" n="+it.pageItems.length+(it.clipped?" clip":""); if (it.typename=="PathItem" && it.filled) extra=" fill="+col(it.fillColor);
        out.push("  E["+L.name+"] "+it.typename+" '"+it.name+"'"+extra+" op="+opa(it)+" | cx="+(((b[0]+b[2])/2-r[0])/W*100).toFixed(1)+"% top="+((r[1]-b[1])/H*100).toFixed(1)+"% bot="+((r[1]-b[3])/H*100).toFixed(1)+"% w="+(w*100).toFixed(1)+"% h="+(h*100).toFixed(1)+"%"); } } }
  d.close(SaveOptions.DONOTSAVECHANGES); }
var f=new File(dir+"/_measure.txt"); f.encoding="UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
