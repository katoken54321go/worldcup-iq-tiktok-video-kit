import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_match_scorer_terms,
    validate_round_of_32_winner_advances_to_round_of_16,
)


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day27_three_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 27"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名はハリー・ケイン、シペンガ、ティーレマンス、ルカク、バログン、ティルマンを自然な日本語で明瞭に読んでください。"
    ),
    "zh": (
        "请使用明亮、有热量、清晰的中文体育主持人口吻。节奏要有世界杯节目感，"
        "但不要喊叫，也不要过快。开头第一句要特别有冲击力。人名请自然清楚地朗读。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong and pronounce player names carefully."
    ),
}


MATCHES = [
    {
        "number": "89",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightyninth_post_england_dr_congo",
        "score": "ENGLAND 2-1 DR CONGO",
        "short_score": {"ja": "イングランド 2-1 DRコンゴ", "zh": "英格兰2比1民主刚果", "en": "England 2-1 DR Congo"},
        "hero_name": "HARRY KANE",
        "hero_asset": ASSET_DIR / "harry_kane.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (238, 32, 48),
        "secondary": (255, 255, 255),
        "expected_goals": [("7'", "CIPENGA"), ("75'", "KANE"), ("86'", "KANE")],
        "goal_events": [("7'", "CIPENGA"), ("75'", "KANE"), ("86'", "KANE")],
        "events": [("7'", "CIPENGA"), ("75'", "KANE"), ("86'", "KANE"), ("R16", "ENGLAND")],
        "pitch_events": [
            ("CIPENGA 7'", (0.28, 0.46), (0.92, 0.48), "white"),
            ("KANE HEADER", (0.66, 0.34), (0.94, 0.47), "accent"),
            ("KANE 86'", (0.54, 0.60), (0.93, 0.52), "accent"),
        ],
        "stats": [("7'", "CIPENGA"), ("75'", "KANE"), ("86'", "KANE"), ("R16", "ENGLAND")],
        "sources": [
            "England Football report: https://www.englandfootball.com/england/mens-senior-team/fixtures-results/2025-26/World-Cup/england-v-dr-congo-fifa-world-cup-wednesday-1-july-2026-match-centre",
            "AS live summary: https://en.as.com/soccer/world-cup/england-vs-dr-congo-live-online-score-stats-goals-updates-world-cup-2026-f202607-d/",
            "Harry Kane image: https://commons.wikimedia.org/wiki/File:Harry_Kane_2023.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ケイン、終盤2発で逆転！",
                "cover_text": "75分と86分\nイングランド救出",
                "titles": ["7分、DRコンゴが先制", "75分、ケインが同点", "86分、ケインが決め切る"],
                "bodies": [
                    "シペンガが早々に一撃\nイングランドは苦しい入り",
                    "終盤にケインが頭で同点\n流れを一気に変える",
                    "86分、ボックス内から決勝弾\nイングランドがベスト16へ",
                ],
                "tts_segments": [
                    "ケイン、終盤二発で逆転です！イングランドがDRコンゴを二対一で破り、ベストじゅうろくへ進みました。",
                    "開始ななふん、シペンガが先制。DRコンゴが一気に試合を動かし、イングランドは追う展開になります。",
                    "しかしななじゅうごふん、ハリー・ケインが同点弾。そしてはちじゅうろっぷん、もう一度ケインが決め切ります。",
                    "苦しい試合をエースが救いました。イングランドはメキシコとのラウンドオブじゅうろくへ進出です。",
                ],
                "upload_text": (
                    "イングランド 2-1 DRコンゴ\n\n"
                    "7分にシペンガが先制しましたが、75分と86分にハリー・ケインが連続ゴール。\n"
                    "イングランドが逆転でベスト16へ進みました。\n\n"
                    "#イングランド代表 #DRコンゴ代表 #ハリーケイン #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "凯恩最后阶段双响逆转",
                "cover_text": "第75和86分钟\n英格兰惊险晋级",
                "titles": ["第7分钟刚果先破门", "第75分钟凯恩扳平", "第86分钟凯恩绝杀"],
                "bodies": [
                    "西彭加早早破门\n英格兰陷入被动",
                    "比赛尾声凯恩头球扳平\n英格兰重新找回节奏",
                    "第86分钟凯恩再进\n英格兰进入16强",
                ],
                "tts_segments": [
                    "凯恩最后阶段梅开二度，英格兰二比一逆转民主刚果，晋级世界杯十六强。",
                    "第7分钟，西彭加为民主刚果首开纪录，英格兰很早就进入追分局面。",
                    "但第75分钟，哈里 凯恩扳平比分。第86分钟，凯恩再次完成终结，帮助英格兰反超。",
                    "这是一场艰难的逆转。英格兰依靠队长的关键进球，进入十六强。",
                ],
                "upload_text": (
                    "英格兰2比1民主刚果\n\n"
                    "第7分钟西彭加先拔头筹，但凯恩在第75分钟和第86分钟连续破门。\n"
                    "英格兰完成逆转，晋级世界杯16强。\n\n"
                    "#英格兰队 #民主刚果队 #凯恩 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Kane saves England late!",
                "cover_text": "75' + 86'\nKANE TURNS IT AROUND",
                "titles": ["Cipenga shocked England", "Kane levelled it late", "Kane won it in the 86th"],
                "bodies": [
                    "Cipenga struck in the 7th\nDR Congo put England under pressure",
                    "Kane headed England level\nThe match turned in the final stretch",
                    "Then Kane struck again in the 86th\nEngland reach the Round of 16",
                ],
                "tts_segments": [
                    "Kane saves England late! England beat DR Congo two one, and move into the Round of 16.",
                    "In the seventh minute, Brian Cipenga gave DR Congo the lead, and England were forced to chase the match.",
                    "But in the seventy fifth minute, Harry Kane equalized. In the eighty sixth, Kane struck again to complete the comeback.",
                    "It was not comfortable, but England survived. Their next stop is a Round of 16 clash with Mexico.",
                ],
                "upload_text": (
                    "England 2-1 DR Congo.\n\n"
                    "Brian Cipenga scored in the 7th minute, but Harry Kane answered in the 75th and 86th to rescue England.\n"
                    "England move into the Round of 16.\n\n"
                    "#England #DRCongo #HarryKane #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "90",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetieth_post_belgium_senegal",
        "score": "BELGIUM 3-2 SENEGAL AET",
        "short_score": {"ja": "ベルギー 3-2 セネガル 延長", "zh": "比利时3比2塞内加尔 加时", "en": "Belgium 3-2 Senegal AET"},
        "hero_name": "YOURI TIELEMANS",
        "hero_asset": ASSET_DIR / "youri_tielemans.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 213, 65),
        "secondary": (218, 32, 48),
        "expected_goals": [("24'", "DIARRA"), ("51'", "SARR"), ("86'", "LUKAKU"), ("89'", "TIELEMANS"), ("120+5'", "TIELEMANS")],
        "goal_events": [("24'", "DIARRA"), ("51'", "SARR"), ("86'", "LUKAKU"), ("89'", "TIELEMANS"), ("120+5'", "TIELEMANS")],
        "events": [("24'", "DIARRA"), ("51'", "SARR"), ("86'", "LUKAKU"), ("89'", "TIELEMANS"), ("120+5'", "TIELEMANS PEN")],
        "pitch_events": [
            ("SEN 0-2", (0.26, 0.48), (0.88, 0.48), "white"),
            ("LUKAKU 86'", (0.56, 0.60), (0.94, 0.50), "accent"),
            ("TIELEMANS PEN", (0.72, 0.54), (0.95, 0.54), "accent"),
        ],
        "stats": [("0-2", "DOWN"), ("86'", "LUKAKU"), ("120+5", "PEN"), ("R16", "BELGIUM")],
        "sources": [
            "ESPN report: https://africa.espn.com/football/match/_/gameId/760493/senegal-belgium",
            "NDTV highlights: https://sports.ndtv.com/fifa-world-cup-2026/belgium-vs-senegal-live-score-fifa-world-cup-2026-bel-vs-sen-live-updates-11714898",
            "Youri Tielemans image: https://commons.wikimedia.org/wiki/File:Youri_Tielemans_USMNT_v_Belgium_Mar_28_2026-20_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ベルギー、0-2から大逆転！",
                "cover_text": "120+5分PK\nティーレマンスが救う",
                "titles": ["セネガルが2点リード", "86分からベルギー反撃", "延長最後にPK決着"],
                "bodies": [
                    "ディアラとサールで0-2\nベルギーは崖っぷち",
                    "86分ルカク、89分ティーレマンス\n3分間で試合を振り出しへ",
                    "120+5分、VAR後のPK\nティーレマンスが決めて16強へ",
                ],
                "tts_segments": [
                    "ベルギー、ゼロ対二から大逆転です！セネガルを延長三対二で破り、ベストじゅうろくへ進みました。",
                    "二十四分にディアラ、五十一分にサール。セネガルが二点を先行し、ベルギーは完全に追い込まれます。",
                    "しかし八十六分にルカク、八十九分にティーレマンス。わずか三分でベルギーが試合を戻します。",
                    "そして延長百二十分プラス五分、ティーレマンスがPKを決める。ベルギーが劇的にラウンドオブじゅうろくへ進出です。",
                ],
                "upload_text": (
                    "ベルギー 3-2 セネガル 延長\n\n"
                    "24分ディアラ、51分サールでセネガルが2点先行。\n"
                    "しかし86分ルカク、89分ティーレマンス、そして120+5分にティーレマンスのPK。\n"
                    "ベルギーが大逆転でベスト16へ進みました。\n\n"
                    "#ベルギー代表 #セネガル代表 #ティーレマンス #ルカク #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "比利时0比2落后完成逆转",
                "cover_text": "120+5分钟点球\n蒂勒曼斯绝杀",
                "titles": ["塞内加尔先领先两球", "比利时86分钟开始反扑", "加时最后点球决胜"],
                "bodies": [
                    "迪亚拉和萨尔先后破门\n比利时被逼到绝境",
                    "卢卡库第86分钟扳回\n蒂勒曼斯第89分钟追平",
                    "第120+5分钟点球命中\n比利时进入16强",
                ],
                "tts_segments": [
                    "比利时从零比二落后完成大逆转。三比二击败塞内加尔，晋级世界杯十六强。",
                    "第24分钟迪亚拉破门，第51分钟萨尔再进一球，塞内加尔一度两球领先。",
                    "但第86分钟卢卡库追回一球，第89分钟蒂勒曼斯头球扳平，比利时把比赛拖入加时。",
                    "加时最后阶段，第120加5分钟，蒂勒曼斯罚进点球。比利时完成惊险晋级。",
                ],
                "upload_text": (
                    "比利时3比2塞内加尔 加时\n\n"
                    "迪亚拉和萨尔帮助塞内加尔两球领先，但卢卡库第86分钟破门，蒂勒曼斯第89分钟扳平。\n"
                    "第120+5分钟，蒂勒曼斯点球制胜，比利时晋级世界杯16强。\n\n"
                    "#比利时队 #塞内加尔队 #蒂勒曼斯 #卢卡库 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Belgium survive from 0-2 down!",
                "cover_text": "120+5 PENALTY\nTIELEMANS WINS IT",
                "titles": ["Senegal led by two", "Belgium struck twice in three minutes", "Tielemans won it from the spot"],
                "bodies": [
                    "Diarra and Sarr had Senegal in control\nBelgium were on the edge",
                    "Lukaku scored in the 86th\nTielemans levelled in the 89th",
                    "At 120+5, Tielemans converted\nBelgium reach the Round of 16",
                ],
                "tts_segments": [
                    "Belgium survive from two nil down! They beat Senegal three two after extra time, and reach the Round of 16.",
                    "Diarra scored in the twenty fourth, and Ismaila Sarr added another in the fifty first. Senegal were two goals up.",
                    "Then Belgium exploded late. Lukaku scored in the eighty sixth, and Tielemans headed in the equalizer in the eighty ninth.",
                    "At one hundred twenty plus five, Tielemans converted the penalty. Belgium complete the comeback and move on.",
                ],
                "upload_text": (
                    "Belgium 3-2 Senegal after extra time.\n\n"
                    "Senegal led through Diarra and Ismaila Sarr, but Lukaku scored in the 86th and Tielemans levelled in the 89th.\n"
                    "At 120+5, Tielemans converted the penalty to send Belgium into the Round of 16.\n\n"
                    "#Belgium #Senegal #YouriTielemans #RomeluLukaku #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "91",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetyfirst_post_usa_bosnia",
        "score": "USA 2-0 BOSNIA-HERZEGOVINA",
        "short_score": {"ja": "アメリカ 2-0 ボスニア・ヘルツェゴビナ", "zh": "美国2比0波黑", "en": "USA 2-0 Bosnia-Herzegovina"},
        "hero_name": "FOLARIN BALOGUN",
        "hero_asset": ASSET_DIR / "folarin_balogun.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (238, 32, 48),
        "secondary": (32, 72, 170),
        "expected_goals": [("45+1'", "BALOGUN"), ("82'", "TILLMAN")],
        "goal_events": [("45+1'", "BALOGUN"), ("82'", "TILLMAN")],
        "events": [("45+1'", "BALOGUN"), ("64'", "BALOGUN RED"), ("82'", "TILLMAN"), ("R16", "USA")],
        "pitch_events": [
            ("BALOGUN 45+1", (0.40, 0.56), (0.92, 0.48), "accent"),
            ("RED CARD", (0.58, 0.38), (0.72, 0.48), "white"),
            ("TILLMAN FK", (0.50, 0.62), (0.94, 0.50), "accent"),
        ],
        "stats": [("45+1", "BALOGUN"), ("64'", "RED"), ("82'", "TILLMAN"), ("R16", "USA")],
        "sources": [
            "theScore timeline: https://www.thescore.com/worldcup/event/93027",
            "Axios report: https://www.axios.com/2026/07/02/us-bosnia-herzegovina-world-cup-balogun",
            "Folarin Balogun image: https://commons.wikimedia.org/wiki/File:Folarin_Balogun_2022.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "アメリカ、10人で突破！",
                "cover_text": "バログン先制\nティルマンFK弾",
                "titles": ["45+1分、バログンが先制", "64分、まさかの退場", "82分、ティルマンが決める"],
                "bodies": [
                    "前半終了間際にバログン\nアメリカが先に試合を動かす",
                    "64分、バログン退場\n10人で守り切る展開へ",
                    "82分、ティルマンのFK\nアメリカが2-0で16強へ",
                ],
                "tts_segments": [
                    "アメリカ、十人で突破です！ボスニア・ヘルツェゴビナを二対ゼロで破り、ベストじゅうろくへ進みました。",
                    "前半アディショナルタイム、四十五分プラス一分。バログンが先制し、アメリカが試合を動かします。",
                    "しかし六十四分、そのバログンが退場。ここからアメリカは十人で戦う厳しい展開になります。",
                    "それでも八十二分、ティルマンのフリーキックが決まる。アメリカが粘り強く勝ち切り、ラウンドオブじゅうろくへ進出です。",
                ],
                "upload_text": (
                    "アメリカ 2-0 ボスニア・ヘルツェゴビナ\n\n"
                    "45+1分にバログンが先制。64分にバログン退場で10人になりましたが、82分にティルマンがFK弾。\n"
                    "アメリカが2-0で勝利し、ベスト16へ進みました。\n\n"
                    "#アメリカ代表 #ボスニアヘルツェゴビナ代表 #バログン #ティルマン #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "美国10人作战晋级",
                "cover_text": "巴洛贡先破门\n蒂尔曼任意球锁定",
                "titles": ["45+1分钟巴洛贡破门", "第64分钟巴洛贡被罚下", "第82分钟蒂尔曼锁定"],
                "bodies": [
                    "半场结束前巴洛贡进球\n美国先取得领先",
                    "第64分钟出现红牌\n美国少打一人继续顶住",
                    "蒂尔曼任意球破门\n美国进入世界杯16强",
                ],
                "tts_segments": [
                    "美国十人作战晋级。二比零击败波黑，进入世界杯十六强。",
                    "上半场补时第45加1分钟，巴洛贡破门，美国先取得领先。",
                    "但第64分钟，巴洛贡被红牌罚下，美国必须少打一人坚持比赛。",
                    "第82分钟，蒂尔曼任意球破门。美国顶住压力，完成淘汰赛突破。",
                ],
                "upload_text": (
                    "美国2比0波黑\n\n"
                    "第45+1分钟巴洛贡先拔头筹，第64分钟巴洛贡被罚下。\n"
                    "少打一人的美国在第82分钟由蒂尔曼任意球破门，最终晋级世界杯16强。\n\n"
                    "#美国队 #波黑队 #巴洛贡 #蒂尔曼 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "USA win with ten men!",
                "cover_text": "BALOGUN SCORED\nTILLMAN SEALED IT",
                "titles": ["Balogun scored at 45+1", "Balogun was sent off", "Tillman sealed it in the 82nd"],
                "bodies": [
                    "Balogun struck before halftime\nThe U.S. took the lead",
                    "Then came the red card in the 64th\nThe match became a survival test",
                    "Tillman's free kick made it two\nUSA reach the Round of 16",
                ],
                "tts_segments": [
                    "The United States win with ten men! A two nil victory over Bosnia and Herzegovina sends them into the Round of 16.",
                    "In first half stoppage time, Folarin Balogun scored the opener, giving the U.S. control at the break.",
                    "But in the sixty fourth minute, Balogun was sent off, and the match became a test of discipline and survival.",
                    "Then in the eighty second, Malik Tillman scored a brilliant free kick. The U.S. hold firm and move on.",
                ],
                "upload_text": (
                    "USA 2-0 Bosnia-Herzegovina.\n\n"
                    "Folarin Balogun scored at 45+1, then was sent off in the 64th minute. Down to ten men, the U.S. sealed it through Malik Tillman's 82nd-minute free kick.\n"
                    "The United States move into the Round of 16.\n\n"
                    "#USMNT #BosniaHerzegovina #FolarinBalogun #MalikTillman #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_FIXTURES = ["ENGLAND v DR CONGO", "BELGIUM v SENEGAL", "USA v BOSNIA-HERZEGOVINA"]


def _collect_match_text(match):
    texts = [match.get("score", ""), str(match.get("short_score", "")), str(match.get("events", "")), str(match.get("stats", ""))]
    for event in match.get("pitch_events", []):
        texts.append(str(event))
    for spec in match["lang"].values():
        texts.extend(
            [
                spec.get("hook", ""),
                spec.get("cover_text", ""),
                "\n".join(spec.get("titles", [])),
                "\n".join(spec.get("bodies", [])),
                "\n".join(spec.get("tts_segments", [])),
                spec.get("upload_text", ""),
            ]
        )
    return texts


def _validate_content():
    texts = []
    for match in MATCHES:
        texts.extend(_collect_match_text(match))
        validate_match_goal_timeline(match["goal_events"], match["expected_goals"], label=f"worldcup_iq_{match['number']} goal timeline")
    validate_round_of_32_winner_advances_to_round_of_16(texts, "worldcup_iq_day27 stage text")
    validate_match_scorer_terms(_collect_match_text(MATCHES[0]), required_terms=("7'", "75'", "86'", "CIPENGA", "KANE"), label="England v DR Congo scorers")
    validate_match_scorer_terms(_collect_match_text(MATCHES[1]), required_terms=("24'", "51'", "86'", "89'", "120+5'", "DIARRA", "SARR", "LUKAKU", "TIELEMANS"), label="Belgium v Senegal scorers")
    validate_match_scorer_terms(_collect_match_text(MATCHES[2]), required_terms=("45+1'", "64'", "82'", "BALOGUN", "TILLMAN"), label="USA v Bosnia scorers")


def main():
    validate_expected_fixture_scope(EXPECTED_FIXTURES, EXPECTED_FIXTURES, "worldcup_iq_day27 fixtures")
    _validate_content()
    gen.MATCHES = MATCHES
    api_key = gen.base.api_key()
    selected = set(sys.argv[1:])
    for match in MATCHES:
        if selected and match["number"] not in selected and match["out_dir"].name not in selected:
            continue
        print(match["out_dir"].name)
        gen.render_match(api_key, match)


if __name__ == "__main__":
    main()
