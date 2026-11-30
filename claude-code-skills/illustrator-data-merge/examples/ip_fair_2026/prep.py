# 2026 대한민국 지식재산대전 기본부스 간판 — 요청서 엑셀 → 간판 한 장당 한 줄 CSV + 로고 CMYK TIFF (일러 없이)
# 요청서: Z:\…\00. 디자인요청서\(1121) 기업간판 요청서-전체 (A = 발명특허대전 탭, B = SIIF 국내 부스 간판 탭, C = SIIF 해외 부스 간판 탭)
# ASURA님 2026-11-23: 여러 칸 부스는 '처음 번호부터 차례대로', 남는 장은 첫 번호부터 다시 (B06·B07 3장 = B-06, B-06, B-07),
#   A04·A10 독립부스 = 보류, A 맨 아래 번호 없는 줄(라이브커머스·프레스룸·공제·직무발명) = 뺌, 파일은 번호 구간으로 나눠 저장.
import re, csv, sys, os, json, openpyxl, fitz
sys.path.insert(0, r"C:\Users\PSH\.agents\skills\illustrator-data-merge\scripts")
from excel_to_csv import to_cmyk_tiff, trim_logo

W = os.path.dirname(os.path.abspath(__file__))
HOLD = {"A04", "A42", "A69"}   # A42 허봉락·A69 뉴라클사이언스 = 독립부스 시공(고객 2026-11-25 카톡, A59 라고 온 건 오타).  A10 SHOTXGUN 은 기본부스 확정(고객 2026-11-25 "독립부스 아니고 기본부스, 간판 2개") → 만든다
CHUNK = 60   # 파일 하나 최대 장수 (작년 C 출력 분할 약 56~60장)
# 납품 뒤에는 파일 구간을 고정한다 — A10 2장 추가(2026-11-25)로 자동 분할이 A(1~30)·(31~56)·(57~91)로 바뀌어 납품 파일 이름이 달라질 뻔함
CUT = {"A": {32, 59}, "C": {41, 83, 135, 174}}   # 이 번호에서 새 파일 시작 (C 도 장수가 바뀌어 고정, 2026-11-25)

def cnt(v):
    m = re.match(r"\s*(\d+)", str(v or "")); return int(m.group(1)) if m else 0

def nums(zone, s):
    """'B06, B07' / 'C1~C2' / 'C38~C137' / 'A04' → ['B06','B07'] 처럼 부스 번호 목록"""
    s = str(s).replace(" ", "")
    out = []
    for part in s.split(","):
        m = re.match(r"([A-Z])(\d+)(?:~[A-Z]?(\d+))?$", part)
        if not m: raise ValueError("번호를 못 읽음: " + s)
        a = int(m.group(2)); b = int(m.group(3) or a)
        out += [a + i for i in range(b - a + 1)]
    return out

def label(zone, n): return "%s-%d" % (zone, n)   # 앞 0 없음 (A-1) — 고객 요청 2026-11-24 "숫자 앞에 0 빼야"

def expand(zone, nlist, k):
    """간판 k장에 번호를 차례대로, 남는 장은 첫 번호부터 다시 한 장씩 (번호순 정렬 뒤 같은 번호끼리 붙는다).
    처음엔 남는 장을 마지막 번호에 몰았다(C-137 이 14장) → ASURA님 2026-11-23 "짜투리로 다른 데 넣음 헷갈려, 순서대로 묶으라고 번호순으로"."""
    return [label(zone, nlist[i % len(nlist)]) for i in range(k)]

def clean(s): return re.sub(r"[ \t]+", " ", str(s or "").replace("\t", " ")).strip()

