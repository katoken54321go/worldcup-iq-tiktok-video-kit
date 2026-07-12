import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

import generate_worldcup_iq_fifth_videos as base
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_thirtieth_post_canada_qatar"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_30_canada_qatar"

W, H, FPS = base.W, base.H, base.FPS
NUMBER = "30"
DAY = "DAY 15"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

MATCH = {
    "number": NUMBER,
    "score": "CANADA 6-0 QATAR",
    "day": DAY,
    "accent": (239, 48, 54),
    "gold": (255, 213, 65),
    "hero_name": "JONATHAN DAVID",
    "hero_asset": ASSET_DIR / "jonathan_david_lille_cc0.jpg",
    "hero_credit": "Photo: Steffen Prößdorf, CC0, via Wikimedia Commons",
    "sources": [
        "Guardian match report: https://www.theguardian.com/football/2026/jun/18/canada-qatar-world-cup-2026-group-b-match-report",
        "Opta Analyst stats and goal timeline: https://theanalyst.com/articles/canada-vs-qatar-stats-world-cup-2026-live",
        "Al Jazeera live report: https://www.aljazeera.com/sports/liveblog/2026/6/18/live-canada-vs-qatar-fifa-world-cup-2026",
        "Jonathan David image: https://commons.wikimedia.org/wiki/File:Jonathan_David_asse_losc_2425_(cropped).jpg",
        "Canada team image: https://commons.wikimedia.org/wiki/File:-_Canada_vs_Panama.jpg",
    ],
}

VOICE_INSTRUCTIONS = {
    "ja": (
        base.BASE_INSTRUCTIONS
        + "ジョナサン・デイヴィッド、サイル・ラリン、ネイサン・サリバ、イスマエル・コネは自然な日本語で明瞭に読んでください。"
    ),
    "zh": (
        "请用热情、有力量、清晰的中文男体育主持人口吻朗读。节奏要有世界杯赛后节目的期待感，"
        "但不要过度喊叫，也不要太快。第一句要特别有冲击力。人名请读得清楚自然。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong and pronounce player names carefully."
    ),
}

