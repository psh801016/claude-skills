app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
// 읽기 전용: 출력본의 오버프린트(Fill/Stroke/그림) 켜진 수. 이미 열려 있는 문서는 읽기만 하고 닫지 않는다. 저장 안 함.
var O="X:/[11.25.~27.] 동아시아 기후대화 2026 & 한·중·일 저탄소 청년 포럼/07 3D/발주/출력/", F=["등록데스크_출.ai","기업간판_출.ai"], L=new File("C:/mvv/tmp/eacd_out/overprint.txt"); L.encoding="UTF-8"; L.open("w");
for(var q=0;q<F.length;q++){ var d=null, op=false; for(var i=0;i<app.documents.length;i++) if(app.documents[i].name==F[q]) d=app.documents[i];
 try{ if(!d){ d=app.open(new File(O+F[q])); op=true; } var f=0,s=0,r=0;
  for(var i=0;i<d.pathItems.length;i++){ if(d.pathItems[i].fillOverprint) f++; if(d.pathItems[i].strokeOverprint) s++; }
  for(var i=0;i<d.rasterItems.length;i++){ try{ if(d.rasterItems[i].overprint) r++; }catch(e){} }
  L.writeln(F[q]+(op?"":" (열린 문서)")+" 패스="+d.pathItems.length+" FillOP="+f+" StrokeOP="+s+" 그림OP="+r);
  if(op) d.close(SaveOptions.DONOTSAVECHANGES); }catch(e){ L.writeln("ERR "+F[q]+" "+e); try{ if(op) d.close(SaveOptions.DONOTSAVECHANGES); }catch(e2){} } }
L.close();