# 고객 회신 2026-11-24: 한 줄이면 보통 크기의 40% 아래로 작아지는 곳은 두 줄(세 줄도 됨, "글자 잘 보이게"), 45~50% 는 한 줄 유지.
# C-8·9 EASTERN REGION 확인, C-212 정식 이름. \r = 줄바꿈. 줄 끝에 of·-, 줄 첫머리 - 금지(12-9) 지킴. 키 = 요청서 부스번호(src)
NAME_FIX = {
    "B40": "SUNMOON Industry-University\rCooperation Foundation",
    "C6~C7": "DEPARTMENT OF SCIENCE\rAND TECHNOLOGY - PHILIPPINES",   # 고객 정정 2026-11-24 "C6~7 이렇게 한번 더 반영" (요청서 이름 대신)
    "C8~C9": "CHARITY ASSOCIATION FOR ORPHANS CARE\rIN THE EASTERN REGION (BENAA)",
    "C16": "TissueGuard AI - Non-Invasive\rPrediction of Deep Tissue Injury",
    "C192": "Mongolian United Creative Industry\rAssociation (MUCIA)",
    "C212": "International Federation\rof Inventors' Associations(IFIA)",
    "C196~C211": "Indonesian Invention and Innovation (INNOPA)",   # 고객(지범) 2026-11-26 "INNOPA 약칭 빠져 있어서 괄호와 함께 뒷부분에 추가"
}

# A 영문 — 고객 '간판 확인 사항.pptx'(2026-11-24) 확인 표기. A-72 한텍·A-26 허브플렛폼은 요청서 그대로가 맞다는 답.
# A-88 은 "Administration Rural Development Administration (RDA)" 로 왔으나 앞 단어는 고친 낱말 표시로 보고 정식 영문명만 쓴다.
A_EN_FIX = {
    "A27": "NATIONAL INSTITUTE of FORESTSCIENCE",
    "A88": "Rural Development Administration (RDA)",
    "A33": "K-water",
    "A40": "LiMAX Co., Ltd.",
    "A10": "SHOTXGUN",   # 요청서 영문 칸 "SHOTXGUN (독립부스)" → 새 요청서(11-24)에서 표시 빠짐
}
A_LOGO = {"A21": "A21_naumade.tif", "A5": "A5_komsco.tif", "A05": "A5_komsco.tif", "A24": "A24_organoplus.tif"}   # 같은 pptx '간판 로고 기업 정리'

rows = {"A": [], "B": [], "C": []}
skipped = []

# A — 발명특허대전 탭: 부스번호 | 국문 | 영문 | 간판 개수
ws = openpyxl.load_workbook(os.path.join(W, "A.xlsx"), data_only=True)["발명특허대전"]
for r in ws.iter_rows(min_row=2, values_only=True):
    no, ko, en, k = r[1], clean(r[2]), clean(r[3]), cnt(r[4])
    if not no:
        if ko: skipped.append(("A", ko, "번호 없음 — 이번 세트에서 뺌"))
        continue
    if no in HOLD: skipped.append(("A", no + " " + ko, "독립부스 보류")); continue
    tpl = "틀_A"
    if en.startswith("영문명 안넣고"): en, tpl = "", "틀_A_국문"
    logo = ""
    en = A_EN_FIX.get(no, en)
    if no in A_LOGO: logo, tpl = (W + "/logo/" + A_LOGO[no]).replace("\\", "/"), "틀_A_로고"
    for b in expand("A", nums("A", no), k):
        rows["A"].append({"부스번호": b, "국문": ko, "영문": en, "이름": "", "로고": logo, "틀": tpl, "src": no})

# B — 국내 부스 간판 탭: 이름 없는 줄(B13·B14 / B15 / B30 / B41)은 앞 줄 부스에 붙는다
ws = openpyxl.load_workbook(os.path.join(W, "SIIF.xlsx"), data_only=True)["국내 부스 간판"]
ent = []
for r in ws.iter_rows(min_row=2, values_only=True):
    no, en, k = r[7], clean(r[8]), cnt(r[9])
    if not no: continue
    if not en and not k: ent[-1]["n"] += nums("B", no); continue
    ent.append({"n": nums("B", no), "en": en, "k": k, "src": str(no)})
for e in ent:
    en, logo, tpl = e["en"], "", "틀_B"
    if "로고들어가야함" in en: en, logo, tpl = "The International Patent System", (W + "/logo/wipo.tif").replace("\\", "/"), "틀_B_로고"
    en = NAME_FIX.get(e["src"], en).replace("\n", "\r")
    for b in expand("B", e["n"], e["k"]):
        rows["B"].append({"부스번호": b, "국문": "", "영문": "", "이름": en, "로고": logo, "틀": tpl, "src": e["src"]})

