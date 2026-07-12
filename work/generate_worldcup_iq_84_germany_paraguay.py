import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_84_germany_paraguay"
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
        "人名はエンシソ、ハヴァーツ、カナレ、オルランド・ギルを自然な日本語で明瞭に読んでください。"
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
        "number": "84",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightyfourth_post_germany_paraguay",
        "score": "GERMANY 1-1 PARAGUAY, PARAGUAY 4-3 PENS",
        "short_score": {
            "ja": "ドイツ 1-1 パラグアイ PK3-4",
            "zh": "德国1比1巴拉圭 点球3比4",
            "en": "Germany 1-1 Paraguay, 3-4 pens",
        },
        "hero_name": "JULIO ENCISO",
        "hero_asset": ASSET_DIR / "julio_enciso_2022.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (213, 28, 45),
        "secondary": (18, 62, 140),
        "events": [("42'", "ENCISO"), ("54'", "HAVERTZ"), ("105'", "VAR NO GOAL"), ("PENS", "PARAGUAY 4-3")],
        "pitch_events": [
            ("ALMIRON RECYCLE", (0.72, 0.30), (0.78, 0.44), "white"),
            ("GALARZA CROSS", (0.78, 0.44), (0.55, 0.50), "accent"),
            ("ENCISO HEADER", (0.55, 0.50), (0.94, 0.47), "accent"),
        ],
        "stats": [("42'", "ENCISO"), ("54'", "HAVERTZ"), ("4-3", "PENS"), ("FIRST", "GER PK LOSS")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/29/germany-v-paraguay-world-cup-2026-last-32-live",
            "The Times live report: https://www.thetimes.com/sport/football/world-cup/article/world-cup-2026-latest-news-live-scores-team-updates-brazil-japan-germany-netherlands-gcz6mv0mm",
            "Julio Enciso image: https://commons.wikimedia.org/wiki/File:Enciso_2022_2.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ドイツ、PK戦で散る",
                "cover_text": "パラグアイ大金星\nPK4-3で歴史的突破",
                "titles": ["42分、エンシソが刺す", "ドイツは押し込むが崩せない", "PK戦で歴史が動いた"],
                "bodies": [
                    "アルミロンの右から崩し直し\nエンシソが頭で先制点",
                    "54分にハヴァーツが同点\n延長の勝ち越し弾はVARで取り消し",
                    "ギルが止め、カナレが決める\nドイツはW杯PK戦で初黒星",
                ],
                "tts_segments": [
                    "ドイツ、PK戦で散る！パラグアイが一対一からPK四対三、ワールドカップ史に残る、おおばんくるわせです。",
                    "よんじゅうにふん、アルミロンが右サイドで作り直し、ガラルサのクロスへエンシソ。強烈なヘディングでパラグアイが先制しました。",
                    "後半、ごじゅうよんぷん、ハヴァーツが頭で同点。ドイツは押し込み続け、延長にはタのゴールもありましたが、VARで取り消されます。",
                    "そしてPK戦。オルランド・ギルが止め、最後はカナレが決める。ドイツは男子ワールドカップのPK戦で初黒星。パラグアイ、歴史的突破です。",
                ],
                "upload_text": (
                    "ドイツ 1-1 パラグアイ、PK3-4でパラグアイ勝利\n\n"
                    "42分にエンシソが先制、54分にハヴァーツが同点。\n"
                    "延長でも決着せず、PK戦はパラグアイが4-3で勝利しました。\n"
                    "オルランド・ギルのセーブ、カナレの決定PK。ドイツはW杯PK戦で初黒星です。\n\n"
                    "参考: https://www.theguardian.com/football/live/2026/jun/29/germany-v-paraguay-world-cup-2026-last-32-live\n\n"
                    "#ドイツ代表 #パラグアイ代表 #エンシソ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "德国倒在点球大战",
                "cover_text": "巴拉圭爆出冷门\n点球4比3晋级",
                "titles": ["第42分钟恩西索破门", "德国围攻但没能打穿", "点球大战改写历史"],
                "bodies": [
                    "阿尔米隆右路重新组织\n恩西索头球完成先拔头筹",
                    "第54分钟哈弗茨头球追平\n加时进球被VAR取消",
                    "吉尔扑救立功 卡纳莱罚进\n德国世界杯点球大战首次失利",
                ],
                "tts_segments": [
                    "德国倒在点球大战。巴拉圭一比一之后，点球四比三晋级，制造世界杯淘汰赛的大冷门。",
                    "第42分钟，阿尔米隆在右路重新组织进攻，加拉尔萨传中，恩西索用头球帮助巴拉圭领先。",
                    "下半场第54分钟，哈弗茨头球扳平。德国持续围攻，加时赛还曾经进球，但因为VAR被取消。",
                    "最后进入点球大战。门将吉尔完成关键扑救，卡纳莱罚进制胜点球。德国在世界杯点球大战中第一次输球。",
                ],
                "upload_text": (
                    "德国1比1巴拉圭，点球3比4\n\n"
                    "第42分钟恩西索头球破门，第54分钟哈弗茨扳平。\n"
                    "比赛进入点球大战，巴拉圭4比3淘汰德国。\n"
                    "吉尔的扑救和卡纳莱的制胜点球，成为这场冷门的关键。\n\n"
                    "比赛参考: https://www.theguardian.com/football/live/2026/jun/29/germany-v-paraguay-world-cup-2026-last-32-live\n\n"
                    "#德国队 #巴拉圭队 #恩西索 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Germany fall on penalties!",
                "cover_text": "PARAGUAY SHOCK GERMANY\n4-3 ON PENALTIES",
                "titles": ["Enciso struck first", "Germany pushed but could not break it", "Penalty history flipped"],
                "bodies": [
                    "Almiron recycled the attack\nGalarza crossed, Enciso headed home",
                    "Havertz levelled in the 54th\nVAR erased Germany's extra-time goal",
                    "Gill saved, Canale converted\nGermany lose a World Cup shootout",
                ],
                "tts_segments": [
                    "Germany are out on penalties! Paraguay win four three in the shootout after a one one draw, and this is a huge World Cup shock.",
                    "In the forty second minute, Almiron recycled the attack on the right. Galarza crossed, and Julio Enciso powered in the header.",
                    "Kai Havertz equalized in the fifty fourth minute, and Germany kept pushing. In extra time, Tah thought he had won it, but VAR took the goal away.",
                    "Then came penalties. Orlando Gill made the saves, Jose Canale scored the decisive kick, and Germany lose a men's World Cup shootout for the first time.",
                ],
                "upload_text": (
                    "Germany 1-1 Paraguay, Paraguay win 4-3 on penalties.\n\n"
                    "Julio Enciso scored first in the 42nd minute, Kai Havertz equalized in the 54th, and Germany had an extra-time goal ruled out by VAR.\n"
                    "In the shootout, Orlando Gill made the saves and Jose Canale scored the decisive penalty.\n\n"
                    "Match reference: https://www.theguardian.com/football/live/2026/jun/29/germany-v-paraguay-world-cup-2026-last-32-live\n\n"
                    "#Germany #Paraguay #JulioEnciso #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    }
]


def main():
    validate_expected_fixture_scope(["GERMANY v PARAGUAY"], ["GERMANY v PARAGUAY"], "worldcup_iq_84 fixtures")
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
