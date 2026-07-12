from pathlib import Path

import generate_worldcup_iq_99_100_round16_results as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_text_integrity,
)


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS
gen.DAY = "QUARTER-FINALS"
FIFA_SCHEDULE = (
    "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/"
    "articles/match-schedule-fixtures-results-teams-stadiums"
)
AP_REPORT = "https://apnews.com/article/780243a17571b6b2b26074b66feec90a"
CADENA_REPORT = "https://cadenaser.com/nacional/2026/07/10/espana-2-1-belgica-resumen-resultado-y-goles-del-partido-de-cuartos-de-final-del-mundial-2026-cadena-ser/"


MATCHES = [
    {
        "number": "109",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredninth_post_spain_belgium_qf",
        "fixture": "SPAIN v BELGIUM",
        "score": "SPAIN 2-1 BELGIUM",
        "hero_name": "MIKEL MERINO",
        "hero_asset": ROOT / "work" / "match_assets" / "worldcup_iq_103_104_round16_results" / "mikel_merino.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (199, 45, 45),
        "secondary": (255, 205, 0),
        "goal_timeline": [("30", "FABIAN RUIZ"), ("41", "DE KETELAERE"), ("88", "MERINO")],
        "events": [("30'", "FABIAN RUIZ"), ("41'", "DE KETELAERE"), ("88'", "MERINO"), ("FT", "SPAIN TO SF")],
        "pitch_events": [
            ("30' OLMO SHOT", (0.34, 0.48), (0.84, 0.42), "white"),
            ("FABIAN RUIZ FINISH", (0.84, 0.42), (0.95, 0.47), "accent"),
            ("88' CUBARSI -> MERINO", (0.36, 0.56), (0.94, 0.45), "accent"),
        ],
        "stats": [("2-1", "FINAL"), ("30'", "FABIAN RUIZ"), ("88'", "MERINO"), ("SF", "vs FRANCE")],
        "sources": [
            f"FIFA official schedule and results: {FIFA_SCHEDULE}",
            f"Associated Press match report: {AP_REPORT}",
            f"Cadena SER match report: {CADENA_REPORT}",
            "Mikel Merino photo: https://commons.wikimedia.org/wiki/File:Mikel_Merino_2024.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "スペイン 2-1 ベルギー",
                "hook": "メリノ、88分の決勝弾！",
                "cover_text": "ファビアン・ルイスとメリノ\nスペイン、フランスとの準決勝へ",
                "titles": ["30分、ファビアン・ルイスが先制", "41分、ベルギーが追いつく", "88分、途中出場の英雄"],
                "bodies": [
                    "ダニ・オルモのシュートを\nファビアン・ルイスがこぼれ球で押し込む",
                    "カスターニュのクロスから\nデ・ケテラーレがヘッドで同点",
                    "クバルシのミドルのこぼれ球\nメリノが準決勝行きを決める",
                ],
                "tts_segments": [
                    "メリノ、八十八分の決勝弾！スペイン対ベルギーは二対一。先制点はファビアン・ルイス、最後を決めたのはメリノ。スペインがフランスとの準決勝へ進みます。",
                    "三十分、右サイドからつないだスペイン。ダニ・オルモのシュートをクルトワが止めますが、こぼれ球にファビアン・ルイスが詰めて先制します。",
                    "しかし四十一分、ベルギーも反撃。ティモシー・カスターニュのクロスに、シャルル・デ・ケテラーレがヘッドで合わせ、試合を振り出しに戻しました。",
                    "そして八十八分、途中出場のメリノが再び登場。クバルシのミドルで生まれたこぼれ球を押し込み決勝点。スペイン、フランスとの準決勝へ向かいます。",
                ],
                "upload_text": (
                    "スペイン 2-1 ベルギー\n\n"
                    "30分、オルモのシュートのこぼれ球をファビアン・ルイスが押し込みスペインが先制。\n"
                    "41分にデ・ケテラーレが同点ヘッドを決めるも、88分にメリノが再びこぼれ球を押し込み決勝点。\n"
                    "スペインはフランスとの準決勝へ進出しました。\n\n"
                    f"公式日程・結果: {FIFA_SCHEDULE}\n"
                    f"試合レポート: {AP_REPORT}\n\n"
                    "#スペイン代表 #ベルギー代表 #メリノ #デケテラーレ #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "西班牙 2-1 比利时",
                "hook": "梅里诺第88分钟绝杀！",
                "cover_text": "法比安 鲁伊斯加梅里诺\n西班牙会师法国",
                "titles": ["第30分钟，法比安 鲁伊斯先拔头筹", "第41分钟，比利时扳平", "第88分钟，替补英雄再次出现"],
                "bodies": [
                    "奥尔莫射门被扑出\n法比安 鲁伊斯补射破门",
                    "卡斯塔涅送出传中\n德凯特拉雷头球扳平",
                    "库巴西远射制造混乱\n梅里诺补射送西班牙进四强",
                ],
                "tts_segments": [
                    "梅里诺第88分钟完成绝杀！西班牙二比一比利时，法比安 鲁伊斯先拔头筹，梅里诺最后决定胜局，西班牙将在半决赛对阵法国。",
                    "第30分钟，西班牙从右路组织进攻。奥尔莫的射门被库尔图瓦挡出，法比安 鲁伊斯跟上补射，打破僵局。",
                    "第41分钟，比利时迅速回应。蒂莫西 卡斯塔涅送出传中，夏尔 德凯特拉雷头球破门，把比分扳成一比一。",
                    "第88分钟，替补登场的梅里诺再次成为英雄。库巴西远射造成门前混乱，梅里诺补射得分，西班牙晋级半决赛。",
                ],
                "upload_text": (
                    "西班牙 2-1 比利时\n\n"
                    "第30分钟奥尔莫射门被扑出，法比安 鲁伊斯补射破门。\n"
                    "第41分钟德凯特拉雷头球扳平，但第88分钟梅里诺再次补射完成绝杀。\n"
                    "西班牙将在半决赛对阵法国。\n\n"
                    f"FIFA官方赛程和结果: {FIFA_SCHEDULE}\n"
                    f"比赛报告: {AP_REPORT}\n\n"
                    "#西班牙队 #比利时队 #梅里诺 #德凯特拉雷 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Spain 2-1 Belgium",
                "hook": "MERINO WINS IT IN THE 88TH!",
                "cover_text": "FABIAN RUIZ AND MERINO\nSPAIN SET UP FRANCE SEMI",
                "titles": ["30': Fabian Ruiz strikes first", "41': Belgium hit back", "88': the substitute hero"],
                "bodies": [
                    "Olmo's shot was saved\nFabian Ruiz pounced on the rebound",
                    "Castagne delivered from wide\nDe Ketelaere headed Belgium level",
                    "Cubarsi's long shot caused chaos\nMerino finished Spain's winner",
                ],
                "tts_segments": [
                    "Merino wins it in the eighty eighth! Spain two, Belgium one. Fabian Ruiz scored first, then Mikel Merino sent Spain into a semi-final against France.",
                    "In the thirtieth minute, Spain worked down the right. Dani Olmo's shot was saved by Courtois, but Fabian Ruiz arrived first for the rebound.",
                    "Belgium answered in the forty first. Timothy Castagne crossed, Charles De Ketelaere headed in, and the quarter-final was level again.",
                    "Then came the eighty eighth minute. Substitute Merino pounced after Pau Cubarsi's long shot created a rebound. Spain are through, and France are next.",
                ],
                "upload_text": (
                    "Spain 2-1 Belgium.\n\n"
                    "Fabian Ruiz pounced on Dani Olmo's saved shot at 30', before Charles De Ketelaere headed Belgium level at 41'.\n"
                    "Merino then scored the 88th-minute winner after Pau Cubarsi's long shot created a rebound.\n"
                    "Spain will face France in the semi-finals.\n\n"
                    f"Official schedule and results: {FIFA_SCHEDULE}\n"
                    f"Match report: {AP_REPORT}\n\n"
                    "#Spain #Belgium #MikelMerino #CharlesDeKetelaere #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_TIMELINES = {"SPAIN v BELGIUM": [("30", "FABIAN RUIZ"), ("41", "DE KETELAERE"), ("88", "MERINO")]}


def validate_match_data(selected):
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, ["SPAIN v BELGIUM"], "quarter-final results July 11 JST")
    for match in selected:
        validate_match_goal_timeline(match["goal_timeline"], EXPECTED_TIMELINES[match["fixture"]], f"{match['fixture']} goal timeline")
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