LANG = {
    "ja": {
        "suffix": "japanese",
        "font_lang": "ja",
        "footer": "W杯サッカーIQラボ",
        "hook": "デイヴィッド、圧巻のハット！",
        "cover_text": "デイヴィッド衝撃ハット\nカナダ歴史的6発",
        "cover_kicker": "カナダ 6-0 カタール",
        "titles": ["デイヴィッドが試合を壊す", "崩した形はセカンドボール", "数字は圧倒、でも負傷は心配"],
        "bodies": [
            "ラリン先制からデイヴィッド2発\n最後は90+2分にハット完成",
            "こぼれ球を逃さない\n中央の反応速度で差をつけた",
            "シュート32本、枠内10本、xG4.46\nただしコネの負傷は心配です",
        ],
        "tts_segments": [
            "カナダ、ついにワールドカップ初勝利です！ カタールを六対ゼロで圧倒し、ジョナサン・デイヴィッドがハットトリックを達成しました。",
            "十六分にサイル・ラリンが先制。そこからデイヴィッドが前半に二発。こぼれ球への反応と、ゴール前の冷静さが光りました。",
            "六十四分にネイサン・サリバ、七十五分にオウンゴール。そして九十分プラス二分、デイヴィッドが三点目を押し込みます。",
            "カナダはシュート三十二本、枠内十本、xG四点四六。開催国の歴史的勝利です。ただし、コネの負傷は本当に心配です。",
        ],
        "upload_text": (
            "カナダがカタールに6-0で歴史的勝利。\n\n"
            "ジョナサン・デイヴィッドがハットトリック、ラリンとサリバも得点し、開催国カナダがワールドカップ初勝利をつかみました。\n"
            "カナダはシュート32本、枠内10本、xG4.46。カタールは2人退場で苦しい展開に。\n\n"
            "大勝はおめでたい一方で、コネの負傷は心配です。\n\n"
            "#カナダ代表 #カタール代表 #ジョナサンデイヴィッド #ワールドカップ #W杯 #サッカー解説 #試合分析 "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "font_lang": "zh",
        "footer": "世界杯足球IQ实验室",
        "hook": "戴维上演帽子戏法！",
        "cover_text": "戴维帽子戏法\n加拿大6球狂胜",
        "cover_kicker": "加拿大6比0卡塔尔",
        "titles": ["戴维摧毁比赛", "关键在第二落点", "数据压制 但伤情令人担心"],
        "bodies": [
            "拉林先开纪录 戴维连进两球\n补时阶段完成帽子戏法",
            "禁区内二点反应更快\n加拿大把混战变成进球",
            "32脚射门 10次射正 xG4.46\n但科内受伤令人担心",
        ],
        "tts_segments": [
            "加拿大终于拿到世界杯首胜！他们六比零大胜卡塔尔，乔纳森·戴维完成帽子戏法。",
            "第十六分钟，赛尔·拉林先开纪录。随后戴维在上半场连进两球，禁区里的反应速度非常关键。",
            "第六十四分钟，内森·萨利巴扩大比分。第七十五分钟出现乌龙球。补时阶段，戴维打进第三球。",
            "加拿大全场三十二脚射门，十次射正，xG达到四点四六。东道主值得祝贺，但科内受伤令人担心。",
        ],
        "upload_text": (
            "加拿大6比0击败卡塔尔，拿到队史世界杯首胜。\n\n"
            "乔纳森·戴维上演帽子戏法，拉林和萨利巴也取得进球。\n"
            "加拿大32脚射门、10次射正、xG达到4.46。卡塔尔两人被罚下，比赛后段非常艰难。\n\n"
            "大胜值得祝贺，但科内受伤也令人担心。\n\n"
            "#加拿大队 #卡塔尔队 #乔纳森戴维 #世界杯 #足球解说 #赛后分析 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "font_lang": "en",
        "footer": "World Cup IQ Lab",
        "hook": "Jonathan David hat trick!",
        "cover_text": "DAVID HAT TRICK\nCANADA HIT SIX",
        "cover_kicker": "Canada 6-0 Qatar",
        "titles": ["Jonathan David takes over", "The second ball killed Qatar", "Huge numbers, one concern"],
        "bodies": [
            "Larin opened it, David scored twice\nThe third arrived in stoppage time",
            "Loose balls in the box\nCanada reacted first again and again",
            "32 shots, 10 on target, 4.46 xG\nBut Ismael Kone's injury matters",
        ],
        "tts_segments": [
            "Canada have their first ever World Cup win! A six nil statement over Qatar, powered by a Jonathan David hat trick.",
            "Cyle Larin opened the scoring in the sixteenth minute. Then David struck twice before halftime, reacting quickest inside the box.",
            "Nathan Saliba made it four, an own goal followed, and David completed the hat trick in stoppage time.",
            "Canada finished with thirty two shots, ten on target, and four point four six expected goals. Historic win, but Ismael Kone's injury is the concern.",
        ],
        "upload_text": (
            "Canada beat Qatar 6-0 for their first ever World Cup win.\n\n"
            "Jonathan David scored a hat trick, with Cyle Larin and Nathan Saliba also on the scoresheet.\n"
            "Canada produced 32 shots, 10 on target and 4.46 xG, while Qatar finished with two red cards.\n\n"
            "A historic win, but Ismael Kone's injury is the concern going forward.\n\n"
            "#Canada #Qatar #JonathanDavid #WorldCup #SoccerAnalysis #WorldCupIQLab "
            + REQUIRED_HASHTAGS
        ),
    },
}


def font_for(lang, size):
    base.set_language_fonts(lang)
    return base.font(size)


def fitted(draw, lang, text, width, size, minimum=18, stroke=3, spacing=8):
    base.set_language_fonts(lang)
    return base.fitted_font(draw, text, width, size, min_size=minimum, stroke=stroke, spacing=spacing)


def center(draw, lang, text, y, width, size, fill, stroke=4, minimum=20, spacing=8):
    fnt = fitted(draw, lang, text, width, size, minimum=minimum, stroke=stroke, spacing=spacing)
    base.draw_center(draw, text, y, fnt, fill=fill, stroke=stroke, spacing=spacing)


def cover_crop(path, size, focus_x=0.5, focus_y=0.15, zoom=1.0):
    image = Image.open(path).convert("RGB")
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih) * zoom
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus_x)
    top = int((image.height - th) * focus_y)
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def add_gradient(image, top=120, bottom=230):
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(H):
        alpha = max(int(top * max(0, 1 - y / 360)), int(bottom * max(0, (y - 620) / 540)))
        if alpha:
            draw.line((0, y, W, y), fill=(0, 0, 0, min(235, alpha)))
    draw.rectangle((0, 0, W, 76), fill=(0, 0, 0, 210))
    return Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")


