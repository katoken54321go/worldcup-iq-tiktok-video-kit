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
from growth_thumbnail import save_growth_thumbnails
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_twentyfirst_post_fifa_report_ned_jpn"
OUT_DIR.mkdir(parents=True, exist_ok=True)
PDF_URL = "https://www.fifatrainingcentre.com/media/native/tournaments/fifa-world-cup/2026/PMSR-M11-NED-V-JPN.pdf"
PDF_PATH = ROOT / "work" / "match_assets" / "worldcup_iq_21_fifa_report" / "PMSR-M11-NED-V-JPN.pdf"

W, H, FPS = base.W, base.H, 24
NUMBER = "21"
DAY = "FIFA REPORT"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

MATCH = {
    "number": NUMBER,
    "output": OUT_DIR.name,
    "teams": ("NETHERLANDS", "JAPAN"),
    "score": "NETHERLANDS 2-2 JAPAN",
    "accent": (255, 218, 72),
    "day": DAY,
    "hero_name": "OFFICIAL REPORT",
    "cover_question": {
        "ja": "なぜ勝ち点1？",
        "zh": "日本为何拿到1分？",
        "en": "WHY DID JAPAN TAKE A POINT?",
    },
    "sources": [
        f"FIFA Training Centre Post Match Summary Report, Match 11, Netherlands v Japan: {PDF_URL}",
    ],
}

STATS = {
    "summary": [("54.9%", "NED possession"), ("37.4%", "JPN possession"), ("0.63", "NED xG"), ("0.34", "JPN xG")],
    "attacks": [("10(6)", "NED shots"), ("9(2)", "JPN shots"), ("88", "NED line breaks"), ("72", "JPN line breaks")],
    "defence": [("194", "NED pressures"), ("316", "JPN pressures"), ("33%", "NED low block"), ("50%", "JPN low block")],
    "physical": [("102.9km", "NED distance"), ("109.4km", "JPN distance"), ("49", "NED second balls"), ("50", "JPN second balls")],
    "movement": [("65", "Kamada offers"), ("29", "Kamada received"), ("17", "Maeda in behind"), ("1", "Right-side corner")],
}

