app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 원본 사본 두 개의 글꼴 목록 + 설치 여부(이름으로 찾기). 저장 안 함.
var R="C:/mvv/tmp/eacd_out/", L=new File(R+"fonts.txt"); L.encoding="UTF-8"; L.open("w"), FS=["등록데스크","기업간판"];
for(var q=0;q<FS.length;q++){ var d=app.open(new File(R+FS[q]+".ai")), seen={};
 for(var t=0;t<d.textFrames.length;t++){ var tr=d.textFrames[t].textRanges; for(var k=0;k<tr.length;k++){ var f=tr[k].characterAttributes.textFont, n=f.name; if(seen[n]) continue; seen[n]=1;
  var ok="설치됨"; try{ app.textFonts.getByName(n); }catch(e){ ok="없음"; } L.writeln(FS[q]+"\t"+n+"\t"+f.family+"\t"+f.style+"\t"+ok); } }
 d.close(SaveOptions.DONOTSAVECHANGES); }
L.close();