def draw_header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    base.set_language_fonts(spec["font_lang"])
    draw.text((22, 20), spec["footer"], font=base.font(24), fill=(255, 255, 255))
    day_font = fitted(draw, "en", DAY, 120, 24, minimum=18, stroke=1)
    tw, _ = base.text_size(draw, DAY, day_font, stroke=1)
    draw.text((W - tw - 22, 20), DAY, font=day_font, fill=MATCH["gold"], stroke_width=1, stroke_fill="black")


def draw_maple_flag(draw, x, y, scale=1.0):
    w, h = int(152 * scale), int(84 * scale)
    draw.rounded_rectangle((x, y, x + w, y + h), radius=int(8 * scale), fill="white", outline=MATCH["accent"], width=max(2, int(3 * scale)))
    bar = int(w * 0.24)
    draw.rectangle((x, y, x + bar, y + h), fill=MATCH["accent"])
    draw.rectangle((x + w - bar, y, x + w, y + h), fill=MATCH["accent"])
    cx, cy = x + w / 2, y + h / 2
    leaf = [
        (cx, cy - 28 * scale),
        (cx + 8 * scale, cy - 9 * scale),
        (cx + 28 * scale, cy - 17 * scale),
        (cx + 18 * scale, cy - 1 * scale),
        (cx + 33 * scale, cy + 4 * scale),
        (cx + 11 * scale, cy + 9 * scale),
        (cx + 15 * scale, cy + 28 * scale),
        (cx, cy + 14 * scale),
        (cx - 15 * scale, cy + 28 * scale),
        (cx - 11 * scale, cy + 9 * scale),
        (cx - 33 * scale, cy + 4 * scale),
        (cx - 18 * scale, cy - 1 * scale),
        (cx - 28 * scale, cy - 17 * scale),
        (cx - 8 * scale, cy - 9 * scale),
    ]
    draw.polygon(leaf, fill=MATCH["accent"])


def background():
    image = Image.new("RGB", (W, H), (4, 15, 18))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(5 + 18 * t), int(18 + 28 * t), int(22 + 18 * t)))
    draw.rectangle((0, 790, W, H), fill=(6, 64, 42))
    for x in range(-120, W + 120, 74):
        draw.line((x, 800, x - 130, H), fill=(60, 125, 83), width=2)
    for y in range(840, H, 78):
        draw.line((0, y, W, y), fill=(60, 125, 83), width=2)
    for x in range(-80, W + 120, 118):
        draw.line((x, 88, x + 360, 720), fill=(150, 16, 28), width=5)
        draw.line((x + 12, 88, x + 372, 720), fill=(245, 245, 245), width=2)
    return image


