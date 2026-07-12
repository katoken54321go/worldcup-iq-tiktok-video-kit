import sys
from pathlib import Path

import generate_worldcup_iq_99_100_round16_results as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_text_integrity,
)


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_105_106_round16_results"
REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS


MATCHES = [
    {
        "number": "105",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredfifth_post_argentina_egypt_r16",
        "fixture": "ARGENTINA v EGYPT",
        "score": "ARGENTINA 3-2 EGYPT",
        "hero_name": "ENZO FERNANDEZ",
        "hero_asset": ASSET_DIR / "enzo_fernandez.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (108, 172, 228),
        "secondary": (252, 191, 73),
        "goal_timeline": [("15", "IBRAHIM"), ("67", "ZIKO"), ("79", "ROMERO"), ("83", "MESSI"), ("90+2", "FERNANDEZ")],
        "events": [("15'", "IBRAHIM"), ("67'", "ZIKO"), ("79'", "ROMERO"), ("83'", "MESSI"), ("90+2'", "FERNANDEZ")],
        "pitch_events": [
            ("79' MESSI FK", (0.20, 0.25), (0.90, 0.44), "accent"),
            ("83' MESSI STRIKE", (0.70, 0.42), (0.94, 0.43), "white"),
            ("90+2' LAUTARO -> ENZO", (0.62, 0.28), (0.94, 0.46), "accent"),
        ],
        "stats": [("3-2", "FINAL"), ("79'", "ROMERO"), ("83'", "MESSI"), ("90+2", "ENZO")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/07/argentina-v-egypt-world-cup-2026-last-16-live",
            "Guardian match report: https://www.theguardian.com/football/2026/jul/07/argentina-egypt-world-cup-2026-last-16-match-report",
            "ESPN match report: https://www.espn.com/soccer/report/_/gameId/760509",
            "Enzo Fernandez photo: https://commons.wikimedia.org/wiki/File:Enzo_Fern%C3%A1ndez_WC2022.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "アルゼンチン 3-2 エジプト",
                "hook": "王者、奇跡の大逆転！",
                "cover_text": "0-2から3発\nエンソが決めた劇的弾",
                "titles": ["15分、エジプトが先制", "79分から空気が反転", "90+2分、エンソが完結"],
                "bodies": [
                    "イブラヒムのヘッドで先制\nジコのカウンター弾でまさかの0-2",
                    "メッシFKからロメロが反撃\n4分後、メッシ自身が同点弾",
                    "ラウタロのクロスへエンソ\n王者が土壇場で生き残る",
                ],
                "tts_segments": [
                    "王者アルゼンチン、奇跡の大逆転です！エジプトに二点を先行されながら、終盤三発で三対二。エンソ・フェルナンデスが試合を決めました。",
                    "十五分、エジプトはヤセル・イブラヒムのヘッドで先制。さらに六十七分、モスタファ・ジコが高速カウンターを仕留め、王者を崖っぷちへ追い込みます。",
                    "しかし七十九分、メッシのフリーキックからクリスティアン・ロメロが一点差。八十三分にはメッシ自身が左足で同点弾を叩き込みました。",
                    "そして後半アディショナルタイム二分。ラウタロ・マルティネスのクロスに、エンソが飛び込み決勝ヘッド。アルゼンチン、スイスとの準々決勝へ進みます。",
                ],
                "upload_text": (
                    "アルゼンチン 3-2 エジプト\n\n"
                    "15分にイブラヒム、67分にジコが決めてエジプトが0-2リード。\n"
                    "しかし79分ロメロ、83分メッシ、90+2分エンソ・フェルナンデスでアルゼンチンが劇的逆転。\n"
                    "王者が崖っぷちからベスト8へ進みました。\n\n"
                    "参考: https://www.theguardian.com/football/live/2026/jul/07/argentina-v-egypt-world-cup-2026-last-16-live\n\n"
                    "#アルゼンチン代表 #エジプト代表 #メッシ #エンソフェルナンデス #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "阿根廷 3-2 埃及",
                "hook": "卫冕冠军完成奇迹逆转！",
                "cover_text": "0比2落后到3比2\n恩佐补时绝杀",
                "titles": ["第15分钟，埃及先声夺人", "第79分钟，气势反转", "第92分钟，恩佐完成绝杀"],
                "bodies": [
                    "易卜拉欣头球破门\n齐科反击得手，埃及两球领先",
                    "梅西任意球找到罗梅罗\n四分钟后梅西亲自扳平",
                    "劳塔罗送出传中\n恩佐头球完成不可思议逆转",
                ],
                "tts_segments": [
                    "卫冕冠军阿根廷完成奇迹逆转！从零比二落后，到三比二击败埃及，恩佐 费尔南德斯在补时阶段完成绝杀。",
                    "第15分钟，埃及由亚瑟 易卜拉欣头球破门。第67分钟，穆斯塔法 齐科完成快速反击，把阿根廷逼到悬崖边。",
                    "但第79分钟，梅西任意球助攻罗梅罗追回一球。第83分钟，梅西自己左脚抽射破门，比分被扳成二比二。",
                    "补时第92分钟，劳塔罗 马丁内斯传中，恩佐高速插上头球破门。阿根廷死里逃生，下一轮面对瑞士。",
                ],
                "upload_text": (
                    "阿根廷 3-2 埃及\n\n"
                    "第15分钟易卜拉欣破门，第67分钟齐科扩大比分，埃及一度2比0领先。\n"
                    "阿根廷在第79分钟由罗梅罗追回一球，第83分钟梅西扳平，第90+2分钟恩佐 费尔南德斯头球绝杀。\n"
                    "卫冕冠军惊险进入八强。\n\n"
                    "参考: https://www.theguardian.com/football/live/2026/jul/07/argentina-v-egypt-world-cup-2026-last-16-live\n\n"
                    "#阿根廷队 #埃及队 #梅西 #恩佐费尔南德斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Argentina 3-2 Egypt",
                "hook": "Argentina escape the impossible!",
                "cover_text": "FROM 0-2 TO 3-2\nENZO WINS IT LATE",
                "titles": ["15': Egypt stun the champions", "79': the comeback starts", "90+2': Enzo finishes it"],
                "bodies": [
                    "Ibrahim headed Egypt in front\nZiko's counter made it two",
                    "Messi's free-kick found Romero\nFour minutes later, Messi levelled it",
                    "Lautaro crossed from the right\nEnzo headed Argentina into the quarters",
                ],
                "tts_segments": [
                    "Argentina have escaped the impossible! From two nil down against Egypt, the champions score three late goals and win three two.",
                    "Yasser Ibrahim shocked them in the fifteenth minute. Then Mostafa Ziko finished a lightning counter in the sixty seventh, and Egypt were dreaming.",
                    "But in the seventy ninth minute, Messi's free-kick found Cristian Romero. Four minutes later, Messi himself lashed in the equalizer.",
                    "Then at ninety plus two, Lautaro Martinez crossed from the right and Enzo Fernandez powered in the winning header. Argentina move on to face Switzerland.",
                ],
                "upload_text": (
                    "Argentina 3-2 Egypt.\n\n"
                    "Egypt led 2-0 through Yasser Ibrahim and Mostafa Ziko, but Argentina produced a wild late comeback.\n"
                    "Cristian Romero scored at 79', Lionel Messi levelled at 83', and Enzo Fernandez headed the winner at 90+2.\n\n"
                    "Reference: https://www.theguardian.com/football/live/2026/jul/07/argentina-v-egypt-world-cup-2026-last-16-live\n\n"
                    "#Argentina #Egypt #LionelMessi #EnzoFernandez #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "106",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredsixth_post_switzerland_colombia_r16",
        "fixture": "SWITZERLAND v COLOMBIA",
        "score": "SWITZERLAND 0-0 COLOMBIA, SWITZERLAND 4-3 PENS",
        "hero_name": "GREGOR KOBEL",
        "hero_asset": ASSET_DIR / "gregor_kobel.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 0, 0),
        "secondary": (255, 255, 255),
        "goal_timeline": [("PENS", "SWITZERLAND 4-3")],
        "events": [("120'", "0-0"), ("PENS", "SANCHEZ BAR"), ("PENS", "KOBEL SAVE"), ("WIN", "VARGAS")],
        "pitch_events": [
            ("COLOMBIA CROSSBAR", (0.58, 0.28), (0.95, 0.42), "white"),
            ("KOBEL SAVE", (0.72, 0.52), (0.95, 0.36), "accent"),
            ("VARGAS WINNER", (0.72, 0.52), (0.95, 0.48), "accent"),
        ],
        "stats": [("0-0", "120 MIN"), ("4-3", "PENS"), ("1954", "LAST QF"), ("QF", "SWISS")],
        "sources": [
            "Guardian match report: https://www.theguardian.com/football/2026/jul/08/switzerland-colombia-world-cup-2026-last-16-match-report",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/07/switzerland-v-colombia-world-cup-2026-last-16-live",
            "The Times live report: https://www.thetimes.com/sport/football/world-cup/article/world-cup-2026-latest-news-live-score-team-updates-argentina-egypt-switzerland-colombia-98zgkbpxh",
            "Gregor Kobel photo: https://commons.wikimedia.org/wiki/File:GregorKobel.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "スイス 0-0 コロンビア PK4-3",
                "hook": "コベルがスイスを救う！",
                "cover_text": "PK4-3\n1954年以来のベスト8",
                "titles": ["120分、均衡は破れず", "PK戦、コロンビアに重圧", "最後はバルガスが決める"],
                "bodies": [
                    "コロンビアは延長でクロスバー直撃\nスイスは粘り強く耐え続けた",
                    "サンチェスがバー\nクチョのキックはコベルが止める",
                    "ルベン・バルガスが最後を沈める\nスイスが70年以上ぶりのベスト8へ",
                ],
                "tts_segments": [
                    "コベルがスイスを救いました！スイス対コロンビアは百二十分ゼロ対ゼロ、PK四対三でスイスがベストエイト進出です。",
                    "試合は最後まで張り詰めた神経戦。コロンビアは延長でクロスバー直撃の場面もありましたが、ゴールだけが遠い展開でした。",
                    "PK戦では、ダビンソン・サンチェスがバー。さらにクチョ・エルナンデスのキックを、グレゴール・コベルがビッグセーブします。",
                    "そして最後はルベン・バルガス。冷静に決め切って、スイスは一九五四年以来のワールドカップベストエイト。次はアルゼンチンです。",
                ],
                "upload_text": (
                    "スイス 0-0 コロンビア、PK4-3でスイス勝利\n\n"
                    "120分間はスコアレス。\n"
                    "PK戦ではサンチェスがバー、クチョ・エルナンデスのキックをコベルがセーブ。\n"
                    "最後はルベン・バルガスが決め、スイスが1954年以来のワールドカップベスト8へ進出しました。\n\n"
                    "参考: https://www.theguardian.com/football/2026/jul/08/switzerland-colombia-world-cup-2026-last-16-match-report\n\n"
                    "#スイス代表 #コロンビア代表 #コベル #ルベンバルガス #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "瑞士 0-0 哥伦比亚 点球4-3",
                "hook": "科贝尔拯救瑞士！",
                "cover_text": "点球4比3\n瑞士重返八强",
                "titles": ["120分钟没有进球", "点球大战压力拉满", "巴尔加斯一锤定音"],
                "bodies": [
                    "哥伦比亚加时击中横梁\n瑞士防线始终保持冷静",
                    "桑切斯射中横梁\n科贝尔扑出库乔的点球",
                    "鲁本 巴尔加斯罚进最后一球\n瑞士时隔多年重回八强",
                ],
                "tts_segments": [
                    "科贝尔拯救瑞士！瑞士零比零哥伦比亚，点球大战四比三，瑞士进入世界杯八强。",
                    "120分钟里，比赛始终紧张。哥伦比亚在加时阶段击中横梁，但双方都没能打破僵局。",
                    "点球大战中，达文森 桑切斯射中横梁，库乔 埃尔南德斯的点球又被格雷戈尔 科贝尔扑出。",
                    "最后，鲁本 巴尔加斯冷静罚进制胜点球。瑞士自1954年以来再次进入世界杯八强，下一轮面对阿根廷。",
                ],
                "upload_text": (
                    "瑞士 0-0 哥伦比亚，瑞士点球4-3晋级\n\n"
                    "120分钟双方没有进球。\n"
                    "点球大战中，桑切斯射中横梁，科贝尔扑出库乔 埃尔南德斯的点球。\n"
                    "最后鲁本 巴尔加斯命中制胜点球，瑞士进入八强。\n\n"
                    "参考: https://www.theguardian.com/football/2026/jul/08/switzerland-colombia-world-cup-2026-last-16-match-report\n\n"
                    "#瑞士队 #哥伦比亚队 #科贝尔 #鲁本巴尔加斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Switzerland 0-0 Colombia, 4-3 pens",
                "hook": "Kobel sends Switzerland through!",
                "cover_text": "4-3 ON PENALTIES\nFIRST QF SINCE 1954",
                "titles": ["120 minutes, no breakthrough", "Penalty pressure explodes", "Vargas wins it"],
                "bodies": [
                    "Colombia hit the bar in extra time\nSwitzerland stayed compact and alive",
                    "Davinson Sanchez hit the bar\nKobel saved from Cucho Hernandez",
                    "Ruben Vargas converted the last kick\nSwitzerland reach the quarter-finals",
                ],
                "tts_segments": [
                    "Kobel sends Switzerland through! Switzerland nil, Colombia nil after one hundred twenty minutes, then four three to the Swiss on penalties.",
                    "This was tense from start to finish. Colombia had the bigger extra-time scare, even hitting the crossbar, but Switzerland stayed alive.",
                    "In the shootout, Davinson Sanchez hit the bar, then Gregor Kobel saved from Cucho Hernandez to swing the pressure.",
                    "Ruben Vargas converted the final kick, and Switzerland reach their first World Cup quarter-final since nineteen fifty four. Argentina are next.",
                ],
                "upload_text": (
                    "Switzerland 0-0 Colombia, Switzerland win 4-3 on penalties.\n\n"
                    "After 120 scoreless minutes, Gregor Kobel made the key shootout save from Cucho Hernandez, while Davinson Sanchez hit the bar.\n"
                    "Ruben Vargas converted the decisive penalty to send Switzerland to their first World Cup quarter-final since 1954.\n\n"
                    "Reference: https://www.theguardian.com/football/2026/jul/08/switzerland-colombia-world-cup-2026-last-16-match-report\n\n"
                    "#Switzerland #Colombia #GregorKobel #RubenVargas #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_TIMELINES = {
    "ARGENTINA v EGYPT": [("15", "IBRAHIM"), ("67", "ZIKO"), ("79", "ROMERO"), ("83", "MESSI"), ("90+2", "FERNANDEZ")],
    "SWITZERLAND v COLOMBIA": [("PENS", "SWITZERLAND 4-3")],
}


def validate_match_data(selected):
    expected = ["ARGENTINA v EGYPT", "SWITZERLAND v COLOMBIA"]
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, expected if len(selected) == len(MATCHES) else actual, "round16 July 8 JST fixtures")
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
