# DevBlox logo + icon + wordmark generator
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math

ROOT = r"C:\Users\oxy4f\Desktop\Desk\devblox"
RES = os.path.join(ROOT, "Bloxstrap", "Resources")
BRAND = os.path.join(ROOT, "branding")
DESKTOP = os.path.join(os.path.expanduser("~"), "Desktop")
os.makedirs(BRAND, exist_ok=True)

# palette
NAVY_TOP = (10, 15, 30)
NAVY_BOT = (21, 28, 52)
CYAN = (94, 234, 255)
VIOLET = (139, 92, 246)
BLUE = (59, 130, 246)
WHITE = (255, 255, 255)


def vgrad(size, top, bot):
    w, h = size
    img = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        img.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return img.resize((w, h))


def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return m


def cube_points(cx, cy, s):
    k = 0.8660254
    top = [(cx, cy - s), (cx + s * k, cy - s * 0.5), (cx, cy), (cx - s * k, cy - s * 0.5)]
    left = [(cx - s * k, cy - s * 0.5), (cx, cy), (cx, cy + s), (cx - s * k, cy + s * 0.5)]
    right = [(cx + s * k, cy - s * 0.5), (cx, cy), (cx, cy + s), (cx + s * k, cy + s * 0.5)]
    return top, left, right


def draw_icon(size=1024):
    W = H = size
    scale = size / 1024.0
    # background
    bg = vgrad((W, H), NAVY_TOP, NAVY_BOT).convert("RGBA")
    m = rounded_mask((W, H), int(210 * scale))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.paste(bg, (0, 0), m)

    # soft radial highlight top-left
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.ellipse([int(-200 * scale), int(-260 * scale), int(620 * scale), int(420 * scale)],
               fill=(80, 130, 255, 40))
    hl = hl.filter(ImageFilter.GaussianBlur(int(120 * scale)))
    canvas = Image.alpha_composite(canvas, Image.composite(hl, Image.new("RGBA", (W, H), (0, 0, 0, 0)), m))

    cx, cy, s = int(512 * scale), int(470 * scale), int(250 * scale)
    top, left, right = cube_points(cx, cy, s)

    # glow behind cube
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.polygon(top, fill=(94, 234, 255, 150))
    gd.polygon(left, fill=(139, 92, 246, 150))
    gd.polygon(right, fill=(59, 130, 246, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(int(90 * scale)))
    canvas = Image.alpha_composite(canvas, glow)

    # cube faces
    faces = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(faces)
    fd.polygon(top, fill=CYAN + (255,))
    fd.polygon(left, fill=VIOLET + (255,))
    fd.polygon(right, fill=BLUE + (255,))
    # subtle shade: darken bottom of faces
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    sd.polygon(left, fill=(0, 0, 0, 55))
    sd.polygon(right, fill=(0, 0, 0, 25))
    faces = Image.alpha_composite(faces, shade)
    canvas = Image.alpha_composite(canvas, faces)

    # edges
    ed = ImageDraw.Draw(canvas)
    ew = max(1, int(6 * scale))
    for poly in (top, left, right):
        ed.line(poly + [poly[0]], fill=(255, 255, 255, 70), width=ew, joint="curve")

    # play triangle on the right face
    tri = [
        (int(cx + s * 0.18), int(cy + s * 0.18)),
        (int(cx + s * 0.18), int(cy + s * 0.78)),
        (int(cx + s * 0.66), int(cy + s * 0.48)),
    ]
    ed.polygon(tri, fill=(255, 255, 255, 235))

    return canvas


def load_font(px):
    for name in ("segoeuib.ttf", "seguisb.ttf", "arialbd.ttf"):
        p = os.path.join(r"C:\Windows\Fonts", name)
        if os.path.exists(p):
            return ImageFont.truetype(p, px)
    return ImageFont.load_default()


def make_wordmark(dark: bool):
    H = 180
    icon = draw_icon(1024).resize((H, H), Image.LANCZOS)
    font = load_font(118)
    tmp = Image.new("RGBA", (10, 10))
    td = ImageDraw.Draw(tmp)
    bbox = td.textbbox((0, 0), "DevBlox", font=font)
    tw = bbox[2] - bbox[0]
    gap = 34
    W = H + gap + tw + 10
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.paste(icon, (0, 0), icon)
    td = ImageDraw.Draw(canvas)
    color = (245, 247, 255, 255) if dark else (12, 18, 36, 255)
    td.text((H + gap - bbox[0], 18 - bbox[1]), "DevBlox", font=font, fill=color)
    return canvas


if __name__ == "__main__":
    icon = draw_icon(1024)
    icon_png = os.path.join(BRAND, "devblox-icon.png")
    icon.save(icon_png)

    ico_sizes = [16, 20, 24, 32, 40, 48, 64, 96, 128, 256]
    app_ico = os.path.join(ROOT, "Bloxstrap", "App.ico")
    icon.save(app_ico, format="ICO", sizes=[(s, s) for s in ico_sizes])
    icon.save(os.path.join(RES, "IconBloxstrap.ico"), format="ICO", sizes=[(s, s) for s in ico_sizes])

    wd = make_wordmark(dark=True)
    wl = make_wordmark(dark=False)
    wd.save(os.path.join(RES, "WordmarkDark.png"))
    wl.save(os.path.join(RES, "WordmarkLight.png"))
    wd.save(os.path.join(BRAND, "devblox-wordmark-dark.png"))
    wl.save(os.path.join(BRAND, "devblox-wordmark-light.png"))

    # desktop preview copy
    icon.save(os.path.join(DESKTOP, "DevBlox-logo.png"))

    print("OK")
    print("icon:", icon_png)
    print("app ico:", app_ico, os.path.getsize(app_ico), "bytes")
    print("wordmark dark:", wd.size, "light:", wl.size)
    print("desktop:", os.path.join(DESKTOP, "DevBlox-logo.png"))
