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
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day29_three_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 29"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名はモハメド・サラー、エマム・アシュール、リオネル・メッシ、リサンドロ・マルティネス、ジョン・アリアスを自然な日本語で明瞭に読んでください。"
        "13分はじゅうさんぷん、14分はじゅうよんふん、29分はにじゅうきゅうふん、55分はごじゅうごふん、59分はごじゅうきゅうふん、"
        "92分はきゅうじゅうにふん、104分はひゃくよんふん、111分はひゃくじゅういっぷんと読んでください。"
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
        "number": "95",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetyfifth_post_australia_egypt",
        "score": "AUSTRALIA 1-1 EGYPT, EGYPT 4-2 PENS",
        "short_score": {"ja": "エジプト PK4-2 オーストラリア", "zh": "埃及点球4比2澳大利亚", "en": "Egypt 4-2 pens Australia"},
        "hero_name": "MOHAMED SALAH",
        "hero_asset": ASSET_DIR / "mo_salah.png",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (210, 30, 45),
        "secondary": (255, 255, 255),
        "expected_goals": [("13'", "ASHOUR"), ("55'", "HANY OG")],
        "goal_events": [("13'", "ASHOUR"), ("55'", "HANY OG")],
        "events": [("13'", "ASHOUR"), ("55'", "HANY OG"), ("PK", "EGYPT 4-2"), ("R16", "EGYPT")],
        "pitch_events": [
            ("ASHOUR 13'", (0.34, 0.40), (0.92, 0.45), "accent"),
            ("HANY OG 55'", (0.66, 0.58), (0.08, 0.50), "white"),
            ("PENS 4-2", (0.50, 0.64), (0.92, 0.62), "accent"),
        ],
        "stats": [("13'", "ASHOUR"), ("55'", "HANY OG"), ("PENS", "4-2"), ("R16", "EGYPT")],
        "sources": [
            "FIFA report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/australia-egypt-match-report-highlights",
            "Al Jazeera report: https://www.aljazeera.com/sports/2026/7/3/egypt-beat-australia-on-penalties-to-win-first-world-cup-knockout-match",
            "ABC/AP report: https://abcnews.com/Sports/wireStory/egypt-australia-head-penalty-shootout-world-cup-match-134453072",
            "Mohamed Salah image: https://commons.wikimedia.org/wiki/File:Mo_Salah_2018.png",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "エジプト、PK戦で歴史を作る！",
                "cover_text": "サラーが沈めたPK\nエジプト初の突破",
                "titles": ["13分、アシュールが先制", "55分、OGで同点", "PK戦4-2、エジプト突破"],
                "bodies": [
                    "アシュールのヘッドで先制\nエジプトが早い時間に動かす",
                    "ハニーのオウンゴールで1-1\n試合は延長、そしてPK戦へ",
                    "サラーも冷静に成功\nエジプトがベスト16へ",
                ],
                "tts_segments": [
                    "エジプト、PK戦で歴史を作りました！オーストラリアと一対一、PK四対二でベストじゅうろくへ進出です。",
                    "じゅうさんぷん、エマム・アシュールがヘディングで先制。エジプトが序盤から試合を動かします。",
                    "しかしごじゅうごふん、モハメド・ハニーのオウンゴールでオーストラリアが同点。百二十分でも決着はつきません。",
                    "最後はPK戦。モハメド・サラーも冷静に決め、エジプトが初のワールドカップ決勝トーナメント勝利をつかみました。",
                ],
                "upload_text": (
                    "オーストラリア 1-1 エジプト、PK 2-4\n\n"
                    "13分にアシュールが先制、55分にハニーのオウンゴールで同点。\n"
                    "PK戦ではエジプトが4本すべて成功し、ベスト16へ進みました。\n\n"
                    "#エジプト代表 #オーストラリア代表 #サラー #アシュール #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "埃及点球大战创造历史",
                "cover_text": "萨拉赫冷静命中\n埃及进入16强",
                "titles": ["第13分钟阿舒尔破门", "第55分钟乌龙球扳平", "点球4比2埃及晋级"],
                "bodies": [
                    "阿舒尔头球先拔头筹\n埃及很早取得领先",
                    "哈尼乌龙让澳大利亚追平\n比赛进入加时和点球",
                    "萨拉赫稳稳罚进\n埃及历史性进入16强",
                ],
                "tts_segments": [
                    "埃及在点球大战创造历史。一比一之后点球四比二击败澳大利亚，晋级世界杯十六强。",
                    "第13分钟，阿舒尔头球破门，埃及早早取得领先。",
                    "第55分钟，哈尼不慎自摆乌龙，澳大利亚追成一比一，比赛被拖入加时和点球大战。",
                    "最后埃及四罚全中，萨拉赫也冷静命中。埃及拿到历史性的淘汰赛胜利。",
                ],
                "upload_text": (
                    "澳大利亚1比1埃及，点球2比4\n\n"
                    "第13分钟阿舒尔先破门，第55分钟哈尼乌龙让澳大利亚扳平。\n"
                    "点球大战埃及四罚全中，晋级世界杯16强。\n\n"
                    "#埃及队 #澳大利亚队 #萨拉赫 #阿舒尔 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Egypt make history on penalties!",
                "cover_text": "SALAH SCORES\nEGYPT WIN 4-2 ON PENS",
                "titles": ["Ashour headed Egypt in front", "Hany's own goal made it level", "Egypt were perfect from the spot"],
                "bodies": [
                    "Ashour struck in the 13th\nEgypt took early control",
                    "Australia levelled through Hany's own goal\nThe match went all the way",
                    "Salah converted in the shootout\nEgypt reach the Round of 16",
                ],
                "tts_segments": [
                    "Egypt make history on penalties! After a one one draw with Australia, they win the shootout four two and reach the Round of 16.",
                    "In the thirteenth minute, Emam Ashour headed Egypt in front and gave the Pharaohs the perfect start.",
                    "In the fifty fifth, Mohamed Hany's own goal brought Australia level. After extra time, it came down to penalties.",
                    "Salah converted, Egypt stayed perfect from the spot, and their first World Cup knockout win is real.",
                ],
                "upload_text": (
                    "Australia 1-1 Egypt, Egypt win 4-2 on penalties.\n\n"
                    "Emam Ashour scored in the 13th, Mohamed Hany's own goal made it 1-1 in the 55th, and Egypt were perfect in the shootout.\n"
                    "Egypt advance to the Round of 16.\n\n"
                    "#Egypt #Australia #MohamedSalah #EmamAshour #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "96",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetysixth_post_argentina_cape_verde",
        "score": "ARGENTINA 3-2 CAPE VERDE AET",
        "short_score": {"ja": "アルゼンチン 3-2 カーボベルデ 延長", "zh": "阿根廷3比2佛得角 加时", "en": "Argentina 3-2 Cape Verde AET"},
        "hero_name": "LIONEL MESSI",
        "hero_asset": ASSET_DIR / "lionel_messi.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (116, 172, 223),
        "secondary": (255, 255, 255),
        "expected_goals": [("29'", "MESSI"), ("59'", "DUARTE"), ("92'", "LISANDRO"), ("104'", "CABRAL"), ("111'", "DINEY OG")],
        "goal_events": [("29'", "MESSI"), ("59'", "DUARTE"), ("92'", "LISANDRO"), ("104'", "CABRAL"), ("111'", "DINEY OG")],
        "events": [("29'", "MESSI"), ("59'", "DUARTE"), ("92'", "LISANDRO"), ("104'", "CABRAL"), ("111'", "DINEY OG"), ("R16", "ARGENTINA")],
        "pitch_events": [
            ("MESSI 29'", (0.44, 0.50), (0.92, 0.48), "accent"),
            ("DUARTE 59'", (0.36, 0.62), (0.08, 0.54), "white"),
            ("LISANDRO 92'", (0.62, 0.42), (0.92, 0.42), "accent"),
            ("CABRAL 104'", (0.30, 0.36), (0.08, 0.45), "white"),
            ("DINEY OG 111'", (0.50, 0.64), (0.92, 0.58), "accent"),
        ],
        "stats": [("29'", "MESSI"), ("59'", "DUARTE"), ("104'", "CABRAL"), ("111'", "DINEY OG")],
        "sources": [
            "ESPN summary: https://www.espn.com/soccer/match/_/gameId/760500/cape-verde-argentina",
            "Guardian report: https://www.theguardian.com/football/2026/jul/04/argentina-cape-verde-world-cup-2026-last-32-match-report",
            "ABC/AP report: https://abcnews.com/Sports/wireStory/messi-argentina-beat-cape-verde-3-2-extra-134458035",
            "Lionel Messi image: https://commons.wikimedia.org/wiki/File:Lionel-Messi-Argentina-2022-FIFA-World-Cup_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "メッシ、王者を救う！",
                "cover_text": "延長111分決着\nカーボベルデ大善戦",
                "titles": ["29分、メッシが先制", "カーボベルデが二度追いつく", "111分、OGで王者生還"],
                "bodies": [
                    "メッシの先制でアルゼンチン先行\nだが試合は簡単ではない",
                    "ドゥアルテ、カブラルが同点弾\nカーボベルデが世界を驚かせる",
                    "最後はメッシのCKから決勝点\nアルゼンチンが16強へ",
                ],
                "tts_segments": [
                    "メッシ、王者を救いました！アルゼンチンがカーボベルデを延長三対二で振り切り、ベストじゅうろくへ進出です。",
                    "にじゅうきゅうふん、リオネル・メッシが先制。しかしごじゅうきゅうふん、ドゥアルテが決めてカーボベルデが追いつきます。",
                    "延長に入ってもドラマは続きます。きゅうじゅうにふんにリサンドロ・マルティネス、ひゃくよんふんにカブラル。再び同点です。",
                    "最後はひゃくじゅういっぷん、メッシのコーナーからディネイのオウンゴール。カーボベルデは胸を張れる大善戦、王者は辛くも突破です。",
                ],
                "upload_text": (
                    "アルゼンチン 3-2 カーボベルデ 延長\n\n"
                    "29分にメッシが先制。カーボベルデは59分ドゥアルテ、104分カブラルで二度追いつきました。\n"
                    "最後は111分、ディネイのオウンゴールでアルゼンチンがベスト16へ進出です。\n\n"
                    "#アルゼンチン代表 #カーボベルデ代表 #メッシ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "梅西救下卫冕冠军",
                "cover_text": "加时111分钟决胜\n佛得角赢得尊重",
                "titles": ["第29分钟梅西破门", "佛得角两次追平", "第111分钟乌龙决胜"],
                "bodies": [
                    "梅西先拔头筹\n阿根廷看似掌控比赛",
                    "杜阿尔特和卡布拉尔破门\n佛得角两次把比分扳平",
                    "最后来自角球的混战\n阿根廷惊险进入16强",
                ],
                "tts_segments": [
                    "梅西救下卫冕冠军。阿根廷加时三比二击败佛得角，惊险进入世界杯十六强。",
                    "第29分钟，梅西先拔头筹。但第59分钟，杜阿尔特破门，佛得角把比赛拖回同一起点。",
                    "加时赛继续疯狂。第92分钟利桑德罗 马丁内斯进球，第104分钟卡布拉尔再次扳平。",
                    "第111分钟，梅西开出角球，迪内不慎自摆乌龙。佛得角虽败犹荣，阿根廷艰难晋级。",
                ],
                "upload_text": (
                    "阿根廷3比2佛得角 加时\n\n"
                    "第29分钟梅西破门，佛得角第59分钟和第104分钟两次追平。\n"
                    "第111分钟迪内乌龙，阿根廷惊险晋级世界杯16强。\n\n"
                    "#阿根廷队 #佛得角队 #梅西 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Messi saves the champions!",
                "cover_text": "111' WINNER\nCAPE VERDE PUSHED THEM",
                "titles": ["Messi opened it in the 29th", "Cape Verde equalised twice", "Argentina survived at 111'"],
                "bodies": [
                    "Messi put Argentina in front\nBut this became a classic",
                    "Duarte and Cabral dragged Cape Verde back\nThe debutants were fearless",
                    "A corner caused the decisive own goal\nArgentina reach the Round of 16",
                ],
                "tts_segments": [
                    "Messi saves the champions! Argentina beat Cape Verde three two after extra time and move into the Round of 16.",
                    "In the twenty ninth minute, Lionel Messi opened the scoring. But in the fifty ninth, Deroy Duarte brought Cape Verde level.",
                    "Extra time was chaos. Lisandro Martinez scored in the ninety second, before Sidny Lopes Cabral equalised in the one hundred fourth.",
                    "Then in the one hundred eleventh, Messi's corner led to Diney Borges' own goal. Cape Verde leave with pride, Argentina survive.",
                ],
                "upload_text": (
                    "Argentina 3-2 Cape Verde after extra time.\n\n"
                    "Messi scored in the 29th, Cape Verde equalised twice through Deroy Duarte and Sidny Lopes Cabral, and Diney Borges' 111th-minute own goal sent Argentina through.\n"
                    "Argentina reach the Round of 16.\n\n"
                    "#Argentina #CapeVerde #LionelMessi #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "97",
        "out_dir": ROOT / "outputs" / "worldcup_iq_ninetyseventh_post_colombia_ghana",
        "score": "COLOMBIA 1-0 GHANA",
        "short_score": {"ja": "コロンビア 1-0 ガーナ", "zh": "哥伦比亚1比0加纳", "en": "Colombia 1-0 Ghana"},
        "hero_name": "JHON ARIAS",
        "hero_asset": ASSET_DIR / "jhon_arias_centered.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 214, 0),
        "secondary": (0, 56, 168),
        "expected_goals": [("14'", "ARIAS")],
        "goal_events": [("14'", "ARIAS")],
        "events": [("14'", "ARIAS"), ("20-8", "SHOTS"), ("R16", "COLOMBIA")],
        "pitch_events": [
            ("LUIS SUAREZ", (0.28, 0.52), (0.58, 0.48), "white"),
            ("ARIAS 14'", (0.58, 0.48), (0.94, 0.48), "accent"),
            ("20 SHOTS", (0.42, 0.64), (0.78, 0.58), "accent"),
        ],
        "stats": [("14'", "ARIAS"), ("20-8", "SHOTS"), ("R16", "COLOMBIA"), ("NEXT", "SWITZERLAND")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jul/04/colombia-ghana-world-cup-2026-last-32-match-report",
            "Fox highlights: https://www.foxsports.com/watch/fmc-0byh8frn88s7uuce",
            "Jhon Arias image: https://commons.wikimedia.org/wiki/File:Jhon_Arias_(2024).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "アリアス弾、コロンビア突破！",
                "cover_text": "14分の一撃\nガーナを振り切る",
                "titles": ["14分、アリアスが決める", "コロンビアが主導権", "次はスイスと激突"],
                "bodies": [
                    "スアレスの仕掛けから先制\nアリアスが冷静に仕留める",
                    "シュート20対8で押し込む\n守備でもガーナを封じる",
                    "1-0でも内容は強い\nコロンビアがベスト16へ",
                ],
                "tts_segments": [
                    "アリアスの一撃で、コロンビア突破です！ガーナを一対ゼロで破り、ベストじゅうろくへ進みました。",
                    "じゅうよんふん、ルイス・スアレスの仕掛けからジョン・アリアスが決める。コロンビアが早い時間に先制します。",
                    "その後もコロンビアはシュート二十本。ガーナを押し込みながら、守備でも大きな決定機を作らせません。",
                    "派手なスコアではありませんが、勝ち切る強さがありました。次はスイスとのラウンドオブじゅうろくです。",
                ],
                "upload_text": (
                    "コロンビア 1-0 ガーナ\n\n"
                    "14分、ジョン・アリアスが決勝点。\n"
                    "コロンビアはシュート20本で主導権を握り、ガーナを振り切ってベスト16へ進みました。\n\n"
                    "#コロンビア代表 #ガーナ代表 #ジョンアリアス #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "阿里亚斯一击送哥伦比亚晋级",
                "cover_text": "第14分钟制胜\n哥伦比亚进入16强",
                "titles": ["第14分钟阿里亚斯破门", "哥伦比亚掌控比赛", "下一轮对阵瑞士"],
                "bodies": [
                    "路易斯苏亚雷斯制造机会\n阿里亚斯冷静完成终结",
                    "哥伦比亚全场20次射门\n持续压制加纳",
                    "一球小胜但控制力明显\n哥伦比亚进入16强",
                ],
                "tts_segments": [
                    "阿里亚斯一击制胜，哥伦比亚一比零击败加纳，进入世界杯十六强。",
                    "第14分钟，路易斯 苏亚雷斯在边路制造机会，阿里亚斯完成终结，哥伦比亚早早领先。",
                    "此后哥伦比亚持续压制，全场完成20次射门，防守端也让加纳很难制造真正威胁。",
                    "比分只有一比零，但比赛控制力很强。哥伦比亚下一轮将面对瑞士。",
                ],
                "upload_text": (
                    "哥伦比亚1比0加纳\n\n"
                    "第14分钟阿里亚斯打进全场唯一进球。\n"
                    "哥伦比亚全场20次射门，掌控比赛并晋级世界杯16强。\n\n"
                    "#哥伦比亚队 #加纳队 #阿里亚斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Arias sends Colombia through!",
                "cover_text": "14' WINNER\nCOLOMBIA EDGE GHANA",
                "titles": ["Arias struck in the 14th", "Colombia controlled the match", "Switzerland are next"],
                "bodies": [
                    "Luis Suarez created the opening\nArias finished the move",
                    "Colombia fired 20 shots\nGhana struggled to break through",
                    "One goal was enough\nColombia reach the Round of 16",
                ],
                "tts_segments": [
                    "Arias sends Colombia through! A one nil win over Ghana takes Colombia into the Round of 16.",
                    "In the fourteenth minute, Luis Suarez created the opening, and Jhon Arias finished to give Colombia the lead.",
                    "From there, Colombia controlled the rhythm, producing twenty shots and keeping Ghana away from clear chances.",
                    "It was not a huge scoreline, but it was a mature knockout win. Next up, Colombia face Switzerland.",
                ],
                "upload_text": (
                    "Colombia 1-0 Ghana.\n\n"
                    "Jhon Arias scored the only goal in the 14th minute, with Colombia controlling the match and producing 20 shots.\n"
                    "Colombia advance to the Round of 16 to face Switzerland.\n\n"
                    "#Colombia #Ghana #JhonArias #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


EXPECTED_FIXTURES = ["AUSTRALIA v EGYPT", "ARGENTINA v CAPE VERDE", "COLOMBIA v GHANA"]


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
    validate_round_of_32_winner_advances_to_round_of_16(texts, "worldcup_iq_day29 stage text")
    validate_match_scorer_terms(_collect_match_text(MATCHES[0]), required_terms=("13'", "55'", "ASHOUR", "HANY OG", "SALAH"), label="Australia v Egypt scorers")
    validate_match_scorer_terms(_collect_match_text(MATCHES[1]), required_terms=("29'", "59'", "92'", "104'", "111'", "MESSI", "DUARTE", "LISANDRO", "CABRAL", "DINEY OG"), label="Argentina v Cape Verde scorers")
    validate_match_scorer_terms(_collect_match_text(MATCHES[2]), required_terms=("14'", "ARIAS"), label="Colombia v Ghana scorers")


def main():
    validate_expected_fixture_scope(EXPECTED_FIXTURES, EXPECTED_FIXTURES, "worldcup_iq_day29 fixtures")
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
