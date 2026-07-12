import asyncio
import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from language_fonts import resolve_font_path
from upload_workflow import write_upload_workflow_files
from video_rules import (
    is_japanese_language_key,
    prepare_tts_segments_for_language,
    validate_japanese_tts_pronunciations,
)


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_fifth_post"
OUT_DIR.mkdir(parents=True, exist_ok=True)
MATCH_ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / "worldcup_iq_05"
KEY_FILE = ROOT / ".openai_key"

W, H = 720, 1280
FPS = 24

EDGE_TTS_VOICES = {
    "ja": "ja-JP-KeitaNeural",
    "zh": "zh-CN-YunxiNeural",
    "en": "en-US-GuyNeural",
}
MODEL = "gpt-4o-mini-tts"
VOICE = "cedar"
VIDEO_SECONDS = 34.0

BASE_INSTRUCTIONS = (
    "明るく熱量の高い日本人男性スポーツMC風で話してください。"
    "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
    "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
    "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
    "特定の人物の声まねや口癖の再現はしないでください。"
    "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
)

REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"


FONT_PATH = resolve_font_path("ja")


@lru_cache(maxsize=None)
def font_for_path(size, path):
    return ImageFont.truetype(path, size=size)


def font(size):
    return font_for_path(size, str(FONT_PATH))


FONT_HOOK = font(60)
FONT_SCORE = font(112)
FONT_TITLE = font(46)
FONT_BODY = font(34)
FONT_STAT = font(40)
FONT_SMALL = font(25)
FONT_TINY = font(19)


def set_language_fonts(lang):
    global FONT_PATH, FONT_HOOK, FONT_SCORE, FONT_TITLE, FONT_BODY, FONT_STAT, FONT_SMALL, FONT_TINY
    FONT_PATH = resolve_font_path(lang)
    FONT_HOOK = font(60)
    FONT_SCORE = font(112)
    FONT_TITLE = font(46)
    FONT_BODY = font(34)
    FONT_STAT = font(40)
    FONT_SMALL = font(25)
    FONT_TINY = font(19)


LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "開幕戦、いきなり波乱。",
        "subtitle": "メキシコ 2-0 南アフリカ",
        "scene_titles": [
            "勝負を動かした1点目",
            "数的優位から追加点",
            "数字で見る開幕戦",
            "勝利の裏に残った後味",
        ],
        "scene_bodies": [
            "9分 キニョネス\n後方のミスを逃さず先制",
            "66分 ヒメネス\n右クロスを頭で仕留める",
            "退場 3人 / 観客 80,824人\nヒメネスは代表46得点",
            "南アフリカは9人で終了\n退場が多く、少し残念な開幕戦",
        ],
        "tts": (
            "開幕戦、いきなり波乱です！ メキシコが南アフリカを二対ゼロで下し、開催国として最高のスタートを切りました。 "
            "先制は九分。フリアン・キニョネスが南アフリカの後方でのミスを見逃さず、ワールドカップ最初のゴールを奪います。 "
            "五十分に南アフリカが一人退場すると、メキシコは数的優位を生かし、六十六分。右からのクロスをラウール・ヒメネスが頭で決めました。 "
            "ヒメネスは代表通算四十六得点。観客八万八百二十四人の前で、記憶に残る一撃です。 "
            "ただし退場は両チーム合わせて三人。南アフリカは九人で試合を終えました。勝敗は明確でも、十一人対十一人の駆け引きをもっと見たかった。少し残念さも残る開幕戦でした。"
        ),
        "tts_segments": [
            "開幕戦、いきなり波乱です！ メキシコが南アフリカを二対ゼロで下し、開催国として最高のスタートを切りました。",
            "先制は九分。フリアン・キニョネスが南アフリカの後方でのミスを見逃さず、ワールドカップ最初のゴールを奪います。",
            "五十分に南アフリカが一人退場すると、メキシコは数的優位を生かします。六十六分、右からのクロスをラウール・ヒメネスが頭で決めました。",
            "ヒメネスは代表通算四十六得点。観客八万八百二十四人の前で、記憶に残る一撃です。",
            "ただし退場は両チーム合わせて三人。南アフリカは九人で試合を終えました。十一人対十一人の駆け引きをもっと見たかった。少し残念さも残る開幕戦でした。",
        ],
        "instructions": BASE_INSTRUCTIONS + "選手名は、フリアン・キニョネス、ラウール・ヒメネス、と明瞭に発音してください。",
        "upload_text": (
            "ワールドカップ開幕戦は、メキシコが南アフリカに2-0で勝利。\n\n"
            "9分、フリアン・キニョネスが後方のミスを突いて先制。\n"
            "66分、ラウール・ヒメネスが右からのクロスを頭で決めました。\n\n"
            "ヒメネスは代表通算46得点。観客は80,824人。\n"
            "一方で退場者は計3人。南アフリカは9人で試合を終え、11対11の攻防をもっと見たかったという残念さも残りました。\n\n"
            "#ワールドカップ #W杯 #メキシコ代表 #南アフリカ代表 #開幕戦 #試合結果 #サッカー解説 #戦術分析 #ラウールヒメネス #フリアンキニョネス "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "Opening match. Instant drama.",
        "subtitle": "MEXICO 2-0 SOUTH AFRICA",
        "scene_titles": [
            "The opener changed everything",
            "The extra man made the gap",
            "The numbers",
            "A win with a strange aftertaste",
        ],
        "scene_bodies": [
            "9' QUIÑONES\nPunished a build-up error",
            "66' JIMÉNEZ\nHeader from the right-side cross",
            "3 REDS / 80,824 FANS\nJiménez: 46 Mexico goals",
            "South Africa finished with nine\nToo many dismissals hurt the contest",
        ],
        "tts": (
            "The opening match delivered instant drama. Mexico beat South Africa two nil and gave the host nation a perfect start. "
            "In the ninth minute, Julián Quiñones punished a mistake in South Africa's build-up to score the first goal of the World Cup. "
            "After South Africa went down to ten men in the fiftieth minute, Mexico used the extra space. In the sixty-sixth, Raúl Jiménez headed in a cross from the right. "
            "It was Jiménez's forty-sixth international goal, in front of eighty thousand eight hundred and twenty-four supporters. "
            "But three players were sent off across the match, and South Africa finished with nine. Mexico deserved the win, but the dismissals took too much football out of the opening night."
        ),
        "tts_segments": [
            "The opening match delivered instant drama. Mexico beat South Africa two nil and gave the host nation a perfect start.",
            "In the ninth minute, Julián Quiñones punished a mistake in South Africa's build-up to score the first goal of the World Cup.",
            "After South Africa went down to ten men in the fiftieth minute, Mexico used the extra space. In the sixty-sixth, Raúl Jiménez headed in a cross from the right.",
            "It was Jiménez's forty-sixth international goal, in front of eighty thousand eight hundred and twenty-four supporters.",
            "But three players were sent off across the match, and South Africa finished with nine. Mexico deserved the win, but the dismissals took too much football out of the opening night.",
        ],
        "instructions": BASE_INSTRUCTIONS + "英語ナレーションとして自然で明瞭な発音にし、Julián Quiñones と Raúl Jiménez のスペイン語名を丁寧に読んでください。",
        "upload_text": (
            "Mexico opened the World Cup with a 2-0 win over South Africa.\n\n"
            "Julián Quiñones punished a build-up error in the 9th minute.\n"
            "Raúl Jiménez headed in the second from a right-side cross in the 66th.\n\n"
            "Jiménez reached 46 international goals in front of 80,824 fans.\n"
            "But three red cards changed the contest, and South Africa finished with nine players.\n\n"
            "#WorldCup #Mexico #SouthAfrica #MatchAnalysis #FootballTactics #JulianQuinones #RaulJimenez #OpeningMatch "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "揭幕战，开场就有大戏。",
        "subtitle": "墨西哥 2-0 南非",
        "scene_titles": [
            "第一球改变比赛",
            "人数优势带来第二球",
            "揭幕战数据",
            "胜利之外的遗憾",
        ],
        "scene_bodies": [
            "第9分钟 基尼奥内斯\n抓住后场失误先拔头筹",
            "第66分钟 希门尼斯\n接右路传中头球破门",
            "3张红牌 / 80,824名观众\n希门尼斯国家队第46球",
            "南非以9人结束比赛\n红牌过多削弱了比赛内容",
        ],
        "tts": (
            "揭幕战一开始就充满戏剧性。墨西哥二比零击败南非，东道主拿到完美开局。 "
            "第九分钟，胡利安·基尼奥内斯抓住南非后场出球失误，打进本届世界杯第一球。 "
            "第五十分钟南非被罚下一人后，墨西哥利用人数和空间优势。第六十六分钟，劳尔·希门尼斯接右路传中，头球破门。 "
            "这是希门尼斯的国家队第四十六球，现场观众达到八万零八百二十四人。 "
            "不过全场一共出现三张红牌，南非最终只剩九人。墨西哥配得上胜利，但红牌太多，也让这场揭幕战少了一些完整的战术对抗。"
        ),
        "tts_segments": [
            "揭幕战一开始就充满戏剧性。墨西哥二比零击败南非，东道主拿到完美开局。",
            "第九分钟，胡利安·基尼奥内斯抓住南非后场出球失误，打进本届世界杯第一球。",
            "第五十分钟南非被罚下一人后，墨西哥利用人数和空间优势。第六十六分钟，劳尔·希门尼斯接右路传中，头球破门。",
            "这是希门尼斯的国家队第四十六球，现场观众达到八万零八百二十四人。",
            "不过全场一共出现三张红牌，南非最终只剩九人。墨西哥配得上胜利，但红牌太多，也让这场揭幕战少了一些完整的战术对抗。",
        ],
        "instructions": BASE_INSTRUCTIONS + "中国語ナレーションとして簡体字中国語を自然で明瞭に読み、人名を丁寧に発音してください。",
        "upload_text": (
            "世界杯揭幕战，墨西哥2-0击败南非。\n\n"
            "第9分钟，胡利安·基尼奥内斯抓住后场失误破门。\n"
            "第66分钟，劳尔·希门尼斯接右路传中头球得分。\n\n"
            "希门尼斯打进国家队第46球，现场观众80,824人。\n"
            "但全场出现3张红牌，南非最终只剩9人，比赛的完整对抗因此打了折扣。\n\n"
            "#世界杯 #墨西哥队 #南非队 #揭幕战 #赛果解析 #足球战术 #基尼奥内斯 #希门尼斯 "
            + REQUIRED_HASHTAGS
        ),
    },
}


