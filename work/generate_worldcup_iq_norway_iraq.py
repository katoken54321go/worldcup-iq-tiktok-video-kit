import json
import math
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

import generate_worldcup_iq_fifth_videos as base
from growth_thumbnail import save_growth_thumbnails
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_twentythird_post_iraq_norway"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_23_iraq_norway"

W, H, FPS = base.W, base.H, 24
NUMBER = "23"
DAY = "DAY 13"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

FIFA_URL = "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/iraq-norway-group-e-match-review"
ESPN_URL = "https://www.espn.com/soccer/match/_/gameId/760430/iraq-norway"
COMMONS_URL = "https://commons.wikimedia.org/wiki/File:Erling_Haaland_June_2025.jpg"

MATCH = {
    "number": NUMBER,
    "output": OUT_DIR.name,
    "teams": ("IRAQ", "NORWAY"),
    "score": "IRAQ 1-4 NORWAY",
    "accent": (255, 213, 65),
    "day": DAY,
    "hero_name": "ERLING HAALAND",
    "hero_asset": "work/match_assets/worldcup_iq_23_iraq_norway/erling_haaland_norway_cc.jpg",
    "hero_focus_x": 0.50,
    "hero_focus_y": 0.03,
    "cover_question": {
        "ja": "初戦で2発、何が違った？",
        "zh": "首战两球，关键在哪？",
        "en": "TWO GOALS ON DEBUT. WHY?",
    },
}

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "アーリング・ハーランド、アイメン・フセイン、レオ・エスティゴーは自然な日本語で丁寧に読んでください。"
    ),
    "zh": (
        "请用明亮、有力量、节奏清晰的中文体育解说风格朗读。"
        "像世界杯赛前节目一样制造期待感，但不要喊得过度，也不要过快。"
        "开头第一句要特别有冲击力。球员姓名要自然清楚。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong and pronounce player names carefully."
    ),
}

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "ハーランド、初戦で2発！",
        "subtitle": "イラク 1-4 ノルウェー",
        "score": "IRAQ 1-4 NORWAY",
        "scene_titles": [
            "29分、エースが先制",
            "39分、イラクが追いつく",
            "43分、ハーランドが再加速",
            "後半は高さとセットプレー",
            "ノルウェー、危険な船出",
        ],
        "scene_bodies": [
            "ハーランドがW杯初戦で先制\nノルウェーが流れをつかむ",
            "アイメン・フセインの同点弾\n試合は一度振り出しへ",
            "前半終了前に再びハーランド\n一気に主導権を奪い返す",
            "エスティゴーが追加点\n終盤のオウンゴールで4点目",
            "初戦からエースが2得点\n大会の注目国に名乗り",
        ],
        "tactical_labels": ["HAALAND", "HUSSEIN", "OSTIGARD", "OWN GOAL"],
        "tts_segments": [
            "ハーランド、ワールドカップ初登場でいきなり2発！ノルウェーがイラクを4対1で下し、強烈な開幕メッセージを叩き込みました。",
            "前半29分、アーリング・ハーランドが先制。イラクも39分、アイメン・フセインが追いつき、試合は一度わからなくなります。",
            "しかし43分、またしてもハーランド。前半のうちに勝ち越し、ノルウェーが主導権を握り返します。",
            "後半は高さとセットプレー。レオ・エスティゴーが追加点、終盤にもオウンゴールで突き放しました。",
            "初戦からエースが2点。ノルウェーは、この大会の危険な存在です。",
        ],
        "upload_text": (
            "ハーランド、W杯初戦でいきなり2発。\n"
            "ノルウェーがイラクを4-1で下し、強烈な大会初戦を見せました。\n\n"
            "39分にイラクが追いついた時間帯もありましたが、43分の勝ち越し弾で流れは再びノルウェーへ。\n"
            "後半は高さとセットプレーで突き放しました。\n\n"
            "#ワールドカップ #ノルウェー代表 #イラク代表 #ハーランド #サッカー解説 #W杯サッカーIQラボ "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "哈兰德首秀两球！",
        "subtitle": "伊拉克 1-4 挪威",
        "score": "IRAQ 1-4 NORWAY",
        "scene_titles": [
            "第29分钟，核心先开纪录",
            "第39分钟，伊拉克扳平",
            "第43分钟，哈兰德再进",
            "下半场靠高度拉开",
            "挪威发出强烈信号",
        ],
        "scene_bodies": [
            "哈兰德世界杯首战破门\n挪威先掌握节奏",
            "艾曼·侯赛因扳平比分\n比赛重新回到悬念",
            "半场前哈兰德再度得分\n挪威马上夺回主动",
            "厄斯蒂高德扩大优势\n最后又制造乌龙球",
            "核心首战两球\n挪威成为危险球队",
        ],
        "tactical_labels": ["HAALAND", "HUSSEIN", "OSTIGARD", "OWN GOAL"],
        "tts_segments": [
            "哈兰德世界杯首秀就梅开二度！挪威四比一击败伊拉克，第一场就打出了强烈存在感。",
            "第29分钟，埃尔林·哈兰德先开纪录。伊拉克在第39分钟由艾曼·侯赛因扳平，比赛一度重新打开。",
            "但第43分钟，又是哈兰德完成进球。挪威在半场结束前重新拿回领先。",
            "下半场，挪威继续利用高度和定位球。厄斯蒂高德扩大比分，最后又靠乌龙球锁定胜局。",
            "首战两球的哈兰德，让挪威从第一天起就变得非常危险。",
        ],
        "upload_text": (
            "哈兰德世界杯首秀梅开二度。\n"
            "挪威4比1击败伊拉克，第一场就打出强烈信号。\n\n"
            "伊拉克一度扳平，但挪威很快重新领先，并在下半场靠高度和定位球拉开比分。\n\n"
            "#世界杯 #挪威队 #伊拉克队 #哈兰德 #足球解说 #世界杯足球IQ实验室 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "HAALAND ARRIVES!",
        "subtitle": "IRAQ 1-4 NORWAY",
        "score": "IRAQ 1-4 NORWAY",
        "scene_titles": [
            "29' Haaland strikes first",
            "39' Iraq answer back",
            "43' Haaland hits again",
            "Height decides the second half",
            "Norway announce themselves",
        ],
        "scene_bodies": [
            "A World Cup debut goal\nNorway grab control early",
            "Aymen Hussein levels it\nThe match briefly resets",
            "Haaland scores before halftime\nNorway take control again",
            "Ostigard adds the third\nAn own goal seals the fourth",
            "Two goals for the star striker\nNorway look dangerous",
        ],
        "tactical_labels": ["HAALAND", "HUSSEIN", "OSTIGARD", "OWN GOAL"],
        "tts_segments": [
            "Haaland announces himself on the World Cup stage! Norway beat Iraq four-one, and Erling Haaland scored twice on his tournament debut.",
            "In the 29th minute, Haaland opened the scoring. Iraq answered in the 39th through Aymen Hussein, and suddenly the game was alive again.",
            "But in the 43rd minute, Haaland struck once more. Norway went into halftime back in front, with control restored.",
            "After the break, Norway leaned on height and set pieces. Leo Ostigard added the third, and a late own goal sealed it.",
            "Two goals in game one. Norway have arrived as a team nobody should ignore.",
        ],
        "upload_text": (
            "Erling Haaland scored twice on his World Cup debut as Norway beat Iraq 4-1.\n\n"
            "Iraq had a real response through Aymen Hussein, but Norway took control before halftime and pulled away with height, set pieces, and pressure.\n\n"
            "#WorldCup #Norway #Iraq #Haaland #SoccerAnalysis #WorldCupIQLab "
            + REQUIRED_HASHTAGS
        ),
    },
}


