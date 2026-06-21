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
    validate_video_duration,
)


ROOT = Path(__file__).resolve().parents[1]
KEY_FILE = ROOT / ".openai_key"
W, H, FPS = 720, 1280, 24
MODEL = "gpt-4o-mini-tts"
VOICE = "cedar"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "人名は正確に読みます。リオネル・メッシ、アルジェリア、ロマーノ・シュミット、"
        "アリ・オルワン、ヤザン・アルアラブ、マルコ・アルナウトビッチ、シュテファン・ポッシュ。"
    ),
    "zh": "请用清晰、热烈、节奏明快的中文体育解说风格朗读，像世界杯专题节目一样制造期待感，但不要喊叫或过快。",
    "en": "Speak as a clear, energetic male World Cup sports host. Build anticipation without shouting or rushing, and pronounce names carefully.",
}

MATCHES = [
    {
        "key": "argentina_algeria",
        "number": "24",
        "out_dir": ROOT / "outputs" / "worldcup_iq_twentyfourth_post_argentina_algeria",
        "asset_dir": ROOT / "work" / "match_assets" / "worldcup_iq_24_argentina_algeria",
        "hero_asset": "lionel_messi_cc.jpg",
        "hero_name": "LIONEL MESSI",
        "credit": "Photo: Wikimedia Commons",
        "day": "DAY 13",
        "score": "ARGENTINA 3-0 ALGERIA",
        "accent": (255, 213, 65),
        "teams": ("ARG", "ALG"),
        "focus": (0.50, 0.06),
        "sources": [
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/argentina-v-algeria-highlights-match-report",
            "https://www.theguardian.com/football/live/2026/jun/17/fifa-world-cup-2026-live-argentina-v-algeria-updates-arg-vs-alg-group-j-match-score-latest",
        ],
        "timeline": [
            ("17'", "MESSI", "GOAL"),
            ("60'", "MESSI", "GOAL"),
            ("76'", "MESSI", "HAT TRICK"),
            ("FT", "3-0", "RECORD NIGHT"),
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "メッシ、衝撃のハットトリック",
                "sub": "アルゼンチン 3-0 アルジェリア",
                "scene_titles": [
                    "17分、王者が先制",
                    "60分、メッシが突き放す",
                    "76分、ハットトリック完成",
                    "通算16得点、歴代最多タイ",
                ],
                "scene_bodies": [
                    "立ち上がりから中盤を支配\nメッシが初戦の流れを作る",
                    "アルジェリアの反撃を受けても\n王者はテンポを落とさない",
                    "最後は決定力で完全決着\n38歳の10番が主役になる",
                    "クローゼの記録に並ぶ歴史的夜\n王者の防衛戦が始まった",
                ],
                "tts": [
                    "メッシ、いきなりハットトリック！アルゼンチンがアルジェリアを3対0で下し、王者の初戦で世界に衝撃を与えました。",
                    "17分、リオネル・メッシが先制。60分に2点目、76分に3点目。38歳でなお、決定力は別次元です。",
                    "これでワールドカップ通算16得点。ミロスラフ・クローゼの歴代最多記録に並ぶ、歴史的な夜になりました。",
                    "アルジェリアも序盤にチャンスを作りましたが、アルゼンチンは中盤でテンポを握り、最後まで主導権を渡しません。",
                    "王者アルゼンチン、初戦から完勝。メッシのラストダンスは、まだ終わりません。",
                ],
                "upload": (
                    "メッシがワールドカップ初戦で衝撃のハットトリック。\n"
                    "アルゼンチンがアルジェリアを3-0で下し、王者の防衛戦を最高の形でスタートしました。\n\n"
                    "17分、60分、76分。メッシは通算16得点でワールドカップ歴代最多記録に並ぶ歴史的な夜に。\n\n"
                    "#ワールドカップ #アルゼンチン代表 #アルジェリア代表 #メッシ #サッカー解説 #W杯サッカーIQラボ "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "梅西上演帽子戏法",
                "sub": "阿根廷 3-0 阿尔及利亚",
                "scene_titles": ["第17分钟先开纪录", "第60分钟扩大比分", "第76分钟完成帽子戏法", "世界杯总进球16球"],
                "scene_bodies": ["阿根廷掌控节奏\n梅西打开比赛局面", "阿尔及利亚尝试反击\n但冠军球队稳住中场", "三次终结决定胜负\n十号再次成为焦点", "追平世界杯历史进球纪录\n卫冕冠军强势起步"],
                "tts": [
                    "梅西开局就上演帽子戏法！阿根廷三比零击败阿尔及利亚，卫冕冠军用一场大胜震动世界。",
                    "第十七分钟，梅西先拔头筹。第六十分钟再进一球，第七十六分钟完成第三球，他的终结能力依然顶级。",
                    "这让他的世界杯总进球达到十六球，追平克洛泽保持的历史纪录，这是属于传奇的夜晚。",
                    "阿尔及利亚也制造过机会，但阿根廷始终掌控中场节奏，没有让比赛失去控制。",
                    "卫冕冠军首战完胜。梅西的世界杯故事，还远远没有结束。",
                ],
                "upload": (
                    "梅西在世界杯首战完成帽子戏法，阿根廷3-0击败阿尔及利亚。\n\n"
                    "17分钟、60分钟、76分钟三次破门，世界杯总进球来到16球，追平历史纪录。\n\n"
                    "#世界杯 #阿根廷队 #阿尔及利亚队 #梅西 #足球解说 #世界杯足球IQ实验室 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "MESSI HAT-TRICK",
                "sub": "ARGENTINA 3-0 ALGERIA",
                "scene_titles": ["17' Messi opens it", "60' Argentina pull clear", "76' Hat-trick complete", "16 World Cup goals"],
                "scene_bodies": ["Argentina controlled midfield\nMessi changed the match early", "Algeria pushed back\nBut the champions stayed calm", "Three finishes, one message\nThe number 10 still decides games", "Level with the all-time record\nA historic opening night"],
                "tts": [
                    "Messi starts with a hat-trick! Argentina beat Algeria three-nil, and the defending champions sent a huge opening message.",
                    "Lionel Messi scored in the 17th minute, again in the 60th, and completed the hat-trick in the 76th. At 38, the finishing is still elite.",
                    "That takes him to 16 World Cup goals, level with Miroslav Klose for the all-time record.",
                    "Algeria created moments early, but Argentina controlled the rhythm in midfield and never let the match escape them.",
                    "Argentina begin with a statement win. Messi's last dance is not finished yet.",
                ],
                "upload": (
                    "Lionel Messi opened the World Cup with a hat-trick as Argentina beat Algeria 3-0.\n\n"
                    "Goals in the 17th, 60th, and 76th minutes took Messi to 16 World Cup goals, level with the all-time record.\n\n"
                    "#WorldCup #Argentina #Algeria #Messi #SoccerAnalysis #WorldCupIQLab "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "key": "austria_jordan",
        "number": "25",
        "out_dir": ROOT / "outputs" / "worldcup_iq_twentyfifth_post_austria_jordan",
        "asset_dir": ROOT / "work" / "match_assets" / "worldcup_iq_25_austria_jordan",
        "hero_asset": "marko_arnautovic_cc.jpg",
        "hero_name": "MARKO ARNAUTOVIC",
        "credit": "Photo: Wikimedia Commons / CC BY-SA",
        "day": "DAY 13",
        "score": "AUSTRIA 3-1 JORDAN",
        "accent": (255, 213, 65),
        "teams": ("AUT", "JOR"),
        "focus": (0.48, 0.06),
        "sources": [
            "https://www.fifa.com/en/match-centre/match/17/285023/289273/400021498",
            "https://www.theguardian.com/football/live/2026/jun/17/fifa-world-cup-2026-live-austria-v-jordan-updates-aut-vs-jor-group-j-match-score-latest",
            "https://www.foxsports.com/soccer/fifa-world-cup-men-austria-vs-jordan-jun-17-2026-game-boxscore-647632",
        ],
        "timeline": [
            ("21'", "SCHMID", "GOAL"),
            ("50'", "OLWAN", "JORDAN FIRST"),
            ("LATE", "SET PIECE", "OWN GOAL"),
            ("90+11'", "ARNAUTOVIC", "PEN"),
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "オーストリア、白星発進",
                "sub": "オーストリア 3-1 ヨルダン",
                "scene_titles": ["21分、シュミット先制", "50分、ヨルダン史上初ゴール", "終盤、セットプレーで勝負", "最後はPKで突き放す"],
                "scene_bodies": ["右サイドから押し込み\nオーストリアが先に動かす", "アリ・オルワンが同点弾\nデビュー国が堂々と反撃", "ポッシュのCKが混戦を生む\nオウンゴールで再びリード", "アルナウトビッチがPK成功\n3-1で勝ち切る"],
                "tts": [
                    "オーストリア、ワールドカップで白星発進！ヨルダンを3対1で下し、勝負強さを見せつけました。",
                    "21分、ロマーノ・シュミットの一撃で先制。しかし50分、アリ・オルワンがヨルダン史上初のワールドカップゴールを決めます。",
                    "試合は互角。チャンス数ではヨルダンが11、オーストリアが10。デビュー国が堂々と押し返しました。",
                    "それでも終盤、オーストリアはセットプレーで勝負を動かします。シュテファン・ポッシュのコーナーがオウンゴールを誘い、最後はマルコ・アルナウトビッチのPK。",
                    "スコアは3対1。ただ、ヨルダンの勇敢さも強烈に残る一戦でした。",
                ],
                "upload": (
                    "オーストリアがヨルダンを3-1で下し、ワールドカップ初戦を白星発進。\n\n"
                    "シュミットの先制、アリ・オルワンのヨルダン史上初ゴール、終盤のセットプレー、そしてアルナウトビッチのPK。\n"
                    "スコア以上に、ヨルダンの勇敢な反撃も印象的な一戦でした。\n\n"
                    "#ワールドカップ #オーストリア代表 #ヨルダン代表 #アルナウトビッチ #サッカー解説 #W杯サッカーIQラボ "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "奥地利3-1击败约旦",
                "sub": "奥地利 3-1 约旦",
                "scene_titles": ["第21分钟先声夺人", "约旦打入队史首球", "定位球改变局面", "点球锁定胜局"],
                "scene_bodies": ["施密德完成破门\n奥地利取得领先", "阿里·奥尔万扳平比分\n约旦写下历史", "波施角球制造混战\n乌龙球让奥地利再领先", "阿瑙托维奇主罚命中\n三比一带走胜利"],
                "tts": [
                    "奥地利世界杯首战告捷！他们三比一击败约旦，关键时刻展现了更强的把握能力。",
                    "第二十一分钟，罗马诺·施密德先拔头筹。但第五十分钟，阿里·奥尔万打进约旦队史第一粒世界杯进球。",
                    "这场比赛非常接近。机会数上，约旦有十一次，奥地利有十次，世界杯新军踢得非常勇敢。",
                    "但在比赛后段，奥地利用定位球改变局面。施特凡·波施的角球制造乌龙，最后阿瑙托维奇点球破门。",
                    "三比一的比分属于奥地利，但约旦的勇气同样值得被记住。",
                ],
                "upload": (
                    "奥地利3-1击败约旦，世界杯首战拿下胜利。\n\n"
                    "施密德先进球，阿里·奥尔万打入约旦队史世界杯首球，随后奥地利依靠定位球和阿瑙托维奇点球锁定比赛。\n\n"
                    "#世界杯 #奥地利队 #约旦队 #足球解说 #世界杯足球IQ实验室 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "AUSTRIA WIN 3-1",
                "sub": "AUSTRIA 3-1 JORDAN",
                "scene_titles": ["21' Schmid strikes", "50' Jordan make history", "Late set piece swing", "Arnautovic seals it"],
                "scene_bodies": ["Romano Schmid opens it\nAustria take early control", "Ali Olwan equalises\nJordan score their first World Cup goal", "A Posch corner causes chaos\nAustria retake the lead", "A stoppage-time penalty\nAustria finish the job"],
                "tts": [
                    "Austria open with a win! They beat Jordan three-one, but this match was much closer than the scoreline looks.",
                    "Romano Schmid made it one-nil in the 21st minute. Then in the 50th, Ali Olwan scored Jordan's first ever World Cup goal.",
                    "Jordan did not disappear. They had 11 chances to Austria's 10, and pushed the match deep into the second half.",
                    "Austria found the difference on a late set piece. A Stefan Posch corner forced an own goal, and Marko Arnautovic finished it from the penalty spot.",
                    "Austria take the points, but Jordan leave with a historic goal and a serious performance.",
                ],
                "upload": (
                    "Austria beat Jordan 3-1 in a match that was tighter than the scoreline suggests.\n\n"
                    "Romano Schmid opened the scoring, Ali Olwan scored Jordan's first World Cup goal, and Austria pulled away late through a set-piece swing and an Arnautovic penalty.\n\n"
                    "#WorldCup #Austria #Jordan #Arnautovic #SoccerAnalysis #WorldCupIQLab "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]

FONT_PATH = resolve_font_path("ja")


@lru_cache(maxsize=None)
def _font(path, size):
    return ImageFont.truetype(path, size=size)


def set_lang_font(lang):
    global FONT_PATH
    FONT_PATH = resolve_font_path(lang)


def font(size):
    return _font(str(FONT_PATH), size)


def key():
    value = os.environ.get("OPENAI_API_KEY")
    if value:
        return value.strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text(encoding="utf-8").strip()
    raise SystemExit("OPENAI_API_KEY or .openai_key is required.")


def media_duration(ffmpeg, path):
    result = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], text=True, capture_output=True)
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    hours, minutes, seconds = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def text_size(draw, text, fnt, stroke=0, spacing=7):
    box = draw.multiline_textbbox((0, 0), text, font=fnt, stroke_width=stroke, spacing=spacing)
    return box[2] - box[0], box[3] - box[1]


def tokens(text):
    return text.split(" ") if " " in text else list(text)


def wrap_text(draw, text, fnt, max_width, max_lines=2, stroke=3):
    lines = []
    for hard in str(text).splitlines():
        compact = " " not in hard
        current = ""
        for token in tokens(hard):
            sep = "" if compact or not current else " "
            candidate = current + sep + token
            if text_size(draw, candidate, fnt, stroke=stroke)[0] <= max_width or not current:
                current = candidate
            else:
                lines.append(current)
                current = token
                if len(lines) >= max_lines:
                    return "\n".join(lines)
        if current:
            lines.append(current)
        if len(lines) >= max_lines:
            return "\n".join(lines[:max_lines])
    return "\n".join(lines[:max_lines])


def fitted(draw, text, max_width, start, minimum=18, stroke=3, max_lines=1):
    for size in range(start, minimum - 1, -2):
        fnt = font(size)
        wrapped = str(text) if max_lines == 1 else wrap_text(draw, text, fnt, max_width, max_lines=max_lines, stroke=stroke)
        if text_size(draw, wrapped, fnt, stroke=stroke)[0] <= max_width:
            return fnt, wrapped
    fnt = font(minimum)
    if max_lines == 1:
        return fnt, str(text)
    return fnt, wrap_text(draw, text, fnt, max_width, max_lines=max_lines, stroke=stroke)


def center(draw, text, y, fnt, fill=(255, 255, 255), stroke=3, spacing=7):
    width, _ = text_size(draw, text, fnt, stroke=stroke, spacing=spacing)
    draw.multiline_text(((W - width) / 2, y), text, font=fnt, fill=fill, spacing=spacing, align="center", stroke_width=stroke, stroke_fill=(0, 0, 0))


def cover_crop(path, size, focus=(0.5, 0.12)):
    image = Image.open(path).convert("RGB")
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus[0])
    top = int((image.height - th) * focus[1])
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def bg(draw):
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 6 * t), int(16 + 48 * t), int(19 + 35 * t)))
    draw.rectangle((0, 760, W, H), fill=(4, 64, 42))
    for x in range(-140, W + 120, 64):
        draw.line((x, 805, x - 170, H), fill=(69, 150, 88), width=1)
    for y in range(835, H, 72):
        draw.line((0, y, W, y), fill=(69, 150, 88), width=1)
    draw.arc((-80, 810, W + 80, 1120), 205, 335, fill=(215, 245, 226), width=3)


def header(draw, match, spec):
    draw.rectangle((0, 0, W, 66), fill=(0, 0, 0))
    draw.text((24, 18), spec["footer"], font=font(24), fill=(240, 240, 240))
    day = match["day"]
    tw = text_size(draw, day, font(24), stroke=1)[0]
    draw.text((W - tw - 24, 18), day, font=font(24), fill=match["accent"], stroke_width=1, stroke_fill=(0, 0, 0))


def draw_arg_flag(draw, box):
    x1, y1, x2, y2 = box
    h = (y2 - y1) / 3
    draw.rectangle((x1, y1, x2, y1 + h), fill=(116, 172, 223))
    draw.rectangle((x1, y1 + h, x2, y1 + 2 * h), fill=(255, 255, 255))
    draw.rectangle((x1, y1 + 2 * h, x2, y2), fill=(116, 172, 223))
    draw.ellipse(((x1 + x2) / 2 - 7, (y1 + y2) / 2 - 7, (x1 + x2) / 2 + 7, (y1 + y2) / 2 + 7), fill=(247, 183, 44))


def draw_alg_flag(draw, box):
    x1, y1, x2, y2 = box
    draw.rectangle((x1, y1, (x1 + x2) / 2, y2), fill=(0, 98, 51))
    draw.rectangle(((x1 + x2) / 2, y1, x2, y2), fill=(255, 255, 255))
    draw.ellipse((x1 + 40, y1 + 14, x1 + 76, y1 + 50), outline=(210, 16, 52), width=5)
    draw.polygon([(x1 + 76, y1 + 20), (x1 + 91, y1 + 33), (x1 + 73, y1 + 39)], fill=(210, 16, 52))


def draw_aut_flag(draw, box):
    x1, y1, x2, y2 = box
    h = (y2 - y1) / 3
    draw.rectangle((x1, y1, x2, y1 + h), fill=(237, 41, 57))
    draw.rectangle((x1, y1 + h, x2, y1 + 2 * h), fill=(255, 255, 255))
    draw.rectangle((x1, y1 + 2 * h, x2, y2), fill=(237, 41, 57))


def draw_jor_flag(draw, box):
    x1, y1, x2, y2 = box
    h = (y2 - y1) / 3
    draw.rectangle((x1, y1, x2, y1 + h), fill=(0, 0, 0))
    draw.rectangle((x1, y1 + h, x2, y1 + 2 * h), fill=(255, 255, 255))
    draw.rectangle((x1, y1 + 2 * h, x2, y2), fill=(0, 122, 61))
    draw.polygon([(x1, y1), (x1 + 66, (y1 + y2) / 2), (x1, y2)], fill=(206, 17, 38))
    draw.ellipse((x1 + 22, (y1 + y2) / 2 - 3, x1 + 28, (y1 + y2) / 2 + 3), fill=(255, 255, 255))


def draw_flags(draw, match):
    if match["key"] == "argentina_algeria":
        draw_arg_flag(draw, (78, 156, 170, 212))
        draw_alg_flag(draw, (470, 156, 562, 212))
    else:
        draw_aut_flag(draw, (78, 156, 170, 212))
        draw_jor_flag(draw, (470, 156, 562, 212))


def pitch(draw, match, scene_idx):
    x1, y1, x2, y2 = 368, 245, 680, 630
    draw.rounded_rectangle((x1, y1, x2, y2), radius=10, fill=(20, 112, 69), outline=(230, 245, 230), width=4)
    draw.line(((x1 + x2) / 2, y1, (x1 + x2) / 2, y2), fill=(230, 245, 230), width=2)
    draw.ellipse(((x1 + x2) / 2 - 37, (y1 + y2) / 2 - 37, (x1 + x2) / 2 + 37, (y1 + y2) / 2 + 37), outline=(230, 245, 230), width=2)
    draw.rectangle((x2 - 52, y1 + 126, x2, y2 - 126), outline=(230, 245, 230), width=2)
    draw.rectangle((x1, y1 + 126, x1 + 52, y2 - 126), outline=(230, 245, 230), width=2)
    points = [
        ((0.25, 0.50), (0.76, 0.43), "1"),
        ((0.32, 0.35), (0.78, 0.52), "2"),
        ((0.40, 0.67), (0.81, 0.39), "3"),
        ((0.85, 0.18), (0.74, 0.45), "SET"),
    ]
    if match["key"] == "austria_jordan":
        points = [
            ((0.22, 0.53), (0.76, 0.46), "SCHMID"),
            ((0.78, 0.58), (0.28, 0.48), "OLWAN"),
            ((0.88, 0.20), (0.78, 0.42), "CK"),
            ((0.70, 0.62), (0.78, 0.48), "PK"),
        ]
    for i, (a, b, label) in enumerate(points[: scene_idx + 1]):
        sx, sy = x1 + a[0] * (x2 - x1), y1 + a[1] * (y2 - y1)
        ex, ey = x1 + b[0] * (x2 - x1), y1 + b[1] * (y2 - y1)
        color = match["accent"] if i % 2 == 0 else (255, 255, 255)
        draw.line((sx, sy, ex, ey), fill=color, width=6)
        draw.ellipse((sx - 11, sy - 11, sx + 11, sy + 11), fill=(57, 127, 236), outline=(255, 255, 255), width=3)
        draw.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=(238, 58, 68), outline=(255, 255, 255), width=3)
        lf, wrapped = fitted(draw, label, 88, 16, 12, stroke=2, max_lines=1)
        draw.text((ex - 40, ey - 34), wrapped, font=lf, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))


def player_card(canvas, match, label):
    draw = ImageDraw.Draw(canvas)
    x1, y1, x2, y2 = 34, 230, 338, 650
    asset = match["asset_dir"] / match["hero_asset"]
    if asset.exists():
        image = cover_crop(asset, (x2 - x1, y2 - y1), match["focus"])
        canvas.paste(image, (x1, y1))
    else:
        draw.rounded_rectangle((x1, y1, x2, y2), radius=8, fill=(20, 45, 52))
    draw.rounded_rectangle((x1, y1, x2, y2), radius=10, outline=match["accent"], width=4)
    draw.rectangle((x1 + 4, y2 - 72, x2 - 4, y2 - 4), fill=(0, 0, 0))
    pf, name = fitted(draw, match["hero_name"], 260, 30, 12, stroke=3, max_lines=1)
    draw.text((x1 + 16, y2 - 58), name, font=pf, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    sf, sub = fitted(draw, label, 260, 22, 15, stroke=2, max_lines=1)
    draw.text((x1 + 16, y2 - 30), sub, font=sf, fill=match["accent"], stroke_width=2, stroke_fill=(0, 0, 0))


def frame(match, spec, idx):
    set_lang_font("ja" if spec["suffix"] == "japanese" else "zh" if spec["suffix"] == "chinese" else "en")
    canvas = Image.new("RGB", (W, H), (4, 14, 18))
    draw = ImageDraw.Draw(canvas)
    bg(draw)

    if idx == 0:
        asset = match["asset_dir"] / match["hero_asset"]
        if asset.exists():
            canvas.paste(cover_crop(asset, (W, H), match["focus"]), (0, 0))
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.rectangle((0, 0, W, 260), fill=(0, 0, 0, 150))
        for y in range(H):
            alpha = int(225 * max(0, (y - 500) / 620))
            od.line((0, y, W, y), fill=(0, 0, 0, min(230, alpha)))
        canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay).convert("RGB")
        draw = ImageDraw.Draw(canvas)
        header(draw, match, spec)
        hf, hook = fitted(draw, spec["hook"], 650, 58, 28, stroke=5, max_lines=2)
        center(draw, hook, 108, hf, fill=match["accent"], stroke=5, spacing=8)
        sf, sub = fitted(draw, spec["sub"], 650, 40, 23, stroke=4, max_lines=1)
        center(draw, sub, 240, sf, fill=(255, 255, 255), stroke=4)
        draw.rounded_rectangle((50, 930, W - 50, 1096), radius=18, fill=(0, 0, 0), outline=match["accent"], width=4)
        lf, line = fitted(draw, match["score"], 560, 45, 26, stroke=3, max_lines=1)
        center(draw, line, 966, lf, fill=(255, 255, 255), stroke=3)
        mf, msg = fitted(draw, "WORLD CUP STATEMENT", 560, 34, 20, stroke=3, max_lines=1)
        center(draw, msg, 1032, mf, fill=match["accent"], stroke=3)
        return canvas

    header(draw, match, spec)
    tf, title = fitted(draw, spec["scene_titles"][idx - 1], 650, 42, 23, stroke=4, max_lines=2)
    center(draw, title, 88, tf, fill=match["accent"], stroke=4)
    draw_flags(draw, match)
    score_font, score = fitted(draw, match["score"], 360, 31, 20, stroke=3, max_lines=1)
    center(draw, score, 170, score_font, fill=(255, 255, 255), stroke=3)
    label = "HAT TRICK" if match["key"] == "argentina_algeria" else "WINNER"
    player_card(canvas, match, label)
    pitch(draw, match, min(idx - 1, 3))
    timeline = match["timeline"][min(idx - 1, 3)]
    bar = f"{timeline[0]} {timeline[1]} / {timeline[2]}"
    draw.rounded_rectangle((260, 672, 666, 728), radius=8, fill=(0, 0, 0), outline=(238, 58, 68), width=3)
    bf, btxt = fitted(draw, bar, 360, 23, 14, stroke=2, max_lines=1)
    center(draw, btxt, 688, bf, fill=(255, 255, 255), stroke=2)
    draw.rounded_rectangle((50, 796, W - 50, 1038), radius=16, fill=(0, 0, 0), outline=(255, 255, 255), width=3)
    body = spec["scene_bodies"][idx - 1]
    body_font, wrapped = fitted(draw, body, 570, 35, 24, stroke=3, max_lines=3)
    center(draw, wrapped, 850, body_font, fill=(255, 255, 255), stroke=3, spacing=11)
    draw.text((W - 252, H - 28), match["credit"], font=font(13), fill=(230, 230, 230))
    return canvas


def create_tts_segments(api_key, out_dir, lang, spec):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    paths = []
    durations = []
    tts_segments = prepare_tts_segments_for_language(lang, spec["tts"])
    if is_japanese_language_key(lang):
        validate_japanese_tts_pronunciations(tts_segments, f"{out_dir.name} {lang} TTS")
    spec["tts"] = tts_segments
    for idx, text in enumerate(tts_segments):
        audio_path = out_dir / f"_{lang}_scene_{idx}.mp3"
        payload = {
            "model": MODEL,
            "voice": VOICE,
            "input": text,
            "instructions": VOICE_INSTRUCTIONS[lang],
            "response_format": "mp3",
        }
        req = urllib.request.Request(
            "https://api.openai.com/v1/audio/speech",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                audio_path.write_bytes(resp.read())
        except urllib.error.HTTPError as exc:
            print(f"TTS request failed: HTTP {exc.code}", file=sys.stderr)
            print(exc.read().decode("utf-8", errors="replace")[:1000], file=sys.stderr)
            raise SystemExit(1)
        paths.append(audio_path)
        durations.append(media_duration(ffmpeg, audio_path))
    return paths, durations


def concatenate(out_dir, lang, paths):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    combined = out_dir / f"_{lang}_scenes_combined.m4a"
    command = [ffmpeg, "-y"]
    for path in paths:
        command += ["-i", str(path)]
    filters = []
    labels = []
    for idx in range(len(paths)):
        label = f"s{idx}"
        pad = "apad=pad_dur=0.16" if idx < len(paths) - 1 else "anull"
        filters.append(f"[{idx}:a]{pad}[{label}]")
        labels.append(f"[{label}]")
    filters.append(f"{''.join(labels)}concat=n={len(paths)}:v=0:a=1[outa]")
    command += ["-filter_complex", ";".join(filters), "-map", "[outa]", "-c:a", "aac", "-b:a", "160k", str(combined)]
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for path in paths:
        path.unlink(missing_ok=True)
    return combined


def make_video(match, spec, durations):
    out_dir = match["out_dir"]
    temp = out_dir / f"_{spec['suffix']}_video_only.mp4"
    frames = [frame(match, spec, idx) for idx in range(len(durations))]
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        for idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            static = frames[idx]
            for n in range(total):
                progress = n / max(1, total - 1)
                zoom = 1.0 + 0.006 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                image = static.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(image.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    thumb = out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_thumbnail.jpg"
    frames[0].save(thumb, quality=95)
    return temp


def mux(match, spec, video, audio):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    output = match["out_dir"] / f"worldcup_iq_{match['number']}_{spec['suffix']}_openai_tts_synced.mp4"
    subprocess.run(
        [ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "-shortest", str(output)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for path in (video, audio):
        for _ in range(5):
            try:
                path.unlink(missing_ok=True)
                break
            except PermissionError:
                time.sleep(0.3)
    return output


def write_support(match, timing):
    out_dir = match["out_dir"]
    for lang, spec in match["lang"].items():
        suffix = spec["suffix"]
        (out_dir / f"worldcup_iq_{match['number']}_{suffix}_upload_text.txt").write_text(spec["upload"], encoding="utf-8")
        if REQUIRED_HASHTAGS not in spec["upload"]:
            raise RuntimeError(f"Required hashtags missing from {suffix} upload text")
    (out_dir / "timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "sources.md").write_text("\n".join(f"- {url}" for url in match["sources"]) + "\n", encoding="utf-8")
    write_upload_workflow_files(out_dir, timing=timing, default_schedule_time="19:30")


def run():
    api_key = key()
    for match in MATCHES:
        match["out_dir"].mkdir(parents=True, exist_ok=True)
        if not (match["asset_dir"] / match["hero_asset"]).exists():
            raise FileNotFoundError(match["asset_dir"] / match["hero_asset"])
        timing = {}
        for lang, spec in match["lang"].items():
            print(f"Generating {match['key']} {lang}...")
            audio_parts, audio_durations = create_tts_segments(api_key, match["out_dir"], lang, spec)
            durations = [audio_durations[0]] + [d + 0.16 for d in audio_durations[1:]]
            audio = concatenate(match["out_dir"], lang, audio_parts)
            video = make_video(match, spec, durations)
            output = mux(match, spec, video, audio)
            duration = media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
            validate_video_duration(duration, output.name)
            timing[lang] = []
            cursor = 0.0
            for idx, duration_part in enumerate(durations):
                timing[lang].append({"scene": idx + 1, "start_seconds": round(cursor, 2), "end_seconds": round(cursor + duration_part, 2)})
                cursor += duration_part
            print(f"  -> {output.name} ({duration:.2f}s)")
        write_support(match, timing)
        print(f"Done: {match['out_dir']}")


if __name__ == "__main__":
    run()
