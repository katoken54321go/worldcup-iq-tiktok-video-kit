import math
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")
sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_first_post"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = Path(__file__).resolve().parent / "player_assets"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

W, H = 720, 1280
FPS = 24


def find_font():
    candidates = [
        Path(r"C:\Windows\Fonts\msyhbd.ttc"),
        Path(r"C:\Windows\Fonts\msyh.ttc"),
        Path(r"C:\Windows\Fonts\meiryo.ttc"),
        Path(r"C:\Windows\Fonts\YuGothB.ttc"),
        Path(r"C:\Windows\Fonts\YuGothM.ttc"),
        Path(r"C:\Windows\Fonts\msgothic.ttc"),
        Path(r"C:\Windows\Fonts\arial.ttf"),
    ]
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError("No usable font found")


FONT_PATH = find_font()


def font(size):
    return ImageFont.truetype(str(FONT_PATH), size=size)


FONT_HOOK = font(52)
FONT_TITLE = font(46)
FONT_BODY = font(34)
FONT_SMALL = font(24)
FONT_TAG = font(22)


LANG = {
    "ja": {
        "filename": "worldcup_iq_01_japanese.mp4",
        "hook": "日本代表は\nここを見ると急に面白い",
        "title": "W杯前に見る3ポイント",
        "segments": [
            ("前線の守備", "前田大然が\nどこから追うか"),
            ("中盤の立ち位置", "遠藤・田中・佐野が\nどこで受けるか"),
            ("右サイドの崩し", "久保・堂安・菅原の\n関係を見る"),
            ("コメントで教えて", "初戦で一番見たい選手は？"),
        ],
        "footer": "W杯サッカーIQラボ",
    },
    "en": {
        "filename": "worldcup_iq_01_english.mp4",
        "hook": "Watch these 3 things\nbefore Japan plays",
        "title": "Japan: 3 keys to watch",
        "segments": [
            ("Front press", "Where does Daizen Maeda\nstart the chase?"),
            ("Midfield positions", "Endo, Tanaka and Sano:\nwho receives between lines?"),
            ("Right-side attack", "Kubo, Doan and Sugawara:\nwatch the triangle"),
            ("Comment below", "Who are you watching\nin Japan's first match?"),
        ],
        "footer": "World Cup IQ Lab",
    },
    "zh": {
        "filename": "worldcup_iq_01_chinese.mp4",
        "hook": "看日本队比赛\n先看这3点",
        "title": "世界杯前必看3点",
        "segments": [
            ("前场压迫", "前田大然从哪里\n开始逼抢"),
            ("中场站位", "远藤航、田中碧、佐野海舟\n在哪里接球"),
            ("右路进攻", "久保建英、堂安律、菅原由势\n如何形成配合"),
            ("留言告诉我", "日本队首战你最想看谁？"),
        ],
        "footer": "世界杯足球IQ实验室",
    },
}

PLAYER_IMAGES = {
    "maeda": "https://img.jfa.jp/national_team/inc/member/samuraiblue/maeda_daizen.jpg",
    "endo": "https://img.jfa.jp/national_team/inc/member/samuraiblue/endo_wataru.jpg",
    "tanaka": "https://img.jfa.jp/national_team/inc/member/samuraiblue/tanaka_ao.jpg",
    "sano": "https://img.jfa.jp/national_team/inc/member/samuraiblue/sano_kaishu.jpg",
    "kubo": "https://img.jfa.jp/national_team/inc/member/samuraiblue/kubo_takefusa.jpg",
    "doan": "https://img.jfa.jp/national_team/inc/member/samuraiblue/doan_ritsu.jpg",
    "sugawara": "https://img.jfa.jp/national_team/inc/member/samuraiblue/sugawara_yukinari.jpg",
}

PLAYER_LABELS = {
    "maeda": "MAEDA",
    "endo": "ENDO",
    "tanaka": "TANAKA",
    "sano": "SANO",
    "kubo": "KUBO",
    "doan": "DOAN",
    "sugawara": "SUGAWARA",
}


def ensure_player_assets():
    for key, url in PLAYER_IMAGES.items():
        path = ASSET_DIR / f"{key}.jpg"
        if path.exists() and path.stat().st_size > 5000:
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                path.write_bytes(resp.read())
        except Exception as exc:
            print(f"warning: could not download {key}: {exc}", file=sys.stderr)


def cover_image(path, size):
    img = Image.open(path).convert("RGB")
    iw, ih = img.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return img.crop((left, top, left + tw, top + th))


