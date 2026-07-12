import json
import math
import subprocess
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

from upload_workflow import write_upload_workflow_files
from video_rules import validate_required_upload_hashtags, validate_text_integrity, validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_eightyfirst_post_knockout_bracket"
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_81_knockout_bracket"
JA_SOURCE = ASSET_DIR / "japanese_source_bracket.jpg"
EN_SOURCE = ASSET_DIR / "english_source_bracket.jpg"
EN_BRACKET = ASSET_DIR / "english_generated_bracket.jpg"
W, H, FPS = gen.W, gen.H, gen.FPS
NUMBER = "81"
DAY = "KNOCKOUT"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "力強く聞き取りやすく、ただし叫びすぎず早口になりすぎないでください。"
        "冒頭の一文は特に強く読んでください。"
    ),
    "zh": (
        "请使用明亮、有热量、清晰的中文体育主持人口吻。"
        "节奏要像世界杯淘汰赛前瞻节目，开头第一句要有冲击力，但不要嘶喊或过快。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong."
    ),
}


R32_LEFT = [
    ("Germany", "Paraguay", "6/30 Tue 5:30"),
    ("France", "Sweden", "7/1 Wed 6:00"),
    ("South Africa", "Canada", "6/29 Mon 4:00"),
    ("Netherlands", "Morocco", "6/30 Tue 10:00"),
    ("Portugal", "Croatia", "7/3 Fri 8:00"),
    ("Spain", "Austria", "7/3 Fri 4:00"),
    ("USA", "Bosnia-Herzegovina", "7/2 Thu 9:00"),
    ("Belgium", "Senegal", "7/2 Thu 5:00"),
]

R32_RIGHT = [
    ("Brazil", "Japan", "6/30 Tue 2:00"),
    ("Cote d'Ivoire", "Norway", "7/1 Wed 2:00"),
    ("Mexico", "Ecuador", "7/1 Wed 10:00"),
    ("England", "DR Congo", "7/2 Thu 1:00"),
    ("Argentina", "Cape Verde", "7/4 Sat 7:00"),
    ("Australia", "Egypt", "7/4 Sat 3:00"),
    ("Switzerland", "Algeria", "7/3 Fri 12:00"),
    ("Colombia", "Ghana", "7/4 Sat 10:30"),
]

