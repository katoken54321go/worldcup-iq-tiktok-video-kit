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
OUT_DIR = ROOT / "outputs" / "worldcup_iq_eighth_post"
ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / "worldcup_iq_08"
OUT_DIR.mkdir(parents=True, exist_ok=True)
base.OUT_DIR = OUT_DIR
base.MATCH_ASSET_DIR = ASSET_DIR

W, H, FPS = base.W, base.H, base.FPS
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "アメリカ、圧巻の4発！",
        "subtitle": "USA 4-1 PARAGUAY",
        "thumb_text": "前半だけで3ゴール\n開催国アメリカが快勝",
        "titles": [
            "前半だけで3ゴール",
            "バログンが2得点",
            "交代のレイナが締める",
            "開催3か国 すべてが勝ち点",
        ],
        "bodies": [
            "高い位置で奪い 一気に前へ\nマッケニーが流れをつかむ",
            "背後への加速と迷いのない決定力\nワールドカップ初戦で2ゴール",
            "後半に1点を返されても崩れない\n最後はレイナが4点目",
            "メキシコ 勝利　カナダ 引分け\nアメリカ 勝利",
        ],
        "tts_segments": [
            "開催国アメリカ、圧巻の四発です！パラグアイを四対一で破り、ワールドカップ初戦を最高の形でスタートしました。",
            "アメリカは立ち上がりから前へ出ます。高い位置でボールを奪い、迷わず縦へ。ウェストン・マッケニーのゴールで勢いに乗ると、前半だけで三点を奪いました。",
            "主役はフォラリン・バログン。相手最終ラインの背後を鋭く突き、ワールドカップ初出場で二得点。プリシッチとティルマンを中心にした速い攻撃が、パラグアイ守備を切り裂きました。",
            "後半に一点を返されても、アメリカは慌てません。最後は途中出場のジオ・レイナが四点目。攻め切る姿勢を最後まで貫きました。",
            "これで開催三か国は、すべて初戦で勝ち点を獲得。メキシコとアメリカは勝利、カナダは引き分けです。三つの開催国に、おめでとうございます！ワールドカップは、ここからさらに熱くなります！",
        ],
        "instructions": (
            "明るく熱量の高い日本人男性スポーツMC風で話してください。"
            "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
            "声は力強く聞き取りやすく、語尾に勢いを出してください。"
            "ただし叫びすぎず早口になりすぎず、解説内容が自然に伝わるようにしてください。"
            "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
            "選手名は、ウェストン・マッケニー、フォラリン・バログン、クリスチャン・プリシッチ、"
            "マリク・ティルマン、ジオ・レイナ、と明瞭に発音してください。四対一、三点、二得点も日本語で自然に読んでください。"
        ),
        "upload_text": (
            "開催国アメリカがパラグアイに4-1で快勝！\n\n"
            "前半だけで3ゴール。ウェストン・マッケニーが流れをつかみ、フォラリン・バログンはワールドカップ初出場で2得点。\n"
            "後半はパラグアイに1点を返されましたが、途中出場のジオ・レイナが4点目を決めました。\n\n"
            "開催3か国はすべて初戦で勝ち点を獲得。\n"
            "メキシコとアメリカは勝利、カナダは引き分けです。\n"
            "3つの開催国に、おめでとうございます！\n\n"
            "#アメリカ代表 #USMNT #バログン #マッケニー #レイナ #ワールドカップ #W杯 #パラグアイ代表 #試合結果 #戦術解説 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "FOUR-GOAL STATEMENT!",
        "subtitle": "USA 4-1 PARAGUAY",
        "thumb_text": "THREE GOALS BEFORE HALFTIME\nA FOUR-GOAL OPENING WIN",
        "titles": [
            "Three goals before halftime",
            "Balogun scores twice",
            "Reyna finishes the job",
            "Every host earns points",
        ],
        "bodies": [
            "Win it high and attack forward\nMcKennie starts the surge",
            "Explosive runs behind the back line\nTwo goals on his World Cup debut",
            "No panic after conceding\nThe substitute adds number four",
            "Mexico WIN  |  Canada DRAW\nUSA WIN",
        ],
        "tts_segments": [
            "The United States have arrived with a four-goal statement! The hosts beat Paraguay four to one and opened their World Cup in style.",
            "From the opening whistle, the U.S. pressed high and attacked forward immediately. Weston McKennie made the breakthrough, and the hosts struck three times before halftime.",
            "Folarin Balogun was the star. His explosive runs behind the defensive line produced two goals on his World Cup debut, while Christian Pulisic and Malik Tillman drove the attack.",
            "Paraguay pulled one back in the second half, but the U.S. never lost control. Substitute Gio Reyna added the fourth and completed a commanding opening victory.",
            "All three host nations earned points in their first match. Mexico and the United States won, while Canada drew. Congratulations to all three hosts. This World Cup is only getting hotter!",
        ],
        "instructions": (
            "Speak as an energetic, clear male sports host building World Cup excitement. Keep a strong pace without shouting or rushing. "
            "Make the opening line especially powerful. Pronounce Weston McKennie, Folarin Balogun, Christian Pulisic, Malik Tillman, and Gio Reyna clearly."
        ),
        "upload_text": (
            "The United States opened their World Cup with a commanding 4-1 win over Paraguay.\n\n"
            "Weston McKennie sparked a three-goal first half, Folarin Balogun scored twice on his World Cup debut, and substitute Gio Reyna added the fourth.\n\n"
            "All three host nations earned points in their opening match.\n"
            "Mexico and the USA won, while Canada drew.\n"
            "Congratulations to all three hosts!\n\n"
            "#USMNT #USA #FolarinBalogun #WestonMcKennie #GioReyna #WorldCup #Paraguay #MatchAnalysis #FootballTactics "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "美国队四球强势开局！",
        "subtitle": "美国 4-1 巴拉圭",
        "thumb_text": "上半场攻入三球\n东道主美国队强势取胜",
        "titles": [
            "上半场攻入三球",
            "巴洛贡梅开二度",
            "雷纳锁定胜局",
            "三个东道主全部拿分",
        ],
        "bodies": [
            "高位夺回球权后迅速向前\n麦肯尼打开胜利之门",
            "冲击防线身后 果断完成终结\n世界杯首秀攻入两球",
            "丢球后依然保持冷静\n替补登场打入第四球",
            "墨西哥 胜　加拿大 平\n美国 胜",
        ],
        "tts_segments": [
            "东道主美国队，用四个进球强势亮相！他们四比一击败巴拉圭，取得世界杯开门红。",
            "比赛开始后，美国队立即展开高位压迫，夺回球权后快速向前。韦斯顿·麦肯尼率先破门，球队在上半场就攻入三球。",
            "福拉林·巴洛贡成为全场焦点。他不断冲击防线身后，在世界杯首秀中梅开二度。普利西奇和马利克·蒂尔曼带动的快速进攻，让巴拉圭难以招架。",
            "巴拉圭在下半场扳回一球，但美国队没有慌乱。替补登场的吉奥·雷纳攻入第四球，为这场大胜画上句号。",
            "至此，三个东道主都在首场比赛中拿到积分。墨西哥和美国获胜，加拿大战平。祝贺三个东道主！世界杯的热度，还在继续上升！",
        ],
        "instructions": (
            "请用充满热情、清晰有力的男性体育主持人口吻朗读简体中文。节奏明快但不要喊叫或过快。"
            "第一句话要特别有冲击力。请清楚读出韦斯顿·麦肯尼、福拉林·巴洛贡、普利西奇、马利克·蒂尔曼和吉奥·雷纳。"
        ),
        "upload_text": (
            "东道主美国队4-1大胜巴拉圭，取得世界杯开门红！\n\n"
            "韦斯顿·麦肯尼打开胜利之门，福拉林·巴洛贡在世界杯首秀中梅开二度，替补登场的吉奥·雷纳攻入第四球。\n\n"
            "三个东道主都在首场比赛中拿到积分。\n"
            "墨西哥和美国获胜，加拿大战平。\n"
            "祝贺三个东道主！\n\n"
            "#美国队 #巴洛贡 #麦肯尼 #雷纳 #世界杯 #巴拉圭队 #比赛分析 #足球战术 "
            + REQUIRED_HASHTAGS
        ),
    },
}


