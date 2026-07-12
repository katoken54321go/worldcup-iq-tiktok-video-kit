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
from growth_thumbnail import make_growth_thumbnail, save_growth_thumbnails
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_twentysecond_post_france_senegal"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_22_france_senegal"

W, H, FPS = base.W, base.H, 24
NUMBER = "22"
DAY = "DAY 12"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

GUARDIAN_URL = "https://www.theguardian.com/football/2026/jun/16/france-senegal-world-cup-group-i-match-report"
AS_URL = "https://en.as.com/soccer/world-cup/france-vs-senegal-live-online-score-stats-goals-updates-world-cup-2026-group-i-f202606-d/"
COMMONS_URL = "https://commons.wikimedia.org/wiki/File:Kylian_Mbapp%C3%A9_France.jpg"

MATCH = {
    "number": NUMBER,
    "output": OUT_DIR.name,
    "teams": ("FRANCE", "SENEGAL"),
    "score": "FRANCE 3-1 SENEGAL",
    "accent": (255, 218, 72),
    "day": DAY,
    "hero_name": "KYLIAN MBAPPE",
    "hero_asset": "work/match_assets/worldcup_iq_22_france_senegal/kylian_mbappe_france_cc_by_sa.jpg",
    "hero_focus_x": 0.46,
    "hero_focus_y": 0.0,
    "cover_question": {
        "ja": "なぜ後半に変わった？",
        "zh": "下半场为何变了？",
        "en": "WHY DID THE SECOND HALF CHANGE?",
    },
    "sources": [
        f"Guardian match report: {GUARDIAN_URL}",
        f"AS USA live summary and goal times: {AS_URL}",
        f"Mbappe image: Wikimedia Commons, CC BY-SA 3.0, Anton Zaitsev / soccer.ru: {COMMONS_URL}",
    ],
}

