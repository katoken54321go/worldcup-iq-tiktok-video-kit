import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from language_fonts import resolve_font_path
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
KEY_FILE = ROOT / ".openai_key"
W, H, FPS = 720, 1280, 24
MODEL = "gpt-4o-mini-tts"
VOICE = "cedar"
DAY = "DAY 14"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "読み方は、ジョアン・ネヴェス、ヨアン・ウィサ、ハリー・ケイン、ジュード・ベリンガム、"
        "マーカス・ラッシュフォード、マルティン・バトゥリナ、ペタル・ムサ、ケイレブ・イレンキー、"
        "ダニエル・ムニョス、ルイス・ディアス、アボスベク・ファイズラエフ、ジャミントン・カンパスです。"
    ),
    "zh": "请用清晰、热烈、节奏明快的中文体育解说风格朗读，像世界杯专题节目一样制造期待感，但不要喊叫或过快。",
    "en": "Speak as a clear, energetic male World Cup sports host. Build anticipation without shouting or rushing.",
}

MATCHES = [
    {
        "number": "26",
        "key": "portugal_dr_congo",
        "out": "worldcup_iq_twentysixth_post_portugal_dr_congo",
        "teams": ("POR", "DRC"),
        "score": "PORTUGAL 1-1 DR CONGO",
        "accent": (255, 213, 65),
        "hero": "WISSA MAKES HISTORY",
        "timeline": [("6'", "JOAO NEVES", "POR"), ("45'", "YOANE WISSA", "DRC"), ("FT", "1-1", "POINT")],
        "sources": [
            "https://www.theguardian.com/football/2026/jun/17/portugal-dr-congo-world-cup-2026-group-k-match-report",
            "https://www.espn.com/soccer/report/_/gameId/760435",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "hook": "DRコンゴ、歴史的勝ち点",
                "sub": "ポルトガル 1-1 DRコンゴ",
                "titles": ["6分、ポルトガル先制", "前半終了間際、ウィサが同点", "DRコンゴが初勝ち点"],
                "bodies": ["ジョアン・ネヴェスが頭で決める\nポルトガルは理想の入り", "ヨアン・ウィサが歴史を作る\n初のW杯ゴールで流れを変える", "ポルトガルは主導権を握るも停滞\nDRコンゴが粘り切った"],
                "tts": [
                    "DRコンゴ、歴史的勝ち点！ポルトガルを1対1で止め、ワールドカップ初のポイントをつかみ取りました。",
                    "6分、ジョアン・ネヴェスのヘディングでポルトガルが先制。しかし前半終了間際、ヨアン・ウィサが同点弾。DRコンゴ初のワールドカップゴールです。",
                    "ポルトガルはボールを持ちながらテンポを上げ切れず、終盤も崩し切れませんでした。これはDRコンゴの粘りと集中力が生んだ、価値ある1ポイントです。",
                ],
                "upload": "DRコンゴがポルトガルを1-1で止め、ワールドカップ初の勝ち点を獲得。ヨアン・ウィサの歴史的ゴールが大会に衝撃を与えました。\n\n#ワールドカップ #ポルトガル代表 #DRコンゴ代表 #ウィサ #サッカー解説 #W杯サッカーIQラボ " + REQUIRED_HASHTAGS,
            },
            "zh": {
                "suffix": "chinese",
                "hook": "刚果民主共和国拿到历史首分",
                "sub": "葡萄牙 1-1 刚果民主共和国",
                "titles": ["第6分钟葡萄牙领先", "维萨扳平比分", "历史性的1分"],
                "bodies": ["若昂·内维斯头球破门\n葡萄牙开局顺利", "约安·维萨打入队史世界杯首球\n比赛走势被改写", "葡萄牙控球占优但节奏不足\n刚果民主共和国守住结果"],
                "tts": [
                    "刚果民主共和国拿到历史性的世界杯积分！他们一比一逼平葡萄牙，打出了坚韧的一战。",
                    "第六分钟，若昂·内维斯头球破门，葡萄牙领先。但上半场结束前，约安·维萨扳平比分，这也是刚果民主共和国队史世界杯首球。",
                    "葡萄牙控球更多，却没有真正提速。刚果民主共和国靠防守集中度和反击韧性，守住了宝贵的一分。",
                ],
                "upload": "刚果民主共和国1-1逼平葡萄牙，拿到队史世界杯首个积分。约安·维萨的进球写下历史。\n\n#世界杯 #葡萄牙队 #刚果民主共和国队 #足球解说 #世界杯足球IQ实验室 " + REQUIRED_HASHTAGS,
            },
            "en": {
                "suffix": "english",
                "hook": "DR CONGO MAKE HISTORY",
                "sub": "PORTUGAL 1-1 DR CONGO",
                "titles": ["6' Portugal lead", "Wissa levels it", "Historic point secured"],
                "bodies": ["Joao Neves heads Portugal in front\nA perfect early start", "Yoane Wissa answers before halftime\nDR Congo's first World Cup goal", "Portugal controlled the ball\nDR Congo controlled the fight"],
                "tts": [
                    "DR Congo make World Cup history! They held Portugal to a one-one draw and earned their first ever point at the tournament.",
                    "Joao Neves put Portugal ahead in the sixth minute, but Yoane Wissa answered before halftime with DR Congo's first World Cup goal.",
                    "Portugal had possession, but not enough tempo. DR Congo stayed compact, stayed brave, and took a point that means everything.",
                ],
                "upload": "DR Congo held Portugal to a 1-1 draw and earned their first ever World Cup point. Yoane Wissa's goal made history.\n\n#WorldCup #Portugal #DRCongo #Wissa #SoccerAnalysis #WorldCupIQLab " + REQUIRED_HASHTAGS,
            },
        },
    },
    {
        "number": "27",
        "key": "england_croatia",
        "out": "worldcup_iq_twentyseventh_post_england_croatia",
        "teams": ("ENG", "CRO"),
        "score": "ENGLAND 4-2 CROATIA",
        "accent": (255, 213, 65),
        "hero": "KANE BRACE",
        "timeline": [("12'", "KANE PEN", "ENG"), ("42'", "KANE", "ENG"), ("47'", "BELLINGHAM", "ENG"), ("85'", "RASHFORD", "ENG")],
        "sources": [
            "https://www.englandfootball.com/england/mens-senior-team/fixtures-results/2025-26/World-Cup/england-v-croatia-fifa-world-cup-wednesday-17-june-2026-match-centre",
            "https://www.espn.co.uk/football/story/_/id/49097138/england-croatia-live-world-cup-2026-latest-updates-commentary-score-result",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "hook": "イングランド、撃ち合い制す",
                "sub": "イングランド 4-2 クロアチア",
                "titles": ["ケインが前半2発", "クロアチアも2度追いつく", "後半、主役が畳みかける"],
                "bodies": ["12分PK、42分ヘッド\nハリー・ケインが流れを作る", "バトゥリナとムサが反撃\n前半は2-2の大熱戦", "ベリンガム、ラッシュフォード\n決定力で勝ち切る"],
                "tts": [
                    "イングランド、撃ち合いを制す！クロアチアを4対2で下し、初戦から強烈な勝ち点3です。",
                    "ハリー・ケインが12分のPK、42分のヘディングで2発。ただクロアチアもマルティン・バトゥリナ、ペタル・ムサで2度追いつきます。",
                    "それでも後半開始直後にジュード・ベリンガム、終盤にマーカス・ラッシュフォード。守備の課題は残しても、攻撃力は本物です。",
                ],
                "upload": "イングランドがクロアチアとの撃ち合いを4-2で制しました。ケイン2発、ベリンガム、ラッシュフォードで強烈な白星発進。\n\n#ワールドカップ #イングランド代表 #クロアチア代表 #ケイン #ベリンガム #サッカー解説 #W杯サッカーIQラボ " + REQUIRED_HASHTAGS,
            },
            "zh": {
                "suffix": "chinese",
                "hook": "英格兰4-2赢下强强对话",
                "sub": "英格兰 4-2 克罗地亚",
                "titles": ["凯恩上半场梅开二度", "克罗地亚两次追平", "英格兰下半场爆发"],
                "bodies": ["点球加头球\n凯恩撑起进攻核心", "巴图里纳和穆萨回应\n上半场二比二", "贝林厄姆与拉什福德破门\n英格兰拿下三分"],
                "tts": [
                    "英格兰打赢强强对话！他们四比二击败克罗地亚，世界杯首战就拿到关键三分。",
                    "哈里·凯恩上半场点球和头球各进一球。但克罗地亚也很顽强，巴图里纳和佩塔尔·穆萨两次扳平。",
                    "下半场，贝林厄姆很快帮助英格兰再次领先，最后拉什福德锁定胜局。防守仍有问题，但英格兰的火力非常强。",
                ],
                "upload": "英格兰4-2击败克罗地亚。凯恩梅开二度，贝林厄姆和拉什福德破门，首战拿下关键三分。\n\n#世界杯 #英格兰队 #克罗地亚队 #凯恩 #贝林厄姆 #足球解说 #世界杯足球IQ实验室 " + REQUIRED_HASHTAGS,
            },
            "en": {
                "suffix": "english",
                "hook": "ENGLAND WIN A SIX-GOAL FIGHT",
                "sub": "ENGLAND 4-2 CROATIA",
                "titles": ["Kane scores twice", "Croatia answer twice", "England finish stronger"],
                "bodies": ["A penalty and a header\nKane leads the line", "Baturina and Musa level it\nCroatia refuse to fade", "Bellingham and Rashford decide it\nA statement opening win"],
                "tts": [
                    "England win a six-goal fight! They beat Croatia four-two and opened their World Cup with a major statement.",
                    "Harry Kane scored twice in the first half, but Croatia hit back through Martin Baturina and Petar Musa to make it two-two.",
                    "Then Jude Bellingham struck right after halftime, and Marcus Rashford sealed it late. England still have defensive questions, but the attack looks dangerous.",
                ],
                "upload": "England beat Croatia 4-2 in a six-goal opener. Harry Kane scored twice, with Jude Bellingham and Marcus Rashford sealing a statement win.\n\n#WorldCup #England #Croatia #Kane #Bellingham #SoccerAnalysis #WorldCupIQLab " + REQUIRED_HASHTAGS,
            },
        },
    },
    {
        "number": "28",
        "key": "ghana_panama",
        "out": "worldcup_iq_twentyeighth_post_ghana_panama",
        "teams": ("GHA", "PAN"),
        "score": "GHANA 1-0 PANAMA",
        "accent": (255, 213, 65),
        "hero": "95' WINNER",
        "timeline": [("90+5'", "YIRENKYI", "GHA"), ("FT", "1-0", "DRAMA")],
        "sources": [
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/ghana-panama-highlights-match-report",
            "https://www.skysports.com/football/news/12309/13552730/world-cup-ghana-1-0-panama-caleb-yirenkyi-scores-95th-minute-winner-for-carlos-queiroz-s-side-in-group-l-opener",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "hook": "95分、ガーナが劇的勝利",
                "sub": "ガーナ 1-0 パナマ",
                "titles": ["均衡が続く90分", "最後にクロスが刺さる", "ガーナが勝ち点3"],
                "bodies": ["決定機は少なく、我慢の展開\nパナマも粘り強く守る", "トーマス・アサンテのクロス\nケイレブ・イレンキーが押し込む", "大会最終盤のドラマ\nグループLで大きな一勝"],
                "tts": [
                    "ガーナ、95分の劇的決勝弾！パナマを1対0で下し、苦しい試合から勝ち点3をもぎ取りました。",
                    "試合は長く動かず、チャンスも限られました。それでも後半アディショナルタイム、ブランドン・トーマス・アサンテのクロスに、ケイレブ・イレンキー。",
                    "最後の最後で勝負を決めたガーナ。派手さはなくても、こういう一勝がグループ突破の流れを変えます。",
                ],
                "upload": "ガーナが95分の劇的決勝弾でパナマに1-0勝利。ケイレブ・イレンキーが土壇場で勝ち点3をもぎ取りました。\n\n#ワールドカップ #ガーナ代表 #パナマ代表 #イレンキー #サッカー解説 #W杯サッカーIQラボ " + REQUIRED_HASHTAGS,
            },
            "zh": {
                "suffix": "chinese",
                "hook": "第95分钟绝杀",
                "sub": "加纳 1-0 巴拿马",
                "titles": ["90分钟僵局", "最后时刻传中制胜", "加纳拿下三分"],
                "bodies": ["机会不多，节奏胶着\n巴拿马防守非常顽强", "托马斯-阿桑特送出传中\n凯莱布·伊伦基完成绝杀", "一场不华丽但关键的胜利\n加纳赢在最后一秒"],
                "tts": [
                    "加纳第九十五分钟绝杀！他们一比零击败巴拿马，在艰难比赛中抢下三分。",
                    "比赛大部分时间都很胶着，真正的机会并不多。但补时阶段，布兰登·托马斯-阿桑特送出传中，凯莱布·伊伦基完成致命一击。",
                    "这不是最华丽的胜利，却可能是小组赛最关键的三分。加纳把耐心坚持到了最后。",
                ],
                "upload": "加纳第95分钟绝杀巴拿马，1-0拿下世界杯首战。凯莱布·伊伦基在最后时刻打进关键球。\n\n#世界杯 #加纳队 #巴拿马队 #足球解说 #世界杯足球IQ实验室 " + REQUIRED_HASHTAGS,
            },
            "en": {
                "suffix": "english",
                "hook": "GHANA WIN IT IN THE 95TH",
                "sub": "GHANA 1-0 PANAMA",
                "titles": ["A tight, tense match", "The late cross arrives", "Ghana steal all three"],
                "bodies": ["Few clear chances\nPanama defend with discipline", "Thomas-Asante delivers\nCaleb Yirenkyi finishes", "A late winner can change a group\nGhana take a huge step"],
                "tts": [
                    "Ghana win it in the 95th minute! They beat Panama one-nil and stole three huge points at the death.",
                    "For most of the match, chances were limited and Panama defended with real discipline. Then Brandon Thomas-Asante delivered, and Caleb Yirenkyi finished.",
                    "It was not flashy, but it was massive. In a tight group, a last-gasp winner like this can change everything.",
                ],
                "upload": "Ghana beat Panama 1-0 with a 95th-minute winner from Caleb Yirenkyi. A tense match, a late cross, and three massive points.\n\n#WorldCup #Ghana #Panama #Yirenkyi #SoccerAnalysis #WorldCupIQLab " + REQUIRED_HASHTAGS,
            },
        },
    },
    {
        "number": "29",
        "key": "uzbekistan_colombia",
        "out": "worldcup_iq_twentyninth_post_uzbekistan_colombia",
        "teams": ("UZB", "COL"),
        "score": "UZBEKISTAN 1-3 COLOMBIA",
        "accent": (255, 213, 65),
        "hero": "DIAZ GOAL + ASSIST",
        "timeline": [("40'", "MUNOZ", "COL"), ("60'", "FAYZULLAEV", "UZB"), ("65'", "DIAZ", "COL"), ("90+'", "CAMPAZ", "COL")],
        "sources": [
            "https://www.theguardian.com/football/live/2026/jun/18/fifa-world-cup-2026-live-uzbekistan-v-colombia-updates-uzb-vs-col-group-k-match-score-latest",
            "https://www.aljazeera.com/sports/2026/6/18/colombia-uzbekistan-fifa-world-cup-2026-luis-diaz-munoz-campaz-fayzullaev",
            "https://www.espn.com/soccer/report?gameId=760436",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "hook": "コロンビア、経験値で勝つ",
                "sub": "ウズベキスタン 1-3 コロンビア",
                "titles": ["ムニョスが先制", "ウズベキスタン初ゴール", "ディアスが即座に奪い返す"],
                "bodies": ["ルイス・ディアスのアシスト\nダニエル・ムニョスが仕留める", "ファイズラエフが歴史的同点弾\n初出場国が勢いを出す", "5分後にディアスが勝ち越し\n最後はカンパスが締める"],
                "tts": [
                    "コロンビア、初出場ウズベキスタンを3対1で下す！苦しみながらも、勝負所の決定力で上回りました。",
                    "40分、ルイス・ディアスの関与からダニエル・ムニョスが先制。しかし60分、アボスベク・ファイズラエフがウズベキスタン初のワールドカップゴール。",
                    "ただ、ここからがコロンビアの経験値。65分にルイス・ディアスが勝ち越し、終盤にジャミントン・カンパス。グループKで大きな白星です。",
                ],
                "upload": "コロンビアがウズベキスタンを3-1で撃破。ウズベキスタンは初のW杯ゴールを決めましたが、ルイス・ディアスが勝負を動かしました。\n\n#ワールドカップ #コロンビア代表 #ウズベキスタン代表 #ルイスディアス #サッカー解説 #W杯サッカーIQラボ " + REQUIRED_HASHTAGS,
            },
            "zh": {
                "suffix": "chinese",
                "hook": "哥伦比亚3-1击败乌兹别克斯坦",
                "sub": "乌兹别克斯坦 1-3 哥伦比亚",
                "titles": ["穆尼奥斯首开纪录", "乌兹别克斯坦历史首球", "迪亚斯立刻回应"],
                "bodies": ["路易斯·迪亚斯参与进攻\n穆尼奥斯完成破门", "法伊祖拉耶夫扳平比分\n世界杯新军写下历史", "五分钟后迪亚斯再度领先\n坎帕斯补时锁定胜局"],
                "tts": [
                    "哥伦比亚三比一击败乌兹别克斯坦！面对世界杯新军，他们靠关键时刻的效率拿下胜利。",
                    "第四十分钟，路易斯·迪亚斯制造机会，丹尼尔·穆尼奥斯破门。但第六十分钟，阿博斯别克·法伊祖拉耶夫打进乌兹别克斯坦队史世界杯首球。",
                    "可哥伦比亚回应非常快。第六十五分钟迪亚斯再次领先，补时阶段坎帕斯锁定胜局。小组K的主动权，先到了哥伦比亚手里。",
                ],
                "upload": "哥伦比亚3-1击败乌兹别克斯坦。乌兹别克斯坦打入队史世界杯首球，但路易斯·迪亚斯一传一射改变比赛。\n\n#世界杯 #哥伦比亚队 #乌兹别克斯坦队 #路易斯迪亚斯 #足球解说 #世界杯足球IQ实验室 " + REQUIRED_HASHTAGS,
            },
            "en": {
                "suffix": "english",
                "hook": "COLOMBIA TAKE CONTROL",
                "sub": "UZBEKISTAN 1-3 COLOMBIA",
                "titles": ["Munoz opens it", "Uzbekistan make history", "Diaz answers fast"],
                "bodies": ["Luis Diaz helps create the opener\nDaniel Munoz finishes", "Fayzullaev scores Uzbekistan's first\nA huge World Cup moment", "Diaz restores the lead five minutes later\nCampaz seals it late"],
                "tts": [
                    "Colombia take control of Group K! They beat Uzbekistan three-one, but the debutants made them work for it.",
                    "Daniel Munoz opened the scoring after Luis Diaz helped create the chance. Then Abbosbek Fayzullaev scored Uzbekistan's first ever World Cup goal.",
                    "But Colombia responded like an experienced side. Luis Diaz restored the lead five minutes later, and Jaminton Campaz sealed it in stoppage time.",
                ],
                "upload": "Colombia beat Uzbekistan 3-1. Uzbekistan scored their first ever World Cup goal, but Luis Diaz answered with a goal and an assist.\n\n#WorldCup #Colombia #Uzbekistan #LuisDiaz #SoccerAnalysis #WorldCupIQLab " + REQUIRED_HASHTAGS,
            },
        },
    },
]