def api_key():
    value = os.environ.get("OPENAI_API_KEY")
    if value:
        return value.strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text(encoding="utf-8").strip()
    raise SystemExit("OPENAI_API_KEY or .openai_key is required.")


def text_size(draw, text, fnt, stroke=0, spacing=8):
    box = draw.multiline_textbbox((0, 0), text, font=fnt, spacing=spacing, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def draw_center(draw, text, y, fnt, fill=(255, 255, 255), stroke=4, spacing=8):
    tw, _ = text_size(draw, text, fnt, stroke=stroke, spacing=spacing)
    draw.multiline_text(
        ((W - tw) / 2, y),
        text,
        font=fnt,
        fill=fill,
        spacing=spacing,
        align="center",
        stroke_width=stroke,
        stroke_fill=(0, 0, 0),
    )


def fitted_font(draw, text, max_width, start_size, min_size=26, stroke=4, spacing=8):
    for size in range(start_size, min_size - 1, -2):
        candidate = font(size)
        width, _ = text_size(draw, text, candidate, stroke=stroke, spacing=spacing)
        if width <= max_width:
            return candidate
    return font(min_size)


def draw_panel(draw, box, fill=(4, 10, 14), outline=(255, 255, 255), width=3, radius=16):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def cover_image(path, size, focus_y=0.42):
    img = Image.open(path).convert("RGB")
    iw, ih = img.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    img = img.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = max(0, (img.width - tw) // 2)
    top = max(0, min(img.height - th, int((img.height - th) * focus_y)))
    return img.crop((left, top, left + tw, top + th))


def draw_player_photo(draw, base, filename, box, label, accent=(255, 211, 61), focus_y=0.42):
    x1, y1, x2, y2 = box
    width, height = x2 - x1, y2 - y1
    photo = cover_image(MATCH_ASSET_DIR / filename, (width, height), focus_y=focus_y)
    base.paste(photo, (x1, y1))
    shade = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    shade_draw = ImageDraw.Draw(shade)
    for y in range(height):
        alpha = int(max(0, (y / height - 0.55) / 0.45) * 205)
        shade_draw.line((0, y, width, y), fill=(0, 0, 0, alpha))
    base.paste(shade, (x1, y1), shade)
    draw.rounded_rectangle(box, radius=18, outline=accent, width=5)
    label_font = fitted_font(draw, label, width - 26, 34, min_size=22, stroke=3)
    label_width, _ = text_size(draw, label, label_font, stroke=3)
    draw.text(
        (x1 + (width - label_width) / 2, y2 - 58),
        label,
        font=label_font,
        fill=(255, 255, 255),
        stroke_width=3,
        stroke_fill=(0, 0, 0),
    )


def draw_mexico_flag(draw, box):
    x1, y1, x2, y2 = box
    third = (x2 - x1) / 3
    draw.rectangle((x1, y1, x1 + third, y2), fill=(0, 104, 71))
    draw.rectangle((x1 + third, y1, x1 + 2 * third, y2), fill=(255, 255, 255))
    draw.rectangle((x1 + 2 * third, y1, x2, y2), fill=(206, 17, 38))
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=(128, 92, 45), outline=(20, 90, 45), width=3)


def draw_south_africa_flag(draw, box):
    x1, y1, x2, y2 = box
    w, h = x2 - x1, y2 - y1
    mid = y1 + h / 2
    draw.rectangle(box, fill=(0, 122, 77))
    draw.polygon([(x1, y1), (x1 + w * 0.45, mid), (x1, y2)], fill=(0, 0, 0))
    draw.polygon([(x1, y1), (x1 + w * 0.52, mid), (x1, y2), (x1, y2 - h * 0.15), (x1 + w * 0.32, mid), (x1, y1 + h * 0.15)], fill=(255, 184, 28))
    draw.polygon([(x1, y1), (x2, y1), (x2, mid - h * 0.18), (x1 + w * 0.48, mid - h * 0.18)], fill=(222, 56, 49))
    draw.polygon([(x1, y2), (x2, y2), (x2, mid + h * 0.18), (x1 + w * 0.48, mid + h * 0.18)], fill=(0, 35, 149))
    draw.polygon(
        [
            (x1 + w * 0.38, mid - h * 0.10),
            (x2, mid - h * 0.10),
            (x2, mid + h * 0.10),
            (x1 + w * 0.38, mid + h * 0.10),
            (x1 + w * 0.18, y2 - h * 0.08),
            (x1 + w * 0.10, y2 - h * 0.15),
            (x1 + w * 0.30, mid),
            (x1 + w * 0.10, y1 + h * 0.15),
            (x1 + w * 0.18, y1 + h * 0.08),
        ],
        fill=(255, 255, 255),
    )
    draw.polygon(
        [
            (x1 + w * 0.36, mid - h * 0.055),
            (x2, mid - h * 0.055),
            (x2, mid + h * 0.055),
            (x1 + w * 0.36, mid + h * 0.055),
            (x1 + w * 0.17, y2 - h * 0.12),
            (x1 + w * 0.14, y2 - h * 0.16),
            (x1 + w * 0.32, mid),
            (x1 + w * 0.14, y1 + h * 0.16),
            (x1 + w * 0.17, y1 + h * 0.12),
        ],
        fill=(0, 122, 77),
    )


def background():
    img = Image.new("RGB", (W, H), (3, 16, 12))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 9 * t), int(22 + 18 * t), int(17 + 10 * t)))
    draw.rectangle((0, 760, W, H), fill=(10, 68, 42))
    for x in range(0, W, 72):
        draw.line((x, 760, x - 105, H), fill=(75, 130, 85), width=2)
    for y in range(820, H, 86):
        draw.line((0, y, W, y), fill=(75, 130, 85), width=2)
    draw.arc((70, 850, W - 70, 1310), 180, 360, fill=(220, 235, 220), width=4)
    return img


