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
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day28_portugal_croatia"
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
        "人名はクリスティアーノ・ロナウド、ゴンサロ・ラモス、イバン・ペリシッチを自然な日本語で明瞭に読んでください。"
        "53分はごじゅうさんぷん、68分はろくじゅうはっぷん、90+4分はきゅうじゅっぷんプラスよんぷんと読んでください。"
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
        "number": "93",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetythird_post_portugal_croatia",
        "score": "PORTUGAL 2-1 CROATIA",
        "short_score": {"ja": "ポルトガル 2-1 クロアチア", "zh": "葡萄牙2比1克罗地亚", "en": "Portugal 2-1 Croatia"},
        "hero_name": "CRISTIANO RONALDO",
        "hero_asset": ASSET_DIR / "cristiano_ronaldo.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (0, 150, 74),
        "secondary": (210, 30, 45),
        "expected_goals": [("53'", "PERISIC"), ("68'", "RONALDO"), ("90+4'", "RAMOS")],
        "goal_events": [("53'", "PERISIC"), ("68'", "RONALDO"), ("90+4'", "RAMOS")],
        "events": [("53'", "PERISIC"), ("68'", "RONALDO PEN"), ("90+4'", "RAMOS"), ("R16", "PORTUGAL")],
        "pitch_events": [
            ("PERISIC 53'", (0.36, 0.58), (0.08, 0.48), "white"),
            ("RONALDO PEN 68'", (0.64, 0.50), (0.94, 0.50), "accent"),
            ("RAMOS 90+4'", (0.32, 0.36), (0.92, 0.42), "accent"),
        ],
        "stats": [("53'", "PERISIC"), ("68'", "RONALDO PEN"), ("90+4'", "RAMOS"), ("R16", "PORTUGAL")],
        "sources": [
            "Sky Sports report: https://www.skysports.com/football/portugal-vs-croatia/report/549850",
            "Al Jazeera live summary: https://www.aljazeera.com/sports/liveblog/2026/7/2/live-portugal-vs-croatia-fifa-world-cup-2026",
            "Guardian report: https://www.theguardian.com/football/2026/jul/02/portugal-croatia-world-cup-2026-last-32-match-report",
            "Cristiano Ronaldo image: https://commons.wikimedia.org/wiki/File:Cristiano_Ronaldo_2018.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ロナウド、夢をつなぐ！",
                "cover_text": "68分PKで同点\n90+4分ラモス決勝弾",
                "titles": ["53分、ペリシッチが先制", "68分、ロナウドPKで同点", "90+4分、ラモスが決める"],
                "bodies": [
                    "クロアチアが後半先制\nポルトガルは追う展開へ",
                    "VAR後のPKをロナウドが沈める\n試合は一気に熱を帯びる",
                    "レオンのクロスからラモス\n劇的決勝弾でベスト16へ",
                ],
                "tts_segments": [
                    "ロナウド、夢をつなぎました！ポルトガルがクロアチアを二対一で破り、ベストじゅうろくへ進出です。",
                    "ごじゅうさんぷん、イバン・ペリシッチが先制。クロアチアが後半に試合を動かし、ポルトガルを追い込みます。",
                    "しかし、ろくじゅうはっぷん。VARを経て得たPKを、クリスティアーノ・ロナウドがきっちり決めて同点です。",
                    "そしてきゅうじゅっぷんプラスよんぷん、ゴンサロ・ラモスが決勝弾。最後はVARのドラマもありましたが、ポルトガルがスペインとのラウンドオブじゅうろくへ進みます。",
                ],
                "upload_text": (
                    "ポルトガル 2-1 クロアチア\n\n"
                    "53分にペリシッチが先制。68分にロナウドがPKで同点、90+4分にゴンサロ・ラモスが劇的決勝弾。\n"
                    "ポルトガルがベスト16へ進み、次はスペインと激突します。\n\n"
                    "#ポルトガル代表 #クロアチア代表 #ロナウド #ゴンサロラモス #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "C罗点球续命葡萄牙",
                "cover_text": "第68分钟点球扳平\n第90+4分钟拉莫斯绝杀",
                "titles": ["第53分钟佩里西奇破门", "第68分钟C罗点球扳平", "第90+4分钟拉莫斯制胜"],
                "bodies": [
                    "克罗地亚下半场先领先\n葡萄牙被迫提速",
                    "VAR后获得点球\nC罗冷静罚进追平",
                    "莱奥传中找到拉莫斯\n葡萄牙进入16强",
                ],
                "tts_segments": [
                    "C罗点球续命，葡萄牙二比一逆转克罗地亚，晋级世界杯十六强。",
                    "第53分钟，佩里西奇为克罗地亚先拔头筹，葡萄牙被逼到必须进攻的局面。",
                    "第68分钟，VAR之后葡萄牙获得点球，克里斯蒂亚诺 罗纳尔多冷静命中，把比分扳平。",
                    "第90加4分钟，贡萨洛 拉莫斯完成绝杀。葡萄牙惊险晋级，下一轮将面对西班牙。",
                ],
                "upload_text": (
                    "葡萄牙2比1克罗地亚\n\n"
                    "第53分钟佩里西奇先破门，第68分钟C罗点球扳平，第90+4分钟贡萨洛拉莫斯完成绝杀。\n"
                    "葡萄牙晋级世界杯16强，下一轮对阵西班牙。\n\n"
                    "#葡萄牙队 #克罗地亚队 #C罗 #贡萨洛拉莫斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Ronaldo keeps Portugal alive!",
                "cover_text": "RONALDO PENALTY\nRAMOS WINS IT AT 90+4",
                "titles": ["Perisic put Croatia ahead", "Ronaldo levelled from the spot", "Ramos won it at 90+4"],
                "bodies": [
                    "Croatia struck first after halftime\nPortugal had to chase the game",
                    "After VAR, Ronaldo converted the penalty\nPortugal were back level",
                    "Leao crossed, Ramos glanced it in\nPortugal reach the Round of 16",
                ],
                "tts_segments": [
                    "Ronaldo keeps Portugal alive! Portugal beat Croatia two one, and move into the Round of 16.",
                    "In the fifty third minute, Ivan Perisic gave Croatia the lead, and Portugal were suddenly under real pressure.",
                    "Then came the VAR check and the penalty. In the sixty eighth, Cristiano Ronaldo scored from the spot to make it one one.",
                    "At ninety plus four, Goncalo Ramos glanced in the winner from Rafael Leao's cross. Portugal survive the drama and set up Spain next.",
                ],
                "upload_text": (
                    "Portugal 2-1 Croatia.\n\n"
                    "Ivan Perisic scored in the 53rd, Cristiano Ronaldo equalised from the spot in the 68th, and Goncalo Ramos won it at 90+4.\n"
                    "Portugal move into the Round of 16 to face Spain.\n\n"
                    "#Portugal #Croatia #CristianoRonaldo #GoncaloRamos #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    }
]


EXPECTED_FIXTURES = ["PORTUGAL v CROATIA"]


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
    validate_round_of_32_winner_advances_to_round_of_16(texts, "worldcup_iq_day28 portugal stage text")
    validate_match_scorer_terms(
        _collect_match_text(MATCHES[0]),
        required_terms=("53'", "68'", "90+4'", "PERISIC", "RONALDO", "RAMOS"),
        label="Portugal v Croatia scorers",
    )


def main():
    validate_expected_fixture_scope(EXPECTED_FIXTURES, EXPECTED_FIXTURES, "worldcup_iq_day28 portugal fixtures")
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
