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
OUT_DIR = ROOT / "outputs" / "worldcup_iq_sixth_post"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / "worldcup_iq_06"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

base.OUT_DIR = OUT_DIR
base.MATCH_ASSET_DIR = ASSET_DIR

W, H, FPS = base.W, base.H, base.FPS

LANG = {
    "ja": {
        "suffix": "japanese",
        "footer": "W杯サッカーIQラボ",
        "hook": "緊急速報\n遠藤航、W杯離脱",
        "subtitle": "代表引退を表明",
        "scene_titles": [
            "ありがとう、キャプテン",
            "遠藤が残した言葉",
            "緊急招集 町野修斗",
            "町野が持ち込む新しい力",
        ],
        "scene_bodies": [
            "球際・回収・カバー\nそしてチームを束ねる責任感",
            "後悔はありません\nこのチームを誇りに思う",
            "185cm / 日本代表14試合5得点\n前回W杯も追加招集を経験",
            "遠藤と同じ役割ではない\n前線の強さと得点力で勝利へ",
        ],
        "tts_segments": [
            "緊急速報です。日本代表キャプテン、遠藤航が怪我によりワールドカップのメンバーから離脱。そして今回の活動をもって、日本代表を引退すると表明しました。",
            "残念でなりません。遠藤は球際で戦い、こぼれ球を回収し、危険な場所を埋め続けました。それ以上に、苦しい時ほど仲間を前へ向かせた、日本のキャプテンでした。",
            "本人は、できることは全てやったので後悔はない、このチームを誇りに思うと伝えています。そして日本がワールドカップで優勝する瞬間は必ず来ると、仲間へ夢を託しました。",
            "その中で緊急招集されたのが、町野修斗です。読み方は、まちの、しゅうと。身長百八十五センチのフォワードで、日本代表十四試合五得点。前回のワールドカップでも追加招集を経験しています。",
            "町野に遠藤と同じ仕事を求めるのではありません。リーダーの穴はチーム全員で埋める。そして町野は、ゴール前の強さ、空中戦、シュートで新しい力を加える。遠藤への感謝を胸に、町野修斗と日本代表を全力で応援しましょう。",
        ],
        "instructions": base.BASE_INSTRUCTIONS + "姓名は、遠藤航を『えんどう わたる』、町野修斗を『まちの しゅうと』と正確に発音してください。敬意と残念さを込めつつ、町野への期待は力強く読んでください。",
        "upload_text": (
            "日本代表キャプテン、遠藤航がW杯メンバーから離脱し、今回の活動をもって代表を引退すると表明しました。\n\n"
            "球際、回収、カバー、そしてチームを前へ進める責任感。\n"
            "日本代表に残した功績へ、心から感謝します。\n\n"
            "緊急招集は町野修斗。\n"
            "185cmのFWで、日本代表14試合5得点。前回2022年大会でも追加招集を経験しました。\n"
            "遠藤と同じ役割ではなく、ゴール前の強さと得点力で新しい力を加えてほしい。\n\n"
            "#遠藤航 #町野修斗 #サッカー日本代表 #日本代表 #SAMURAIBLUE #ワールドカップ #W杯 #緊急招集 #代表引退 #サッカー解説 "
            + REQUIRED_HASHTAGS
        ),
    },
    "en": {
        "suffix": "english",
        "footer": "World Cup IQ Lab",
        "hook": "BREAKING\nWATARU ENDO OUT",
        "subtitle": "Japan captain announces retirement",
        "scene_titles": [
            "Thank you, Captain",
            "Endo's message",
            "Emergency call-up: Shuto Machino",
            "A different weapon for Japan",
        ],
        "scene_bodies": [
            "Duels, recoveries, cover\nand leadership under pressure",
            "No regrets\nProud of this team",
            "185 cm / 14 caps / 5 goals\nAlso called in during the 2022 World Cup",
            "He cannot replace Endo's role\nHe adds presence and finishing up front",
        ],
        "tts_segments": [
            "Breaking news. Japan captain Wataru Endo has withdrawn from the World Cup squad because of injury. He has also announced that this national team camp will be his last.",
            "This is a painful loss. Endo fought for every duel, recovered loose balls, covered danger, and kept Japan moving forward. More than a midfielder, he was the captain who gave the team courage under pressure.",
            "Endo says he did everything he could and has no regrets. He is proud of this team, and he believes the day Japan wins the World Cup will come. He leaves that dream with his teammates.",
            "Japan have called up Shuto Machino. The six-foot-one striker has five goals in fourteen international appearances and was also added to Japan's squad during the 2022 World Cup.",
            "Machino is not a direct replacement for Endo. The whole team must share the leadership gap. Machino's job is different: bring strength in the box, aerial presence, link play, and finishing. Thank you, Captain Endo. Now we stand behind Shuto Machino and Japan.",
        ],
        "instructions": base.BASE_INSTRUCTIONS + "英語として自然に読み、Wataru Endo と Shuto Machino の日本語名に近い発音を丁寧にしてください。前半は敬意を込め、後半は期待感を強めてください。",
        "upload_text": (
            "Japan captain Wataru Endo has withdrawn from the World Cup squad because of injury and announced his international retirement.\n\n"
            "His duels, recoveries, cover and leadership shaped this Japan team. Thank you, Captain.\n\n"
            "Emergency call-up Shuto Machino is a 185 cm striker with 5 goals in 14 Japan appearances.\n"
            "He will not replace Endo's role directly. He brings a different weapon: presence and finishing in the penalty area.\n\n"
            "#WataruEndo #ShutoMachino #JapanFootball #SamuraiBlue #WorldCup #BreakingNews #FootballAnalysis "
            + REQUIRED_HASHTAGS
        ),
    },
    "zh": {
        "suffix": "chinese",
        "footer": "世界杯足球IQ实验室",
        "hook": "紧急消息\n远藤航退出世界杯",
        "subtitle": "日本队长宣布退出国家队",
        "scene_titles": [
            "谢谢你，队长",
            "远藤航留下的话",
            "紧急征召 町野修斗",
            "町野带来的新力量",
        ],
        "scene_bodies": [
            "对抗、抢回球权、补位\n还有逆境中的领导力",
            "我没有遗憾\n我为这支球队感到骄傲",
            "身高185厘米 / 14场5球\n2022年世界杯也曾递补入选",
            "他不是远藤的同位置替代者\n而是为锋线增加力量和得分",
        ],
        "tts_segments": [
            "紧急消息。日本队长远藤航因为受伤退出世界杯名单。他同时宣布，本次国家队活动将是自己最后一次为日本队效力。",
            "这无疑是令人遗憾的消息。远藤航在对抗中战斗，抢回球权，填补危险区域，也总能在困难时刻带领队友向前。他不仅是中场核心，更是日本队真正的队长。",
            "远藤航表示，自己已经做完了所有能做的事，所以没有遗憾。他为这支球队感到骄傲，也相信日本队夺得世界杯冠军的那一天一定会到来。",
            "日本队紧急征召了町野修斗。日语读音是，马奇诺，修托。他身高一百八十五厘米，代表日本出场十四次，打进五球。二零二二年世界杯时，他也曾递补入选。",
            "町野并不是远藤航同位置的替代者。队长留下的空缺，需要全队一起填补。町野的任务，是用禁区内的力量、头球、配合和射门，为球队增加新的武器。感谢远藤队长，现在让我们支持町野修斗和日本队。",
        ],
        "instructions": base.BASE_INSTRUCTIONS + "中国語ナレーションとして簡体字中国語を自然に読み、遠藤航と町野修斗の人名を丁寧に発音してください。前半は敬意、後半は期待感を表現してください。",
        "upload_text": (
            "日本队长远藤航因伤退出世界杯名单，并宣布退出国家队。\n\n"
            "他的对抗、抢回球权、补位和领导力，塑造了现在的日本队。\n"
            "谢谢你，队长。\n\n"
            "日本队紧急征召町野修斗。\n"
            "他身高185厘米，代表日本出场14次打进5球，也曾在2022年世界杯递补入选。\n"
            "他不是远藤的同位置替代者，而是为锋线增加力量和得分能力。\n\n"
            "#远藤航 #町野修斗 #日本队 #日本足球 #世界杯 #紧急征召 #足球分析 "
            + REQUIRED_HASHTAGS
        ),
    },
}