FONT_PATH = resolve_font_path("ja")


@lru_cache(maxsize=None)
def _font(path, size):
    return ImageFont.truetype(path, size=size)


def set_font(lang):
    global FONT_PATH
    FONT_PATH = resolve_font_path(lang)


def font(size):
    return _font(str(FONT_PATH), size)


def api_key():
    if os.environ.get("OPENAI_API_KEY"):
        return os.environ["OPENAI_API_KEY"].strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text(encoding="utf-8").strip()
    raise SystemExit("OPENAI_API_KEY or .openai_key is required.")


def media_duration(ffmpeg, path):
    result = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], text=True, capture_output=True)
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    h, m, s = match.groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def size(draw, text, fnt, stroke=0, spacing=7):
    b = draw.multiline_textbbox((0, 0), text, font=fnt, stroke_width=stroke, spacing=spacing)
    return b[2] - b[0], b[3] - b[1]


def wrap(draw, text, fnt, max_width, max_lines=2, stroke=3):
    lines = []
    for hard in str(text).splitlines():
        compact = " " not in hard
        current = ""
        for token in (hard.split(" ") if " " in hard else list(hard)):
            sep = "" if compact or not current else " "
            cand = current + sep + token
            if size(draw, cand, fnt, stroke=stroke)[0] <= max_width or not current:
                current = cand
            else:
                lines.append(current)
                current = token
                if len(lines) >= max_lines:
                    return "\n".join(lines)
        if current:
            lines.append(current)
    return "\n".join(lines[:max_lines])


