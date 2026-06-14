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


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_seventh_post"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / "worldcup_iq_07"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

base.OUT_DIR = OUT_DIR
base.MATCH_ASSET_DIR = ASSET_DIR

W, H, FPS = base.W, base.H, base.FPS

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "カナダ、歴史的勝ち点！",
        "subtitle": "CANADA 1-1 BOSNIA",
        "scene_titles": [
            "21分 セットプレーで失点",
            "攻め続けた開催国",
            "78分 ラリンが歴史を変える",
            "カナダW杯史上 初の勝ち点",
        ],
        "scene_bodies": [
            "ルキッチがコーナーを頭で決める\nカナダは追う展開へ",
            "幅を使って押し込み続ける\nしかし最後の一手が遠かった",
            "プロミスのパス → ラリンが反転\n投入からわずか約2分で同点",
            "過去6試合はすべて敗戦\n7試合目でついに歴史的な1ポイント",
        ],
        "tts_segments": [
            "開催国カナダ、おめでとうございます！ ボスニア・ヘルツェゴビナと一対一で引き分け、男子ワールドカップ史上初めて勝ち点を獲得しました。",
            "試合は二十一分、ボスニアのヨヴォ・ルキッチがコーナーキックを頭で決めて先制。カナダはセットプレーの一発で、追いかける展開になります。",
            "それでもカナダはサイドに幅を作り、相手陣内へ押し込み続けました。ゴール前まで運びながら、最後のシュートとラストパスだけが届かない、苦しい時間が続きます。",
            "そして、ななじゅうはっぷん。プロミス・デイヴィッドのパスを受けたサイル・ラリンが、相手を背負いながら素早く反転し、同点ゴール。投入からおよそ二分で、国の歴史を変えました。",
            "カナダは千九百八十六年と二千二十二年の六試合をすべて敗れていました。七試合目でつかんだ、初めての勝ち点です。勝利ではなくても、これは確かな第一歩。開催国カナダ、本当におめでとうございます！",
        ],
        "instructions": base.BASE_INSTRUCTIONS + "姓名は、サイル・ラリン、プロミス・デイヴィッド、ヨヴォ・ルキッチと明瞭に発音してください。78分は必ず『ななじゅうはっぷん』と発音してください。歴史的な達成を祝福する温かさと熱量を両立してください。",
        "upload_text": (
            "開催国カナダが、ボスニア・ヘルツェゴビナと1-1で引き分けました。\n"
            "これはカナダ男子代表にとって、ワールドカップ史上初の勝ち点です。\n\n"
            "21分、ルキッチのヘディングで先制を許したカナダ。\n"
            "78分、途中出場のサイル・ラリンが、プロミス・デイヴィッドのパスから同点ゴール。\n"
            "投入から約2分で歴史を変えました。\n\n"
            "過去6試合はすべて敗戦。7試合目でつかんだ歴史的な1ポイント。\n"
            "開催国カナダ、おめでとうございます。\n\n"
            "#カナダ代表 #サイルラリン #ワールドカップ #W杯 #ボスニアヘルツェゴビナ #試合結果 #戦術解説 #サッカー解説 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "HISTORY FOR CANADA!",
        "subtitle": "CANADA 1-1 BOSNIA",
        "scene_titles": [
            "21': Punished from a corner",
            "The hosts kept pushing",
            "78': Larin changes history",
            "Canada's first World Cup point",
        ],
        "scene_bodies": [
            "Lukić attacks the delivery\nCanada are forced to chase",
            "Width and pressure in the final third\nBut the last action was missing",
            "Promise David pass → quick Larin turn\nEqualizer two minutes after coming on",
            "Six defeats in six previous matches\nA historic point in game number seven",
        ],
        "tts_segments": [
            "Congratulations, Canada! The co-hosts drew one one with Bosnia and Herzegovina and earned the first men's World Cup point in their history.",
            "Bosnia took the lead in the twenty-first minute. Jovo Lukić attacked a corner and powered in the header, forcing Canada to chase the match.",
            "Canada kept creating width and pushing Bosnia deeper. They reached dangerous areas again and again, but the final pass and finish would not arrive.",
            "Then came the seventy-eighth minute. Promise David found Cyle Larin, who received with a defender behind him, turned quickly, and fired home. Larin had entered the match only about two minutes earlier.",
            "Canada had lost all six of their previous World Cup matches across nineteen eighty-six and twenty twenty-two. In match number seven, they finally earned a point. It is not yet a victory, but it is a historic first step. Congratulations, Canada!",
        ],
        "instructions": base.BASE_INSTRUCTIONS + "英語として自然に読み、Cyle Larin、Promise David、Jovo Lukićを丁寧に発音してください。祝福する温かさとスポーツ番組らしい熱量を出してください。",
        "upload_text": (
            "Canada drew 1-1 with Bosnia and Herzegovina to earn the first men's World Cup point in their history.\n\n"
            "Jovo Lukić headed Bosnia in front from a corner in the 21st minute.\n"
            "Substitute Cyle Larin equalized in the 78th from Promise David's pass, only about two minutes after coming on.\n\n"
            "After six defeats in their first six World Cup matches, Canada made history in game number seven.\n"
            "Congratulations, Canada.\n\n"
            "#CanadaSoccer #CyleLarin #WorldCup #BosniaHerzegovina #MatchAnalysis #FootballTactics "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "加拿大创造历史！",
        "subtitle": "加拿大 1-1 波黑",
        "scene_titles": [
            "第21分钟 角球失分",
            "东道主持续施压",
            "第78分钟 拉林改写历史",
            "加拿大世界杯首个积分",
        ],
        "scene_bodies": [
            "卢基奇接角球头球破门\n加拿大被迫追赶比分",
            "利用宽度持续压到前场\n但最后一传和射门欠缺",
            "普罗米斯传球 → 拉林快速转身\n替补登场约2分钟后扳平",
            "此前6场世界杯全部失利\n第7场终于拿到历史性1分",
        ],
        "tts_segments": [
            "恭喜东道主加拿大！ 他们一比一战平波黑，拿到了加拿大男足世界杯历史上的第一个积分。",
            "第二十一分钟，波黑利用角球取得领先。约沃·卢基奇冲向落点，头球破门，加拿大不得不开始追赶比分。",
            "加拿大随后不断利用场地宽度，把对手压回禁区附近。他们多次进入危险区域，但最后一传和临门一脚始终差了一点。",
            "第七十八分钟，普罗米斯·戴维送出传球。赛尔·拉林背对防守接球，快速转身完成破门。他替补登场仅仅大约两分钟，就改写了加拿大足球的历史。",
            "加拿大在一九八六年和二零二二年的六场世界杯比赛中全部失利。第七场比赛，他们终于拿到了第一个积分。虽然还不是胜利，但这是历史性的第一步。恭喜加拿大！",
        ],
        "instructions": base.BASE_INSTRUCTIONS + "中国語ナレーションとして自然に読み、赛尔·拉林、普罗米斯·戴维、约沃·卢基奇の人名を丁寧に発音してください。祝福の気持ちを明るく表現してください。",
        "upload_text": (
            "东道主加拿大1-1战平波黑，拿到加拿大男足世界杯历史上的第一个积分。\n\n"
            "第21分钟，卢基奇接角球头球破门。\n"
            "第78分钟，替补登场的赛尔·拉林接普罗米斯·戴维传球扳平比分。\n"
            "他上场大约两分钟就改写了历史。\n\n"
            "此前6场世界杯全部失利，第7场终于拿到历史性1分。\n"
            "恭喜加拿大。\n\n"
            "#加拿大队 #赛尔拉林 #世界杯 #波黑队 #赛果解析 #足球战术 "
            + REQUIRED_HASHTAGS
        ),
    },
}


