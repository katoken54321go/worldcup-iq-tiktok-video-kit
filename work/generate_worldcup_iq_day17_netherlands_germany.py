import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day17_netherlands_germany"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 17"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "ブライアン・ブロビー、コーディ・ガクポ、クリセンシオ・サマーフィル、デニス・ウンダフ、フランク・ケシエを自然な日本語で読んでください。"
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
        "number": "38",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtyeighth_post_netherlands_sweden",
        "score": "NETHERLANDS 5-1 SWEDEN",
        "short_score": {"ja": "オランダ 5-1 スウェーデン", "zh": "荷兰5比1瑞典", "en": "Netherlands 5-1 Sweden"},
        "hero_name": "BRIAN BROBBEY",
        "hero_asset": ASSET_DIR / "brian_brobbey_alt1.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 126, 36),
        "secondary": (34, 78, 180),
        "events": [("5'", "BROBBEY"), ("17'", "BROBBEY"), ("47'", "GAKPO"), ("54'", "GAKPO"), ("59'", "ELANGA"), ("89'", "SUMMERVILLE")],
        "pitch_events": [("GAKPO CROSS", (0.24, 0.34), (0.84, 0.45), "white"), ("BROBBEY", (0.84, 0.45), (0.96, 0.48), "accent"), ("WIDE RUN", (0.30, 0.70), (0.86, 0.52), "accent")],
        "stats": [("2", "BROBBEY"), ("2", "GAKPO"), ("5", "GOALS"), ("TOP", "GROUP F")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/netherlands-sweden-match-report-highlights",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/20/netherlands-v-sweden-world-cup-2026-live",
            "FOX Sports box score: https://www.foxsports.com/soccer/fifa-world-cup-men-netherlands-vs-sweden-jun-20-2026-game-boxscore-647648",
            "Brian Brobbey image: https://commons.wikimedia.org/wiki/File:GAE_-_Ajax_-_52788070671_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "オランダ、5発で完全復活！",
                "cover_text": "ブロビー2発\nガクポも2発の大爆発",
                "titles": ["5分、ブロビーが先制", "ワイド攻撃がスウェーデンを切る", "グループF首位へ浮上"],
                "bodies": [
                    "ガクポのクロスにブロビーが飛び込む\n開始早々に流れをつかんだ",
                    "外から崩し、中央で仕留める\n同じ形を何度も作った",
                    "ブロビー2発、ガクポ2発\nオランダが一気に得失点差を回復",
                ],
                "tts_segments": [
                    "オランダ、五発で完全復活です！スウェーデンを五対一、ブロビーとガクポが二発ずつ決める圧巻の勝利です。",
                    "開始五分、コーディ・ガクポのクロスにブライアン・ブロビー。さらに十七分にもブロビーが決め、序盤で試合を支配しました。",
                    "後半に入ると今度はガクポが二発。外から崩して中央で仕留める形が、スウェーデンの守備を何度も切り裂きます。",
                    "最後はサマーフィルも決めて五点目。オランダはグループF首位へ浮上し、決勝トーナメントへ大きく前進です。",
                ],
                "upload_text": (
                    "オランダ 5-1 スウェーデン\n\n"
                    "ブライアン・ブロビーとコーディ・ガクポが2ゴールずつ。サマーフィルも終盤に決め、オランダが5発快勝です。\n"
                    "ワイドから崩して中央で仕留める形がハマり、グループF首位へ浮上しました。\n\n"
                    "#オランダ代表 #スウェーデン代表 #ブロビー #ガクポ #ワールドカップ #W杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "荷兰五球爆发",
                "cover_text": "布罗贝双响\n加克波也梅开二度",
                "titles": ["第5分钟先打开局面", "边路打穿瑞典防线", "荷兰升至F组第一"],
                "bodies": [
                    "加克波传中找到禁区\n布罗贝抢点完成第一击",
                    "从外线制造空间\n再回到中路完成终结",
                    "布罗贝两球 加克波两球\n荷兰用大胜修复净胜球",
                ],
                "tts_segments": [
                    "荷兰用五个进球宣告回归。五比一击败瑞典，布罗贝和加克波各进两球。",
                    "开场第五分钟，加克波从边路送出传中，布罗贝抢点破门。第十七分钟，布罗贝再次完成终结。",
                    "下半场轮到加克波爆发。他连续两次把边路优势转化成进球，瑞典防线完全被拉开。",
                    "最后萨默维尔再进一球。荷兰升至F组第一，出线形势瞬间变得非常有利。",
                ],
                "upload_text": (
                    "荷兰5比1瑞典\n\n"
                    "布罗贝和加克波各进两球，萨默维尔终场前再下一城。荷兰用五球大胜升至F组第一。\n"
                    "边路进攻和禁区终结都非常清晰，这是一场强势反弹。\n\n"
                    "#荷兰队 #瑞典队 #布罗贝 #加克波 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Netherlands hit five!",
                "cover_text": "BROBBEY x2\nGAKPO x2",
                "titles": ["Brobbey struck in five minutes", "The wide attack kept cutting Sweden", "Top of Group F"],
                "bodies": [
                    "Gakpo crossed, Brobbey attacked\nThe Dutch took control early",
                    "Width created the space\nCentral runs finished the chances",
                    "Brobbey twice, Gakpo twice\nThe Netherlands lead Group F",
                ],
                "tts_segments": [
                    "The Netherlands are back with a statement! Five one over Sweden, with Brian Brobbey and Cody Gakpo scoring twice each.",
                    "After just five minutes, Gakpo's cross found Brobbey. By the seventeenth minute, Brobbey had another and the Dutch had control.",
                    "Then Gakpo took over after halftime. The wide attack kept stretching Sweden, and the central runs kept arriving.",
                    "Summerville added the fifth late. The Netherlands move top of Group F with a huge goal-difference swing.",
                ],
                "upload_text": (
                    "Netherlands beat Sweden 5-1.\n\n"
                    "Brian Brobbey and Cody Gakpo scored twice each, and Crysencio Summerville added the fifth late.\n"
                    "A huge response from the Dutch, who move top of Group F.\n\n"
                    "#Netherlands #Sweden #BrianBrobbey #CodyGakpo #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "39",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtyninth_post_germany_ivory_coast",
        "score": "GERMANY 2-1 COTE D'IVOIRE",
        "short_score": {"ja": "ドイツ 2-1 コートジボワール", "zh": "德国2比1科特迪瓦", "en": "Germany 2-1 Cote d'Ivoire"},
        "hero_name": "DENIZ UNDAV",
        "hero_asset": ASSET_DIR / "deniz_undav.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 213, 65),
        "secondary": (235, 50, 45),
        "events": [("30'", "KESSIE"), ("68'", "UNDAV"), ("90+4'", "UNDAV"), ("FT", "GERMANY THROUGH")],
        "pitch_events": [("AMIRI CROSS", (0.26, 0.34), (0.82, 0.48), "white"), ("UNDAV", (0.82, 0.48), (0.96, 0.47), "accent"), ("NMECHA PASS", (0.60, 0.62), (0.88, 0.50), "accent")],
        "stats": [("30'", "KESSIE"), ("68'", "UNDAV"), ("90+4'", "WINNER"), ("R32", "QUALIFIED")],
        "sources": [
            "Guardian match report: https://www.theguardian.com/football/2026/jun/20/germany-cote-divoire-group-e-match-report",
            "Sky Sports report: https://www.skysports.com/football/news/12098/13553785/world-cup-2026-germany-2-1-ivory-coast-deniz-undav-scores-94th-minute-winner-in-group-e-clash",
            "ESPN final score: https://www.espn.com/soccer/match/_/gameId/760448",
            "Deniz Undav image: https://commons.wikimedia.org/wiki/File:Deniz_undav.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ドイツ、94分に劇的逆転！",
                "cover_text": "ウンダフ2発\n土壇場で決勝Tへ",
                "titles": ["30分、ケシエに先制を許す", "68分、ウンダフが同点弾", "90+4分、最後に刺した"],
                "bodies": [
                    "コートジボワールの速攻に揺さぶられる\nドイツは苦しい前半に",
                    "アミリのクロスからウンダフ\n途中出場組が流れを変えた",
                    "ヌメチャのパスを受けて一撃\nドイツがラウンド32進出",
                ],
                "tts_segments": [
                    "ドイツ、九十四分に劇的逆転です！コートジボワールを二対一、デニス・ウンダフの二発で決勝トーナメント進出です。",
                    "三十分、フランク・ケシエに先制を許し、ドイツは苦しい展開に追い込まれました。",
                    "しかし六十八分、途中出場のウンダフがアミリのクロスに反応。同点に戻し、試合の空気を変えます。",
                    "そして後半アディショナルタイム、ヌメチャのパスを受けたウンダフが決勝弾。ドイツらしい勝負強さが戻ってきました。",
                ],
                "upload_text": (
                    "ドイツ 2-1 コートジボワール\n\n"
                    "30分にケシエに先制されましたが、途中出場のデニス・ウンダフが68分と90+4分に連続ゴール。\n"
                    "ドイツが劇的逆転でラウンド32進出を決めました。\n\n"
                    "#ドイツ代表 #コートジボワール代表 #ウンダフ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "德国94分钟绝杀逆转",
                "cover_text": "温达夫替补双响\n德国惊险晋级",
                "titles": ["第30分钟先丢一球", "第68分钟替补改变比赛", "补时第94分钟完成绝杀"],
                "bodies": [
                    "科特迪瓦利用速度打出反击\n凯西帮助球队取得领先",
                    "阿米里传中制造机会\n温达夫替补登场后完成扳平",
                    "恩梅查送出关键传球\n温达夫冷静打进制胜球",
                ],
                "tts_segments": [
                    "德国在第九十四分钟完成逆转绝杀。二比一击败科特迪瓦，温达夫替补登场打进两球。",
                    "第三十分钟，凯西为科特迪瓦先拔头筹，德国一度被对手的速度和反击压住。",
                    "第六十八分钟，阿米里送出传中，温达夫抓住机会扳平比分，德国重新获得主动。",
                    "补时阶段，恩梅查送出关键传球，温达夫完成致命一击。德国惊险晋级32强。",
                ],
                "upload_text": (
                    "德国2比1科特迪瓦\n\n"
                    "科特迪瓦第30分钟由凯西先取得进球，但替补登场的温达夫在第68分钟和第94分钟连进两球。\n"
                    "德国完成惊险逆转，提前晋级32强。\n\n"
                    "#德国队 #科特迪瓦队 #温达夫 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Germany win it at 90+4!",
                "cover_text": "UNDAV BRACE\nGERMANY THROUGH",
                "titles": ["Kessie stunned Germany", "Undav changed the match", "The 94th-minute winner"],
                "bodies": [
                    "Ivory Coast hit first in transition\nGermany had to chase",
                    "Amiri crossed, Undav arrived\nThe substitutes changed the tempo",
                    "Nmecha found Undav late\nGermany are into the Round of 32",
                ],
                "tts_segments": [
                    "Germany win it at ninety plus four! A two one comeback over Cote d'Ivoire, and Deniz Undav sends them through.",
                    "Franck Kessie put Ivory Coast ahead in the thirtieth minute, and Germany had to chase a dangerous, fast opponent.",
                    "Then the substitutes changed it. Nadiem Amiri crossed, Undav arrived, and Germany were level in the sixty eighth minute.",
                    "Deep in stoppage time, Felix Nmecha found Undav again. One touch, one finish, and Germany are into the Round of thirty two.",
                ],
                "upload_text": (
                    "Germany beat Cote d'Ivoire 2-1.\n\n"
                    "Franck Kessie gave Ivory Coast the lead, but substitute Deniz Undav scored in the 68th minute and again at 90+4.\n"
                    "Germany complete the comeback and reach the Round of 32.\n\n"
                    "#Germany #CotedIvoire #DenizUndav #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def main():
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
