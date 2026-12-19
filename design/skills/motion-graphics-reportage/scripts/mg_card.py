#!/usr/bin/env python3
"""بطاقات الموشن جرافيك للروبورتاج: عنوان، شريط اسم، رقم.

أمثلة:
  python3 mg_card.py title  --text "من يملك مضيق جبل طارق؟" --kicker "المضائق" --out card.png
  python3 mg_card.py lower  --name "المراسل" --role "مراسل · الدار البيضاء" --out l3.png
  python3 mg_card.py number --value 36828330 --label "سكان المغرب" --source "إحصاء 2024" --out num.png

كل المقاسات على 1920×1080. الشريط والرقم يُخرجان PNG بشفافية.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fonts")
AR = dict(direction="rtl", language="ar")

GOLD = (214, 166, 86)
CYAN = (0, 243, 255)
WHITE = (255, 255, 255)
INK = (10, 12, 16)


def fnt(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def fit(d, txt, name, size, maxw, min_size=40):
    s = size
    while s > min_size:
        f = fnt(name, s)
        if f.getlength(txt, **AR) <= maxw:
            return f
        s -= 4
    return fnt(name, min_size)


def bg(w, h, glow=(214, 166, 86), gx=0.68, gy=0.38):
    img = Image.new("RGB", (w, h), INK)
    g = Image.new("L", (w, h), 0)
    r = int(w * 0.5)
    ImageDraw.Draw(g).ellipse([w * gx - r, h * gy - r, w * gx + r, h * gy + r], fill=38)
    g = g.filter(ImageFilter.GaussianBlur(int(w * 0.12)))
    return Image.composite(Image.new("RGB", (w, h), glow), img, g.point(lambda v: int(v * 0.5)))


def mark(img, w):
    d = ImageDraw.Draw(img)
    d.rectangle([w - 96 - 44, 96, w - 96, 140], fill=GOLD)


def cmd_title(a):
    w, h = a.size
    img = bg(w, h)
    d = ImageDraw.Draw(img)
    cx = w // 2
    if a.kicker:
        d.text((cx, int(h * 0.345)), a.kicker, font=fnt("Cairo-Bold.ttf", 42), fill=GOLD, anchor="ma", **AR)
    f = fit(d, a.text, "NotoKufiArabic-Black.ttf", a.size_px, int(w * 0.78))
    ty = int(h * 0.435)
    d.text((cx, ty), a.text, font=f, fill=WHITE, anchor="ma", **AR)
    bb = d.textbbox((cx, ty), a.text, font=f, anchor="ma", **AR)
    y = bb[3] + 54
    rw = 300
    d.rectangle([cx - rw // 2, y, cx + rw // 2, y + 4], fill=GOLD)
    d.rectangle([cx - rw // 2 - 26, y - 3, cx - rw // 2 - 16, y + 7], fill=CYAN)
    mark(img, w)
    img.save(a.out)
    print("wrote", a.out)


def cmd_lower(a):
    w, h = a.size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ph, pw = 158, 860
    top = int(h * 0.736)
    x0 = w - 96
    x1 = x0 - pw
    d.rectangle([x1, top, x0, top + ph], fill=(8, 10, 13, 212))
    d.rectangle([x0 - 10, top, x0, top + ph], fill=GOLD + (255,))
    fname = fnt("Cairo-Bold.ttf", 56)
    frole = fnt("Cairo-Regular.ttf", 34)
    d.text((x0 - 52, top + 28), a.name, font=fname, fill=WHITE, anchor="ra", **AR)
    if a.role:
        d.text((x0 - 52, top + 100), a.role, font=frole, fill=(232, 232, 232), anchor="ra", **AR)
    img.save(a.out)
    print("wrote", a.out)


def cmd_number(a):
    w, h = a.size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = w // 2
    top = int(h * 0.22)
    if a.label:
        d.text((cx, top), a.label, font=fnt("Cairo-Bold.ttf", 48), fill=GOLD, anchor="ma", **AR)
        top += 90
    num = f"{int(a.value):,}"
    fn = fnt("IBMPlexSansArabic-Bold.ttf", a.size_px)
    d.text((cx, top), num, font=fn, fill=WHITE, anchor="ma", **AR)
    bb = d.textbbox((cx, top), num, font=fn, anchor="ma", **AR)
    ry = bb[3] + 34
    d.rectangle([cx - 70, ry, cx + 70, ry + 5], fill=CYAN)
    if a.source:
        d.text((cx, ry + 48), a.source, font=fnt("Cairo-Regular.ttf", 40), fill=(215, 215, 215), anchor="ma", **AR)
    img.save(a.out)
    print("wrote", a.out)


def main():
    p = argparse.ArgumentParser(description="بطاقات موشن جرافيك عربية 16:9")
    sub = p.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("title")
    t.add_argument("--text", required=True)
    t.add_argument("--kicker", default="")
    t.add_argument("--size-px", type=int, default=112)
    t.add_argument("--size", default="1920x1080")
    t.add_argument("--out", required=True)
    t.set_defaults(fn=cmd_title)

    l = sub.add_parser("lower")
    l.add_argument("--name", required=True)
    l.add_argument("--role", default="")
    l.add_argument("--size", default="1920x1080")
    l.add_argument("--out", required=True)
    l.set_defaults(fn=cmd_lower)

    n = sub.add_parser("number")
    n.add_argument("--value", type=float, required=True)
    n.add_argument("--label", default="")
    n.add_argument("--source", default="")
    n.add_argument("--size-px", type=int, default=200)
    n.add_argument("--size", default="1920x1080")
    n.add_argument("--out", required=True)
    n.set_defaults(fn=cmd_number)

    a = p.parse_args()
    a.size = tuple(int(v) for v in a.size.lower().split("x"))
    a.fn(a)


if __name__ == "__main__":
    main()