def draw_header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 21), spec["footer"], font=FONT_SMALL, fill=(255, 255, 255))
    draw.text((W - 112, 21), "DAY 5", font=FONT_SMALL, fill=(255, 211, 61))


def draw_photo_credit(draw):
    credit = "Photos: Selección Nacional de México / CC BY 3.0"
    credit_font = font(14)
    width, _ = text_size(draw, credit, credit_font, stroke=1)
    draw.text(
        (W - width - 12, H - 25),
        credit,
        font=credit_font,
        fill=(225, 235, 229),
        stroke_width=1,
        stroke_fill=(0, 0, 0),
    )


def draw_scoreboard(draw, top=275, compact=False):
    height = 240 if compact else 300
    draw_panel(draw, (42, top, W - 42, top + height), fill=(2, 8, 9), outline=(255, 211, 61), width=5, radius=22)
    flag_y = top + 35
    draw_mexico_flag(draw, (74, flag_y, 244, flag_y + 96))
    draw_south_africa_flag(draw, (W - 244, flag_y, W - 74, flag_y + 96))
    draw_center(draw, "2 - 0", top + 122, FONT_SCORE if not compact else FONT_HOOK, fill=(255, 255, 255), stroke=5)
    draw.text((88, top + 145), "MEX", font=FONT_SMALL, fill=(112, 232, 169))
    draw.text((W - 158, top + 145), "RSA", font=FONT_SMALL, fill=(255, 211, 61))
    if not compact:
        draw_center(draw, "QUIÑONES 9'     JIMÉNEZ 66'", top + 252, FONT_SMALL, fill=(232, 239, 235), stroke=2)


