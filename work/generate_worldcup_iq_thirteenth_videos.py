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
from PIL import Image, ImageDraw

import generate_worldcup_iq_fifth_videos as base
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_thirteenth_post_japan_netherlands"
ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / "worldcup_iq_13_japan"
W, H, FPS = base.W, base.H, 24
NUMBER = "13"
DAY = "DAY 10"

REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "中村敬斗は、なかむら けいと。鎌田大地は、かまだ だいち。"
        "伊東純也は、いとう じゅんや。小川航基は、おがわ こうき。久保建英は、くぼ たけふさ。"
        "堂安律は、どうあん りつ。上田綺世は、うえだ あやせ。"
        "五十七分は、ごじゅうななふん。八十九分は、はちじゅうきゅうふん、と自然に読んでください。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong. Pronounce Keito Nakamura, Daichi Kamada, Koki Ogawa, "
        "Takefusa Kubo, Ritsu Doan, and Ayase Ueda carefully."
    ),
    "zh": (
        "请用热情、有力量、清晰的中文男体育主持人口吻朗读。节奏要有世界杯赛后节目的期待感，"
        "但不要过度喊叫，也不要太快。第一句要特别有冲击力。日本球员姓名请读得清楚自然。"
    ),
}

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "日本、価値ある勝ち点1！",
        "score": "オランダ 2-2 日本",
        "thumb": "オランダ相手に勝ち点1",
        "titles": [
            "日本は3-4-2-1でスタート",
            "57分、中村敬斗が動かす",
            "89分、右CKから追いつく",
            "この勝ち点1は大きい",
        ],
        "bodies": [
            "上田を先頭に久保と前田\n中央を締めて、外から前進",
            "左WB中村が内側へ侵入\n低い一撃で試合を振り出しへ",
            "伊東純也の右CK\n小川が合わせ、鎌田がコースを変える",
            "強豪相手に二度追いつく\n次戦へつながる貴重な1ポイント",
        ],
        "tts_segments": [
            "日本、価値ある勝ち点一です！ オランダ相手に二対二、最後まで食らいつき、グループ初戦で貴重な一ポイントをもぎ取りました。",
            "日本の入りは三、四、二、一。うえだ あやせを先頭に、くぼ たけふさと前田大然が間で受け、堂安律と中村敬斗が幅を取ります。",
            "五十七分、なかむら けいと。左ウイングバックの位置から内側へ入り、低いシュートで同点。日本の狙いが形になりました。",
            "そして八十九分。右から、いとう じゅんやのコーナーキック。おがわ こうきが頭で合わせ、かまだ だいちがヘディングでコースを変えて同点です。",
            "オランダに二度リードされても追いついた。この勝ち点一は、順位表以上にチームへ勇気を与える一ポイントです！",
        ],
        "upload_text": (
            "日本代表、オランダ相手に2-2のドロー。\n"
            "グループ初戦で、貴重な勝ち点1をもぎ取りました。\n\n"
            "3-4-2-1でスタートした日本は、57分に中村敬斗が同点弾。\n"
            "さらに終盤、89分。伊東純也の右CKに小川航基がヘディングで合わせ、鎌田大地が頭でコースを変えて同点。\n"
            "強豪オランダに二度追いつきました。\n\n"
            "勝ち切れなかった悔しさはありますが、この勝ち点1は大きい。\n"
            "次戦へつながる、日本代表らしい粘りの一戦でした。\n\n"
            "#日本代表 #サッカー日本代表 #オランダ代表 #ワールドカップ #W杯 #勝ち点1 #中村敬斗 #鎌田大地 #久保建英 #堂安律 #戦術分析 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "Japan steal a priceless point!",
        "score": "NETHERLANDS 2-2 JAPAN",
        "thumb": "A PRICELESS POINT",
        "titles": [
            "Japan began in a 3-4-2-1",
            "57': Nakamura changes it",
            "89': right-side corner",
            "One point with real value",
        ],
        "bodies": [
            "Ueda led the line\nKubo and Maeda worked between zones",
            "Nakamura stepped inside from the left\nA low strike made it level",
            "Ito's corner from the right\nOgawa flicks it, Kamada redirects",
            "Twice behind, twice back\nA draw that can shape Group F",
        ],
        "tts_segments": [
            "Japan have stolen a priceless point! Against the Netherlands, a two-two draw became a statement of resilience in their World Cup opener.",
            "Japan started in a three-four-two-one. Ayase Ueda led the line, with Takefusa Kubo and Daizen Maeda between the lines, while Ritsu Doan and Keito Nakamura gave the team width.",
            "In the fifty-seventh minute, Keito Nakamura stepped inside from the left wing-back channel and struck low to bring Japan level.",
            "Then in the eighty-ninth minute, Junya Ito delivered the corner from the right. Koki Ogawa met it with a header, and Daichi Kamada redirected it with his own header to equalize.",
            "Twice behind, twice back. Against a European heavyweight, this is more than one point on the table. It is belief for the next match.",
        ],
        "upload_text": (
            "Japan earned a 2-2 draw against the Netherlands and took a priceless point from their World Cup opener.\n\n"
            "Japan started in a 3-4-2-1, with Ayase Ueda up front and Takefusa Kubo plus Daizen Maeda between the lines.\n"
            "Keito Nakamura equalized in the 57th minute.\n"
            "Then in the 89th, Junya Ito's right-side corner found Koki Ogawa, whose header was redirected by Daichi Kamada for the equalizer.\n\n"
            "Twice behind, twice back. This point matters.\n\n"
            "#Japan #SamuraiBlue #Netherlands #WorldCup #GroupF #KeitoNakamura #DaichiKamada #TakefusaKubo #FootballTactics "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "日本抢下宝贵1分！",
        "score": "荷兰 2-2 日本",
        "thumb": "宝贵的1分",
        "titles": [
            "日本以3-4-2-1开局",
            "第57分钟，中村敬斗扳平",
            "第89分钟，右侧角球追平",
            "这1分价值很高",
        ],
        "bodies": [
            "上田绮世顶在最前\n久保与前田在肋部活动",
            "中村从左路内切\n低射让比赛回到同一起点",
            "伊东纯也右侧开出角球\n小川头球，鎌田再用头改变方向",
            "两次落后，两次追平\n这是一场能提升信心的平局",
        ],
        "tts_segments": [
            "日本队抢下宝贵的一分！面对荷兰，日本二比二战平对手，在世界杯小组首战展现了强大的韧性。",
            "日本开局使用三四二一。上田绮世顶在最前，久保建英和前田大然在中间区域活动，堂安律与中村敬斗负责拉开宽度。",
            "第五十七分钟，中村敬斗从左翼卫位置进入内侧，低射破门，把比分扳平。",
            "第八十九分钟，伊东纯也从右侧开出角球。小川航基头球争到第一点，鎌田大地再用头改变方向，把比分追平。",
            "两次落后，两次追平。面对欧洲强队，这不只是积分榜上的一分，更是给下一场比赛带来信心的一分。",
        ],
        "upload_text": (
            "日本队2-2战平荷兰，拿到世界杯小组首战的宝贵1分。\n\n"
            "日本以3-4-2-1开局，上田绮世突前，久保建英和前田大然在中间区域活动。\n"
            "第57分钟，中村敬斗扳平比分。\n"
            "第89分钟，伊东纯也从右侧开出角球，小川航基头球争到第一点，鎌田大地再用头改变方向完成追平。\n\n"
            "两次落后，两次追回。这1分，非常关键。\n\n"
            "#日本队 #荷兰队 #世界杯 #小组赛 #中村敬斗 #鎌田大地 #久保建英 #足球战术 #比赛分析 "
            + REQUIRED_HASHTAGS
        ),
    },
}


