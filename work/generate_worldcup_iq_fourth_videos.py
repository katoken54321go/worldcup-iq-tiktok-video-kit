import json
import math
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from language_fonts import resolve_font_path
from upload_workflow import write_upload_workflow_files


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_fourth_post"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = Path(__file__).resolve().parent / "player_assets"
OFFICIAL_DIR = Path(__file__).resolve().parent / "official_assets"
OFFICIAL_DIR.mkdir(parents=True, exist_ok=True)
KEY_FILE = ROOT / ".openai_key"

W, H = 720, 1280
FPS = 24
MODEL = "gpt-4o-mini-tts"
VOICE = "cedar"

JFA_SAMURAI_BLUE = "https://www.jfa.jp/img/cache/69d1ad7b-e1d8-4e10-ab00-5cdcd3093d95.png"

BASE_INSTRUCTIONS = (
    "明るく熱量の高い日本人男性スポーツMC風で話してください。"
    "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
    "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
    "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
    "特定の人物の声まねや口癖の再現はしないでください。"
    "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
)


FONT_PATH = resolve_font_path("ja")


def font(size):
    return ImageFont.truetype(str(FONT_PATH), size=size)


FONT_HOOK = font(58)
FONT_TITLE = font(44)
FONT_BODY = font(33)
FONT_SMALL = font(24)
FONT_TAG = font(22)
FONT_TINY = font(18)


def set_language_fonts(lang):
    global FONT_PATH, FONT_HOOK, FONT_TITLE, FONT_BODY, FONT_SMALL, FONT_TAG, FONT_TINY
    FONT_PATH = resolve_font_path(lang)
    FONT_HOOK = font(58)
    FONT_TITLE = font(44)
    FONT_BODY = font(33)
    FONT_SMALL = font(24)
    FONT_TAG = font(22)
    FONT_TINY = font(18)


