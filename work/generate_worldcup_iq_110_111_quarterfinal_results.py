import sys
from pathlib import Path

import generate_worldcup_iq_99_100_round16_results as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_text_integrity,
)


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_110_111_quarterfinal_results"
REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS
gen.DAY = "QUARTER-FINALS"
FIFA_SCHEDULE = (
    "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/"
    "articles/match-schedule-fixtures-results-teams-stadiums"
)


MATCHES = [
    {
        "number": "110",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredtenth_post_norway_england_qf",
        "fixture": "NORWAY v ENGLAND",
        "score": "NORWAY 1-2 ENGLAND AET",
        "hero_name": "JUDE BELLINGHAM",
        "hero_asset": ROOT / "work" / "match_assets" / "worldcup_iq_27_england_croatia" / "jude_bellingham_england_action_cropped_cc.jpg",
        "hero_credit": "Photo: Hossein Zohrevand / Wikimedia Commons / CC BY 4.0",
        "accent": (207, 33, 56),
        "secondary": (255, 255, 255),
        "goal_timeline": [("36", "SCHJELDERUP"), ("45+2", "BELLINGHAM"), ("93", "BELLINGHAM")],
        "events": [("36'", "SCHJELDERUP"), ("45+2'", "BELLINGHAM"), ("93'", "BELLINGHAM"), ("AET", "ENGLAND TO SF")],
        "pitch_events": [
            ("36' LEFT-FOOT CURL", (0.62, 0.60), (0.95, 0.35), "accent"),
            ("45+2' BELLINGHAM", (0.74, 0.35), (0.94, 0.54), "white"),
            ("93' ROGERS SHOT", (0.50, 0.45), (0.86, 0.46), "white"),
        ],
        "stats": [("2-1", "AET"), ("2", "BELLINGHAM"), ("93'", "WINNER"), ("SF", "vs ARGENTINA")],
        "sources": [
            f"FIFA official schedule and results: {FIFA_SCHEDULE}",
            "Associated Press report: https://apnews.com/article/f246f138c3a8563cb5a0e3f4037e930a",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/11/norway-v-england-world-cup-2026-quarter-final-live",
            "Jude Bellingham photo: https://commons.wikimedia.org/wiki/Category:Jude_Bellingham",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "ノルウェー 1-2 イングランド 延長",
                "hook": "ベリンガム、2発で救う！",
                "cover_text": "45+2分と延長3分\nイングランド、準決勝へ",
                "titles": ["36分、ノルウェーが先制", "前半終了間際、同点", "延長3分、またベリンガム"],
                "bodies": [
                    "シェルデルップが左足で鮮烈弾\n優勝候補を先に揺さぶる",
                    "ベリンガムが左足で仕留める\n土壇場で試合を振り出しへ",
                    "ロジャーズの強烈なシュート\nこぼれ球へ最速で反応",
                ],
                "tts_segments": [
                    "ベリンガム、二発でイングランドを救いました！ノルウェー対イングランドは延長の末、一対二。イングランドが準決勝進出です。",
                    "三十六分、ノルウェーが先制。アンドレアス・シェルデルップが左足で鮮やかに巻き込み、優勝候補を追い詰めます。",
                    "しかし前半アディショナルタイム二分、ジュード・ベリンガムが左足で同点弾。さらに延長前半三分、ロジャーズの強烈なシュートのこぼれ球へ飛び込みました。",
                    "大舞台でまたも二得点。ハーランドを無得点に抑えたイングランドは、次戦で王者アルゼンチンと激突。決勝を懸けた超重量級カードです。",
                ],
                "upload_text": (
                    "ノルウェー 1-2 イングランド 延長\n\n"
                    "36分にシェルデルップが先制。前半45+2分にベリンガムが同点弾を決めました。\n"
                    "延長前半3分、ロジャーズのシュートのこぼれ球をベリンガムが押し込み決勝点。\n"
                    "イングランドは準決勝でアルゼンチンと対戦します。\n\n"
                    "試合レポート: https://apnews.com/article/f246f138c3a8563cb5a0e3f4037e930a\n\n"
                    "#イングランド代表 #ノルウェー代表 #ベリンガム #ワールドカップ #準々決勝 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "挪威 1-2 英格兰 加时",
                "hook": "贝林厄姆双响救主！",
                "cover_text": "半场补时加加时第3分钟\n英格兰晋级四强",
                "titles": ["第36分钟，挪威先拔头筹", "上半场补时，英格兰扳平", "加时第3分钟，贝林厄姆再现"],
                "bodies": [
                    "谢尔德鲁普左脚轰出精彩弧线\n挪威率先制造震动",
                    "贝林厄姆左脚完成终结\n英格兰在半场前追平",
                    "罗杰斯远射造成脱手\n贝林厄姆第一时间补射",
                ],
                "tts_segments": [
                    "贝林厄姆双响救主！挪威一比二英格兰，比赛进入加时，英格兰最终挺进世界杯四强。",
                    "第36分钟，挪威率先破门。安德烈亚斯 谢尔德鲁普左脚兜出漂亮弧线，把夺冠热门逼入困境。",
                    "上半场补时第2分钟，裘德 贝林厄姆左脚扳平。加时第3分钟，罗杰斯远射造成门将脱手，贝林厄姆迅速补射得分。",
                    "两粒关键进球，哈兰德则被限制到没有进球。英格兰将在半决赛对阵卫冕冠军阿根廷，这将是一场真正的重量级对决。",
                ],
                "upload_text": (
                    "挪威 1-2 英格兰，加时赛结束\n\n"
                    "第36分钟谢尔德鲁普破门。上半场补时第2分钟，贝林厄姆扳平比分。\n"
                    "加时第3分钟，贝林厄姆补射完成绝杀。\n"
                    "英格兰将在半决赛对阵阿根廷。\n\n"
                    "比赛报告: https://apnews.com/article/f246f138c3a8563cb5a0e3f4037e930a\n\n"
                    "#英格兰队 #挪威队 #贝林厄姆 #世界杯 #四分之一决赛 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Norway 1-2 England AET",
                "hook": "BELLINGHAM SAVES ENGLAND!",
                "cover_text": "TWO GOALS, ONE SEMI-FINAL\nARGENTINA AWAIT",
                "titles": ["36': Norway strike first", "45+2': England level", "93': Bellingham again"],
                "bodies": [
                    "Schjelderup curled in with his left\nNorway rocked the favourites",
                    "Bellingham finished with his left\nEngland escaped before the break",
                    "Rogers forced a rebound\nBellingham reacted first",
                ],
                "tts_segments": [
                    "Bellingham has saved England! Norway one, England two after extra time, and the Three Lions are into the World Cup semi-finals.",
                    "Andreas Schjelderup stunned them in the thirty sixth minute, curling a brilliant left-footed finish into the far corner.",
                    "But at forty five plus two, Jude Bellingham levelled with his left foot. Then in the ninety third, Morgan Rogers forced a rebound and Bellingham reacted first.",
                    "Two huge goals, while Haaland was held scoreless. England now face defending champions Argentina in a heavyweight semi-final.",
                ],
                "upload_text": (
                    "Norway 1-2 England after extra time.\n\n"
                    "Andreas Schjelderup opened the scoring at 36', before Jude Bellingham levelled at 45+2.\n"
                    "Bellingham pounced on a rebound in the 93rd minute to send England into a semi-final against Argentina.\n\n"
                    "Match report: https://apnews.com/article/f246f138c3a8563cb5a0e3f4037e930a\n\n"
                    "#England #Norway #JudeBellingham #WorldCup #QuarterFinal #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "111",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredeleventh_post_argentina_switzerland_qf",
        "fixture": "ARGENTINA v SWITZERLAND",
        "score": "ARGENTINA 3-1 SWITZERLAND AET",
        "hero_name": "JULIAN ALVAREZ",
        "hero_asset": ASSET_DIR / "julian_alvarez_argentina_portrait.jpg",
        "hero_credit": "Photo: Argentina.gob.ar / Wikimedia Commons / CC BY 4.0",
        "accent": (108, 172, 228),
        "secondary": (255, 255, 255),
        "goal_timeline": [("10", "MAC ALLISTER"), ("67", "NDOYE"), ("112", "ALVAREZ"), ("120+1", "LAUTARO")],
        "events": [("10'", "MAC ALLISTER"), ("67'", "NDOYE"), ("112'", "ALVAREZ"), ("120+1'", "LAUTARO")],
        "pitch_events": [
            ("10' MESSI CORNER", (0.05, 0.20), (0.92, 0.42), "accent"),
            ("112' ALVAREZ ROCKET", (0.62, 0.47), (0.95, 0.34), "white"),
            ("120+1' LAUTARO", (0.58, 0.62), (0.94, 0.48), "accent"),
        ],
        "stats": [("3-1", "AET"), ("112'", "ALVAREZ"), ("120+1", "LAUTARO"), ("SF", "vs ENGLAND")],
        "sources": [
            f"FIFA official schedule and results: {FIFA_SCHEDULE}",
            "Associated Press report: https://apnews.com/article/d47ccb4ac5b3af67eca1f82228155174",
            "AFC match report: https://www.the-afc.com/en/national/fifa_world_cup.html/news/q-final-argentina-3-1-switzerland-aet",
            "Julian Alvarez photo: https://commons.wikimedia.org/wiki/File:Argentina_national_football_team_-_2_-_2022_(Juli%C3%A1n_%C3%81lvarez).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "アルゼンチン 3-1 スイス 延長",
                "hook": "112分、アルバレスの衝撃弾！",
                "cover_text": "延長で王者が覚醒\nアルゼンチン、準決勝へ",
                "titles": ["10分、メッシCKから先制", "67分、スイスが追いつく", "112分、アルバレスが破壊"],
                "bodies": [
                    "マック・アリスターがヘッド\nメッシの左CKを仕留める",
                    "ンドイェが同点弾\n王者を延長戦へ引きずり込む",
                    "アルバレスが右足で豪快弾\n最後はラウタロが試合を締める",
                ],
                "tts_segments": [
                    "百十二分、アルバレスの衝撃弾です！アルゼンチン対スイスは延長の末、三対一。王者が準決勝へ進みました。",
                    "十分、メッシの左コーナーキックを、アレクシス・マック・アリスターがヘッド。アルゼンチンが理想的に先制します。",
                    "しかし六十七分、ダン・ンドイェが同点弾。直後にスイスは退場者を出しますが、十人で耐え、試合は延長戦へ。",
                    "そして百十二分、フリアン・アルバレスがエリア外から右足一閃。最後はラウタロ・マルティネスも決め、次はイングランドとの準決勝です。",
                ],
                "upload_text": (
                    "アルゼンチン 3-1 スイス 延長\n\n"
                    "10分、メッシの左CKからマック・アリスターが先制。67分にンドイェが同点弾。\n"
                    "延長112分、フリアン・アルバレスが強烈なミドルで決勝点。120+1分にラウタロが追加点を決めました。\n"
                    "アルゼンチンは準決勝でイングランドと対戦します。\n\n"
                    "試合レポート: https://apnews.com/article/d47ccb4ac5b3af67eca1f82228155174\n\n"
                    "#アルゼンチン代表 #スイス代表 #フリアンアルバレス #メッシ #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "阿根廷 3-1 瑞士 加时",
                "hook": "第112分钟，阿尔瓦雷斯世界波！",
                "cover_text": "加时赛冠军觉醒\n阿根廷挺进四强",
                "titles": ["第10分钟，梅西角球助攻", "第67分钟，瑞士扳平", "第112分钟，阿尔瓦雷斯轰开大门"],
                "bodies": [
                    "麦卡利斯特头球破门\n梅西左侧角球送出助攻",
                    "恩多耶完成扳平\n瑞士把比赛拖入加时",
                    "阿尔瓦雷斯右脚轰出世界波\n劳塔罗最后锁定胜局",
                ],
                "tts_segments": [
                    "第112分钟，阿尔瓦雷斯轰出世界波！阿根廷三比一瑞士，比赛经过加时，卫冕冠军挺进四强。",
                    "第10分钟，梅西从左侧开出角球，亚历克西斯 麦卡利斯特头球破门，阿根廷取得理想开局。",
                    "第67分钟，丹 恩多耶扳平比分。随后瑞士出现红牌，但十人顽强守住常规时间，把比赛拖入加时。",
                    "第112分钟，胡利安 阿尔瓦雷斯禁区外右脚爆射破门。补时阶段劳塔罗再进一球，阿根廷将在半决赛对阵英格兰。",
                ],
                "upload_text": (
                    "阿根廷 3-1 瑞士，加时赛结束\n\n"
                    "第10分钟，梅西角球助攻麦卡利斯特头球破门。第67分钟恩多耶扳平。\n"
                    "第112分钟阿尔瓦雷斯远射绝杀，第120+1分钟劳塔罗锁定胜局。\n"
                    "阿根廷将在半决赛对阵英格兰。\n\n"
                    "比赛报告: https://apnews.com/article/d47ccb4ac5b3af67eca1f82228155174\n\n"
                    "#阿根廷队 #瑞士队 #阿尔瓦雷斯 #梅西 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Argentina 3-1 Switzerland AET",
                "hook": "ALVAREZ ROCKET IN THE 112TH!",
                "cover_text": "ARGENTINA WAKE UP IN EXTRA TIME\nENGLAND AWAIT",
                "titles": ["10': Messi corner, Mac Allister goal", "67': Switzerland level", "112': Alvarez detonates"],
                "bodies": [
                    "Mac Allister powered in the header\nMessi delivered from the left corner",
                    "Ndoye found the equalizer\nTen-man Switzerland forced extra time",
                    "Alvarez blasted in from distance\nLautaro added the final goal",
                ],
                "tts_segments": [
                    "Alvarez with a rocket in the one hundred twelfth minute! Argentina three, Switzerland one after extra time, and the champions are into the semi-finals.",
                    "In the tenth minute, Messi's left-side corner found Alexis Mac Allister, who powered in the opening header.",
                    "Dan Ndoye levelled in the sixty seventh. Switzerland then went down to ten men, but survived regulation and forced extra time.",
                    "Then Julian Alvarez exploded from outside the box in the one hundred twelfth. Lautaro Martinez added a late third, and Argentina now face England.",
                ],
                "upload_text": (
                    "Argentina 3-1 Switzerland after extra time.\n\n"
                    "Alexis Mac Allister headed in Messi's corner at 10', before Dan Ndoye levelled at 67'.\n"
                    "Julian Alvarez smashed in the winner at 112', and Lautaro Martinez added the third at 120+1.\n"
                    "Argentina will face England in the semi-finals.\n\n"
                    "Match report: https://apnews.com/article/d47ccb4ac5b3af67eca1f82228155174\n\n"
                    "#Argentina #Switzerland #JulianAlvarez #LionelMessi #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_TIMELINES = {
    "NORWAY v ENGLAND": [("36", "SCHJELDERUP"), ("45+2", "BELLINGHAM"), ("93", "BELLINGHAM")],
    "ARGENTINA v SWITZERLAND": [("10", "MAC ALLISTER"), ("67", "NDOYE"), ("112", "ALVAREZ"), ("120+1", "LAUTARO")],
}


def validate_match_data(selected):
    expected = ["NORWAY v ENGLAND", "ARGENTINA v SWITZERLAND"]
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, expected if len(selected) == len(MATCHES) else actual, "quarter-final results July 12 JST")
    for match in selected:
        validate_match_goal_timeline(match["goal_timeline"], EXPECTED_TIMELINES[match["fixture"]], f"{match['fixture']} goal timeline")
        for lang, spec in match["lang"].items():
            texts = [spec["upload_text"], *spec["tts_segments"], *spec["titles"], *spec["bodies"]]
            for text in texts:
                validate_text_integrity(text, label=f"{match['number']} {lang}", language="chinese" if lang == "zh" else None)


def main():
    selected_args = set(sys.argv[1:])
    selected = [match for match in MATCHES if not selected_args or match["number"] in selected_args]
    validate_match_data(selected)
    api_key = gen.base.api_key()
    for match in selected:
        print(match["out_dir"].name)
        gen.render_match(api_key, match)


if __name__ == "__main__":
    main()