def draw_tactical_pitch(draw, mode):
    x1, y1, x2, y2 = 76, 305, W - 76, 855
    draw.rounded_rectangle((x1, y1, x2, y2), radius=12, fill=(19, 110, 65), outline=(230, 245, 230), width=4)
    draw.line(((x1 + x2) / 2, y1, (x1 + x2) / 2, y2), fill=(230, 245, 230), width=3)
    draw.ellipse(((x1 + x2) / 2 - 70, (y1 + y2) / 2 - 70, (x1 + x2) / 2 + 70, (y1 + y2) / 2 + 70), outline=(230, 245, 230), width=3)
    draw.rectangle((x1, y1 + 135, x1 + 115, y2 - 135), outline=(230, 245, 230), width=3)
    draw.rectangle((x2 - 115, y1 + 135, x2, y2 - 135), outline=(230, 245, 230), width=3)
    if mode == "error":
        points = [(170, 575), (278, 500), (392, 570), (530, 500)]
        colors = [(255, 211, 61), (255, 211, 61), (235, 235, 235), (112, 232, 169)]
        for point, color in zip(points, colors):
            draw.ellipse((point[0] - 19, point[1] - 19, point[0] + 19, point[1] + 19), fill=color, outline=(0, 0, 0), width=3)
        draw.line((170, 575, 278, 500), fill=(255, 255, 255), width=8)
        draw.line((278, 500, 392, 570), fill=(235, 75, 75), width=9)
        draw.polygon([(392, 570), (364, 550), (370, 582)], fill=(235, 75, 75))
        draw.text((122, 620), "BUILD-UP ERROR", font=FONT_SMALL, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    else:
        draw.ellipse((494, 555, 532, 593), fill=(112, 232, 169), outline=(0, 0, 0), width=3)
        draw.ellipse((278, 485, 316, 523), fill=(112, 232, 169), outline=(0, 0, 0), width=3)
        draw.line((512, 574, 310, 505), fill=(255, 255, 255), width=9)
        draw.polygon([(310, 505), (339, 501), (327, 530)], fill=(255, 255, 255))
        draw.arc((228, 438, 355, 560), 188, 320, fill=(255, 211, 61), width=7)
        draw.text((369, 622), "RIGHT CROSS", font=FONT_SMALL, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))


def draw_stats(draw):
    stats = [
        ("2", "GOALS"),
        ("3", "RED CARDS"),
        ("80,824", "ATTENDANCE"),
        ("46", "JIMÉNEZ MEXICO GOALS"),
    ]
    positions = [(48, 320), (370, 320), (48, 590), (370, 590)]
    for (value, label), (x, y) in zip(stats, positions):
        draw_panel(draw, (x, y, x + 302, y + 220), fill=(1, 10, 9), outline=(112, 232, 169), width=4, radius=18)
        value_font = FONT_HOOK if len(value) < 4 else FONT_TITLE
        box = draw.textbbox((0, 0), value, font=value_font, stroke_width=3)
        draw.text((x + (302 - (box[2] - box[0])) / 2, y + 42), value, font=value_font, fill=(255, 211, 61), stroke_width=3, stroke_fill=(0, 0, 0))
        label_box = draw.textbbox((0, 0), label, font=FONT_TINY)
        draw.text((x + (302 - (label_box[2] - label_box[0])) / 2, y + 150), label, font=FONT_TINY, fill=(255, 255, 255))