def cover_frame(spec):
    base.set_language_fonts(spec["font_lang"])
    photo = cover_crop(MATCH["hero_asset"], (W, H), focus_x=0.50, focus_y=0.0, zoom=1.25)
    photo = ImageEnhance.Contrast(photo).enhance(1.12)
    photo = ImageEnhance.Color(photo).enhance(1.08)
    image = add_gradient(photo, top=170, bottom=245)
    draw = ImageDraw.Draw(image)
    draw_header(draw, spec)
    draw_maple_flag(draw, 36, 104, 0.78)
    center(draw, spec["font_lang"], spec["hook"], 94, W - 38, 52, MATCH["gold"], stroke=5, minimum=28)
    base.draw_panel(draw, (42, 178, W - 42, 250), fill=(0, 0, 0), outline=MATCH["accent"], width=4, radius=14)
    center(draw, spec["font_lang"], spec["cover_kicker"], 194, W - 100, 36, "white", stroke=3, minimum=20)
    base.draw_panel(draw, (40, 862, W - 40, 1058), fill=(0, 0, 0), outline=MATCH["gold"], width=5, radius=18)
    center(draw, spec["font_lang"], spec["cover_text"], 894, W - 100, 52, "white", stroke=5, minimum=28, spacing=10)
    center(draw, "en", "JONATHAN DAVID", 1082, W - 90, 34, MATCH["gold"], stroke=3, minimum=21)
    draw.text((W - 290, H - 24), MATCH["hero_credit"], font=font_for("en", 10), fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    return image


def draw_arrow(draw, start, end, fill, width=8):
    draw.line((start, end), fill=fill, width=width)
    sx, sy = start
    ex, ey = end
    dx, dy = ex - sx, ey - sy
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    head = [(ex, ey), (ex - ux * 24 + px * 11, ey - uy * 24 + py * 11), (ex - ux * 24 - px * 11, ey - uy * 24 - py * 11)]
    draw.polygon(head, fill=fill)


def pitch_point(box, px, py):
    x1, y1, x2, y2 = box
    return x1 + px * (x2 - x1), y1 + py * (y2 - y1)


def pitch(draw, mode):
    box = (58, 218, W - 58, 682)
    x1, y1, x2, y2 = box
    white = (235, 245, 235)
    draw.rounded_rectangle(box, radius=16, fill=(18, 105, 66), outline=white, width=4)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.line((cx, y1, cx, y2), fill=white, width=2)
    draw.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=white, width=2)
    draw.rectangle((x1, cy - 92, x1 + 70, cy + 92), outline=white, width=3)
    draw.rectangle((x2 - 70, cy - 92, x2, cy + 92), outline=white, width=3)
    yellow, red, blue = MATCH["gold"], MATCH["accent"], (64, 137, 238)

    if mode == "second_ball":
        events = [
            ("SHOT BLOCKED", (0.23, 0.58), (0.57, 0.50), white),
            ("LOOSE BALL", (0.57, 0.50), (0.72, 0.45), yellow),
            ("DAVID", (0.72, 0.45), (0.94, 0.45), yellow),
        ]
    elif mode == "numbers":
        events = [
            ("32 SHOTS", (0.18, 0.35), (0.82, 0.35), yellow),
            ("10 ON TARGET", (0.22, 0.52), (0.82, 0.52), white),
            ("4.46 xG", (0.26, 0.69), (0.82, 0.69), yellow),
        ]
    else:
        events = [
            ("16' LARIN", (0.18, 0.38), (0.86, 0.40), yellow),
            ("DAVID x3", (0.22, 0.58), (0.88, 0.50), yellow),
            ("SALIBA", (0.25, 0.74), (0.76, 0.66), white),
        ]

    for label, start_p, end_p, color in events:
        start = pitch_point(box, *start_p)
        end = pitch_point(box, *end_p)
        draw_arrow(draw, start, end, color)
        sx, sy = start
        ex, ey = end
        draw.ellipse((sx - 12, sy - 12, sx + 12, sy + 12), fill=blue, outline=white, width=3)
        draw.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=red, outline=white, width=3)
        fnt = fitted(draw, "en", label, 185, 20, minimum=12, stroke=2)
        label_w, _ = base.text_size(draw, label, fnt, stroke=2)
        lx = max(x1 + 12, min(x2 - label_w - 12, ex - label_w / 2))
        ly = max(y1 + 12, min(y2 - 28, ey - 46))
        draw.text((lx, ly), label, font=fnt, fill="white", stroke_width=2, stroke_fill="black")


