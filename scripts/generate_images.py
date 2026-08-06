"""
ポートフォリオLP用のオリジナル装飾画像を生成するスクリプト。
外部素材は使用せず、PILの描画機能のみで抽象的なゴールド×チャコールのビジュアルを作成する。
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageOps

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "src", "assets", "images")
os.makedirs(OUT_DIR, exist_ok=True)

CHARCOAL = (42, 39, 36)
CHARCOAL_DEEP = (20, 18, 16)
IVORY = (242, 237, 230)
GOLD = (201, 166, 107)
GOLD_LIGHT = (224, 199, 150)
GOLD_DEEP = (152, 122, 74)

random.seed(7)


def vertical_gradient(size, top, bottom):
    w, h = size
    base = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        r = round(top[0] + (bottom[0] - top[0]) * t)
        g = round(top[1] + (bottom[1] - top[1]) * t)
        b = round(top[2] + (bottom[2] - top[2]) * t)
        base.putpixel((0, y), (r, g, b))
    return base.resize((w, h))


def radial_vignette(size, color, strength=0.55):
    w, h = size
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    cx, cy = w / 2, h * 0.42
    max_r = math.hypot(max(cx, w - cx), max(cy, h - cy))
    steps = 60
    for i in range(steps, 0, -1):
        r = max_r * i / steps
        alpha = int(255 * strength * (i / steps))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=alpha)
    overlay = Image.new("RGB", size, color)
    return overlay, mask


def add_sparkles(draw, size, count, color, min_r=1, max_r=3):
    w, h = size
    for _ in range(count):
        x = random.uniform(0, w)
        y = random.uniform(0, h)
        r = random.uniform(min_r, max_r)
        a = random.randint(60, 180)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=color + (a,))


def gold_arc_motif(size, center, radius, width_px, span=(200, 340), color=GOLD, alpha=200):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = center
    d.arc(
        [cx - radius, cy - radius, cx + radius, cy + radius],
        start=span[0],
        end=span[1],
        fill=color + (alpha,),
        width=width_px,
    )
    return img


def make_hero(path, size=(1920, 1440)):
    w, h = size
    base = vertical_gradient(size, (36, 33, 30), CHARCOAL_DEEP)
    vg_overlay, vg_mask = radial_vignette(size, (10, 9, 8), strength=0.5)
    base = Image.composite(vg_overlay, base, vg_mask.point(lambda p: int(p * 0.4)))

    sparkle_layer = Image.new("RGBA", size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sparkle_layer)
    add_sparkles(sd, size, 140, GOLD, 0.6, 2.2)
    base = Image.alpha_composite(base.convert("RGBA"), sparkle_layer)

    # 大きな金の弧を複数重ねて、上品な"抱擁"のようなモチーフに
    motifs = Image.new("RGBA", size, (0, 0, 0, 0))
    cx, cy = w * 0.62, h * 0.5
    for i, (rad, sp, wd, al) in enumerate(
        [
            (w * 0.42, (150, 300), 2, 130),
            (w * 0.50, (160, 260), 1, 90),
            (w * 0.34, (200, 320), 3, 160),
        ]
    ):
        arc = gold_arc_motif(size, (cx, cy), rad, wd, sp, GOLD, al)
        motifs = Image.alpha_composite(motifs, arc)

    # 花びら風の楕円モチーフ(ネイルチップの抽象表現)
    petals = Image.new("RGBA", size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(petals)
    px, py = w * 0.78, h * 0.38
    for i in range(5):
        ang = i * (360 / 5)
        rad = math.radians(ang)
        ox = px + math.cos(rad) * 70
        oy = py + math.sin(rad) * 70
        ew, eh = 130, 70
        petal = Image.new("RGBA", (ew * 2, eh * 2), (0, 0, 0, 0))
        pdd = ImageDraw.Draw(petal)
        pdd.ellipse([0, 0, ew * 2, eh * 2], outline=GOLD + (150,), width=2)
        petal = petal.rotate(ang, expand=True)
        petals.alpha_composite(petal, (int(ox - petal.width / 2), int(oy - petal.height / 2)))

    result = Image.alpha_composite(base, motifs)
    result = Image.alpha_composite(result, petals)
    result = result.convert("RGB")
    result = result.filter(ImageFilter.GaussianBlur(0.4))
    result.save(path, "WEBP", quality=82, method=6)
    print("saved", path, result.size)


NAIL_PALETTES = [
    ("gallery-01", [(201, 166, 107), (152, 122, 74), (20, 18, 16)]),
    ("gallery-02", [(122, 32, 42), (201, 166, 107), (42, 39, 36)]),
    ("gallery-03", [(242, 237, 230), (201, 166, 107), (196, 188, 176)]),
    ("gallery-04", [(37, 61, 48), (201, 166, 107), (20, 18, 16)]),
    ("gallery-05", [(20, 18, 16), (201, 166, 107), (99, 84, 63)]),
    ("gallery-06", [(70, 40, 74), (201, 166, 107), (42, 39, 36)]),
]


def rounded_nail_mask(size, radius_ratio=0.42):
    w, h = size
    mask = Image.new("L", size, 0)
    d = ImageDraw.Draw(mask)
    r = int(min(w, h) * radius_ratio)
    d.rounded_rectangle([w * 0.14, h * 0.10, w * 0.86, h * 0.92], radius=r, fill=255)
    return mask


def make_gallery_image(path, palette, size=(900, 900)):
    w, h = size
    bg = Image.new("RGB", size, CHARCOAL_DEEP)
    grad = vertical_gradient(size, palette[2], palette[0])
    nail_mask = rounded_nail_mask(size)
    canvas = Image.composite(grad, bg, nail_mask)

    # ハイライトの光沢
    gloss = Image.new("RGBA", size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(gloss)
    gd.ellipse([w * 0.18, h * 0.06, w * 0.62, h * 0.42], fill=(255, 255, 255, 35))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), Image.composite(gloss, Image.new("RGBA", size, (0, 0, 0, 0)), nail_mask))

    # ゴールドのアクセントライン
    line_layer = Image.new("RGBA", size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(line_layer)
    ld.line([w * 0.2, h * 0.78, w * 0.8, h * 0.62], fill=palette[1] + (220,), width=6)
    ld.ellipse([w * 0.74, h * 0.56, w * 0.86, h * 0.68], fill=palette[1] + (255,))
    canvas = Image.alpha_composite(canvas, Image.composite(line_layer, Image.new("RGBA", size, (0, 0, 0, 0)), nail_mask))

    # 背景のうっすらしたビネット
    outer = Image.new("RGB", size, CHARCOAL_DEEP)
    final = Image.composite(canvas.convert("RGB"), outer, nail_mask.point(lambda p: 255 if p > 0 else 40))

    sparkle_layer = Image.new("RGBA", size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sparkle_layer)
    add_sparkles(sd, size, 30, GOLD_LIGHT, 0.6, 1.6)
    final = Image.alpha_composite(final.convert("RGBA"), sparkle_layer).convert("RGB")

    final.save(path, "WEBP", quality=84, method=6)
    print("saved", path, final.size)


def make_favicon(path, size=(256, 256)):
    w, h = size
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, w, h], fill=CHARCOAL + (255,))
    d.ellipse([w * 0.28, h * 0.28, w * 0.72, h * 0.72], outline=GOLD + (255,), width=6)
    d.ellipse([w * 0.46, h * 0.46, w * 0.54, h * 0.54], fill=GOLD + (255,))
    img.save(path, "PNG")
    print("saved", path, img.size)


if __name__ == "__main__":
    make_hero(os.path.join(OUT_DIR, "hero.webp"))
    for name, palette in NAIL_PALETTES:
        make_gallery_image(os.path.join(OUT_DIR, f"{name}.webp"), palette)
    make_favicon(os.path.join(os.path.dirname(__file__), "..", "public", "favicon.png"))
