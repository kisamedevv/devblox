from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

BRAND = r"C:\Users\oxy4f\Desktop\Desk\devblox\branding"
ICON = os.path.join(BRAND, "devblox-icon.png")

W, H = 1280, 360
RADIUS = 28

NAVY_TOP = (10, 15, 30)
NAVY_BOT = (26, 35, 66)
CYAN = (94, 234, 255)
VIOLET = (139, 92, 246)


def vgrad(w, h, top, bot):
    img = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        img.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return img.resize((w, h))


def font(name, size):
    for n in (name, "segoeuib.ttf", "arialbd.ttf"):
        p = os.path.join(r"C:\Windows\Fonts", n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=RADIUS, fill=255)

canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bg = vgrad(W, H, NAVY_TOP, NAVY_BOT).convert("RGBA")
canvas.paste(bg, (0, 0), mask)

# glow blobs
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-120, -180, 520, 320], fill=(80, 130, 255, 55))
gd.ellipse([760, 120, 1360, 620], fill=(139, 92, 246, 60))
gd.ellipse([420, -220, 900, 260], fill=(94, 234, 255, 30))
glow = glow.filter(ImageFilter.GaussianBlur(150))
canvas = Image.alpha_composite(canvas, Image.composite(glow, Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask))

# icon
icon = Image.open(ICON).convert("RGBA").resize((204, 204), Image.LANCZOS)
canvas.alpha_composite(icon, (74, 78))

# title
title_font = font("segoeuib.ttf", 122)
sub_font = font("segoeui.ttf", 33)
small_font = font("segoeui.ttf", 22)

d = ImageDraw.Draw(canvas)
tb = d.textbbox((0, 0), "DevBlox", font=title_font)
d.text((322 - tb[0], 66 - tb[1]), "DevBlox", font=title_font, fill=(245, 247, 255, 255))

# gradient underline
line = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(line)
for x in range(322, 322 + 360):
    t = (x - 322) / 360
    col = tuple(int(CYAN[i] + (VIOLET[i] - CYAN[i]) * t) for i in range(3)) + (255,)
    ld.line([(x, 212), (x, 217)], fill=col)
canvas = Image.alpha_composite(canvas, line)

d = ImageDraw.Draw(canvas)
sub = "Roblox i\u00e7in modern, hafif ve \u00f6zelle\u015ftirilebilir bootstrapper."
sb = d.textbbox((0, 0), sub, font=sub_font)
d.text((324 - sb[0], 240 - sb[1]), sub, font=sub_font, fill=(170, 182, 208, 255))

d.text((324, 300), "github.com/kisamedevv/devblox", font=small_font, fill=(120, 132, 160, 255))

canvas.save(os.path.join(BRAND, "banner.png"))
print("banner:", os.path.join(BRAND, "banner.png"), canvas.size)