def header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    draw.text((W - 112, 20), "DAY 8", font=base.FONT_SMALL, fill=(255, 220, 70))


def field(draw, box, mode):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=14, fill=(18, 102, 61), outline="white", width=4)
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    draw.line((cx, y1, cx, y2), fill=(225, 240, 228), width=2)
    draw.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), outline=(225, 240, 228), width=2)
    draw.rectangle((x1, cy - 80, x1 + 58, cy + 80), outline=(225, 240, 228), width=2)
    draw.rectangle((x2 - 58, cy - 80, x2, cy + 80), outline=(225, 240, 228), width=2)
    red = (218, 45, 60)
    blue = (65, 130, 230)
    yellow = (255, 220, 70)
    if mode == "press":
        for px, py in [(x1 + 75, cy - 90), (x1 + 75, cy), (x1 + 75, cy + 90)]:
            draw.ellipse((px - 12, py - 12, px + 12, py + 12), fill=blue, outline="white", width=2)
        for px, py in [(cx + 45, cy - 90), (cx + 20, cy), (cx + 45, cy + 90)]:
            draw.ellipse((px - 13, py - 13, px + 13, py + 13), fill=red, outline="white", width=2)
            draw.line((px, py, px - 50, py), fill=yellow, width=5)
    else:
        runner = (x2 - 70, cy + 95)
        passer = (cx + 40, cy - 30)
        finish = (x1 + 25, cy - 30)
        draw.ellipse((passer[0] - 14, passer[1] - 14, passer[0] + 14, passer[1] + 14), fill=red, outline="white", width=2)
        draw.ellipse((runner[0] - 14, runner[1] - 14, runner[0] + 14, runner[1] + 14), fill=red, outline="white", width=2)
        draw.line((passer[0], passer[1], runner[0], runner[1]), fill="white", width=6)
        draw.line((runner[0], runner[1], finish[0], finish[1]), fill=yellow, width=7)
        draw.polygon([(finish[0], finish[1]), (finish[0] + 25, finish[1] - 12), (finish[0] + 22, finish[1] + 13)], fill=yellow)