def draw_header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 21), spec["footer"], font=base.FONT_SMALL, fill=(255, 255, 255))
    draw.text((W - 112, 21), "DAY 7", font=base.FONT_SMALL, fill=(255, 225, 100))


def tactical_panel(draw, box, mode):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=16, fill=(17, 103, 62), outline=(240, 250, 240), width=4)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.line((cx, y1, cx, y2), fill=(225, 242, 227), width=2)
    draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline=(225, 242, 227), width=2)
    draw.rectangle((x1, cy - 90, x1 + 65, cy + 90), outline=(225, 242, 227), width=2)
    draw.rectangle((x2 - 65, cy - 90, x2, cy + 90), outline=(225, 242, 227), width=2)
    if mode == "corner":
        draw.arc((x1 - 8, y1 - 8, x1 + 45, y1 + 45), 0, 90, fill=(255, 225, 100), width=5)
        draw.line((x1 + 15, y1 + 17, x1 + 130, cy - 10), fill=(255, 225, 100), width=7)
        draw.polygon([(x1 + 130, cy - 10), (x1 + 105, cy - 22), (x1 + 112, cy + 4)], fill=(255, 225, 100))
        draw.ellipse((x1 + 112, cy - 28, x1 + 142, cy + 2), fill=(230, 70, 70), outline=(0, 0, 0), width=2)
    elif mode == "pressure":
        for px, py in [(x1 + 75, cy - 85), (x1 + 90, cy + 5), (x1 + 75, cy + 95), (cx + 30, cy)]:
            draw.ellipse((px - 13, py - 13, px + 13, py + 13), fill=(235, 55, 65), outline=(255, 255, 255), width=2)
        draw.line((x2 - 40, cy - 115, cx + 30, cy), fill=(255, 255, 255), width=6)
        draw.line((x2 - 40, cy + 115, cx + 30, cy), fill=(255, 255, 255), width=6)
    else:
        promise = (x2 - 75, cy + 80)
        larin = (cx - 15, cy + 10)
        goal = (x1 + 20, cy)
        draw.ellipse((promise[0] - 14, promise[1] - 14, promise[0] + 14, promise[1] + 14), fill=(255, 225, 100), outline=(0, 0, 0), width=2)
        draw.ellipse((larin[0] - 16, larin[1] - 16, larin[0] + 16, larin[1] + 16), fill=(235, 55, 65), outline=(255, 255, 255), width=2)
        draw.line((promise[0], promise[1], larin[0], larin[1]), fill=(255, 255, 255), width=7)
        draw.arc((larin[0] - 45, larin[1] - 45, larin[0] + 45, larin[1] + 45), 190, 330, fill=(255, 225, 100), width=6)
        draw.line((larin[0] - 15, larin[1], goal[0], goal[1]), fill=(255, 225, 100), width=7)


