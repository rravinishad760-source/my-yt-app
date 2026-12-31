import os
from PIL import Image, ImageDraw, ImageFilter

def draw_logo(fg_only=False):
    S = 1024
    if fg_only:
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        bx0, by0, bx1, by1, rad = 240, 270, 784, 754, 140
        sc, ox, oy = (bx1 - bx0) / 720.0, 512, 512
    else:
        img = Image.new("RGBA", (S, S), (16, 16, 20, 255))
        g = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([160, 180, 864, 884], fill=(255, 24, 68, 95))
        img = Image.alpha_composite(img, g.filter(ImageFilter.GaussianBlur(110)))
        bx0, by0, bx1, by1, rad = 152, 200, 872, 824, 185
        sc, ox, oy = 1.0, 512, 512
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([bx0, by0, bx1, by1], radius=rad, fill=255)
    grad = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    px = grad.load()
    for y in range(by0, by1):
        for x in range(bx0, bx1):
            t = ((x - bx0) / (bx1 - bx0)) * 0.65 + ((y - by0) / (by1 - by0)) * 0.35
            px[x, y] = (255, int(8 + 82 * t), int(68 - 52 * t), 255)
    badge = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    badge.paste(grad, (0, 0), mask)
    gl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse([bx0-int(60*sc), by0-int(180*sc), bx1+int(60*sc), by0+int(280*sc)], fill=(255,255,255,38))
    gm = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gm.paste(gl, (0, 0), mask)
    img = Image.alpha_composite(img, Image.alpha_composite(badge, gm))
    pt = lambda x, y: (ox + (x - 512) * sc, oy + (y - 512) * sc)
    d = ImageDraw.Draw(img)
    d.polygon([pt(x,y) for x,y in [(294,652),(294,376),(382,376),(512,514),(642,376),(730,376),(730,652),(648,652),(648,492),(512,626),(376,492),(376,652)]], fill=(255,255,255,255))
    d.polygon([pt(480,366), pt(480,444), pt(554,405)], fill=(255,255,255,255))
    return img

full = draw_logo(False)
fg = draw_logo(True)
rmask = Image.new("L", full.size, 0)
ImageDraw.Draw(rmask).ellipse([0, 0, 1023, 1023], fill=255)
rnd = Image.new("RGBA", full.size, (0, 0, 0, 0))
rnd.paste(full, (0, 0), rmask)

res = "android/app/src/main/res"
sizes = {"mdpi": (48, 108), "hdpi": (72, 162), "xhdpi": (96, 216), "xxhdpi": (144, 324), "xxxhdpi": (192, 432)}
for den, (s, fs) in sizes.items():
    p = f"{res}/mipmap-{den}"
    os.makedirs(p, exist_ok=True)
    full.resize((s, s), Image.Resampling.LANCZOS).save(f"{p}/ic_launcher.png")
    rnd.resize((s, s), Image.Resampling.LANCZOS).save(f"{p}/ic_launcher_round.png")
    fg.resize((fs, fs), Image.Resampling.LANCZOS).save(f"{p}/ic_launcher_foreground.png")

bg = f"{res}/values/ic_launcher_background.xml"
os.makedirs(os.path.dirname(bg), exist_ok=True)
open(bg, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#101014</color></resources>\n')
print("ICONS GENERATED OK")
