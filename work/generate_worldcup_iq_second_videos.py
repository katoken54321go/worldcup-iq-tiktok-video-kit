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
OUT_DIR = ROOT / "outputs" / "worldcup_iq_second_post"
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
        "base_video": "worldcup_iq_02_japanese.mp4",
        "final_video": "worldcup_iq_02_japanese_openai_tts.mp4",
        "audio": "_ja_openai_tts.mp3",
        "footer": "W杯サッカーIQラボ",
        "hook": "堂安律の左足は\n分かってても止めにくい",
        "title": "理由は選択肢の見せ方",
        "segments": [
            ("縦も中も残す", "体の向きで\nDFに二択を迫る"),
            ("DFが一歩迷う", "縦を切るか\n中を消すか"),
            ("左足の一撃", "迷った瞬間に\nシュートかラストパス"),
            ("コメントで教えて", "堂安の好きなプレーは？"),
        ],
        "tts": (
            "どうあん りつの左足は、分かっていても止めにくい。 "
            "理由は、体の向きで、縦と中の両方を残すからです。 "
            "ディフェンスは、縦を切るのか、中へのカットインを消すのか。 "
            "この判断で、一歩迷います。 "
            "その一瞬で、どうあんの左足はシュートにも、味方へのラストパスにも入れる。 "
            "読めているのに止めにくい。 "
            "これは、技術だけではなく、選択肢の見せ方がうまいからです。 "
            "堂安の一番好きなプレーは何ですか！"
        ),
        "instructions": BASE_INSTRUCTIONS,
        "upload_text": (
            "堂安律の左足は、分かっていても止めにくい。\n\n"
            "理由は、体の向きで縦と中の両方を残すから。\n"
            "DFは縦を切るのか、中へのカットインを消すのかで一歩迷う。\n"
            "その一瞬で、左足のシュートにもラストパスにも入れる。\n\n"
            "読めているのに止めにくい。\n"
            "これは技術だけじゃなく、選択肢の見せ方がうまいから。\n"
            "堂安の一番好きなプレーは何ですか？\n\n"
            "#堂安律 #サッカー日本代表 #日本代表 #SAMURAIBLUE #ワールドカップ #W杯 #サッカー解説 #サッカーIQ #戦術分析 #左足 #カットイン #TikTokサッカー #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
        ),
    },
    "en": {
        "base_video": "worldcup_iq_02_english.mp4",
        "final_video": "worldcup_iq_02_english_openai_tts.mp4",
        "audio": "_en_openai_tts.mp3",
        "footer": "World Cup IQ Lab",
        "hook": "Why Doan's left foot\nis so hard to stop",
        "title": "It starts before the shot",
        "segments": [
            ("Keep two options", "Outside run or\ninside cut"),
            ("Defender hesitates", "Block the line or\nprotect the middle?"),
            ("Left-foot threat", "Shot or final pass\nin one moment"),
            ("Comment below", "What is your favorite\nDoan play?"),
        ],
        "tts": (
            "Ritsu Doan's left foot is hard to stop, even when defenders know it is coming. "
            "The reason is his body angle. He keeps both options alive: the outside run and the inside cut. "
            "The defender has to decide. Protect the line, or block the middle. "
            "That tiny hesitation is enough. "
            "In that moment, Doan can shoot with his left foot, or slip the final pass to a teammate. "
            "It is not only technique. It is the way he shows the defender two choices at once. "
            "What is your favorite Ritsu Doan play?"
        ),
        "instructions": BASE_INSTRUCTIONS + "英語ナレーションとして、自然で聞き取りやすい英語発音で読んでください。",
        "upload_text": (
            "Ritsu Doan's left foot is hard to stop, even when defenders know it is coming.\n\n"
            "The key is his body angle.\n"
            "He keeps two options alive: the outside run and the inside cut.\n"
            "The defender hesitates for one step, and that is enough.\n\n"
            "Shot or final pass.\n"
            "It starts before the ball leaves his foot.\n"
            "What is your favorite Doan play?\n\n"
            "#RitsuDoan #JapanFootball #SamuraiBlue #WorldCup #FIFAWorldCup #FootballTactics #SoccerTactics #FootballIQ #LeftFoot #CutInside #SoccerAnalysis #TikTokFootball #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
        ),
    },
    "zh": {
        "base_video": "worldcup_iq_02_chinese.mp4",
        "final_video": "worldcup_iq_02_chinese_openai_tts.mp4",
        "audio": "_zh_openai_tts.mp3",
        "footer": "世界杯足球IQ实验室",
        "hook": "堂安律的左脚\n为什么难防",
        "title": "关键在射门之前",
        "segments": [
            ("保留两个选择", "走外线\n或内切"),
            ("后卫犹豫一步", "封边路\n还是守中路"),
            ("左脚威胁", "射门或最后一传\n就在瞬间"),
            ("评论告诉我", "你最喜欢堂安律\n哪一次处理？"),
        ],
        "tts": (
            "堂安律的左脚，明知道也很难防。 "
            "关键在他的身体朝向。外线突破和内切，他会同时保留两个选择。 "
            "后卫必须判断，是封住边路，还是保护中路。 "
            "只要犹豫一步，机会就出来了。 "
            "那一瞬间，堂安律可以左脚射门，也可以送出最后一传。 "
            "这不只是技术，也是把选择题摆给对手的能力。 "
            "你最喜欢堂安律的哪一次处理？"
        ),
        "instructions": BASE_INSTRUCTIONS + "中国語ナレーションとして、簡体字中国語を自然で聞き取りやすい発音で読んでください。",
        "upload_text": (
            "堂安律的左脚，明知道也很难防。\n\n"
            "关键在他的身体朝向。\n"
            "外线突破和内切，他会同时保留两个选择。\n"
            "后卫只要犹豫一步，射门或最后一传的机会就出来了。\n\n"
            "这不只是技术。\n"
            "也是把选择题摆给对手的能力。\n"
            "你最喜欢堂安律的哪一次处理？\n\n"
            "#堂安律 #日本队 #日本足球 #世界杯 #FIFA世界杯 #足球战术 #足球分析 #足球IQ #左脚 #内切 #TikTok足球 #TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"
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
    path = ASSET_DIR / "doan.jpg"
    card = Image.new("RGB", (w, h), (10, 16, 22))
    if path.exists():
        card.paste(cover_image(path, (w, h)), (0, 0))
    shade = Image.new("RGBA", (w, h), (0, 0, 0, 58))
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


def base_frame(spec, scene_idx, progress):
    img = Image.new("RGB", (W, H), (7, 10, 15))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        shade = int(16 + 26 * y / H)
        draw.line((0, y, W, y), fill=(7, shade, 31))

    draw.rectangle((0, 0, W, 78), fill=(0, 0, 0))
    draw.text((30, 24), spec["footer"], font=FONT_TAG, fill=(176, 255, 206))
    draw.text((W - 132, 24), "DAY 2", font=FONT_TAG, fill=(255, 221, 109))

    if scene_idx == 0:
        draw_center(draw, spec["hook"], 112, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_center(draw, spec["title"], 270, FONT_TITLE, fill=(176, 255, 206), stroke=4)
        draw_photo(draw, img, (186, 388), (348, 478), "DOAN RITSU")
        draw_box(draw, (76, 926, W - 76, 1118), fill=(0, 0, 0), outline=(255, 221, 109), width=5, radius=24)
        draw_center(draw, "LEFT FOOT\nTWO CHOICES", 962, FONT_TITLE, fill=(255, 221, 109), stroke=4)
        return img

    label, body = spec["segments"][scene_idx - 1]
    draw_center(draw, label, 116, FONT_TITLE, fill=(255, 221, 109), stroke=4)
    draw_center(draw, body, 1014, FONT_BODY, fill=(255, 255, 255), stroke=4, spacing=10)
    draw_pitch(draw)

    doan = draw_player(draw, 0.74, 0.62, "10", (255, 221, 109))
    defender = draw_player(draw, 0.63, 0.51, "DF", (235, 57, 72))
    support = draw_player(draw, 0.83, 0.78, "2", (55, 132, 255))
    striker = draw_player(draw, 0.48, 0.24, "9", (55, 132, 255))
    goal = pitch_coords(0.50, 0.04)

    if scene_idx == 1:
        arrow(draw, doan, pitch_coords(0.91, 0.45), (176, 255, 206), 12)
        arrow(draw, doan, pitch_coords(0.57, 0.39), (255, 221, 109), 12)
        draw_center(draw, "LINE  OR  INSIDE", 850, FONT_TITLE, fill=(255, 255, 255), stroke=4)
    elif scene_idx == 2:
        draw.ellipse((defender[0] - 52, defender[1] - 52, defender[0] + 52, defender[1] + 52), outline=(255, 80, 92), width=8)
        arrow(draw, defender, pitch_coords(0.68, 0.44), (255, 80, 92), 8)
        arrow(draw, defender, pitch_coords(0.57, 0.52), (255, 80, 92), 8)
        draw_center(draw, "ONE STEP LATE", 850, FONT_TITLE, fill=(255, 80, 92), stroke=4)
    elif scene_idx == 3:
        arrow(draw, doan, goal, (255, 221, 109), 14)
        arrow(draw, doan, striker, (176, 255, 206), 10)
        draw.line((doan[0], doan[1], support[0], support[1]), fill=(120, 190, 255), width=6)
        draw_center(draw, "SHOT / LAST PASS", 850, FONT_TITLE, fill=(255, 255, 255), stroke=4)
    else:
        draw_photo(draw, img, (260, 632), (200, 250), "DOAN")
        draw_center(draw, "YOUR FAVORITE?", 890, FONT_TITLE, fill=(255, 221, 109), stroke=4)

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


def mux_audio(video_path, audio_path, final_path, shortest=True):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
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
    ]
    if shortest:
        cmd.append("-shortest")
    cmd += ["-movflags", "+faststart", str(final_path)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def make_base_video(lang, spec):
    set_language_fonts(lang)
    temp_video = OUT_DIR / f"_{lang}_video_only.mp4"
    temp_audio = OUT_DIR / f"_{lang}_silent.m4a"
    final = OUT_DIR / spec["base_video"]
    writer = imageio.get_writer(
        temp_video,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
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
    payload = {
        "model": MODEL,
        "voice": VOICE,
        "input": item["tts"],
        "instructions": item["instructions"],
        "response_format": "mp3",
    }
    req = urllib.request.Request(
        "https://api.openai.com/v1/audio/speech",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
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
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(input_video),
            "-i",
            str(audio_path),
            "-vf",
            f"tpad=stop_mode=clone:stop_duration={pad_duration:.3f}",
            "-t",
            f"{audio_duration:.3f}",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-movflags",
            "+faststart",
            str(output_video),
        ],
        check=True,
    )
    audio_path.unlink(missing_ok=True)
    return output_video


def write_upload_texts():
    for lang, spec in LANG.items():
        path = OUT_DIR / f"worldcup_iq_02_{'chinese' if lang == 'zh' else 'japanese' if lang == 'ja' else 'english'}_upload_text.txt"
        path.write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                "- Japanese: `worldcup_iq_02_japanese_openai_tts.mp4` / `worldcup_iq_02_japanese_upload_text.txt`",
                "- English: `worldcup_iq_02_english_openai_tts.mp4` / `worldcup_iq_02_english_upload_text.txt`",
                "- Chinese: `worldcup_iq_02_chinese_openai_tts.mp4` / `worldcup_iq_02_chinese_upload_text.txt`",
            ]
        ),
        encoding="utf-8",
    )


def main():
    key = api_key()
    outputs = []
    selected = sys.argv[1:] or list(LANG)
    unknown = [lang for lang in selected if lang not in LANG]
    if unknown:
        raise SystemExit(f"Unknown language key(s): {', '.join(unknown)}")
    for lang in selected:
        spec = LANG[lang]
        outputs.append(make_base_video(lang, spec))
        audio = create_tts(key, spec)
        outputs.append(add_tts_audio(spec, audio))
    write_upload_texts()
    write_upload_workflow_files(OUT_DIR)
    for path in outputs:
        print(path)


if __name__ == "__main__":
    main()