def draw_text_in_box(draw, text, box, start_size=21, min_size=16, stroke=2):
    font = base.fitted_font(draw, text, box[2] - box[0] - 24, start_size, min_size=min_size, stroke=stroke)
    tw, th = base.text_size(draw, text, font, stroke=stroke)
    draw.text(
        (
            box[0] + (box[2] - box[0] - tw) / 2,
            box[1] + (box[3] - box[1] - th) / 2 - 2,
        ),
        text,
        font=font,
        fill=(255, 255, 255),
        stroke_width=stroke,
        stroke_fill=(0, 0, 0),
    )


def split_scene(draw, image, photo, label, mode, focus=0.12, show_tag=True):
    base.draw_player_photo(draw, image, photo, (35, 260, 340, 830), label, accent=(255, 225, 100), focus_y=focus)
    tactical_panel(draw, (380, 300, 685, 780), mode)
    if show_tag:
        tag = {"corner": "SET PIECE", "pressure": "WIDTH + PRESSURE", "equalizer": "PASS → TURN → SHOT"}[mode]
        tag_box = (392, 805, 673, 875)
        base.draw_panel(draw, tag_box, fill=(0, 0, 0), outline=(255, 225, 100), width=3, radius=12)
        draw_text_in_box(draw, tag, tag_box)