def timeline(draw):
    items = [("16'", "LARIN"), ("34'", "DAVID"), ("45+1'", "DAVID"), ("64'", "SALIBA"), ("75'", "OG"), ("90+2'", "DAVID")]
    x0, y0 = 54, 248
    for i, (minute, name) in enumerate(items):
        y = y0 + i * 78
        draw.line((106, y + 24, 106, y + 78), fill=(255, 255, 255), width=2)
        draw.ellipse((88, y + 6, 124, y + 42), fill=MATCH["accent"], outline="white", width=3)
        min_font = fitted(draw, "en", minute, 92, 29, minimum=18, stroke=2)
        draw.text((145, y + 2), minute, font=min_font, fill=MATCH["gold"], stroke_width=2, stroke_fill="black")
        name_font = fitted(draw, "en", name, 390, 30, minimum=18, stroke=2)
        draw.text((260, y + 3), name, font=name_font, fill="white", stroke_width=2, stroke_fill="black")


def stat_cards(draw):
    stats = [("32", "SHOTS"), ("10", "ON TARGET"), ("4.46", "xG"), ("2", "QATAR REDS")]
    positions = [(58, 248), (384, 248), (58, 490), (384, 490)]
    for (value, label), (x, y) in zip(stats, positions):
        base.draw_panel(draw, (x, y, x + 278, y + 178), fill=(0, 0, 0), outline=MATCH["gold"], width=4, radius=16)
        vf = fitted(draw, "en", value, 220, 58, minimum=36, stroke=4)
        tw, _ = base.text_size(draw, value, vf, stroke=4)
        draw.text((x + (278 - tw) / 2, y + 32), value, font=vf, fill=MATCH["gold"], stroke_width=4, stroke_fill="black")
        lf = fitted(draw, "en", label, 230, 26, minimum=17, stroke=2)
        tw, _ = base.text_size(draw, label, lf, stroke=2)
        draw.text((x + (278 - tw) / 2, y + 116), label, font=lf, fill="white", stroke_width=2, stroke_fill="black")


def body_box(draw, spec, text):
    base.draw_panel(draw, (52, 826, W - 52, 1052), fill=(0, 0, 0), outline=(255, 255, 255), width=3, radius=18)
    center(draw, spec["font_lang"], text, 872, W - 120, 36, "white", stroke=3, minimum=23, spacing=12)


