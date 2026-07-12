import json
import sys
from pathlib import Path

import generate_worldcup_iq_99_100_round16_results as gen
from video_rules import (
    validate_expected_fixture_scope,
    validate_match_goal_timeline,
    validate_text_integrity,
)


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_101_102_round16_results"
REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS


MATCHES = [
    {
        "number": "101",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredfirst_post_brazil_norway_r16",
        "fixture": "BRAZIL v NORWAY",
        "score": "BRAZIL 1-2 NORWAY",
        "hero_name": "ERLING HAALAND",
        "hero_asset": ASSET_DIR / "erling_haaland.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (186, 12, 47),
        "secondary": (0, 32, 91),
        "goal_timeline": [("79", "HAALAND"), ("90", "HAALAND"), ("90+10", "NEYMAR")],
        "events": [("14'", "NYLAND SAVES PEN"), ("79'", "HAALAND HEADER"), ("90'", "HAALAND AGAIN"), ("90+10'", "NEYMAR PEN")],
        "pitch_events": [
            ("79' HEADER", (0.16, 0.26), (0.92, 0.43), "accent"),
            ("90' SCHJELDERUP -> HAALAND", (0.46, 0.58), (0.94, 0.48), "white"),
            ("90+10' NEYMAR PEN", (0.72, 0.52), (0.95, 0.40), "accent"),
        ],
        "stats": [("2", "HAALAND GOALS"), ("7", "TOURNAMENT GOALS"), ("14'", "PEN SAVE"), ("QF", "NORWAY")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/brazil-norway-match-report-highlights",
            "Guardian match report: https://www.theguardian.com/football/2026/jul/05/brazil-norway-world-cup-2026-last-16-match-report",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/05/brazil-v-norway-world-cup-2026-last-16-live",
            "Erling Haaland photo: local archive from Wikimedia Commons source",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "ブラジル 1-2 ノルウェー",
                "hook": "ハーランド、王国を沈める！",
                "cover_text": "終盤2発\nブラジルまさかの敗退",
                "titles": ["14分、伏線はPKストップ", "79分、怪物のヘディング", "90分、勝負を決めた2発目"],
                "bodies": [
                    "ブルーノのPKをニランが止める\nこのセーブが試合の空気を変えた",
                    "シェルデルップのクロスへ\nハーランドが高く強く合わせる",
                    "終盤にもう一度ハーランド\nネイマールのPK反撃も届かず",
                ],
                "tts_segments": [
                    "ハーランドが、サッカー王国ブラジルを沈めました！ブラジル対ノルウェーは一対二。ノルウェーが歴史的な勝利でベストエイト進出です。",
                    "最初の分岐点は十四分。ブラジルが得たPKを、ニランがビッグセーブ。ここでブラジルが流れをつかみ切れなかったのが大きかったです。",
                    "そして七十九分。シェルデルップのクロスに、エーリング・ハーランドが高く、強く、ヘディングで先制。これが怪物の仕事です。",
                    "九十分にもハーランドが追加点。ネイマールが九十分プラス十ぷんにPKを決めましたが、反撃はここまで。ノルウェー、堂々のベストエイトです。",
                ],
                "upload_text": (
                    "ブラジル 1-2 ノルウェー\n\n"
                    "79分、ハーランドがヘディングで先制。\n"
                    "90分にもハーランドが追加点。ネイマールは90+10分にPKを決めましたが、ブラジルは反撃及ばず敗退。\n"
                    "14分のニランによるPKストップも大きな分岐点でした。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/brazil-norway-match-report-highlights\n\n"
                    "#ノルウェー代表 #ブラジル代表 #ハーランド #ネイマール #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "巴西 1-2 挪威",
                "hook": "哈兰德击沉巴西！",
                "cover_text": "终盘两球\n挪威淘汰五星巴西",
                "titles": ["第14分钟，点球被扑", "第79分钟，哈兰德头球", "第90分钟，再次致命一击"],
                "bodies": [
                    "尼兰扑出布鲁诺的点球\n比赛气势从这里开始改变",
                    "谢尔德鲁普送出传中\n哈兰德高高跃起完成破门",
                    "哈兰德再进一球\n内马尔补时点球仍无法救回巴西",
                ],
                "tts_segments": [
                    "哈兰德击沉巴西！巴西一比二不敌挪威，挪威用历史级胜利闯进世界杯八强。",
                    "第14分钟是第一处转折。巴西获得点球，但尼兰完成关键扑救，巴西没有把优势转化成比分。",
                    "第79分钟，谢尔德鲁普传中，哈兰德高高跃起头球破门。这就是顶级中锋的决定力。",
                    "第90分钟，哈兰德再进一球。内马尔在补时第100分钟罚进点球，但巴西已经追不回来。挪威昂首进入八强。",
                ],
                "upload_text": (
                    "巴西 1-2 挪威\n\n"
                    "第79分钟，哈兰德头球破门。\n"
                    "第90分钟，哈兰德再次进球。内马尔在补时第100分钟点球追回一球，但巴西仍然出局。\n"
                    "第14分钟尼兰扑出点球，是比赛的重要转折点。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/brazil-norway-match-report-highlights\n\n"
                    "#挪威队 #巴西队 #哈兰德 #内马尔 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Brazil 1-2 Norway",
                "hook": "Haaland sinks Brazil!",
                "cover_text": "TWO LATE GOALS\nNORWAY INTO THE QF",
                "titles": ["14': Nyland changed the game", "79': Haaland rises", "90': the knockout punch"],
                "bodies": [
                    "Nyland saved Bruno's penalty\nBrazil never fully recovered control",
                    "Schjelderup crossed from the left\nHaaland powered in the header",
                    "Haaland struck again at 90'\nNeymar's late penalty was not enough",
                ],
                "tts_segments": [
                    "Haaland has sunk Brazil! Brazil one, Norway two, and Norway are into the World Cup quarter-finals with a historic knockout win.",
                    "The first turning point came in the fourteenth minute. Brazil won a penalty, but Nyland saved Bruno Guimaraes' effort and kept the game alive.",
                    "Then in the seventy ninth minute, Andreas Schjelderup crossed, and Erling Haaland rose above everyone to head Norway in front.",
                    "At ninety minutes, Haaland struck again. Neymar scored a penalty at ninety plus ten, but it was too late. Norway march on to face England.",
                ],
                "upload_text": (
                    "Brazil 1-2 Norway.\n\n"
                    "Erling Haaland scored in the 79th and 90th minutes to send Norway into the World Cup quarter-finals.\n"
                    "Neymar converted a 90+10 penalty, but Brazil's comeback ran out of time. Nyland's early penalty save was a huge turning point.\n\n"
                    "Reference: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/brazil-norway-match-report-highlights\n\n"
                    "#Norway #Brazil #ErlingHaaland #Neymar #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "102",
        "out_dir": ROOT / "outputs" / "worldcup_iq_onehundredsecond_post_mexico_england_r16",
        "fixture": "MEXICO v ENGLAND",
        "score": "MEXICO 2-3 ENGLAND",
        "hero_name": "JUDE BELLINGHAM",
        "hero_asset": ASSET_DIR / "jude_bellingham.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (206, 17, 38),
        "secondary": (0, 120, 53),
        "goal_timeline": [("36", "BELLINGHAM"), ("38", "BELLINGHAM"), ("42", "QUINONES"), ("60", "KANE"), ("69", "JIMENEZ")],
        "events": [("36'", "BELLINGHAM"), ("38'", "BELLINGHAM"), ("42'", "QUINONES"), ("54'", "QUANSAH RED"), ("60'", "KANE PEN"), ("69'", "JIMENEZ PEN")],
        "pitch_events": [
            ("36' SAKA CROSS", (0.18, 0.30), (0.91, 0.42), "accent"),
            ("38' KANE LOW BALL", (0.64, 0.34), (0.94, 0.45), "white"),
            ("60' KANE PEN", (0.72, 0.52), (0.95, 0.42), "accent"),
        ],
        "stats": [("3-2", "FINAL"), ("2", "BELLINGHAM"), ("54'", "RED CARD"), ("20-6", "MEX SHOTS")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jul/05/mexico-v-england-world-cup-2026-last-16-live",
            "Guardian match report: https://www.theguardian.com/football/2026/jul/06/england-mexico-match-report-jude-bellingham-harry-kane-world-cup",
            "Jude Bellingham photo: local archive from Wikimedia Commons source",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "score": "メキシコ 2-3 イングランド",
                "hook": "10人イングランド、死闘突破！",
                "cover_text": "ベリンガム2発\nケインPKが決勝点",
                "titles": ["36分、ベリンガム先制", "38分、怒涛の2点目", "10人で耐え切った後半"],
                "bodies": [
                    "サカのクロスをベリンガムが頭で押し込む\nアステカの空気を一瞬で変えた",
                    "高い位置で奪ってケインへ\n折り返しにベリンガムが飛び込む",
                    "54分クアンサー退場\nケインPK後は守り切る総力戦へ",
                ],
                "tts_segments": [
                    "十人のイングランドが、アステカで死闘を制しました！メキシコ対イングランドは二対三。ベリンガム二発、ケインのPKが決勝点です。",
                    "三十六分、サカのクロスにジュード・ベリンガム。ヘディングで先制すると、そのわずか二分後、もう一度ベリンガムがゴール前へ飛び込みます。",
                    "四十二分にキニョネスが返して、五十四分にはクアンサー退場。流れは完全にメキシコへ傾きかけました。",
                    "それでも六十分、ハリー・ケインがPKを沈めます。六十九分にヒメネスが返して一点差。最後はピックフォードと守備陣が体を張り、イングランドがノルウェーとの準々決勝へ進みます。",
                ],
                "upload_text": (
                    "メキシコ 2-3 イングランド\n\n"
                    "36分、38分にベリンガムが連続ゴール。\n"
                    "42分にキニョネス、60分にケインPK、69分にヒメネスPK。\n"
                    "54分にクアンサーが退場したイングランドは、終盤の猛攻を耐え切ってベスト8へ進出しました。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights\n\n"
                    "#イングランド代表 #メキシコ代表 #ベリンガム #ケイン #ワールドカップ #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "score": "墨西哥 2-3 英格兰",
                "hook": "十人英格兰死守晋级！",
                "cover_text": "贝林厄姆两球\n凯恩点球制胜",
                "titles": ["第36分钟，贝林厄姆首开纪录", "第38分钟，两分钟两球", "少一人仍然守住胜利"],
                "bodies": [
                    "萨卡传中到后点\n贝林厄姆头球打破僵局",
                    "前场抢断后交给凯恩\n低平传中再次找到贝林厄姆",
                    "第54分钟夸安萨被罚下\n英格兰靠防守和门将守到最后",
                ],
                "tts_segments": [
                    "十人英格兰在阿兹特克球场守住胜利！墨西哥二比三英格兰，贝林厄姆两球，凯恩点球成为制胜球。",
                    "第36分钟，萨卡传中，贝林厄姆头球破门。仅仅两分钟后，英格兰前场抢断，凯恩低传，贝林厄姆再进一球。",
                    "第42分钟，基尼奥内斯为墨西哥追回一球。第54分钟，夸安萨被红牌罚下，比赛气势完全改变。",
                    "第60分钟，凯恩点球命中。第69分钟，希门尼斯也用点球追回一球。最后阶段，皮克福德和防线顶住压力，英格兰进入八强对阵挪威。",
                ],
                "upload_text": (
                    "墨西哥 2-3 英格兰\n\n"
                    "贝林厄姆在第36和第38分钟连续进球。\n"
                    "基尼奥内斯第42分钟破门，凯恩第60分钟点球命中，希门尼斯第69分钟点球追回一球。\n"
                    "夸安萨第54分钟被罚下后，英格兰少一人守到最后，晋级八强。\n\n"
                    "参考: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights\n\n"
                    "#英格兰队 #墨西哥队 #贝林厄姆 #凯恩 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "score": "Mexico 2-3 England",
                "hook": "Ten-man England survive!",
                "cover_text": "BELLINGHAM BRACE\nKANE PENALTY WINNER",
                "titles": ["36': Bellingham strikes", "38': two goals in two minutes", "Ten men, total survival"],
                "bodies": [
                    "Saka crossed to the back post\nBellingham headed England ahead",
                    "England won it high, Kane crossed low\nBellingham attacked the box again",
                    "Quansah saw red at 54'\nEngland defended the box until the end",
                ],
                "tts_segments": [
                    "Ten-man England have survived at the Azteca! Mexico two, England three, with Jude Bellingham's brace and Harry Kane's penalty sending them through.",
                    "In the thirty sixth minute, Bukayo Saka crossed to the back post and Bellingham headed England in front. Two minutes later, Kane squared it and Bellingham struck again.",
                    "Mexico hit back through Julian Quinones, and when Jarell Quansah was sent off in the fifty fourth minute, the whole match tilted toward the hosts.",
                    "But Kane converted the penalty at sixty minutes. Raul Jimenez answered at sixty nine, then Pickford and the defence held on. England now face Norway.",
                ],
                "upload_text": (
                    "Mexico 2-3 England.\n\n"
                    "Jude Bellingham scored in the 36th and 38th minutes, Harry Kane converted a 60th-minute penalty, and 10-man England survived Mexico's late pressure.\n"
                    "Quiñones and Jiménez scored for Mexico, while Quansah's red card turned the second half into a defensive stand.\n\n"
                    "Reference: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights\n\n"
                    "#England #Mexico #JudeBellingham #HarryKane #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_TIMELINES = {
    "BRAZIL v NORWAY": [("79", "HAALAND"), ("90", "HAALAND"), ("90+10", "NEYMAR")],
    "MEXICO v ENGLAND": [("36", "BELLINGHAM"), ("38", "BELLINGHAM"), ("42", "QUINONES"), ("60", "KANE"), ("69", "JIMENEZ")],
}


def validate_match_data(selected):
    expected = ["BRAZIL v NORWAY", "MEXICO v ENGLAND"]
    actual = [match["fixture"] for match in selected]
    validate_expected_fixture_scope(actual, expected if len(selected) == len(MATCHES) else actual, "round16 July 6 JST fixtures")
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