VOICE_INSTRUCTIONS = {
    "ja": (
        base.BASE_INSTRUCTIONS
        + "キリアン・エムバペ、ミカエル・オリーズ、ブラッドリー・バルコラ、イブラヒム・エムバイェは自然な日本語で丁寧に読んでください。"
    ),
    "zh": (
        "请用热情、有力量、清晰的中文男体育主持人口吻朗读。节奏要有世界杯赛后节目的期待感，"
        "但不要过度喊叫，也不要太快。第一句要特别有冲击力。人名请读得清楚自然。"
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
        "hook": "エムバペ、歴史を塗り替える！",
        "thumb": "エムバペ2発で新記録",
        "cover_text": "エムバペ2発で新記録",
        "cover_kicker": "フランス3-1セネガル",
        "titles": ["前半はセネガルが脅かす", "65分、均衡を破る", "バルコラで勝負あり", "最後はエムバペの一撃"],
        "bodies": [
            "ジャクソンがポスト直撃\nサールにも決定機",
            "オリーズの縦パスからエムバペ\nフランス代表57点目",
            "81分 バルコラが追加点\nフランスの層の厚さが出る",
            "94分エムバイェ、95分エムバペ\n代表最多58得点へ",
        ],
        "tts_segments": [
            "エムバペ、歴史を塗り替えました！ フランスがセネガルを三対一で下し、初戦から主役がいきなり爆発です。",
            "前半はむしろセネガル。ニコラス・ジャクソンがポストを叩き、イスマイラ・サールにも大きな決定機がありました。",
            "流れを変えたのは後半のフランス。六十五分、オリーズの鋭いパスにエムバペが反応し、先制点を奪います。",
            "八十一分にはバルコラが追加点。終盤にエムバイェが一点を返しますが、その直後、エムバペが強烈なミドルで試合を決めました。",
            "これでエムバペはフランス代表通算五十八得点。ジルーを超えて、フランス歴代最多得点者です！",
        ],
        "upload_text": (
            "フランスがセネガルに3-1で勝利。\n\n"
            "前半はセネガルが決定機を作りましたが、後半にフランスが加速。\n"
            "65分にエムバペ、81分にバルコラ、94分にセネガルのエムバイェが返した直後、95分にエムバペが強烈な一撃で締めました。\n\n"
            "エムバペはフランス代表通算58得点。ジルーを超えて歴代最多得点者に。\n\n"
            "#フランス代表 #セネガル代表 #エムバペ #オリーズ #バルコラ #ワールドカップ #W杯 #試合分析 "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "姆巴佩改写法国历史！",
        "thumb": "姆巴佩双响破纪录",
        "cover_text": "姆巴佩双响破纪录",
        "cover_kicker": "法国3比1塞内加尔",
        "titles": ["上半场塞内加尔更危险", "第65分钟打破僵局", "巴尔科拉锁定优势", "最后还是姆巴佩"],
        "bodies": [
            "杰克逊击中门柱\n萨尔也错过机会",
            "奥利塞送出直塞\n姆巴佩打进法国第57球",
            "第81分钟 巴尔科拉扩大比分\n法国替补深度显现",
            "第94分钟姆巴耶扳回\n第95分钟姆巴佩远射终结",
        ],
        "tts_segments": [
            "姆巴佩改写法国历史！法国三比一击败塞内加尔，第一场就由头号球星点燃比赛。",
            "上半场其实是塞内加尔更有威胁。尼古拉斯·杰克逊击中门柱，伊斯梅拉·萨尔也错过绝佳机会。",
            "下半场法国开始提速。第六十五分钟，奥利塞送出穿透传球，姆巴佩完成破门。",
            "第八十一分钟，巴尔科拉再进一球。补时阶段姆巴耶为塞内加尔扳回，但马上，姆巴佩用一脚远射结束悬念。",
            "这场之后，姆巴佩法国队进球达到五十八个，超越吉鲁，成为法国队史射手王。",
        ],
        "upload_text": (
            "法国3-1击败塞内加尔。\n\n"
            "塞内加尔上半场制造了不少威胁，但法国下半场提速。\n"
            "第65分钟姆巴佩破门，第81分钟巴尔科拉扩大比分。第94分钟姆巴耶为塞内加尔追回一球，第95分钟姆巴佩远射锁定胜局。\n\n"
            "姆巴佩法国队进球达到58个，超越吉鲁成为队史射手王。\n\n"
            "#法国队 #塞内加尔队 #姆巴佩 #奥利塞 #巴尔科拉 #世界杯 #赛果解析 #足球战术 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "Mbappe makes French history!",
        "thumb": "MBAPPE BRACE, NEW RECORD",
        "cover_text": "MBAPPE BRACE, NEW RECORD",
        "cover_kicker": "FRANCE 3-1 SENEGAL",
        "titles": ["Senegal threatened first", "65': Mbappe breaks it open", "Barcola adds the second", "Mbappe seals history"],
        "bodies": [
            "Jackson hit the post\nSarr missed a huge chance",
            "Olise slices the line\nMbappe finishes for 57",
            "81': Barcola chips the second\nFrance's depth takes over",
            "94': Mbaye pulls one back\n95': Mbappe strikes again",
        ],
        "tts_segments": [
            "Mbappe has made French history! France beat Senegal three-one, and their captain turned the opener into his night.",
            "The first half belonged to Senegal's threat. Nicolas Jackson hit the post, and Ismaila Sarr missed a major chance before halftime.",
            "France changed the rhythm after the break. In the sixty-fifth minute, Michael Olise cut the line, and Mbappe finished for France's opener.",
            "Bradley Barcola made it two in the eighty-first. Senegal pulled one back through Ibrahim Mbaye, but Mbappe answered immediately with a long-range strike.",
            "That brace takes Mbappe to fifty-eight France goals. He passes Olivier Giroud and becomes France's all-time leading scorer.",
        ],
        "upload_text": (
            "France opened with a 3-1 win over Senegal.\n\n"
            "Senegal threatened in the first half, but France changed the game after the break.\n"
            "Kylian Mbappe scored in the 65th and 95th minutes, with Bradley Barcola adding the second. Ibrahim Mbaye pulled one back for Senegal in stoppage time.\n\n"
            "Mbappe now has 58 goals for France, passing Olivier Giroud as the country's all-time leading scorer.\n\n"
            "#France #Senegal #Mbappe #Olise #Barcola #WorldCup #MatchAnalysis #FootballTactics "
            + REQUIRED_HASHTAGS
        ),
    },
}


def bg():
    image = Image.new("RGB", (W, H), (3, 14, 22))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(3 + 8 * t), int(15 + 35 * t), int(24 + 22 * t)))
    draw.rectangle((0, 780, W, H), fill=(7, 61, 45))
    for x in range(-80, W + 120, 72):
        draw.line((x, 780, x - 112, H), fill=(70, 130, 92), width=2)
    for y in range(842, H, 82):
        draw.line((0, y, W, y), fill=(70, 130, 92), width=2)
    draw.arc((50, 850, W - 50, 1310), 180, 360, fill=(225, 238, 226), width=4)
    return image