def fitted(draw, text, max_width, start, minimum=16, stroke=3, max_lines=1):
    for s in range(start, minimum - 1, -2):
        f = font(s)
        wrapped = str(text) if max_lines == 1 else wrap(draw, text, f, max_width, max_lines, stroke)
        if size(draw, wrapped, f, stroke=stroke)[0] <= max_width:
            return f, wrapped
    f = font(minimum)
    return f, str(text) if max_lines == 1 else wrap(draw, text, f, max_width, max_lines, stroke)


def center(draw, text, y, fnt, fill=(255, 255, 255), stroke=3, spacing=7):
    w, _ = size(draw, text, fnt, stroke=stroke, spacing=spacing)
    draw.multiline_text(((W - w) / 2, y), text, font=fnt, fill=fill, spacing=spacing, align="center", stroke_width=stroke, stroke_fill=(0, 0, 0))


def bg(draw):
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 7 * t), int(16 + 44 * t), int(20 + 34 * t)))
    draw.rectangle((0, 760, W, H), fill=(4, 64, 42))
    for x in range(-140, W + 120, 64):
        draw.line((x, 805, x - 170, H), fill=(69, 150, 88), width=1)
    for y in range(835, H, 72):
        draw.line((0, y, W, y), fill=(69, 150, 88), width=1)
    draw.arc((-80, 810, W + 80, 1120), 205, 335, fill=(215, 245, 226), width=3)