def text_size(draw, text, font, stroke=0, spacing=8):
    box = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def fitted_font(draw, text, max_width, start_size, min_size=22, stroke=3):
    for size in range(start_size, min_size - 1, -2):
        candidate = base.font(size)
        width, _ = text_size(draw, text, candidate, stroke=stroke)
        if width <= max_width:
            return candidate
    return base.font(min_size)


def draw_center(draw, text, y, font, fill=(255, 255, 255), stroke=4, spacing=8):
    width, _ = text_size(draw, text, font, stroke=stroke, spacing=spacing)
    draw.multiline_text(
        ((W - width) / 2, y),
        text,
        font=font,
        fill=fill,
        spacing=spacing,
        align="center",
        stroke_width=stroke,
        stroke_fill=(0, 0, 0),
    )


def cover_crop(path, size, focus_x=0.5, focus_y=0.18):
    image = Image.open(path).convert("RGB")
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus_x)
    top = int((image.height - th) * focus_y)
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def draw_background(draw):
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 7 * t), int(15 + 40 * t), int(20 + 32 * t)))
    draw.rectangle((0, 760, W, H), fill=(5, 66, 45))
    for x in range(-120, W + 120, 64):
        draw.line((x, 800, x - 160, H), fill=(63, 142, 83), width=1)
    for y in range(835, H, 72):
        draw.line((0, y, W, y), fill=(63, 142, 83), width=1)
    draw.arc((-70, 805, W + 70, 1120), 205, 335, fill=(210, 245, 226), width=3)