def scene_frame(spec, scene_idx, progress):
    if scene_idx == 0:
        return cover_frame(spec)

    base.set_language_fonts(spec["font_lang"])
    image = background()
    draw = ImageDraw.Draw(image)
    draw_header(draw, spec)
    center(draw, spec["font_lang"], spec["titles"][scene_idx - 1], 94, W - 42, 45, MATCH["gold"], stroke=4, minimum=25)
    base.draw_panel(draw, (48, 164, W - 48, 228), fill=(0, 0, 0), outline=MATCH["accent"], width=4, radius=14)
    center(draw, spec["font_lang"], spec["cover_kicker"], 178, W - 100, 32, "white", stroke=3, minimum=20)

    if scene_idx == 1:
        timeline(draw)
    elif scene_idx == 2:
        pitch(draw, "second_ball")
    elif scene_idx == 3:
        stat_cards(draw)
    else:
        pitch(draw, "summary")
        draw_maple_flag(draw, 276, 690, 1.12)

    body_box(draw, spec, spec["bodies"][scene_idx - 1])
    base.draw_panel(draw, (64, 1086, W - 64, 1164), fill=(0, 0, 0), outline=MATCH["gold"], width=4, radius=15)
    center(draw, "en", "GOAL SCENE BREAKDOWN", 1108, W - 140, 29, MATCH["gold"], stroke=2, minimum=17)
    draw.text((W - 210, H - 24), "Sources: Guardian / Opta Analyst", font=font_for("en", 12), fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    return image


def make_video(lang, spec, durations):
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    cached_frames = [scene_frame(spec, min(scene_idx, 4), 0.0) for scene_idx in range(len(durations))]
    writer = imageio.get_writer(
        temp,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            source = cached_frames[scene_idx]
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                zoom = 1.0 + 0.007 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = source.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(frame.crop((left, top, left + W, top + H))))
    finally:
        writer.close()

    thumb = cover_frame(spec)
    thumb.save(OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(spec, video, audio):
    output = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_openai_tts_synced.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(video),
            "-i",
            str(audio),
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "copy",
            "-c:a",
            "copy",
            "-shortest",
            "-movflags",
            "+faststart",
            str(output),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    return output


def concatenate_tts(lang, audio_paths):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    combined = OUT_DIR / f"_{lang}_scenes_combined.m4a"
    command = [ffmpeg, "-y"]
    for path in audio_paths:
        command += ["-i", str(path)]
    filters = []
    labels = []
    for idx in range(len(audio_paths)):
        label = f"s{idx}"
        pad = "apad=pad_dur=0.18" if idx < len(audio_paths) - 1 else "anull"
        filters.append(f"[{idx}:a]{pad}[{label}]")
        labels.append(f"[{label}]")
    filters.append(f"{''.join(labels)}concat=n={len(audio_paths)}:v=0:a=1[outa]")
    command += ["-filter_complex", ";".join(filters), "-map", "[outa]", "-c:a", "aac", "-b:a", "160k", str(combined)]
    try:
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as exc:
        if combined.exists() and base.media_duration(ffmpeg, combined) > 0:
            print(f"ffmpeg returned {exc.returncode}, but {combined.name} is readable; continuing.")
        else:
            if exc.stderr:
                print(exc.stderr.decode("utf-8", errors="replace")[-1200:], file=sys.stderr)
            raise
    for path in audio_paths:
        path.unlink(missing_ok=True)
    return combined


def write_text_outputs(timing):
    timing_path = OUT_DIR / "sync_timing.json"
    if timing_path.exists():
        try:
            merged_timing = json.loads(timing_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            merged_timing = {}
    else:
        merged_timing = {}
    merged_timing.update(timing)

    for spec in LANG.values():
        path = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_upload_text.txt"
        path.write_text(spec["upload_text"], encoding="utf-8")
        if REQUIRED_HASHTAGS not in spec["upload_text"]:
            raise RuntimeError(f"Required hashtags missing from {path.name}")

    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Texts",
                "",
                f"- Japanese: `worldcup_iq_{NUMBER}_japanese_openai_tts_synced.mp4` / `worldcup_iq_{NUMBER}_japanese_upload_text.txt`",
                f"- Chinese: `worldcup_iq_{NUMBER}_chinese_openai_tts_synced.mp4` / `worldcup_iq_{NUMBER}_chinese_upload_text.txt`",
                f"- English: `worldcup_iq_{NUMBER}_english_openai_tts_synced.mp4` / `worldcup_iq_{NUMBER}_english_upload_text.txt`",
                "",
            ]
        ),
        encoding="utf-8",
    )
    timing_path.write_text(json.dumps(merged_timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "sources.md").write_text("\n".join(f"- {source}" for source in MATCH["sources"]) + "\n", encoding="utf-8")
    write_upload_workflow_files(OUT_DIR, timing=merged_timing, default_schedule_time="19:30")


def main():
    base.OUT_DIR = OUT_DIR
    key = base.api_key()
    selected = sys.argv[1:] or list(LANG)
    unknown = [lang for lang in selected if lang not in LANG]
    if unknown:
        raise SystemExit(f"Unknown language key(s): {', '.join(unknown)}")

    timing = {}
    outputs = []
    for lang in selected:
        spec = dict(LANG[lang])
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        durations = [duration + (0.18 if idx < len(speech_durations) - 1 else 0.0) for idx, duration in enumerate(speech_durations)]
        validate_video_duration(sum(durations), f"canada_qatar {lang} narration")
        video = make_video(lang, spec, durations)
        audio = concatenate_tts(lang, audio_paths)
        output = mux(spec, video, audio)
        duration = base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
        validate_video_duration(duration, output.name)
        outputs.append(output)
        cursor = 0.0
        timing[lang] = []
        for idx, duration_part in enumerate(durations):
            timing[lang].append(
                {
                    "scene": idx + 1,
                    "start_seconds": round(cursor, 2),
                    "end_seconds": round(cursor + duration_part, 2),
                    "duration_seconds": round(duration_part, 2),
                    "narration": spec["tts_segments"][idx],
                }
            )
            cursor += duration_part
        print(f"  -> {output.name} ({duration:.2f}s)")

    write_text_outputs(timing)
    print(f"Created {len(outputs)} video(s) in {OUT_DIR}")


if __name__ == "__main__":
    main()
