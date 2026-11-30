"""2026-11-23 동아시아 기후대화: 2D팀 공감발주 PPT(04 현장설치물\\★발주파일\\<행사>(공감발주).pptx) 끝에 우리 출력물 장 추가.
기존 장 양식 그대로 — 흰 바탕 그림 1장(2688x1390, 장 그림 L0 T276678 W12192000 H6304643)에
'품목 현수막 / WxHmm / 마감 / 수량' 굵은 제목(나눔바른고딕 Bold 44px, 특이 마감·안내만 빨강) + 판 그림(공통 배율 = 실제 비율).
판 그림은 eacd_ppt_cap.jsx 로 _출.ai 사본에서 판마다 캡처(p_*.png). 원본 PPT는 백업 후, 그사이 안 바뀌었는지 비교하고 교체한다.
사용: python ppt_add_slides.py <원본.pptx> <새.pptx>   (작업 폴더 = p_*.png 있는 곳)"""
import sys
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation

F = ImageFont.truetype(r"C:/Windows/Fonts/NanumBarunGothicBold.ttf", 44)
W, H = 2688, 1390
RED, K = (237, 28, 36), (0, 0, 0)


def head(dr, x, y, parts):
    for t, c in parts:
        dr.text((x, y), t, font=F, fill=c)
        x += dr.textlength(t, font=F)


def put(img, f, x, y, w=None, h=None):
    im = Image.open(f).convert("RGB")
    size = (w, round(im.height * w / im.width)) if w else (round(im.width * h / im.height), h)
    img.paste(im.resize(size, Image.LANCZOS), (x, y))


def desk():
    s = 0.25  # px/mm, 날개 4940 이 장 높이에 들어가게
    a = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(a)
    head(d, 90, 60, [("등록데스크 상단 현수막 / 3920mmx400mm / 상하단 바미싱 / 1개", K)]); put(a, "p_상단.png", 90, 130, w=round(3920 * s))
    head(d, 90, 330, [("등록데스크 하단 현수막 / 3920mmx1000mm / 상하단 바미싱 / 1개", K)]); put(a, "p_하단.png", 90, 400, w=round(3920 * s))
    head(d, 1500, 60, [("등록데스크 날개 현수막 / 455mmx4940mm / ", K), ("둥글게 양면", RED), (" / 2개", K)]); put(a, "p_날개.png", 1500, 130, h=round(4940 * s))
    a.save("slide_등록데스크.jpg", quality=95)


def signs():
    b = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(b)
    head(d, 90, 60, [("기업간판 현수막 / 1940mmx400mm / 상하단 바미싱 / 각 1개씩(10개) / ", K), ("재단선대로 재단해 주세요", RED)])
    # 출력 파일처럼 10장 붙은 한 줄(재단선 포함) 그대로 — 따로 떼어 2열로 놓았다가 반려("이렇게 넣지 말고 그냥 연결된 거 넣어, 따로 왜 해")
    row = Image.open("p_간판줄.png").convert("RGB"); rw = W - 180  # eacd_ppt_cap_row.jsx
    b.paste(row.resize((rw, round(row.height * rw / row.width)), Image.LANCZOS), (90, 140))
    b.save("slide_기업간판.jpg", quality=95)


if __name__ == "__main__":
    desk(); signs()
    p = Presentation(sys.argv[1]); ref = p.slides[-1]
    pic = [s for s in ref.shapes if s.shape_type == 13][0]
    for f in ["slide_등록데스크.jpg", "slide_기업간판.jpg"]:
        s = p.slides.add_slide(ref.slide_layout)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
        s.shapes.add_picture(f, pic.left, pic.top, pic.width, pic.height)
    p.save(sys.argv[2]); print("PPT_ADD_OK", len(p.slides))