VOICE_INSTRUCTIONS = {
    "ja": (
        base.BASE_INSTRUCTIONS
        + "FIFA公式マッチレポートを紹介する口調です。遠藤航の声まねなど特定人物の再現はしないでください。"
        + "オランダ、日本、鎌田、前田、伊東、小川は自然な日本語で丁寧に読んでください。"
    ),
    "zh": (
        "请用热情、有力量、清晰的中文男体育主持人口吻朗读。"
        "这是介绍FIFA官方赛后报告的短视频，节奏要有世界杯节目感，但不要过快。"
        "请清楚朗读荷兰、日本、镰田、前田、伊东和小川。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. "
        "This is a FIFA official post-match report explainer. Keep it under one minute, clear and not rushed."
    ),
}

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "FIFA公式レポートで見る日本の勝ち点1",
        "thumb": "公式数字で見る2-2",
        "cover_text": "公式数字で見る2-2",
        "cover_kicker": "FIFA公式レポート",
        "report_card_summary": "公式数字で見る\n日本の勝ち点1",
        "intro_body": "公式PDFを1分で要点整理\n数字で勝ち点1の理由を見る",
        "titles": [
            "まず、試合はオランダ優勢",
            "それでも日本は耐えた",
            "走力とセカンドボール",
            "右CKも公式数字で確認",
        ],
        "bodies": [
            "保持率54.9%対37.4%\nxGも0.63対0.34",
            "守備圧316回、ローブロック50%\n押し込まれても崩れ切らない",
            "総走行距離は日本109.4km\nセカンドボールも50回",
            "日本のCKは4本、そのうち右から1本\n同点劇の文脈が見える",
        ],
        "tts_segments": [
            "FIFA公式マッチレポートで見ると、日本の勝ち点一の価値がさらに見えてきます！",
            "まず数字上はオランダ優勢。保持率は五十四・九パーセント対三十七・四パーセント、エックスジーもオランダが上回りました。",
            "それでも日本は崩れ切らない。公式レポートでは、日本の守備圧は三百十六回。さらにローブロックは五十パーセントです。",
            "そして走った。総走行距離は日本が百九・四キロでオランダを上回り、セカンドボールも五十回。粘りを数字で証明しています。",
            "さらに日本のコーナーは四本で、右から一本。伊東純也の右コーナーから小川、鎌田へつながった同点劇も、公式数字の文脈で見えてきます！",
        ],
        "upload_text": (
            "FIFA公式のPost Match Summary Reportで、オランダ2-2日本を確認。\n\n"
            "保持率やxGではオランダ優勢でしたが、日本は守備圧316回、ローブロック50%、総走行距離109.4km。\n"
            "勝ち点1は偶然ではなく、耐える力と走力でつかんだ結果でした。\n\n"
            "日本のCKは4本。公式レポート上でも右からのCKは1本確認できます。\n\n"
            f"公式マッチレポートはこちら:\n{PDF_URL}\n\n"
            "#日本代表 #オランダ代表 #ワールドカップ #W杯 #FIFA公式 #試合分析 #戦術分析 "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "FIFA官方报告解读日本1分",
        "thumb": "官方数据看2比2",
        "cover_text": "官方数据看2比2",
        "cover_kicker": "FIFA官方报告",
        "report_card_summary": "用官方数据看\n日本拿到1分",
        "intro_body": "1分钟看FIFA官方PDF重点\n用数据理解日本的1分",
        "titles": ["先看局面，荷兰占优", "日本为什么没有崩", "跑动和第二落点", "右侧角球也能看到线索"],
        "bodies": [
            "控球率54.9%对37.4%\nxG也是荷兰更高",
            "日本防守压迫316次\n低位防守占比50%",
            "日本总跑动109.4公里\n第二落点50次",
            "日本4次角球，其中右侧1次\n扳平球有官方数据背景",
        ],
        "tts_segments": [
            "从FIFA官方赛后报告看，日本这个一分更有分量！",
            "先看比赛控制，荷兰确实占优。控球率五十四点九对三十七点四，预期进球也是荷兰更高。",
            "但日本没有被压垮。官方报告显示，日本防守压迫达到三百一十六次，低位防守阶段占到五十%。",
            "同时日本跑得更多。总跑动距离一百零九点四公里，第二落点五十次，这就是撑住比赛的基础。",
            "报告里日本有四次角球，其中右侧角球一次。伊东纯也右侧角球，小川争顶，镰田改变线路的扳平，也能放进这个数据脉络里看。",
        ],
        "upload_text": (
            "用FIFA官方Post Match Summary Report解读荷兰2-2日本。\n\n"
            "荷兰在控球率和xG上占优，但日本防守压迫316次，低位防守占比50%，总跑动109.4公里。\n"
            "这个1分不是偶然，而是防守耐心和跑动换来的结果。\n\n"
            f"FIFA官方比赛报告:\n{PDF_URL}\n\n"
            "#日本队 #荷兰队 #世界杯 #FIFA官方 #赛后报告 #足球战术 #比赛分析 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "FIFA report explains Japan's point",
        "thumb": "THE DATA BEHIND 2-2",
        "cover_text": "THE DATA BEHIND 2-2",
        "cover_kicker": "FIFA OFFICIAL REPORT",
        "report_card_summary": "Official numbers behind\nJapan's point",
        "intro_body": "A 1-minute FIFA report breakdown\nWhy Japan earned this point",
        "titles": ["Netherlands controlled more", "Japan survived through pressure", "Work rate kept them alive", "The right corner matters"],
        "bodies": [
            "54.9% vs 37.4% possession\nxG: 0.63 vs 0.34",
            "Japan applied 316 pressures\nLow block phase: 50%",
            "Japan covered 109.4 km\nSecond balls: 50",
            "Japan had four corners, one from the right\nA clue behind the late equalizer",
        ],
        "tts_segments": [
            "FIFA's official post-match report makes Japan's point look even more valuable.",
            "On control, the Netherlands led. Possession was fifty-four point nine to thirty-seven point four, and the Dutch also had the higher expected goals.",
            "But Japan did not collapse. The report lists three hundred and sixteen Japanese defensive pressures, and a fifty percent low-block phase.",
            "Japan also worked harder physically, covering one hundred and nine point four kilometers and contesting fifty second balls.",
            "And the set-play detail matters. Japan had four corners, with one from the right, the context for the Ito, Ogawa, Kamada equalizer.",
        ],
        "upload_text": (
            "FIFA's official Post Match Summary Report adds context to Netherlands 2-2 Japan.\n\n"
            "The Netherlands led possession and xG, but Japan produced 316 defensive pressures, spent 50% of out-of-possession time in a low block, and covered 109.4 km.\n"
            "This was a point earned through discipline and work rate.\n\n"
            f"Official FIFA match report:\n{PDF_URL}\n\n"
            "#Japan #Netherlands #WorldCup #FIFAReport #MatchAnalysis #FootballTactics "
            + REQUIRED_HASHTAGS
        ),
    },
}