LANG = {
    "ja": {
        "base_video": "worldcup_iq_04_japanese.mp4",
        "final_video": "worldcup_iq_04_japanese_openai_tts.mp4",
        "audio": "_ja_openai_tts.mp3",
        "thumb": "worldcup_iq_04_japanese_thumbnail.jpg",
        "footer": "W杯サッカーIQラボ",
        "hook": "日本時間 6/12(金)\nワールドカップ開幕",
        "title": "世界へ届け、日本代表",
        "segments": [
            ("ここから毎日、熱く語る", "日本代表の戦いを\n3か国語で同時発信"),
            ("日本だけじゃない", "開幕戦から各国の結果を\nサッカーIQで解説"),
            ("初戦はオランダ戦", "日本の初戦は\n6/14 vs オランダ"),
            ("一緒に見よう", "世界の試合を\n日本語・英語・中国語で"),
        ],
        "tts": (
            "いよいよ、日本時間 六月十二日 金曜日、サッカーの祭典、ワールドカップが開幕します！ "
            "このアカウントでは、日本代表の活躍を世界へ届けるために、日本語、英語、中国語、三か国語で同時に動画を発信します。 "
            "もちろん日本代表だけではありません。開幕戦から、各国の試合結果、勝敗を分けたポイント、注目選手の動きまで、熱く、分かりやすく解説します。 "
            "日本の初戦は六月十四日、オランダ戦。ここから世界中のサッカーを、一緒に追いかけましょう！"
        ),
        "instructions": BASE_INSTRUCTIONS,
        "upload_text": (
            "日本時間6/12(金)、ワールドカップ開幕。\n\n"
            "このアカウントでは、日本代表の活躍を世界へ届けるために、3か国語で同時に動画配信します。\n"
            "日本語、英語、中国語で、試合の見どころ、結果、勝敗を分けたポイントを解説。\n\n"
            "日本代表だけじゃなく、各国の試合も追いかけます。\n"
            "ここから一緒に、世界のサッカーを楽しみましょう。\n\n"
            "#ワールドカップ #W杯 #サッカー日本代表 #日本代表 #SAMURAIBLUE #FIFAワールドカップ #サッカー解説 #サッカーIQ #戦術分析 #開幕戦 #TikTokサッカー #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
        ),
    },
    "en": {
        "base_video": "worldcup_iq_04_english.mp4",
        "final_video": "worldcup_iq_04_english_openai_tts.mp4",
        "audio": "_en_openai_tts.mp3",
        "thumb": "worldcup_iq_04_english_thumbnail.jpg",
        "footer": "World Cup IQ Lab",
        "hook": "World Cup kicks off\nJune 11 / June 12 JST",
        "title": "Japan's story goes global",
        "segments": [
            ("We start now", "Japan coverage in\n3 languages"),
            ("Not only Japan", "Results and tactics\nfrom every big match"),
            ("Japan opens vs Netherlands", "June 14:\nJapan's first match"),
            ("Follow the tournament", "Japanese, English\nand Chinese updates"),
        ],
        "tts": (
            "The World Cup is finally here. The tournament kicks off on June eleventh, and June twelfth in Japan time. "
            "On this account, we will bring Japan's story to the world in three languages: Japanese, English, and Chinese. "
            "But this will not be only about Japan. From the opening match, we will break down results, key moments, tactical shifts, and the players who change the game. "
            "Japan's first match is on June fourteenth against the Netherlands. Follow along, because the tournament starts now."
        ),
        "instructions": BASE_INSTRUCTIONS + "英語ナレーションとして、自然で聞き取りやすい英語発音で読んでください。",
        "upload_text": (
            "The World Cup is finally here.\n\n"
            "This account will cover Japan's journey for the world in 3 languages: Japanese, English, and Chinese.\n"
            "We will break down key moments, match results, tactics, and players to watch.\n\n"
            "Not only Japan. We will follow big matches from every country.\n"
            "Japan's first match is June 14 vs the Netherlands.\n\n"
            "#WorldCup #FIFAWorldCup #JapanFootball #SamuraiBlue #FootballTactics #SoccerTactics #FootballIQ #MatchAnalysis #OpeningMatch #TikTokFootball #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
        ),
    },
    "zh": {
        "base_video": "worldcup_iq_04_chinese.mp4",
        "final_video": "worldcup_iq_04_chinese_openai_tts.mp4",
        "audio": "_zh_openai_tts.mp3",
        "thumb": "worldcup_iq_04_chinese_thumbnail.jpg",
        "footer": "世界杯足球IQ实验室",
        "hook": "日本时间 6月12日\n世界杯开幕",
        "title": "把日本队的故事传向世界",
        "segments": [
            ("从今天开始热聊", "日本队内容\n三语同步发布"),
            ("不只看日本队", "各国赛果和关键点\n一起解析"),
            ("日本首战对荷兰", "6月14日\n日本队第一战"),
            ("一起追世界杯", "日语 英语 中文\n同步更新"),
        ],
        "tts": (
            "终于来了。日本时间六月十二日，世界杯正式开幕。 "
            "这个账号会用日语、英语、中文三种语言，把日本队的故事传向世界。 "
            "当然，我们不只看日本队。从开幕战开始，各国比赛结果、胜负关键、战术变化和关键球员，我们都会用简单清楚的方式解析。 "
            "日本队首战是六月十四日，对阵荷兰。让我们一起追完整届世界杯！"
        ),
        "instructions": BASE_INSTRUCTIONS + "中国語ナレーションとして、簡体字中国語を自然で聞き取りやすい発音で読んでください。",
        "upload_text": (
            "日本时间6月12日，世界杯开幕。\n\n"
            "这个账号会用日语、英语、中文三种语言，把日本队的故事传向世界。\n"
            "我们会解析比赛看点、赛果、胜负关键和战术变化。\n\n"
            "不只看日本队，也会追各国的重要比赛。\n"
            "日本队首战是6月14日，对阵荷兰。\n\n"
            "#世界杯 #FIFA世界杯 #日本队 #日本足球 #足球战术 #足球分析 #足球IQ #赛果解析 #开幕战 #TikTok足球 #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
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


def ensure_official_assets():
    crest = OFFICIAL_DIR / "jfa_samurai_blue.png"
    if not crest.exists() or crest.stat().st_size < 1000:
        req = urllib.request.Request(JFA_SAMURAI_BLUE, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            crest.write_bytes(resp.read())
    return crest


def text_size(draw, text, fnt, stroke=0, spacing=8):
    box = draw.multiline_textbbox((0, 0), text, font=fnt, spacing=spacing, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def draw_center(draw, text, y, fnt, fill=(255, 255, 255), stroke=4, spacing=8):
    tw, _ = text_size(draw, text, fnt, stroke=stroke, spacing=spacing)
    draw.multiline_text(((W - tw) / 2, y), text, font=fnt, fill=fill, spacing=spacing, align="center", stroke_width=stroke, stroke_fill=(0, 0, 0))


def draw_box(draw, xy, fill, outline=None, width=4, radius=22):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def cover_image(path, size):
    img = Image.open(path).convert("RGB")
    iw, ih = img.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    img = img.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = (img.width - tw) // 2
    top = (img.height - th) // 2
    return img.crop((left, top, left + tw, top + th))


def draw_player_card(draw, base, key, xy, size, label, highlight=False):
    x, y = xy
    w, h = size
    card = Image.new("RGB", (w, h), (10, 16, 22))
    path = ASSET_DIR / f"{key}.jpg"
    if path.exists():
        card.paste(cover_image(path, (w, h)), (0, 0))
    shade = Image.new("RGBA", (w, h), (0, 0, 0, 45))
    card = Image.alpha_composite(card.convert("RGBA"), shade)
    base.paste(card.convert("RGB"), (x, y))
    outline = (255, 221, 109) if highlight else (176, 255, 206)
    draw.rounded_rectangle((x, y, x + w, y + h), radius=16, outline=outline, width=5)
    draw.rectangle((x, y + h - 38, x + w, y + h), fill=(0, 0, 0))
    tw, _ = text_size(draw, label, FONT_TINY, stroke=1)
    draw.text((x + (w - tw) / 2, y + h - 30), label, font=FONT_TINY, fill=(255, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0))


def draw_crest(draw, base, crest_path, xy, size):
    crest = Image.open(crest_path).convert("RGBA")
    crest.thumbnail(size, Image.Resampling.LANCZOS)
    x, y = xy
    bg = Image.new("RGBA", size, (255, 255, 255, 235))
    bx = x + (size[0] - crest.width) // 2
    by = y + (size[1] - crest.height) // 2
    base.paste(bg.convert("RGB"), (x, y))
    base.paste(crest, (bx, by), crest)
    draw.rounded_rectangle((x, y, x + size[0], y + size[1]), radius=16, outline=(255, 221, 109), width=5)


def base_frame(spec, scene_idx, progress, crest_path):
    img = Image.new("RGB", (W, H), (5, 8, 18))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        r = int(6 + 18 * y / H)
        g = int(16 + 26 * y / H)
        b = int(34 + 12 * math.sin((y / H) * math.pi))
        draw.line((0, y, W, y), fill=(r, g, b))
    draw.rectangle((0, 0, W, 78), fill=(0, 0, 0))
    draw.text((30, 24), spec["footer"], font=FONT_TAG, fill=(176, 255, 206))
    draw.text((W - 132, 24), "DAY 4", font=FONT_TAG, fill=(255, 221, 109))

    if scene_idx == 0:
        draw_center(draw, spec["hook"], 104, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_center(draw, spec["title"], 268, FONT_TITLE, fill=(255, 221, 109), stroke=4)
        players = [
            ("maeda", 34, 360, "MAEDA"),
            ("endo", 204, 360, "ENDO"),
            ("doan", 374, 360, "DOAN"),
            ("kubo", 544, 360, "KUBO"),
            ("sugawara", 82, 640, "SUGAWARA"),
            ("tanaka", 276, 640, "TANAKA"),
            ("sano", 470, 640, "SANO"),
        ]
        for key, x, y, label in players:
            draw_player_card(draw, img, key, (x, y), (142, 220), label, highlight=key in {"maeda", "endo", "doan", "kubo"})
        draw_box(draw, (72, 918, W - 72, 1136), fill=(0, 0, 0), outline=(255, 221, 109), width=5, radius=26)
        draw_center(draw, "3 LANGUAGES\nJAPAN TO THE WORLD", 956, FONT_TITLE, fill=(176, 255, 206), stroke=4)
        return img

    label, body = spec["segments"][scene_idx - 1]
    draw_center(draw, label, 110, FONT_TITLE, fill=(255, 221, 109), stroke=4)
    draw_center(draw, body, 990, FONT_BODY, fill=(255, 255, 255), stroke=4, spacing=10)

    if scene_idx == 1:
        draw_crest(draw, img, crest_path, (225, 270), (270, 235))
        draw_center(draw, "JAPANESE", 552, FONT_TITLE, fill=(255, 255, 255), stroke=4)
        draw_center(draw, "ENGLISH", 652, FONT_TITLE, fill=(255, 255, 255), stroke=4)
        draw_center(draw, "中文", 752, FONT_TITLE, fill=(255, 255, 255), stroke=4)
    elif scene_idx == 2:
        draw_center(draw, "MEXICO\nvs\nSOUTH AFRICA", 302, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_box(draw, (92, 620, W - 92, 820), fill=(0, 0, 0), outline=(176, 255, 206), width=5, radius=24)
        draw_center(draw, "OPENING MATCH\nRESULTS + WHY", 654, FONT_TITLE, fill=(176, 255, 206), stroke=4)
    elif scene_idx == 3:
        draw_center(draw, "JAPAN\nvs\nNETHERLANDS", 318, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_box(draw, (92, 620, W - 92, 820), fill=(0, 0, 0), outline=(255, 221, 109), width=5, radius=24)
        draw_center(draw, "6/14\nFIRST MATCH", 654, FONT_TITLE, fill=(255, 221, 109), stroke=4)
        draw_player_card(draw, img, "endo", (72, 850), (130, 170), "ENDO", True)
        draw_player_card(draw, img, "maeda", (218, 850), (130, 170), "MAEDA", True)
        draw_player_card(draw, img, "doan", (364, 850), (130, 170), "DOAN", True)
        draw_player_card(draw, img, "kubo", (510, 850), (130, 170), "KUBO", True)
    else:
        draw_center(draw, "WORLD CUP IQ\nDAILY LIVE FEEL", 292, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_box(draw, (72, 570, W - 72, 790), fill=(0, 0, 0), outline=(176, 255, 206), width=5, radius=26)
        draw_center(draw, "MATCH RESULTS\nTACTICS\nKEY PLAYERS", 598, FONT_TITLE, fill=(176, 255, 206), stroke=4)
        draw_crest(draw, img, crest_path, (270, 790), (180, 155))

    pulse = int(8 + 5 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 76 - pulse, 105 - pulse, W - 76 + pulse, 105 + pulse), fill=(176, 255, 206))
    return img


def frames_for(spec, crest_path):
    durations = [4.5, 5.0, 5.5, 5.0, 5.0]
    for scene_idx, duration in enumerate(durations):
        total = int(duration * FPS)
        for i in range(total):
            progress = i / max(1, total - 1)
            frame = base_frame(spec, scene_idx, progress, crest_path)
            zoom = 1.0 + 0.014 * progress
            nw, nh = int(W * zoom), int(H * zoom)
            frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
            left, top = (nw - W) // 2, (nh - H) // 2
            yield np.asarray(frame.crop((left, top, left + W, top + H)))


def write_silent_audio(path, seconds):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ffmpeg, "-y", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-t", f"{seconds:.2f}", "-c:a", "aac", "-b:a", "128k", str(path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def mux_audio(video_path, audio_path, final_path, shortest=True):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ffmpeg, "-y", "-i", str(video_path), "-i", str(audio_path), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac"]
    if shortest:
        cmd.append("-shortest")
    cmd += ["-movflags", "+faststart", str(final_path)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def make_base_video(lang, spec, crest_path):
    set_language_fonts(lang)
    temp_video = OUT_DIR / f"_{lang}_video_only.mp4"
    temp_audio = OUT_DIR / f"_{lang}_silent.m4a"
    final = OUT_DIR / spec["base_video"]
    writer = imageio.get_writer(temp_video, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        first = None
        for frame in frames_for(spec, crest_path):
            if first is None:
                first = Image.fromarray(frame)
            writer.append_data(frame)
    finally:
        writer.close()
    if first:
        first.save(OUT_DIR / spec["thumb"], quality=95)
    write_silent_audio(temp_audio, 25.0)
    mux_audio(temp_video, temp_audio, final)
    temp_video.unlink(missing_ok=True)
    temp_audio.unlink(missing_ok=True)
    return final


def create_tts(key, item):
    audio_path = OUT_DIR / item["audio"]
    payload = {"model": MODEL, "voice": VOICE, "input": item["tts"], "instructions": item["instructions"], "response_format": "mp3"}
    req = urllib.request.Request("https://api.openai.com/v1/audio/speech", data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            audio_path.write_bytes(resp.read())
    except urllib.error.HTTPError as exc:
        print(f"TTS request failed: HTTP {exc.code}", file=sys.stderr)
        print(exc.read().decode("utf-8", errors="replace")[:1000], file=sys.stderr)
        raise SystemExit(1)
    return audio_path


def media_duration(ffmpeg, path):
    result = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], text=True, capture_output=True)
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    hours, minutes, seconds = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def add_tts_audio(item, audio_path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    input_video = OUT_DIR / item["base_video"]
    output_video = OUT_DIR / item["final_video"]
    video_duration = media_duration(ffmpeg, input_video)
    audio_duration = media_duration(ffmpeg, audio_path)
    pad_duration = max(0.0, audio_duration - video_duration + 0.05)
    subprocess.run([ffmpeg, "-y", "-i", str(input_video), "-i", str(audio_path), "-vf", f"tpad=stop_mode=clone:stop_duration={pad_duration:.3f}", "-t", f"{audio_duration:.3f}", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(output_video)], check=True)
    audio_path.unlink(missing_ok=True)
    return output_video


def write_upload_texts(selected):
    for lang in selected:
        spec = LANG[lang]
        suffix = {"ja": "japanese", "en": "english", "zh": "chinese"}[lang]
        (OUT_DIR / f"worldcup_iq_04_{suffix}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                "- Japanese: `worldcup_iq_04_japanese_openai_tts.mp4` / `worldcup_iq_04_japanese_upload_text.txt`",
                "- English: `worldcup_iq_04_english_openai_tts.mp4` / `worldcup_iq_04_english_upload_text.txt`",
                "- Chinese: `worldcup_iq_04_chinese_openai_tts.mp4` / `worldcup_iq_04_chinese_upload_text.txt`",
                "",
                "Official visual source used: JFA SAMURAI BLUE image and JFA player portraits.",
            ]
        ),
        encoding="utf-8",
    )


def main():
    key = api_key()
    crest_path = ensure_official_assets()
    selected = sys.argv[1:] or list(LANG)
    unknown = [lang for lang in selected if lang not in LANG]
    if unknown:
        raise SystemExit(f"Unknown language key(s): {', '.join(unknown)}")
    outputs = []
    for lang in selected:
        spec = LANG[lang]
        outputs.append(make_base_video(lang, spec, crest_path))
        audio = create_tts(key, spec)
        outputs.append(add_tts_audio(spec, audio))
    write_upload_texts(selected)
    write_upload_workflow_files(OUT_DIR)
    for path in outputs:
        print(path)


if __name__ == "__main__":
    main()