def header(draw, spec):
    draw.rectangle((0, 0, W, 66), fill=(0, 0, 0))
    footer = spec.get("footer") or ("W杯サッカーIQラボ" if spec["suffix"] == "japanese" else "世界杯足球IQ实验室" if spec["suffix"] == "chinese" else "World Cup IQ Lab")
    draw.text((24, 18), footer, font=font(24), fill=(240, 240, 240))
    tw = size(draw, DAY, font(24), stroke=1)[0]
    draw.text((W - tw - 24, 18), DAY, font=font(24), fill=(255, 213, 65), stroke_width=1, stroke_fill=(0, 0, 0))


def flag(draw, code, box):
    colors = {
        "POR": [(0, 102, 0), (255, 0, 0)],
        "DRC": [(0, 149, 214), (244, 210, 0), (206, 17, 38)],
        "ENG": [(255, 255, 255), (200, 16, 46)],
        "CRO": [(255, 255, 255), (23, 85, 167), (237, 28, 36)],
        "GHA": [(206, 17, 38), (252, 209, 22), (0, 107, 63)],
        "PAN": [(255, 255, 255), (0, 51, 160), (210, 16, 52)],
        "UZB": [(0, 153, 204), (255, 255, 255), (30, 181, 58)],
        "COL": [(252, 209, 22), (0, 56, 168), (206, 17, 38)],
    }
    x1, y1, x2, y2 = box
    c = colors[code]
    if len(c) == 2:
        draw.rectangle((x1, y1, (x1 + x2) / 2, y2), fill=c[0])
        draw.rectangle(((x1 + x2) / 2, y1, x2, y2), fill=c[1])
    elif code == "ENG":
        draw.rectangle(box, fill=(255, 255, 255))
        draw.rectangle((x1 + 38, y1, x1 + 54, y2), fill=c[1])
        draw.rectangle((x1, y1 + 22, x2, y1 + 36), fill=c[1])
    else:
        h = (y2 - y1) / 3
        for i, col in enumerate(c[:3]):
            draw.rectangle((x1, y1 + i * h, x2, y1 + (i + 1) * h), fill=col)
    draw.rounded_rectangle(box, radius=3, outline=(255, 255, 255), width=2)


