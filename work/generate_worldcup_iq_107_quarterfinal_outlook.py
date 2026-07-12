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

import generate_worldcup_iq_fifth_videos as base
from language_fonts import resolve_font_path
from upload_workflow import write_upload_workflow_files
from video_rules import (
    validate_required_upload_hashtags,
    validate_text_integrity,
    validate_video_duration,
)


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_onehundredseventh_post_quarterfinal_outlook"
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_107_quarterfinal_outlook"
SOURCE_BRACKET = ASSET_DIR / "quarterfinal_source.png"
W, H, FPS = 720, 1280, 30
NUMBER = "107"
DAY = "QUARTER-FINALS"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
    ),
    "zh": "请用明亮，有热度，清晰的中文体育主持人口吻解说。节奏紧凑但不要过快，开场第一句要特别有冲击力。",
    "en": "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. Make the opening sentence especially strong.",
}

QF = [
    ("FRANCE", "MOROCCO"),
    ("SPAIN", "BELGIUM"),
    ("NORWAY", "ENGLAND"),
    ("ARGENTINA", "SWITZERLAND"),
]

QF_JA = [
    ("フランス", "モロッコ"),
    ("スペイン", "ベルギー"),
    ("ノルウェー", "イングランド"),
    ("アルゼンチン", "スイス"),
]

SPECS = {
    "ja": {
        "suffix": "japanese",
        "font_lang": "ja",
        "footer": "W杯サッカーIQラボ",
        "hook": "ベスト8、ついに出そろう！",
        "cover": "優勝まであと3勝\nここから全試合が決勝級",
        "titles": ["左山は欧州とアフリカの激突", "右山は怪物と王者が待つ", "準々決勝の主役は誰だ"],
        "bodies": [
            "フランス対モロッコ\nスペイン対ベルギー",
            "ノルウェー対イングランド\nアルゼンチン対スイス",
            "エムバペ、ハーランド、メッシ\n優勝候補の真価が問われる",
        ],
        "tts_segments": [
            "ベストエイト、ついに出そろいました！ワールドカップ二〇二六、優勝まであと三勝。ここからは一試合ごとに歴史が動きます。",
            "まず左山は、フランス対モロッコ、そしてスペイン対ベルギー。堅さ、速さ、個の力、どのチームも準決勝にふさわしい強度です。",
            "右山は、ノルウェー対イングランド、そしてアルゼンチン対スイス。ハーランドとケイン、メッシとコベル。物語の熱量がすごいです。",
            "開催国は姿を消し、残ったのは本物の勝負師たち。あなたの優勝予想はどこですか。準々決勝、ここからさらに熱くなります。",
        ],
        "upload_text": (
            "ワールドカップ2026、ベスト8が出そろいました。\n\n"
            "フランス対モロッコ、スペイン対ベルギー、ノルウェー対イングランド、アルゼンチン対スイス。\n"
            "優勝まであと3勝。ここからは全試合が決勝級です。\n\n"
            "#ワールドカップ #ベスト8 #準々決勝 #サッカー解説 #優勝予想"
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "font_lang": "zh",
        "footer": "世界杯足球IQ实验室",
        "hook": "世界杯八强全部出炉！",
        "cover": "距离冠军只差三场胜利\n每一场都是决赛级别",
        "titles": ["左半区强强对话", "右半区故事拉满", "谁会成为四强主角"],
        "bodies": [
            "FRANCE vs MOROCCO\nSPAIN vs BELGIUM",
            "NORWAY vs ENGLAND\nARGENTINA vs SWITZERLAND",
            "姆巴佩，哈兰德，梅西\n冠军候选迎来真正考验",
        ],
        "tts_segments": [
            "世界杯八强全部出炉！距离冠军只差三场胜利，从现在开始，每一场比赛都像决赛一样残酷。",
            "左半区是法国对摩洛哥，西班牙对比利时。速度，控制，防守，个人能力，四支球队都有进入四强的理由。",
            "右半区是挪威对英格兰，阿根廷对瑞士。哈兰德对英格兰，梅西面对瑞士防线，每一组都充满故事。",
            "东道主已经全部出局，留下来的都是真正的争冠球队。你认为谁能成为世界冠军？八强战马上开火。",
        ],
        "upload_text": (
            "2026世界杯八强全部出炉。\n\n"
            "FRANCE vs MOROCCO, SPAIN vs BELGIUM, NORWAY vs ENGLAND, ARGENTINA vs SWITZERLAND.\n"
            "距离冠军只差三场胜利，真正的淘汰赛强度来了。\n\n"
            "#世界杯 #八强 #四分之一决赛 #足球解说 #冠军预测"
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "font_lang": "en",
        "footer": "World Cup IQ Lab",
        "hook": "THE QUARTER-FINALS ARE SET!",
        "cover": "THREE WINS FROM GLORY\nEVERY MATCH FEELS LIKE A FINAL",
        "titles": ["The left side is brutal", "The right side is box-office", "Who becomes the headline?"],
        "bodies": [
            "FRANCE vs MOROCCO\nSPAIN vs BELGIUM",
            "NORWAY vs ENGLAND\nARGENTINA vs SWITZERLAND",
            "Mbappe, Haaland, Messi\nThe contenders face the real test",
        ],
        "tts_segments": [
            "The World Cup quarter-finals are set! Eight teams remain, three wins from glory, and every match now feels like a final.",
            "On one side, France face Morocco, and Spain meet Belgium. Control, speed, defensive strength, individual quality, this side is loaded.",
            "On the other side, Norway face England, and Argentina meet Switzerland. Haaland, Kane, Messi, Kobel, the storylines are massive.",
            "All three host nations are out. What remains is pure knockout football. Who is your champion? The quarter-finals are ready to explode.",
        ],
        "upload_text": (
            "The 2026 World Cup quarter-finals are set.\n\n"
            "France vs Morocco, Spain vs Belgium, Norway vs England, and Argentina vs Switzerland.\n"
            "Eight teams remain. Three wins from the trophy. Every match now feels like a final.\n\n"
            "#WorldCup #QuarterFinals #KnockoutStage #SoccerAnalysis #ChampionPrediction"
            + REQUIRED_HASHTAGS
        ),
    },
}


def font(lang, size, bold=True):
    path = resolve_font_path(lang)
    if lang == "en" and not bold:
        path = Path(r"C:\Windows\Fonts\arial.ttf")
    return ImageFont.truetype(str(path), size)


def text_size(draw, text, fnt, stroke=0):
    box = draw.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def fitted_font(draw, text, lang, width, size, minimum=14, stroke=2):
    lines = str(text).split("\n")
    while size >= minimum:
        fnt = font(lang, size)
        if all(text_size(draw, line, fnt, stroke=stroke)[0] <= width for line in lines):
            return fnt
        size -= 2
    return font(lang, minimum)


def center_text(draw, text, y, lang, width, size, fill="white", stroke=3, spacing=8, minimum=16):
    fnt = fitted_font(draw, text, lang, width, size, minimum=minimum, stroke=stroke)
    lines = str(text).split("\n")
    heights = [text_size(draw, line, fnt, stroke=stroke)[1] for line in lines]
    cursor = y - (sum(heights) + spacing * (len(lines) - 1)) / 2
    for line, height in zip(lines, heights):
        tw, _ = text_size(draw, line, fnt, stroke=stroke)
        draw.text(((W - tw) / 2, cursor), line, font=fnt, fill=fill, stroke_width=stroke, stroke_fill="black")
        cursor += height + spacing


def panel(draw, box, outline=(255, 211, 61), fill=(0, 0, 0, 228), radius=16, width=4):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def background():
    image = Image.new("RGB", (W, H), (4, 17, 26))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 14 * t), int(18 + 34 * t), int(28 + 22 * t)))
    draw.rectangle((0, 780, W, H), fill=(6, 68, 45))
    for x in range(-160, W + 160, 88):
        draw.line((x, H, x + 230, 780), fill=(63, 132, 87), width=2)
    return image


