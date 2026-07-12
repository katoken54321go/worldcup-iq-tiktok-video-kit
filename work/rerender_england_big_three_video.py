import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

import create_england_big_three_thumbnail as thumb
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_twentyseventh_post_england_croatia"
W, H, FPS = 720, 1280, 24


def media_duration(ffmpeg, path):
    result = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], text=True, capture_output=True)
    import re

    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    h, m, s = match.groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def draw_face_strip(canvas):
    draw = ImageDraw.Draw(canvas)
    boxes = [(26, 174, 228, 572), (258, 132, 462, 572), (492, 174, 694, 572)]
    names = ["KANE", "BELLINGHAM", "RASHFORD"]
    labels = ["2 GOALS", "GOAL", "SEALER"]
    for i, player in enumerate(thumb.PLAYERS):
        x1, y1, x2, y2 = boxes[i]
        photo = thumb.cover_crop(player["path"], (x2 - x1, y2 - y1), player["focus"])
        mask = Image.new("L", photo.size, 0)
        md = ImageDraw.Draw(mask)
        md.rounded_rectangle((0, 0, photo.width, photo.height), radius=16, fill=255)
        canvas.paste(photo, (x1, y1), mask)
        outline = (255, 213, 65) if i == 1 else (255, 255, 255)
        draw.rounded_rectangle((x1, y1, x2, y2), radius=16, outline=outline, width=4)
        draw.rectangle((x1 + 4, y2 - 66, x2 - 4, y2 - 4), fill=(0, 0, 0))
        nf = thumb.fitted(draw, names[i], "en", x2 - x1 - 18, 25, 13, stroke=2)
        draw.text((x1 + 10, y2 - 56), names[i], font=nf, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        lf = thumb.fitted(draw, labels[i], "en", x2 - x1 - 18, 19, 11, stroke=2)
        draw.text((x1 + 10, y2 - 30), labels[i], font=lf, fill=(255, 213, 65), stroke_width=2, stroke_fill=(0, 0, 0))


def pitch_point(box, px, py):
    x1, y1, x2, y2 = box
    return x1 + px * (x2 - x1), y1 + py * (y2 - y1)


def draw_arrow(draw, start, end, fill, width=7):
    draw.line((start, end), fill=fill, width=width)
    sx, sy = start
    ex, ey = end
    dx, dy = ex - sx, ey - sy
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    head = [
        (ex, ey),
        (ex - ux * 22 + px * 10, ey - uy * 22 + py * 10),
        (ex - ux * 22 - px * 10, ey - uy * 22 - py * 10),
    ]
    draw.polygon(head, fill=fill)


def draw_goal_diagram(canvas, lang_suffix, scene_idx):
    draw = ImageDraw.Draw(canvas)
    box = (42, 216, W - 42, 686)
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=18, fill=(16, 104, 67), outline=(235, 245, 235), width=4)
    draw.line(((x1 + x2) / 2, y1, (x1 + x2) / 2, y2), fill=(235, 245, 235), width=2)
    draw.ellipse(((x1 + x2) / 2 - 52, (y1 + y2) / 2 - 52, (x1 + x2) / 2 + 52, (y1 + y2) / 2 + 52), outline=(235, 245, 235), width=2)
    draw.rectangle((x2 - 86, y1 + 135, x2, y2 - 135), outline=(235, 245, 235), width=3)
    draw.rectangle((x1, y1 + 135, x1 + 86, y2 - 135), outline=(235, 245, 235), width=3)
    yellow = (255, 213, 65)
    red = (238, 58, 68)
    blue = (61, 130, 236)
    white = (255, 255, 255)

    if scene_idx == 1:
        draw.rectangle((x2 - 8, y1 + 198, x2 + 20, y2 - 198), fill=white)
        events = [
            ("12' PEN", (0.72, 0.50), (0.96, 0.50), yellow),
            ("42' CORNER", (0.91, 0.08), (0.82, 0.42), white),
            ("KANE HEADER", (0.82, 0.42), (0.97, 0.42), yellow),
        ]
        headline = {
            "japanese": "PKとCK、2つのセットプレーを仕留める",
            "chinese": "点球和角球，两次定位球终结",
            "english": "Penalty plus corner: Kane owns the box",
        }[lang_suffix]
    else:
        draw.rectangle((x1 - 20, y1 + 198, x1 + 8, y2 - 198), fill=white)
        events = [
            ("47' BELLINGHAM RUN", (0.78, 0.54), (0.32, 0.42), yellow),
            ("FINISH LANE", (0.32, 0.42), (0.05, 0.43), white),
            ("85' RASHFORD", (0.82, 0.68), (0.06, 0.60), yellow),
        ]
        headline = {
            "japanese": "後半は右から左へ、縦に突き破る",
            "chinese": "下半场从右向左，纵向突破",
            "english": "Second half: England attack right to left",
        }[lang_suffix]

    for label, start_p, end_p, color in events:
        start = pitch_point(box, *start_p)
        end = pitch_point(box, *end_p)
        draw_arrow(draw, start, end, color)
        sx, sy = start
        ex, ey = end
        draw.ellipse((sx - 12, sy - 12, sx + 12, sy + 12), fill=blue, outline=white, width=3)
        draw.ellipse((ex - 13, ey - 13, ex + 13, ey + 13), fill=red, outline=white, width=3)
        lf = thumb.fitted(draw, label, "en", 170, 19, 11, stroke=2)
        label_w, _ = thumb.text_size(draw, label, lf, stroke=2)
        lx, ly = ex - 86, ey - 42
        if scene_idx != 1:
            if label.startswith("47'"):
                lx, ly = sx - 206, sy - 48
            elif label.startswith("FINISH"):
                lx, ly = ex + 16, ey - 46
            elif label.startswith("85'"):
                lx, ly = ex + 16, ey - 8
        lx = max(x1 + 10, min(x2 - label_w - 10, lx))
        ly = max(y1 + 10, min(y2 - 26, ly))
        draw.text((lx, ly), label, font=lf, fill=white, stroke_width=2, stroke_fill=(0, 0, 0))

    lang = thumb.TEXT[lang_suffix]["lang"]
    hf = thumb.fitted(draw, headline, lang, 596, 28, 17, stroke=3)
    thumb.center(draw, headline, 704, hf, yellow, stroke=3)