def header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    day_font = base.fitted_font(draw, DAY, 120, 25, min_size=18, stroke=1)
    tw, _ = base.text_size(draw, DAY, day_font, stroke=1)
    draw.text((W - tw - 24, 20), DAY, font=day_font, fill=MATCH["accent"], stroke_width=1, stroke_fill="black")


def hero_photo(image, draw, box, label):
    x1, y1, x2, y2 = box
    photo = base.cover_image(ASSET_DIR / "kylian_mbappe_france_cc_by_sa.jpg", (x2 - x1, y2 - y1), focus_y=0.0)
    image.paste(photo, (x1, y1))
    shade = Image.new("RGBA", (x2 - x1, y2 - y1), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for y in range(y2 - y1):
        alpha = int(max(0, (y / (y2 - y1) - 0.58) / 0.42) * 210)
        sd.line((0, y, x2 - x1, y), fill=(0, 0, 0, alpha))
    image.paste(shade, (x1, y1), shade)
    draw.rounded_rectangle(box, radius=18, outline=MATCH["accent"], width=5)
    label_font = base.fitted_font(draw, label, x2 - x1 - 28, 34, min_size=24, stroke=3)
    tw, _ = base.text_size(draw, label, label_font, stroke=3)
    draw.text((x1 + (x2 - x1 - tw) / 2, y2 - 54), label, font=label_font, fill="white", stroke_width=3, stroke_fill="black")


def pitch(draw, box, mode):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=(17, 103, 61), outline=(235, 245, 235), width=4)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.line((cx, y1, cx, y2), fill=(235, 245, 235), width=2)
    draw.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), outline=(235, 245, 235), width=2)
    draw.rectangle((x1, cy - 74, x1 + 54, cy + 74), outline=(235, 245, 235), width=2)
    draw.rectangle((x2 - 54, cy - 74, x2, cy + 74), outline=(235, 245, 235), width=2)
    yellow, blue, red, green = MATCH["accent"], (55, 135, 230), (225, 45, 60), (20, 170, 96)

    def dot(p, color, r=12):
        x, y = p
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color, outline="white", width=2)

    if mode == "senegal":
        pts = [(x1 + 90, cy + 60), (cx - 8, cy + 5), (x2 - 72, cy - 28)]
        draw.line((*pts[0], *pts[1], *pts[2]), fill=green, width=7)
        for p in pts:
            dot(p, green)
        dot((x2 - 42, cy - 32), red)
        label = "SENEGAL FIRST-HALF THREAT"
    elif mode == "olise":
        pts = [(cx - 78, cy + 80), (cx + 15, cy + 5), (x2 - 60, cy - 62)]
        draw.line((*pts[0], *pts[1], *pts[2]), fill=yellow, width=8)
        for p in pts[:2]:
            dot(p, blue)
        dot(pts[-1], red)
        label = "OLISE PASS -> MBAPPE FINISH"
    elif mode == "barcola":
        pts = [(x1 + 95, cy + 40), (cx + 18, cy - 8), (x2 - 70, cy + 42)]
        draw.line((*pts[0], *pts[1], *pts[2]), fill="white", width=7)
        for p in pts:
            dot(p, blue)
        label = "BARCOLA RUN BEHIND"
    else:
        pts = [(x1 + 115, cy + 55), (cx + 12, cy + 5), (x2 - 64, cy - 42)]
        draw.line((*pts[0], *pts[1], *pts[2]), fill=yellow, width=8)
        dot(pts[0], blue)
        dot(pts[1], blue)
        dot(pts[2], red, 15)
        label = "95' MBAPPE LONG STRIKE"
    label_font = base.fitted_font(draw, label, x2 - x1 - 28, 21, min_size=13, stroke=2)
    tw, _ = base.text_size(draw, label, label_font, stroke=2)
    draw.text((x1 + (x2 - x1 - tw) / 2, y2 + 14), label, font=label_font, fill="white", stroke_width=2, stroke_fill="black")


def score_strip(draw, y=172):
    base.draw_panel(draw, (42, y, W - 42, y + 72), fill=(0, 0, 0), outline=MATCH["accent"], width=4, radius=14)
    font = base.fitted_font(draw, MATCH["score"], W - 100, 38, min_size=24, stroke=3)
    base.draw_center(draw, MATCH["score"], y + 15, font, fill="white", stroke=3)