# B12~B15 정사각형 부스(중앙 십자 파티션 제거) 6장 — 요청서 영문명(Korea Forestry Promotion 6장) 대신 담당자 메시지 이름표로 (2026-11-23 김진일 → ASURA님 "이거 수정")
# 그림: B12 왼쪽 아래 · B13-1 아래 · B13-2 오른쪽 · B14-1 오른쪽 · B14-2 위 · B15 왼쪽 위. 배지 = 부스번호, 위 검정 라벨 = 자리 구분(설치용)
SQUARE = [("B-12", "B-12", "FRT Robotics"), ("B-13", "B-13-1", "GyeongSang National Uni."), ("B-13", "B-13-2", "Korea Forest Service"),
          ("B-14", "B-14-1", "Korea Forestry Promotion Institute"), ("B-14", "B-14-2", "GyeongSang National Uni."), ("B-15", "B-15", "DAEMYOUNG HITECH")]
rows["B"] = [d for d in rows["B"] if d["src"] != "B12"] + [
    {"부스번호": b, "라벨": l, "국문": "", "영문": "", "이름": n, "로고": "", "틀": "틀_B", "src": "B12~B15"} for b, l, n in SQUARE]

# C — 해외 부스 간판 탭
ws = openpyxl.load_workbook(os.path.join(W, "SIIF.xlsx"), data_only=True)["해외 부스 간판"]
for r in ws.iter_rows(min_row=2, values_only=True):
    no, en, k = r[2], clean(r[3]), cnt(r[4])
    if not no or no == "부스번호": continue
    logo, tpl = "", "틀_C"
    if en == "TIA 로고": en, logo, tpl = "", (W + "/logo/tia.tif").replace("\\", "/"), "틀_C_로고만"
    en = NAME_FIX.get(str(no).replace(" ", ""), en)
    for b in expand("C", nums("C", no), k):
        rows["C"].append({"부스번호": b, "국문": "", "영문": "", "이름": en, "로고": logo, "틀": tpl, "src": str(no)})

# B·C 장수 = 최종 배치도 기준 장수표(gen_signs.py → signs_1125.json, 가운데 1·모서리 2) — 요청서 묶음 수량을 앞 번호부터 나누던 것을 대체 (2026-11-25)
# B12~B15 정사각형 부스 6장은 자리 이름표라 그대로
SIGNS = json.load(open(os.path.join(W, "signs_1125.json"), encoding="utf-8"))
SIGNS.update({"B-37": 2, "B-38": 2, "B-42": 2})   # 고객 최종 수량 확인 (2026-11-26 김진일 "b37 2개 b38 2개 b42 2개") — 배치도 계산보다 우선
SIGNS.update({"C-55": 2, "C-56": 2, "C-110": 2, "C-111": 2})   # 2026-11-26 김진일 C 최종 수량
SIGNS.update({"C-%d" % n: 0 for n in list(range(76, 82)) + list(range(86, 92))})   # 태국이 자체 부스 꾸밈 → 간판 발주 x (넘버링은 함)
for z in "BC":
    first, keep = {}, []
    for d in rows[z]:
        if d["src"] == "B12~B15": keep.append(d)
        else: first.setdefault(d["부스번호"], d)
    miss = set(first) ^ {k for k in SIGNS if k[0] == z}
    assert not miss, ("장수표와 요청서 부스가 다름", sorted(miss))
    rows[z] = keep + [dict(first[b]) for b in first for _ in range(SIGNS[b])]

# 번호순 (같은 번호는 요청서 순서 유지). 위 검정 라벨은 따로 안 정하면 배지 번호와 같다
for z in rows:
    rows[z].sort(key=lambda d: int(d["부스번호"].split("-")[1]))
    for d in rows[z]: d.setdefault("라벨", d["부스번호"])

