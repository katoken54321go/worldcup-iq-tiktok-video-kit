import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day21_four_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "PORTUGAL v UZBEKISTAN",
    "COLOMBIA v CONGO DR",
    "ENGLAND v GHANA",
    "PANAMA v CROATIA",
}

gen.DAY = "DAY 21"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名は自然な日本語で明瞭に読んでください。クリスティアーノ・ロナウド、ヌーノ・メンデス、"
        "ラファエル・レオン、ダニエル・ムニョス、ルイス・ディアス、リオネル・ムパシ、"
        "マーク・グエイ、ハリー・ケイン、アンテ・ブディミル、ルカ・モドリッチ。"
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
        "fixture": "PORTUGAL v UZBEKISTAN",
        "number": "53",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftythird_post_portugal_uzbekistan",
        "score": "PORTUGAL 5-0 UZBEKISTAN",
        "short_score": {"ja": "ポルトガル 5-0 ウズベキスタン", "zh": "葡萄牙5比0乌兹别克斯坦", "en": "Portugal 5-0 Uzbekistan"},
        "hero_name": "CRISTIANO RONALDO",
        "hero_asset": ASSET_DIR / "cristiano_ronaldo_portugal_2018.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (36, 172, 84),
        "secondary": (210, 22, 44),
        "events": [("6'", "RONALDO"), ("17'", "N. MENDES"), ("39'", "RONALDO"), ("87'", "LEAO")],
        "pitch_events": [("EARLY RUN", (0.22, 0.54), (0.80, 0.45), "white"), ("RONALDO", (0.80, 0.45), (0.94, 0.48), "accent"), ("LEAO LATE", (0.30, 0.66), (0.94, 0.50), "accent")],
        "stats": [("5-0", "FINAL"), ("2", "RONALDO"), ("6", "WORLD CUPS"), ("4", "POINTS")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/portugal-uzbekistan-match-report-highlights",
            "Al Jazeera report: https://www.aljazeera.com/sports/2026/6/23/ronaldo-scores-twice-as-portugal-thrash-uzbekistan-5-0-at-world-cup-2026",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760461",
            "Cristiano Ronaldo image: https://commons.wikimedia.org/wiki/File:Cristiano_Ronaldo_Portugal_2018.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ロナウド、6大会連続ゴール！",
                "cover_text": "ポルトガル5発圧勝\n41歳が歴史を更新",
                "titles": ["6分、いきなり歴史を動かす", "前半で勝負を決める", "ポルトガルが一気に加速"],
                "bodies": ["ロナウドが先制点\n6大会連続ゴールの金字塔", "ヌーノ、ロナウドで3点差\nウズベキスタンを押し込む", "終盤はレオンも決める\n5-0でグループKを揺らす"],
                "tts_segments": [
                    "ロナウド、六大会連続ゴールです！ポルトガルがウズベキスタンを五対ゼロ、歴史的な大勝です。",
                    "開始六分、クリスティアーノ・ロナウドが先制。ワールドカップ六大会で得点という、とんでもない記録を作りました。",
                    "十七分にはヌーノ・メンデス、三十九分には再びロナウド。前半のうちに試合の空気を完全にポルトガルへ持っていきます。",
                    "後半もオウンゴールとラファエル・レオンで五発。ポルトガルは勝ち点四、決勝トーナメントへ一気に視界が開けました。",
                ],
                "upload_text": (
                    "ポルトガル 5-0 ウズベキスタン\n\n"
                    "クリスティアーノ・ロナウドが2ゴール。史上初のW杯6大会連続ゴールを達成しました。\n"
                    "ヌーノ・メンデス、レオンも決め、ポルトガルが5発圧勝です。\n\n"
                    "#ポルトガル代表 #ウズベキスタン代表 #ロナウド #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "C罗连续6届世界杯进球",
                "cover_text": "葡萄牙5球大胜\n41岁传奇继续改写历史",
                "titles": ["第6分钟就创造历史", "上半场基本决定比赛", "葡萄牙重新提速"],
                "bodies": ["C罗率先破门\n连续6届世界杯进球", "努诺和C罗继续扩大比分\n乌兹别克斯坦被压制", "莱奥最后阶段进球\n葡萄牙5比0强势反弹"],
                "tts_segments": [
                    "C罗连续六届世界杯进球！葡萄牙五比零击败乌兹别克斯坦，打出一场强势大胜。",
                    "第六分钟，克里斯蒂亚诺 罗纳尔多率先破门，创造世界杯历史。",
                    "第十七分钟，努诺 门德斯扩大比分。第三十九分钟，C罗再次进球，葡萄牙上半场就掌控比赛。",
                    "下半场还有乌龙球和莱奥的进球。葡萄牙拿到四分，淘汰赛希望一下变得清晰。",
                ],
                "upload_text": (
                    "葡萄牙5比0击败乌兹别克斯坦。\n\n"
                    "C罗完成梅开二度，成为首位连续6届世界杯进球的球员。努诺 门德斯和莱奥也取得进球，葡萄牙强势反弹。\n\n"
                    "#葡萄牙队 #乌兹别克斯坦队 #C罗 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Ronaldo scores in World Cup No. 6!",
                "cover_text": "RONALDO BRACE\nPORTUGAL HIT FIVE",
                "titles": ["6' history arrives", "Portugal took control early", "A five-goal statement"],
                "bodies": ["Ronaldo opened the scoring\nSix World Cups with a goal", "Nuno Mendes and Ronaldo again\nThe match was gone by halftime", "Leao finished the late wave\nPortugal move to four points"],
                "tts_segments": [
                    "Ronaldo scores at a sixth World Cup! Portugal smash Uzbekistan five nil, and Cristiano Ronaldo makes history again.",
                    "The opener came in the sixth minute, a huge moment for a player still deciding games at 41.",
                    "Nuno Mendes added the second, then Ronaldo struck again before halftime. Portugal had the match under control early.",
                    "An own goal and Rafael Leao's late finish made it five. Portugal move to four points, and their tournament is alive in a big way.",
                ],
                "upload_text": (
                    "Portugal 5-0 Uzbekistan.\n\n"
                    "Cristiano Ronaldo scored twice and became the first player to score at six World Cups. Nuno Mendes and Rafael Leao also struck as Portugal delivered a five-goal statement.\n\n"
                    "#Portugal #Uzbekistan #CristianoRonaldo #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "COLOMBIA v CONGO DR",
        "number": "54",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftyfourth_post_colombia_dr_congo",
        "score": "COLOMBIA 1-0 CONGO DR",
        "short_score": {"ja": "コロンビア 1-0 DRコンゴ", "zh": "哥伦比亚1比0刚果民主共和国", "en": "Colombia 1-0 DR Congo"},
        "hero_name": "DANIEL MUNOZ",
        "hero_asset": ASSET_DIR / "daniel_munoz_colombia.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 213, 65),
        "secondary": (26, 88, 210),
        "events": [("20", "SHOTS"), ("76'", "MUNOZ"), ("3", "GOALS VOID"), ("R32", "COLOMBIA")],
        "pitch_events": [("DIAZ ZONE", (0.22, 0.48), (0.72, 0.42), "white"), ("MUNOZ", (0.72, 0.42), (0.94, 0.48), "accent"), ("CONGO BLOCK", (0.78, 0.58), (0.42, 0.50), "white")],
        "stats": [("1-0", "FINAL"), ("76'", "MUNOZ"), ("20", "COL SHOTS"), ("R32", "QUALIFIED")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/colombia-congo-dr-match-report-highlights",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/24/fifa-world-cup-2026-live-colombia-v-dr-congo-updates-col-vs-cod-group-k-match-score-latest",
            "Daniel Munoz image: https://commons.wikimedia.org/wiki/File:Fredrikstad_Fotballklubb_v_Crystal_Palace_FC,_28_August_2025_B27_(Daniel_Mu%C3%B1oz).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "コロンビア、32強一番乗り級の勝利！",
                "cover_text": "ムニョス決勝弾\n20本撃ってついに突破",
                "titles": ["攻め続けたコロンビア", "76分、ムニョスがこじ開ける", "DRコンゴは守護神が奮闘"],
                "bodies": ["20本のシュートで圧力\nだがゴールは何度も取り消し", "右サイドから最後に刺す\nムニョスが試合を決める", "ムパシが何度も止める\nそれでも最後は押し切られた"],
                "tts_segments": [
                    "コロンビア、しぶとく勝ち切りました！DRコンゴを一対ゼロで下し、決勝トーナメント進出です。",
                    "コロンビアは二十本のシュートで攻め続けます。ただし三度ゴールが取り消され、なかなかスコアが動きません。",
                    "それでも七十六分、ダニエル・ムニョスがついに決めます。右サイドからの圧力が、最後にコンゴ守備をこじ開けました。",
                    "DRコンゴはリオネル・ムパシが好セーブ連発。それでもコロンビアの波を止め切れず、グループKは大きく動きました。",
                ],
                "upload_text": (
                    "コロンビア 1-0 DRコンゴ\n\n"
                    "コロンビアが20本のシュートで押し込み、76分にダニエル・ムニョスが決勝点。\n"
                    "DRコンゴGKムパシも好セーブを連発しましたが、コロンビアが勝ち切って決勝トーナメント進出です。\n\n"
                    "#コロンビア代表 #DRコンゴ代表 #ダニエルムニョス #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "哥伦比亚挺进淘汰赛",
                "cover_text": "穆尼奥斯制胜\n20脚射门终于破门",
                "titles": ["哥伦比亚持续围攻", "第76分钟终于打开", "刚果门将拼到最后"],
                "bodies": ["全场20脚射门制造压力\n多次进球被判无效", "右路持续压迫后破门\n穆尼奥斯决定比赛", "姆帕西多次完成扑救\n但最终没有守住"],
                "tts_segments": [
                    "哥伦比亚终于赢下来了！一比零击败刚果民主共和国，进入淘汰赛。",
                    "哥伦比亚全场完成二十脚射门，持续制造压力，但多次进球被判无效。",
                    "第七十六分钟，丹尼尔 穆尼奥斯终于破门。右路压力在最后阶段转化成了制胜球。",
                    "刚果门将姆帕西多次完成关键扑救，但哥伦比亚的进攻浪潮最终还是打开了大门。",
                ],
                "upload_text": (
                    "哥伦比亚1比0击败刚果民主共和国。\n\n"
                    "哥伦比亚全场20脚射门，第76分钟由丹尼尔 穆尼奥斯打进制胜球。刚果门将姆帕西表现出色，但没能守住平局。\n\n"
                    "#哥伦比亚队 #刚果民主共和国队 #穆尼奥斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Colombia break through!",
                "cover_text": "MUNOZ WINNER\nCOLOMBIA ADVANCE",
                "titles": ["Colombia kept pushing", "76' Munoz finds the gap", "Mpasi kept Congo alive"],
                "bodies": ["20 shots and constant pressure\nBut three goals did not stand", "The right-side push finally paid\nMunoz decided it", "Mpasi made save after save\nCongo DR could not hold forever"],
                "tts_segments": [
                    "Colombia are through! A one nil win over DR Congo, decided by Daniel Munoz in the 76th minute.",
                    "Colombia kept pushing with 20 shots, but three goals were wiped out and the match stayed tense.",
                    "Then Munoz found the gap from the right-side pressure, turning Colombia's dominance into the winning goal.",
                    "Lionel Mpasi made save after save for DR Congo, but the pressure finally broke through. Colombia move into the Round of 32.",
                ],
                "upload_text": (
                    "Colombia 1-0 DR Congo.\n\n"
                    "Daniel Munoz scored the winner in the 76th minute after Colombia had pushed all game. Lionel Mpasi made big saves, but Colombia finally broke through and advanced.\n\n"
                    "#Colombia #DRCongo #DanielMunoz #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "ENGLAND v GHANA",
        "number": "55",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftyfifth_post_england_ghana",
        "score": "ENGLAND 0-0 GHANA",
        "short_score": {"ja": "イングランド 0-0 ガーナ", "zh": "英格兰0比0加纳", "en": "England 0-0 Ghana"},
        "hero_name": "MARC GUEHI",
        "hero_asset": ASSET_DIR / "marc_guehi_2018.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 255, 255),
        "secondary": (238, 58, 68),
        "events": [("79%", "POSSESSION"), ("19", "SHOTS"), ("126", "GUEHI PASSES"), ("0-0", "FINAL")],
        "pitch_events": [("ENG U-SHAPE", (0.18, 0.48), (0.50, 0.34), "white"), ("BLOCK", (0.50, 0.34), (0.82, 0.48), "accent"), ("KANE CHANCE", (0.74, 0.58), (0.94, 0.50), "white")],
        "stats": [("0-0", "FINAL"), ("79%", "ENG POSS"), ("19", "ENG SHOTS"), ("126", "GUEHI PASSES")],
        "sources": [
            "Al Jazeera live report: https://www.aljazeera.com/sports/liveblog/2026/6/23/england-vs-ghana-live-world-cup-2026",
            "The Analyst stats: https://theanalyst.com/articles/england-vs-ghana-stats-world-cup-2026",
            "ESPN analysis: https://www.espn.com/soccer/story/_/id/49157561/england-ghana-2026-fifa-world-cup-harry-kane",
            "Marc Guehi image: https://commons.wikimedia.org/wiki/File:Marc_Guehi_December_2018.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "79%支配でもゴールなし！",
                "cover_text": "イングランド沈黙\nガーナが耐え切る",
                "titles": ["ボールは持った、だが崩せない", "グエイは126本成功", "ガーナが低いブロックで耐える"],
                "bodies": ["支配率は約79パーセント\nしかし決定機の質が足りない", "センターバックから組み立て続ける\nパス記録でも前へ刺さらない", "ケインの終盤チャンスも決まらず\nグループLは混戦へ"],
                "tts_segments": [
                    "イングランド、七十九パーセント支配でもゴールなしです！ガーナがゼロ対ゼロで耐え切りました。",
                    "イングランドは十九本のシュートを放ち、ボールをほぼ握り続けます。それでも最後の崩しが足りません。",
                    "マーク・グエイは百二十六本のパスを成功。記録的な数字ですが、前線を決定的に動かす一手には届きませんでした。",
                    "終盤にはハリー・ケインにも大きなチャンス。ただ、ガーナの集中力は切れず、グループLは一気に難しくなりました。",
                ],
                "upload_text": (
                    "イングランド 0-0 ガーナ\n\n"
                    "イングランドは約79%の支配率、19本のシュートを記録しながら無得点。\n"
                    "マーク・グエイは126本のパス成功という数字を残しましたが、ガーナの守備ブロックを崩し切れませんでした。\n\n"
                    "#イングランド代表 #ガーナ代表 #マークグエイ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "79%控球却没有进球",
                "cover_text": "英格兰被零封\n加纳守住平局",
                "titles": ["控球很多 破门很少", "格伊完成126次传球", "加纳低位防守成功"],
                "bodies": ["英格兰接近79%控球\n但最后一传和射门质量不足", "中卫不断组织推进\n数据漂亮却没能打穿防线", "凯恩最后机会也错过\nL组形势变得复杂"],
                "tts_segments": [
                    "英格兰接近七十九控球，却没有进球！加纳零比零守住平局。",
                    "英格兰完成十九脚射门，也长时间控制球权，但最后一传始终不够锐利。",
                    "马克 格伊完成一百二十六次成功传球，数据非常惊人，但没有真正打穿加纳防线。",
                    "最后阶段凯恩也错过机会。加纳守住一分，L组形势一下变得更复杂。",
                ],
                "upload_text": (
                    "英格兰0比0加纳。\n\n"
                    "英格兰接近79%控球，19脚射门却无法进球。马克 格伊完成126次成功传球，但加纳的防守非常顽强。\n\n"
                    "#英格兰队 #加纳队 #格伊 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "79 percent, zero goals!",
                "cover_text": "ENGLAND BLANKED\nGHANA HOLD FIRM",
                "titles": ["England had the ball", "Guehi hit 126 passes", "Ghana's block survived"],
                "bodies": ["Almost 79 percent possession\nBut the final action was missing", "The centre-back kept building\nThe pass record did not break Ghana", "Kane missed late\nGroup L stays wide open"],
                "tts_segments": [
                    "England had almost 79 percent possession and still no goal! Ghana hold them nil nil in Boston.",
                    "England took 19 shots and controlled the ball for long spells, but the final pass and final finish were missing.",
                    "Marc Guehi completed 126 passes, a huge World Cup number, but the possession did not truly pierce Ghana's block.",
                    "Harry Kane had a late chance, but Ghana stayed locked in. Group L is now much more complicated.",
                ],
                "upload_text": (
                    "England 0-0 Ghana.\n\n"
                    "England had almost 79% possession and 19 shots, but Ghana held firm. Marc Guehi completed 126 passes, yet England could not break through.\n\n"
                    "#England #Ghana #MarcGuehi #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "PANAMA v CROATIA",
        "number": "56",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftysixth_post_panama_croatia",
        "score": "PANAMA 0-1 CROATIA",
        "short_score": {"ja": "パナマ 0-1 クロアチア", "zh": "巴拿马0比1克罗地亚", "en": "Panama 0-1 Croatia"},
        "hero_name": "ANTE BUDIMIR",
        "hero_asset": ASSET_DIR / "ante_budimir_cropped.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (238, 58, 68),
        "secondary": (26, 88, 210),
        "events": [("54'", "BUDIMIR"), ("200", "MODRIC CAPS"), ("1-0", "CROATIA"), ("PAN", "ELIMINATED")],
        "pitch_events": [("STANISIC", (0.22, 0.45), (0.78, 0.42), "white"), ("BUDIMIR", (0.78, 0.42), (0.94, 0.48), "accent"), ("PANAMA HIT BAR", (0.78, 0.62), (0.94, 0.50), "white")],
        "stats": [("1-0", "FINAL"), ("54'", "BUDIMIR"), ("200", "MODRIC"), ("3", "CRO POINTS")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/panama-croatia-match-report-highlights",
            "Guardian report: https://www.theguardian.com/football/2026/jun/24/croatia-panama-world-cup-2026-match-report",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760460",
            "Ante Budimir image: https://commons.wikimedia.org/wiki/File:Budimir,_Ante_FCSP_15-16_WP_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ブディミル決勝弾！クロアチア生還",
                "cover_text": "モドリッチ200試合目\nクロアチアが望みをつなぐ",
                "titles": ["54分、途中出場が試合を動かす", "モドリッチ200キャップ", "パナマは敗退決定"],
                "bodies": ["スタニシッチのクロスから\nブディミルが押し込む", "歴史的節目の日に勝利\nクロアチアが3ポイント獲得", "パナマもバー直撃で迫る\nだが最後の一点が遠い"],
                "tts_segments": [
                    "クロアチア、苦しみながら生き残りました！パナマを一対ゼロ、ブディミルの一撃で勝ち点三です。",
                    "五十四分、スタニシッチのクロスにアンテ・ブディミル。途中出場のストライカーが、試合を一気に動かしました。",
                    "この日はルカ・モドリッチの代表二百試合目。節目の試合で、クロアチアはどうしても必要な勝利をつかみます。",
                    "パナマもバー直撃の場面を作りましたが、最後の一点が遠い。敗退が決まり、クロアチアは最終戦へ望みをつなぎました。",
                ],
                "upload_text": (
                    "パナマ 0-1 クロアチア\n\n"
                    "54分、スタニシッチのクロスから途中出場のブディミルが決勝点。\n"
                    "モドリッチ代表200試合目の節目に、クロアチアが勝ち点3をつかみました。パナマは敗退決定です。\n\n"
                    "#クロアチア代表 #パナマ代表 #ブディミル #モドリッチ #ワールドカップ #W杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "布迪米尔打进制胜球",
                "cover_text": "莫德里奇第200场\n克罗地亚保住希望",
                "titles": ["第54分钟替补改变比赛", "莫德里奇200场里程碑", "巴拿马提前出局"],
                "bodies": ["斯塔尼希奇传中\n布迪米尔门前完成终结", "历史节点拿到胜利\n克罗地亚保住晋级希望", "巴拿马也击中过横梁\n但最后一球始终没来"],
                "tts_segments": [
                    "克罗地亚艰难活了下来！一比零击败巴拿马，布迪米尔打进制胜球。",
                    "第54分钟，斯塔尼希奇送出传中，替补登场的布迪米尔在门前完成终结。",
                    "这也是莫德里奇国家队第200场比赛。克罗地亚在这样的节点，拿到非常关键的三分。",
                    "巴拿马也有击中横梁的机会，但始终没能进球。他们提前出局，克罗地亚把希望带到最后一轮。",
                ],
                "upload_text": (
                    "巴拿马0比1克罗地亚。\n\n"
                    "第54分钟，布迪米尔接斯塔尼希奇传中打进制胜球。莫德里奇迎来国家队第200场，克罗地亚保住晋级希望。\n"
                    "巴拿马提前出局。\n\n"
                    "#克罗地亚队 #巴拿马队 #布迪米尔 #莫德里奇 #世界杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Budimir keeps Croatia alive!",
                "cover_text": "BUDIMIR WINNER\nMODRIC 200TH CAP",
                "titles": ["54' substitute impact", "Modric reaches 200 caps", "Panama are eliminated"],
                "bodies": ["Stanisic crossed it\nBudimir tapped in the winner", "A landmark day for Modric\nAnd a vital Croatia victory", "Panama hit the bar\nBut the goal never came"],
                "tts_segments": [
                    "Croatia survive! A one nil win over Panama, decided by substitute Ante Budimir in the 54th minute.",
                    "Josip Stanisic delivered the cross, and Budimir arrived to turn it in. One moment, one goal, three huge points.",
                    "It was also Luka Modric's 200th Croatia appearance, a landmark day that needed a result.",
                    "Panama hit the bar and pushed late, but the goal never came. They are eliminated, while Croatia stay alive.",
                ],
                "upload_text": (
                    "Panama 0-1 Croatia.\n\n"
                    "Ante Budimir scored the winner from a Josip Stanisic cross as Croatia kept their World Cup hopes alive on Luka Modric's 200th cap.\n"
                    "Panama are eliminated.\n\n"
                    "#Croatia #Panama #AnteBudimir #Modric #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 21")
    payload = {
        "date_jst": "2026-06-24",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/portugal-uzbekistan-match-report-highlights",
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/colombia-congo-dr-match-report-highlights",
            "https://www.aljazeera.com/sports/liveblog/2026/6/23/england-vs-ghana-live-world-cup-2026",
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/panama-croatia-match-report-highlights",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day21_fixture_verification.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    _write_fixture_verification()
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
