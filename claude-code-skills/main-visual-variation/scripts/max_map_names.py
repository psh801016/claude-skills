# .max 파일이 참조하는 맵 파일 이름을 맥스를 열지 않고 읽는다(UTF-16 문자열 스캔).
# 배경: 2026-11-22 환황해 — 맥스에서 비트맵 일괄 재로딩하다 맥스가 꺼짐 → "맵이름 동일하게 맵 넣어":
#   새 맵(목_*)을 장면이 이미 쓰는 이름에 덮어써서 재연결 없이 반영한다. 이름 확인용.
# 사용: python max_map_names.py "<장면.max>" [한글만=1]
import re, sys
def names(path, korean_only=False):
    b=open(path,'rb').read(); out={}
    for off in (0,1):
        t=b[off:len(b)-((len(b)-off)%2)].decode('utf-16le','ignore')
        for m in re.finditer(r'[^\x00-\x1f"<>|*?]{1,200}?\.(?:png|jpg|jpeg|tif|exr|PNG|JPG)', t):
            n=m.group().replace(chr(92),'/').split('/')[-1].strip()
            if not korean_only or re.search('[가-힣]',n): out[n]=out.get(n,0)+1
    return out
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for n,c in sorted(names(sys.argv[1], len(sys.argv)>2).items()): print(n,c)
