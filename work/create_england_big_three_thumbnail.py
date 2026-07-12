from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from language_fonts import resolve_font_path


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_twentyseventh_post_england_croatia"
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_27_england_croatia"
W, H = 720, 1280

PLAYERS = [
    {
        "name": "BELLINGHAM",
        "path": ASSET_DIR / "jude_bellingham_england_action_cropped_cc.jpg",
        "box": (18, 256, 226, 800),
        "focus": (0.52, 0.00),
        "zoom": 1.12,
        "label": "GOAL",
    },
    {
        "name": "KANE",
        "path": ASSET_DIR / "harry_kane_action_cc.jpg",
        "box": (236, 214, 484, 826),
        "focus": (0.48, 0.00),
        "zoom": 1.42,
        "label": "2 GOALS",
    },
    {
        "name": "RASHFORD",
        "path": ASSET_DIR / "marcus_rashford_england_2018_cc.jpg",
        "box": (494, 256, 702, 800),
        "focus": (0.50, 0.00),
        "zoom": 1.02,
        "label": "SEALER",
    },
]

TEXT = {
    "japanese": {
        "lang": "ja",
        "top": "爆発のイングランドBIG3",
        "middle": "ケイン ベリンガム ラッシュフォード",
        "score": "ENGLAND 4-2 CROATIA",
    },
    "chinese": {
        "lang": "zh",
        "top": "英格兰三巨头爆发",
        "middle": "凯恩 贝林厄姆 拉什福德",
        "score": "ENGLAND 4-2 CROATIA",
    },
    "english": {
        "lang": "en",
        "top": "ENGLAND BIG THREE EXPLODE",
        "middle": "KANE  BELLINGHAM  RASHFORD",
        "score": "ENGLAND 4-2 CROATIA",
    },
}


def font(lang, size):
    return ImageFont.truetype(resolve_font_path(lang), size=size)


try:
    from PIL import ImageFont
except ImportError as exc:
    raise SystemExit(exc)


def cover_crop(path, size, focus, zoom=1.0):
    image = Image.open(path).convert("RGB")
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih) * zoom
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus[0])
    top = int((image.height - th) * focus[1])
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def text_size(draw, text, fnt, stroke=0):
    box = draw.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def fitted(draw, text, lang, max_width, start, minimum=18, stroke=3):
    for size in range(start, minimum - 1, -2):
        fnt = font(lang, size)
        if text_size(draw, text, fnt, stroke=stroke)[0] <= max_width:
            return fnt
    return font(lang, minimum)


def center(draw, text, y, fnt, fill, stroke=4):
    w, _ = text_size(draw, text, fnt, stroke=stroke)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def make_background():
    image = Image.new("RGB", (W, H), (3, 14, 18))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(5 + 10 * t), int(18 + 42 * t), int(24 + 28 * t)))
    for r in range(520, 80, -22):
        a = r / 520
        col = (int(255 * a * 0.20), int(213 * a * 0.20), int(65 * a * 0.20))
        draw.ellipse((360 - r, 390 - r, 360 + r, 390 + r), outline=col, width=4)
    for i in range(-260, 850, 52):
        draw.line((i, 155, i + 420, 965), fill=(65, 102, 132), width=3)
    for i in range(-160, 920, 96):
        draw.line((i, 720, i + 320, 100), fill=(190, 18, 42), width=5)
        draw.line((i + 13, 720, i + 333, 100), fill=(255, 255, 255), width=2)
    return image


