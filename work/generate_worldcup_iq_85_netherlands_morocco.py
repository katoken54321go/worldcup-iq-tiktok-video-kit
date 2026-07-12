import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope, validate_round_of_32_winner_advances_to_round_of_16


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_85_netherlands_morocco"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 24"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名はガクポ、イッサ・ディオップ、サイバリ、ブヌを自然な日本語で明瞭に読んでください。"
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
        "number": "85",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightyfifth_post_netherlands_morocco",
        "score": "NETHERLANDS 1-1 MOROCCO, MOROCCO 3-2 PENS",
        "short_score": {
            "ja": "オランダ 1-1 モロッコ PK2-3",
            "zh": "荷兰1比1摩洛哥 点球2比3",
            "en": "Netherlands 1-1 Morocco, 2-3 pens",
        },
        "hero_name": "ISMAEL SAIBARI",
        "hero_asset": ASSET_DIR / "ismael_saibari_cover_safe.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (213, 28, 45),
        "secondary": (0, 98, 51),
        "events": [("72'", "GAKPO"), ("90+1'", "DIOP"), ("PENS", "BOUNOU SAVES"), ("WIN", "SAIBARI")],
        "pitch_events": [
            ("GAKPO RUN", (0.28, 0.56), (0.84, 0.48), "white"),
            ("DIOP HEADER", (0.76, 0.33), (0.94, 0.47), "accent"),
            ("SAIBARI PEN", (0.72, 0.54), (0.95, 0.54), "accent"),
        ],
        "stats": [("72'", "GAKPO"), ("90+1", "DIOP"), ("3-2", "PENS"), ("R16", "MOROCCO")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/29/netherlands-v-morocco-world-cup-2026-last-32-live",
            "The Times live report: https://www.thetimes.com/sport/football/world-cup/article/world-cup-2026-latest-news-live-scores-team-updates-brazil-japan-germany-netherlands-gcz6mv0mm",
            "Ismael Saibari image: https://commons.wikimedia.org/wiki/File:Ismael_Saibari.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "モロッコ、PKで16強へ！",
                "cover_text": "90+1分に追いつき\nサイバリが決めた",
                "titles": ["72分、ガクポが均衡を破る", "90+1分、モロッコが蘇る", "PK戦でブヌとサイバリ"],
                "bodies": [
                    "オランダは左から抜け出しガクポ\n終盤に先制して勝利へ近づいた",
                    "だが追加タイムにイッサ・ディオップ\nヘディングで土壇場の同点弾",
                    "ブヌが止めて流れを作る\n最後はサイバリが16強への一撃",
                ],
                "tts_segments": [
                    "モロッコ、PK戦でベストじゅうろくへ！オランダ対モロッコは一対一、PK三対二でモロッコが劇的突破です。",
                    "ななじゅうにふん、オランダはガクポが抜け出して先制。終盤の一撃で、試合は一気にオランダへ傾きました。",
                    "しかし後半アディショナルタイム、きゅうじゅういっぷん。イッサ・ディオップがヘディングで押し込み、モロッコが土壇場で追いつきます。",
                    "PK戦ではブヌが存在感を見せ、最後はサイバリが決め切る。モロッコがオランダを退け、堂々のベストじゅうろく進出です。",
                ],
                "upload_text": (
                    "オランダ 1-1 モロッコ、PK2-3でモロッコ勝利\n\n"
                    "72分にガクポが先制。90+1分、イッサ・ディオップが土壇場で同点。\n"
                    "PK戦ではブヌが流れを作り、最後はサイバリが決めてモロッコがベスト16へ進みました。\n\n"
                    "参考: https://www.theguardian.com/football/live/2026/jun/29/netherlands-v-morocco-world-cup-2026-last-32-live\n\n"
                    "#オランダ代表 #モロッコ代表 #サイバリ #ブヌ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "摩洛哥点球晋级16强",
                "cover_text": "第91分钟扳平\n萨伊巴里罚进制胜球",
                "titles": ["第72分钟加克波破局", "第91分钟摩洛哥复活", "点球大战决出胜负"],
                "bodies": [
                    "荷兰从左路打出突破\n加克波在终盘阶段完成破门",
                    "补时阶段迪奥普头球扳平\n摩洛哥把比赛拖入点球大战",
                    "布努扑救改变节奏\n萨伊巴里罚进16强点球",
                ],
                "tts_segments": [
                    "摩洛哥通过点球大战晋级十六强。荷兰一比一摩洛哥，点球二比三，摩洛哥完成戏剧性突破。",
                    "第72分钟，荷兰由加克波打破僵局。这个进球让比赛在最后阶段明显偏向荷兰。",
                    "但补时第91分钟，迪奥普头球破门，摩洛哥在最后时刻把比分扳平。",
                    "点球大战中，布努展现关键影响力。最后萨伊巴里罚进制胜点球，摩洛哥淘汰荷兰，强势进入十六强。",
                ],
                "upload_text": (
                    "荷兰1比1摩洛哥，点球2比3\n\n"
                    "第72分钟加克波为荷兰破门，第90+1分钟迪奥普头球扳平。\n"
                    "点球大战中布努发挥关键作用，萨伊巴里罚进制胜点球，摩洛哥晋级16强。\n\n"
                    "比赛参考: https://www.theguardian.com/football/live/2026/jun/29/netherlands-v-morocco-world-cup-2026-last-32-live\n\n"
                    "#荷兰队 #摩洛哥队 #萨伊巴里 #布努 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Morocco reach the Round of 16!",
                "cover_text": "90+1 EQUALIZER\nSAIBARI SENT THEM THROUGH",
                "titles": ["Gakpo broke the game open", "Morocco refused to go", "Bounou and Saibari sealed it"],
                "bodies": [
                    "Netherlands found the left-side run\nGakpo finished in the 72nd minute",
                    "Issa Diop headed in at 90+1\nMorocco dragged it to penalties",
                    "Bounou made the saves\nSaibari sent Morocco to the last 16",
                ],
                "tts_segments": [
                    "Morocco are into the Round of 16 on penalties! Netherlands one, Morocco one, and Morocco win the shootout three two.",
                    "In the seventy second minute, Cody Gakpo broke through and scored. It looked like the Netherlands had found the knockout punch.",
                    "But in the ninety first minute, Issa Diop headed Morocco level, and suddenly the whole match flipped into a penalty shootout.",
                    "Then came Bounou's saves, and Ismael Saibari's decisive kick. Morocco knock out the Netherlands and march into the last sixteen.",
                ],
                "upload_text": (
                    "Netherlands 1-1 Morocco, Morocco win 3-2 on penalties.\n\n"
                    "Cody Gakpo scored in the 72nd minute, but Issa Diop equalized at 90+1 to force penalties.\n"
                    "Bounou made the saves, and Ismael Saibari converted the decisive kick to send Morocco into the Round of 16.\n\n"
                    "Match reference: https://www.theguardian.com/football/live/2026/jun/29/netherlands-v-morocco-world-cup-2026-last-32-live\n\n"
                    "#Netherlands #Morocco #IsmaelSaibari #Bounou #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    }
]


def main():
    validate_expected_fixture_scope(["NETHERLANDS v MOROCCO"], ["NETHERLANDS v MOROCCO"], "worldcup_iq_85 fixtures")
    stage_texts = []
    for match in MATCHES:
        stage_texts.extend([match.get("score", ""), str(match.get("short_score", "")), str(match.get("stats", ""))])
        for spec in match["lang"].values():
            stage_texts.extend(
                [
                    spec.get("hook", ""),
                    spec.get("cover_text", ""),
                    "\n".join(spec.get("titles", [])),
                    "\n".join(spec.get("bodies", [])),
                    "\n".join(spec.get("tts_segments", [])),
                    spec.get("upload_text", ""),
                ]
            )
    validate_round_of_32_winner_advances_to_round_of_16(stage_texts, "worldcup_iq_85 Netherlands v Morocco")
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
