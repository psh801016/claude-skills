app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 메인비주얼·토양 원본 3개의 채움색 목록(면적 합)과 로고 후보(작은 묶음). 사본만 연다.
var MM=72/25.4, D="C:/mvv/tmp/soil_fix/", F=["메인비주얼_CMYK","(토양의날)메인비주얼","포토존","등록데스크","무대디자인"], L=new File(D+"color_probe.txt"); L.encoding="UTF-8"; L.open("w");
function cs(c){ if(!c) return "-"; var t=c.typename; if(t=="CMYKColor") return "C"+Math.round(c.cyan)+"M"+Math.round(c.magenta)+"Y"+Math.round(c.yellow)+"K"+Math.round(c.black); if(t=="RGBColor") return "R"+Math.round(c.red)+"G"+Math.round(c.green)+"B"+Math.round(c.blue); if(t=="SpotColor") return "SPOT:"+c.spot.name+"/"+cs(c.spot.color); if(t=="GradientColor") return "GRAD:"+c.gradient.name; if(t=="GrayColor") return "GRAY"+Math.round(c.gray); return t; }
for(var q=0;q<F.length;q++){ var d=app.open(new File(D+F[q]+".ai")), H={}, keys=[];
 L.writeln("=== "+F[q]+" 색공간="+d.documentColorSpace+" 대지="+d.artboards.length+" 경로="+d.pathItems.length+" 글자="+d.textFrames.length+" 그림="+d.rasterItems.length+" 링크="+d.placedItems.length);
 for(var a=0;a<d.artboards.length;a++){ var r=d.artboards[a].artboardRect; L.writeln(" 대지 "+d.artboards[a].name+" "+((r[2]-r[0])/MM).toFixed(1)+"x"+((r[1]-r[3])/MM).toFixed(1)); }
 for(var i=0;i<d.pathItems.length;i++){ var p=d.pathItems[i]; if(!p.filled||p.clipping) continue; var k=cs(p.fillColor), ar=Math.abs(p.area)/MM/MM; if(!(k in H)){ H[k]=[0,0]; keys.push(k);} H[k][0]+=ar; H[k][1]++; }
 keys.sort(function(a,b){ return H[b][0]-H[a][0]; }); for(var i=0;i<Math.min(14,keys.length);i++) L.writeln("  색 "+keys[i]+" 면적="+H[keys[i]][0].toFixed(0)+" 개수="+H[keys[i]][1]);
 for(var t=0;t<d.textFrames.length;t++){ var tf=d.textFrames[t]; L.writeln("  글 '"+tf.contents.replace(/[\r\n]+/g,"/").substr(0,30)+"' "+cs(tf.textRange.characterAttributes.fillColor)+" "+tf.textRange.characterAttributes.textFont.name); }
 d.close(SaveOptions.DONOTSAVECHANGES); }
L.close();
