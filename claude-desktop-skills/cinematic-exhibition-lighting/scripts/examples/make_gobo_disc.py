# 고보 원판(흰 무늬, 투명 배경) — 요청서 슬라이드2 타원 문구(페이퍼로지 6 SemiBold)
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = r"C:\Users\PSH\AppData\Local\Microsoft\Windows\Fonts\Paperlogy-6SemiBold.ttf"
def gobo(lines, size, out, seed):
    S = 1200; im = Image.new("L", (S, S), 0); d = ImageDraw.Draw(im); c = S / 2
    d.ellipse((40, 40, S - 40, S - 40), outline=255, width=10)            # 바깥 링
    d.ellipse((95, 95, S - 95, S - 95), outline=150, width=4)             # 안쪽 얇은 링
    rng = np.random.default_rng(seed)
    for a0 in range(0, 360, 6):                                           # 점 링(데이터 느낌)
        if rng.random() < 0.7:
            a = math.radians(a0 + rng.random() * 3); r = 520
            x, y = c + r * math.cos(a), c + r * math.sin(a); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=200)
    for k in range(10):                                                    # 회로선(링에서 안쪽으로 꺾이는 짧은 선)
        a = math.radians(rng.uniform(0, 360)); r1, r2 = 495, rng.uniform(455, 475)
        p1 = (c + r1 * math.cos(a), c + r1 * math.sin(a)); p2 = (c + r2 * math.cos(a), c + r2 * math.sin(a))
        p3 = (p2[0] + rng.choice([-1, 1]) * 22, p2[1]); d.line([p1, p2, p3], fill=170, width=5); d.ellipse((p3[0] - 9, p3[1] - 9, p3[0] + 9, p3[1] + 9), fill=200)
    f = ImageFont.truetype(F, size); lh = size * 1.12; y0 = c - lh * len(lines) / 2
    for i, t in enumerate(lines):
        w = d.textlength(t, font=f); d.text((c - w / 2, y0 + i * lh), t, font=f, fill=255)
    a = im.filter(ImageFilter.GaussianBlur(1.2))
    rgba = Image.merge("RGBA", (Image.new("L", (S, S), 255),) * 3 + (a,)); rgba.save(out); return out
gobo(["CLOUD", "DATA", "WEEK"], 180, "light/gobo_CLOUD_DATA_WEEK.png", 1)
gobo(["AI와 데이터가", "만드는", "더 나은 내일"], 128, "light/gobo_AI와데이터.png", 2)
print("GOBO_OK")