def base_bg(lang_suffix):
    spec = thumb.TEXT[lang_suffix]
    im = thumb.make_background().convert("RGB")
    draw = ImageDraw.Draw(im)
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((22, 20), "World Cup IQ Lab", font=thumb.font("en", 24), fill=(255, 255, 255))
    draw.text((W - 95, 20), "DAY 14", font=thumb.font("en", 24), fill=(255, 213, 65))
    return im


def make_frame(lang_suffix, scene_idx):
    if scene_idx == 0:
        return Image.open(OUT_DIR / f"worldcup_iq_27_{lang_suffix}_thumbnail.jpg").convert("RGB")

    spec = thumb.TEXT[lang_suffix]
    im = base_bg(lang_suffix)
    draw = ImageDraw.Draw(im)
    titles = {
        "japanese": ["ケイン2発を図解", "後半、主役が畳みかける"],
        "chinese": ["图解凯恩梅开二度", "英格兰下半场爆发"],
        "english": ["Kane brace explained", "Bellingham and Rashford finish it"],
    }[lang_suffix]
    bodies = {
        "japanese": ["12分はPKで冷静に先制\n42分はCKからヘッドで勝ち越し", "ベリンガムが中央を切り裂く\n最後はラッシュフォードが仕留める"],
        "chinese": ["第12分钟点球先开纪录\n第42分钟角球头球再次领先", "贝林厄姆从中路推进破门\n最后拉什福德终结比赛"],
        "english": ["12': Kane converts from the spot\n42': a corner becomes a headed finish", "Bellingham drives through the middle\nRashford attacks space and seals it"],
    }[lang_suffix]
    lang = spec["lang"]
    title = titles[min(scene_idx - 1, 1)]
    tf = thumb.fitted(draw, title, lang, 650, 44, 23, stroke=4)
    thumb.center(draw, title, 88, tf, (255, 213, 65), stroke=4)
    draw_goal_diagram(im, lang_suffix, scene_idx)
    score = "ENGLAND 4-2 CROATIA"
    sf = thumb.fitted(draw, score, "en", 650, 36, 22, stroke=3)
    thumb.center(draw, score, 760, sf, (255, 255, 255), stroke=3)
    draw.rounded_rectangle((50, 820, W - 50, 1036), radius=16, fill=(0, 0, 0), outline=(255, 255, 255), width=3)
    body = bodies[min(scene_idx - 1, 1)]
    bf = thumb.fitted(draw, body, lang, 570, 38, 24, stroke=3)
    thumb.center(draw, body, 878, bf, (255, 255, 255), stroke=3)
    draw.rounded_rectangle((62, 1074, W - 62, 1164), radius=16, fill=(0, 0, 0), outline=(255, 213, 65), width=4)
    punch = "GOAL SCENE BREAKDOWN"
    pf = thumb.fitted(draw, punch, "en", 560, 31, 18, stroke=3)
    thumb.center(draw, punch, 1102, pf, (255, 213, 65), stroke=3)
    return im


def make_video(lang_suffix, durations):
    frames = [make_frame(lang_suffix, i) for i in range(len(durations))]
    temp = OUT_DIR / f"_{lang_suffix}_big_three_video_only.mp4"
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        for i, duration in enumerate(durations):
            total = int(duration * FPS + 0.999)
            static = frames[i]
            for n in range(total):
                progress = n / max(1, total - 1)
                zoom = 1.0 + 0.006 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                img = static.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(img.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    return temp


def rerender(lang_suffix):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    final = OUT_DIR / f"worldcup_iq_27_{lang_suffix}_openai_tts_synced.mp4"
    audio = OUT_DIR / f"_{lang_suffix}_audio_extract.m4a"
    subprocess.run([ffmpeg, "-y", "-i", str(final), "-vn", "-c:a", "copy", str(audio)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    key = {"japanese": "ja", "chinese": "zh", "english": "en"}[lang_suffix]
    timing = json.loads((OUT_DIR / "timing.json").read_text(encoding="utf-8"))[key]
    durations = [row["end_seconds"] - row["start_seconds"] for row in timing]
    video = make_video(lang_suffix, durations)
    subprocess.run([ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "-shortest", str(final)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    duration = media_duration(ffmpeg, final)
    validate_video_duration(duration, final.name)
    print(final, f"{duration:.2f}s")


def main():
    thumb.main()
    for suffix in ("japanese", "chinese", "english"):
        rerender(suffix)


if __name__ == "__main__":
    main()
