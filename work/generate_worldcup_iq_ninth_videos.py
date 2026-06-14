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
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_ninth_post"
ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / "worldcup_iq_09"
OUT_DIR.mkdir(parents=True, exist_ok=True)
base.OUT_DIR = OUT_DIR
base.MATCH_ASSET_DIR = ASSET_DIR
W, H, FPS = base.W, base.H, base.FPS
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "王国を救った、個の力！",
        "subtitle": "BRAZIL 1-1 MOROCCO",
        "thumb": "ヴィニシウスが同点弾\nモロッコも強かった",
        "titles": ["21分 モロッコが先制", "32分 ヴィニシウス！", "18歳が中盤を支配", "両者が示した優勝候補の力"],
        "bodies": [
            "ブラヒムの縦パスをサイバリが完結\n背後への一撃でブラジルを崩す",
            "左から仕掛けて角度のない位置へ\n個の力で試合を振り出しに戻す",
            "ブアディを中心に中央で数的優位\nブラジルは前半 苦しい展開",
            "後半ブラジルは配置を修正\nモロッコも最後まで崩れない",
        ],
        "tts_segments": [
            "王国ブラジルを救った、ヴィニシウスの個の力です！モロッコとの注目対決は、一対一の引き分けとなりました。",
            "先制したのはモロッコ。二十一分、ブラヒム・ディアスの鋭い縦パスにイスマエル・サイバリが抜け出し、冷静なループシュートでゴールを奪います。",
            "しかし三十二分、ヴィニシウス・ジュニオールが反撃。左サイドから角度のない位置へ進入し、強烈な一撃。代表五十試合目で十点目を記録しました。",
            "試合を動かしたのはモロッコの中盤です。十八歳のアイユーブ・ブアディを中心に中央で優位を作り、ブラジルの攻撃を何度も止めました。",
            "後半、ブラジルは配置を修正して押し返しましたが、モロッコも最後まで崩れません。両チームが優勝候補の力を見せた一戦。次の試合も見逃せません！",
        ],
        "instructions": (
            "明るく熱量の高い日本人男性スポーツMC風で話してください。ワールドカップ特番の煽りナレーションのように、"
            "テンポよく期待感を作ってください。力強く聞き取りやすく、叫びすぎず早口になりすぎないでください。"
            "冒頭の一文は特に強く読んでください。選手名は、ヴィニシウス・ジュニオール、ブラヒム・ディアス、"
            "イスマエル・サイバリ、アイユーブ・ブアディ、と明瞭に発音してください。二十一分は、にじゅういっぷん、"
            "三十二分は、さんじゅうにふん、十八歳は、じゅうはっさい、と自然な日本語で読んでください。"
        ),
        "upload_text": (
            "ブラジル対モロッコは1-1の引き分け。\n\n"
            "21分、ブラヒム・ディアスの縦パスからイスマエル・サイバリが先制。\n"
            "32分にはヴィニシウス・ジュニオールが角度のない位置から同点ゴールを決めました。\n\n"
            "18歳のアイユーブ・ブアディを中心に中盤を支配したモロッコ。\n"
            "後半に配置を修正して押し返したブラジル。\n"
            "両チームが優勝候補の力を示した好ゲームです。\n\n"
            "#ブラジル代表 #モロッコ代表 #ヴィニシウス #サイバリ #ブラヒムディアス #ワールドカップ #W杯 #試合結果 #戦術解説 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "VINI RESCUES BRAZIL!",
        "subtitle": "BRAZIL 1-1 MOROCCO",
        "thumb": "VINICIUS FINDS THE EQUALIZER\nMOROCCO MAKE A STATEMENT",
        "titles": ["21': Morocco strike first", "32': Vinicius responds", "An 18-year-old controls midfield", "Two contenders share the points"],
        "bodies": [
            "Brahim Diaz splits the defense\nSaibari finishes with a calm lob",
            "Attack from the left, finish from a tight angle\nIndividual quality changes the match",
            "Bouaddi creates an advantage centrally\nBrazil struggle before halftime",
            "Brazil adjust after the break\nMorocco refuse to collapse",
        ],
        "tts_segments": [
            "Vinicius Junior rescued Brazil with a moment of individual brilliance! Their World Cup opener against Morocco finished one one.",
            "Morocco struck first in the twenty-first minute. Brahim Diaz split the defense with a superb vertical pass, and Ismael Saibari finished with a composed lob.",
            "Eleven minutes later, Vinicius answered. He attacked from the left and scored from a tight angle, recording his tenth Brazil goal in his fiftieth appearance.",
            "Morocco's midfield shaped the match. Eighteen-year-old Ayyoub Bouaddi helped create central superiority and repeatedly disrupted Brazil's rhythm.",
            "Brazil improved their structure after halftime, but Morocco never broke. Two genuine contenders shared the points, and both gave the rest of Group C a warning.",
        ],
        "instructions": (
            "Speak as an energetic, clear male World Cup sports host. Build excitement without shouting or rushing. Make the opening especially strong. "
            "Pronounce Vinicius Junior, Brahim Diaz, Ismael Saibari, and Ayyoub Bouaddi carefully."
        ),
        "upload_text": (
            "Brazil and Morocco shared the points in a compelling 1-1 draw.\n\n"
            "Ismael Saibari opened the scoring after a brilliant vertical pass from Brahim Diaz.\n"
            "Vinicius Junior equalized from a tight angle, scoring his 10th Brazil goal on his 50th appearance.\n\n"
            "Eighteen-year-old Ayyoub Bouaddi helped Morocco control midfield, while Brazil improved after the break.\n"
            "Two contenders. One point each. Group C is wide open.\n\n"
            "#Brazil #Morocco #ViniciusJunior #Saibari #BrahimDiaz #WorldCup #GroupC #MatchAnalysis #FootballTactics "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "维尼修斯拯救巴西！",
        "subtitle": "巴西 1-1 摩洛哥",
        "thumb": "维尼修斯扳平比分\n摩洛哥展现强大实力",
        "titles": ["第21分钟 摩洛哥领先", "第32分钟 维尼修斯回应", "18岁新星掌控中场", "两支强队各取一分"],
        "bodies": [
            "卜拉欣·迪亚斯送出直塞\n赛巴里冷静挑射破门",
            "从左路突破到小角度射门\n个人能力改变比赛",
            "布阿迪帮助球队控制中路\n巴西上半场陷入被动",
            "巴西下半场调整阵型\n摩洛哥始终保持稳定",
        ],
        "tts_segments": [
            "维尼修斯用一次精彩的个人表演，拯救了巴西队！巴西与摩洛哥的世界杯首战，最终一比一战平。",
            "第21分钟，摩洛哥率先进球。卜拉欣·迪亚斯送出精准直塞，伊斯梅尔·赛巴里冷静挑射破门。",
            "第32分钟，维尼修斯·儒尼奥尔从左路突破，在小角度完成强力射门。这是他代表巴西出战第50场时打入的第10球。",
            "摩洛哥的中场表现非常出色。18岁的阿尤布·布阿迪帮助球队在中路形成优势，多次打乱巴西的进攻节奏。",
            "下半场，巴西调整阵型并加强进攻，但摩洛哥始终没有崩溃。两支夺冠热门各取一分，C组的竞争已经全面升温！",
        ],
        "instructions": (
            "请用热情、清晰、有力量的男性世界杯体育主持人口吻朗读简体中文。节奏明快但不要喊叫或过快。"
            "第一句话要特别有冲击力。请清楚读出维尼修斯·儒尼奥尔、卜拉欣·迪亚斯、伊斯梅尔·赛巴里和阿尤布·布阿迪。"
        ),
        "upload_text": (
            "巴西与摩洛哥在世界杯首战中1-1战平。\n\n"
            "第21分钟，卜拉欣·迪亚斯送出精彩直塞，伊斯梅尔·赛巴里挑射破门。\n"
            "第32分钟，维尼修斯·儒尼奥尔从小角度扳平比分。\n\n"
            "18岁的阿尤布·布阿迪帮助摩洛哥控制中场，巴西则在下半场通过阵型调整加强进攻。\n"
            "两支夺冠热门各取一分，C组竞争全面升温。\n\n"
            "#巴西队 #摩洛哥队 #维尼修斯 #赛巴里 #世界杯 #C组 #比赛分析 #足球战术 "
            + REQUIRED_HASHTAGS
        ),
    },
}


