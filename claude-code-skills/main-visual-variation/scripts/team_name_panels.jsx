// 사이버전 SETEC 팀부스: 기둥 28면·울타리 5장 팀명 대지 만들기 (2026-11-24)
#include "C:/mvv/jsx/cyber_data.jsx"
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var MM=72/25.4, W="C:/mvv/tmp/cyber/", L=new File(W+"team_log.txt"); L.encoding="UTF-8"; L.open("w");
function lg(s){ L.writeln(s); }
var d=app.open(new File(W+"SETEC_팀부스.ai")); var Y=d.layers[0];
function abRect(i){ return d.artboards[i].artboardRect; } // [L,T,R,B] pt
function inside(it,r,pad){ var b=it.geometricBounds, cx=(b[0]+b[2])/2, cy=(b[1]+b[3])/2, p=pad*MM; return cx>r[0]-p&&cx<r[2]+p&&cy<r[1]+p&&cy>r[3]-p; }
function itemsIn(r){ var a=[]; for(var k=0;k<Y.pageItems.length;k++){ var it=Y.pageItems[k]; if(it.parent==Y && inside(it,r,5)) a.push(it);} return a; }
function findLabel(s){ for(var k=0;k<d.textFrames.length;k++){ var t=d.textFrames[k]; if(t.contents.indexOf(s)==0) return t; } return null; }
function findLabel2(a,b){ for(var k=0;k<d.textFrames.length;k++){ var t=d.textFrames[k]; if(t.contents.indexOf(a)==0 && t.contents.indexOf(b)>0) return t; } return null; }
function teamTF(it){ if(it.typename=="TextFrame"){ return (it.textRange.characterAttributes.textFont.name.indexOf("SEBANG")==0 && it.contents!="TEAM NAME")?it:null; }
  if(it.typename=="GroupItem") for(var k=0;k<it.pageItems.length;k++){ var r=teamTF(it.pageItems[k]); if(r) return r; } return null; }
// 줄 나누기: 띄어쓰기 있으면 단어, 없으면 글자(영숫자 묶음 유지)
function toks(s){ if(s.indexOf(" ")>=0) return {t:s.split(" "),j:" "}; var a=[],cur="";
  for(var i=0;i<s.length;i++){ var c=s.charAt(i); if(/[A-Za-z0-9+]/.test(c)){cur+=c;} else { if(cur){a.push(cur);cur="";} a.push(c);} } if(cur)a.push(cur); return {t:a,j:""}; }
function wt(s){ var w=0; for(var i=0;i<s.length;i++){ var c=s.charCodeAt(i); w+= (c>=0xAC00&&c<=0xD7A3)?1:(c<128?0.6:0.8);} return w; }
function part(T,n){ var t=T.t,m=t.length,INF=1e9; // dp[i][k]: 앞 i개를 k줄로, 최대 줄 무게 최소
  var dp=[],bk=[]; for(var i=0;i<=m;i++){dp[i]=[];bk[i]=[]; for(var k=0;k<=n;k++) dp[i][k]=INF;} dp[0][0]=0;
  for(var i=1;i<=m;i++) for(var k=1;k<=n;k++) for(var j=k-1;j<i;j++){ if(dp[j][k-1]>=INF) continue; var v=Math.max(dp[j][k-1],wt(t.slice(j,i).join(T.j))); if(v<dp[i][k]){dp[i][k]=v;bk[i][k]=j;} }
  var lines=[],i=m; for(var k=n;k>0;k--){ var j=bk[i][k]; lines.unshift(t.slice(j,i).join(T.j)); i=j; } return lines; }
function fit(tf,name,maxW,maxH,base){ var T=toks(name);
  for(var s=base;s>=base*0.45;s*=0.95){ for(var n=1;n<=Math.min(6,T.t.length);n++){ tf.contents=part(T,n).join("\r"); tf.textRange.characterAttributes.size=s;
      tf.textRange.paragraphAttributes.justification=Justification.CENTER; var b=tf.geometricBounds, w=(b[2]-b[0])/MM, h=(b[1]-b[3])/MM;
      if(w<=maxW&&h<=maxH) return n+"줄 "+s.toFixed(1)+"pt "+w.toFixed(1)+"x"+h.toFixed(1); if(h>maxH) break; } }
  return "맞춤실패"; }
