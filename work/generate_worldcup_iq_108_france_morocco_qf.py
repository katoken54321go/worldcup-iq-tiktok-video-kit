import sys
from pathlib import Path

import generate_worldcup_iq_99_100_round16_results as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_text_integrity,
)


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS
# The shared renderer defaults to the Round of 16 label. This video is a quarter-final.
gen.DAY = "QUARTER-FINALS"
FIFA_SCHEDULE = (
    "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/"
    "articles/match-schedule-fixtures-results-teams-stadiums"
)
MATCH_REPORT = "https://cadenaser.com/nacional/2026/07/09/francia-2-0-marruecos-resumen-resultado-y-goles-del-partido-de-cuartos-de-final-del-mundial-2026-cadena-ser/"


MATCHES = [
    {
        "number": "108",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredeighth_post_france_morocco_qf",
        "fixture": "FRANCE v MOROCCO",
        "score": "FRANCE 2-0 MOROCCO",
        "hero_name": "KYLIAN MBAPPE",
        "hero_asset": ROOT / "work" / "match_assets" / "worldcup_iq_99_100_round16_results" / "kylian_mbappe.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (0, 85, 164),
        "secondary": (237, 41, 57),
        "goal_timeline": [("60", "MBAPPE"), ("66", "DEMBELE")],
        "events": [("HT", "0-0"), ("60'", "MBAPPE"), ("66'", "DEMBELE"), ("FT", "FRANCE TO SF")],
        "pitch_events": [
            ("60' MBAPPE OPENER", (0.26, 0.48), (0.93, 0.43), "accent"),
            ("66' DEMBELE FINISH", (0.58, 0.34), (0.94, 0.46), "white"),
        ],
        "stats": [("2-0", "FINAL"), ("60'", "MBAPPE"), ("66'", "DEMBELE"), ("SF", "FRANCE")],
        "sources": [
            f"FIFA official schedule and results: {FIFA_SCHEDULE}",
            f"Cadena SER match report: {MATCH_REPORT}",
            "Kylian Mbappe photo: https://commons.wikimedia.org/wiki/File:Kylian_Mbapp%C3%A9_2018.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "フランス 2-0 モロッコ",
                "hook": "フランス、準決勝へ！",
                "cover_text": "エムバペとデンベレ\n後半6分間で勝負を決める",
                "titles": ["前半は0-0、モロッコが耐える", "60分、エムバペがこじ開ける", "66分、デンベレで決着"],
                "bodies": [
                    "前半はスコアレス\nモロッコの粘りが緊張感を作る",
                    "左から運び、中央へ侵入\nエムバペが待望の先制点",
                    "追加点までわずか6分\nデンベレが突き放し、準決勝へ",
                ],
                "tts_segments": [
                    "フランス、準決勝進出です！フランス対モロッコは二対ゼロ。エムバペとデンベレ、後半わずか六分間で勝負を決めました。",
                    "前半はゼロ対ゼロ。モロッコは集中した守備で食らいつき、フランスは決定打を出せないままハーフタイムを迎えます。",
                    "だが後半六十分、ついにエムバペ。左から運んで中央へ入り込み、先制点を奪って均衡を壊しました。",
                    "さらに六十六分、デンベレが追加点。フランスは一気に二対ゼロとして準決勝へ。次はスペイン対ベルギーの勝者と激突します。",
                ],
                "upload_text": (
                    "フランス 2-0 モロッコ\n\n"
                    "前半は0-0。後半60分にエムバペが先制し、66分にはデンベレが追加点。\n"
                    "フランスが準決勝へ進出しました。\n\n"
                    f"公式日程・結果: {FIFA_SCHEDULE}\n"
                    f"試合レポート: {MATCH_REPORT}\n\n"
                    "#フランス代表 #モロッコ代表 #エムバペ #デンベレ #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "法国 2-0 摩洛哥",
                "hook": "法国杀进半决赛！",
                "cover_text": "姆巴佩加登贝莱\n六分钟锁定胜局",
                "titles": ["上半场零比零，摩洛哥顶住", "第60分钟，姆巴佩破局", "第66分钟，登贝莱终结比赛"],
                "bodies": [
                    "摩洛哥防守非常专注\n法国上半场无法取得进球",
                    "从左侧推进后切入中路\n姆巴佩打破场上平衡",
                    "六分钟后再下一城\n登贝莱帮助法国晋级半决赛",
                ],
                "tts_segments": [
                    "法国杀进半决赛！法国二比零摩洛哥，姆巴佩和登贝莱在下半场六分钟内连进两球，彻底决定比赛。",
                    "上半场是零比零。摩洛哥依靠高度专注的防守顶住压力，法国迟迟无法找到破门机会。",
                    "但第60分钟，姆巴佩从左侧推进后切入中路，终于打破僵局。法国拿到最关键的领先。",
                    "第66分钟，登贝莱再进一球。法国迅速把比分扩大到二比零，晋级半决赛，下一轮将对阵西班牙和比利时之间的胜者。",
                ],
                "upload_text": (
                    "法国 2-0 摩洛哥\n\n"
                    "上半场双方零比零。第60分钟姆巴佩破门，第66分钟登贝莱扩大比分。\n"
                    "法国晋级世界杯半决赛。\n\n"
                    f"FIFA官方赛程和结果: {FIFA_SCHEDULE}\n"
                    f"比赛报告: {MATCH_REPORT}\n\n"
                    "#法国队 #摩洛哥队 #姆巴佩 #登贝莱 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "France 2-0 Morocco",
                "hook": "FRANCE ARE INTO THE SEMIS!",
                "cover_text": "MBAPPE AND DEMBELE\nSIX MINUTES DECIDE IT",
                "titles": ["0-0 at the break", "60': Mbappe breaks through", "66': Dembele seals it"],
                "bodies": [
                    "Morocco stayed disciplined\nFrance could not find the opener",
                    "A left-side drive opened the space\nMbappe broke the deadlock",
                    "Six minutes later, the second arrived\nDembele sends France to the semis",
                ],
                "tts_segments": [
                    "France are into the semi-finals! France two, Morocco nil, and Mbappe plus Dembele decided it in a ruthless six-minute spell after the break.",
                    "The first half finished nil nil. Morocco defended with discipline and focus, while France could not turn their pressure into a breakthrough.",
                    "Then in the sixtieth minute, Mbappe drove in from the left and found the opening goal. The deadlock was finally broken.",
                    "Six minutes later, Dembele added the second. France are through to the semi-finals, where Spain or Belgium will be waiting.",
                ],
                "upload_text": (
                    "France 2-0 Morocco.\n\n"
                    "It was scoreless at half-time, then Kylian Mbappe struck at 60' and Ousmane Dembele added a second at 66'.\n"
                    "France are into the World Cup semi-finals.\n\n"
                    f"Official schedule and results: {FIFA_SCHEDULE}\n"
                    f"Match report: {MATCH_REPORT}\n\n"
                    "#France #Morocco #KylianMbappe #OusmaneDembele #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_TIMELINES = {"FRANCE v MOROCCO": [("60", "MBAPPE"), ("66", "DEMBELE")]}


def validate_match_data(selected):
    expected = ["FRANCE v MOROCCO"]
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, expected, "quarter-final results July 10 JST")
    for match in selected:
        validate_match_goal_timeline(
            match["goal_timeline"],
            EXPECTED_TIMELINES[match["fixture"]],
            f"{match['fixture']} goal timeline",
        )
        for lang, spec in match["lang"].items():
            texts = [spec["upload_text"], *spec["tts_segments"], *spec["titles"], *spec["bodies"]]
            for text in texts:
                validate_text_integrity(text, label=f"{match['number']} {lang}", language="chinese" if lang == "zh" else None)


def main():
    validate_match_data(MATCHES)
    api_key = gen.base.api_key()
    for match in MATCHES:
        print(match["out_dir"].name)
        gen.render_match(api_key, match)


if __name__ == "__main__":
    main()