def pitch(draw, match, scene_idx):
    x1, y1, x2, y2 = 372, 242, 680, 630
    draw.rounded_rectangle((x1, y1, x2, y2), radius=10, fill=(20, 112, 69), outline=(230, 245, 230), width=4)
    draw.line(((x1 + x2) / 2, y1, (x1 + x2) / 2, y2), fill=(230, 245, 230), width=2)
    draw.ellipse(((x1 + x2) / 2 - 37, (y1 + y2) / 2 - 37, (x1 + x2) / 2 + 37, (y1 + y2) / 2 + 37), outline=(230, 245, 230), width=2)
    draw.rectangle((x2 - 50, y1 + 126, x2, y2 - 126), outline=(230, 245, 230), width=2)
    patterns = [((.22, .48), (.76, .42)), ((.80, .55), (.28, .48)), ((.30, .68), (.78, .46)), ((.85, .25), (.75, .42))]
    for i, (a, b) in enumerate(patterns[: scene_idx + 1]):
        sx, sy = x1 + a[0] * (x2 - x1), y1 + a[1] * (y2 - y1)
        ex, ey = x1 + b[0] * (x2 - x1), y1 + b[1] * (y2 - y1)
        color = match["accent"] if i % 2 == 0 else (255, 255, 255)
        draw.line((sx, sy, ex, ey), fill=color, width=6)
        draw.ellipse((sx - 11, sy - 11, sx + 11, sy + 11), fill=(57, 127, 236), outline=(255, 255, 255), width=3)
        draw.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=(238, 58, 68), outline=(255, 255, 255), width=3)


