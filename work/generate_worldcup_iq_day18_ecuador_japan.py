import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day18_ecuador_japan"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 18"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名は公式表記を確認し、上田綺世は、うえだ あやせ。鎌田大地は、かまだ だいち。"
        "伊東純也は、いとう じゅんや。中村敬斗は、なかむら けいと。佐野海舟は、さの かいしゅう。"
        "エロイ・ルームも自然な日本語で読んでください。"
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
        "number": "40",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fortieth_post_ecuador_curacao",
        "score": "ECUADOR 0-0 CURACAO",
        "short_score": {"ja": "エクアドル 0-0 キュラソー", "zh": "厄瓜多尔0比0库拉索", "en": "Ecuador 0-0 Curacao"},
        "hero_name": "ELOY ROOM",
        "hero_asset": ASSET_DIR / "eloy_room_alt.png",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 210, 46),
        "secondary": (26, 101, 215),
        "events": [("FT", "0-0"), ("15", "ROOM SAVES"), ("28", "ECUADOR SHOTS"), ("1st", "CURACAO POINT")],
        "pitch_events": [("VALENCIA SHOT", (0.28, 0.38), (0.92, 0.48), "white"), ("ROOM SAVE", (0.92, 0.48), (0.78, 0.50), "accent"), ("WAVE BLOCK", (0.42, 0.64), (0.16, 0.54), "white")],
        "stats": [("15", "SAVES"), ("28", "ECU SHOTS"), ("0-0", "FINAL"), ("1st", "CUW POINT")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/ecuador-curacao-match-report-highlights",
            "Guardian match report: https://www.theguardian.com/football/2026/jun/21/curacao-ecuador-world-cup-group-e-match-report",
            "Sky Sports report: https://www.skysports.com/football/ecuador-vs-curacao/549799",
            "Eloy Room image: https://commons.wikimedia.org/wiki/File:Eloy_Room.png",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "28本撃っても破れない！",
                "cover_text": "ルーム15セーブ\nエクアドル痛恨の0-0",
                "titles": ["エクアドルが撃ち続ける", "ルームが全部止める", "キュラソー史上初の勝ち点"],
                "bodies": [
                    "支配率もシュート数もエクアドル\nだが最後に立ったのはGKルーム",
                    "バレンシアもイェボアも止められる\n15セーブの歴史的ワンマンショー",
                    "キュラソーがW杯初勝ち点\nエクアドルはドイツ戦が重くなる",
                ],
                "tts_segments": [
                    "二十八本撃っても、どうしても破れない！エクアドル対キュラソーはゼロ対ゼロ、主役は十五セーブのエロイ・ルームです。",
                    "エクアドルはボールを握り、何度もゴール前に迫りました。バレンシア、イェボア、次々とシュートを放ちます。",
                    "しかし最後に立ちはだかったのがキュラソーの守護神、エロイ・ルーム。十五セーブという歴史的な数字でゴールを守り切りました。",
                    "キュラソーはワールドカップ初の勝ち点。エクアドルは勝ち切れず、次のドイツ戦が一気に重くなりました。",
                ],
                "upload_text": (
                    "エクアドル 0-0 キュラソー\n\n"
                    "エクアドルは28本のシュートを放ちながら無得点。キュラソーGKエロイ・ルームが15セーブで歴史的な勝ち点1をもぎ取りました。\n"
                    "キュラソーはW杯初勝ち点。エクアドルは次のドイツ戦が大勝負です。\n\n"
                    "#エクアドル代表 #キュラソー代表 #エロイルーム #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "28脚射门也破不了",
                "cover_text": "鲁姆15次扑救\n厄瓜多尔被逼平",
                "titles": ["厄瓜多尔持续围攻", "鲁姆完成门线奇迹", "库拉索拿到历史第一分"],
                "bodies": [
                    "控球和射门都属于厄瓜多尔\n但最后一道门始终打不开",
                    "瓦伦西亚和队友不断射门\n鲁姆用15次扑救守住零封",
                    "库拉索拿到世界杯第一分\n厄瓜多尔出线压力骤增",
                ],
                "tts_segments": [
                    "二十八脚射门也破不了。厄瓜多尔零比零战平库拉索，真正的主角是完成十五次扑救的鲁姆。",
                    "厄瓜多尔掌控比赛，不断把球打进禁区，瓦伦西亚和队友一次次完成射门。",
                    "但库拉索门将鲁姆几乎挡下了一切。十五次扑救，这是足以被记住的一场门将表演。",
                    "库拉索拿到世界杯历史第一分。厄瓜多尔没有赢下这场球，下一轮对德国压力巨大。",
                ],
                "upload_text": (
                    "厄瓜多尔0比0库拉索\n\n"
                    "厄瓜多尔全场28脚射门却无法进球。库拉索门将鲁姆完成15次扑救，帮助球队拿到世界杯历史第一分。\n"
                    "这场平局让厄瓜多尔的出线压力明显变大。\n\n"
                    "#厄瓜多尔队 #库拉索队 #鲁姆 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "28 shots, zero goals!",
                "cover_text": "ROOM 15 SAVES\nCURACAO MAKE HISTORY",
                "titles": ["Ecuador kept shooting", "Room stopped everything", "Curacao's first World Cup point"],
                "bodies": [
                    "Ecuador owned the chances\nBut the final wall was Eloy Room",
                    "Valencia, Yeboah, wave after wave\nRoom produced a historic shutout",
                    "Curacao take their first point\nEcuador now face Germany under pressure",
                ],
                "tts_segments": [
                    "Twenty eight shots, zero goals! Ecuador against Curacao ends nil nil, because Eloy Room turned the night into a goalkeeper clinic.",
                    "Ecuador had the ball, the territory, and the chances. Valencia and Yeboah kept arriving, but the finish never came.",
                    "Room made fifteen saves, a historic World Cup performance, and dragged Curacao to the clean sheet.",
                    "Curacao earn their first ever World Cup point. Ecuador leave frustrated, and now the Germany match becomes massive.",
                ],
                "upload_text": (
                    "Ecuador 0-0 Curacao.\n\n"
                    "Ecuador took 28 shots, but Eloy Room made 15 saves to give Curacao their first-ever World Cup point.\n"
                    "A historic goalkeeper performance, and a painful missed chance for Ecuador.\n\n"
                    "#Ecuador #Curacao #EloyRoom #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "41",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fortyfirst_post_japan_tunisia",
        "score": "TUNISIA 0-4 JAPAN",
        "short_score": {"ja": "チュニジア 0-4 日本", "zh": "突尼斯0比4日本", "en": "Tunisia 0-4 Japan"},
        "hero_name": "AYASE UEDA",
        "hero_asset": ASSET_DIR / "ayase_ueda_alt.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (238, 32, 48),
        "secondary": (26, 88, 210),
        "events": [("4'", "KAMADA"), ("31'", "UEDA"), ("69'", "ITO"), ("84'", "UEDA")],
        "pitch_events": [("NAKAMURA", (0.20, 0.58), (0.75, 0.44), "white"), ("KAMADA", (0.75, 0.44), (0.95, 0.47), "accent"), ("UEDA RUN", (0.40, 0.66), (0.86, 0.50), "accent")],
        "stats": [("2", "UEDA GOALS"), ("4", "JAPAN GOALS"), ("1000", "WC MATCH"), ("+4", "GOAL DIFF")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/tunisia-japan-match-report-highlights",
            "Guardian match report: https://www.theguardian.com/football/2026/jun/21/japan-tunisia-world-cup-group-f-match-report",
            "ESPN match report: https://www.espn.com/soccer/report/_/gameId/760449",
            "Ayase Ueda image: https://commons.wikimedia.org/wiki/File:Go_Ahead_Eagles_-_Feyenoord_-_53679351240_(Ayase_Ueda).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "日本、歴史の1000試合目で4発！",
                "cover_text": "上田綺世2発\n日本がチュニジア粉砕",
                "titles": ["4分、鎌田が一気に刺す", "上田が2発で主役になる", "日本が得失点差でも追い上げる"],
                "bodies": [
                    "中村敬斗のラストパスから鎌田\n開始4分で試合の空気を奪った",
                    "31分に抜け出して決める\n84分にはヘディングで2点目",
                    "鎌田、上田、伊東、上田\n4-0で日本が一気に上位争いへ",
                ],
                "tts_segments": [
                    "日本、歴史の千試合目で四発です！チュニジアを四対ゼロ、うえだ あやせの二発で世界へ強烈なメッセージです。",
                    "開始四分、なかむら けいとのパスから、かまだ だいち。早すぎる先制点で、日本が試合の空気を一気に握りました。",
                    "三十一分には、うえだ あやせが抜け出して追加点。さらに、いとう じゅんやが決め、八十四分には、うえだがヘディングで二点目です。",
                    "四対ゼロは、アジア勢としても歴史的な大勝。日本はオランダと勝ち点で並び、決勝トーナメントへ大きく前進しました。",
                ],
                "upload_text": (
                    "チュニジア 0-4 日本\n\n"
                    "W杯通算1000試合目で、日本が圧巻の4発。鎌田大地、上田綺世2発、伊東純也のゴールでチュニジアを粉砕しました。\n"
                    "上田は2ゴール1アシスト級の存在感。日本が決勝トーナメントへ大きく前進です。\n\n"
                    "#日本代表 #チュニジア代表 #上田綺世 #鎌田大地 #伊東純也 #ワールドカップ #W杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "日本在第1000场轰进4球",
                "cover_text": "上田绮世梅开二度\n日本4球大胜突尼斯",
                "titles": ["第4分钟就打穿防线", "上田绮世成为绝对主角", "日本用净胜球追上节奏"],
                "bodies": [
                    "中村敬斗送出最后一传\n镰田大地快速完成破门",
                    "上田先用跑位完成进球\n最后再用头球打进第二球",
                    "镰田 上田 伊东 上田\n日本用4比0打出强烈信号",
                ],
                "tts_segments": [
                    "世界杯历史第1000场，日本打进四球。四比零击败突尼斯，上田绮世梅开二度。",
                    "开场第4分钟，中村敬斗送出关键传球，镰田大地快速破门，日本很早就控制了比赛。",
                    "第31分钟，上田绮世用跑位完成第二球。之后伊东纯也破门，第84分钟上田再用头球完成双响。",
                    "这是一场非常有冲击力的大胜。日本追平荷兰的积分，也把出线主动权握得更紧。",
                ],
                "upload_text": (
                    "突尼斯0比4日本\n\n"
                    "世界杯历史第1000场，日本打出强势大胜。镰田大地先拔头筹，上田绮世梅开二度，伊东纯也也完成进球。\n"
                    "日本用4比0把出线形势推向主动。\n\n"
                    "#日本队 #突尼斯队 #上田绮世 #镰田大地 #伊东纯也 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Japan hit four in match 1000!",
                "cover_text": "UEDA BRACE\nJAPAN STATEMENT WIN",
                "titles": ["Kamada struck in the fourth minute", "Ueda became the main story", "Japan surge toward the knockouts"],
                "bodies": [
                    "Nakamura played the final pass\nKamada took the air out early",
                    "Ueda scored with movement\nThen added a header for the brace",
                    "Kamada, Ueda, Ito, Ueda\nJapan move level with the Netherlands",
                ],
                "tts_segments": [
                    "Japan just lit up World Cup match number one thousand! Four nil over Tunisia, with Ayase Ueda at the center of everything.",
                    "In the fourth minute, Keito Nakamura found Daichi Kamada, and Japan grabbed the match before Tunisia could settle.",
                    "Ueda scored in the thirty first, Junya Ito added the third, and Ueda came back with a header for his brace.",
                    "Four goals, clean sheet, massive goal difference. Japan move level with the Netherlands and look like a real knockout threat.",
                ],
                "upload_text": (
                    "Tunisia 0-4 Japan.\n\n"
                    "In the 1,000th World Cup match, Japan delivered a statement win. Daichi Kamada scored early, Ayase Ueda hit a brace, and Junya Ito added another.\n"
                    "Japan move level with the Netherlands on points and take a huge step toward the knockouts.\n\n"
                    "#Japan #Tunisia #AyaseUeda #DaichiKamada #JunyaIto #WorldCup #SoccerAnalysis"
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