def crop_lineup(filename, width, height):
    source = Image.open(ASSET_DIR / filename).convert("RGB")
    # Remove the phone status bar and halftime scoreboard so the final 2-2 result remains clear.
    cropped = source.crop((0, 205, source.width, min(source.height, 1095)))
    iw, ih = cropped.size
    scale = max(width / iw, height / ih)
    resized = cropped.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = (resized.width - width) // 2
    top = max(0, min(resized.height - height, 6))
    return resized.crop((left, top, left + width, top + height))


def bg():
    image = Image.new("RGB", (W, H), (3, 15, 20))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 4 * t), int(16 + 28 * t), int(22 + 22 * t)))
    draw.rectangle((0, 775, W, H), fill=(8, 66, 45))
    for x in range(-120, W + 160, 78):
        draw.line((x, 775, x - 115, H), fill=(72, 130, 88), width=2)
    for y in range(835, H, 84):
        draw.line((0, y, W, y), fill=(72, 130, 88), width=2)
    draw.arc((55, 855, W - 55, 1315), 180, 360, fill=(225, 238, 226), width=4)
    return image


def header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    draw.text((W - 112, 20), DAY, font=base.FONT_SMALL, fill=(255, 218, 72))


def draw_flag_japan(draw, box):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=8, fill=(250, 250, 250), outline=(220, 220, 220), width=2)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    r = min(x2 - x1, y2 - y1) * 0.23
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(188, 0, 45))


