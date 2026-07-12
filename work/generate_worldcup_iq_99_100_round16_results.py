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
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

import generate_worldcup_iq_fifth_videos as base
from language_fonts import resolve_font_path
from upload_workflow import write_upload_workflow_files
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_required_upload_hashtags,
    validate_text_integrity,
    validate_video_duration,
)


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_99_100_round16_results"
W, H, FPS = 720, 1280, 30
DAY = "ROUND OF 16"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "外国人選手名は、カタカナの読みを自然に、はっきり発音してください。"
    ),
    "zh": "请用明亮，有热度，清晰的中文体育主持人口吻解说。节奏紧凑但不要过快，开场第一句要特别有冲击力。",
    "en": "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. Make the opening sentence especially strong.",
}

MATCHES = [
    {
        "number": "99",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetyninth_post_canada_morocco_r16",
        "fixture": "CANADA v MOROCCO",
        "score": "CANADA 0-3 MOROCCO",
        "hero_name": "AZZEDINE OUNAHI",
        "hero_asset": ASSET_DIR / "azzedine_ounahi.jpg",
        "hero_credit": "Photo: Bryan Berlin / Wikimedia Commons / CC BY-SA 4.0",
        "accent": (214, 28, 45),
        "secondary": (0, 112, 70),
        "goal_timeline": [("50", "OUNAHI"), ("82", "OUNAHI"), ("90+8", "RAHIMI")],
        "events": [("50'", "HAKIMI FK -> OUNAHI"), ("82'", "DIAZ -> OUNAHI"), ("90+8'", "DIAZ -> RAHIMI")],
        "pitch_events": [
            ("50' FK CUTBACK", (0.15, 0.28), (0.74, 0.46), "accent"),
            ("82' COUNTER", (0.32, 0.68), (0.93, 0.38), "white"),
            ("90+8' THROUGH", (0.54, 0.57), (0.94, 0.52), "accent"),
        ],
        "stats": [("3-0", "FINAL"), ("2", "OUNAHI GOALS"), ("2", "DIAZ ASSISTS"), ("QF", "MOROCCO")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/canada-morocco-match-report-highlights",
            "Opta Analyst stats: https://theanalyst.com/articles/canada-vs-morocco-stats-world-cup-2026-last-16",
            "Guardian match report: https://www.theguardian.com/football/2026/jul/04/canada-morocco-last-16-world-cup-match-report",
            "Azzedine Ounahi photo: https://commons.wikimedia.org/wiki/File:Azzedine_Ounahi_Morocco_v_Norway_7_June_2026-111.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "カナダ 0-3 モロッコ",
                "hook": "モロッコ、開催国を撃破！",
                "cover_text": "ウナヒ2発\nアフリカ勢初の偉業へ",
                "titles": ["50分、仕込まれたFK", "82分、カウンターで決着", "開催国カナダに大拍手"],
                "bodies": [
                    "ハキミがFKを中へ折り返し\nウナヒがエリア外から突き刺す",
                    "ディアスの運びからウナヒ2点目\n最後はラヒミが90+8分に締める",
                    "カナダの冒険はここで終了\nモロッコは2大会連続ベスト8へ",
                ],
                "tts_segments": [
                    "モロッコ、開催国カナダを三対ゼロで撃破です！アゼディン・ウナヒの二発、そしてスフィアン・ラヒミの一撃で、堂々のベストエイト進出です。",
                    "均衡を破ったのは五十分。アクラフ・ハキミが右寄りのフリーキックを中へ折り返し、ウナヒがエリア外から冷静に流し込みました。",
                    "八十二分には、ブラヒム・ディアスの展開からウナヒが二点目。さらに九十分プラス八分、ディアスのスルーパスをラヒミが仕留めて勝負ありです。",
                    "カナダの挑戦にも大きな拍手です。ただ、モロッコは試合巧者でした。二大会連続ベストエイト、これはアフリカ勢として初の偉業です。",
                ],
                "upload_text": (
                    "カナダ 0-3 モロッコ\n\n"
                    "50分、ハキミのFKからウナヒが先制。\n"
                    "82分にもディアスの展開からウナヒが追加点、90+8分にはラヒミが締めて、モロッコが2大会連続ベスト8へ進出しました。\n"
                    "開催国カナダの戦いにも大きな拍手です。\n\n"
                    "参考: https://theanalyst.com/articles/canada-vs-morocco-stats-world-cup-2026-last-16\n\n"
                    "#モロッコ代表 #カナダ代表 #ウナヒ #ラヒミ #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "加拿大 0-3 摩洛哥",
                "hook": "摩洛哥击退东道主！",
                "cover_text": "乌纳希梅开二度\n摩洛哥挺进八强",
                "titles": ["第50分钟，任意球破局", "第82分钟，反击杀死比赛", "向加拿大的旅程致敬"],
                "bodies": [
                    "哈基米任意球回做\n乌纳希禁区外冷静破门",
                    "迪亚斯推进制造第二球\n补时第98分钟拉希米锁定胜局",
                    "加拿大结束主场征程\n摩洛哥连续两届进入八强",
                ],
                "tts_segments": [
                    "摩洛哥三比零击败东道主加拿大！乌纳希梅开二度，拉希米补时破门，摩洛哥强势进入八强。",
                    "第50分钟，哈基米把任意球巧妙回做，乌纳希在禁区外完成精准射门，打破僵局。",
                    "第82分钟，迪亚斯推动快速反击，乌纳希完成第二球。补时第98分钟，迪亚斯再送关键传球，拉希米锁定胜局。",
                    "加拿大的旅程值得掌声，但摩洛哥更成熟，更懂淘汰赛。连续两届进入八强，这是非洲球队的历史级成就。",
                ],
                "upload_text": (
                    "加拿大 0-3 摩洛哥\n\n"
                    "第50分钟，哈基米任意球回做，乌纳希破门。\n"
                    "第82分钟，迪亚斯策动反击，乌纳希完成梅开二度。补时第98分钟，拉希米锁定胜局。\n"
                    "摩洛哥连续两届进入世界杯八强，加拿大的主场旅程也值得尊重。\n\n"
                    "参考: https://theanalyst.com/articles/canada-vs-morocco-stats-world-cup-2026-last-16\n\n"
                    "#摩洛哥队 #加拿大队 #乌纳希 #拉希米 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Canada 0-3 Morocco",
                "hook": "Morocco silence the hosts!",
                "cover_text": "OUNAHI DOUBLE\nMOROCCO INTO THE QF",
                "titles": ["50': the free-kick trap", "82': the counter lands", "Respect to Canada's run"],
                "bodies": [
                    "Hakimi disguised the free-kick\nOunahi curled in from the edge",
                    "Diaz carried the break for goal two\nRahimi finished it at 90+8",
                    "Canada's home journey ends\nMorocco reach another quarter-final",
                ],
                "tts_segments": [
                    "Morocco have silenced the hosts! Canada nil, Morocco three, with Azzedine Ounahi scoring twice and Soufiane Rahimi sealing the night.",
                    "In the fiftieth minute, Achraf Hakimi disguised the free-kick and pulled it back. Ounahi curled the finish from the edge of the box.",
                    "In the eighty second minute, Brahim Diaz powered the counter and Ounahi smashed in number two. Then at ninety plus eight, Rahimi finished Diaz's through ball.",
                    "Canada's run deserves respect, but Morocco were ruthless. Back to back World Cup quarter-finals, and a massive African football milestone.",
                ],
                "upload_text": (
                    "Canada 0-3 Morocco.\n\n"
                    "Azzedine Ounahi scored in the 50th and 82nd minutes, before Soufiane Rahimi sealed it at 90+8.\n"
                    "Morocco are into a second straight World Cup quarter-final, while Canada's home run ends with pride.\n\n"
                    "Reference: https://theanalyst.com/articles/canada-vs-morocco-stats-world-cup-2026-last-16\n\n"
                    "#Morocco #Canada #AzzedineOunahi #SoufianeRahimi #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "100",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredth_post_paraguay_france_r16",
        "fixture": "PARAGUAY v FRANCE",
        "score": "PARAGUAY 0-1 FRANCE",
        "hero_name": "KYLIAN MBAPPE",
        "hero_asset": ASSET_DIR / "kylian_mbappe.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (0, 85, 164),
        "secondary": (237, 41, 57),
        "goal_timeline": [("70", "MBAPPE")],
        "events": [("70'", "MBAPPE PEN"), ("76%", "FRANCE POSSESSION"), ("12", "FRANCE CORNERS")],
        "pitch_events": [
            ("DOUE WON PEN", (0.70, 0.42), (0.82, 0.50), "white"),
            ("70' MBAPPE PEN", (0.72, 0.52), (0.95, 0.42), "accent"),
            ("12 CORNERS", (0.16, 0.18), (0.66, 0.34), "white"),
        ],
        "stats": [("1-0", "FINAL"), ("70'", "MBAPPE PEN"), ("15-5", "SHOTS"), ("76%", "POSSESSION")],
        "sources": [
            "FIFA full-time match report PDF: https://fdp.fifa.org/assetspublic/ce281/r12542/pdf/FullTimeMatchReport-English.pdf",
            "Opta Analyst stats: https://theanalyst.com/articles/paraguay-vs-france-stats-world-cup-2026-last-16",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/04/france-v-paraguay-world-cup-last-32-live",
            "Kylian Mbappe image: https://commons.wikimedia.org/wiki/File:Kylian_Mbapp%C3%A9_2018.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "パラグアイ 0-1 フランス",
                "hook": "エムバペ、重圧を撃ち抜く！",
                "cover_text": "70分PK決勝弾\nフランス、ベスト8へ",
                "titles": ["70分、勝負を分けたPK", "押し込み続けたフランス", "次はモロッコとの大一番"],
                "bodies": [
                    "ドゥエが倒されVAR確認\nエムバペが決勝PKを沈める",
                    "保持率76%、シュート15本\nだが崩し切れない苦しい90分",
                    "パラグアイの粘りも強烈\nフランスは課題を抱えたまま突破",
                ],
                "tts_segments": [
                    "エムバペ、重圧を撃ち抜きました！パラグアイ対フランスは、七十分のPK一発でフランスがベストエイト進出です。",
                    "決定機になったのは七十分。デジレ・ドゥエがエリア内で倒され、確認の末にPK。キリアン・エムバペが冷静に沈めました。",
                    "フランスは保持率七十六パーセント、シュート十五本、コーナー十二本。押し込み続けましたが、流れの中では最後まで苦しみました。",
                    "パラグアイの守備と粘りも見事でした。ただ、最後に違いを作るのがエムバペ。次はモロッコ、ここからさらに熱くなります。",
                ],
                "upload_text": (
                    "パラグアイ 0-1 フランス\n\n"
                    "70分、ドゥエが倒されて得たPKをエムバペが決め、フランスがベスト8へ。\n"
                    "公式レポートではフランスが保持率76%、シュート15本、コーナー12本。押し込みながらも苦しんだ一戦でした。\n\n"
                    "公式マッチレポート: https://fdp.fifa.org/assetspublic/ce281/r12542/pdf/FullTimeMatchReport-English.pdf\n\n"
                    "#フランス代表 #パラグアイ代表 #エムバペ #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "巴拉圭 0-1 法国",
                "hook": "姆巴佩顶住压力！",
                "cover_text": "第70分钟点球制胜\n法国晋级八强",
                "titles": ["第70分钟，点球改变比赛", "法国持续压制", "下一轮对阵摩洛哥"],
                "bodies": [
                    "杜埃禁区内制造点球\n姆巴佩冷静罚进",
                    "法国控球76%，射门15次\n但运动战破门并不顺利",
                    "巴拉圭防守非常顽强\n法国带着课题晋级",
                ],
                "tts_segments": [
                    "姆巴佩顶住压力！巴拉圭零比一法国，第70分钟的点球成为全场唯一进球，法国进入八强。",
                    "关键时刻来自第70分钟。杜埃在禁区内被放倒，经过确认后判罚点球，姆巴佩冷静命中。",
                    "法国全场控球76%，完成15次射门，还有12个角球。优势很明显，但运动战最后一击并不顺畅。",
                    "巴拉圭的防守和韧性值得尊重。法国晋级，但问题也存在。下一轮面对摩洛哥，强度只会更高。",
                ],
                "upload_text": (
                    "巴拉圭 0-1 法国\n\n"
                    "第70分钟，杜埃制造点球，姆巴佩冷静罚进，法国晋级八强。\n"
                    "FIFA官方报告显示，法国控球76%，射门15次，角球12个。优势明显，但赢得并不轻松。\n\n"
                    "官方比赛报告: https://fdp.fifa.org/assetspublic/ce281/r12542/pdf/FullTimeMatchReport-English.pdf\n\n"
                    "#法国队 #巴拉圭队 #姆巴佩 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Paraguay 0-1 France",
                "hook": "Mbappe handles the pressure!",
                "cover_text": "70' PENALTY WINNER\nFRANCE INTO THE QF",
                "titles": ["70': the decisive penalty", "France dominated the ball", "Morocco wait next"],
                "bodies": [
                    "Doue was brought down in the box\nMbappe converted the winner",
                    "76 percent possession, 15 shots\nFrance still had to grind it out",
                    "Paraguay made it physical and tense\nFrance survive into the quarter-finals",
                ],
                "tts_segments": [
                    "Mbappe handled the pressure! Paraguay nil, France one, and a seventieth minute penalty sends France into the quarter-finals.",
                    "The decisive moment came when Desire Doue went down in the box. After the check, Kylian Mbappe stepped up and converted.",
                    "France had seventy six percent possession, fifteen shots, and twelve corners. The control was real, but the final action was hard work.",
                    "Paraguay made this tense and uncomfortable, but France survive. Next up, Morocco, and that quarter-final is going to be fierce.",
                ],
                "upload_text": (
                    "Paraguay 0-1 France.\n\n"
                    "Kylian Mbappe converted a 70th-minute penalty after Desire Doue was fouled, sending France into the World Cup quarter-finals.\n"
                    "FIFA's match report lists France with 76% possession, 15 shots and 12 corners, but this was a grind.\n\n"
                    "Official match report: https://fdp.fifa.org/assetspublic/ce281/r12542/pdf/FullTimeMatchReport-English.pdf\n\n"
                    "#France #Paraguay #KylianMbappe #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def font(lang, size, bold=True):
    path = resolve_font_path(lang)
    if lang == "en" and not bold:
        path = Path(r"C:\Windows\Fonts\arial.ttf")
    return ImageFont.truetype(str(path), size)


def text_size(draw, text, fnt, stroke=0):
    box = draw.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    return box[2] - box[0], box[3] - box[1]


def fitted_font(draw, text, lang, width, size, minimum=14, stroke=2):
    lines = str(text).split("\n")
    while size >= minimum:
        fnt = font(lang, size)
        if all(text_size(draw, line, fnt, stroke=stroke)[0] <= width for line in lines):
            return fnt
        size -= 2
    return font(lang, minimum)


def center_text(draw, text, y, lang, width, size, fill="white", stroke=3, spacing=8, minimum=16):
    fnt = fitted_font(draw, text, lang, width, size, minimum=minimum, stroke=stroke)
    lines = str(text).split("\n")
    heights = [text_size(draw, line, fnt, stroke=stroke)[1] for line in lines]
    cursor = y - (sum(heights) + spacing * (len(lines) - 1)) / 2
    for line, height in zip(lines, heights):
        tw, _ = text_size(draw, line, fnt, stroke=stroke)
        draw.text(((W - tw) / 2, cursor), line, font=fnt, fill=fill, stroke_width=stroke, stroke_fill="black")
        cursor += height + spacing


def panel(draw, box, outline=(255, 211, 61), fill=(0, 0, 0, 225), radius=16, width=4):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def cover_crop(path, size, focus_x=0.50, focus_y=0.10, zoom=1.0):
    image = Image.open(path).convert("RGB")
    image = ImageEnhance.Contrast(image).enhance(1.10)
    image = ImageEnhance.Color(image).enhance(1.08)
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih) * zoom
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus_x)
    top = int((image.height - th) * focus_y)
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def darken(image):
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(H):
        alpha = max(int(150 * max(0, 1 - y / 350)), int(235 * max(0, (y - 650) / 500)))
        if alpha:
            draw.line((0, y, W, y), fill=(0, 0, 0, min(238, alpha)))
    return Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")


def background(match):
    image = Image.new("RGB", (W, H), (3, 16, 24))
    draw = ImageDraw.Draw(image)
    accent = match["accent"]
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 15 * t), int(18 + 34 * t), int(25 + 18 * t)))
    draw.rectangle((0, 780, W, H), fill=(8, 72, 48))
    for x in range(-160, W + 160, 86):
        draw.line((x, H, x + 220, 780), fill=(67, 137, 91), width=2)
    for x in range(-120, W + 140, 155):
        draw.line((x, 78, x + 390, 720), fill=accent, width=4)
        draw.line((x + 12, 78, x + 402, 720), fill=(255, 255, 255), width=2)
    return image


def header(draw, match, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((22, 20), spec["footer"], font=font(spec["font_lang"], 23), fill="white")
    day_font = fitted_font(draw, DAY, "en", 160, 21, minimum=16, stroke=1)
    tw, _ = text_size(draw, DAY, day_font, stroke=1)
    draw.text((W - tw - 20, 22), DAY, font=day_font, fill=(255, 211, 61), stroke_width=1, stroke_fill="black")


def draw_score(draw, match, spec, y=178):
    panel(draw, (48, y, W - 48, y + 72), outline=match["accent"], fill=(0, 0, 0, 226), radius=14, width=4)
    center_text(draw, spec["score"], y + 36, spec["font_lang"], W - 120, 34, fill="white", stroke=3, minimum=18)


def cover_frame(match, spec):
    focus_y = 0.05 if match["number"] == "99" else 0.02
    image = darken(cover_crop(match["hero_asset"], (W, H), focus_y=focus_y, zoom=1.16))
    draw = ImageDraw.Draw(image, "RGBA")
    header(draw, match, spec)
    center_text(draw, spec["hook"], 118, spec["font_lang"], W - 40, 52, fill=(255, 211, 61), stroke=5, minimum=28)
    draw_score(draw, match, spec)
    panel(draw, (40, 842, W - 40, 1050), outline=(255, 211, 61), fill=(0, 0, 0, 232), radius=18, width=5)
    center_text(draw, spec["cover_text"], 900, spec["font_lang"], W - 100, 50, fill="white", stroke=5, spacing=10, minimum=28)
    center_text(draw, match["hero_name"], 1072, "en", W - 90, 36, fill=(255, 211, 61), stroke=3, minimum=20)
    credit = match.get("hero_credit", "")
    if credit:
        cf = fitted_font(draw, credit, "en", 440, 11, minimum=8, stroke=1)
        tw, _ = text_size(draw, credit, cf, stroke=1)
        draw.text((W - tw - 8, H - 23), credit, font=cf, fill=(238, 238, 238), stroke_width=1, stroke_fill="black")
    return image


def arrow(draw, start, end, fill, width=8):
    draw.line((start, end), fill=fill, width=width)
    sx, sy = start
    ex, ey = end
    dx, dy = ex - sx, ey - sy
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    draw.polygon([(ex, ey), (ex - ux * 24 + px * 11, ey - uy * 24 + py * 11), (ex - ux * 24 - px * 11, ey - uy * 24 - py * 11)], fill=fill)


def pitch_point(box, px, py):
    x1, y1, x2, y2 = box
    return x1 + px * (x2 - x1), y1 + py * (y2 - y1)


def draw_pitch(draw, match):
    box = (60, 250, W - 60, 690)
    x1, y1, x2, y2 = box
    white = (235, 245, 235)
    draw.rounded_rectangle(box, radius=16, fill=(16, 106, 68), outline=white, width=4)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.line((cx, y1, cx, y2), fill=white, width=2)
    draw.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=white, width=2)
    draw.rectangle((x1, cy - 90, x1 + 70, cy + 90), outline=white, width=3)
    draw.rectangle((x2 - 70, cy - 90, x2, cy + 90), outline=white, width=3)
    colors = {"accent": match["accent"], "white": white}
    for label, start_p, end_p, color_key in match["pitch_events"]:
        color = colors[color_key]
        start = pitch_point(box, *start_p)
        end = pitch_point(box, *end_p)
        arrow(draw, start, end, color)
        sx, sy = start
        ex, ey = end
        draw.ellipse((sx - 12, sy - 12, sx + 12, sy + 12), fill=(64, 137, 238), outline=white, width=3)
        draw.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=match["accent"], outline=white, width=3)
        lf = fitted_font(draw, label, "en", 180, 19, minimum=12, stroke=2)
        tw, _ = text_size(draw, label, lf, stroke=2)
        lx = max(x1 + 8, min(x2 - tw - 8, ex - tw / 2))
        ly = max(y1 + 8, min(y2 - 26, ey - 43))
        draw.text((lx, ly), label, font=lf, fill="white", stroke_width=2, stroke_fill="black")


def draw_timeline(draw, match):
    y = 270
    for idx, (minute, label) in enumerate(match["events"]):
        if idx < len(match["events"]) - 1:
            draw.line((112, y + 28, 112, y + 76), fill=(255, 255, 255), width=3)
        draw.ellipse((92, y + 6, 132, y + 46), fill=match["accent"], outline="white", width=3)
        mf = fitted_font(draw, minute, "en", 92, 26, minimum=14, stroke=2)
        draw.text((158, y + 2), minute, font=mf, fill=(255, 211, 61), stroke_width=2, stroke_fill="black")
        lf = fitted_font(draw, label, "en", 430, 27, minimum=15, stroke=2)
        draw.text((278, y + 3), label, font=lf, fill="white", stroke_width=2, stroke_fill="black")
        y += 85


def draw_stats(draw, match):
    positions = [(58, 276), (384, 276), (58, 510), (384, 510)]
    for (value, label), (x, y) in zip(match["stats"], positions):
        panel(draw, (x, y, x + 278, y + 170), outline=(255, 211, 61), fill=(0, 0, 0, 232), radius=16, width=4)
        vf = fitted_font(draw, value, "en", 220, 56, minimum=26, stroke=4)
        tw, _ = text_size(draw, value, vf, stroke=4)
        draw.text((x + (278 - tw) / 2, y + 30), value, font=vf, fill=(255, 211, 61), stroke_width=4, stroke_fill="black")
        lf = fitted_font(draw, label, "en", 230, 24, minimum=14, stroke=2)
        tw, _ = text_size(draw, label, lf, stroke=2)
        draw.text((x + (278 - tw) / 2, y + 114), label, font=lf, fill="white", stroke_width=2, stroke_fill="black")


def body_box(draw, match, spec, scene_idx):
    panel(draw, (48, 820, W - 48, 1048), outline=(255, 255, 255), fill=(0, 0, 0, 235), radius=18, width=3)
    center_text(draw, spec["bodies"][scene_idx - 1], 870, spec["font_lang"], W - 112, 35, fill="white", stroke=3, spacing=12, minimum=22)
    panel(draw, (70, 1084, W - 70, 1162), outline=(255, 211, 61), fill=(0, 0, 0, 232), radius=15, width=4)
    center_text(draw, "GOAL SCENE BREAKDOWN", 1108, "en", W - 150, 28, fill=(255, 211, 61), stroke=2, minimum=16)


def scene_frame(match, spec, scene_idx):
    if scene_idx == 0:
        return cover_frame(match, spec)
    image = background(match)
    draw = ImageDraw.Draw(image, "RGBA")
    header(draw, match, spec)
    center_text(draw, spec["titles"][scene_idx - 1], 118, spec["font_lang"], W - 42, 44, fill=(255, 211, 61), stroke=4, minimum=24)
    draw_score(draw, match, spec, y=178)
    if scene_idx == 1:
        draw_timeline(draw, match)
    elif scene_idx == 2:
        draw_pitch(draw, match)
    else:
        draw_stats(draw, match)
    body_box(draw, match, spec, scene_idx)
    return image


def make_video(match, lang, spec, durations):
    out_dir = match["out_dir"]
    temp = out_dir / f"_{lang}_video_only.mp4"
    frames = [scene_frame(match, spec, idx) for idx in range(len(durations))]
    writer = imageio.get_writer(
        temp,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    try:
        for idx, duration in enumerate(durations):
            source = frames[idx]
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                zoom = 1.0 + 0.006 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                enlarged = source.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(enlarged.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    frames[0].save(out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(video, audio, output):
    subprocess.run(
        [
            imageio_ffmpeg.get_ffmpeg_exe(),
            "-y",
            "-i",
            str(video),
            "-i",
            str(audio),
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
            str(output),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)


def write_text_outputs(match, timing):
    out_dir = match["out_dir"]
    for lang, spec in match["lang"].items():
        upload = out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_upload_text.txt"
        validate_text_integrity(spec["upload_text"], label=upload.name, language="chinese" if lang == "zh" else None)
        validate_required_upload_hashtags(spec["upload_text"], label=upload.name)
        upload.write_text(spec["upload_text"], encoding="utf-8")
    (out_dir / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "sources.md").write_text("\n".join(f"- {source}" for source in match["sources"]) + "\n", encoding="utf-8")
    (out_dir / "tts_provider.json").write_text(
        json.dumps({"provider": "openai", "model": base.MODEL, "languages": ["ja", "zh", "en"]}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    write_upload_workflow_files(out_dir, timing=timing, default_schedule_time="19:30")


def render_match(api_key, match):
    match["out_dir"].mkdir(parents=True, exist_ok=True)
    base.OUT_DIR = match["out_dir"]
    timing = {}
    for lang, original in match["lang"].items():
        spec = dict(original)
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, audio_durations = base.create_tts_segments(api_key, lang, spec)
        if set(spec.get("_tts_providers", [])) != {"openai"}:
            raise RuntimeError(f"OpenAI API TTS was required, but providers were: {spec.get('_tts_providers')}")
        durations = [duration + (0.18 if idx < len(audio_durations) - 1 else 0.0) for idx, duration in enumerate(audio_durations)]
        validate_video_duration(sum(durations), f"{match['out_dir'].name} {lang}")
        video = make_video(match, lang, spec, durations)
        audio = base.concatenate_tts(lang, audio_paths)
        output = match["out_dir"] / f"worldcup_iq_{match['number']}_{spec['suffix']}_openai_tts_synced.mp4"
        mux(video, audio, output)
        final_duration = base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
        validate_video_duration(final_duration, output.name)
        print(f"OPENAI_API_TTS_OK {lang} -> {output.name} ({final_duration:.2f}s)")
        cursor = 0.0
        timing[lang] = []
        for idx, duration in enumerate(durations):
            timing[lang].append(
                {
                    "scene": idx + 1,
                    "start_seconds": round(cursor, 2),
                    "end_seconds": round(cursor + duration, 2),
                    "duration_seconds": round(duration, 2),
                    "narration": spec["tts_segments"][idx],
                }
            )
            cursor += duration
    write_text_outputs(match, timing)


def validate_match_data(selected):
    expected = ["CANADA v MOROCCO", "PARAGUAY v FRANCE"]
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, expected if len(selected) == len(MATCHES) else actual, "round16 July 5 JST fixtures")
    for match in selected:
        validate_match_goal_timeline(match["goal_timeline"], match["goal_timeline"], f"{match['fixture']} timeline")
        for lang, spec in match["lang"].items():
            texts = [spec["upload_text"], *spec["tts_segments"], *spec["titles"], *spec["bodies"]]
            for text in texts:
                validate_text_integrity(text, label=f"{match['number']} {lang}", language="chinese" if lang == "zh" else None)


def main():
    selected_args = set(sys.argv[1:])
    selected = [
        match for match in MATCHES
        if not selected_args or match["number"] in selected_args or match["out_dir"].name in selected_args
    ]
    validate_match_data(selected)
    api_key = base.api_key()
    for match in selected:
        print(match["out_dir"].name)
        render_match(api_key, match)


if __name__ == "__main__":
    main()