def draw_header(draw, spec):
    draw.rectangle((0, 0, W, 66), fill=(0, 0, 0))
    draw.text((24, 18), spec["footer"], font=base.font(25), fill=(235, 235, 235))
    draw.text((W - 112, 18), DAY, font=base.font(25), fill=(255, 213, 65))
    draw.ellipse((650, 82, 666, 98), fill=(255, 213, 65))


def draw_iraq_flag(draw, box):
    x1, y1, x2, y2 = box
    h = (y2 - y1) / 3
    draw.rectangle((x1, y1, x2, y1 + h), fill=(206, 17, 38))
    draw.rectangle((x1, y1 + h, x2, y1 + 2 * h), fill=(255, 255, 255))
    draw.rectangle((x1, y1 + 2 * h, x2, y2), fill=(0, 0, 0))


def draw_norway_flag(draw, box):
    x1, y1, x2, y2 = box
    draw.rectangle(box, fill=(186, 12, 47))
    w, h = x2 - x1, y2 - y1
    vx = x1 + w * 0.35
    hy = y1 + h * 0.50
    draw.rectangle((vx - 12, y1, vx + 12, y2), fill=(255, 255, 255))
    draw.rectangle((x1, hy - 12, x2, hy + 12), fill=(255, 255, 255))
    draw.rectangle((vx - 7, y1, vx + 7, y2), fill=(0, 32, 91))
    draw.rectangle((x1, hy - 7, x2, hy + 7), fill=(0, 32, 91))


def draw_player_card(canvas, spec):
    path = ASSET_DIR / "erling_haaland_norway_cc.jpg"
    x1, y1, x2, y2 = 36, 210, 338, 650
    photo = cover_crop(path, (x2 - x1, y2 - y1), focus_x=0.50, focus_y=0.02)
    canvas.paste(photo, (x1, y1))
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((x1, y1, x2, y2), radius=10, outline=(255, 213, 65), width=4)
    draw.rectangle((x1 + 4, y2 - 76, x2 - 4, y2 - 4), fill=(0, 0, 0))
    draw.text((x1 + 18, y2 - 60), "ERLING HAALAND", font=fitted_font(draw, "ERLING HAALAND", 268, 32), fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    draw.text((x1 + 18, y2 - 38), "2 GOALS", font=base.font(23), fill=(255, 213, 65), stroke_width=2, stroke_fill=(0, 0, 0))


def pitch_point(x1, y1, x2, y2, px, py):
    return (x1 + px * (x2 - x1), y1 + py * (y2 - y1))


def draw_pitch(draw, mode):
    x1, y1, x2, y2 = 366, 230, 680, 640
    draw.rounded_rectangle((x1, y1, x2, y2), radius=10, fill=(20, 112, 69), outline=(230, 245, 230), width=4)
    draw.line(((x1 + x2) / 2, y1, (x1 + x2) / 2, y2), fill=(230, 245, 230), width=2)
    draw.ellipse(((x1 + x2) / 2 - 38, (y1 + y2) / 2 - 38, (x1 + x2) / 2 + 38, (y1 + y2) / 2 + 38), outline=(230, 245, 230), width=2)
    draw.rectangle((x1, y1 + 132, x1 + 44, y2 - 132), outline=(230, 245, 230), width=2)
    draw.rectangle((x2 - 44, y1 + 132, x2, y2 - 132), outline=(230, 245, 230), width=2)

    yellow = (255, 213, 65)
    red = (238, 58, 68)
    blue = (58, 126, 236)
    white = (255, 255, 255)
    scenes = [
        (pitch_point(x1, y1, x2, y2, 0.25, 0.52), pitch_point(x1, y1, x2, y2, 0.72, 0.44), "HAALAND", yellow),
        (pitch_point(x1, y1, x2, y2, 0.77, 0.50), pitch_point(x1, y1, x2, y2, 0.33, 0.47), "HUSSEIN", white),
        (pitch_point(x1, y1, x2, y2, 0.30, 0.36), pitch_point(x1, y1, x2, y2, 0.75, 0.34), "HAALAND", yellow),
        (pitch_point(x1, y1, x2, y2, 0.86, 0.25), pitch_point(x1, y1, x2, y2, 0.72, 0.36), "OSTIGARD", white),
        (pitch_point(x1, y1, x2, y2, 0.35, 0.68), pitch_point(x1, y1, x2, y2, 0.75, 0.56), "OWN GOAL", yellow),
    ]
    for idx, (start, end, label, color) in enumerate(scenes):
        if idx > mode:
            continue
        draw.line((start, end), fill=color, width=6)
        sx, sy = start
        ex, ey = end
        draw.ellipse((sx - 11, sy - 11, sx + 11, sy + 11), fill=blue if idx % 2 else yellow, outline=white, width=3)
        draw.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=red, outline=white, width=3)
        draw.text((ex - 42, ey - 34), label, font=base.font(17), fill=white, stroke_width=2, stroke_fill=(0, 0, 0))