def split(draw, image, photo, label, mode, focus_y=0.18):
    base.draw_player_photo(draw, image, photo, (34, 250, 340, 825), label, accent=(255, 220, 70), focus_y=focus_y)
    field(draw, (380, 295, 685, 780), mode)
    tag_box = (392, 805, 673, 875)
    base.draw_panel(draw, tag_box, fill=(0, 0, 0), outline=(235, 55, 65), width=4, radius=12)
    tag = "HIGH PRESS" if mode == "press" else "RUN BEHIND"
    font = base.fitted_font(draw, tag, tag_box[2] - tag_box[0] - 24, 24, min_size=18, stroke=2)
    tw, th = base.text_size(draw, tag, font, stroke=2)
    draw.text((tag_box[0] + (tag_box[2] - tag_box[0] - tw) / 2, tag_box[1] + (tag_box[3] - tag_box[1] - th) / 2 - 2),
              tag, font=font, fill="white", stroke_width=2, stroke_fill="black")


def hosts_panel(draw):
    rows = [
        ("MEXICO", "2-0", "WIN", (42, 145, 75)),
        ("CANADA", "1-1", "DRAW", (210, 55, 65)),
        ("USA", "4-1", "WIN", (48, 92, 180)),
    ]
    for idx, (country, score, result, color) in enumerate(rows):
        y = 300 + idx * 155
        draw.rounded_rectangle((65, y, 655, y + 118), radius=12, fill=(5, 8, 10), outline=color, width=5)
        draw.ellipse((86, y + 29, 144, y + 87), fill=color, outline="white", width=2)
        draw.text((166, y + 24), country, font=base.font(34), fill="white")
        draw.text((390, y + 24), score, font=base.font(34), fill=(255, 220, 70))
        draw.text((520, y + 29), result, font=base.font(25), fill="white")