def draw_red_cards(draw):
    for x, y, angle in [(160, 340, -8), (326, 390, 7), (475, 330, 10)]:
        card = Image.new("RGBA", (112, 168), (0, 0, 0, 0))
        card_draw = ImageDraw.Draw(card)
        card_draw.rounded_rectangle((8, 8, 104, 160), radius=10, fill=(210, 23, 43), outline=(255, 255, 255), width=4)
        card = card.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        draw._image.paste(card, (x, y), card)
    draw_center(draw, "3 RED CARDS", 610, FONT_HOOK, fill=(255, 90, 90), stroke=5)
    draw_center(draw, "SOUTH AFRICA FINISHED WITH 9", 745, FONT_BODY, fill=(255, 255, 255), stroke=3)


def frame_for(spec, scene_idx, progress):
    img = background()
    draw = ImageDraw.Draw(img)
    draw._image = img
    draw_header(draw, spec)

    if scene_idx == 0:
        hook_font = fitted_font(draw, spec["hook"], W - 40, 60, min_size=38, stroke=5)
        subtitle_font = fitted_font(draw, spec["subtitle"], W - 50, 46, min_size=32, stroke=4)
        draw_center(draw, spec["hook"], 105, hook_font, fill=(255, 255, 255), stroke=5)
        draw_center(draw, spec["subtitle"], 205, subtitle_font, fill=(255, 211, 61), stroke=4)
        draw_player_photo(draw, img, "julian_quinones.png", (42, 290, 346, 742), "QUIÑONES 9'", accent=(112, 232, 169), focus_y=0.18)
        draw_player_photo(draw, img, "raul_jimenez.png", (374, 290, 678, 742), "JIMÉNEZ 66'", accent=(255, 211, 61), focus_y=0.18)
        draw_panel(draw, (92, 775, W - 92, 968), fill=(0, 0, 0), outline=(255, 211, 61), width=5, radius=20)
        draw_center(draw, "MEXICO 2 - 0 SOUTH AFRICA", 812, font(35), fill=(255, 255, 255), stroke=4)
        draw_center(draw, "3 RED CARDS", 884, FONT_TITLE, fill=(255, 90, 90), stroke=4)
    else:
        title = spec["scene_titles"][scene_idx - 1]
        body = spec["scene_bodies"][scene_idx - 1]
        title_font = fitted_font(draw, title, W - 40, 46, min_size=30, stroke=4)
        draw_center(draw, title, 105, title_font, fill=(255, 211, 61), stroke=4)
        if scene_idx == 1:
            draw_player_photo(draw, img, "julian_quinones.png", (110, 250, W - 110, 800), "JULIÁN QUIÑONES", accent=(112, 232, 169), focus_y=0.16)
            draw_panel(draw, (120, 820, W - 120, 900), fill=(0, 0, 0), outline=(235, 75, 75), width=4, radius=14)
            draw_center(draw, "BUILD-UP ERROR  →  FIRST GOAL", 841, font(24), fill=(255, 255, 255), stroke=2)
        elif scene_idx == 2:
            draw_player_photo(draw, img, "raul_jimenez.png", (110, 250, W - 110, 800), "RAÚL JIMÉNEZ", accent=(255, 211, 61), focus_y=0.12)
            draw_panel(draw, (120, 820, W - 120, 900), fill=(0, 0, 0), outline=(112, 232, 169), width=4, radius=14)
            draw_center(draw, "RIGHT CROSS  →  HEADER", 841, font(27), fill=(255, 255, 255), stroke=2)
        elif scene_idx == 3:
            draw_stats(draw)
        else:
            draw_red_cards(draw)
        draw_panel(draw, (50, 930, W - 50, 1170), fill=(0, 0, 0), outline=(255, 255, 255), width=3, radius=18)
        draw_center(draw, body, 970, FONT_BODY, fill=(255, 255, 255), stroke=3, spacing=11)

    draw_photo_credit(draw)
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 100 - pulse, W - 52 + pulse, 100 + pulse), fill=(255, 211, 61))
    return img


