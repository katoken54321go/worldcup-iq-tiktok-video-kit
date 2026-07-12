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
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day28_spain_austria"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 28"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名はミケル・オヤルサバル、ペドロ・ポロを自然な日本語で明瞭に読んでください。"
        "36分はさんじゅうろっぷん、66分はろくじゅうろっぷん、89分ははちじゅうきゅうふんと読んでください。"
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
        "number": "92",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetysecond_post_spain_austria",
        "score": "SPAIN 3-0 AUSTRIA",
        "short_score": {"ja": "スペイン 3-0 オーストリア", "zh": "西班牙3比0奥地利", "en": "Spain 3-0 Austria"},
        "hero_name": "MIKEL OYARZABAL",
        "hero_asset": ASSET_DIR / "mikel_oyarzabal.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 213, 65),
        "secondary": (210, 30, 45),
        "expected_goals": [("36'", "OYARZABAL"), ("66'", "PORRO"), ("89'", "OYARZABAL")],
        "goal_events": [("36'", "OYARZABAL"), ("66'", "PORRO"), ("89'", "OYARZABAL")],
        "events": [("36'", "OYARZABAL"), ("66'", "PORRO"), ("89'", "OYARZABAL"), ("R16", "SPAIN")],
        "pitch_events": [
            ("OYARZABAL 36'", (0.36, 0.40), (0.92, 0.40), "accent"),
            ("PORRO 66'", (0.60, 0.50), (0.94, 0.50), "white"),
            ("OYARZABAL 89'", (0.28, 0.62), (0.92, 0.60), "accent"),
        ],
        "stats": [("36'", "OYARZABAL"), ("66'", "PORRO"), ("89'", "OYARZABAL"), ("R16", "SPAIN")],
        "sources": [
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760497",
            "Al Jazeera live summary: https://www.aljazeera.com/sports/liveblog/2026/7/2/spain-vs-austria-live-fifa-world-cup-2026",
            "Sky Sports report: https://www.skysports.com/football/spain-vs-austria/report/549849",
            "Mikel Oyarzabal image: https://commons.wikimedia.org/wiki/File:Oyarzabal_Spain_football_team_in_2025_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "スペイン、3発完勝！",
                "cover_text": "オヤルサバル2発\nスペインが16強へ",
                "titles": ["36分、オヤルサバル先制", "66分、ポロが突き放す", "89分、再びオヤルサバル"],
                "bodies": [
                    "中央から崩して先制\nスペインが試合を支配する",
                    "右サイドの圧力から追加点\nオーストリアを突き放す",
                    "最後もオヤルサバルが締める\n3-0でベスト16へ",
                ],
                "tts_segments": [
                    "スペイン、三発完勝です！オーストリアを三対ゼロで退け、ベストじゅうろくへ進みました。",
                    "さんじゅうろっぷん、ミケル・オヤルサバルが先制。スペインらしいテンポの速い崩しで、試合の主導権を握ります。",
                    "ろくじゅうろっぷんにはペドロ・ポロが追加点。サイドの推進力と押し込みで、オーストリアを突き放しました。",
                    "そしてはちじゅうきゅうふん、再びオヤルサバル。二得点の主役が締めて、スペインが堂々のラウンドオブじゅうろく進出です。",
                ],
                "upload_text": (
                    "スペイン 3-0 オーストリア\n\n"
                    "36分と89分にミケル・オヤルサバル、66分にペドロ・ポロが得点。\n"
                    "スペインが3-0で快勝し、ベスト16へ進みました。\n\n"
                    "#スペイン代表 #オーストリア代表 #オヤルサバル #ペドロポロ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "西班牙三球完胜晋级",
                "cover_text": "奥亚萨瓦尔双响\n西班牙进入16强",
                "titles": ["第36分钟奥亚萨瓦尔破门", "第66分钟波罗扩大比分", "第89分钟奥亚萨瓦尔锁定"],
                "bodies": [
                    "西班牙中路渗透制造机会\n先掌控比赛节奏",
                    "右路持续推进形成压制\n波罗完成关键进球",
                    "奥亚萨瓦尔再进一球\n西班牙3比0进入16强",
                ],
                "tts_segments": [
                    "西班牙三球完胜奥地利，三比零晋级世界杯十六强。",
                    "第36分钟，米克尔 奥亚萨瓦尔先拔头筹。西班牙用快速传导和中路渗透掌控比赛。",
                    "第66分钟，佩德罗 波罗再进一球，把优势扩大到两球。",
                    "第89分钟，奥亚萨瓦尔完成梅开二度。西班牙用一场干净利落的胜利，进入十六强。",
                ],
                "upload_text": (
                    "西班牙3比0奥地利\n\n"
                    "第36分钟和第89分钟奥亚萨瓦尔破门，第66分钟波罗扩大比分。\n"
                    "西班牙完成三球完胜，晋级世界杯16强。\n\n"
                    "#西班牙队 #奥地利队 #奥亚萨瓦尔 #佩德罗波罗 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Spain cruise into the last 16!",
                "cover_text": "OYARZABAL DOUBLE\nSPAIN WIN 3-0",
                "titles": ["Oyarzabal opened it in the 36th", "Porro made it two in the 66th", "Oyarzabal sealed it in the 89th"],
                "bodies": [
                    "Spain moved the ball quickly\nAustria were forced to chase",
                    "Porro's goal came from sustained pressure\nSpain had full control",
                    "Oyarzabal scored again late\nSpain reach the Round of 16",
                ],
                "tts_segments": [
                    "Spain cruise into the last 16! A three nil win over Austria sends La Roja through with authority.",
                    "In the thirty sixth minute, Mikel Oyarzabal opened the scoring after Spain took control with quick passing and central combinations.",
                    "In the sixty sixth, Pedro Porro added the second, turning Spain's pressure into a decisive lead.",
                    "Then in the eighty ninth, Oyarzabal scored again. Two goals for the main man, and Spain move into the Round of 16.",
                ],
                "upload_text": (
                    "Spain 3-0 Austria.\n\n"
                    "Mikel Oyarzabal scored in the 36th and 89th minutes, with Pedro Porro adding Spain's second in the 66th.\n"
                    "Spain advance to the Round of 16 with a commanding win.\n\n"
                    "#Spain #Austria #MikelOyarzabal #PedroPorro #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    }
]


EXPECTED_FIXTURES = ["SPAIN v AUSTRIA"]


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
    validate_round_of_32_winner_advances_to_round_of_16(texts, "worldcup_iq_day28 stage text")
    validate_match_scorer_terms(
        _collect_match_text(MATCHES[0]),
        required_terms=("36'", "66'", "89'", "OYARZABAL", "PORRO"),
        label="Spain v Austria scorers",
    )


def main():
    validate_expected_fixture_scope(EXPECTED_FIXTURES, EXPECTED_FIXTURES, "worldcup_iq_day28 fixtures")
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