EVENT = {"A": "대한민국발명특허대전", "B": "서울국제발명전시회", "C": "서울국제발명전시회"}
files = []
for z, rs in rows.items():
    tgt = len(rs) / -(-len(rs) // CHUNK)   # 60장 넘으면 고르게 나눈다 (A 160 → 약 53장씩 3파일)
    chunks, cur = [], []                 # 같은 부스번호 간판은 한 파일에 (경계에서 쪼개지 않음)
    for i, d in enumerate(rs):
        n = int(d["부스번호"].split("-")[1])
        if z in CUT: new = n in CUT[z] and cur and int(cur[-1]["부스번호"].split("-")[1]) < n
        else: new = len(cur) >= tgt and d["부스번호"] != cur[-1]["부스번호"]
        if new: chunks.append(cur); cur = []
        cur.append(d)
    if cur: chunks.append(cur)
    for ch in chunks:
        a, b = ch[0]["부스번호"].split("-")[1], ch[-1]["부스번호"].split("-")[1]
        name = "%s_기본부스간판_%s" % (EVENT[z], z) + ("(%s~%s)" % (a, b) if len(chunks) > 1 else "")
        p = os.path.join(W, "csv", name + ".csv")
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, ["부스번호", "라벨", "국문", "영문", "이름", "로고", "틀", "src"]); w.writeheader(); w.writerows(ch)
        files.append((name, len(ch)))

# 로고 → CMYK TIFF (Japan Color 2001 Coated)
def ai_logo(src, dst, page=0, clip=None, dpi=600):
    d = fitz.open(src); pg = d[page]
    pix = pg.get_pixmap(dpi=dpi, clip=clip, alpha=True)
    tmp = dst + ".png"; pix.save(tmp); trim_logo(tmp, tmp); to_cmyk_tiff(tmp, dst); os.remove(tmp)

L = os.path.join(W, "logo")
if "--logos" in sys.argv:
    ai_logo(os.path.join(L, "A21_naumade.ai"), os.path.join(L, "A21_naumade.tif"), dpi=300)
    # WIPO = 'WIPO | PCT / The International Patent System' 로고(logo FULL.ai, 흰색 파일)를 WIPO 파랑(wipo_blue.ai 잉크 중앙값)으로 칠해 씀
    # (ASURA님 2026-11-23: 처음 하단 영문 뺐다가 "영문 다시 다 넣어달라네, PCT 들어간 게 있어 그걸로")
    import numpy as np
    from PIL import Image
    dd = fitz.open(os.path.join(L, "wipo_blue.ai")); pp = dd[0].get_pixmap(dpi=144)
    aa = np.frombuffer(pp.samples, np.uint8).reshape(pp.h, pp.w, pp.n)[:, :, :3]
    blue = tuple(int(v) for v in np.median(aa[aa.min(axis=2) < 150], axis=0))
    pf = fitz.open(os.path.join(L, "wipo_full.ai"))[0].get_pixmap(dpi=600, alpha=True)
    im = Image.frombytes("RGBA", (pf.w, pf.h), pf.samples); o = Image.new("RGBA", im.size, blue + (0,)); o.putalpha(im.split()[3])
    tmp = os.path.join(L, "wipo_tmp.png"); o.save(tmp); trim_logo(tmp, tmp); to_cmyk_tiff(tmp, os.path.join(L, "wipo.tif")); os.remove(tmp)
    # 대만관 VI 가이드 4쪽 '橫式A 標誌標準配置' 위쪽 컬러 로고(날개 + Taiwan)만
    ai_logo(sys.argv[sys.argv.index("--logos") + 1], os.path.join(L, "tia.tif"), page=3, clip=fitz.Rect(290, 140, 550, 228), dpi=1200)

if "--logos-a" in sys.argv:   # 2026-11-24 간판 확인 사항.pptx — 수신자료 00. 기업 신청서 1~50 의 2. 한국조폐공사·39. 오가노플러스
    ai_logo(os.path.join(L, "A5_komsco.ai"), os.path.join(L, "A5_komsco.tif"), clip=fitz.Rect(20, 115, 280, 240))   # 3안 중 맨 위 'KOMSCO + 한국조폐공사'
    ai_logo(os.path.join(L, "A24_organoplus.ai"), os.path.join(L, "A24_organoplus.tif"))

with open(os.path.join(W, "csv", "_요약.txt"), "w", encoding="utf-8") as f:
    for n, k in files: f.write("%s\t%d장\n" % (n, k))
    for s in skipped: f.write("뺌\t%s\t%s\t%s\n" % s)
for n, k in files: print(n, k)
for s in skipped: print("뺌", *s)
print("합계", {z: len(r) for z, r in rows.items()})
