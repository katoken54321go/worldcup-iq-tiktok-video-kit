import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_83_brazil_japan"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 24"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし今回は日本敗退の内容なので、悔しさと敬意を込め、叫びすぎず、自然に伝えてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名は公式表記を確認し、佐野海舟は、さの かいしゅう。鎌田大地は、かまだ だいち。"
        "鈴木彩艶は、すずき ざいおん。上田綺世は、うえだ あやせ。"
    ),
    "zh": (
        "请使用明亮、有热量、清晰的中文体育主持人口吻。节奏要有世界杯节目感，"
        "但这是一场日本出局的比赛，请带着遗憾、尊重和继续支持的情绪表达。"
        "不要喊叫，也不要过快。开头第一句要特别有冲击力。人名请自然清楚地朗读。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "This is Japan's elimination story, so balance heartbreak, respect, and continued support. "
        "Make the opening sentence especially strong and pronounce player names carefully."
    ),
}


MATCHES = [
    {
        "number": "83",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightythird_post_brazil_japan",
        "score": "BRAZIL 2-1 JAPAN",
        "short_score": {"ja": "ブラジル 2-1 日本", "zh": "巴西2比1日本", "en": "Brazil 2-1 Japan"},
        "hero_name": "KAISHU SANO",
        "hero_asset": ASSET_DIR / "kaishu_sano_2024.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (238, 32, 48),
        "secondary": (26, 88, 210),
        "events": [("29'", "SANO"), ("55'", "CASEMIRO"), ("90+6'", "MARTINELLI"), ("FT", "JAPAN OUT")],
        "pitch_events": [
            ("SANO STEAL", (0.43, 0.52), (0.78, 0.45), "accent"),
            ("CASEMIRO", (0.66, 0.34), (0.92, 0.44), "white"),
            ("90+6 MARTINELLI", (0.58, 0.58), (0.94, 0.52), "accent"),
        ],
        "stats": [("29'", "SANO GOAL"), ("55'", "CASEMIRO"), ("90+6", "LATE WINNER"), ("THANK YOU", "JAPAN")],
        "sources": [
            "Guardian live reaction: https://www.theguardian.com/football/live/2026/jun/29/brazil-v-japan-world-cup-2026-last-32-live",
            "The Times live report: https://www.thetimes.com/sport/football/world-cup/article/world-cup-2026-latest-news-live-scores-team-updates-brazil-japan-germany-netherlands-gcz6mv0mm",
            "Kaishu Sano image: https://commons.wikimedia.org/wiki/File:Kaishu_Sano_2024_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "日本、ここで終戦",
                "cover_text": "佐野海舟が先制\nそれでも96分に涙",
                "titles": ["29分、夢を見せた先制弾", "後半、ブラジルが圧を強める", "終わっても応援は続く"],
                "bodies": [
                    "佐野海舟が奪って前へ\n王国ブラジルを一瞬沈黙させた",
                    "55分にカゼミーロが同点\n最後はマルティネッリの決勝弾",
                    "日本のW杯はここで終焉\nそれでもこの挑戦にありがとう",
                ],
                "tts_segments": [
                    "日本のワールドカップは、ここで終焉です。悔しい。本当に悔しい。でも、このチームを最後まで応援したい。",
                    "にじゅうきゅうふん、さの かいしゅうが先制ゴール。日本はブラジルを相手に、確かに夢を見せてくれました。",
                    "後半、ごじゅうごふんにカゼミーロが同点。そして後半アディショナルタイム、きゅうじゅうろっぷん、マルティネッリの一撃で逆転を許します。",
                    "結果は二対一。日本の大会は終わりました。それでも、ここまで戦った選手たちへ、心からありがとう。そしてまた、応援を続けましょう。",
                ],
                "upload_text": (
                    "ブラジル 2-1 日本\n\n"
                    "日本のワールドカップはここで終焉です。\n"
                    "29分、佐野海舟が先制。55分にカゼミーロ、そして90+6分にマルティネッリ。\n"
                    "悔しい敗退ですが、ここまで戦った日本代表に心からありがとう。これからも応援を続けます。\n\n"
                    "公式マッチ速報・参考: https://www.theguardian.com/football/live/2026/jun/29/brazil-v-japan-world-cup-2026-last-32-live\n\n"
                    "#日本代表 #ブラジル代表 #佐野海舟 #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "日本的世界杯到此结束",
                "cover_text": "佐野海舟先拔头筹\n第96分钟留下遗憾",
                "titles": ["第29分钟看见希望", "下半场巴西加强压迫", "出局之后仍要继续支持"],
                "bodies": [
                    "佐野海舟抢断后推进破门\n日本一度让巴西陷入沉默",
                    "第55分钟卡塞米罗追平\n最后马丁内利完成绝杀",
                    "日本的世界杯止步于此\n但这支球队值得掌声",
                ],
                "tts_segments": [
                    "日本的世界杯，到这里结束了。很遗憾，也很痛，但这支球队依然值得我们继续支持。",
                    "第29分钟，佐野海舟完成抢断后推进破门。面对巴西，日本确实让所有人看到了希望。",
                    "下半场第55分钟，卡塞米罗头球扳平。补时第96分钟，马丁内利完成致命一击，巴西反超比分。",
                    "最终比分，巴西二比一日本。日本结束本届世界杯，但这些球员的战斗值得尊重。谢谢日本队，我们会继续支持。",
                ],
                "upload_text": (
                    "巴西2比1日本\n\n"
                    "日本的世界杯在这里结束。\n"
                    "第29分钟佐野海舟先进一球，第55分钟卡塞米罗扳平，第90+6分钟马丁内利完成绝杀。\n"
                    "虽然非常遗憾，但日本队的表现值得尊重。接下来仍然继续支持这支球队。\n\n"
                    "比赛参考: https://www.theguardian.com/football/live/2026/jun/29/brazil-v-japan-world-cup-2026-last-32-live\n\n"
                    "#日本队 #巴西队 #佐野海舟 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Japan's World Cup ends here",
                "cover_text": "SANO STRUCK FIRST\nBUT BRAZIL WON LATE",
                "titles": ["A 29th-minute dream", "Brazil turned up the pressure", "Heartbreak, but pride"],
                "bodies": [
                    "Kaishu Sano stole it and drove forward\nJapan made Brazil feel the shock",
                    "Casemiro headed Brazil level\nMartinelli hit the 90+6 winner",
                    "Japan are out of the World Cup\nBut this fight deserves our respect",
                ],
                "tts_segments": [
                    "Japan's World Cup ends here. It hurts, it really hurts, but this team still deserves our support.",
                    "In the twenty ninth minute, Kaishu Sano stole the ball, drove forward, and scored. For a moment, Japan made Brazil believe in danger.",
                    "Then Brazil raised the pressure. Casemiro equalized in the fifty fifth minute, and Gabriel Martinelli struck the winner in stoppage time.",
                    "Brazil win two one. Japan are out, but the courage, the discipline, and the fight were real. Thank you, Japan. The support continues.",
                ],
                "upload_text": (
                    "Brazil 2-1 Japan\n\n"
                    "Japan's World Cup ends here.\n"
                    "Kaishu Sano scored first in the 29th minute, Casemiro equalized in the 55th, and Gabriel Martinelli won it in stoppage time.\n"
                    "Heartbreak for Japan, but also pride. Thank you to this team. The support continues.\n\n"
                    "Match reference: https://www.theguardian.com/football/live/2026/jun/29/brazil-v-japan-world-cup-2026-last-32-live\n\n"
                    "#Japan #Brazil #KaishuSano #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    }
]


def main():
    validate_expected_fixture_scope(["BRAZIL v JAPAN"], ["BRAZIL v JAPAN"], "worldcup_iq_83 fixtures")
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
