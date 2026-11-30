// 회귀 테스트(2026-11-23 동아시아 기후대화): 미설치 글꼴의 자리표시(family="<PS> <인코딩>")를 '없음'으로 잡는지.
// 실측 값: 설치 전 NanumBarunGothicOTFBold | NanumBarunGothicOTFBold KSCpc-EUC-H | KSCpc-EUC-H, 설치 후 | 나눔바른고딕OTF | Bold
#include "C:/mvv/jsx/hwh_out_lib.jsx"
var L=new File("C:/mvv/tmp/fontcheck_test.txt"); L.encoding="UTF-8"; L.open("w");
var cases=[["NanumBarunGothicOTFBold","NanumBarunGothicOTFBold KSCpc-EUC-H","KSCpc-EUC-H",true],
 ["NanumBarunGothicOTFBold","나눔바른고딕OTF","Bold",false],["Arial-BoldMT","Arial","Bold",false],["Impact","Impact","Regular",false],["AdobeMyungjoStd-Medium","Adobe 명조 Std","M",false]], bad=0;
for(var i=0;i<cases.length;i++){ var c=cases[i]; if(fontPlaceholder(c[0],c[1],c[2])!==c[3]){ bad++; L.writeln("FAIL "+c.join(" | ")); } }
L.writeln(bad?"FONTCHECK_FAIL":"FONTCHECK_OK"); L.close();