def draw_flag_netherlands(draw, box):
    x1, y1, x2, y2 = box
    h = y2 - y1
    draw.rounded_rectangle(box, radius=8, fill=(255, 255, 255), outline=(220, 220, 220), width=2)
    draw.rectangle((x1, y1, x2, y1 + h / 3), fill=(174, 28, 40))
    draw.rectangle((x1, y1 + 2 * h / 3, x2, y2), fill=(33, 70, 139))


def draw_score(draw, spec, y=160):
    draw_flag_netherlands(draw, (85, y + 5, 185, y + 65))
    draw_flag_japan(draw, (W - 185, y + 5, W - 85, y + 65))
    score_font = base.fitted_font(draw, spec["score"], 420, 48, min_size=34, stroke=4)
    base.draw_center(draw, spec["score"], y + 3, score_font, fill=(255, 218, 72), stroke=4)


def draw_lineup_panel(draw, image, filename, box, label, accent):
    x1, y1, x2, y2 = box
    panel = crop_lineup(filename, x2 - x1, y2 - y1)
    image.paste(panel, (x1, y1))
    overlay = Image.new("RGBA", (x2 - x1, y2 - y1), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle((0, 0, x2 - x1, 60), fill=(0, 0, 0, 150))
    image.paste(overlay, (x1, y1), overlay)
    draw.rounded_rectangle(box, radius=16, outline=accent, width=5)
    label_font = base.fitted_font(draw, label, x2 - x1 - 20, 30, min_size=21, stroke=3)
    tw, _ = base.text_size(draw, label, label_font, stroke=3)
    draw.text(
        (x1 + (x2 - x1 - tw) / 2, y1 + 18),
        label,
        font=label_font,
        fill="white",
        stroke_width=3,
        stroke_fill="black",
    )


def pitch_box(draw, box):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=(17, 103, 61), outline=(235, 245, 235), width=4)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.line((cx, y1, cx, y2), fill=(235, 245, 235), width=2)
    draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline=(235, 245, 235), width=2)
    draw.rectangle((x1, cy - 78, x1 + 58, cy + 78), outline=(235, 245, 235), width=2)
    draw.rectangle((x2 - 58, cy - 78, x2, cy + 78), outline=(235, 245, 235), width=2)


def dot(draw, point, color, r=15):
    x, y = point
    draw.ellipse((x - r, y - r, x + r, y + r), fill=color, outline="white", width=2)