def fitted(draw, text, width, start, minimum=26, stroke=4):
    return base.fitted_font(draw, text, width, start, min_size=minimum, stroke=stroke)


def draw_credit(draw):
    text = "Machino: Lanthan2003 / CC BY-SA 4.0"
    fnt = base.font(14)
    tw, _ = base.text_size(draw, text, fnt, stroke=1)
    draw.text((W - tw - 12, H - 25), text, font=fnt, fill=(230, 236, 234), stroke_width=1, stroke_fill=(0, 0, 0))


def draw_header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 21), spec["footer"], font=base.FONT_SMALL, fill=(255, 255, 255))
    draw.text((W - 112, 21), "DAY 6", font=base.FONT_SMALL, fill=(255, 221, 92))


def draw_announcement(draw, image):
    shot = base.cover_image(ASSET_DIR / "endo_announcement.png", (610, 650), focus_y=0.25)
    image.paste(shot, (55, 250))
    draw.rounded_rectangle((55, 250, 665, 900), radius=16, outline=(255, 255, 255), width=4)


def draw_strengths(draw):
    items = [
        ("185cm", "BOX PRESENCE"),
        ("5", "JAPAN GOALS"),
        ("11", "BUNDESLIGA GOALS\n2024-25"),
        ("2022", "LATE CALL-UP\nEXPERIENCE"),
    ]
    positions = [(48, 300), (370, 300), (48, 575), (370, 575)]
    for (value, label), (x, y) in zip(items, positions):
        base.draw_panel(draw, (x, y, x + 302, y + 225), fill=(1, 11, 18), outline=(120, 194, 255), width=4, radius=18)
        value_font = base.font(52 if len(value) <= 4 else 42)
        tw, _ = base.text_size(draw, value, value_font, stroke=3)
        draw.text((x + (302 - tw) / 2, y + 38), value, font=value_font, fill=(255, 221, 92), stroke_width=3, stroke_fill=(0, 0, 0))
        label_font = base.font(19)
        tw, _ = base.text_size(draw, label, label_font, stroke=1, spacing=5)
        draw.multiline_text((x + (302 - tw) / 2, y + 145), label, font=label_font, fill=(255, 255, 255), align="center", spacing=5, stroke_width=1, stroke_fill=(0, 0, 0))


