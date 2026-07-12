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
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

import generate_worldcup_iq_day15_other_matches as gen
from language_fonts import resolve_font_path
from upload_workflow import write_upload_workflow_files
from video_rules import validate_required_upload_hashtags, validate_text_integrity, validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_ninetyeighth_post_round16_outlook"
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_98_round16_outlook"
SOURCE_BRACKET = ASSET_DIR / "round16_source.png"
W, H, FPS = 720, 1280, 30
NUMBER = "98"
DAY = "ROUND OF 16"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

PAIRINGS = [
    ("パラグアイ", "フランス", "PARAGUAY", "FRANCE"),
    ("カナダ", "モロッコ", "CANADA", "MOROCCO"),
    ("ブラジル", "ノルウェー", "BRAZIL", "NORWAY"),
    ("メキシコ", "イングランド", "MEXICO", "ENGLAND"),
    ("ポルトガル", "スペイン", "PORTUGAL", "SPAIN"),
    ("アメリカ", "ベルギー", "USA", "BELGIUM"),
    ("アルゼンチン", "エジプト", "ARGENTINA", "EGYPT"),
    ("スイス", "コロンビア", "SWITZERLAND", "COLOMBIA"),
]

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。ただし叫びすぎず、早口になりすぎないでください。"
        "特定の人物の声まねはせず、冒頭の一文を特に強く読んでください。"
    ),
    "zh": "请用明亮、有激情、清晰的中文男性体育主持人口吻解说。开场有冲击力，但不要喊叫或说得太快。",
    "en": "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. Make the opening sentence especially strong.",
}

