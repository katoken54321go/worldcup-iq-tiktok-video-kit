import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_82_canada_south_africa"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {"SOUTH AFRICA v CANADA"}

gen.DAY = "R32"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "力強く聞き取りやすく、ただし叫びすぎず早口になりすぎないでください。"
        "冒頭の一文は特に強く、選手名は自然な日本語読みで明瞭に読んでください。"
    ),
    "zh": (
        "请使用明亮、有热量、清晰的中文体育主持人口吻。"
        "节奏要像世界杯淘汰赛重点节目，开头第一句要有冲击力，但不要嘶喊或过快。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong and pronounce player names carefully."
    ),
}


def upload_text(lines, tags):
    return "\n".join(lines) + "\n\n" + tags + REQUIRED_HASHTAGS


def lang_block(suffix, font_lang, footer, hook, cover_text, titles, bodies, tts_segments, upload_lines, upload_tags):
    return {
        "suffix": suffix,
        "font_lang": font_lang,
        "footer": footer,
        "hook": hook,
        "cover_text": cover_text,
        "titles": titles,
        "bodies": bodies,
        "tts_segments": tts_segments,
        "upload_text": upload_text(upload_lines, upload_tags),
    }


MATCHES = [
    {
        "fixture": "SOUTH AFRICA v CANADA",
        "number": "82",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightysecond_post_canada_south_africa",
        "score": "CANADA 1-0 SOUTH AFRICA",
        "short_score": {"ja": "カナダ 1-0 南アフリカ", "zh": "加拿大 1-0 南非", "en": "Canada 1-0 South Africa"},
        "hero_name": "STEPHEN EUSTAQUIO",
        "hero_asset": ASSET_DIR / "stephen_eustaquio_canada.jpg",
        "hero_credit": "Photo: Антон Зайцев / CC BY-SA 3.0",
        "fallback_icon": None,
        "accent": (220, 35, 45),
        "secondary": (255, 255, 255),
        "events": [("64'", "GOAL-LINE CLEAR"), ("75'", "DAVIES ON"), ("90+2'", "EUSTAQUIO"), ("R16", "CANADA")],
        "pitch_events": [
            ("RIGHT CROSS", (0.76, 0.32), (0.94, 0.48), "white"),
            ("EDGE CONTROL", (0.70, 0.48), (0.94, 0.50), "accent"),
            ("BOTTOM LEFT", (0.70, 0.48), (0.94, 0.58), "accent"),
        ],
        "stats": [("1-0", "FINAL"), ("90+2", "WINNER"), ("R16", "CANADA"), ("NEXT", "MAR/NED")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/28/south-africa-v-canada-world-cup-2026-last-32-live",
            "Stephen Eustaquio image: https://commons.wikimedia.org/wiki/File:S_Eustaqui_Canada_national_football_team_WC2022_(cropped).jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese",
                "ja",
                "W杯サッカーIQラボ",
                "カナダ、劇的に16強へ！",
                "エウスタキオ決勝弾\n後半ATに歴史を動かす",
                ["64分、ゴールライン上の攻防", "75分、デイヴィス投入で加速", "後半AT、エウスタキオが決める"],
                [
                    "カナダはチャンスを作るが決め切れない\n南アフリカも粘り強く耐える",
                    "デイヴィス投入で左サイドに推進力\nカナダの圧力が一段上がる",
                    "右からのクロスをはね返された直後\nエウスタキオがエリア外から仕留める",
                ],
                [
                    "カナダ、後半アディショナルタイムに歴史を動かしました！ 南アフリカを一対ゼロで下し、ラウンド十六進出です。",
                    "六十四分にはゴールライン上のクリアもあり、カナダは押し込みながらも決め切れない苦しい展開でした。",
                    "七十五分、アルフォンソ・デイヴィス投入で攻撃の推進力が上がります。ここから南アフリカをさらに押し込みました。",
                    "そして最後の最後、スティーブン・エウスタキオ。右からのクロスのこぼれ球をエリア外で受け、低い一撃で試合を決めました。",
                ],
                [
                    "カナダが南アフリカを1-0で撃破。後半アディショナルタイム、スティーブン・エウスタキオが劇的決勝弾。",
                    "開催国カナダがラウンド16へ。次はモロッコ対オランダの勝者と対戦します。",
                ],
                "#カナダ代表 #南アフリカ代表 #エウスタキオ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese",
                "zh",
                "世界杯足球IQ实验室",
                "加拿大补时绝杀晋级！",
                "埃乌斯塔基奥制胜\n一球送进16强",
                ["第64分钟门线险情", "第75分钟戴维斯登场", "补时阶段完成绝杀"],
                [
                    "加拿大创造机会却迟迟没有进球\n南非防线一直撑到最后",
                    "戴维斯登场后左路速度提升\n加拿大压迫越来越强",
                    "右路传中被解围后\n埃乌斯塔基奥禁区外低射破门",
                ],
                [
                    "加拿大在补时阶段改写历史！一比零击败南非，成功进入世界杯16强。",
                    "第六十四分钟，加拿大曾经制造门线险情，但南非防线顽强守住。",
                    "第七十五分钟，阿方索戴维斯登场，加拿大左路推进明显提速，比赛重心不断压向南非禁区。",
                    "最后时刻，右路传中被解围，斯蒂芬埃乌斯塔基奥在禁区外控球低射，完成绝杀。",
                ],
                [
                    "加拿大1比0击败南非。补时阶段，斯蒂芬埃乌斯塔基奥打进制胜球。",
                    "加拿大进入16强，下一轮将面对摩洛哥和荷兰之间的胜者。",
                ],
                "#加拿大队 #南非队 #埃乌斯塔基奥 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english",
                "en",
                "World Cup IQ Lab",
                "Canada win it at the death!",
                "EUSTAQUIO WINNER\nCANADA INTO ROUND 16",
                ["Canada pushed and missed chances", "Davies lifted the tempo", "Eustaquio struck in stoppage time"],
                [
                    "Canada created the better moments\nBut South Africa survived wave after wave",
                    "Davies came on and changed the rhythm\nThe pressure started to build",
                    "The cross was cleared to the edge\nEustaquio took one touch and buried it",
                ],
                [
                    "Canada have done it at the death! A one-nil win over South Africa sends the co-hosts into the Round of sixteen.",
                    "Canada had the pressure, including a goal-line scramble in the sixty fourth minute, but South Africa kept surviving.",
                    "Then Alphonso Davies came on in the seventy fifth minute, and Canada's left side gained another gear.",
                    "In stoppage time, the ball dropped to Stephen Eustaquio on the edge of the area. One touch, one low finish, and a historic Canadian winner.",
                ],
                [
                    "Canada beat South Africa 1-0 with Stephen Eustaquio scoring a stoppage-time winner.",
                    "The co-hosts are into the Round of 16 and will face the winner of Morocco vs Netherlands.",
                ],
                "#Canada #SouthAfrica #StephenEustaquio #WorldCup #SoccerAnalysis",
            ),
        },
    }
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 26")
    payload = {
        "date_jst": "2026-06-29",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.theguardian.com/football/live/2026/jun/28/south-africa-v-canada-world-cup-2026-last-32-live",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day26_fixture_verification.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    _write_fixture_verification()
    api_key = gen.base.api_key()
    selected = set(sys.argv[1:])
    for match in MATCHES:
        if selected and match["number"] not in selected and match["out_dir"].name not in selected:
            continue
        print(match["out_dir"].name)
        gen.render_match(api_key, match)


if __name__ == "__main__":
    main()