def frame_for(spec, scene_idx, progress):
    image = base.background()
    draw = ImageDraw.Draw(image)
    draw_header(draw, spec)
    if scene_idx == 0:
        hook_font = fitted(draw, spec["hook"], W - 40, 58, 38, 5)
        subtitle_font = fitted(draw, spec["subtitle"], W - 60, 40, 28, 4)
        base.draw_center(draw, spec["hook"], 100, hook_font, fill=(255, 255, 255), stroke=5)
        base.draw_center(draw, spec["subtitle"], 250, subtitle_font, fill=(255, 95, 95), stroke=4)
        base.draw_player_photo(draw, image, "wataru_endo.jpg", (38, 360, 340, 830), "WATARU ENDO", accent=(255, 255, 255), focus_y=0.08)
        base.draw_player_photo(draw, image, "shuto_machino.jpg", (380, 360, 682, 830), "SHUTO MACHINO", accent=(255, 221, 92), focus_y=0.08)
        base.draw_panel(draw, (82, 875, W - 82, 1040), fill=(0, 0, 0), outline=(255, 221, 92), width=5, radius=18)
        base.draw_center(draw, "THANK YOU, CAPTAIN\nA NEW CALL-UP ARRIVES", 908, base.font(32), fill=(255, 255, 255), stroke=3)
    else:
        title = spec["scene_titles"][scene_idx - 1]
        title_font = fitted(draw, title, W - 40, 46, 29, 4)
        base.draw_center(draw, title, 105, title_font, fill=(255, 221, 92), stroke=4)
        if scene_idx == 1:
            base.draw_player_photo(draw, image, "wataru_endo.jpg", (120, 245, W - 120, 835), "WATARU ENDO", accent=(255, 255, 255), focus_y=0.05)
        elif scene_idx == 2:
            draw_announcement(draw, image)
        elif scene_idx == 3:
            base.draw_player_photo(draw, image, "shuto_machino.jpg", (110, 235, W - 110, 835), "SHUTO MACHINO", accent=(255, 221, 92), focus_y=0.07)
        else:
            draw_strengths(draw)
        body = spec["scene_bodies"][scene_idx - 1]
        base.draw_panel(draw, (50, 930, W - 50, 1175), fill=(0, 0, 0), outline=(255, 255, 255), width=3, radius=18)
        body_font = fitted(draw, body, W - 135, 34, 25, 3)
        base.draw_center(draw, body, 970, body_font, fill=(255, 255, 255), stroke=3, spacing=11)
    draw_credit(draw)
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 100 - pulse, W - 52 + pulse, 100 + pulse), fill=(255, 221, 92))
    return image