def bg():
    image = Image.new("RGB", (W, H), (4, 16, 20))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(5 + 7 * t), int(19 + 33 * t), int(23 + 23 * t)))
    draw.rectangle((0, 786, W, H), fill=(8, 66, 45))
    for x in range(-80, W + 120, 72):
        draw.line((x, 786, x - 110, H), fill=(70, 128, 88), width=2)
    for y in range(846, H, 84):
        draw.line((0, y, W, y), fill=(70, 128, 88), width=2)
    draw.arc((50, 860, W - 50, 1320), 180, 360, fill=(225, 238, 226), width=4)
    return image


def header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    day_font = base.fitted_font(draw, DAY, 180, 24, min_size=17, stroke=1)
    tw, _ = base.text_size(draw, DAY, day_font, stroke=1)
    draw.text((W - tw - 24, 20), DAY, font=day_font, fill=(255, 218, 72), stroke_width=1, stroke_fill="black")


def stat_card(draw, x, y, value, label, accent=(255, 218, 72), w=292, h=176):
    base.draw_panel(draw, (x, y, x + w, y + h), fill=(0, 0, 0), outline=accent, width=4, radius=16)
    value_font = base.fitted_font(draw, value, w - 42, 54, min_size=32, stroke=4)
    tw, _ = base.text_size(draw, value, value_font, stroke=4)
    draw.text((x + (w - tw) / 2, y + 34), value, font=value_font, fill=accent, stroke_width=4, stroke_fill="black")
    label_font = base.fitted_font(draw, label.upper(), w - 38, 20, min_size=13, stroke=1)
    tw, _ = base.text_size(draw, label.upper(), label_font, stroke=1)
    draw.text((x + (w - tw) / 2, y + 118), label.upper(), font=label_font, fill="white", stroke_width=1, stroke_fill="black")


def draw_stat_grid(draw, key):
    stats = STATS[key]
    positions = [(54, 304), (374, 304), (54, 532), (374, 532)]
    for (value, label), (x, y) in zip(stats, positions):
        stat_card(draw, x, y, value, label)