def frames_for(spec, durations):
    for scene_idx, duration in enumerate(durations):
        total = math.ceil(duration * FPS)
        for i in range(total):
            progress = i / max(1, total - 1)
            frame = frame_for(spec, scene_idx, progress)
            zoom = 1.0 + 0.012 * progress
            nw, nh = int(W * zoom), int(H * zoom)
            frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
            left, top = (nw - W) // 2, (nh - H) // 2
            yield np.asarray(frame.crop((left, top, left + W, top + H)))


def write_silent_audio(path, seconds):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=channel_layout=stereo:sample_rate=44100",
            "-t",
            f"{seconds:.2f}",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            str(path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def mux_audio(video_path, audio_path, final_path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(video_path),
            "-i",
            str(audio_path),
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-movflags",
            "+faststart",
            "-shortest",
            str(final_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def make_base_video(lang, spec, durations):
    set_language_fonts(lang)
    temp_video = OUT_DIR / f"_{lang}_video_only.mp4"
    base_video = OUT_DIR / f"worldcup_iq_05_{spec['suffix']}_synced_video.mp4"
    thumb = OUT_DIR / f"worldcup_iq_05_{spec['suffix']}_thumbnail.jpg"
    writer = imageio.get_writer(
        temp_video,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    first = None
    try:
        for frame in frames_for(spec, durations):
            if first is None:
                first = Image.fromarray(frame)
            writer.append_data(frame)
    finally:
        writer.close()
    if first:
        first.save(thumb, quality=95)
    temp_video.replace(base_video)
    return base_video


def create_tts_segments(key, lang, spec):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    paths = []
    durations = []
    tts_segments = prepare_tts_segments_for_language(lang, spec["tts_segments"])
    if is_japanese_language_key(lang):
        validate_japanese_tts_pronunciations(tts_segments, f"{OUT_DIR.name} {lang} TTS")
    spec["tts_segments"] = tts_segments
    spec["_tts_providers"] = []
    for scene_idx, text in enumerate(tts_segments):
        audio_path = OUT_DIR / f"_{lang}_scene_{scene_idx}.mp3"
        provider = "openai"
        payload = {
            "model": MODEL,
            "voice": VOICE,
            "input": text,
            "instructions": spec["instructions"],
            "response_format": "mp3",
        }
        req = urllib.request.Request(
            "https://api.openai.com/v1/audio/speech",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            method="POST",
        )
        for attempt in range(1, 4):
            try:
                with urllib.request.urlopen(req, timeout=240) as resp:
                    audio_path.write_bytes(resp.read())
                break
            except urllib.error.HTTPError as exc:
                body = exc.read().decode("utf-8", errors="replace")
                if exc.code == 429 and "insufficient_quota" in body:
                    print(f"OpenAI TTS quota exceeded; falling back to Edge TTS for {lang} scene {scene_idx + 1}", file=sys.stderr)
                    create_edge_tts_segment(lang, text, audio_path)
                    provider = "edge"
                    break
                print(f"TTS request failed: HTTP {exc.code}", file=sys.stderr)
                print(body[:1000], file=sys.stderr)
                raise SystemExit(1)
            except (TimeoutError, OSError) as exc:
                if attempt == 3:
                    raise
                wait_seconds = 4 * attempt
                print(f"TTS request timed out for {lang} scene {scene_idx + 1}; retrying in {wait_seconds}s ({attempt}/3): {exc}", file=sys.stderr)
                time.sleep(wait_seconds)
        paths.append(audio_path)
        durations.append(media_duration(ffmpeg, audio_path))
        spec["_tts_providers"].append(provider)
    return paths, durations


def create_edge_tts_segment(lang, text, audio_path):
    try:
        import edge_tts
    except ImportError as exc:
        raise RuntimeError("edge-tts is required for TTS fallback. Install with: python -m pip install edge-tts") from exc

    voice = EDGE_TTS_VOICES.get(lang, EDGE_TTS_VOICES["en"])

    async def _save():
        communicate = edge_tts.Communicate(text, voice=voice, rate="+0%", volume="+0%")
        await communicate.save(str(audio_path))

    asyncio.run(_save())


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
    command += [
        "-filter_complex",
        ";".join(filters),
        "-map",
        "[outa]",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        str(combined),
    ]
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for path in audio_paths:
        path.unlink(missing_ok=True)
    return combined


def media_duration(ffmpeg, path):
    result = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], text=True, capture_output=True)
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    hours, minutes, seconds = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def add_tts_audio(lang, spec, input_video, audio_path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    output_video = OUT_DIR / f"worldcup_iq_05_{spec['suffix']}_openai_tts_with_photos_synced.mp4"
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(input_video),
            "-i",
            str(audio_path),
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "copy",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            "-shortest",
            str(output_video),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    audio_path.unlink(missing_ok=True)
    input_video.unlink(missing_ok=True)
    return output_video


def write_text_files(selected):
    for lang in selected:
        spec = LANG[lang]
        path = OUT_DIR / f"worldcup_iq_05_{spec['suffix']}_upload_text.txt"
        path.write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                "- Japanese: `worldcup_iq_05_japanese_openai_tts_with_photos_synced.mp4` / `worldcup_iq_05_japanese_upload_text.txt`",
                "- English: `worldcup_iq_05_english_openai_tts_with_photos_synced.mp4` / `worldcup_iq_05_english_upload_text.txt`",
                "- Chinese: `worldcup_iq_05_chinese_openai_tts_with_photos_synced.mp4` / `worldcup_iq_05_chinese_upload_text.txt`",
            ]
        ),
        encoding="utf-8",
    )
    (OUT_DIR / "match_sources.md").write_text(
        "\n".join(
            [
                "# Match Sources",
                "",
                "Match: Mexico 2-0 South Africa, FIFA World Cup, June 11, 2026.",
                "",
                "- AP match report: https://apnews.com/article/world-cup-mexico-south-africa-4c9de5961b70f1b2cc6e754ff2db57c2",
                "- Guardian live report: https://www.theguardian.com/football/live/2026/jun/11/mexico-v-south-africa-world-cup-2026-opening-match-live",
                "",
                "Verified figures used in the video:",
                "",
                "- Goals: Julian Quinones 9', Raul Jimenez 66'",
                "- Red cards: three total; South Africa finished with nine players",
                "- Attendance: 80,824",
                "- Raul Jimenez: 46th Mexico international goal",
                "",
                "Player photos:",
                "",
                "- Julian Quinones: Seleccion Nacional de Mexico, CC BY 3.0",
                "  https://commons.wikimedia.org/wiki/File:Juli%C3%A1n_Qui%C3%B1ones.png",
                "- Raul Jimenez: Seleccion Nacional de Mexico, CC BY 3.0",
                "  https://commons.wikimedia.org/wiki/File:Ra%C3%BAl_Jim%C3%A9nez_2025.png",
                "",
                "Possession and shot totals were omitted because a sufficiently reliable primary match-stat table was not available at production time.",
            ]
        ),
        encoding="utf-8",
    )