SPECS = {
    "ja": {
        "suffix": "japanese",
        "font_lang": "ja",
        "bracket": JA_SOURCE,
        "hook": "決勝トーナメント、全カード決定！",
        "cover": "日本は初戦ブラジル\n勝てばコートジボワールかノルウェー",
        "titles": ["日本は6月30日、ブラジルと激突", "欧州強豪が同居する左山", "決勝は7月20日、朝4時"],
        "bodies": [
            "初戦から最大級の相手\n日本の現在地が問われる一戦",
            "ドイツ、フランス、スペイン、ポルトガル\n序盤から潰し合いの山",
            "準決勝、3位決定戦、そして決勝へ\nここから一発勝負の本番",
        ],
        "tts_segments": [
            "ついに決勝トーナメントの組み合わせが決まりました！ ここからは一試合で世界が変わる、完全なる一発勝負です。",
            "日本の初戦は、六月三十日、火曜日の午前二時。相手はブラジル。いきなり大会最大級の壁が立ちはだかります。",
            "左の山にはドイツ、フランス、スペイン、ポルトガル。右の山にはアルゼンチン、イングランド、ベルギー、そして日本。どこを見ても激戦です。",
            "決勝は七月二十日、月曜日の朝四時。日本がこの山を駆け上がるのか、世界王者はどこになるのか。ここからが本当のワールドカップです。",
        ],
        "upload_text": (
            "決勝トーナメントの組み合わせが決定。\n"
            "日本は6/30(火)2:00、初戦でブラジルと激突します。\n"
            "ここからは一発勝負。世界王者までの道をトーナメント表で整理しました。\n\n"
            "#日本代表 #ブラジル代表 #決勝トーナメント #ワールドカップ #サッカー解説" + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "font_lang": "zh",
        "bracket": EN_BRACKET,
        "hook": "淘汰赛对阵正式出炉！",
        "cover": "日本首战巴西\n冠军之路全面开启",
        "titles": ["日本对巴西，首轮焦点战", "左半区强队密集", "决赛将在7月20日打响"],
        "bodies": [
            "第一轮就是巨大考验\n日本将直接面对巴西",
            "德国、法国、西班牙、葡萄牙同在左半区\n每一轮都可能是决赛级别",
            "半决赛、三四名决赛、最终决赛\n世界杯真正的高压时刻开始",
        ],
        "tts_segments": [
            "世界杯淘汰赛对阵正式出炉！从这一刻开始，每一场都是不能重来的生死战。",
            "日本队第一轮就要面对巴西。比赛时间是日本时间六月三十日凌晨二点，这绝对是最有话题性的对决之一。",
            "左半区有德国、法国、西班牙、葡萄牙。右半区有阿根廷、英格兰、比利时，还有日本。强队密度非常高。",
            "决赛将在日本时间七月二十日凌晨四点打响。日本能不能跨过巴西，冠军会从哪条路线诞生，淘汰赛正式开始。",
        ],
        "upload_text": (
            "世界杯淘汰赛对阵正式出炉。\n"
            "日本首轮对阵巴西，比赛时间为日本时间6/30 2:00。\n"
            "一场定生死，冠军之路正式开始。\n\n"
            "#日本队 #巴西队 #世界杯 #淘汰赛 #足球解说" + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "font_lang": "en",
        "bracket": EN_BRACKET,
        "hook": "The knockout bracket is set!",
        "cover": "Japan face Brazil\nThe road to the final begins",
        "titles": ["Japan vs Brazil headlines Round 32", "The left side is loaded", "The final is July 20, 4:00 JST"],
        "bodies": [
            "Japan get a massive opening test\nBrazil arrive in the first knockout round",
            "Germany, France, Spain and Portugal\nOne side of the bracket is brutal",
            "Semifinals, third place, then the final\nThe World Cup becomes unforgiving now",
        ],
        "tts_segments": [
            "The World Cup knockout bracket is set! From here, every match is a one-game season.",
            "Japan open against Brazil on June thirtieth at two A M Japan time. That is one of the biggest Round of thirty two matchups on the board.",
            "The left side is stacked with Germany, France, Spain and Portugal. The right side has Argentina, England, Belgium, and Japan chasing a historic run.",
            "The final is scheduled for July twentieth at four A M Japan time. Can Japan climb this route, and who survives the road to the trophy? The real World Cup starts now.",
        ],
        "upload_text": (
            "The World Cup knockout bracket is set.\n"
            "Japan face Brazil in the Round of 32 on June 30 at 2:00 JST.\n"
            "One-game knockouts start now. Here is the road to the final.\n\n"
            "#Japan #Brazil #WorldCup #KnockoutStage #SoccerAnalysis" + REQUIRED_HASHTAGS
        ),
    },
}


def font_for(lang, size, bold=True):
    if lang == "ja":
        candidates = [r"C:\Windows\Fonts\YuGothB.ttc", r"C:\Windows\Fonts\meiryob.ttc"]
    elif lang == "zh":
        candidates = [r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\simhei.ttf"]
    else:
        candidates = [r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"]
    candidates += [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\YuGothB.ttc"]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except Exception:
            pass
    return ImageFont.load_default()


def fitted_font(draw, text, lang, width, size, minimum=12, stroke=2):
    current = size
    while current >= minimum:
        font = font_for(lang, current)
        max_width = 0
        for line in str(text).split("\n"):
            box = draw.textbbox((0, 0), line, font=font, stroke_width=stroke)
            max_width = max(max_width, box[2] - box[0])
        if max_width <= width:
            return font
        current -= 2
    return font_for(lang, minimum)


def draw_center(draw, text, y, lang, width, size, fill="white", stroke=3, spacing=8):
    font = fitted_font(draw, text, lang, width, size, stroke=stroke)
    lines = str(text).split("\n")
    heights, widths = [], []
    for line in lines:
        box = draw.textbbox((0, 0), line, font=font, stroke_width=stroke)
        widths.append(box[2] - box[0])
        heights.append(box[3] - box[1])
    total = sum(heights) + spacing * (len(lines) - 1)
    cursor = y
    if len(lines) > 1:
        cursor = y - total / 2
    for line, tw, th in zip(lines, widths, heights):
        draw.text(((W - tw) / 2, cursor), line, font=font, fill=fill, stroke_width=stroke, stroke_fill="black")
        cursor += th + spacing


def panel(draw, box, outline=(255, 213, 65), fill=(0, 0, 0, 220), radius=18, width=4):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def cover_crop(path, size, crop_box=None):
    image = Image.open(path).convert("RGB")
    if crop_box:
        image = image.crop(crop_box)
    iw, ih = image.size
    tw, th = size
    scale = min(tw / iw, th / ih)
    resized = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", size, (5, 12, 28))
    canvas.paste(resized, ((tw - resized.width) // 2, (th - resized.height) // 2))
    return canvas


def dark_overlay(image, top=150, bottom=200):
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = image.size
    for y in range(h):
        a = 0
        if y < 260:
            a = int(top * (1 - y / 260))
        if y > h - 330:
            a = max(a, int(bottom * ((y - (h - 330)) / 330)))
        if a:
            draw.line((0, y, w, y), fill=(0, 0, 0, min(230, a)))
    return Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")


def make_english_bracket():
    image = Image.new("RGB", (W, H), (4, 18, 48))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 8 * t), int(18 + 22 * t), int(48 + 38 * t)))
    draw.polygon([(0, 0), (260, 0), (0, 250)], fill=(0, 88, 50))
    draw.polygon([(720, 0), (500, 0), (720, 220)], fill=(210, 25, 45))
    draw.polygon([(0, 1280), (220, 1280), (0, 1080)], fill=(210, 25, 45))
    draw.polygon([(720, 1280), (470, 1280), (720, 1020)], fill=(0, 88, 50))
    draw_center(draw, "FIFA WORLD CUP 2026", 28, "en", 650, 35, fill="white", stroke=3)
    draw_center(draw, "KNOCKOUT BRACKET  |  ALL TIMES JST", 78, "en", 640, 19, fill=(255, 213, 65), stroke=2)
    draw_center(draw, "FINAL: JUL 20 4:00  |  THIRD PLACE: JUL 19 6:00", 112, "en", 660, 17, fill="white", stroke=2)

    def draw_side(matches, side):
        x = 16 if side == "left" else 404
        text_x = x + 12
        w = 300
        line_x = 352 if side == "left" else 368
        y0 = 148
        gap = 128
        for idx, (team_a, team_b, date) in enumerate(matches):
            y = y0 + idx * gap
            panel(draw, (x, y, x + w, y + 88), outline=(255, 255, 255), fill=(0, 0, 0), radius=8, width=2)
            draw.text((text_x, y + 10), team_a, font=fitted_font(draw, team_a, "en", 198, 19), fill="white")
            draw.text((text_x, y + 46), team_b, font=fitted_font(draw, team_b, "en", 198, 19), fill="white")
            date_font = fitted_font(draw, date, "en", 82, 12, minimum=9, stroke=0)
            draw.text((x + 212, y + 34), date, font=date_font, fill=(255, 213, 65))
            mid = y + 44
            if side == "left":
                draw.line((x + w, mid, line_x, mid), fill="white", width=2)
                if idx % 2 == 0:
                    draw.line((line_x, mid, line_x, mid + gap), fill="white", width=2)
            else:
                draw.line((x, mid, line_x, mid), fill="white", width=2)
                if idx % 2 == 0:
                    draw.line((line_x, mid, line_x, mid + gap), fill="white", width=2)

    draw_side(R32_LEFT, "left")
    draw_side(R32_RIGHT, "right")
    draw.line((360, 250, 360, 1060), fill=(255, 213, 65), width=3)
    draw_center(draw, "ROAD\nTO\nTHE\nTROPHY", 570, "en", 70, 22, fill=(255, 213, 65), stroke=2, spacing=7)
    image.save(EN_BRACKET, quality=94)
    return EN_BRACKET


def frame_for(lang, scene_idx, spec):
    bracket = Path(spec["bracket"])
    if lang in ("en", "zh"):
        bracket = make_english_bracket()
    if scene_idx == 0:
        img = cover_crop(bracket, (W, H))
    elif scene_idx == 1:
        if lang == "ja":
            img = cover_crop(bracket, (W, H), crop_box=(560, 70, 1024, 710))
        else:
            img = cover_crop(bracket, (W, H), crop_box=(400, 120, 708, 530))
    elif scene_idx == 2:
        if lang == "ja":
            img = cover_crop(bracket, (W, H), crop_box=(0, 90, 520, 1030))
        else:
            img = cover_crop(bracket, (W, H), crop_box=(0, 120, 328, 1180))
    else:
        if lang == "ja":
            img = cover_crop(bracket, (W, H), crop_box=(300, 220, 724, 1188))
        else:
            img = cover_crop(bracket, (W, H), crop_box=(235, 420, 485, 980))
    img = ImageEnhance.Contrast(img).enhance(1.06)
    img = dark_overlay(img)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle((0, 0, W, 72), fill=(0, 0, 0, 230))
    draw.text((22, 20), "World Cup IQ Lab" if lang == "en" else ("世界杯足球IQ实验室" if lang == "zh" else "W杯サッカーIQラボ"), font=font_for(spec["font_lang"], 22), fill="white")
    day_font = font_for("en", 22)
    draw.text((W - 132, 20), DAY, font=day_font, fill=(255, 213, 65), stroke_width=1, stroke_fill="black")
    draw_center(draw, spec["hook"] if scene_idx == 0 else spec["titles"][scene_idx - 1], 96, spec["font_lang"], W - 34, 41, fill=(255, 213, 65), stroke=4)
    panel(draw, (40, 860, W - 40, 1058), outline=(255, 213, 65), fill=(0, 0, 0, 225), radius=18, width=4)
    draw_center(draw, spec["cover"] if scene_idx == 0 else spec["bodies"][scene_idx - 1], 910, spec["font_lang"], W - 100, 36, fill="white", stroke=3, spacing=12)
    panel(draw, (74, 1088, W - 74, 1158), outline=(255, 213, 65), fill=(0, 0, 0, 230), radius=14, width=3)
    draw_center(draw, "ROAD TO THE FINAL", 1106, "en", W - 160, 26, fill=(255, 213, 65), stroke=2)
    return img


def make_video(lang, spec, durations):
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    frames = [frame_for(lang, min(idx, 3), spec) for idx in range(len(durations))]
    writer = imageio.get_writer(
        temp,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    try:
        for idx, duration in enumerate(durations):
            source = frames[idx]
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                zoom = 1.0 + 0.006 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = source.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(frame.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    frame_for(lang, 0, spec).save(OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(lang, spec, video, audio):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    output = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_openai_tts_synced.mp4"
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


def write_outputs(timing):
    for lang, spec in SPECS.items():
        path = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_upload_text.txt"
        rule_lang = "chinese" if lang == "zh" else None
        validate_text_integrity(spec["upload_text"], label=path.name, language=rule_lang)
        validate_required_upload_hashtags(spec["upload_text"], label=path.name)
        path.write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sources = [
        "Japanese bracket image: C:/Users/Kentaro Kato/Downloads/HL34a4Da4AAt9bs.jpg",
        "English source bracket image: C:/Users/Kentaro Kato/Downloads/HL32iaYXEAA9nPS.jpg",
        "English/Chinese bracket rebuilt from the provided tournament image.",
    ]
    (OUT_DIR / "sources.md").write_text("\n".join(f"- {source}" for source in sources) + "\n", encoding="utf-8")
    write_upload_workflow_files(OUT_DIR, timing=timing, default_schedule_time="19:30")


def render():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    make_english_bracket()
    api_key = gen.base.api_key()
    gen.base.OUT_DIR = OUT_DIR
    timing = {}
    for lang, spec in SPECS.items():
        spec = dict(spec)
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, audio_durations = gen.base.create_tts_segments(api_key, lang, spec)
        durations = [duration + (0.18 if idx < len(audio_durations) - 1 else 0.0) for idx, duration in enumerate(audio_durations)]
        validate_video_duration(sum(durations), f"knockout bracket {lang} narration")
        video = make_video(lang, spec, durations)
        audio = gen.base.concatenate_tts(lang, audio_paths)
        output = mux(lang, spec, video, audio)
        duration = gen.base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
        validate_video_duration(duration, output.name)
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
    write_outputs(timing)


if __name__ == "__main__":
    render()
