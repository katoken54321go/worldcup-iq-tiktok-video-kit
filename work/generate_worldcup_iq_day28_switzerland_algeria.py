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
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day28_switzerland_algeria"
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
        "人名はブリール・エンボロ、ダン・エンドイェ、ヨハン・マンザンビを自然な日本語で明瞭に読んでください。"
        "10分はじゅっぷん、46分はよんじゅうろっぷんと読んでください。"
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
        "number": "94",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetyfourth_post_switzerland_algeria",
        "score": "SWITZERLAND 2-0 ALGERIA",
        "short_score": {"ja": "スイス 2-0 アルジェリア", "zh": "瑞士2比0阿尔及利亚", "en": "Switzerland 2-0 Algeria"},
        "hero_name": "BREEL EMBOLO",
        "hero_asset": ASSET_DIR / "breel_embolo.jpg",
        "hero_credit": "Photo: project asset / player portrait",
        "accent": (228, 28, 45),
        "secondary": (255, 255, 255),
        "expected_goals": [("10'", "EMBOLO"), ("46'", "NDOYE")],
        "goal_events": [("10'", "EMBOLO"), ("46'", "NDOYE")],
        "events": [("10'", "EMBOLO"), ("46'", "NDOYE"), ("88Y", "KNOCKOUT WIN"), ("R16", "SWITZERLAND")],
        "pitch_events": [
            ("MANZAMBI", (0.32, 0.38), (0.64, 0.42), "white"),
            ("EMBOLO 10'", (0.64, 0.42), (0.92, 0.43), "accent"),
            ("NDOYE 46'", (0.42, 0.62), (0.92, 0.58), "accent"),
        ],
        "stats": [("10'", "EMBOLO"), ("46'", "NDOYE"), ("5-2", "SOT"), ("R16", "SWITZERLAND")],
        "sources": [
            "FIFA report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/switzerland-algeria-match-report-highlights",
            "Sky Sports report: https://www.skysports.com/football/switzerland-vs-algeria/549848",
            "ESPN summary: https://www.espn.com/soccer/match/_/gameId/760498/algeria-switzerland",
            "Breel Embolo image: local project asset, Switzerland team wear",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "スイス、88年ぶりの突破！",
                "cover_text": "エンボロ先制\nエンドイェが決め切る",
                "titles": ["10分、エンボロが先制", "46分、エンドイェが追加点", "88年ぶりの決勝T勝利"],
                "bodies": [
                    "マンザンビの仕掛けから先制\nスイスが序盤で主導権を握る",
                    "後半開始直後にエンドイェ\n相手ミスを逃さず突き放す",
                    "守備も安定して無失点\nスイスがベスト16へ",
                ],
                "tts_segments": [
                    "スイス、八十八年ぶりのワールドカップ決勝トーナメント勝利です！アルジェリアを二対ゼロで退け、ベストじゅうろくへ進みました。",
                    "じゅっぷん、ヨハン・マンザンビの仕掛けからブリール・エンボロが先制。スイスがいきなり試合の主導権を握ります。",
                    "さらに、よんじゅうろっぷん。後半開始直後にダン・エンドイェが追加点。アルジェリアのミスを逃さず、一気に突き放しました。",
                    "シュートオンターゲットでも五対二。攻守に安定したスイスが、歴史を塗り替えてラウンドオブじゅうろくへ進出です。",
                ],
                "upload_text": (
                    "スイス 2-0 アルジェリア\n\n"
                    "10分にエンボロが先制、46分にエンドイェが追加点。\n"
                    "スイスが88年ぶりとなるW杯決勝トーナメント勝利で、ベスト16へ進みました。\n\n"
                    "#スイス代表 #アルジェリア代表 #エンボロ #エンドイェ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "瑞士等了88年的胜利",
                "cover_text": "恩博洛先破门\n恩多耶锁定胜局",
                "titles": ["第10分钟恩博洛破门", "第46分钟恩多耶扩大比分", "瑞士进入16强"],
                "bodies": [
                    "曼赞比突破制造机会\n瑞士早早取得领先",
                    "下半场刚开始再进一球\n阿尔及利亚被迫追赶",
                    "瑞士防守稳定完成零封\n世界杯淘汰赛历史性突破",
                ],
                "tts_segments": [
                    "瑞士等了88年的世界杯淘汰赛胜利来了。二比零击败阿尔及利亚，晋级十六强。",
                    "第10分钟，曼赞比的突破创造机会，恩博洛完成破门，瑞士早早取得领先。",
                    "第46分钟，恩多耶抓住防线失误再进一球，瑞士把优势扩大到两球。",
                    "全场射正五比二，瑞士攻守都非常稳定。这是一场历史性的胜利，他们进入世界杯十六强。",
                ],
                "upload_text": (
                    "瑞士2比0阿尔及利亚\n\n"
                    "第10分钟恩博洛先拔头筹，第46分钟恩多耶扩大比分。\n"
                    "瑞士取得88年来首次世界杯淘汰赛胜利，晋级16强。\n\n"
                    "#瑞士队 #阿尔及利亚队 #恩博洛 #恩多耶 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Switzerland end an 88-year wait!",
                "cover_text": "EMBOLO OPENS IT\nNDOYE SEALS IT",
                "titles": ["Embolo struck in the 10th", "Ndoye doubled it in the 46th", "Swiss history in Vancouver"],
                "bodies": [
                    "Manzambi created the opener\nSwitzerland took control early",
                    "Ndoye punished a defensive error\nThe second goal changed the match",
                    "A clean sheet and a historic win\nSwitzerland reach the Round of 16",
                ],
                "tts_segments": [
                    "Switzerland end an eighty eight year wait! A two nil win over Algeria sends them into the Round of 16.",
                    "In the tenth minute, Johan Manzambi created the opening, and Breel Embolo finished to put Switzerland in front.",
                    "Then, just after halftime, Dan Ndoye punished Algeria's defensive mistake and made it two nil in the forty sixth minute.",
                    "Five shots on target to two, a clean sheet, and a historic knockout win. Switzerland march on with real momentum.",
                ],
                "upload_text": (
                    "Switzerland 2-0 Algeria.\n\n"
                    "Breel Embolo scored in the 10th minute, and Dan Ndoye doubled the lead in the 46th.\n"
                    "Switzerland claim their first World Cup knockout win in 88 years and reach the Round of 16.\n\n"
                    "#Switzerland #Algeria #BreelEmbolo #DanNdoye #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    }
]


EXPECTED_FIXTURES = ["SWITZERLAND v ALGERIA"]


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
    validate_round_of_32_winner_advances_to_round_of_16(texts, "worldcup_iq_day28 switzerland stage text")
    validate_match_scorer_terms(
        _collect_match_text(MATCHES[0]),
        required_terms=("10'", "46'", "EMBOLO", "NDOYE"),
        label="Switzerland v Algeria scorers",
    )


def main():
    validate_expected_fixture_scope(EXPECTED_FIXTURES, EXPECTED_FIXTURES, "worldcup_iq_day28 switzerland fixtures")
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