base.frame_for = frame_for


def make_video(lang, spec, durations):
    base.set_language_fonts(lang)
    temp_video = OUT_DIR / f"_{lang}_video_only.mp4"
    writer = imageio.get_writer(
        temp_video,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    first = None
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                frame = frame_for(spec, scene_idx, progress)
                zoom = 1.0 + 0.012 * progress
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
        first.save(OUT_DIR / f"worldcup_iq_06_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp_video


def mux_synced(spec, video_path, audio_path):
    output = OUT_DIR / f"worldcup_iq_06_{spec['suffix']}_openai_tts_synced.mp4"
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
    video_path.unlink(missing_ok=True)
    audio_path.unlink(missing_ok=True)
    return output


def write_support_files(timing):
    for lang, spec in LANG.items():
        (OUT_DIR / f"worldcup_iq_06_{spec['suffix']}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (OUT_DIR / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                "- Japanese: `worldcup_iq_06_japanese_openai_tts_synced.mp4` / `worldcup_iq_06_japanese_upload_text.txt`",
                "- English: `worldcup_iq_06_english_openai_tts_synced.mp4` / `worldcup_iq_06_english_upload_text.txt`",
                "- Chinese: `worldcup_iq_06_chinese_openai_tts_synced.mp4` / `worldcup_iq_06_chinese_upload_text.txt`",
            ]
        ),
        encoding="utf-8",
    )
    (OUT_DIR / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "sources.md").write_text(
        "\n".join(
            [
                "# Sources",
                "",
                "- Wataru Endo announcement: user-provided screenshot of @wataru0209 post, June 12, 2026.",
                "- Shuto Machino photo: Lanthan2003, CC BY-SA 4.0.",
                "  https://commons.wikimedia.org/wiki/File:2025-04-15_Sh%C5%ABto_Machino.jpg",
                "- Machino profile figures checked against JFA-linked player records and 2025-26 season records.",
                "",
                "The video does not describe Machino as a positional replacement for Endo.",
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
        spec = LANG[lang]
        audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
        scene_durations = [duration + (0.18 if idx < 4 else 0.0) for idx, duration in enumerate(speech_durations)]
        video_path = make_video(lang, spec, scene_durations)
        audio_path = base.concatenate_tts(lang, audio_paths)
        outputs.append(mux_synced(spec, video_path, audio_path))
        start = 0.0
        timing[lang] = []
        for scene_idx, duration in enumerate(scene_durations):
            timing[lang].append(
                {
                    "scene": scene_idx,
                    "start_seconds": round(start, 2),
                    "end_seconds": round(start + duration, 2),
                    "duration_seconds": round(duration, 2),
                    "narration": spec["tts_segments"][scene_idx],
                }
            )
            start += duration
        print(f"{lang} scene durations: {scene_durations}")
    write_support_files(timing)
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