def header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((22, 20), spec["footer"], font=font(spec["font_lang"], 23), fill="white")
    day_font = fitted_font(draw, DAY, "en", 180, 21, minimum=16, stroke=1)
    tw, _ = text_size(draw, DAY, day_font, stroke=1)
    draw.text((W - tw - 20, 22), DAY, font=day_font, fill=(255, 211, 61), stroke_width=1, stroke_fill="black")


def fit_bracket(max_w, max_h):
    source = Image.open(SOURCE_BRACKET).convert("RGB")
    source = ImageEnhance.Contrast(source).enhance(1.08)
    scale = min(max_w / source.width, max_h / source.height)
    return source.resize((int(source.width * scale), int(source.height * scale)), Image.Resampling.LANCZOS)


def team_names(lang, idx):
    if lang == "ja":
        return QF_JA[idx]
    return QF[idx]


def draw_match_card(draw, lang, idx, box, label):
    x1, y1, x2, y2 = box
    panel(draw, box, outline=(255, 211, 61), fill=(0, 0, 0, 236), radius=15, width=4)
    a, b = team_names(lang, idx)
    lang_font = "ja" if lang == "ja" else "en"
    center_text(draw, label, y1 + 28, "en", x2 - x1 - 50, 20, fill=(255, 211, 61), stroke=2, minimum=14)
    center_text(draw, f"{a}  vs  {b}", y1 + 84, lang_font, x2 - x1 - 44, 30, fill="white", stroke=2, minimum=18)


def draw_qf_cards(draw, lang, start):
    draw_match_card(draw, lang, start, (48, 278, W - 48, 420), "QUARTER-FINAL 1" if start == 0 else "QUARTER-FINAL 3")
    draw_match_card(draw, lang, start + 1, (48, 464, W - 48, 606), "QUARTER-FINAL 2" if start == 0 else "QUARTER-FINAL 4")