def draw_tactical_scene(draw, mode):
    box = (78, 270, W - 78, 815)
    pitch_box(draw, box)
    x1, y1, x2, y2 = box
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    blue, orange, yellow, red = (40, 126, 220), (240, 103, 35), (255, 218, 72), (225, 50, 64)

    if mode == "shape":
        japan = [
            (cx, y2 - 54),
            (x1 + 98, y2 - 142), (cx, y2 - 164), (x2 - 98, y2 - 142),
            (x1 + 65, cy + 65), (cx - 60, cy + 28), (cx + 60, cy + 28), (x2 - 65, cy + 65),
            (cx - 85, cy - 92), (cx + 85, cy - 92),
            (cx, y1 + 80),
        ]
        for p in japan:
            dot(draw, p, blue, r=13)
        draw.line((x1 + 65, cy + 65, x1 + 132, cy - 18), fill=yellow, width=7)
        draw.line((x2 - 65, cy + 65, x2 - 132, cy - 18), fill=yellow, width=7)
        draw.text((x1 + 35, y2 + 20), "3-4-2-1  →  5-4-1 BLOCK", font=base.FONT_SMALL, fill="white", stroke_width=2, stroke_fill="black")
    elif mode == "nakamura":
        start, inside, finish = (x1 + 105, cy + 55), (cx - 30, cy - 12), (x2 - 55, cy - 8)
        dot(draw, start, blue)
        dot(draw, inside, blue)
        dot(draw, finish, red)
        draw.line((*start, *inside), fill=yellow, width=8)
        draw.line((*inside, *finish), fill="white", width=7)
        draw.polygon([(finish[0], finish[1]), (finish[0] - 25, finish[1] - 12), (finish[0] - 24, finish[1] + 14)], fill="white")
        for p in [(cx + 35, cy + 42), (x2 - 120, cy - 74), (cx - 82, cy - 55)]:
            dot(draw, p, orange, r=13)
        draw.text((x1 + 40, y2 + 20), "LEFT WING-BACK STEPS INSIDE", font=base.FONT_SMALL, fill="white", stroke_width=2, stroke_fill="black")
    else:
        corner = (x2 - 12, y2 - 18)
        ogawa = (x2 - 110, cy + 44)
        kamada = (x2 - 62, cy + 12)
        goal = (x2 - 8, cy - 8)
        dot(draw, corner, yellow, r=12)
        dot(draw, ogawa, blue)
        dot(draw, kamada, blue)
        dot(draw, goal, red)
        draw.line((*corner, *ogawa), fill=yellow, width=8)
        draw.line((*ogawa, *kamada), fill="white", width=7)
        draw.line((*kamada, *goal), fill="white", width=7)
        for p in [(x2 - 145, cy + 8), (x2 - 178, cy + 58), (x2 - 88, cy + 82)]:
            dot(draw, p, blue, r=12)
        for p in [(x2 - 122, cy - 55), (x2 - 156, cy + 34), (x2 - 72, cy - 38)]:
            dot(draw, p, orange, r=12)
        small = base.font(17)
        draw.text((corner[0] - 90, corner[1] - 38), "ITO CK", font=small, fill=yellow, stroke_width=2, stroke_fill="black")
        draw.text((ogawa[0] - 88, ogawa[1] + 18), "OGAWA", font=small, fill="white", stroke_width=2, stroke_fill="black")
        draw.text((kamada[0] - 110, kamada[1] - 35), "KAMADA", font=small, fill="white", stroke_width=2, stroke_fill="black")
        label = "89' RIGHT CK: ITO → OGAWA → KAMADA"
        label_font = base.fitted_font(draw, label, x2 - x1 - 50, 25, min_size=15, stroke=2)
        draw.text((x1 + 25, y2 + 20), label, font=label_font, fill="white", stroke_width=2, stroke_fill="black")


def draw_duel_cards(draw, image):
    draw_lineup_panel(draw, image, "netherlands_lineup.jpg", (32, 270, 347, 818), "NETHERLANDS 4-3-3", (245, 103, 35))
    draw_lineup_panel(draw, image, "japan_lineup.jpg", (373, 270, 688, 818), "JAPAN 3-4-2-1", (255, 255, 255))
    base.draw_panel(draw, (105, 850, W - 105, 915), fill=(0, 0, 0), outline=(255, 218, 72), width=4, radius=12)
    base.draw_center(draw, "TWO DIFFERENT SHAPES, ONE HARD POINT", 868, base.font(22), fill="white", stroke=2)


def draw_bottom_text(draw, text):
    base.draw_panel(draw, (50, 930, W - 50, 1172), fill=(0, 0, 0), outline="white", width=3, radius=18)
    body_font = base.fitted_font(draw, text, 560, 34, min_size=23, stroke=3, spacing=12)
    base.draw_center(draw, text, 970, body_font, fill="white", stroke=3, spacing=12)


