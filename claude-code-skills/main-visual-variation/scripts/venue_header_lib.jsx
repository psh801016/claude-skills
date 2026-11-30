app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM=72/25.4, W="C:/mvv/tmp/cyber/";
function g(it){ var b=it.geometricBounds; return {l:b[0]/MM,t:-b[1]/MM,w:(b[2]-b[0])/MM,h:(b[1]-b[3])/MM}; }
function mv(it,dx,dy){ it.translate(dx*MM,-dy*MM); }
function abi(d,name){ for(var a=0;a<d.artboards.length;a++) if(d.artboards[a].name==name) return a; return -1; }
function abR(d,a){ var r=d.artboards[a].artboardRect; return {l:r[0]/MM,t:-r[1]/MM,w:(r[2]-r[0])/MM,h:(r[1]-r[3])/MM}; }
function findTF(d,pred){ for(var k=0;k<d.textFrames.length;k++) if(pred(d.textFrames[k])) return d.textFrames[k]; return null; }
// 맨 위 제목: 있으면 고치고 없으면 라벨 글꼴 2배로 새로
function header(d,text,labelSize){ var Y=d.layers[0], h=findTF(d,function(t){ return t.parent==Y && t.contents.indexOf("\r")<0 && t.textRange.characterAttributes.size>=labelSize*1.8; });
  if(h){ h.contents=text; return "제목 고침"; }
  var U=null; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.parent!=Y) continue; var b=(it.typename=="GroupItem"&&it.clipped)?it.pageItems[0].geometricBounds:it.geometricBounds; if(!U) U=b.slice(); else {U[0]=Math.min(U[0],b[0]);U[1]=Math.max(U[1],b[1]);} }
  var t=Y.textFrames.add(); t.contents=text; t.textRange.characterAttributes.textFont=app.textFonts.getByName("GmarketSansMedium"); t.textRange.characterAttributes.size=labelSize*2.03;
  var b=t.geometricBounds; t.translate(U[0]-b[0], (U[1]+labelSize*1.2)-b[3]); return "제목 새로"; }
function capture(d,path,maxpx){ var Y=d.layers[0], V=null; for(var a=0;a<d.artboards.length;a++){ var b=d.artboards[a].artboardRect; if(!V) V=b.slice(); else {V[0]=Math.min(V[0],b[0]);V[1]=Math.max(V[1],b[1]);V[2]=Math.max(V[2],b[2]);V[3]=Math.min(V[3],b[3]);} }
  for(var k=0;k<Y.textFrames.length;k++){ var t=Y.textFrames[k]; if(t.parent!=Y) continue; var b=t.geometricBounds; V[0]=Math.min(V[0],b[0]);V[1]=Math.max(V[1],b[1]);V[2]=Math.max(V[2],b[2]);V[3]=Math.min(V[3],b[3]); }
  var m=0.04*Math.max(V[2]-V[0],V[1]-V[3]); V=[V[0]-m,V[1]+m,V[2]+m,V[3]-m];
  var o=new ImageCaptureOptions(); o.resolution=Math.max(72,Math.min(2400,maxpx/(V[2]-V[0])*72)); o.antiAliasing=true; o.transparency=false; d.imageCapture(new File(path),V,o); }