def draw_photo_card(draw, base, key, xy, size, label=None, highlight=False):
    x, y = xy
    w, h = size
    card = Image.new("RGB", (w, h), (12, 16, 22))
    path = ASSET_DIR / f"{key}.jpg"
    if path.exists():
        card.paste(cover_image(path, (w, h)), (0, 0))
    shade = Image.new("RGBA", (w, h), (0, 0, 0, 50))
    card = Image.alpha_composite(card.convert("RGBA"), shade)
    base.paste(card.convert("RGB"), (x, y))
    outline = (255, 221, 109) if highlight else (176, 255, 206)
    draw.rounded_rectangle((x, y, x + w, y + h), radius=18, outline=outline, width=5)
    name = label or PLAYER_LABELS.get(key, key.upper())
    draw.rectangle((x, y + h - 42, x + w, y + h), fill=(0, 0, 0))
    tw, _ = text_size(draw, name, FONT_TAG, stroke=1)
    draw.text((x + (w - tw) / 2, y + h - 34), name, font=FONT_TAG, fill=(255, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0))


def text_size(draw, text, fnt, stroke=0):
    box = draw.multiline_textbbox((0, 0), text, font=fnt, spacing=10, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def draw_center(draw, text, y, fnt, fill=(255, 255, 255), stroke=4, spacing=10):
    tw, _ = text_size(draw, text, fnt, stroke=stroke)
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


def draw_box(draw, xy, fill, outline=None, width=4, radius=24):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def pitch_coords(x, y):
    left, top, pw, ph = 60, 290, 600, 700
    return int(left + x * pw), int(top + y * ph)


def draw_pitch(draw):
    left, top, right, bottom = 60, 290, 660, 990
    draw_box(draw, (left, top, right, bottom), fill=(10, 92, 54), outline=(225, 255, 238), width=6, radius=28)
    for i in range(1, 5):
        y = top + i * (bottom - top) / 5
        draw.line((left + 18, y, right - 18, y), fill=(34, 122, 76), width=5)
    draw.line((left, (top + bottom) // 2, right, (top + bottom) // 2), fill=(225, 255, 238), width=4)
    draw.ellipse((W // 2 - 105, (top + bottom) // 2 - 105, W // 2 + 105, (top + bottom) // 2 + 105), outline=(225, 255, 238), width=4)
    draw.rectangle((left + 175, top, right - 175, top + 100), outline=(225, 255, 238), width=4)
    draw.rectangle((left + 175, bottom - 100, right - 175, bottom), outline=(225, 255, 238), width=4)


def draw_player(draw, x, y, label, color):
    cx, cy = pitch_coords(x, y)
    draw.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=color, outline=(255, 255, 255), width=3)
    tw, _ = text_size(draw, label, FONT_SMALL, stroke=2)
    draw.text((cx - tw / 2, cy + 28), label, font=FONT_SMALL, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    return cx, cy


def arrow(draw, p1, p2, color, width=8):
    draw.line((*p1, *p2), fill=color, width=width)
    angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    size = 23
    pts = [
        p2,
        (p2[0] - size * math.cos(angle - 0.45), p2[1] - size * math.sin(angle - 0.45)),
        (p2[0] - size * math.cos(angle + 0.45), p2[1] - size * math.sin(angle + 0.45)),
    ]
    draw.polygon(pts, fill=color)


def base_frame(spec, scene_idx, progress):
    img = Image.new("RGB", (W, H), (7, 10, 14))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        shade = int(22 + 24 * y / H)
        draw.line((0, y, W, y), fill=(6, shade, 31))
    draw.rectangle((0, 0, W, 78), fill=(0, 0, 0))
    draw.text((32, 24), spec["footer"], font=FONT_TAG, fill=(176, 255, 206))
    draw.text((W - 128, 24), "2026", font=FONT_TAG, fill=(255, 221, 109))

    if scene_idx == 0:
        draw_center(draw, spec["hook"], 105, FONT_HOOK, fill=(255, 255, 255), stroke=5)
        draw_center(draw, spec["title"], 268, FONT_TITLE, fill=(176, 255, 206), stroke=4)
    else:
        label, body = spec["segments"][scene_idx - 1]
        draw_center(draw, label, 118, FONT_TITLE, fill=(255, 221, 109), stroke=4)
        draw_center(draw, body, 1012, FONT_BODY, fill=(255, 255, 255), stroke=4, spacing=10)

    if scene_idx == 0:
        cards = [
            ("maeda", 45, 330),
            ("endo", 258, 330),
            ("kubo", 471, 330),
            ("doan", 45, 655),
            ("tanaka", 258, 655),
            ("sugawara", 471, 655),
        ]
        for key, x, y in cards:
            draw_photo_card(draw, img, key, (x, y), (190, 280), highlight=key in {"kubo", "doan"})
        draw_box(draw, (54, 980, W - 54, 1178), fill=(0, 0, 0, 170), outline=(255, 221, 109), width=4, radius=22)
        draw_center(draw, "REAL PLAYERS + QUICK TACTICS", 1018, FONT_BODY, fill=(255, 221, 109), stroke=4)
        return img

    draw_pitch(draw)
    # Tactical base: Japan building right-side pressure.
    maeda = draw_player(draw, 0.50, 0.19, "11", (237, 57, 72))
    endo = draw_player(draw, 0.43, 0.52, "6", (55, 132, 255))
    tanaka = draw_player(draw, 0.56, 0.54, "7", (55, 132, 255))
    kubo = draw_player(draw, 0.72, 0.65, "8", (255, 221, 109))
    doan = draw_player(draw, 0.81, 0.48, "10", (255, 221, 109))
    sugawara = draw_player(draw, 0.88, 0.75, "2", (255, 221, 109))

    if scene_idx == 1:
        draw_photo_card(draw, img, "maeda", (48, 807), (150, 180), highlight=True)
        target = pitch_coords(0.52, 0.08)
        arrow(draw, maeda, target, (255, 78, 92), 14)
        draw_center(draw, "PRESS", 890, FONT_HOOK, fill=(255, 78, 92), stroke=5)
    elif scene_idx == 2:
        draw_photo_card(draw, img, "endo", (38, 786), (135, 165), highlight=True)
        draw_photo_card(draw, img, "tanaka", (547, 786), (135, 165), highlight=True)
        draw.ellipse((pitch_coords(0.39, 0.46)[0], pitch_coords(0.39, 0.46)[1], pitch_coords(0.60, 0.61)[0], pitch_coords(0.60, 0.61)[1]), outline=(255, 221, 109), width=12)
        arrow(draw, endo, tanaka, (255, 221, 109), 10)
        draw_center(draw, "MIDFIELD", 890, FONT_HOOK, fill=(255, 221, 109), stroke=5)
    elif scene_idx == 3:
        draw_photo_card(draw, img, "kubo", (38, 782), (132, 165), highlight=True)
        draw_photo_card(draw, img, "doan", (294, 782), (132, 165), highlight=True)
        draw_photo_card(draw, img, "sugawara", (550, 782), (132, 165), highlight=True)
        arrow(draw, sugawara, doan, (176, 255, 206), 10)
        arrow(draw, doan, kubo, (176, 255, 206), 10)
        arrow(draw, kubo, pitch_coords(0.63, 0.30), (255, 221, 109), 12)
        draw_center(draw, "RIGHT SIDE", 890, FONT_HOOK, fill=(176, 255, 206), stroke=5)
    elif scene_idx == 4:
        for p in [maeda, endo, tanaka, kubo, doan, sugawara]:
            draw.ellipse((p[0] - 36, p[1] - 36, p[0] + 36, p[1] + 36), outline=(255, 221, 109), width=5)
        draw_center(draw, "COMMENT", 890, FONT_HOOK, fill=(255, 221, 109), stroke=5)
    else:
        arrow(draw, pitch_coords(0.50, 0.18), pitch_coords(0.48, 0.07), (255, 78, 92), 10)
        arrow(draw, pitch_coords(0.45, 0.53), pitch_coords(0.58, 0.53), (255, 221, 109), 10)
        arrow(draw, pitch_coords(0.88, 0.75), pitch_coords(0.68, 0.42), (176, 255, 206), 10)

    # Subtle pulse to avoid static frames.
    pulse = int(9 + 6 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 72 - pulse, 104 - pulse, W - 72 + pulse, 104 + pulse), fill=(176, 255, 206))
    return img


def frames_for(spec):
    durations = [3.0, 4.5, 4.5, 5.0, 4.5]
    for scene_idx, duration in enumerate(durations):
        total = int(duration * FPS)
        for i in range(total):
            p = i / max(1, total - 1)
            frame = base_frame(spec, scene_idx, p)
            # Add a tiny Ken Burns zoom by resizing/cropping.
            zoom = 1.0 + 0.018 * p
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
            "-shortest",
            "-movflags",
            "+faststart",
            str(final_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def make_video(lang, spec):
    temp_video = OUT_DIR / f"_{lang}_video_only.mp4"
    temp_audio = OUT_DIR / f"_{lang}_silent.m4a"
    final = OUT_DIR / spec["filename"]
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
    write_silent_audio(temp_audio, 21.5)
    mux_audio(temp_video, temp_audio, final)
    temp_video.unlink(missing_ok=True)
    temp_audio.unlink(missing_ok=True)
    return final


def main():
    ensure_player_assets()
    outputs = []
    for lang, spec in LANG.items():
        outputs.append(make_video(lang, spec))
    for path in outputs:
        print(path)


if __name__ == "__main__":
    main()
