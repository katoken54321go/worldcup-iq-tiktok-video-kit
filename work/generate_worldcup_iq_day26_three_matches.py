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
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day26_three_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 26"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名はハーランド、エムバペ、キニョネス、ヒメネスを自然な日本語で明瞭に読んでください。"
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
        "number": "86",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightysixth_post_norway_ivory_coast",
        "score": "NORWAY 2-1 COTE D'IVOIRE",
        "short_score": {"ja": "ノルウェー 2-1 コートジボワール", "zh": "挪威2比1科特迪瓦", "en": "Norway 2-1 Cote d'Ivoire"},
        "hero_name": "ERLING HAALAND",
        "hero_asset": ASSET_DIR / "erling_haaland.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY",
        "accent": (216, 33, 48),
        "secondary": (28, 64, 152),
        "events": [("37'", "NUSA"), ("62'", "PEPE"), ("86'", "HAALAND"), ("R16", "NORWAY")],
        "pitch_events": [
            ("NUSA CUT", (0.24, 0.54), (0.80, 0.45), "white"),
            ("PEPE LEVEL", (0.69, 0.35), (0.94, 0.47), "accent"),
            ("HAALAND WINNER", (0.52, 0.62), (0.94, 0.52), "accent"),
        ],
        "stats": [("37'", "NUSA"), ("62'", "PEPE"), ("86'", "HAALAND"), ("R16", "NORWAY")],
        "sources": [
            "The Guardian report: https://www.theguardian.com/football/2026/jun/30/norway-ivory-coast-world-cup-last-32-match-report",
            "Haaland image: https://commons.wikimedia.org/wiki/File:Erling_Haaland_2023_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ハーランド、終盤で決める！",
                "cover_text": "86分の決勝弾\nノルウェーが16強へ",
                "titles": ["ヌサが先制点を奪う", "ペペが試合を戻す", "最後はハーランド"],
                "bodies": [
                    "前半にヌサが抜け出して先制\nノルウェーが主導権を握る",
                    "後半、ペペが同点弾\nコートジボワールが一気に勢いを戻す",
                    "86分、エースが決め切る\nノルウェーがベスト16進出",
                ],
                "tts_segments": [
                    "ハーランド、終盤で決め切った！ノルウェーがコートジボワールを二対一で破り、ベストじゅうろくへ進出です。",
                    "前半、ノルウェーはヌサが先制。スピードで背後を取り、試合の主導権をつかみました。",
                    "しかし後半、ペペが同点弾。コートジボワールが押し返し、試合は最後まで分からない展開になります。",
                    "そしてはちじゅうろっぷん、ハーランド。エースが決勝点を沈め、ノルウェーがラウンドオブじゅうろくへ進みました。",
                ],
                "upload_text": (
                    "ノルウェー 2-1 コートジボワール\n\n"
                    "ヌサの先制、ペペの同点弾、そして86分にハーランドが決勝ゴール。\n"
                    "ノルウェーが接戦を制してベスト16へ進みました。\n\n"
                    "#ノルウェー代表 #コートジボワール代表 #ハーランド #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "哈兰德最后时刻决定胜负",
                "cover_text": "第86分钟制胜\n挪威晋级16强",
                "titles": ["努萨先拔头筹", "佩佩把比赛扳平", "最后还是哈兰德"],
                "bodies": [
                    "上半场努萨打进首球\n挪威先掌握节奏",
                    "下半场佩佩完成扳平\n科特迪瓦重新点燃悬念",
                    "第86分钟哈兰德破门\n挪威闯进16强",
                ],
                "tts_segments": [
                    "哈兰德在最后阶段决定胜负。挪威二比一击败科特迪瓦，晋级世界杯十六强。",
                    "上半场，努萨先为挪威破门。挪威利用速度打到身后，拿到比赛主动权。",
                    "但下半场，佩佩完成扳平。科特迪瓦重新压上，让比赛悬念一直保持到最后。",
                    "第86分钟，哈兰德站了出来。挪威依靠核心球星的终结，闯进十六强。",
                ],
                "upload_text": (
                    "挪威2比1科特迪瓦\n\n"
                    "努萨先拔头筹，佩佩扳平比分，最后第86分钟哈兰德打进制胜球。\n"
                    "挪威赢下淘汰赛，晋级世界杯16强。\n\n"
                    "#挪威队 #科特迪瓦队 #哈兰德 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Haaland wins it late!",
                "cover_text": "86TH-MINUTE WINNER\nNORWAY INTO THE LAST 16",
                "titles": ["Nusa struck first", "Pepe brought it level", "Haaland decided it"],
                "bodies": [
                    "Nusa attacked the space early\nNorway took control before halftime",
                    "Pepe equalized after the break\nCote d'Ivoire made it a fight",
                    "In the 86th minute, Haaland finished\nNorway move into the Round of 16",
                ],
                "tts_segments": [
                    "Haaland wins it late! Norway beat Cote d'Ivoire two one, and they are into the Round of 16.",
                    "Nusa struck first for Norway, attacking the space and giving them control before halftime.",
                    "But after the break, Pepe equalized, and Cote d'Ivoire dragged the match right back into the balance.",
                    "Then in the eighty sixth minute, Haaland delivered the winner. Norway survive the fight and move on.",
                ],
                "upload_text": (
                    "Norway 2-1 Cote d'Ivoire.\n\n"
                    "Nusa opened the scoring, Pepe equalized, and Erling Haaland won it in the 86th minute.\n"
                    "Norway move into the Round of 16.\n\n"
                    "#Norway #CotedIvoire #ErlingHaaland #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "87",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightyseventh_post_france_sweden",
        "score": "FRANCE 3-0 SWEDEN",
        "short_score": {"ja": "フランス 3-0 スウェーデン", "zh": "法国3比0瑞典", "en": "France 3-0 Sweden"},
        "hero_name": "KYLIAN MBAPPE",
        "hero_asset": ASSET_DIR / "kylian_mbappe.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (34, 82, 180),
        "secondary": (238, 32, 48),
        "expected_goals": [("45'", "MBAPPE"), ("53'", "BARCOLA"), ("74'", "MBAPPE")],
        "events": [("45'", "MBAPPE"), ("53'", "BARCOLA"), ("74'", "MBAPPE"), ("R16", "FRANCE")],
        "pitch_events": [
            ("MBAPPE 45'", (0.30, 0.56), (0.92, 0.47), "accent"),
            ("BARCOLA 53'", (0.38, 0.62), (0.88, 0.48), "white"),
            ("MBAPPE FINISH", (0.58, 0.58), (0.95, 0.52), "accent"),
        ],
        "stats": [("2", "MBAPPE"), ("3-0", "FINAL"), ("CLEAN", "SHEET"), ("R16", "FRANCE")],
        "sources": [
            "The Guardian report: https://www.theguardian.com/football/2026/jun/30/france-sweden-world-cup-last-32-match-report",
            "Mbappe image: https://commons.wikimedia.org/wiki/File:Kylian_Mbappe_2019.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "エムバペ、2発で粉砕！",
                "cover_text": "フランス3発快勝\nスウェーデンを圧倒",
                "titles": ["45分、エムバペが均衡を破る", "53分、バルコラが突き放す", "74分、再びエムバペ"],
                "bodies": [
                    "前半終了間際にエムバペ\n45分の先制弾で試合を動かす",
                    "後半8分、バルコラが追加点\nフランスが一気に突き放す",
                    "後半29分、エムバペが2点目\n3-0でフランスがベスト16へ",
                ],
                "tts_segments": [
                    "エムバペ、二発で粉砕です！フランスがスウェーデンを三対ゼロで退け、ベストじゅうろくへ進みました。",
                    "前半よんじゅうごふん、エムバペが先制。終了間際の一撃で、フランスが試合の流れをつかみます。",
                    "後半はちふん、バルコラが追加点。さらに後半にじゅうきゅうふん、エムバペがもう一度決めて、勝負を終わらせました。",
                    "三対ゼロ、完封勝利。得点時間はエムバペが四十五分と七十四分、バルコラが五十三分。フランスがラウンドオブじゅうろくへ進出です。",
                ],
                "upload_text": (
                    "フランス 3-0 スウェーデン\n\n"
                    "45分にエムバペが先制。後半8分、53分にバルコラが追加点。後半29分、74分にエムバペが2点目。\n"
                    "フランスが3-0で完勝し、ベスト16へ進みました。\n\n"
                    "#フランス代表 #スウェーデン代表 #エムバペ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "姆巴佩双响击碎悬念",
                "cover_text": "法国3比0完胜\n强势晋级16强",
                "titles": ["第45分钟姆巴佩破局", "第53分钟巴尔科拉扩大比分", "第74分钟姆巴佩再进"],
                "bodies": [
                    "上半场结束前姆巴佩破门\n法国用关键时间点打开局面",
                    "下半场第8分钟巴尔科拉进球\n法国把优势扩大到两球",
                    "下半场第29分钟姆巴佩再进\n法国三比零进入16强",
                ],
                "tts_segments": [
                    "姆巴佩梅开二度，法国三比零击败瑞典，强势晋级世界杯十六强。",
                    "上半场第45分钟，姆巴佩打进第一球。这个半场结束前的进球，让法国掌握了比赛节奏。",
                    "下半场第8分钟，也就是第53分钟，巴尔科拉打进第二球。第74分钟，姆巴佩再次破门完成双响。",
                    "三比零，零封晋级。法国的进球时间是姆巴佩第45分钟和第74分钟，巴尔科拉第53分钟，法国进入十六强。",
                ],
                "upload_text": (
                    "法国3比0瑞典\n\n"
                    "第45分钟姆巴佩先拔头筹，第53分钟巴尔科拉扩大比分，第74分钟姆巴佩完成梅开二度。\n"
                    "法国完成零封大胜，晋级世界杯16强。\n\n"
                    "#法国队 #瑞典队 #姆巴佩 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Mbappe hits two!",
                "cover_text": "FRANCE 3-0 SWEDEN\nSTATEMENT WIN",
                "titles": ["Mbappe opened it in the 45th", "Barcola made it two", "Mbappe finished it"],
                "bodies": [
                    "Right before halftime, Mbappe scored\nFrance took control at 45 minutes",
                    "Barcola added the second in the 53rd\nFrance stretched the game open",
                    "Mbappe scored again in the 74th\nFrance move into the Round of 16",
                ],
                "tts_segments": [
                    "Mbappe hits two! France beat Sweden three nil, and move into the Round of 16 with a statement win.",
                    "In the forty fifth minute, Kylian Mbappe scored the opener, right before halftime, and France took control.",
                    "In the fifty third minute, Bradley Barcola added the second. Then in the seventy fourth, Mbappe scored again to finish it.",
                    "Three nil, clean sheet, total control. The goals were Mbappe in the forty fifth and seventy fourth, and Barcola in the fifty third.",
                ],
                "upload_text": (
                    "France 3-0 Sweden.\n\n"
                    "Kylian Mbappe opened the scoring in the 45th minute, Bradley Barcola added the second in the 53rd, and Mbappe scored again in the 74th.\n"
                    "France win 3-0 and move into the Round of 16.\n\n"
                    "#France #Sweden #KylianMbappe #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "88",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightyeighth_post_mexico_ecuador",
        "score": "MEXICO 2-0 ECUADOR",
        "short_score": {"ja": "メキシコ 2-0 エクアドル", "zh": "墨西哥2比0厄瓜多尔", "en": "Mexico 2-0 Ecuador"},
        "hero_name": "JULIAN QUINONES",
        "hero_asset": ASSET_DIR / "julian_quinones.png",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 210, 46),
        "secondary": (22, 107, 75),
        "expected_goals": [("22'", "QUINONES"), ("31'", "JIMENEZ")],
        "events": [("22'", "QUINONES"), ("31'", "JIMENEZ"), ("90+4'", "HINCAPIE RED"), ("R16", "MEXICO")],
        "pitch_events": [
            ("ALVARADO PASS", (0.38, 0.56), (0.78, 0.45), "white"),
            ("QUINONES 22'", (0.78, 0.45), (0.94, 0.47), "accent"),
            ("JIMENEZ 31'", (0.54, 0.60), (0.93, 0.51), "accent"),
        ],
        "stats": [("22'", "QUINONES"), ("31'", "JIMENEZ"), ("2-0", "CLEAN SHEET"), ("R16", "MEXICO")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/01/fifa-world-cup-2026-live-mexico-v-ecuador-updates-mex-vs-ecu-last-round-32-match-score-latest",
            "Fox Sports box score: https://www.foxsports.com/soccer/fifa-world-cup-men-mexico-vs-ecuador-jun-30-2026-game-boxscore-607909",
            "Julian Quinones image: https://commons.wikimedia.org/wiki/File:Julian_Quinones.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "メキシコ、完封で16強へ！",
                "cover_text": "キニョネス先制\nヒメネスが追加点",
                "titles": ["22分、キニョネスが刺す", "31分、ヒメネスが仕留める", "メキシコが16強へ"],
                "bodies": [
                    "アルバラードのパスから抜け出し\nキニョネスが左上へ叩き込む",
                    "31分、ヒメネスが右上へ一撃\n前半だけでメキシコが2点リード",
                    "終盤にエクアドルは退場者\n開催国メキシコがベスト16へ",
                ],
                "tts_segments": [
                    "メキシコ、完封でベストじゅうろくへ！エクアドルを二対ゼロで退け、開催国が勢いを止めません。",
                    "にじゅうにふん、アルバラードのパスにキニョネス。ペナルティエリア手前から左上へ突き刺し、メキシコが先制します。",
                    "さらにさんじゅういっぷん、ラウール・ヒメネス。キニョネスとの連携から右上へ決め切り、前半で二点差です。",
                    "終盤にはエクアドルに退場者。メキシコは四連勝、四試合連続クリーンシートで、ラウンドオブじゅうろくへ進出です。",
                ],
                "upload_text": (
                    "メキシコ 2-0 エクアドル\n\n"
                    "22分にキニョネスが先制、31分にラウール・ヒメネスが追加点。\n"
                    "メキシコが完封勝利でベスト16へ進出しました。\n\n"
                    "#メキシコ代表 #エクアドル代表 #キニョネス #ヒメネス #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "墨西哥零封晋级16强",
                "cover_text": "基尼奥内斯首开纪录\n希门尼斯扩大比分",
                "titles": ["第22分钟基尼奥内斯破门", "第31分钟希门尼斯再下一城", "墨西哥进入16强"],
                "bodies": [
                    "阿尔瓦拉多送出直塞\n基尼奥内斯左上角破门",
                    "希门尼斯和基尼奥内斯配合\n禁区前沿完成精彩终结",
                    "厄瓜多尔补时阶段吃到红牌\n墨西哥四连胜晋级",
                ],
                "tts_segments": [
                    "墨西哥零封晋级十六强。二比零击败厄瓜多尔，东道主继续保持强势。",
                    "第22分钟，阿尔瓦拉多送出关键传球，基尼奥内斯在禁区前沿起脚，打进左上角。",
                    "第31分钟，劳尔 希门尼斯和基尼奥内斯完成配合，随后把球送进右上角，墨西哥两球领先。",
                    "补时阶段，厄瓜多尔还吃到红牌。墨西哥四连胜，四场零封，强势进入世界杯十六强。",
                ],
                "upload_text": (
                    "墨西哥2比0厄瓜多尔\n\n"
                    "第22分钟基尼奥内斯首开纪录，第31分钟劳尔 希门尼斯扩大比分。\n"
                    "墨西哥完成零封，晋级世界杯16强。\n\n"
                    "#墨西哥队 #厄瓜多尔队 #基尼奥内斯 #希门尼斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Mexico cruise into the last 16!",
                "cover_text": "QUINONES + JIMENEZ\nMEXICO WIN 2-0",
                "titles": ["Quinones struck in the 22nd", "Jimenez doubled it in the 31st", "Mexico into the Round of 16"],
                "bodies": [
                    "Alvarado found the pass\nQuinones fired Mexico ahead",
                    "Jimenez linked with Quinones\nThen curled home the second",
                    "Four wins, four clean sheets\nMexico march into the last 16",
                ],
                "tts_segments": [
                    "Mexico cruise into the last sixteen! A two nil win over Ecuador, and the co hosts keep rolling.",
                    "In the twenty second minute, Roberto Alvarado found Julian Quinones, who fired into the top left corner to make it one nil.",
                    "Then in the thirty first, Raul Jimenez combined with Quinones and curled the second into the top right.",
                    "Ecuador finished with a late red card, while Mexico made it four wins and four clean sheets on their way to the Round of 16.",
                ],
                "upload_text": (
                    "Mexico 2-0 Ecuador.\n\n"
                    "Julian Quinones scored in the 22nd minute, Raul Jimenez doubled it in the 31st, and Mexico kept another clean sheet.\n"
                    "The co-hosts march into the Round of 16.\n\n"
                    "#Mexico #Ecuador #JulianQuinones #RaulJimenez #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def _validate_stage_texts():
    texts = []
    for match in MATCHES:
        if match.get("skip"):
            continue
        texts.extend([match.get("score", ""), str(match.get("short_score", "")), str(match.get("stats", ""))])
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
    validate_round_of_32_winner_advances_to_round_of_16(texts, "worldcup_iq_day26 stage text")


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


def _validate_scorer_terms():
    for match in MATCHES:
        if match.get("expected_goals"):
            expected_scorers = {str(scorer).upper() for _, scorer in match["expected_goals"]}
            goal_events = [
                (minute, scorer)
                for minute, scorer in match.get("events", [])
                if str(scorer).upper() in expected_scorers
            ]
            validate_match_goal_timeline(
                goal_events,
                match["expected_goals"],
                label=f"worldcup_iq_{match['number']} goal timeline",
            )
        if match["number"] == "87":
            validate_match_scorer_terms(
                _collect_match_text(match),
                required_terms=(
                    "45'",
                    "53'",
                    "74'",
                    "BARCOLA",
                    "バルコラ",
                    "巴尔科拉",
                    "Bradley Barcola",
                    "MBAPPE",
                    "エムバペ",
                    "姆巴佩",
                ),
                forbidden_terms=("OLISE", "オリーズ", "奥利塞", "Michael Olise", "Olise"),
                label="worldcup_iq_87 France v Sweden scorers",
            )
        if match["number"] == "88":
            validate_match_scorer_terms(
                _collect_match_text(match),
                required_terms=(
                    "22'",
                    "31'",
                    "QUINONES",
                    "キニョネス",
                    "基尼奥内斯",
                    "Julian Quinones",
                    "JIMENEZ",
                    "ヒメネス",
                    "希门尼斯",
                    "Raul Jimenez",
                ),
                forbidden_terms=("PLATA", "プラタ", "普拉塔", "Gonzalo Plata"),
                label="worldcup_iq_88 Mexico v Ecuador scorers",
            )


def main():
    validate_expected_fixture_scope(
        ["NORWAY v COTE D'IVOIRE", "FRANCE v SWEDEN"],
        ["NORWAY v COTE D'IVOIRE", "FRANCE v SWEDEN"],
        "worldcup_iq_day26 fixtures",
    )
    _validate_stage_texts()
    _validate_scorer_terms()
    gen.MATCHES = MATCHES
    api_key = gen.base.api_key()
    selected = set(sys.argv[1:])
    for match in MATCHES:
        if match.get("skip"):
            continue
        if selected and match["number"] not in selected and match["out_dir"].name not in selected:
            continue
        print(match["out_dir"].name)
        gen.render_match(api_key, match)


if __name__ == "__main__":
    main()