def scene_frame(spec, idx, progress):
    base.set_language_fonts("ja" if spec["suffix"] == "japanese" else "zh" if spec["suffix"] == "chinese" else "en")
    canvas = Image.new("RGB", (W, H), (4, 14, 18))
    draw = ImageDraw.Draw(canvas)
    draw_background(draw)
    draw_header(draw, spec)

    if idx == 0:
        photo = cover_crop(ASSET_DIR / "erling_haaland_norway_cc.jpg", (W, H), focus_x=0.48, focus_y=0.02)
        canvas.paste(photo, (0, 0))
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        for y in range(H):
            alpha = int(210 * max(0, (y - 420) / 650))
            od.line((0, y, W, y), fill=(0, 0, 0, min(225, alpha)))
        od.rectangle((0, 0, W, 210), fill=(0, 0, 0, 135))
        canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay).convert("RGB")
        draw = ImageDraw.Draw(canvas)
        draw_header(draw, spec)
        draw_center(draw, spec["hook"], 112, fitted_font(draw, spec["hook"], 660, 58), fill=(255, 213, 65), stroke=5)
        draw_center(draw, spec["subtitle"], 185, fitted_font(draw, spec["subtitle"], 650, 42), fill=(255, 255, 255), stroke=4)
        draw.rounded_rectangle((56, 962, W - 56, 1110), radius=18, fill=(0, 0, 0), outline=(255, 213, 65), width=4)
        draw_center(draw, "WORLD CUP DEBUT BRACE", 988, fitted_font(draw, "WORLD CUP DEBUT BRACE", 560, 38), fill=(255, 255, 255), stroke=3)
        draw_center(draw, spec["score"], 1042, fitted_font(draw, spec["score"], 560, 36), fill=(255, 213, 65), stroke=3)
        return canvas

    draw_center(draw, spec["scene_titles"][idx], 92, fitted_font(draw, spec["scene_titles"][idx], 650, 45), fill=(255, 213, 65), stroke=4)
    draw_iraq_flag(draw, (70, 160, 178, 226))
    draw.text((194, 171), "1", font=base.font(44), fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    draw_norway_flag(draw, (470, 160, 578, 226))
    draw.text((590, 171), "4", font=base.font(44), fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    draw_player_card(canvas, spec)
    draw_pitch(draw, min(4, idx))

    label = ["29' HAALAND", "39' HUSSEIN", "43' HAALAND", "69' OSTIGARD + OWN GOAL", "FULL TIME"][idx]
    draw.rounded_rectangle((258, 670, 662, 728), radius=8, fill=(0, 0, 0), outline=(238, 58, 68), width=3)
    draw_center(draw, label, 685, fitted_font(draw, label, 360, 24), fill=(255, 255, 255), stroke=2)

    draw.rounded_rectangle((50, 796, W - 50, 1028), radius=16, fill=(0, 0, 0), outline=(255, 255, 255), width=3)
    body_font = fitted_font(draw, spec["scene_bodies"][idx], 560, 34, min_size=25)
    draw_center(draw, spec["scene_bodies"][idx], 850, body_font, fill=(255, 255, 255), stroke=3, spacing=12)
    draw.text((W - 244, H - 28), "Photo: Wikimedia Commons / CC BY-SA", font=base.font(13), fill=(230, 230, 230))
    return canvas


def make_video(lang, spec, durations):
    base.set_language_fonts(lang)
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
            static_frame = cached_frames[scene_idx]
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                zoom = 1.0 + 0.006 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = static_frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(frame.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    save_growth_thumbnails(MATCH, spec, lang, OUT_DIR, ROOT)
    thumb = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_thumbnail.jpg"
    scene_frame(spec, 0, 0).save(thumb, quality=95)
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
            "-movflags",
            "+faststart",
            "-shortest",
            str(output),
        ],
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
                time.sleep(0.35)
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
        for _ in range(5):
            try:
                path.unlink(missing_ok=True)
                break
            except PermissionError:
                time.sleep(0.35)
    return combined


def write_support_files(timing):
    for spec in LANG.values():
        (OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                f"- Japanese: `worldcup_iq_{NUMBER}_japanese_openai_tts_synced.mp4` / `worldcup_iq_{NUMBER}_japanese_upload_text.txt`",
                f"- Chinese: `worldcup_iq_{NUMBER}_chinese_openai_tts_synced.mp4` / `worldcup_iq_{NUMBER}_chinese_upload_text.txt`",
                f"- English: `worldcup_iq_{NUMBER}_english_openai_tts_synced.mp4` / `worldcup_iq_{NUMBER}_english_upload_text.txt`",
                "",
            ]
        ),
        encoding="utf-8",
    )
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "sources.md").write_text(
        "\n".join(
            [
                "# Sources",
                "",
                "Match: Iraq 1-4 Norway, FIFA World Cup 2026.",
                "",
                f"- FIFA match report: {FIFA_URL}",
                f"- ESPN match centre: {ESPN_URL}",
                f"- Haaland image: {COMMONS_URL}",
                "",
                "Image license:",
                "- Erling Haaland June 2025.jpg by MichaelEmilio, via Wikimedia Commons.",
                "- Licensed under CC BY 4.0 as stated on Wikimedia Commons.",
                "",
                "Verified figures used:",
                "- Iraq 1-4 Norway.",
                "- Goals used in script: Erling Haaland 29' and 43', Aymen Hussein 39', Leo Ostigard 69', late own goal.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing)


def check_text_files():
    mojibake_markers = ("繧", "縺", "蜊", "譁", "荳", "莠")
    for path in OUT_DIR.glob("*_upload_text.txt"):
        text = path.read_text(encoding="utf-8")
        if any(marker in text for marker in mojibake_markers):
            raise RuntimeError(f"Mojibake marker found in {path}")
        if REQUIRED_HASHTAGS not in text:
            raise RuntimeError(f"Required hashtags missing from {path}")


def main():
    base.OUT_DIR = OUT_DIR
    base.set_language_fonts("ja")
    key = base.api_key()
    selected = sys.argv[1:] or list(LANG)
    unknown = [lang for lang in selected if lang not in LANG]
    if unknown:
        raise SystemExit(f"Unknown language key(s): {', '.join(unknown)}")

    outputs = []
    timing = {}
    for lang in selected:
        spec = dict(LANG[lang])
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        durations = [duration + (0.18 if idx < len(speech_durations) - 1 else 0.0) for idx, duration in enumerate(speech_durations)]
        validate_video_duration(sum(durations), f"iraq_norway {lang} narration")
        video = make_video(lang, spec, durations)
        audio = concatenate_tts(lang, audio_paths)
        output = mux(spec, video, audio)
        validate_video_duration(base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output), f"{output.name}")
        outputs.append(output)
        start = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append(
                {
                    "scene": idx,
                    "start_seconds": round(start, 2),
                    "end_seconds": round(start + duration, 2),
                    "duration_seconds": round(duration, 2),
                    "narration": spec["tts_segments"][idx],
                }
            )
            start += duration

    write_support_files(timing)
    check_text_files()
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