def frame(match, spec, idx):
    set_font("ja" if spec["suffix"] == "japanese" else "zh" if spec["suffix"] == "chinese" else "en")
    im = Image.new("RGB", (W, H), (4, 14, 18))
    draw = ImageDraw.Draw(im)
    bg(draw)
    header(draw, spec)
    flag(draw, match["teams"][0], (70, 150, 174, 214))
    flag(draw, match["teams"][1], (546, 150, 650, 214))
    sf, score = fitted(draw, match["score"], 500, 34, 18, stroke=3)
    center(draw, score, 166, sf, fill=(255, 255, 255), stroke=3)

    if idx == 0:
        hf, hook = fitted(draw, spec["hook"], 650, 58, 28, stroke=5, max_lines=2)
        center(draw, hook, 310, hf, fill=match["accent"], stroke=5)
        subf, sub = fitted(draw, spec["sub"], 650, 42, 22, stroke=4)
        center(draw, sub, 442, subf, fill=(255, 255, 255), stroke=4)
        draw.rounded_rectangle((56, 742, W - 56, 936), radius=18, fill=(0, 0, 0), outline=match["accent"], width=4)
        hf2, hero = fitted(draw, match["hero"], 560, 45, 24, stroke=3, max_lines=1)
        center(draw, hero, 790, hf2, fill=match["accent"], stroke=3)
        center(draw, "MATCHDAY 14", 858, font(31), fill=(255, 255, 255), stroke=3)
        return im

    tf, title = fitted(draw, spec["titles"][idx - 1], 650, 42, 23, stroke=4, max_lines=2)
    center(draw, title, 84, tf, fill=match["accent"], stroke=4)
    pitch(draw, match, idx - 1)
    draw.rounded_rectangle((42, 245, 338, 630), radius=14, fill=(0, 0, 0), outline=match["accent"], width=4)
    for n, item in enumerate(match["timeline"][:4]):
        y = 284 + n * 76
        draw.text((66, y), item[0], font=font(25), fill=match["accent"], stroke_width=2, stroke_fill=(0, 0, 0))
        lf, lab = fitted(draw, item[1], 190, 24, 13, stroke=2)
        draw.text((138, y), lab, font=lf, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    body = spec["bodies"][idx - 1]
    draw.rounded_rectangle((50, 796, W - 50, 1038), radius=16, fill=(0, 0, 0), outline=(255, 255, 255), width=3)
    bf, wrapped = fitted(draw, body, 570, 34, 23, stroke=3, max_lines=3)
    center(draw, wrapped, 850, bf, fill=(255, 255, 255), stroke=3, spacing=11)
    draw.text((W - 172, H - 28), "Sources: FIFA / major media", font=font(13), fill=(230, 230, 230))
    return im


def create_tts(api, out_dir, lang, spec):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    paths, durations = [], []
    for i, text in enumerate(spec["tts"]):
        path = out_dir / f"_{lang}_scene_{i}.mp3"
        payload = {"model": MODEL, "voice": VOICE, "input": text, "instructions": VOICE_INSTRUCTIONS[lang], "response_format": "mp3"}
        req = urllib.request.Request(
            "https://api.openai.com/v1/audio/speech",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Authorization": f"Bearer {api}", "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                path.write_bytes(resp.read())
        except urllib.error.HTTPError as exc:
            print(f"TTS failed HTTP {exc.code}", file=sys.stderr)
            print(exc.read().decode("utf-8", errors="replace")[:1000], file=sys.stderr)
            raise
        paths.append(path)
        durations.append(media_duration(ffmpeg, path))
    return paths, durations


def concat_audio(out_dir, lang, paths):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    out = out_dir / f"_{lang}_combined.m4a"
    cmd = [ffmpeg, "-y"]
    for p in paths:
        cmd += ["-i", str(p)]
    labels, filters = [], []
    for i in range(len(paths)):
        label = f"s{i}"
        filters.append(f"[{i}:a]{'apad=pad_dur=0.16' if i < len(paths)-1 else 'anull'}[{label}]")
        labels.append(f"[{label}]")
    filters.append(f"{''.join(labels)}concat=n={len(paths)}:v=0:a=1[outa]")
    cmd += ["-filter_complex", ";".join(filters), "-map", "[outa]", "-c:a", "aac", "-b:a", "160k", str(out)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for p in paths:
        p.unlink(missing_ok=True)
    return out


def make_video(match, spec, durations, out_dir):
    temp = out_dir / f"_{spec['suffix']}_video_only.mp4"
    frames = [frame(match, spec, i) for i in range(len(durations))]
    writer = imageio.get_writer(temp, fps=FPS, codec="libx264", quality=8, macro_block_size=1, output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    try:
        for i, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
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
    frames[0].save(out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(out_dir, match, spec, video, audio):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    out = out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_openai_tts_synced.mp4"
    subprocess.run([ffmpeg, "-y", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "-shortest", str(out)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for p in (video, audio):
        for _ in range(5):
            try:
                p.unlink(missing_ok=True)
                break
            except PermissionError:
                time.sleep(0.3)
    return out


def write_support(match, out_dir, timing):
    for spec in match["lang"].values():
        p = out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_upload_text.txt"
        p.write_text(spec["upload"], encoding="utf-8")
        if REQUIRED_HASHTAGS not in spec["upload"]:
            raise RuntimeError(f"Required hashtags missing: {p.name}")
    (out_dir / "sources.md").write_text("\n".join(f"- {u}" for u in match["sources"]) + "\n", encoding="utf-8")
    (out_dir / "timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_upload_workflow_files(out_dir, timing=timing, default_schedule_time="19:30")


def run():
    api = api_key()
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    for match in MATCHES:
        out_dir = ROOT / "outputs" / match["out"]
        out_dir.mkdir(parents=True, exist_ok=True)
        timing = {}
        for lang, spec in match["lang"].items():
            print(f"Generating {match['key']} {lang}...")
            parts, audio_durations = create_tts(api, out_dir, lang, spec)
            durations = [audio_durations[0]] + [d + 0.16 for d in audio_durations[1:]]
            audio = concat_audio(out_dir, lang, parts)
            video = make_video(match, spec, durations, out_dir)
            final = mux(out_dir, match, spec, video, audio)
            duration = media_duration(ffmpeg, final)
            validate_video_duration(duration, final.name)
            cursor = 0.0
            timing[lang] = []
            for i, d in enumerate(durations):
                timing[lang].append({"scene": i + 1, "start_seconds": round(cursor, 2), "end_seconds": round(cursor + d, 2)})
                cursor += d
            print(f"  -> {final.name} ({duration:.2f}s)")
        write_support(match, out_dir, timing)
        print(f"Done: {out_dir}")


if __name__ == "__main__":
    run()