def frame_for(spec, scene_idx, progress):
    image = base.background()
    draw = ImageDraw.Draw(image)
    header(draw, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 45, 58, min_size=34, stroke=5)
        base.draw_center(draw, spec["hook"], 105, hook_font, fill="white", stroke=5)
        base.draw_center(draw, spec["subtitle"], 190, base.font(45), fill=(255, 220, 70), stroke=4)
        split(draw, image, "folarin_balogun.jpg", "BALOGUN ×2", "run", 0.12)
        base.draw_panel(draw, (60, 925, 660, 1115), fill=(0, 0, 0), outline=(235, 55, 65), width=5, radius=18)
        thumb_font = base.fitted_font(draw, spec["thumb_text"], 540, 31, min_size=24, stroke=3)
        base.draw_center(draw, spec["thumb_text"], 962, thumb_font, fill="white", stroke=3, spacing=12)
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 45, 45, min_size=28, stroke=4)
        base.draw_center(draw, title, 108, title_font, fill=(255, 220, 70), stroke=4)
        if scene_idx == 1:
            split(draw, image, "weston_mckennie.jpg", "WESTON McKENNIE", "press", 0.14)
        elif scene_idx == 2:
            split(draw, image, "folarin_balogun.jpg", "FOLARIN BALOGUN", "run", 0.12)
        elif scene_idx == 3:
            split(draw, image, "gio_reyna.jpg", "GIO REYNA", "run", 0.14)
        else:
            hosts_panel(draw)
        body = spec["bodies"][scene_idx - 1]
        base.draw_panel(draw, (50, 930, 670, 1175), fill=(0, 0, 0), outline="white", width=3, radius=18)
        body_font = base.fitted_font(draw, body, 560, 34, min_size=23, stroke=3)
        base.draw_center(draw, body, 970, body_font, fill="white", stroke=3, spacing=13)
    credit = "Photos: Bryan Berlin CC BY-SA 4.0 / Jamie Smed CC BY 2.0"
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
    first.save(OUT_DIR / f"worldcup_iq_08_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(spec, video, audio):
    output = OUT_DIR / f"worldcup_iq_08_{spec['suffix']}_openai_tts_synced.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a",
                    "-c", "copy", "-shortest", "-movflags", "+faststart", str(output)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    return output


def support_files(timing):
    for spec in LANG.values():
        (OUT_DIR / f"worldcup_iq_08_{spec['suffix']}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "# Upload Text Index\n\n"
        "- Japanese: `worldcup_iq_08_japanese_openai_tts_synced.mp4` / `worldcup_iq_08_japanese_upload_text.txt`\n"
        "- English: `worldcup_iq_08_english_openai_tts_synced.mp4` / `worldcup_iq_08_english_upload_text.txt`\n"
        "- Chinese: `worldcup_iq_08_chinese_openai_tts_synced.mp4` / `worldcup_iq_08_chinese_upload_text.txt`\n",
        encoding="utf-8",
    )
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "sources.md").write_text(
        "# Sources\n\n"
        "- USA 4-1 Paraguay match report, The Guardian, June 12, 2026.\n"
        "  https://www.theguardian.com/football/2026/jun/12/usa-paraguay-world-cup-2026-group-d-match-report\n"
        "- Mexico 2-0 South Africa match report, The Guardian, June 11, 2026.\n"
        "  https://www.theguardian.com/football/2026/jun/11/mexico-south-africa-world-cup-2026\n"
        "- Canada 1-1 Bosnia and Herzegovina match report, The Guardian, June 12, 2026.\n"
        "  https://www.theguardian.com/football/2026/jun/12/canada-bosnia-herzegovina-world-cup-2026-group-b-match-report\n\n"
        "## Photos\n\n"
        "- Folarin Balogun: Bryan Berlin, CC BY-SA 4.0, Wikimedia Commons.\n"
        "  https://commons.wikimedia.org/wiki/File:Folarin_Balogun_USMNT_v_Belgium_Mar_28_2026-69.jpg\n"
        "- Weston McKennie: Jamie Smed, CC BY 2.0, Wikimedia Commons.\n"
        "  https://commons.wikimedia.org/wiki/File:Weston_McKennie_on_June_9,_2019.jpg\n"
        "- Gio Reyna: Bryan Berlin, CC BY-SA 4.0, Wikimedia Commons.\n"
        "  https://commons.wikimedia.org/wiki/File:Gio_Reyna_USMNT_v_Belgium_Mar_28_2026-60.jpg\n",
        encoding="utf-8",
    )
    write_upload_workflow_files(OUT_DIR, timing=timing)


def main():
    key = base.api_key()
    selected = sys.argv[1:] or list(LANG)
    timing = {}
    outputs = []
    for lang in selected:
        spec = LANG[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        durations = [duration + (0.18 if idx < len(speech_durations) - 1 else 0.0)
                     for idx, duration in enumerate(speech_durations)]
        video = make_video(lang, spec, durations)
        audio = base.concatenate_tts(lang, audio_paths)
        outputs.append(mux(spec, video, audio))
        start = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append({
                "scene": idx,
                "start_seconds": round(start, 2),
                "end_seconds": round(start + duration, 2),
                "duration_seconds": round(duration, 2),
                "narration": spec["tts_segments"][idx],
            })
            start += duration
    support_files(timing)
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