def paste_player(canvas, player, index):
    x1, y1, x2, y2 = player["box"]
    photo = cover_crop(player["path"], (x2 - x1, y2 - y1), player["focus"], player.get("zoom", 1.0))
    photo = ImageEnhance.Contrast(photo).enhance(1.12)
    photo = ImageEnhance.Color(photo).enhance(1.10)
    mask = Image.new("L", photo.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, photo.width, photo.height), radius=20, fill=255)
    shadow = Image.new("RGBA", photo.size, (0, 0, 0, 180))
    canvas.paste(shadow, (x1 + 8, y1 + 10), mask.filter(ImageFilter.GaussianBlur(7)))
    if index != 1:
        photo = photo.rotate(-2 if index == 0 else 2, resample=Image.Resampling.BICUBIC, expand=False)
    canvas.paste(photo, (x1, y1), mask)
    draw = ImageDraw.Draw(canvas)
    outline = (255, 213, 65, 255) if index == 1 else (255, 255, 255, 255)
    draw.rounded_rectangle((x1, y1, x2, y2), radius=20, outline=outline, width=5)
    draw.rectangle((x1 + 4, y2 - 82, x2 - 4, y2 - 4), fill=(0, 0, 0, 215))
    name_font = fitted(draw, player["name"], "en", x2 - x1 - 22, 30, 15, stroke=2)
    draw.text((x1 + 12, y2 - 68), player["name"], font=name_font, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    label_font = fitted(draw, player["label"], "en", x2 - x1 - 22, 23, 13, stroke=2)
    draw.text((x1 + 12, y2 - 36), player["label"], font=label_font, fill=(255, 213, 65), stroke_width=2, stroke_fill=(0, 0, 0))


def make_thumbnail(suffix, spec):
    lang = spec["lang"]
    canvas = make_background().convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0, 255))
    draw.text((22, 20), "World Cup IQ Lab", font=font("en", 24), fill=(255, 255, 255))
    draw.text((W - 95, 20), "DAY 14", font=font("en", 24), fill=(255, 213, 65))
    big_font = font("en", 184)
    draw.text((68, 715), "4-2", font=big_font, fill=(255, 213, 65, 44), stroke_width=7, stroke_fill=(0, 0, 0, 70))
    draw.line((10, 836, W - 10, 760), fill=(255, 213, 65, 165), width=8)
    draw.line((20, 860, W - 20, 782), fill=(210, 16, 52, 170), width=5)
    for index, player in enumerate(PLAYERS):
        paste_player(canvas, player, index)
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dark)
    dd.rectangle((0, 0, W, 228), fill=(0, 0, 0, 115))
    dd.rectangle((0, 858, W, H), fill=(0, 0, 0, 185))
    canvas = Image.alpha_composite(canvas, dark)
    draw = ImageDraw.Draw(canvas)
    top_font = fitted(draw, spec["top"], lang, 666, 52, 27, stroke=5)
    center(draw, spec["top"], 98, top_font, (255, 213, 65), stroke=5)
    score_font = fitted(draw, spec["score"], "en", 650, 52, 25, stroke=4)
    center(draw, spec["score"], 896, score_font, (255, 255, 255), stroke=4)
    mid_font = fitted(draw, spec["middle"], lang, 650, 32, 18, stroke=3)
    center(draw, spec["middle"], 966, mid_font, (255, 213, 65), stroke=3)
    draw.rounded_rectangle((54, 1062, W - 54, 1160), radius=16, fill=(0, 0, 0), outline=(255, 213, 65), width=4)
    punch = "4 GOALS. ONE STATEMENT."
    punch_font = fitted(draw, punch, "en", 560, 36, 20, stroke=3)
    center(draw, punch, 1094, punch_font, (255, 255, 255), stroke=3)
    out = OUT_DIR / f"worldcup_iq_27_{suffix}_thumbnail.jpg"
    canvas.convert("RGB").save(out, quality=95)
    return out


def main():
    outputs = []
    for suffix, spec in TEXT.items():
        outputs.append(make_thumbnail(suffix, spec))
    source_note = (
        "\n## England Thumbnail Assets\n"
        "- Harry Kane: https://commons.wikimedia.org/wiki/File:Harry_Kane_in_Russia_2.jpg\n"
        "- Harry Kane action: https://commons.wikimedia.org/wiki/File:Harry_Kane_2018.jpg\n"
        "- Marcus Rashford: https://commons.wikimedia.org/wiki/File:Marcus_Rashford_2022-11-21_1.jpg\n"
        "- Marcus Rashford action: https://commons.wikimedia.org/wiki/File:Marcus_Rashford,_FWC_2018_-_Round_of_16_-_COL_v_ENG_-_Photo_106_(cropped).jpg\n"
        "- Marcus Rashford England kit: https://commons.wikimedia.org/wiki/File:Marcus_Rashford_2018-06-28_1.jpg\n"
        "- Jude Bellingham: https://commons.wikimedia.org/wiki/File:Jude_Bellingham_Birmingham_2019.jpg\n"
        "- Jude Bellingham England kit: https://commons.wikimedia.org/wiki/File:2022_FIFA_World_Cup_-_Bellingham_(cropped).jpg\n"
    )
    sources = OUT_DIR / "sources.md"
    text = sources.read_text(encoding="utf-8") if sources.exists() else ""
    if "England Thumbnail Assets" not in text:
        sources.write_text(text.rstrip() + "\n" + source_note, encoding="utf-8")
    else:
        additions = [
            "- Harry Kane action: https://commons.wikimedia.org/wiki/File:Harry_Kane_2018.jpg",
            "- Marcus Rashford action: https://commons.wikimedia.org/wiki/File:Marcus_Rashford,_FWC_2018_-_Round_of_16_-_COL_v_ENG_-_Photo_106_(cropped).jpg",
            "- Marcus Rashford England kit: https://commons.wikimedia.org/wiki/File:Marcus_Rashford_2018-06-28_1.jpg",
            "- Jude Bellingham England kit: https://commons.wikimedia.org/wiki/File:2022_FIFA_World_Cup_-_Bellingham_(cropped).jpg",
            "- Match facts: https://apnews.com/article/c1bca89bb4a4897fbfa57b2804608426",
        ]
        missing = [line for line in additions if line not in text]
        if missing:
            sources.write_text(text.rstrip() + "\n" + "\n".join(missing) + "\n", encoding="utf-8")
    for out in outputs:
        print(out)


if __name__ == "__main__":
    main()