def main():
    key = api_key()
    selected = sys.argv[1:] or list(LANG)
    unknown = [lang for lang in selected if lang not in LANG]
    if unknown:
        raise SystemExit(f"Unknown language key(s): {', '.join(unknown)}")
    outputs = []
    timing_report = {}
    for lang in selected:
        spec = LANG[lang]
        scene_audio, speech_durations = create_tts_segments(key, lang, spec)
        scene_durations = [
            duration + (0.18 if idx < len(speech_durations) - 1 else 0.0)
            for idx, duration in enumerate(speech_durations)
        ]
        video = make_base_video(lang, spec, scene_durations)
        audio = concatenate_tts(lang, scene_audio)
        outputs.append(add_tts_audio(lang, spec, video, audio))
        start = 0.0
        timing_report[lang] = []
        for scene_idx, duration in enumerate(scene_durations):
            timing_report[lang].append(
                {
                    "scene": scene_idx,
                    "start_seconds": round(start, 2),
                    "end_seconds": round(start + duration, 2),
                    "duration_seconds": round(duration, 2),
                    "narration": spec["tts_segments"][scene_idx],
                }
            )
            start += duration
        print(f"{lang} scene durations: {scene_durations}")
    (OUT_DIR / "sync_timing.json").write_text(
        json.dumps(timing_report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    write_text_files(selected)
    write_upload_workflow_files(OUT_DIR, timing=timing_report)
    for path in outputs:
        print(path)


if __name__ == "__main__":
    main()