def draw_header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    draw.text((W - 112, 20), "DAY 9", font=base.FONT_SMALL, fill=(255, 218, 72))


def tactical_panel(draw, box, mode):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=14, fill=(16, 100, 59), outline="white", width=4)
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    draw.line((cx, y1, cx, y2), fill=(226, 242, 228), width=2)
    draw.ellipse((cx - 39, cy - 39, cx + 39, cy + 39), outline=(226, 242, 228), width=2)
    draw.rectangle((x1, cy - 82, x1 + 58, cy + 82), outline=(226, 242, 228), width=2)
    draw.rectangle((x2 - 58, cy - 82, x2, cy + 82), outline=(226, 242, 228), width=2)
    red, yellow, blue = (218, 42, 58), (255, 220, 70), (45, 115, 215)
    if mode == "morocco":
        passer, runner, goal = (x2 - 70, cy + 110), (cx - 10, cy - 15), (x1 + 22, cy - 45)
        draw.ellipse((passer[0] - 14, passer[1] - 14, passer[0] + 14, passer[1] + 14), fill=red, outline="white", width=2)
        draw.ellipse((runner[0] - 15, runner[1] - 15, runner[0] + 15, runner[1] + 15), fill=red, outline="white", width=2)
        draw.line((passer[0], passer[1], runner[0], runner[1]), fill="white", width=7)
        draw.line((runner[0], runner[1], goal[0], goal[1]), fill=yellow, width=7)
    elif mode == "vini":
        start, finish = (x2 - 55, cy + 90), (x1 + 25, cy - 50)
        draw.ellipse((start[0] - 15, start[1] - 15, start[0] + 15, start[1] + 15), fill=yellow, outline="white", width=2)
        draw.arc((cx - 85, cy - 105, cx + 90, cy + 80), 15, 155, fill=yellow, width=7)
        draw.line((cx - 30, cy - 40, finish[0], finish[1]), fill="white", width=7)
        for px, py in [(cx + 25, cy), (cx - 30, cy + 65)]:
            draw.ellipse((px - 13, py - 13, px + 13, py + 13), fill=red, outline="white", width=2)
    else:
        for px, py in [(cx - 45, cy - 95), (cx + 35, cy), (cx - 45, cy + 95)]:
            draw.ellipse((px - 14, py - 14, px + 14, py + 14), fill=red, outline="white", width=2)
        for px, py in [(x1 + 55, cy - 80), (x1 + 60, cy + 15), (x1 + 60, cy + 105)]:
            draw.ellipse((px - 13, py - 13, px + 13, py + 13), fill=blue, outline="white", width=2)
        draw.polygon([(cx - 60, cy - 120), (cx + 80, cy), (cx - 60, cy + 120)], outline=yellow)


