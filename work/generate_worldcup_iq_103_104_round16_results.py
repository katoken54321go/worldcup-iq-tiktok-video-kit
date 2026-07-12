import sys
from pathlib import Path

import generate_worldcup_iq_99_100_round16_results as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_text_integrity,
)


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_103_104_round16_results"
REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS


MATCHES = [
    {
        "number": "103",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredthird_post_portugal_spain_r16",
        "fixture": "PORTUGAL v SPAIN",
        "score": "PORTUGAL 0-1 SPAIN",
        "hero_name": "MIKEL MERINO",
        "hero_asset": ASSET_DIR / "mikel_merino.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (198, 11, 30),
        "secondary": (255, 196, 0),
        "goal_timeline": [("91", "MERINO")],
        "events": [("HT", "0-0 TACTICAL ARM WRESTLE"), ("91'", "MERINO WINNER"), ("6", "SPAIN CLEAN SHEETS")],
        "pitch_events": [
            ("QUICK FREE-KICK", (0.25, 0.62), (0.56, 0.44), "white"),
            ("FERRAN CUTBACK", (0.56, 0.44), (0.84, 0.48), "accent"),
            ("91' MERINO", (0.84, 0.48), (0.95, 0.44), "accent"),
        ],
        "stats": [("1-0", "FINAL"), ("91'", "MERINO"), ("6", "CLEAN SHEETS"), ("QF", "SPAIN")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/portugal-spain-match-report-highlights",
            "Al Jazeera live report: https://www.aljazeera.com/sports/liveblog/2026/7/6/portugal-vs-spain-live-fifa-world-cup-2026-round-of-16",
            "Guardian feature: https://www.theguardian.com/football/2026/jul/06/mikel-merino-spain-world-cup-winner-portugal",
            "Mikel Merino photo: https://commons.wikimedia.org/wiki/File:Spain_football_team_in_2025_Mikel_Merino.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "ポルトガル 0-1 スペイン",
                "hook": "メリーノ、土壇場の一撃！",
                "cover_text": "91分決勝弾\nスペイン、無失点で突破",
                "titles": ["前半は完全な神経戦", "91分、速いリスタート", "6試合連続クリーンシート"],
                "bodies": [
                    "ロナウドとヤマルに注目が集まる中\n互いに決定打を消し合う展開",
                    "クイックFKからフェランへ\n最後はメリーノがゴール前で仕留める",
                    "スペインは大会6試合連続無失点\n勝ち方までトーナメント仕様に",
                ],
                "tts_segments": [
                    "メリーノ、土壇場の一撃です！ポルトガル対スペインはゼロ対一。九十一ぷんの決勝ゴールで、スペインがベストエイトへ進みました。",
                    "前半は、ロナウドとヤマルの対決に注目が集まりながらも、試合そのものは完全な神経戦。互いに決定打を許しません。",
                    "勝負を分けたのは後半アディショナルタイム。素早いリスタートからフェラン・トーレスが運び、最後はミケル・メリーノが押し込みました。",
                    "スペインはこれで大会六試合連続クリーンシート。派手さだけではなく、耐えて仕留める強さで、準々決勝へ進出です。",
                ],
                "upload_text": (
                    "ポルトガル 0-1 スペイン\n\n"
                    "91分、ミケル・メリーノが決勝ゴール。\n"
                    "スペインはポルトガルとのイベリア対決を制し、6試合連続クリーンシートでベスト8へ進出しました。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/portugal-spain-match-report-highlights\n\n"
                    "#スペイン代表 #ポルトガル代表 #メリーノ #ロナウド #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "葡萄牙 0-1 西班牙",
                "hook": "梅里诺补时绝杀！",
                "cover_text": "第91分钟制胜\n西班牙零封晋级",
                "titles": ["上半场是纯粹博弈", "第91分钟，快速重启", "连续六场零封"],
                "bodies": [
                    "C罗和亚马尔成为焦点\n但比赛真正的主线是耐心和控制",
                    "快速任意球找到费兰\n梅里诺门前完成致命一击",
                    "西班牙连续六场不失球\n淘汰赛的稳定性太强",
                ],
                "tts_segments": [
                    "梅里诺补时绝杀！葡萄牙零比一西班牙，第91分钟的进球，让西班牙进入世界杯八强。",
                    "上半场，C罗和亚马尔的对决吸引关注，但比赛真正的主线是控制，耐心，还有互相限制。",
                    "决定比赛的是补时阶段。西班牙快速重启任意球，费兰推进到禁区附近，最后梅里诺在门前完成终结。",
                    "西班牙已经连续六场零封。不是只有控球和技术，他们也能在淘汰赛里耐住压力，完成致命一击。",
                ],
                "upload_text": (
                    "葡萄牙 0-1 西班牙\n\n"
                    "第91分钟，梅里诺打进制胜球。\n"
                    "西班牙赢下伊比利亚德比，并且连续六场零封，强势晋级八强。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/portugal-spain-match-report-highlights\n\n"
                    "#西班牙队 #葡萄牙队 #梅里诺 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Portugal 0-1 Spain",
                "hook": "Merino breaks Portugal hearts!",
                "cover_text": "91' WINNER\nSPAIN INTO THE QF",
                "titles": ["A tactical first half", "91': the quick restart", "Six straight clean sheets"],
                "bodies": [
                    "Ronaldo and Yamal drew the spotlight\nBut the match was pure control and patience",
                    "A quick free-kick found Ferran\nMerino arrived to finish the move",
                    "Spain have still not conceded\nA tournament team built for pressure",
                ],
                "tts_segments": [
                    "Merino breaks Portugal hearts! Portugal nil, Spain one, and a ninety first minute winner sends Spain into the quarter-finals.",
                    "The headlines were Ronaldo and Yamal, but the match itself was a tactical arm wrestle, full of control, patience, and very few openings.",
                    "Then came the decisive moment. Spain restarted quickly, Ferran Torres carried the move, and Mikel Merino arrived to finish at the perfect time.",
                    "Spain now have six straight clean sheets in this tournament. They can control the ball, suffer without it, and still find the one moment that matters.",
                ],
                "upload_text": (
                    "Portugal 0-1 Spain.\n\n"
                    "Mikel Merino scored a 91st-minute winner to send Spain into the World Cup quarter-finals.\n"
                    "Spain also extended their run to six straight clean sheets, winning a tense Iberian knockout battle.\n\n"
                    "Reference: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/portugal-spain-match-report-highlights\n\n"
                    "#Spain #Portugal #MikelMerino #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "104",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredfourth_post_usa_belgium_r16",
        "fixture": "USA v BELGIUM",
        "score": "USA 1-4 BELGIUM",
        "hero_name": "CHARLES DE KETELAERE",
        "hero_asset": ASSET_DIR / "charles_de_ketelaere.jpg",
        "hero_credit": "Photo: Bryan Berlin / Wikimedia Commons / CC BY-SA 4.0",
        "accent": (253, 218, 36),
        "secondary": (237, 41, 57),
        "goal_timeline": [("9", "DE KETELAERE"), ("31", "TILLMAN"), ("33", "DE KETELAERE"), ("57", "VANAKEN"), ("90+3", "LUKAKU")],
        "events": [("9'", "DE KETELAERE"), ("31'", "TILLMAN FK"), ("33'", "DE KETELAERE"), ("57'", "VANAKEN"), ("90+3'", "LUKAKU")],
        "pitch_events": [
            ("9' PRESS WIN", (0.32, 0.34), (0.94, 0.43), "accent"),
            ("31' TILLMAN FK", (0.16, 0.23), (0.91, 0.38), "white"),
            ("90+3' LUKAKU", (0.54, 0.56), (0.94, 0.49), "accent"),
        ],
        "stats": [("4-1", "FINAL"), ("2", "DE KETELAERE"), ("90+3", "LUKAKU"), ("QF", "BELGIUM")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/usa-belgium-match-report-highlights",
            "US Soccer match recap: https://www.ussoccer.com/stories/2026/07/usmnt/match-recap-highlights-vs-belgium-world-cup-round-of-16",
            "AP report: https://www.nhregister.com/sports/article/belgium-gets-justice-for-balogun-playing-22335247.php",
            "Charles De Ketelaere photo: https://commons.wikimedia.org/wiki/File:Charles_De_Ketelaere_USMNT_v_Belgium_Mar_28_2026-76_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "アメリカ 1-4 ベルギー",
                "hook": "ベルギー、開催国を粉砕！",
                "cover_text": "デ・ケテラーレ2発\nアメリカの夢、終幕",
                "titles": ["9分、ベルギーが先手", "31分、ティルマンFKで同点", "33分、即座に突き放す"],
                "bodies": [
                    "高い位置で奪って一気にゴール前へ\nデ・ケテラーレが冷静に先制",
                    "ティルマンの直接FKでアメリカが反撃\nだが空気は長く続かなかった",
                    "直後にデ・ケテラーレが2点目\nファナーケン、ルカクで4発完勝",
                ],
                "tts_segments": [
                    "ベルギー、開催国アメリカを粉砕です！アメリカ対ベルギーは一対四。デ・ケテラーレの二発で、試合の流れを完全に握りました。",
                    "九分、ベルギーは高い位置で奪って一気に前進。シャルル・デ・ケテラーレが冷静に決めて先制します。",
                    "三十一分、マリク・ティルマンの直接フリーキックでアメリカが同点。しかし、その二分後にデ・ケテラーレがもう一度決め、ベルギーがすぐに突き放しました。",
                    "後半はファナーケン、そしてルカクが九十分プラス三ぷんに締めの一撃。アメリカのワールドカップはここで終幕。ベルギーはスペインとの準々決勝へ向かいます。",
                ],
                "upload_text": (
                    "アメリカ 1-4 ベルギー\n\n"
                    "9分にデ・ケテラーレが先制。\n"
                    "31分にティルマンが直接FKで追いつきましたが、33分にデ・ケテラーレが再び得点。\n"
                    "57分ファナーケン、90+3分ルカクでベルギーが4-1快勝。開催国アメリカの戦いはここで終わりました。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/usa-belgium-match-report-highlights\n\n"
                    "#ベルギー代表 #アメリカ代表 #デケテラーレ #ルカク #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "美国 1-4 比利时",
                "hook": "比利时击碎东道主梦想！",
                "cover_text": "德凯特拉雷两球\n美国止步十六强",
                "titles": ["第9分钟，比利时先发制人", "第31分钟，蒂尔曼任意球", "第33分钟，立刻回应"],
                "bodies": [
                    "前场压迫后快速推进\n德凯特拉雷冷静破门",
                    "蒂尔曼直接任意球扳平\n主场气氛短暂被点燃",
                    "德凯特拉雷马上再进一球\n范纳肯和卢卡库完成大胜",
                ],
                "tts_segments": [
                    "比利时击碎东道主梦想！美国一比四不敌比利时，德凯特拉雷梅开二度，比赛节奏完全被比利时掌控。",
                    "第9分钟，比利时前场压迫成功，快速打到禁区前沿，德凯特拉雷冷静破门。",
                    "第31分钟，蒂尔曼直接任意球帮助美国扳平。但仅仅两分钟后，德凯特拉雷再次进球，比利时立刻重新领先。",
                    "下半场，范纳肯扩大比分，卢卡库在补时第93分钟完成最后一击。美国的主场世界杯结束，比利时将对阵西班牙。",
                ],
                "upload_text": (
                    "美国 1-4 比利时\n\n"
                    "德凯特拉雷第9分钟破门，第33分钟再次进球。\n"
                    "蒂尔曼第31分钟直接任意球为美国扳平，但比利时下半场由范纳肯和卢卡库继续得分，4比1晋级八强。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/usa-belgium-match-report-highlights\n\n"
                    "#比利时队 #美国队 #德凯特拉雷 #卢卡库 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "USA 1-4 Belgium",
                "hook": "Belgium crush the hosts!",
                "cover_text": "DE KETELAERE DOUBLE\nUSA DREAM ENDS",
                "titles": ["9': Belgium strike first", "31': Tillman levels it", "33': Belgium answer instantly"],
                "bodies": [
                    "Belgium pressed high and broke fast\nDe Ketelaere finished the opener",
                    "Tillman's free-kick brought the USA level\nThe stadium had life again",
                    "De Ketelaere scored two minutes later\nVanaken and Lukaku turned it into a rout",
                ],
                "tts_segments": [
                    "Belgium have crushed the hosts! USA one, Belgium four, with Charles De Ketelaere scoring twice to end the American run.",
                    "In the ninth minute, Belgium pressed high, broke forward quickly, and De Ketelaere finished with real composure.",
                    "Malik Tillman levelled it with a direct free-kick in the thirty first minute, and for a moment Seattle was alive again.",
                    "But two minutes later, De Ketelaere scored again. Vanaken added the third, Lukaku hit the fourth at ninety plus three, and Belgium now face Spain.",
                ],
                "upload_text": (
                    "USA 1-4 Belgium.\n\n"
                    "Charles De Ketelaere scored in the 9th and 33rd minutes, either side of Malik Tillman's free-kick equalizer.\n"
                    "Hans Vanaken and Romelu Lukaku added second-half goals as Belgium ended the hosts' World Cup run and advanced to face Spain.\n\n"
                    "Reference: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/usa-belgium-match-report-highlights\n\n"
                    "#Belgium #USMNT #CharlesDeKetelaere #RomeluLukaku #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_TIMELINES = {
    "PORTUGAL v SPAIN": [("91", "MERINO")],
    "USA v BELGIUM": [("9", "DE KETELAERE"), ("31", "TILLMAN"), ("33", "DE KETELAERE"), ("57", "VANAKEN"), ("90+3", "LUKAKU")],
}


def validate_match_data(selected):
    expected = ["PORTUGAL v SPAIN", "USA v BELGIUM"]
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, expected if len(selected) == len(MATCHES) else actual, "round16 July 7 JST fixtures")
    for match in selected:
        validate_match_goal_timeline(match["goal_timeline"], EXPECTED_TIMELINES[match["fixture"]], f"{match['fixture']} goal timeline")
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
    api_key = gen.base.api_key()
    for match in selected:
        print(match["out_dir"].name)
        gen.render_match(api_key, match)


if __name__ == "__main__":
    main()