SPECS = {
    "ja": {
        "suffix": "japanese", "font_lang": "ja", "footer": "W杯サッカーIQラボ",
        "hook": "ベスト16、ついに出そろった！",
        "cover": "明日から8つの生存競争\n優勝まで、あと4勝",
        "titles": ["序盤から波乱の予感", "豪華カードが連続する", "開催国3チームも生き残った"],
        "bodies": [
            "ドイツを倒したパラグアイ\nオランダを倒したモロッコ",
            "ポルトガル対スペイン\nメッシ対サラーにも注目",
            "カナダ・メキシコ・アメリカ\n誰が準々決勝へ進むのか",
        ],
        "tts_segments": [
            "ベスト16、ついに出そろいました！ 明日からは、優勝まであと4勝。負ければ終わりの生存競争です。",
            "最初の焦点は、ドイツを倒したパラグアイ対フランス。そして開催国カナダは、オランダを破ったモロッコと激突します。波乱はまだ終わりません。",
            "ブラジル対ノルウェーは、ヴィニシウスとハーランドに注目。メキシコ対イングランド、さらにポルトガル対スペインのイベリア決戦も見逃せません。",
            "アメリカ対ベルギー、アルゼンチン対エジプトではメッシとサラー、そしてスイス対コロンビア。開催国3チームは全員生き残りました。あなたの優勝予想はどこですか！",
        ],
        "upload_text": (
            "ワールドカップ2026、ベスト16が出そろいました。\n\n"
            "パラグアイ対フランス、カナダ対モロッコ、ブラジル対ノルウェー、メキシコ対イングランド、ポルトガル対スペイン、アメリカ対ベルギー、アルゼンチン対エジプト、スイス対コロンビア。\n"
            "優勝まであと4勝。明日からの注目カードと勝ち上がりを展望します。\n\n"
            "#ワールドカップ #ベスト16 #サッカー日本代表 #決勝トーナメント #サッカー解説" + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese", "font_lang": "zh", "footer": "世界杯足球IQ实验室",
        "hook": "世界杯16强全部出炉！",
        "cover": "八场生死战即将开始\n距离冠军只差四场胜利",
        "titles": ["冷门还会继续吗？", "超级对决连续上演", "三个东道主全部晋级"],
        "bodies": [
            "PARAGUAY vs FRANCE\nCANADA vs MOROCCO",
            "PORTUGAL vs SPAIN\nARGENTINA vs EGYPT",
            "CANADA · MEXICO · USA\n谁能闯入八强？",
        ],
        "tts_segments": [
            "世界杯十六强全部出炉！从明天开始，距离冠军只剩四场胜利，每一场都是生死战。",
            "首先看巴拉圭对法国。淘汰德国的巴拉圭挑战夺冠热门。东道主加拿大则面对淘汰荷兰的摩洛哥，冷门可能继续。",
            "巴西对挪威关注维尼修斯和哈兰德。墨西哥对英格兰，以及葡萄牙对西班牙的伊比利亚大战，同样不容错过。",
            "美国对比利时，阿根廷对埃及将看到梅西与萨拉赫。最后是瑞士对哥伦比亚。三个东道主全部晋级，你看好谁夺冠？",
        ],
        "upload_text": (
            "2026世界杯16强全部出炉。\n\n"
            "PARAGUAY vs FRANCE、CANADA vs MOROCCO、BRAZIL vs NORWAY、MEXICO vs ENGLAND、PORTUGAL vs SPAIN、USA vs BELGIUM、ARGENTINA vs EGYPT、SWITZERLAND vs COLOMBIA。\n"
            "距离冠军只差四场胜利，一起展望明天开始的淘汰赛。\n\n"
            "#世界杯 #十六强 #淘汰赛 #足球解说" + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english", "font_lang": "en", "footer": "World Cup IQ Lab",
        "hook": "THE FINAL 16 ARE SET!",
        "cover": "EIGHT WIN-OR-GO-HOME TIES\nFOUR WINS FROM THE TROPHY",
        "titles": ["Can the upsets continue?", "Blockbuster ties everywhere", "All three hosts are still alive"],
        "bodies": [
            "PARAGUAY vs FRANCE\nCANADA vs MOROCCO",
            "PORTUGAL vs SPAIN\nARGENTINA vs EGYPT",
            "CANADA · MEXICO · USA\nWho reaches the quarterfinals?",
        ],
        "tts_segments": [
            "The World Cup final 16 are set! Starting tomorrow, every team is only four wins from the trophy, and every match is win or go home.",
            "First, Paraguay face France after stunning Germany. Hosts Canada meet Morocco, who eliminated the Netherlands. The upsets may not be over.",
            "Brazil against Norway puts Vinicius and Haaland in the spotlight. Mexico face England, while Portugal and Spain collide in a huge Iberian derby.",
            "The U S A face Belgium, Argentina meet Egypt in a Messi versus Salah headline, and Switzerland play Colombia. All three hosts are alive. Who is your champion?",
        ],
        "upload_text": (
            "The 2026 World Cup final 16 are set.\n\n"
            "Paraguay vs France, Canada vs Morocco, Brazil vs Norway, Mexico vs England, Portugal vs Spain, USA vs Belgium, Argentina vs Egypt, and Switzerland vs Colombia.\n"
            "Four wins remain on the road to the trophy. Here is our Round of 16 outlook.\n\n"
            "#WorldCup #RoundOf16 #KnockoutStage #SoccerAnalysis" + REQUIRED_HASHTAGS
        ),
    },
}


def font(lang, size, bold=True):
    path = resolve_font_path(lang)
    if lang == "en" and not bold:
        path = Path(r"C:\Windows\Fonts\arial.ttf")
    return ImageFont.truetype(str(path), size)


def fitted_font(draw, text, lang, width, size, minimum=14, stroke=2):
    while size >= minimum:
        f = font(lang, size)
        if max(draw.textbbox((0, 0), line, font=f, stroke_width=stroke)[2] for line in str(text).split("\n")) <= width:
            return f
        size -= 2
    return font(lang, minimum)


def center_text(draw, text, y, lang, width, size, fill="white", stroke=3, spacing=8):
    f = fitted_font(draw, text, lang, width, size, stroke=stroke)
    lines = str(text).split("\n")
    metrics = [draw.textbbox((0, 0), line, font=f, stroke_width=stroke) for line in lines]
    heights = [box[3] - box[1] for box in metrics]
    cursor = y - (sum(heights) + spacing * (len(lines) - 1)) / 2
    for line, box, height in zip(lines, metrics, heights):
        tw = box[2] - box[0]
        draw.text(((W - tw) / 2, cursor), line, font=f, fill=fill, stroke_width=stroke, stroke_fill="black")
        cursor += height + spacing


def panel(draw, box, outline=(255, 211, 61), fill=(0, 0, 0, 225), radius=16, width=4):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def background():
    image = Image.new("RGB", (W, H), (4, 18, 31))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(4, int(18 + 24 * t), int(31 + 22 * t)))
    for x in range(-200, W + 200, 90):
        draw.line((x, H, x + 370, 370), fill=(28, 82, 62), width=2)
    return image


def fit_source():
    source = Image.open(SOURCE_BRACKET).convert("RGB")
    source = ImageEnhance.Contrast(source).enhance(1.05)
    target_w = W - 44
    target_h = 720
    scale = min(target_w / source.width, target_h / source.height)
    return source.resize((int(source.width * scale), int(source.height * scale)), Image.Resampling.LANCZOS)


def pairing_names(lang, item):
    if lang == "ja":
        return item[0], item[1]
    return item[2], item[3]


def draw_pairing_board(image, lang, start, end):
    draw = ImageDraw.Draw(image, "RGBA")
    lang_font = "en" if lang in ("en", "zh") else "ja"
    subset = PAIRINGS[start:end]
    y = 252
    for idx, item in enumerate(subset):
        a, b = pairing_names(lang, item)
        panel(draw, (42, y, W - 42, y + 154), outline=(255, 211, 61), fill=(0, 0, 0, 232), radius=14, width=3)
        f = fitted_font(draw, f"{a}  vs  {b}", lang_font, W - 120, 35, minimum=23, stroke=2)
        box = draw.textbbox((0, 0), f"{a}  vs  {b}", font=f, stroke_width=2)
        draw.text(((W - (box[2] - box[0])) / 2, y + 28), f"{a}  vs  {b}", font=f, fill="white", stroke_width=2, stroke_fill="black")
        qf = f"QF PATH {start + idx + 1}" if lang != "ja" else f"準々決勝ルート {start + idx + 1}"
        qf_font = fitted_font(draw, qf, lang_font, W - 150, 20, minimum=15, stroke=1)
        qbox = draw.textbbox((0, 0), qf, font=qf_font, stroke_width=1)
        draw.text(((W - (qbox[2] - qbox[0])) / 2, y + 94), qf, font=qf_font, fill=(255, 211, 61), stroke_width=1, stroke_fill="black")
        y += 176


def frame_for(lang, spec, scene_idx):
    image = background()
    draw = ImageDraw.Draw(image, "RGBA")
    draw.rectangle((0, 0, W, 76), fill=(0, 0, 0, 235))
    draw.text((20, 20), spec["footer"], font=font(spec["font_lang"], 22), fill="white")
    day_font = font("en", 20)
    day_box = draw.textbbox((0, 0), DAY, font=day_font)
    draw.text((W - day_box[2] - 20, 22), DAY, font=day_font, fill=(255, 211, 61))
    title = spec["hook"] if scene_idx == 0 else spec["titles"][scene_idx - 1]
    center_text(draw, title, 132, spec["font_lang"], W - 38, 46, fill=(255, 211, 61), stroke=4)

    if scene_idx == 0:
        source = fit_source()
        x, y = (W - source.width) // 2, 205
        image.paste(source, (x, y))
        draw.rectangle((x, y, x + source.width, y + source.height), outline=(255, 211, 61), width=4)
    elif scene_idx == 1:
        draw_pairing_board(image, lang, 0, 4)
    elif scene_idx == 2:
        draw_pairing_board(image, lang, 4, 8)
    else:
        source = fit_source().resize((470, 470), Image.Resampling.LANCZOS)
        image.paste(source, ((W - 470) // 2, 230))
        panel(draw, (65, 730, W - 65, 935), outline=(255, 211, 61), fill=(0, 0, 0, 235), radius=18, width=4)
        stars = "MBAPPE · HAALAND · MESSI · SALAH" if lang != "ja" else "エムバペ・ハーランド・メッシ・サラー"
        center_text(draw, stars, 805, spec["font_lang"] if lang == "ja" else "en", W - 160, 28, fill="white", stroke=2)
        center_text(draw, "4 WINS TO GLORY", 885, "en", W - 180, 31, fill=(255, 211, 61), stroke=2)

    body = spec["cover"] if scene_idx == 0 else spec["bodies"][scene_idx - 1]
    panel(draw, (48, 1000, W - 48, 1198), outline=(255, 211, 61), fill=(0, 0, 0, 235), radius=18, width=4)
    center_text(draw, body, 1098, spec["font_lang"], W - 120, 35, fill="white", stroke=3, spacing=12)
    return image


def make_video(lang, spec, durations):
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    thumb = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_thumbnail.jpg"
    frame_for(lang, spec, 0).save(thumb, quality=95)
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        for scene_idx, duration in enumerate(durations):
            source = frame_for(lang, spec, scene_idx)
            total = math.ceil(duration * FPS)
            for idx in range(total):
                progress = idx / max(1, total - 1)
                zoom = 1.0 + 0.007 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                enlarged = source.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(enlarged.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    return temp


def mux(video, audio, output):
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(output)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)


def render():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    gen.base.OUT_DIR = OUT_DIR
    api_key = gen.base.api_key()
    timing = {}
    for lang, original in SPECS.items():
        spec = dict(original)
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, audio_durations = gen.base.create_tts_segments(api_key, lang, spec)
        if set(spec.get("_tts_providers", [])) != {"openai"}:
            raise RuntimeError(f"OpenAI API TTS was required, but providers were: {spec.get('_tts_providers')}")
        durations = [value + (0.18 if idx < len(audio_durations) - 1 else 0) for idx, value in enumerate(audio_durations)]
        validate_video_duration(sum(durations), f"round16 outlook {lang}")
        video = make_video(lang, spec, durations)
        audio = gen.base.concatenate_tts(lang, audio_paths)
        output = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_openai_tts_synced.mp4"
        mux(video, audio, output)
        final_duration = gen.base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
        validate_video_duration(final_duration, output.name)
        print(f"OPENAI_API_TTS_OK {lang} -> {output.name} ({final_duration:.2f}s)")
        cursor = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append({"scene": idx + 1, "start_seconds": round(cursor, 2), "end_seconds": round(cursor + duration, 2), "duration_seconds": round(duration, 2), "narration": spec["tts_segments"][idx]})
            cursor += duration

    for lang, spec in SPECS.items():
        upload = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_upload_text.txt"
        validate_text_integrity(spec["upload_text"], label=upload.name, language="chinese" if lang == "zh" else None)
        validate_required_upload_hashtags(spec["upload_text"], label=upload.name)
        upload.write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "tts_provider.json").write_text(
        json.dumps({"provider": "openai", "model": gen.base.MODEL, "languages": ["ja", "zh", "en"]}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (OUT_DIR / "sources.md").write_text(
        "- FIFA official schedule: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/match-schedule-fixtures-results-teams-stadiums\n"
        "- User-provided completed Round of 16 bracket image: work/match_assets/worldcup_iq_98_round16_outlook/round16_source.png\n",
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing, default_schedule_time="19:30")


if __name__ == "__main__":
    render()