def split_scene(draw, image, photo, label, mode, focus_y=0.15):
    base.draw_player_photo(draw, image, photo, (34, 250, 340, 825), label, accent=(255, 220, 70), focus_y=focus_y)
    tactical_panel(draw, (380, 295, 685, 780), mode)
    tags = {"morocco": "VERTICAL PASS", "vini": "1v1 + FINISH", "midfield": "CENTRAL CONTROL"}
    box = (392, 805, 673, 875)
    base.draw_panel(draw, box, fill=(0, 0, 0), outline=(235, 55, 65), width=4, radius=12)
    font = base.fitted_font(draw, tags[mode], box[2] - box[0] - 24, 23, min_size=17, stroke=2)
    tw, th = base.text_size(draw, tags[mode], font, stroke=2)
    draw.text((box[0] + (box[2] - box[0] - tw) / 2, box[1] + (box[3] - box[1] - th) / 2 - 2),
              tags[mode], font=font, fill="white", stroke_width=2, stroke_fill="black")


def frame_for(spec, scene_idx, progress):
    image = base.background()
    draw = ImageDraw.Draw(image)
    draw_header(draw, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 45, 58, min_size=34, stroke=5)
        base.draw_center(draw, spec["hook"], 105, hook_font, fill="white", stroke=5)
        base.draw_center(draw, spec["subtitle"], 192, base.font(43), fill=(255, 220, 70), stroke=4)
        split_scene(draw, image, "vinicius_junior.jpg", "VINICIUS JR.", "vini", 0.12)
        base.draw_panel(draw, (60, 925, 660, 1115), fill=(0, 0, 0), outline=(235, 55, 65), width=5, radius=18)
        thumb_font = base.fitted_font(draw, spec["thumb"], 540, 32, min_size=24, stroke=3)
        base.draw_center(draw, spec["thumb"], 968, thumb_font, fill="white", stroke=3, spacing=13)
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 45, 44, min_size=27, stroke=4)
        base.draw_center(draw, title, 108, title_font, fill=(255, 220, 70), stroke=4)
        if scene_idx == 1:
            split_scene(draw, image, "ismael_saibari.jpg", "ISMAEL SAIBARI", "morocco", 0.1)
        elif scene_idx == 2:
            split_scene(draw, image, "vinicius_junior.jpg", "VINICIUS JR.", "vini", 0.12)
        elif scene_idx == 3:
            split_scene(draw, image, "ismael_saibari.jpg", "MOROCCO MIDFIELD", "midfield", 0.1)
        else:
            split_scene(draw, image, "vinicius_junior.jpg", "BRAZIL 1-1 MOROCCO", "midfield", 0.12)
        body = spec["bodies"][scene_idx - 1]
        base.draw_panel(draw, (50, 930, 670, 1175), fill=(0, 0, 0), outline="white", width=3, radius=18)
        body_font = base.fitted_font(draw, body, 560, 33, min_size=23, stroke=3)
        base.draw_center(draw, body, 970, body_font, fill="white", stroke=3, spacing=13)
    credit = "Photos: Hossein Zohrevand / Nawfel Ajari, CC BY-SA 4.0"
    credit_font = base.font(11)
    tw, _ = base.text_size(draw, credit, credit_font, stroke=1)
    draw.text((W - tw - 10, H - 21), credit, font=credit_font, fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 101 - pulse, W - 52 + pulse, 101 + pulse), fill=(255, 220, 70))
    return image