function center(it,cx,cy){ var b=it.geometricBounds; it.translate(cx-(b[0]+b[2])/2, cy-(b[1]+b[3])/2); }
// 템플릿
var R2=abRect(1), R3=abRect(2), R5=abRect(4);
var TPL={"기둥":{items:itemsIn(R2),w:95,h:248,cy:98.6,maxW:82,maxH:44,base:23.54},
         "울타리":{items:itemsIn(R5),w:243.5,h:100,cy:56.3,maxW:205,maxH:20,base:28.6}};
lg("템플릿 기둥="+TPL["기둥"].items.length+" 울타리="+TPL["울타리"].items.length);
var lab=findLabel("팀부스 기둥"), labU=findLabel2("울타리","상하단"), labF=findLabel2("울타리","둥글게");
var X0=700, Y0=23.7, GAPF=30, GAPU=40, GG=120, ROWH=101.6+248+90;
var newAB=[];
function place(tpl,L0,T0){ // 시트 mm 기준 왼쪽 위
  var g=Y.groupItems.add(); for(var k=0;k<tpl.items.length;k++) tpl.items[k].duplicate(g,ElementPlacement.PLACEATEND);
  var src=(tpl==TPL["기둥"])?R2:R5; g.translate(L0*MM-src[0], -T0*MM-src[1]); return g; }
for(var r=0;r<ROWS.length;r++){ var x=X0, top=Y0+r*ROWH, room=ROWS[r].room;
  for(var gi=0;gi<ROWS[r].groups.length;gi++){ var G=ROWS[r].groups[gi], tp=TPL[G.type], gap=(G.type=="기둥")?GAPF:GAPU;
    var lb=lab.duplicate(); lb.contents=room+" "+G.type+(G.type=="기둥"?G.k:"")+"\r현수막\r상하단 바미싱\r"+(G.type=="기둥"?"950x2480mm":"2435x1000mm")+"\r"+G.teams.length+"ea";
    var lbb=lb.geometricBounds; lb.translate(x*MM-lbb[0], -top*MM-lbb[1]);
    for(var t=0;t<G.teams.length;t++){ var no=G.teams[t][0], nm=G.teams[t][1], px=x+t*(tp.w+gap), py=top+101.6;
      var g=place(tp,px,py); var tf=teamTF(g); if(!tf){ lg("팀명 글상자 없음 "+nm); continue; }
      if(tf.kind!=TextType.POINTTEXT) lg("주의: 점문자 아님 "+tf.kind);
      var res=fit(tf,nm,tp.maxW,tp.maxH,tp.base); center(tf,(px+tp.w/2)*MM,-(py+tp.cy)*MM);
      var cap=lab.duplicate(); cap.contents=no+"번"; var cb=cap.geometricBounds; cap.translate(px*MM-cb[0], -(top+80.6)*MM-cb[1]);
      var ab=d.artboards.add([px*MM,-py*MM,(px+tp.w)*MM,-(py+tp.h)*MM]); ab.name=G.type+"_"+room.replace(" ","_")+"_"+(no<10?"0":"")+no;
      lg(room+" "+G.type+" "+no+" "+nm+" → "+res); }
    x+=G.teams.length*(tp.w+gap)-gap+GG; } }
// 템플릿 원본 지우기(02·03·05 판과 라벨)
var del=itemsIn(R2).concat(itemsIn(R3)).concat(itemsIn(R5)); for(var k=0;k<del.length;k++) del[k].remove();
lab.remove(); labU.remove();
labF.contents="가림막\r현수막\r둥글게 양면\r1940x2000mm\r38ea";
d.artboards.remove(4); d.artboards.remove(2); d.artboards.remove(1);
lg("대지="+d.artboards.length+" 지움="+del.length);
d.save(); d.close(SaveOptions.DONOTSAVECHANGES); lg("SAVED"); L.close();