def stat_cards(draw):
    stats = [("65'", "MBAPPE"), ("81'", "BARCOLA"), ("94'", "MBAYE"), ("95'", "MBAPPE")]
    positions = [(54, 310), (374, 310), (54, 552), (374, 552)]
    for (value, label), (x, y) in zip(stats, positions):
        base.draw_panel(draw, (x, y, x + 292, y + 185), fill=(0, 0, 0), outline=MATCH["accent"], width=4, radius=16)
        value_font = base.fitted_font(draw, value, 230, 56, min_size=36, stroke=4)
        tw, _ = base.text_size(draw, value, value_font, stroke=4)
        draw.text((x + (292 - tw) / 2, y + 36), value, font=value_font, fill=MATCH["accent"], stroke_width=4, stroke_fill="black")
        label_font = base.fitted_font(draw, label, 240, 25, min_size=17, stroke=2)
        tw, _ = base.text_size(draw, label, label_font, stroke=2)
        draw.text((x + (292 - tw) / 2, y + 125), label, font=label_font, fill="white", stroke_width=2, stroke_fill="black")


def bottom(draw, text):
    base.draw_panel(draw, (48, 922, W - 48, 1172), fill=(0, 0, 0), outline="white", width=3, radius=18)
    font = base.fitted_font(draw, text, 570, 33, min_size=22, stroke=3, spacing=12)
    base.draw_center(draw, text, 965, font, fill="white", stroke=3, spacing=12)


def frame_for(spec, scene_idx, progress):
    image = bg()
    draw = ImageDraw.Draw(image)
    header(draw, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 44, 54, min_size=34, stroke=5)
        base.draw_center(draw, spec["hook"], 104, hook_font, fill="white", stroke=5)
        score_strip(draw, y=182)
        hero_photo(image, draw, (72, 282, W - 72, 820), "KYLIAN MBAPPE")
        bottom(draw, spec["thumb"])
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 44, 44, min_size=27, stroke=4)
        base.draw_center(draw, title, 104, title_font, fill=MATCH["accent"], stroke=4)
        score_strip(draw, y=172)
        if scene_idx == 4:
            stat_cards(draw)
        else:
            modes = {1: "senegal", 2: "olise", 3: "barcola"}
            pitch(draw, (78, 292, W - 78, 826), modes.get(scene_idx, "mbappe"))
        bottom(draw, spec["bodies"][scene_idx - 1])

    credit = "Photo: Anton Zaitsev/soccer.ru, CC BY-SA 3.0 via Wikimedia Commons"
    credit_font = base.font(10)
    tw, _ = base.text_size(draw, credit, credit_font, stroke=1)
    draw.text((W - tw - 8, H - 20), credit, font=credit_font, fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 101 - pulse, W - 52 + pulse, 101 + pulse), fill=MATCH["accent"])
    return image


def make_video(lang, spec, durations):
    base.set_language_fonts(lang)
    cover_frame = make_growth_thumbnail(MATCH, spec, lang, ROOT, variant="primary")
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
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
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                if scene_idx == 0 and frame_idx < min(total, FPS):
                    frame = cover_frame.copy()
                else:
                    frame = frame_for(spec, scene_idx, progress)
                zoom = 1.0 + 0.008 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(frame.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    save_growth_thumbnails(MATCH, spec, lang, OUT_DIR, ROOT)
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
                f"- Guardian match report: {GUARDIAN_URL}",
                f"- AS USA live summary and goal times: {AS_URL}",
                f"- Mbappe image: {COMMONS_URL}",
                "",
                "Image license:",
                "- Kylian Mbappe France.jpg by Anton Zaitsev / soccer.ru, via Wikimedia Commons.",
                "- Licensed under CC BY-SA 3.0 and GFDL as stated on Wikimedia Commons.",
                "",
                "Verified figures used:",
                "- France 3-1 Senegal",
                "- Goals: Kylian Mbappe 65' and 95', Bradley Barcola 81', Ibrahim Mbaye 94'",
                "- Mbappe reached 58 France goals and became France men's all-time leading scorer",
                "- Mbappe reached 14 World Cup goals",
                "",
            ]
        ),
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing)


def main():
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
        validate_video_duration(sum(durations), f"france_senegal {lang} narration")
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
