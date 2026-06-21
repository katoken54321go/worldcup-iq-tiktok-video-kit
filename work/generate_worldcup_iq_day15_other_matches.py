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
from PIL import Image, ImageDraw, ImageEnhance

import generate_worldcup_iq_fifth_videos as base
from upload_workflow import write_upload_workflow_files
from video_rules import validate_required_upload_hashtags, validate_text_integrity, validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day15_other_matches"
W, H, FPS = base.W, base.H, base.FPS
DAY = "DAY 15"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        base.BASE_INSTRUCTIONS
        + "テボホ・モコエナ、ミハル・サディレク、ジョアン・マンザンビ、ルイス・ロモ、ラウール・ランヘルを自然な日本語で明瞭に読んでください。"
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


MATCHES = [
    {
        "number": "31",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtyfirst_post_czechia_south_africa",
        "score": "CZECHIA 1-1 SOUTH AFRICA",
        "short_score": {"ja": "チェコ 1-1 南アフリカ", "zh": "捷克1比1南非", "en": "Czechia 1-1 South Africa"},
        "hero_name": "TEBOHO MOKOENA",
        "hero_asset": None,
        "fallback_icon": ASSET_DIR / "south_africa_soccer_icon.png",
        "accent": (255, 213, 65),
        "secondary": (18, 128, 72),
        "events": [("6'", "SADILEK"), ("83'", "MOKOENA PEN")],
        "pitch_events": [("HAND BALL", (0.62, 0.42), (0.74, 0.45), "white"), ("83' PEN", (0.72, 0.51), (0.95, 0.51), "accent")],
        "stats": [("6'", "CZE LEAD"), ("83'", "RSA PEN"), ("1", "POINT EACH"), ("FINAL", "MUST WIN")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/18/czechia-v-south-africa-world-cup-live",
            "ESPN match report: https://africa.espn.com/football/report/_/gameId/760438",
            "Yahoo/AP summary: https://sports.yahoo.com/soccer/article/world-cup-2026-teboho-mokoenas-goal-rescues-a-1-1-draw-for-south-africa-against-czechia-175953334.html",
            "South Africa icon: https://commons.wikimedia.org/wiki/File:Soccer_South_Africa.png",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "モコエナ、土壇場PK！",
                "cover_text": "南アフリカ\n望みをつなぐ同点弾",
                "titles": ["83分、試合を救うPK", "なぜPKになったのか", "両者に残った宿題"],
                "bodies": [
                    "6分にサディレクが先制\n83分、モコエナがPKで同点",
                    "ハンド判定からPKへ\n最後に冷静さを見せた",
                    "勝ち点1ずつ\n最終戦は突破へ負けられない",
                ],
                "tts_segments": [
                    "南アフリカ、ぎりぎりで生き残りました！ チェコと一対一、テボホ・モコエナの八十三分PKで勝ち点一をつかみます。",
                    "チェコは六分、サディレクが裏へ抜けて先制。前半の入りは完全にチェコの時間でした。",
                    "しかし終盤、南アフリカのシュートが相手の手に当たりPKへ。モコエナが重圧の中で沈め、試合を振り出しに戻します。",
                    "内容は派手ではありません。ただ、この勝ち点一で両チームは最終戦へ望みをつなぎました。次は本当に落とせません。",
                ],
                "upload_text": (
                    "チェコ 1-1 南アフリカ。\n\n"
                    "6分にサディレクが先制しましたが、83分にテボホ・モコエナがPKを決めて南アフリカが同点。\n"
                    "両チームとも勝ち点1で、最終戦へ望みをつなぎました。\n\n"
                    "#南アフリカ代表 #チェコ代表 #モコエナ #ワールドカップ #W杯 #試合分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "莫科纳点球救主！",
                "cover_text": "南非保住希望\n第83分钟追平",
                "titles": ["第83分钟救回一分", "点球从哪里来", "两队都还有压力"],
                "bodies": [
                    "第6分钟萨迪莱克破门\n第83分钟莫科纳点球追平",
                    "禁区手球制造点球\n最后时刻南非顶住压力",
                    "双方各拿1分\n最后一轮不能再犯错",
                ],
                "tts_segments": [
                    "南非在最后阶段保住希望！一比一战平捷克，特博霍·莫科纳第八十三分钟点球扳平。",
                    "捷克第六分钟由萨迪莱克先进一球，开局阶段明显更主动。",
                    "但比赛末段，南非的射门造成禁区手球。莫科纳站上点球点，冷静命中，把比分追成一比一。",
                    "这场球不华丽，但这一分非常关键。两队都还有出线希望，最后一轮已经没有退路。",
                ],
                "upload_text": (
                    "捷克1比1南非。\n\n"
                    "第6分钟萨迪莱克为捷克破门，第83分钟莫科纳点球扳平。\n"
                    "双方各拿1分，最后一轮都还有出线希望。\n\n"
                    "#南非队 #捷克队 #莫科纳 #世界杯 #足球解说 #赛后分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Mokoena saves South Africa!",
                "cover_text": "83' PENALTY\nHOPE STILL ALIVE",
                "titles": ["The 83rd-minute rescue", "Why the penalty mattered", "One point, huge pressure"],
                "bodies": [
                    "Sadilek scored early\nMokoena answered from the spot",
                    "A late handball opened the door\nSouth Africa stayed calm",
                    "One point each\nBoth final games become must-win territory",
                ],
                "tts_segments": [
                    "South Africa are still alive! A one one draw with Czechia, rescued by Teboho Mokoena's eighty third minute penalty.",
                    "Czechia struck first in the sixth minute, when Michal Sadilek slid in the opener after a sharp early run.",
                    "But late on, a handball decision gave South Africa the lifeline. Mokoena stepped up, finished the penalty, and changed the group picture.",
                    "It was not a classic, but the point matters. Both teams now go into the final match with everything still on the line.",
                ],
                "upload_text": (
                    "Czechia 1-1 South Africa.\n\n"
                    "Michal Sadilek scored early, but Teboho Mokoena's 83rd-minute penalty rescued a point for South Africa.\n"
                    "Both teams stay alive, but the final group match is now massive.\n\n"
                    "#SouthAfrica #Czechia #TebohoMokoena #WorldCup #SoccerAnalysis "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "32",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtysecond_post_switzerland_bosnia",
        "score": "SWITZERLAND 4-1 BOSNIA",
        "short_score": {"ja": "スイス 4-1 ボスニア", "zh": "瑞士4比1波黑", "en": "Switzerland 4-1 Bosnia"},
        "hero_name": "GRANIT XHAKA",
        "hero_asset": ASSET_DIR / "granit_xhaka_cc.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 35, 48),
        "secondary": (255, 255, 255),
        "events": [("74'", "MANZAMBI"), ("80'", "RED CARD"), ("84'", "VARGAS"), ("90'", "MANZAMBI"), ("90+3'", "MAHMIC"), ("90+7'", "XHAKA PEN")],
        "pitch_events": [("71' SUB", (0.25, 0.66), (0.56, 0.46), "white"), ("MANZAMBI", (0.56, 0.46), (0.93, 0.45), "accent"), ("XHAKA PEN", (0.73, 0.53), (0.95, 0.53), "accent")],
        "stats": [("74'", "FIRST GOAL"), ("80'", "RED CARD"), ("2", "MANZAMBI"), ("4-1", "TOP GROUP")],
        "sources": [
            "Al Jazeera/AP report: https://www.aljazeera.com/sports/2026/6/18/switzerland-beat-bosnia-and-herzegovina-4-1-top-group-b-in-world-cup",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/18/switzerland-v-bosnia-and-herzegovina-world-cup-2026-live",
            "TNT Sports timeline: https://www.tntsports.co.uk/football/world-cup/2026/live-switzerland-bosnia-and-herzegovina_mtc1579425/live-commentary.shtml",
            "Granit Xhaka image: https://commons.wikimedia.org/wiki/File:Granit_Xhaka_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "終盤だけで試合が爆発！",
                "cover_text": "スイス終盤4発\n一気に首位へ",
                "titles": ["74分からすべてが動く", "交代策と退場が決定打", "マンザンビが主役に"],
                "bodies": [
                    "74分マンザンビが先制\nその後わずかに乱戦へ",
                    "80分の退場でスペース拡大\nスイスが一気に畳みかけた",
                    "マンザンビ2発、バルガス、ジャカ\nスイスがグループ首位へ",
                ],
                "tts_segments": [
                    "スイス、終盤だけで試合を壊しました！ ボスニアに四対一、最後の三十分で一気に爆発です。",
                    "七十四分、途中出場のジョアン・マンザンビが先制。そこから試合の温度が一気に変わりました。",
                    "八十分にボスニアが退場者を出すと、スイスはスペースを逃しません。バルガス、マンザンビ、そしてジャカのPKで突き放します。",
                    "マンザンビは交代出場から二得点。スイスは勝ち点四でグループB首位へ。終盤の爆発力が勝負を決めました。",
                ],
                "upload_text": (
                    "スイスがボスニア・ヘルツェゴビナに4-1で勝利。\n\n"
                    "74分から試合が動き、途中出場のマンザンビが2得点。\n"
                    "80分の退場後、バルガスとジャカも決めてスイスが一気に突き放しました。\n\n"
                    "#スイス代表 #ボスニア代表 #マンザンビ #ジャカ #ワールドカップ #試合分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "瑞士最后阶段爆发！",
                "cover_text": "终盘4球\n瑞士登顶小组",
                "titles": ["第74分钟开始爆炸", "换人与红牌改变比赛", "曼赞比成为主角"],
                "bodies": [
                    "曼赞比替补登场后破门\n比赛突然进入乱战",
                    "第80分钟波黑被罚下一人\n瑞士立刻利用空间",
                    "曼赞比两球 加上巴尔加斯和扎卡\n瑞士升至小组第一",
                ],
                "tts_segments": [
                    "瑞士在最后阶段彻底爆发！四比一击败波黑，比赛最后三十分钟完全变了样。",
                    "第七十四分钟，替补登场的乔安·曼赞比率先进球，比赛节奏瞬间被点燃。",
                    "第八十分钟，波黑被罚下一人，瑞士马上利用空间。巴尔加斯、曼赞比和扎卡连续进球。",
                    "曼赞比替补登场完成两球。瑞士拿到四分，升至B组第一，终盘爆发力决定了比赛。",
                ],
                "upload_text": (
                    "瑞士4比1击败波黑。\n\n"
                    "第74分钟后比赛彻底打开，替补登场的曼赞比打进两球。\n"
                    "第80分钟红牌之后，瑞士连续扩大比分，巴尔加斯和扎卡也取得进球。\n\n"
                    "#瑞士队 #波黑队 #曼赞比 #扎卡 #世界杯 #足球解说 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Switzerland exploded late!",
                "cover_text": "FOUR LATE GOALS\nGROUP B LEADERS",
                "titles": ["Everything changed after 74'", "Substitution plus red card", "Manzambi owned the night"],
                "bodies": [
                    "Manzambi came on and scored\nThen the match opened up",
                    "The 80th-minute red card created space\nSwitzerland punished it fast",
                    "Manzambi twice, Vargas, Xhaka\nSwitzerland move top of Group B",
                ],
                "tts_segments": [
                    "Switzerland exploded late! A four one win over Bosnia, with the match catching fire in the final thirty minutes.",
                    "In the seventy fourth minute, substitute Johan Manzambi scored the opener and changed the rhythm of the game.",
                    "Then Bosnia's red card in the eightieth minute opened the pitch. Switzerland punished it through Vargas, Manzambi again, and Xhaka from the spot.",
                    "Manzambi finished with two goals off the bench. Switzerland move to four points and top Group B with a serious statement.",
                ],
                "upload_text": (
                    "Switzerland beat Bosnia and Herzegovina 4-1.\n\n"
                    "Johan Manzambi came off the bench and scored twice, while Ruben Vargas and Granit Xhaka also struck after Bosnia's red card.\n"
                    "A quiet game became a late Swiss explosion.\n\n"
                    "#Switzerland #Bosnia #JohanManzambi #GranitXhaka #WorldCup #SoccerAnalysis "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "33",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtythird_post_mexico_south_korea",
        "score": "MEXICO 1-0 SOUTH KOREA",
        "short_score": {"ja": "メキシコ 1-0 韓国", "zh": "墨西哥1比0韩国", "en": "Mexico 1-0 South Korea"},
        "hero_name": "LUIS ROMO",
        "hero_asset": ASSET_DIR / "luis_romo_mexico.png",
        "hero_credit": "Image: Selección Nacional de México, via Wikimedia Commons",
        "accent": (0, 145, 88),
        "secondary": (220, 35, 45),
        "events": [("50'", "ROMO"), ("90'", "RANGEL SAVE"), ("FT", "MEXICO THROUGH")],
        "pitch_events": [("GK DROP", (0.72, 0.34), (0.62, 0.48), "white"), ("ROMO", (0.62, 0.48), (0.94, 0.48), "accent"), ("RANGEL SAVE", (0.22, 0.64), (0.06, 0.56), "white")],
        "stats": [("50'", "ROMO"), ("2", "WINS"), ("0", "GOALS AGAINST"), ("R32", "QUALIFIED")],
        "sources": [
            "Guardian match report: https://www.theguardian.com/football/2026/jun/19/mexico-south-korea-world-cup-2026-group-a-match-report",
            "Al Jazeera/AP report: https://www.aljazeera.com/sports/2026/6/19/mexico-beat-south-korea-1-0-become-first-team-to-reach-world-cup-knockouts",
            "AP report: https://apnews.com/article/31e17a499d793f415c1214610b29ffb5",
            "Luis Romo image: https://commons.wikimedia.org/wiki/File:Luis_Romo.png",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "メキシコ、突破一番乗り！",
                "cover_text": "ロモが決めた\n開催国が首位通過へ",
                "titles": ["50分、ミスを逃さない", "最後はランヘルが救う", "開催国が一番乗り"],
                "bodies": [
                    "GKのこぼれ球にロモ\n一瞬の隙を勝ち点3へ",
                    "終盤は韓国が反撃\nランヘルのセーブが勝利を守る",
                    "2連勝、2試合連続無失点\nメキシコが決勝T進出",
                ],
                "tts_segments": [
                    "メキシコ、決勝トーナメント一番乗りです！ 韓国を一対ゼロで下し、開催国がグループA突破を決めました。",
                    "五十分、韓国GKがこぼしたボールをルイス・ロモが逃しません。派手ではなくても、勝負を決める一撃です。",
                    "終盤は韓国も押し込みましたが、メキシコのランヘルがビッグセーブ。最後まで無失点で守り切りました。",
                    "これでメキシコは二連勝、二試合連続クリーンシート。ホームの熱量をそのままに、ラウンド32へ進みます。",
                ],
                "upload_text": (
                    "メキシコが韓国に1-0で勝利し、今大会最初の決勝トーナメント進出チームに。\n\n"
                    "50分、韓国GKのミスを逃さずルイス・ロモが決勝点。\n"
                    "終盤はランヘルのセーブも光り、メキシコが2連勝・2試合連続無失点です。\n\n"
                    "#メキシコ代表 #韓国代表 #ルイスロモ #ワールドカップ #W杯 #試合分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "墨西哥率先晋级！",
                "cover_text": "罗莫打进制胜球\n东道主提前出线",
                "titles": ["第50分钟抓住失误", "最后靠门将守住", "东道主第一个晋级"],
                "bodies": [
                    "韩国门将脱手\n罗莫补射打进制胜球",
                    "韩国最后阶段反扑\n兰赫尔关键扑救保住胜利",
                    "两连胜 两场零封\n墨西哥进入32强",
                ],
                "tts_segments": [
                    "墨西哥成为本届世界杯第一支晋级淘汰赛的球队！他们一比零击败韩国。",
                    "第五十分钟，韩国门将脱手，路易斯·罗莫抓住机会补射破门。这不是华丽进攻，却是决定比赛的一球。",
                    "比赛最后阶段，韩国加强进攻，但墨西哥门将兰赫尔做出关键扑救，守住零封。",
                    "墨西哥两连胜，两场比赛没有丢球。东道主的气势已经进入淘汰赛。",
                ],
                "upload_text": (
                    "墨西哥1比0击败韩国，成为本届世界杯第一支晋级淘汰赛的球队。\n\n"
                    "第50分钟，韩国门将出现失误，路易斯·罗莫抓住机会打进制胜球。\n"
                    "最后阶段兰赫尔完成关键扑救，墨西哥两连胜并且连续零封。\n\n"
                    "#墨西哥队 #韩国队 #路易斯罗莫 #世界杯 #足球解说 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Mexico are through!",
                "cover_text": "ROMO WINNER\nHOSTS ADVANCE",
                "titles": ["Romo punished the mistake", "Rangel protected the lead", "Mexico are first through"],
                "bodies": [
                    "A dropped ball in the box\nRomo turned it into the winner",
                    "South Korea pushed late\nRangel made the saves that mattered",
                    "Two wins, two clean sheets\nMexico reach the Round of 32",
                ],
                "tts_segments": [
                    "Mexico are the first team through! A one nil win over South Korea sends the co-hosts into the Round of thirty two.",
                    "In the fiftieth minute, a loose ball spilled by the Korean goalkeeper fell to Luis Romo. He reacted first and scored the winner.",
                    "South Korea pushed late, but Raul Rangel made the saves Mexico needed. The clean sheet survived.",
                    "Two games, two wins, no goals conceded. Mexico have not been spectacular, but they have been ruthless.",
                ],
                "upload_text": (
                    "Mexico beat South Korea 1-0 and became the first team to reach the 2026 World Cup knockout stage.\n\n"
                    "Luis Romo scored the winner in the 50th minute after a goalkeeper error, and Raul Rangel protected the lead late.\n"
                    "Two wins, two clean sheets, hosts advancing.\n\n"
                    "#Mexico #SouthKorea #LuisRomo #WorldCup #SoccerAnalysis "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def set_font(lang):
    base.set_language_fonts(lang)


def fitted(draw, lang, text, width, size, minimum=18, stroke=3, spacing=8):
    set_font(lang)
    return base.fitted_font(draw, text, width, size, min_size=minimum, stroke=stroke, spacing=spacing)


def center(draw, lang, text, y, width, size, fill, stroke=4, minimum=20, spacing=8):
    font = fitted(draw, lang, text, width, size, minimum=minimum, stroke=stroke, spacing=spacing)
    base.draw_center(draw, text, y, font, fill=fill, stroke=stroke, spacing=spacing)


def cover_crop(path, size, focus_x=0.5, focus_y=0.08, zoom=1.0):
    image = Image.open(path).convert("RGBA")
    if image.mode == "RGBA":
        bg = Image.new("RGBA", image.size, (12, 24, 26, 255))
        bg.alpha_composite(image)
        image = bg
    image = image.convert("RGB")
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih) * zoom
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus_x)
    top = int((image.height - th) * focus_y)
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def bg(match):
    image = Image.new("RGB", (W, H), (4, 14, 18))
    draw = ImageDraw.Draw(image)
    accent = match["accent"]
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(5 + 12 * t), int(18 + 34 * t), int(24 + 22 * t)))
    draw.rectangle((0, 786, W, H), fill=(6, 64, 42))
    for x in range(-120, W + 160, 78):
        draw.line((x, 796, x - 140, H), fill=(60, 125, 82), width=2)
        draw.line((x, 84, x + 360, 710), fill=accent, width=4)
        draw.line((x + 12, 84, x + 372, 710), fill=(245, 245, 245), width=2)
    return image


def header(draw, match, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    set_font(spec["font_lang"])
    draw.text((22, 20), spec["footer"], font=base.font(24), fill=(255, 255, 255))
    day_font = fitted(draw, "en", DAY, 110, 24, minimum=18, stroke=1)
    tw, _ = base.text_size(draw, DAY, day_font, stroke=1)
    draw.text((W - tw - 22, 20), DAY, font=day_font, fill=(255, 213, 65), stroke_width=1, stroke_fill="black")


def darken(image):
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(H):
        alpha = max(int(150 * max(0, 1 - y / 350)), int(225 * max(0, (y - 620) / 540)))
        if alpha:
            draw.line((0, y, W, y), fill=(0, 0, 0, min(235, alpha)))
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0, 220))
    return Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")


def fallback_cover(match):
    image = bg(match).convert("RGBA")
    draw = ImageDraw.Draw(image)
    accent = match["accent"]
    draw.ellipse((170, 210, 550, 590), fill=(8, 24, 28), outline=accent, width=8)
    draw.rounded_rectangle((130, 570, 590, 880), radius=150, fill=(8, 24, 28), outline=accent, width=8)
    icon = match.get("fallback_icon")
    if icon and Path(icon).exists():
        badge = Image.open(icon).convert("RGBA").resize((210, 210), Image.Resampling.LANCZOS)
        image.alpha_composite(badge, (255, 285))
    return image.convert("RGB")


def cover_frame(match, spec):
    set_font(spec["font_lang"])
    if match.get("hero_asset") and Path(match["hero_asset"]).exists():
        photo = cover_crop(match["hero_asset"], (W, H), focus_x=0.50, focus_y=0.03, zoom=1.15)
        photo = ImageEnhance.Contrast(photo).enhance(1.12)
        photo = ImageEnhance.Color(photo).enhance(1.08)
        image = darken(photo)
    else:
        image = darken(fallback_cover(match))
    draw = ImageDraw.Draw(image)
    header(draw, match, spec)
    center(draw, spec["font_lang"], spec["hook"], 96, W - 40, 52, (255, 213, 65), stroke=5, minimum=28)
    base.draw_panel(draw, (42, 178, W - 42, 250), fill=(0, 0, 0), outline=match["accent"], width=4, radius=14)
    center(draw, spec["font_lang"], match["short_score"][lang_key(spec)], 194, W - 100, 34, "white", stroke=3, minimum=19)
    base.draw_panel(draw, (40, 864, W - 40, 1058), fill=(0, 0, 0), outline=(255, 213, 65), width=5, radius=18)
    center(draw, spec["font_lang"], spec["cover_text"], 898, W - 100, 50, "white", stroke=5, minimum=27, spacing=10)
    center(draw, "en", match["hero_name"], 1084, W - 90, 34, (255, 213, 65), stroke=3, minimum=19)
    credit = match.get("hero_credit", "")
    if credit:
        cf = fitted(draw, "en", credit, 360, 11, minimum=8, stroke=1)
        tw, _ = base.text_size(draw, credit, cf, stroke=1)
        draw.text((W - tw - 8, H - 24), credit, font=cf, fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    return image


def lang_key(spec):
    return {"japanese": "ja", "chinese": "zh", "english": "en"}[spec["suffix"]]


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
    box = (58, 234, W - 58, 690)
    x1, y1, x2, y2 = box
    white = (235, 245, 235)
    draw.rounded_rectangle(box, radius=16, fill=(18, 105, 66), outline=white, width=4)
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
        font = fitted(draw, "en", label, 170, 20, minimum=12, stroke=2)
        tw, _ = base.text_size(draw, label, font, stroke=2)
        lx = max(x1 + 10, min(x2 - tw - 10, ex - tw / 2))
        ly = max(y1 + 10, min(y2 - 28, ey - 42))
        draw.text((lx, ly), label, font=font, fill="white", stroke_width=2, stroke_fill="black")


def draw_timeline(draw, match):
    x0, y0 = 70, 258
    for idx, (minute, name) in enumerate(match["events"]):
        y = y0 + idx * 68
        if idx < len(match["events"]) - 1:
            draw.line((116, y + 26, 116, y + 68), fill=(255, 255, 255), width=2)
        draw.ellipse((98, y + 8, 134, y + 44), fill=match["accent"], outline="white", width=3)
        mf = fitted(draw, "en", minute, 95, 28, minimum=16, stroke=2)
        draw.text((158, y + 4), minute, font=mf, fill=(255, 213, 65), stroke_width=2, stroke_fill="black")
        nf = fitted(draw, "en", name, 390, 29, minimum=16, stroke=2)
        draw.text((280, y + 5), name, font=nf, fill="white", stroke_width=2, stroke_fill="black")


def draw_stats(draw, match):
    positions = [(58, 266), (384, 266), (58, 506), (384, 506)]
    for (value, label), (x, y) in zip(match["stats"], positions):
        base.draw_panel(draw, (x, y, x + 278, y + 174), fill=(0, 0, 0), outline=(255, 213, 65), width=4, radius=16)
        vf = fitted(draw, "en", value, 220, 55, minimum=28, stroke=4)
        tw, _ = base.text_size(draw, value, vf, stroke=4)
        draw.text((x + (278 - tw) / 2, y + 32), value, font=vf, fill=(255, 213, 65), stroke_width=4, stroke_fill="black")
        lf = fitted(draw, "en", label, 230, 25, minimum=15, stroke=2)
        tw, _ = base.text_size(draw, label, lf, stroke=2)
        draw.text((x + (278 - tw) / 2, y + 116), label, font=lf, fill="white", stroke_width=2, stroke_fill="black")


def body_box(draw, spec, text):
    base.draw_panel(draw, (52, 826, W - 52, 1052), fill=(0, 0, 0), outline=(255, 255, 255), width=3, radius=18)
    center(draw, spec["font_lang"], text, 870, W - 120, 35, "white", stroke=3, minimum=22, spacing=12)


def scene_frame(match, spec, scene_idx):
    if scene_idx == 0:
        return cover_frame(match, spec)
    image = bg(match)
    draw = ImageDraw.Draw(image)
    header(draw, match, spec)
    center(draw, spec["font_lang"], spec["titles"][scene_idx - 1], 96, W - 42, 43, (255, 213, 65), stroke=4, minimum=24)
    base.draw_panel(draw, (48, 166, W - 48, 230), fill=(0, 0, 0), outline=match["accent"], width=4, radius=14)
    center(draw, spec["font_lang"], match["short_score"][lang_key(spec)], 180, W - 100, 31, "white", stroke=3, minimum=18)
    if scene_idx == 1:
        draw_timeline(draw, match)
    elif scene_idx == 2:
        draw_pitch(draw, match)
    else:
        draw_stats(draw, match)
    body_box(draw, spec, spec["bodies"][scene_idx - 1])
    base.draw_panel(draw, (64, 1086, W - 64, 1164), fill=(0, 0, 0), outline=(255, 213, 65), width=4, radius=15)
    center(draw, "en", "GOAL SCENE BREAKDOWN", 1108, W - 140, 29, (255, 213, 65), stroke=2, minimum=17)
    return image


def make_video(match, lang, spec, durations):
    temp = match["out_dir"] / f"_{lang}_video_only.mp4"
    frames = [scene_frame(match, spec, min(idx, 3)) for idx in range(len(durations))]
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        for idx, duration in enumerate(durations):
            source = frames[idx]
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                zoom = 1.0 + 0.007 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = source.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                writer.append_data(np.asarray(frame.crop((left, top, left + W, top + H))))
    finally:
        writer.close()
    scene_frame(match, spec, 0).save(match["out_dir"] / f"worldcup_iq_{match['number']}_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def concatenate(out_dir, lang, audio_paths):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    combined = out_dir / f"_{lang}_scenes_combined.m4a"
    cmd = [ffmpeg, "-y"]
    for path in audio_paths:
        cmd += ["-i", str(path)]
    filters, labels = [], []
    for idx in range(len(audio_paths)):
        label = f"s{idx}"
        pad = "apad=pad_dur=0.18" if idx < len(audio_paths) - 1 else "anull"
        filters.append(f"[{idx}:a]{pad}[{label}]")
        labels.append(f"[{label}]")
    filters.append(f"{''.join(labels)}concat=n={len(audio_paths)}:v=0:a=1[outa]")
    cmd += ["-filter_complex", ";".join(filters), "-map", "[outa]", "-c:a", "aac", "-b:a", "160k", str(combined)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for path in audio_paths:
        path.unlink(missing_ok=True)
    return combined


def mux(match, spec, video, audio):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    output = match["out_dir"] / f"worldcup_iq_{match['number']}_{spec['suffix']}_openai_tts_synced.mp4"
    subprocess.run([ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(output)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    return output


def write_outputs(match, timing):
    out_dir = match["out_dir"]
    for spec in match["lang"].values():
        path = out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_upload_text.txt"
        validate_text_integrity(spec["upload_text"], label=path.name, language=spec.get("font_lang"))
        validate_required_upload_hashtags(spec["upload_text"], label=path.name)
        path.write_text(spec["upload_text"], encoding="utf-8")
    (out_dir / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "sources.md").write_text("\n".join(f"- {source}" for source in match["sources"]) + "\n", encoding="utf-8")
    write_upload_workflow_files(out_dir, timing=timing, default_schedule_time="19:30")


def render_match(api_key, match):
    out_dir = match["out_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)
    base.OUT_DIR = out_dir
    timing = {}
    for lang, spec in match["lang"].items():
        spec = dict(spec)
        spec["instructions"] = VOICE_INSTRUCTIONS[lang]
        audio_paths, audio_durations = base.create_tts_segments(api_key, lang, spec)
        durations = [duration + (0.18 if idx < len(audio_durations) - 1 else 0.0) for idx, duration in enumerate(audio_durations)]
        validate_video_duration(sum(durations), f"{out_dir.name} {lang} narration")
        video = make_video(match, lang, spec, durations)
        audio = concatenate(out_dir, lang, audio_paths)
        output = mux(match, spec, video, audio)
        duration = base.media_duration(imageio_ffmpeg.get_ffmpeg_exe(), output)
        validate_video_duration(duration, output.name)
        cursor = 0.0
        timing[lang] = []
        for idx, duration_part in enumerate(durations):
            timing[lang].append({"scene": idx + 1, "start_seconds": round(cursor, 2), "end_seconds": round(cursor + duration_part, 2), "duration_seconds": round(duration_part, 2), "narration": spec["tts_segments"][idx]})
            cursor += duration_part
        print(f"  -> {output.name} ({duration:.2f}s)")
    write_outputs(match, timing)


def main():
    api_key = base.api_key()
    selected = set(sys.argv[1:])
    for match in MATCHES:
        if selected and match["number"] not in selected and match["out_dir"].name not in selected:
            continue
        print(match["out_dir"].name)
        render_match(api_key, match)


if __name__ == "__main__":
    main()
