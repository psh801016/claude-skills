"""내 결과와 정답 판을 나란히 놓는 비교 그림. 보여 드리기 전 필수(반려 점검표 #17).
  python -I compare_gold.py <내 판 png/jpg> <정답 id 또는 그림 경로> <출력 png>
같은 높이로 맞춰 왼쪽 = 정답, 오른쪽 = 내 결과. 위에 이름과 비율을 적는다.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'gold')
def load_gold(arg):
    if os.path.exists(arg): return arg, os.path.basename(arg)
    rows = {r['id']: r for r in json.load(open(os.path.join(G, 'gold.json'), encoding='utf-8'))}
    r = rows[arg]; return os.path.join(G, r['image']), f"정답 {r['id']} ({r['source']})"
def main(mine, gold, out, H=700):
    gp, gname = load_gold(gold)
    a, b = Image.open(gp).convert('RGB'), Image.open(mine).convert('RGB')
    a = a.resize((max(1, round(a.width * H / a.height)), H)); b = b.resize((max(1, round(b.width * H / b.height)), H))
    pad, top = 30, 60
    c = Image.new('RGB', (a.width + b.width + pad * 3, H + top + pad), (235, 235, 235))
    c.paste(a, (pad, top)); c.paste(b, (a.width + pad * 2, top))
    try: f = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 26)
    except OSError: f = ImageFont.load_default()
    d = ImageDraw.Draw(c)
    d.text((pad, 15), f"{gname}  비율 {a.width/H:.2f}", fill=(0, 0, 0), font=f)
    d.text((a.width + pad * 2, 15), f"내 결과  비율 {b.width/H:.2f}", fill=(200, 0, 0), font=f)
    c.save(out); print('COMPARE_OK', out, c.size)
if __name__ == '__main__':
    main(*sys.argv[1:4])