def frame_for(spec, scene_idx, progress):
    image = base.background()
    draw = ImageDraw.Draw(image)
    draw_header(draw, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 35, 58, min_size=36, stroke=5)
        base.draw_center(draw, spec["hook"], 105, hook_font, fill=(255, 255, 255), stroke=5)
        base.draw_center(draw, spec["subtitle"], 210, base.font(42), fill=(255, 225, 100), stroke=4)
        split_scene(draw, image, "cyle_larin.png", "CYLE LARIN", "equalizer", 0.08)
        base.draw_panel(draw, (85, 900, W - 85, 1065), fill=(0, 0, 0), outline=(235, 55, 65), width=5, radius=18)
        base.draw_center(draw, "FIRST WORLD CUP POINT\nIN CANADA HISTORY", 935, base.font(32), fill=(255, 255, 255), stroke=3)
    else:
        title = spec["scene_titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 40, 45, min_size=29, stroke=4)
        base.draw_center(draw, title, 105, title_font, fill=(255, 225, 100), stroke=4)
        if scene_idx == 1:
            split_scene(draw, image, "jovo_lukic.jpg", "JOVO LUKIĆ", "corner", 0.1)
        elif scene_idx == 2:
            split_scene(draw, image, "promise_david.jpg", "CANADA ATTACK", "pressure", 0.1)
        elif scene_idx == 3:
            split_scene(draw, image, "cyle_larin.png", "CYLE LARIN", "equalizer", 0.08)
        else:
            split_scene(draw, image, "cyle_larin.png", "HISTORY MADE", "equalizer", 0.08, show_tag=False)
            history_box = (392, 805, 673, 885)
            base.draw_panel(draw, history_box, fill=(0, 0, 0), outline=(235, 55, 65), width=4, radius=12)
            draw_text_in_box(draw, "0 POINTS → 1 POINT", history_box, start_size=22, min_size=17, stroke=2)
        body = spec["scene_bodies"][scene_idx - 1]
        base.draw_panel(draw, (50, 930, W - 50, 1175), fill=(0, 0, 0), outline=(255, 255, 255), width=3, radius=18)
        body_font = base.fitted_font(draw, body, W - 135, 33, min_size=24, stroke=3)
        base.draw_center(draw, body, 970, body_font, fill=(255, 255, 255), stroke=3, spacing=11)
    credit = "Photos: beIN SPORTS Türkiye CC BY 3.0 / Sidney.Cortez CC BY-SA 4.0 / Hatorcat CC0"
    credit_font = base.font(11)
    tw, _ = base.text_size(draw, credit, credit_font, stroke=1)
    draw.text((W - tw - 10, H - 22), credit, font=credit_font, fill=(230, 236, 234), stroke_width=1, stroke_fill=(0, 0, 0))
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 100 - pulse, W - 52 + pulse, 100 + pulse), fill=(255, 225, 100))
    return image


def make_video(lang, spec, durations):
    base.set_language_fonts(lang)
    temp = OUT_DIR / f"_{lang}_video_only.mp4"
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    first = None
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                frame = frame_for(spec, scene_idx, progress)
                zoom = 1.0 + 0.01 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                array = np.asarray(frame.crop((left, top, left + W, top + H)))
                if first is None:
                    first = Image.fromarray(array)
                writer.append_data(array)
    finally:
        writer.close()
    if first:
        first.save(OUT_DIR / f"worldcup_iq_07_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(spec, video, audio):
    output = OUT_DIR / f"worldcup_iq_07_{spec['suffix']}_openai_tts_synced.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest", "-movflags", "+faststart", str(output)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    return output


def write_support_files(timing):
    for lang, spec in LANG.items():
        (OUT_DIR / f"worldcup_iq_07_{spec['suffix']}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "# Upload Text Index\n\n"
        "- Japanese: `worldcup_iq_07_japanese_openai_tts_synced.mp4` / `worldcup_iq_07_japanese_upload_text.txt`\n"
        "- English: `worldcup_iq_07_english_openai_tts_synced.mp4` / `worldcup_iq_07_english_upload_text.txt`\n"
        "- Chinese: `worldcup_iq_07_chinese_openai_tts_synced.mp4` / `worldcup_iq_07_chinese_upload_text.txt`\n",
        encoding="utf-8",
    )
    timing_path = OUT_DIR / "sync_timing.json"
    if timing_path.exists():
        existing_timing = json.loads(timing_path.read_text(encoding="utf-8"))
        existing_timing.update(timing)
        timing = existing_timing
    timing_path.write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "sources.md").write_text(
        "# Sources\n\n"
        "- Match report: AP, Canada 1-1 Bosnia and Herzegovina, June 12, 2026.\n"
        "  https://apnews.com/article/c58d5a51d827dd0456fe56e65eca1518\n"
        "- Match report: The Guardian.\n"
        "  https://www.theguardian.com/football/2026/jun/12/canada-bosnia-herzegovina-world-cup-2026-group-b-match-report\n\n"
        "## Photos\n\n"
        "- Cyle Larin: beIN SPORTS Türkiye, CC BY 3.0.\n"
        "- Promise David: Sidney.Cortez, CC BY-SA 4.0.\n"
        "- Jovo Lukic: Hatorcat, CC0.\n",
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
        spec = LANG[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        durations = [duration + (0.18 if idx < 4 else 0.0) for idx, duration in enumerate(speech_durations)]
        video = make_video(lang, spec, durations)
        audio = base.concatenate_tts(lang, audio_paths)
        outputs.append(mux(spec, video, audio))
        start = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append({"scene": idx, "start_seconds": round(start, 2), "end_seconds": round(start + duration, 2), "duration_seconds": round(duration, 2), "narration": spec["tts_segments"][idx]})
            start += duration
        print(f"{lang} scene durations: {durations}")
    write_support_files(timing)
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
