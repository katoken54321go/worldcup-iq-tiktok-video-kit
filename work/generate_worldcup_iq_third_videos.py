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
OUT_DIR = ROOT / "outputs" / "worldcup_iq_third_post"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = Path(__file__).resolve().parent / "player_assets"
KEY_FILE = ROOT / ".openai_key"

W, H = 720, 1280
FPS = 24
MODEL = "gpt-4o-mini-tts"
VOICE = "cedar"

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


FONT_HOOK = font(54)
FONT_TITLE = font(44)
FONT_BODY = font(33)
FONT_SMALL = font(24)
FONT_TAG = font(22)


def set_language_fonts(lang):
    global FONT_PATH, FONT_HOOK, FONT_TITLE, FONT_BODY, FONT_SMALL, FONT_TAG
    FONT_PATH = resolve_font_path(lang)
    FONT_HOOK = font(54)
    FONT_TITLE = font(44)
    FONT_BODY = font(33)
    FONT_SMALL = font(24)
    FONT_TAG = font(22)


LANG = {
    "ja": {
        "base_video": "worldcup_iq_03_japanese.mp4",
        "final_video": "worldcup_iq_03_japanese_openai_tts.mp4",
        "audio": "_ja_openai_tts.mp3",
        "footer": "W杯サッカーIQラボ",
        "hook": "久保建英は\n受ける前に勝っている",
        "title": "見るべきは首振り",
        "segments": [
            ("相手を見る", "ボールが来る前に\nDFの位置を確認"),
            ("味方を見る", "次に使える\nサポートを探す"),
            ("スペースを見る", "空いた場所へ\nファーストタッチ"),
            ("コメントで教えて", "次は誰の受け方を\n見たいですか？"),
        ],
        "tts": (
            "くぼ たけふさがうまい理由は、ボールを受ける前にあります。 "
            "注目するのは、首振りです。 "
            "ボールが来る前に、相手の位置、味方の位置、そして空いているスペースを見ている。 "
            "だから、受けてから考えるのではなく、受けた瞬間に次のプレーへ入れます。 "
            "この差が、ファーストタッチの向きに出ます。 "
            "前を向ける選手は、受ける前にもう準備が終わっている。 "
            "次は誰の受け方を見たいですか！"
        ),
        "instructions": BASE_INSTRUCTIONS,
        "upload_text": (
            "久保建英がうまい理由は、ボールを受ける前にある。\n\n"
            "見るべきは首振り。\n"
            "ボールが来る前に、相手、味方、スペースを確認している。\n"
            "だから受けてから考えるのではなく、受けた瞬間に次のプレーへ入れる。\n\n"
            "ファーストタッチの向きは、準備の差。\n"
            "次は誰の受け方を見たいですか？\n\n"
            "#久保建英 #サッカー日本代表 #日本代表 #SAMURAIBLUE #ワールドカップ #W杯 #サッカー解説 #サッカーIQ #戦術分析 #首振り #ファーストタッチ #TikTokサッカー #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
        ),
    },
    "en": {
        "base_video": "worldcup_iq_03_english.mp4",
        "final_video": "worldcup_iq_03_english_openai_tts.mp4",
        "audio": "_en_openai_tts.mp3",
        "footer": "World Cup IQ Lab",
        "hook": "Kubo wins\nbefore the ball arrives",
        "title": "Watch the scan",
        "segments": [
            ("See the defender", "Check pressure\nbefore receiving"),
            ("See the support", "Find the next\npassing option"),
            ("See the space", "First touch into\nthe open lane"),
            ("Comment below", "Whose receiving\nshould we watch next?"),
        ],
        "tts": (
            "Takefusa Kubo is dangerous before the ball even arrives. "
            "The key is the scan. Before receiving, he checks the defender, the support, and the open space. "
            "That means he is not thinking after the first touch. He is already moving into the next play. "
            "You can see it in the direction of his first touch. "
            "Players who face forward early are often prepared before they receive. "
            "Whose receiving should we watch next?"
        ),
        "instructions": BASE_INSTRUCTIONS + "英語ナレーションとして、自然で聞き取りやすい英語発音で読んでください。",
        "upload_text": (
            "Takefusa Kubo is dangerous before the ball even arrives.\n\n"
            "Watch the scan.\n"
            "Before receiving, he checks the defender, the support, and the open space.\n"
            "That is why his first touch can take him straight into the next play.\n\n"
            "The first touch shows the preparation.\n"
            "Whose receiving should we watch next?\n\n"
            "#TakefusaKubo #JapanFootball #SamuraiBlue #WorldCup #FIFAWorldCup #FootballTactics #SoccerTactics #FootballIQ #FirstTouch #Scanning #SoccerAnalysis #TikTokFootball #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
        ),
    },
    "zh": {
        "base_video": "worldcup_iq_03_chinese.mp4",
        "final_video": "worldcup_iq_03_chinese_openai_tts.mp4",
        "audio": "_zh_openai_tts.mp3",
        "footer": "世界杯足球IQ实验室",
        "hook": "久保建英\n接球前已经赢了",
        "title": "重点看抬头观察",
        "segments": [
            ("看对手", "接球前先确认\n防守位置"),
            ("看队友", "找到下一步\n传球选择"),
            ("看空间", "第一脚触球\n带向空当"),
            ("评论告诉我", "下次想看谁的\n接球方式？"),
        ],
        "tts": (
            "久保建英厉害的地方，在接球之前就已经开始了。 "
            "重点看他的抬头观察。 "
            "球还没到，他已经在看防守位置、队友位置，还有空出来的空间。 "
            "所以他不是接到球以后才思考，而是第一脚触球就能进入下一步。 "
            "这个差距，会体现在第一脚触球的方向上。 "
            "能够提前面向前方的球员，往往在接球前就已经准备好了。 "
            "下次你想看谁的接球方式？"
        ),
        "instructions": BASE_INSTRUCTIONS + "中国語ナレーションとして、簡体字中国語を自然で聞き取りやすい発音で読んでください。",
        "upload_text": (
            "久保建英厉害的地方，在接球之前就已经开始了。\n\n"
            "重点看他的抬头观察。\n"
            "球还没到，他已经在看防守位置、队友位置和空出来的空间。\n"
            "所以第一脚触球，就能直接进入下一步。\n\n"
            "第一脚触球的方向，就是准备质量的体现。\n"
            "下次你想看谁的接球方式？\n\n"
            "#久保建英 #日本队 #日本足球 #世界杯 #FIFA世界杯 #足球战术 #足球分析 #足球IQ #第一脚触球 #抬头观察 #TikTok足球 #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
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


def draw_photo(draw, base, xy, size, label):
    x, y = xy
    w, h = size
    path = ASSET_DIR / "kubo.jpg"
    card = Image.new("RGB", (w, h), (10, 16, 22))
    if path.exists():
        card.paste(cover_image(path, (w, h)), (0, 0))
    shade = Image.new("RGBA", (w, h), (0, 0, 0, 55))
    card = Image.alpha_composite(card.convert("RGBA"), shade)
    base.paste(card.convert("RGB"), (x, y))
    draw.rounded_rectangle((x, y, x + w, y + h), radius=20, outline=(255, 221, 109), width=6)
    draw.rectangle((x, y + h - 48, x + w, y + h), fill=(0, 0, 0))
    tw, _ = text_size(draw, label, FONT_TAG, stroke=1)
    draw.text((x + (w - tw) / 2, y + h - 38), label, font=FONT_TAG, fill=(255, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0))


def pitch_coords(x, y):
    left, top, pw, ph = 58, 296, 604, 684
    return int(left + x * pw), int(top + y * ph)


def arrow(draw, p1, p2, color, width=10):
    draw.line((*p1, *p2), fill=color, width=width)
    angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    size = 26
    pts = [
        p2,
        (p2[0] - size * math.cos(angle - 0.45), p2[1] - size * math.sin(angle - 0.45)),
        (p2[0] - size * math.cos(angle + 0.45), p2[1] - size * math.sin(angle + 0.45)),
    ]
    draw.polygon(pts, fill=color)


def draw_pitch(draw):
    left, top, right, bottom = 58, 296, 662, 980
    draw_box(draw, (left, top, right, bottom), fill=(9, 86, 55), outline=(226, 255, 238), width=6, radius=28)
    for i in range(1, 5):
        y = top + i * (bottom - top) / 5
        draw.line((left + 18, y, right - 18, y), fill=(27, 115, 73), width=5)
    draw.line((left, (top + bottom) // 2, right, (top + bottom) // 2), fill=(226, 255, 238), width=4)
    draw.ellipse((W // 2 - 102, (top + bottom) // 2 - 102, W // 2 + 102, (top + bottom) // 2 + 102), outline=(226, 255, 238), width=4)
    draw.rectangle((left + 178, top, right - 178, top + 98), outline=(226, 255, 238), width=4)
    draw.rectangle((left + 178, bottom - 98, right - 178, bottom), outline=(226, 255, 238), width=4)


def draw_player(draw, x, y, label, color):
    cx, cy = pitch_coords(x, y)
    draw.ellipse((cx - 25, cy - 25, cx + 25, cy + 25), fill=color, outline=(255, 255, 255), width=4)
    tw, _ = text_size(draw, label, FONT_SMALL, stroke=2)
    draw.text((cx - tw / 2, cy + 31), label, font=FONT_SMALL, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    return cx, cy


def eye_line(draw, origin, target, color):
    draw.line((*origin, *target), fill=color, width=6)
    draw.ellipse((target[0] - 10, target[1] - 10, target[0] + 10, target[1] + 10), fill=color)


def base_frame(spec, scene_idx, progress):
    img = Image.new("RGB", (W, H), (7, 10, 15))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        shade = int(16 + 26 * y / H)
        draw.line((0, y, W, y), fill=(7, shade, 31))
    draw.rectangle((0, 0, W, 78), fill=(0, 0, 0))
    draw.text((30, 24), spec["footer"], font=FONT_TAG, fill=(176, 255, 206))
    draw.text((W - 132, 24), "DAY 3", font=FONT_TAG, fill=(255, 221, 109))

    if scene_idx == 0:
        draw_center(draw, spec["hook"], 112, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_center(draw, spec["title"], 270, FONT_TITLE, fill=(176, 255, 206), stroke=4)
        draw_photo(draw, img, (186, 388), (348, 478), "KUBO TAKEFUSA")
        draw_box(draw, (76, 926, W - 76, 1118), fill=(0, 0, 0), outline=(255, 221, 109), width=5, radius=24)
        draw_center(draw, "SCAN\nBEFORE TOUCH", 962, FONT_TITLE, fill=(255, 221, 109), stroke=4)
        return img

    label, body = spec["segments"][scene_idx - 1]
    draw_center(draw, label, 116, FONT_TITLE, fill=(255, 221, 109), stroke=4)
    draw_center(draw, body, 1014, FONT_BODY, fill=(255, 255, 255), stroke=4, spacing=10)
    draw_pitch(draw)

    kubo = draw_player(draw, 0.69, 0.60, "8", (255, 221, 109))
    defender = draw_player(draw, 0.58, 0.52, "DF", (235, 57, 72))
    support = draw_player(draw, 0.86, 0.75, "2", (55, 132, 255))
    striker = draw_player(draw, 0.46, 0.25, "9", (55, 132, 255))
    space = pitch_coords(0.76, 0.35)

    if scene_idx == 1:
        eye_line(draw, kubo, defender, (255, 80, 92))
        draw.ellipse((defender[0] - 52, defender[1] - 52, defender[0] + 52, defender[1] + 52), outline=(255, 80, 92), width=8)
        draw_center(draw, "DEFENDER", 850, FONT_TITLE, fill=(255, 80, 92), stroke=4)
    elif scene_idx == 2:
        eye_line(draw, kubo, support, (176, 255, 206))
        eye_line(draw, kubo, striker, (176, 255, 206))
        draw_center(draw, "SUPPORT", 850, FONT_TITLE, fill=(176, 255, 206), stroke=4)
    elif scene_idx == 3:
        draw.ellipse((space[0] - 48, space[1] - 48, space[0] + 48, space[1] + 48), outline=(255, 221, 109), width=8)
        arrow(draw, kubo, space, (255, 221, 109), 13)
        arrow(draw, space, striker, (176, 255, 206), 9)
        draw_center(draw, "FIRST TOUCH", 850, FONT_TITLE, fill=(255, 255, 255), stroke=4)
    else:
        draw_photo(draw, img, (260, 632), (200, 250), "KUBO")
        draw_center(draw, "WHO NEXT?", 890, FONT_TITLE, fill=(255, 221, 109), stroke=4)

    pulse = int(8 + 5 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 76 - pulse, 105 - pulse, W - 76 + pulse, 105 + pulse), fill=(176, 255, 206))
    return img


def frames_for(spec):
    durations = [4.0, 5.0, 5.0, 5.5, 4.5]
    for scene_idx, duration in enumerate(durations):
        total = int(duration * FPS)
        for i in range(total):
            progress = i / max(1, total - 1)
            frame = base_frame(spec, scene_idx, progress)
            zoom = 1.0 + 0.016 * progress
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


def make_base_video(lang, spec):
    set_language_fonts(lang)
    temp_video = OUT_DIR / f"_{lang}_video_only.mp4"
    temp_audio = OUT_DIR / f"_{lang}_silent.m4a"
    final = OUT_DIR / spec["base_video"]
    writer = imageio.get_writer(temp_video, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        for frame in frames_for(spec):
            writer.append_data(frame)
    finally:
        writer.close()
    write_silent_audio(temp_audio, 24.0)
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
        (OUT_DIR / f"worldcup_iq_03_{suffix}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                "- Japanese: `worldcup_iq_03_japanese_openai_tts.mp4` / `worldcup_iq_03_japanese_upload_text.txt`",
                "- English: `worldcup_iq_03_english_openai_tts.mp4` / `worldcup_iq_03_english_upload_text.txt`",
                "- Chinese: `worldcup_iq_03_chinese_openai_tts.mp4` / `worldcup_iq_03_chinese_upload_text.txt`",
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
    for lang in selected:
        spec = LANG[lang]
        outputs.append(make_base_video(lang, spec))
        audio = create_tts(key, spec)
        outputs.append(add_tts_audio(spec, audio))
    write_upload_texts(selected)
    write_upload_workflow_files(OUT_DIR)
    for path in outputs:
        print(path)


if __name__ == "__main__":
    main()