def frame_for(lang, spec, scene_idx):
    image = background()
    draw = ImageDraw.Draw(image, "RGBA")
    header(draw, spec)
    title = spec["hook"] if scene_idx == 0 else spec["titles"][scene_idx - 1]
    center_text(draw, title, 132, spec["font_lang"], W - 42, 46, fill=(255, 211, 61), stroke=4, minimum=24)

    if scene_idx == 0:
        bracket = fit_bracket(W - 46, 720)
        x, y = (W - bracket.width) // 2, 210
        image.paste(bracket, (x, y))
        draw.rectangle((x, y, x + bracket.width, y + bracket.height), outline=(255, 211, 61), width=4)
    elif scene_idx == 1:
        draw_qf_cards(draw, lang, 0)
        bracket = fit_bracket(W - 180, 320)
        image.paste(bracket, ((W - bracket.width) // 2, 642))
    elif scene_idx == 2:
        draw_qf_cards(draw, lang, 2)
        bracket = fit_bracket(W - 180, 320)
        image.paste(bracket, ((W - bracket.width) // 2, 642))
    else:
        bracket = fit_bracket(520, 520)
        image.paste(bracket, ((W - bracket.width) // 2, 220))
        panel(draw, (58, 760, W - 58, 940), outline=(255, 211, 61), fill=(0, 0, 0, 236), radius=18, width=4)
        stars = "MBAPPE  HAALAND  MESSI" if lang != "zh" else "姆巴佩  哈兰德  梅西"
        if lang == "ja":
            stars = "エムバペ  ハーランド  メッシ"
        center_text(draw, stars, 828, spec["font_lang"] if lang != "en" else "en", W - 150, 32, fill="white", stroke=2, minimum=19)
        center_text(draw, "3 WINS TO GLORY", 898, "en", W - 150, 30, fill=(255, 211, 61), stroke=2, minimum=18)

    body = spec["cover"] if scene_idx == 0 else spec["bodies"][scene_idx - 1]
    panel(draw, (48, 1000, W - 48, 1198), outline=(255, 211, 61), fill=(0, 0, 0, 235), radius=18, width=4)
    center_text(draw, body, 1098, spec["font_lang"], W - 120, 34, fill="white", stroke=3, spacing=12, minimum=21)
    return image


def make_video(lang, spec, durations):
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    frames = [frame_for(lang, spec, idx) for idx in range(len(durations))]
    frames[0].save(OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_thumbnail.jpg", quality=95)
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
                enlarged = source.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(enlarged.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    return temp


def mux(video, audio, output):
    subprocess.run(
        [
            imageio_ffmpeg.get_ffmpeg_exe(),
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
            "aac",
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


def render():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if not SOURCE_BRACKET.exists():
        raise FileNotFoundError(SOURCE_BRACKET)
    base.OUT_DIR = OUT_DIR
    api_key = base.api_key()
    timing = {}
    for lang, original in SPECS.items():
        spec = dict(original)
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        for text in [spec["upload_text"], *spec["tts_segments"], *spec["titles"], *spec["bodies"]]:
            validate_text_integrity(text, label=f"{NUMBER} {lang}", language="chinese" if lang == "zh" else None)
        audio_paths, audio_durations = base.create_tts_segments(api_key, lang, spec)
        if set(spec.get("_tts_providers", [])) != {"openai"}:
            raise RuntimeError(f"OpenAI API TTS was required, but providers were: {spec.get('_tts_providers')}")
        durations = [duration + (0.18 if idx < len(audio_durations) - 1 else 0.0) for idx, duration in enumerate(audio_durations)]
        validate_video_duration(sum(durations), f"quarterfinal outlook {lang}")
        video = make_video(lang, spec, durations)
        audio = base.concatenate_tts(lang, audio_paths)
        output = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_openai_tts_synced.mp4"
        mux(video, audio, output)
        final_duration = base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
        validate_video_duration(final_duration, output.name)
        print(f"OPENAI_API_TTS_OK {lang} -> {output.name} ({final_duration:.2f}s)")
        cursor = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append(
                {
                    "scene": idx + 1,
                    "start_seconds": round(cursor, 2),
                    "end_seconds": round(cursor + duration, 2),
                    "duration_seconds": round(duration, 2),
                    "narration": spec["tts_segments"][idx],
                }
            )
            cursor += duration

    for lang, spec in SPECS.items():
        upload = OUT_DIR / f"worldcup_iq_{NUMBER}_{spec['suffix']}_upload_text.txt"
        validate_text_integrity(spec["upload_text"], label=upload.name, language="chinese" if lang == "zh" else None)
        validate_required_upload_hashtags(spec["upload_text"], label=upload.name)
        upload.write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "tts_provider.json").write_text(
        json.dumps({"provider": "openai", "model": base.MODEL, "languages": ["ja", "zh", "en"]}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (OUT_DIR / "sources.md").write_text(
        "- FIFA official schedule: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/match-schedule-fixtures-results-teams-stadiums\n"
        "- User-provided quarter-final bracket image: work/match_assets/worldcup_iq_107_quarterfinal_outlook/quarterfinal_source.png\n",
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing, default_schedule_time="19:30")


if __name__ == "__main__":
    render()