def make_video(lang, spec, durations):
    base.set_language_fonts(lang)
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1,
                                 output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    first = None
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                frame = frame_for(spec, scene_idx, progress)
                zoom = 1.0 + 0.008 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                array = np.asarray(frame.crop((left, top, left + W, top + H)))
                if first is None:
                    first = Image.fromarray(array)
                writer.append_data(array)
    finally:
        writer.close()
    first.save(OUT_DIR / f"worldcup_iq_09_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(spec, video, audio):
    output = OUT_DIR / f"worldcup_iq_09_{spec['suffix']}_openai_tts_synced.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a",
                    "-c", "copy", "-shortest", "-movflags", "+faststart", str(output)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    return output


def write_support_files(timing):
    for spec in LANG.values():
        (OUT_DIR / f"worldcup_iq_09_{spec['suffix']}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "# Upload Text Index\n\n"
        "- Japanese: `worldcup_iq_09_japanese_openai_tts_synced.mp4` / `worldcup_iq_09_japanese_upload_text.txt`\n"
        "- English: `worldcup_iq_09_english_openai_tts_synced.mp4` / `worldcup_iq_09_english_upload_text.txt`\n"
        "- Chinese: `worldcup_iq_09_chinese_openai_tts_synced.mp4` / `worldcup_iq_09_chinese_upload_text.txt`\n",
        encoding="utf-8",
    )
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "sources.md").write_text(
        "# Sources\n\n"
        "- Brazil 1-1 Morocco match report, The Guardian, June 14, 2026.\n"
        "  https://www.theguardian.com/football/2026/jun/14/brazil-morocco-world-cup-match-report\n"
        "- Live match chronology, The Guardian.\n"
        "  https://www.theguardian.com/football/live/2026/jun/13/brazil-v-morocco-world-cup-2026-live\n\n"
        "## Photos\n\n"
        "- Vinicius Junior: Hossein Zohrevand, CC BY-SA 4.0, Wikimedia Commons.\n"
        "  https://commons.wikimedia.org/wiki/File:Vinicius_Junior_WC2022.jpg\n"
        "- Ismael Saibari: Nawfel Ajari, CC BY-SA 4.0, Wikimedia Commons.\n"
        "  https://commons.wikimedia.org/wiki/File:Saibari.jpg\n",
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing)


def main():
    key = base.api_key()
    selected = sys.argv[1:] or list(LANG)
    timing, outputs = {}, []
    for lang in selected:
        spec = LANG[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        durations = [d + (0.18 if i < len(speech_durations) - 1 else 0.0) for i, d in enumerate(speech_durations)]
        total_duration = sum(durations)
        validate_video_duration(total_duration, f"{lang} narration")
        video = make_video(lang, spec, durations)
        audio = base.concatenate_tts(lang, audio_paths)
        outputs.append(mux(spec, video, audio))
        start = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append({
                "scene": idx, "start_seconds": round(start, 2),
                "end_seconds": round(start + duration, 2), "duration_seconds": round(duration, 2),
                "narration": spec["tts_segments"][idx],
            })
            start += duration
    write_support_files(timing)
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