def draw_report_cover(draw, spec):
    base.draw_panel(draw, (54, 220, W - 54, 815), fill=(244, 247, 248), outline=(255, 218, 72), width=5, radius=18)
    draw.text((84, 252), "FIFA TRAINING CENTRE", font=base.font(25), fill=(8, 28, 35))
    draw.text((84, 300), "POST MATCH SUMMARY REPORT", font=base.font(30), fill=(8, 28, 35))
    draw.line((84, 356, W - 84, 356), fill=(8, 28, 35), width=4)
    report_font = base.fitted_font(draw, "NETHERLANDS 2-2 JAPAN", W - 140, 48, min_size=31, stroke=0)
    base.draw_center(draw, "NETHERLANDS 2-2 JAPAN", 410, report_font, fill=(8, 28, 35), stroke=0)
    draw.text((84, 500), "Match 11 / Group F", font=base.font(30), fill=(8, 28, 35))
    draw.text((84, 552), "14 June 2026 / Dallas Stadium", font=base.font(25), fill=(8, 28, 35))
    draw.rectangle((84, 640, W - 84, 742), fill=(8, 28, 35))
    summary = spec.get("report_card_summary", "Official numbers behind\nJapan's point")
    summary_font = base.fitted_font(draw, summary, W - 180, 36, min_size=24, stroke=0, spacing=8)
    base.draw_center(draw, summary, 654, summary_font, fill=(255, 218, 72), stroke=0, spacing=8)


def draw_bottom(draw, text):
    base.draw_panel(draw, (50, 922, W - 50, 1172), fill=(0, 0, 0), outline="white", width=3, radius=18)
    body_font = base.fitted_font(draw, text, 565, 33, min_size=22, stroke=3, spacing=12)
    base.draw_center(draw, text, 965, body_font, fill="white", stroke=3, spacing=12)


def frame_for(spec, scene_idx, progress):
    image = bg()
    draw = ImageDraw.Draw(image)
    header(draw, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 44, 50, min_size=30, stroke=4)
        base.draw_center(draw, spec["hook"], 104, hook_font, fill="white", stroke=4)
        draw_report_cover(draw, spec)
        draw_bottom(draw, spec.get("intro_body", "A 1-minute FIFA report breakdown\nWhy Japan earned this point"))
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 44, 45, min_size=28, stroke=4)
        base.draw_center(draw, title, 104, title_font, fill=(255, 218, 72), stroke=4)
        if scene_idx == 1:
            draw_stat_grid(draw, "summary")
        elif scene_idx == 2:
            draw_stat_grid(draw, "defence")
        elif scene_idx == 3:
            draw_stat_grid(draw, "physical")
        else:
            draw_stat_grid(draw, "movement")
        draw_bottom(draw, spec["bodies"][scene_idx - 1])

    credit = "Source: FIFA Training Centre PMSR-M11-NED-V-JPN"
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
    cover_frame = None
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                if scene_idx == 0 and frame_idx < min(total, FPS):
                    if cover_frame is None:
                        cover_frame = save_growth_thumbnails(MATCH, spec, lang, OUT_DIR, ROOT)
                        cover_frame = Image.open(cover_frame).convert("RGB")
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
    if cover_frame is None:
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
                f"- FIFA Training Centre Post Match Summary Report: {PDF_URL}",
                f"- Local PDF copy: `{PDF_PATH}`",
                "",
                "Verified report figures used:",
                "- Score: Netherlands 2-2 Japan",
                "- Possession: Netherlands 54.9%, Japan 37.4%",
                "- xG: Netherlands 0.63, Japan 0.34",
                "- Attempts at goal: Netherlands 10 (6 on target), Japan 9 (2 on target)",
                "- Defensive pressures applied: Netherlands 194 (30 direct), Japan 316 (46 direct)",
                "- Out of possession low block phase: Netherlands 33%, Japan 50%",
                "- Total distance covered: Netherlands 102.9 km, Japan 109.4 km",
                "- Second balls: Netherlands 49, Japan 50",
                "- Japan corners: 4 total, 1 from right side, 3 from left side",
                "- Japan offering to receive: Daichi Kamada 65 offers, 29 received",
                "- Japan movement to receive: Daizen Maeda 17 in-behind movements",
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
        validate_video_duration(sum(durations), f"fifa_report_ned_jpn {lang} narration")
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