def frame_for(spec, scene_idx, progress):
    image = bg()
    draw = ImageDraw.Draw(image)
    header(draw, spec)

    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 42, 58, min_size=36, stroke=5)
        base.draw_center(draw, spec["hook"], 105, hook_font, fill="white", stroke=5)
        draw_score(draw, spec, y=182)
        draw_duel_cards(draw, image)
        base.draw_panel(draw, (72, 945, W - 72, 1110), fill=(0, 0, 0), outline=(255, 218, 72), width=5, radius=18)
        thumb_font = base.fitted_font(draw, spec["thumb"], 530, 42, min_size=30, stroke=4)
        base.draw_center(draw, spec["thumb"], 992, thumb_font, fill="white", stroke=4)
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 42, 45, min_size=28, stroke=4)
        base.draw_center(draw, title, 106, title_font, fill=(255, 218, 72), stroke=4)
        draw_score(draw, spec, y=174)
        if scene_idx == 1:
            draw_lineup_panel(draw, image, "japan_lineup.jpg", (70, 290, 650, 830), "JAPAN 3-4-2-1", (255, 255, 255))
        elif scene_idx == 2:
            draw_tactical_scene(draw, "nakamura")
        elif scene_idx == 3:
            draw_tactical_scene(draw, "corner")
        else:
            draw_tactical_scene(draw, "shape")
        draw_bottom_text(draw, spec["bodies"][scene_idx - 1])

    credit = "Formation images: user-provided match app screenshots"
    credit_font = base.font(11)
    tw, _ = base.text_size(draw, credit, credit_font, stroke=1)
    draw.text((W - tw - 10, H - 21), credit, font=credit_font, fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 101 - pulse, W - 52 + pulse, 101 + pulse), fill=(255, 218, 72))
    return image


def make_video(lang, spec, durations):
    base.set_language_fonts(lang)
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    writer = imageio.get_writer(
        temp,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    first = None
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                frame = frame_for(spec, scene_idx, progress)
                zoom = 1.0 + 0.008 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                array = np.asarray(frame.crop((left, top, left + W, top + H)))
                if first is None:
                    first = Image.fromarray(array)
                writer.append_data(array)
    finally:
        writer.close()
    if first:
        first.save(OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_thumbnail.jpg", quality=95)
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
            "-c",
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


def write_support_files(timing):
    for spec in LANG.values():
        (OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_upload_text.txt").write_text(
            spec["upload_text"], encoding="utf-8"
        )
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
    (OUT_DIR / "sync_timing.json").write_text(
        json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (OUT_DIR / "sources.md").write_text(
        "\n".join(
            [
                "# Sources",
                "",
                "- Netherlands v Japan live report, The Guardian, June 14, 2026.",
                "  https://www.theguardian.com/football/live/2026/jun/14/netherlands-v-japan-world-cup-2026-live",
                "- Japan late equalizer detail: right-side corner, Koki Ogawa header, Daichi Kamada redirect.",
                "  https://www.theguardian.com/football/live/2026/jun/14/netherlands-v-japan-world-cup-2026-live?page=with%3Ablock-6a2f217e8f08b3c2b5d2f27e",
                "- Japanese report: Junya Ito corner, Koki Ogawa header, official goal credited to Daichi Kamada.",
                "  https://www.goal.com/jp/%E3%83%8B%E3%83%A5%E3%83%BC%E3%82%B9/japan-netherlands-world-cup-202060615/blt8d072d0cd136dfbb",
                "- Netherlands 2-2 Japan report, Cadena SER, June 14, 2026.",
                "  https://cadenaser.com/nacional/2026/06/14/paises-bajos-2-2-japon-resumen-resultado-y-goles-del-partido-del-grupo-f-del-mundial-2026-cadena-ser/",
                "- Formation screenshots: user-provided match app images.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    base.OUT_DIR = OUT_DIR
    key = base.api_key()
    selected = sys.argv[1:] or ["ja", "zh", "en"]
    timing = {}
    outputs = []
    for lang in selected:
        if lang not in LANG:
            raise SystemExit(f"Unknown language: {lang}")
        spec = dict(LANG[lang])
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        durations = [
            duration + (0.18 if idx < len(speech_durations) - 1 else 0.0)
            for idx, duration in enumerate(speech_durations)
        ]
        validate_video_duration(sum(durations), f"japan netherlands {lang} narration")
        video = make_video(lang, spec, durations)
        audio = base.concatenate_tts(lang, audio_paths)
        outputs.append(mux(spec, video, audio))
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
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
