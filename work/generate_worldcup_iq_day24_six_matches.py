import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day24_six_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "NORWAY v FRANCE",
    "SENEGAL v IRAQ",
    "CAPE VERDE v SAUDI ARABIA",
    "URUGUAY v SPAIN",
    "EGYPT v IRAN",
    "NEW ZEALAND v BELGIUM",
}

gen.DAY = "DAY 24"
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
        "节奏要像世界杯重点节目，开头第一句要有冲击力，但不要嘶喊或过快。"
        "球员名请自然清楚地发音。"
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
        "fixture": "NORWAY v FRANCE",
        "number": "69",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtyninth_post_france_norway",
        "score": "FRANCE 4-1 NORWAY",
        "short_score": {"ja": "フランス 4-1 ノルウェー", "zh": "法国 4-1 挪威", "en": "France 4-1 Norway"},
        "hero_name": "OUSMANE DEMBELE",
        "hero_asset": ASSET_DIR / "ousmane_dembele_france_2018.jpg",
        "hero_credit": "Photo: Кирилл Венедиктов / CC BY-SA 3.0",
        "fallback_icon": ASSET_DIR / "france_badge.png",
        "accent": (40, 94, 210),
        "secondary": (220, 35, 45),
        "events": [("7'", "DEMBELE"), ("20'", "DEMBELE"), ("21'", "AASGAARD"), ("32'", "DEMBELE"), ("90+4'", "DOUE")],
        "pitch_events": [("DEMBELE RUN", (0.60, 0.48), (0.94, 0.48), "accent"), ("NORWAY REPLY", (0.36, 0.62), (0.94, 0.50), "white"), ("DOUE HEADER", (0.76, 0.24), (0.94, 0.48), "accent")],
        "stats": [("4-1", "FINAL"), ("3", "DEMBELE"), ("9", "POINTS"), ("1st", "GROUP I")],
        "sources": [
            "Sportsnet daily: https://www.sportsnet.ca/fifa-world-cup/article/world-cup-daily-cape-verde-keeps-dreaming/",
            "Oceania Football results: https://www.oceaniafootball.com/all-whites-eliminated-while-cape-verde-make-historic-progression/",
            "Ousmane Dembele image: https://commons.wikimedia.org/wiki/File:France_national_football_team_2018_(cropped)_-_Ousmane_Dembele.jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "デンベレ、爆速ハット！",
                "32分でハットトリック\nフランスが首位突破",
                ["7分、20分、32分で3発", "ノルウェー反撃も止める", "最後はドゥエが締める"],
                ["デンベレが序盤から一気に加速\n32分で試合を決めるハット", "オースゴールが1点返すが\nフランスの圧力は落ちない", "後半ATにドゥエが4点目\n3連勝でグループI首位"],
                ["フランス、これは強すぎます！ デンベレがわずか三十二分でハットトリック、ノルウェーを四対一で粉砕です。",
                 "開始七分、二十分、そして三十二分。デンベレが背後への加速と決定力で、試合を一気にフランスのものにしました。",
                 "ノルウェーも二十一分にオースゴールが一点を返しましたが、流れを戻すには足りません。",
                 "最後はアディショナルタイムにドゥエが決めて四点目。フランスは三連勝、首位で決勝トーナメントへ向かいます。"],
                ["フランスがノルウェーを4-1で撃破。デンベレが32分でハットトリック、ドゥエも追加点。", "3連勝、9ポイントでグループI首位突破です。"],
                "#フランス代表 #ノルウェー代表 #デンベレ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "登贝莱32分钟帽子戏法！",
                "法国4比1挪威\n小组第一出线",
                ["7分钟20分钟32分钟连击", "挪威短暂追回一球", "法国三连胜收官"],
                ["登贝莱用速度打穿防线\n开场32分钟完成帽子戏法", "挪威由奥斯高追回一球\n但法国节奏没有停下", "补时阶段杜埃再进一球\n法国9分锁定小组第一"],
                ["法国队打出冠军级压迫！登贝莱只用三十二分钟就完成帽子戏法，法国四比一击败挪威。", "第七分钟、第二十分钟、第三十二分钟，登贝莱连续冲击身后，把比赛彻底打穿。", "挪威依靠奥斯高追回一球，但法国的整体节奏和进攻层次更强。", "补时阶段杜埃再进一球。三战全胜，法国以小组第一进入淘汰赛。"],
                ["法国4比1击败挪威。登贝莱32分钟帽子戏法，杜埃补时再下一城。", "法国三连胜，9分锁定小组第一。"],
                "#法国队 #挪威队 #登贝莱 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Dembele detonates!",
                "32-MINUTE HAT-TRICK\nFRANCE TOP GROUP I",
                ["Three goals in 32 minutes", "Norway briefly hit back", "Doue finished the statement"],
                ["Dembele attacked the space early\nFrance broke the match open", "Aasgaard gave Norway hope\nBut the pressure never stopped", "Doue added the fourth late\nFrance finish perfect in Group I"],
                ["France look frightening! Ousmane Dembele scored a hat-trick inside thirty two minutes as France beat Norway four-one.", "Goals in the seventh, twentieth and thirty second minutes turned speed into total control.", "Thelo Aasgaard pulled one back for Norway, but France kept the tempo high and the spaces open.", "Desire Doue added the fourth in stoppage time. Three games, three wins, top of Group I."],
                ["France beat Norway 4-1 as Ousmane Dembele scored a 32-minute hat-trick and Desire Doue added the fourth.", "A perfect group stage from France."],
                "#France #Norway #OusmaneDembele #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "SENEGAL v IRAQ",
        "number": "70",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventieth_post_senegal_iraq",
        "score": "SENEGAL 5-0 IRAQ",
        "short_score": {"ja": "セネガル 5-0 イラク", "zh": "塞内加尔 5-0 伊拉克", "en": "Senegal 5-0 Iraq"},
        "hero_name": "PAPE GUEYE",
        "hero_asset": ASSET_DIR / "senegal_gueye_hook.png",
        "fallback_icon": ASSET_DIR / "senegal_badge.png",
        "accent": (255, 213, 65),
        "secondary": (0, 138, 72),
        "events": [("4'", "DIARRA"), ("12'", "IRAQ RED"), ("56'", "SARR"), ("59'", "P GUEYE"), ("71'", "P GUEYE"), ("82'", "NDIAYE")],
        "pitch_events": [("EARLY CHAOS", (0.56, 0.54), (0.94, 0.48), "accent"), ("SARR CUTBACK", (0.78, 0.34), (0.94, 0.50), "accent"), ("NDIAYE DRIVE", (0.48, 0.62), (0.94, 0.48), "white")],
        "stats": [("5-0", "FINAL"), ("2", "GUEYE"), ("5", "AFRICA RECORD"), ("R32", "SENEGAL")],
        "sources": [
            "Sky Sports report: https://www.skysports.com/football/news/12098/13556680/world-cup-2026-senegal-5-0-iraq-ismaila-sarr-iliman-ndiaye-score-as-lions-of-teranga-move-closer-to-knockout-stages",
            "The Times live: https://www.thetimes.com/sport/football/world-cup/article/world-cup-2026-latest-news-live-scores-team-updates-day-16-g9krfpfhc",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "セネガル、歴史的大勝！",
                "5-0でイラク粉砕\n3位突破へ大前進",
                ["開始4分、ディアラが先制", "後半にサールとゲイが爆発", "アフリカ勢の歴史的大勝"],
                ["先制直後にイラク退場\nセネガルが数的優位を握る", "サール、パプ・ゲイ2発で加速\n得失点差を一気に改善", "エンディアイェの5点目で完成\n3位突破圏へ飛び込む"],
                ["セネガル、歴史を塗り替える五発です！ イラクを五対ゼロで下し、三位突破へ一気に望みをつなぎました。",
                 "開始四分にディアラが先制し、直後にイラクは退場。ここからセネガルが試合を完全に支配します。",
                 "後半はサール、そしてパプ・ゲイが二発。得失点差が必要な状況で、欲しかったゴールを積み上げました。",
                 "最後はエンディアイェが五点目。セネガルはアフリカ勢として歴史的な大勝で、決勝トーナメントへの扉をこじ開けました。"],
                ["セネガルがイラクを5-0で撃破。ディアラ、サール、パプ・ゲイ2発、エンディアイェで歴史的大勝。", "3位突破争いで大きな意味を持つ一戦です。"],
                "#セネガル代表 #イラク代表 #パプゲイ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "塞内加尔五球狂胜！",
                "5比0击败伊拉克\n三名出线希望大增",
                ["第4分钟迪亚拉首开纪录", "下半场连续扩大优势", "非洲球队历史级大胜"],
                ["早早进球加对手红牌\n塞内加尔完全掌控比赛", "萨尔破门后帕普盖伊双响\n净胜球瞬间拉开", "恩迪亚耶打进第五球\n塞内加尔冲进晋级区"],
                ["塞内加尔打出历史级一战！五比零击败伊拉克，三名出线希望大幅提升。", "第四分钟迪亚拉先拔头筹，随后伊拉克吃到红牌，比赛主动权彻底倾向塞内加尔。", "下半场萨尔进球，帕普盖伊梅开二度，塞内加尔把需要的净胜球全部打出来。", "最后恩迪亚耶远射锁定五球大胜。这是一场足以改变命运的胜利。"],
                ["塞内加尔5比0击败伊拉克。迪亚拉、萨尔、帕普盖伊和恩迪亚耶连续破门。", "这场大胜让塞内加尔进入三名出线竞争的有利位置。"],
                "#塞内加尔队 #伊拉克队 #帕普盖伊 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Senegal explode for five!",
                "5-0 ROUT\nKNOCKOUT HOPES ALIVE",
                ["Diarra struck inside four minutes", "Iraq went down to ten", "Gueye and Ndiaye finished it"],
                ["The early goal changed the match\nThe red card opened the field", "Sarr and Pape Gueye piled on goals\nEvery finish mattered", "Ndiaye made it five\nSenegal surge into the third-place race"],
                ["Senegal have produced a historic five-nil statement! Iraq are beaten, and Senegal's knockout hopes are alive.", "Habib Diarra scored inside four minutes, and Iraq's early red card gave Senegal full control.", "After halftime, Ismaila Sarr scored, then Pape Gueye struck twice. The goal difference swing was massive.", "Iliman Ndiaye made it five. Senegal did everything they could, and forced their way into the knockout conversation."],
                ["Senegal beat Iraq 5-0 with goals from Diarra, Sarr, Pape Gueye twice, and Iliman Ndiaye.", "A huge result in the third-place race."],
                "#Senegal #Iraq #PapeGueye #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "CAPE VERDE v SAUDI ARABIA",
        "number": "71",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventyfirst_post_cape_verde_saudi",
        "score": "CAPE VERDE 0-0 SAUDI ARABIA",
        "short_score": {"ja": "カーボベルデ 0-0 サウジ", "zh": "佛得角 0-0 沙特", "en": "Cape Verde 0-0 Saudi Arabia"},
        "hero_name": "CAPE VERDE DREAM",
        "hero_asset": ASSET_DIR / "kevin_pina_cape_verde.jpg",
        "fallback_icon": ASSET_DIR / "cape_verde_badge.png",
        "accent": (255, 213, 65),
        "secondary": (20, 74, 160),
        "events": [("HT", "0-0"), ("FT", "POINT SECURED"), ("2nd", "GROUP H"), ("R32", "ARGENTINA NEXT")],
        "pitch_events": [("COMPACT BLOCK", (0.25, 0.58), (0.56, 0.53), "accent"), ("SAUDI PUSH", (0.72, 0.42), (0.42, 0.48), "white"), ("PINA CONTROL", (0.48, 0.54), (0.72, 0.44), "accent")],
        "stats": [("0-0", "FINAL"), ("3", "DRAWS"), ("2nd", "GROUP H"), ("R32", "ARGENTINA")],
        "sources": [
            "Sportsnet daily: https://www.sportsnet.ca/fifa-world-cup/article/world-cup-daily-cape-verde-keeps-dreaming/",
            "Irish Examiner: https://www.irishexaminer.com/sport/soccer/arid-41870091.html",
            "Oceania Football results: https://www.oceaniafootball.com/all-whites-eliminated-while-cape-verde-make-historic-progression/",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "カーボベルデ、夢の32強！",
                "0-0で歴史を作る\n初出場で決勝Tへ",
                ["必要だったのは勝ち点1", "守備と中盤で試合を管理", "次は王者アルゼンチン"],
                ["サウジの前進を中央で止める\n焦らず0-0を維持", "ケビン・ピナが中盤で支える\nチーム全体の結束が光る", "3引き分けで2位通過\n初出場の物語はまだ続く"],
                ["カーボベルデ、夢の決勝トーナメントです！ サウジアラビアとゼロ対ゼロ、初出場で歴史を作りました。",
                 "この試合で必要だったのは勝ち点一。カーボベルデは中央を締め、焦らず、相手に決定的な形を作らせません。",
                 "ケビン・ピナを中心に中盤で粘り、守備ラインも集中を切らさない。派手さよりも、全員で積み上げた九十分でした。",
                 "三試合すべて引き分け、それでもグループ二位。次はアルゼンチン、でもこのチームなら、また夢を見せてくれるかもしれません。"],
                ["カーボベルデがサウジアラビアと0-0で引き分け、初出場で決勝トーナメント進出。", "3引き分けでグループH2位。次はアルゼンチンとの大一番です。"],
                "#カーボベルデ代表 #サウジアラビア代表 #ワールドカップ #初出場 #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "佛得角创造奇迹！",
                "0比0晋级\n首次参赛进入32强",
                ["一分就能改变历史", "防线和中场保持冷静", "下一场面对阿根廷"],
                ["沙特不断向前推进\n佛得角守住中路空间", "凯文皮纳控制节奏\n全队用纪律保护平局", "三场平局小组第二\n童话故事还在继续"],
                ["佛得角创造世界杯童话！零比零战平沙特，首次参赛就进入淘汰赛。", "他们需要的就是一分。面对沙特的推进，佛得角守住中路，不给对手轻松的终结机会。", "凯文皮纳在中场不断稳定节奏，后防线也保持专注。九十分钟，每个人都完成了任务。", "三场平局，小组第二。下一轮面对阿根廷，但这个故事，已经足够震撼。"],
                ["佛得角0比0战平沙特，首次参加世界杯就晋级32强。", "三场平局，小组第二，接下来将挑战阿根廷。"],
                "#佛得角队 #沙特队 #世界杯 #足球童话 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Cape Verde make history!",
                "0-0 DRAW\nFIRST KNOCKOUT RUN",
                ["One point was enough", "The block stayed compact", "Argentina wait next"],
                ["Cape Verde protected the middle\nSaudi Arabia could not find the final pass", "Kevin Pina helped control the rhythm\nThe whole team defended the dream", "Three draws, second place\nA debut World Cup story continues"],
                ["Cape Verde have made World Cup history! A nil-nil draw with Saudi Arabia sends the debutants to the knockouts.", "They needed one point, and they managed the match with discipline, patience, and belief.", "Kevin Pina helped steady the midfield, while the back line kept Saudi Arabia away from the clearest chances.", "Three draws, second in Group H, and Argentina next. The dream is still alive."],
                ["Cape Verde drew 0-0 with Saudi Arabia and reached the World Cup knockouts in their debut tournament.", "Three draws, second place, and a date with Argentina next."],
                "#CapeVerde #SaudiArabia #WorldCup #SoccerAnalysis #FootballStory",
            ),
        },
    },
    {
        "fixture": "URUGUAY v SPAIN",
        "number": "72",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventysecond_post_spain_uruguay",
        "score": "SPAIN 1-0 URUGUAY",
        "short_score": {"ja": "スペイン 1-0 ウルグアイ", "zh": "西班牙 1-0 乌拉圭", "en": "Spain 1-0 Uruguay"},
        "hero_name": "ALEX BAENA",
        "hero_asset": ASSET_DIR / "spain_baena_hook.png",
        "fallback_icon": ASSET_DIR / "spain_badge.png",
        "accent": (255, 205, 0),
        "secondary": (198, 0, 43),
        "events": [("42'", "BAENA"), ("HT", "SPAIN LEAD"), ("FT", "URUGUAY OUT"), ("1st", "GROUP H")],
        "pitch_events": [("PRESS TRAP", (0.66, 0.48), (0.94, 0.48), "accent"), ("BAENA FINISH", (0.78, 0.42), (0.94, 0.50), "accent"), ("URUGUAY PUSH", (0.30, 0.54), (0.06, 0.50), "white")],
        "stats": [("1-0", "FINAL"), ("42'", "BAENA"), ("1st", "SPAIN"), ("OUT", "URUGUAY")],
        "sources": [
            "Sportsnet daily: https://www.sportsnet.ca/fifa-world-cup/article/world-cup-daily-cape-verde-keeps-dreaming/",
            "Oceania Football results: https://www.oceaniafootball.com/all-whites-eliminated-while-cape-verde-make-historic-progression/",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "スペイン、首位で締める！",
                "バエナ決勝弾\nウルグアイ敗退",
                ["42分、バエナが決める", "ウルグアイは勝利必須", "スペインはグループH首位"],
                ["前半終盤の一撃が決勝点\nバエナがスペインの層を示す", "ウルグアイは後半に押し込むが\n最後の精度が足りない", "1-0でスペイン首位通過\nウルグアイの大会はここで終了"],
                ["スペイン、きっちり首位突破です！ ウルグアイを一対ゼロで下し、グループHをトップで抜けました。",
                 "決勝点は四十二分。アレックス・バエナがチャンスを逃さず、スペインの選手層の厚さを見せつけます。",
                 "勝利が必要なウルグアイも後半に前へ出ましたが、最後の崩しとフィニッシュが届きません。",
                 "この一敗でウルグアイは敗退。スペインは内容以上に、勝ち切る強さを持って次へ進みます。"],
                ["スペインがウルグアイを1-0で撃破。42分のアレックス・バエナ弾が決勝点になりました。", "スペインはグループH首位通過、ウルグアイは敗退です。"],
                "#スペイン代表 #ウルグアイ代表 #アレックスバエナ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "西班牙锁定小组第一！",
                "巴埃纳制胜\n乌拉圭出局",
                ["第42分钟决定比赛", "乌拉圭必须取胜", "西班牙头名晋级"],
                ["上半场末段抓住机会\n巴埃纳打进关键一球", "乌拉圭下半场加强压迫\n但最后一脚没有完成", "一比零，西班牙第一出线\n乌拉圭遗憾告别"],
                ["西班牙稳稳拿下小组第一！一比零击败乌拉圭，用一场硬仗完成收官。", "第四十二分钟，阿莱克斯巴埃纳抓住机会完成破门，展现了西班牙阵容深度。", "乌拉圭必须赢球才有希望，后半场不断压上，但最后的传球和射门始终差一点。", "最终西班牙第一晋级，乌拉圭则在小组赛结束后告别本届世界杯。"],
                ["西班牙1比0击败乌拉圭。阿莱克斯巴埃纳第42分钟打进制胜球。", "西班牙小组第一晋级，乌拉圭遗憾出局。"],
                "#西班牙队 #乌拉圭队 #巴埃纳 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Spain win Group H!",
                "BAENA WINNER\nURUGUAY GO OUT",
                ["Baena struck in the 42nd minute", "Uruguay needed a win", "Spain finished top"],
                ["The decisive moment came before halftime\nBaena showed Spain's depth", "Uruguay pushed after the break\nBut the final action was missing", "One-nil Spain\nTop spot secured, Uruguay eliminated"],
                ["Spain finish top of Group H! A one-nil win over Uruguay sends Spain through as group winners.", "The goal came in the forty second minute, with Alex Baena taking his chance and showing Spain's depth.", "Uruguay needed a win and pushed hard after halftime, but the final pass and final shot never arrived.", "Spain move on with control and efficiency. Uruguay's World Cup ends at the group stage."],
                ["Spain beat Uruguay 1-0 through Alex Baena's 42nd-minute winner.", "Spain top Group H, while Uruguay are eliminated."],
                "#Spain #Uruguay #AlexBaena #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "EGYPT v IRAN",
        "number": "73",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventythird_post_egypt_iran",
        "score": "EGYPT 1-1 IRAN",
        "short_score": {"ja": "エジプト 1-1 イラン", "zh": "埃及 1-1 伊朗", "en": "Egypt 1-1 Iran"},
        "hero_name": "EGYPT ADVANCE",
        "hero_asset": ASSET_DIR / "mo_salah_2018.png",
        "fallback_icon": ASSET_DIR / "egypt_badge.png",
        "accent": (220, 35, 45),
        "secondary": (0, 0, 0),
        "events": [("5'", "SABER"), ("11'", "PEN SAVE"), ("14'", "REZAEIAN"), ("90+3'", "IRAN GOAL OFF")],
        "pitch_events": [("SABER START", (0.68, 0.52), (0.94, 0.50), "accent"), ("REZAEIAN ANGLE", (0.82, 0.30), (0.94, 0.48), "white"), ("VAR OFFSIDE", (0.70, 0.42), (0.94, 0.48), "accent")],
        "stats": [("1-1", "FINAL"), ("5'", "SABER"), ("14'", "REZAEIAN"), ("R32", "EGYPT")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jun/27/egypt-iran-world-cup-group-g-match-report",
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/27/fifa-world-cup-2026-live-egypt-v-iran-updates-egy-vs-irn-group-g-match-score-latest",
            "Al Jazeera live: https://www.aljazeera.com/sports/liveblog/2026/6/26/live-egypt-vs-iran-world-cup-2026",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "エジプト、紙一重で突破！",
                "終盤VARに救われる\n1-1で32強へ",
                ["5分、サーベルが先制", "14分、レザイアンが同点", "終盤VARで勝ち越し弾取り消し"],
                ["サラーのシュートがこぼれ\nサーベルが早々に先制", "イランはPK失敗後に反撃\nレザイアンが角度のない位置から決める", "後半ATにイランが歓喜\nしかしオフサイドで取り消し"],
                ["エジプト、紙一重で生き残りました！ イランと一対一、終盤VARに救われながら決勝トーナメント進出です。",
                 "開始五分、サラーのシュートの流れからサーベルが押し込み、エジプトが理想的な先制に成功します。",
                 "しかしイランも強烈です。PK失敗の直後、十四分にレザイアンが角度のない位置から同点弾をねじ込みました。",
                 "最大のドラマは後半アディショナルタイム。イランの勝ち越し弾はオフサイドで取り消し。エジプトが二位で突破です。"],
                ["エジプト対イランは1-1。サーベル先制、レザイアン同点、終盤のイラン勝ち越し弾はVARで取り消し。", "エジプトはグループG2位で決勝トーナメント進出です。"],
                "#エジプト代表 #イラン代表 #モハメドサラー #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "埃及惊险晋级！",
                "补时VAR救命\n1比1进入32强",
                ["第5分钟萨贝尔破门", "第14分钟雷扎扬扳平", "补时进球被判越位"],
                ["萨拉赫射门制造机会\n萨贝尔抢点打进", "伊朗点球被扑后没有崩盘\n雷扎扬小角度追平", "补时阶段伊朗以为绝杀\nVAR确认越位，埃及晋级"],
                ["埃及惊险活下来了！一比一战平伊朗，在补时VAR的巨大戏剧中进入淘汰赛。", "第五分钟，萨拉赫射门制造混乱，马哈茂德萨贝尔补射破门，埃及取得梦幻开局。", "伊朗错失点球后并没有崩盘。第十四分钟，拉明雷扎扬小角度完成扳平。", "补时阶段，伊朗一度打进绝杀，但VAR判定越位。埃及最终以小组第二晋级。"],
                ["埃及1比1战平伊朗。萨贝尔先开纪录，雷扎扬扳平，伊朗补时进球被VAR取消。", "埃及小组第二晋级32强。"],
                "#埃及队 #伊朗队 #萨拉赫 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Egypt survive the chaos!",
                "1-1 DRAW\nVAR DRAMA SENDS EGYPT THROUGH",
                ["Saber scored after five minutes", "Rezaeian answered quickly", "Iran's late winner was ruled out"],
                ["Salah's shot created the opener\nSaber pounced early", "Iran missed a penalty\nThen Rezaeian levelled from a tight angle", "A stoppage-time winner was erased\nEgypt advance in second place"],
                ["Egypt have survived the drama! A one-one draw with Iran sends them into the Round of thirty two.", "Mahmoud Saber scored after five minutes, following up after Mohamed Salah's shot created the chance.", "Iran missed a penalty, but Ramin Rezaeian answered in the fourteenth minute with a brilliant finish from a tight angle.", "In stoppage time, Iran thought they had won it, but VAR ruled the goal offside. Egypt go through in second place."],
                ["Egypt drew 1-1 with Iran and reached the knockouts. Saber scored early, Rezaeian equalized, and Iran had a stoppage-time winner ruled out by VAR.", "Egypt move on in second place."],
                "#Egypt #Iran #MohamedSalah #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "NEW ZEALAND v BELGIUM",
        "number": "74",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventyfourth_post_new_zealand_belgium",
        "score": "BELGIUM 5-1 NEW ZEALAND",
        "short_score": {"ja": "ベルギー 5-1 ニュージーランド", "zh": "比利时 5-1 新西兰", "en": "Belgium 5-1 New Zealand"},
        "hero_name": "LEANDRO TROSSARD",
        "hero_asset": ASSET_DIR / "belgium_trossard_hook.png",
        "fallback_icon": ASSET_DIR / "belgium_badge.png",
        "accent": (255, 205, 0),
        "secondary": (220, 35, 45),
        "events": [("28'", "TROSSARD"), ("50'", "TROSSARD"), ("66'", "DE BRUYNE"), ("84'", "JUST"), ("86'", "LUKAKU"), ("90+4'", "SAELEMAEKERS")],
        "pitch_events": [("TROSSARD FINISH", (0.74, 0.48), (0.94, 0.50), "accent"), ("KDB STRIKE", (0.58, 0.42), (0.94, 0.48), "accent"), ("LUKAKU IMPACT", (0.82, 0.58), (0.94, 0.50), "white")],
        "stats": [("5-1", "FINAL"), ("2", "TROSSARD"), ("1st", "GROUP G"), ("R32", "BELGIUM")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/27/fifa-world-cup-2026-live-new-zealand-v-belgium-updates-nzl-vs-bel-group-g-match-score-latest",
            "Oceania Football report: https://www.oceaniafootball.com/all-whites-eliminated-while-cape-verde-make-historic-progression/",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "ベルギー、5発で首位奪取！",
                "トロサール2発\n得失点差でG組首位",
                ["28分、トロサール先制", "後半に一気に突き放す", "5-1でグループG首位へ"],
                ["前半はトロサールが押し込む\nベルギーが流れをつかむ", "後半にデブライネ、ルカクも続く\n必要な得点を重ねる", "ニュージーランドも意地の一点\nだがベルギーが首位通過"],
                ["ベルギーが最後に爆発しました！ ニュージーランドを五対一で下し、得失点差でグループG首位に浮上です。",
                 "二十八分、トロサールが先制。さらに後半五十分にも決め、ベルギーの攻撃に火をつけました。",
                 "デブライネ、ルカク、サーレマーケルスも続き、必要だった大量得点を一気に積み上げます。",
                 "ニュージーランドはジャストが一矢報いましたが、試合はベルギーの完勝。首位で次のステージへ進みます。"],
                ["ベルギーがニュージーランドを5-1で撃破。トロサール2発、デブライネ、ルカク、サーレマーケルスも得点。", "得失点差でエジプトを上回り、グループG首位通過です。"],
                "#ベルギー代表 #ニュージーランド代表 #トロサール #デブライネ #ワールドカップ",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "比利时五球冲到第一！",
                "特罗萨德双响\n小组G头名晋级",
                ["第28分钟打开局面", "下半场连续扩大比分", "净胜球反超埃及"],
                ["特罗萨德门前完成终结\n比利时掌握主动", "德布劳内和卢卡库也破门\n比利时把净胜球打出来", "新西兰追回一球\n但比利时仍然大胜出线"],
                ["比利时在最后一轮彻底爆发！五比一击败新西兰，凭借净胜球升到小组第一。", "第二十八分钟，特罗萨德打破僵局。第五十分钟，他再次破门，比赛开始向比利时倾斜。", "随后德布劳内、卢卡库和萨勒马克尔斯连续进球，比利时把需要的比分打了出来。", "新西兰由贾斯特追回一球，但无法改变结果。比利时头名进入淘汰赛。"],
                ["比利时5比1击败新西兰。特罗萨德梅开二度，德布劳内、卢卡库和萨勒马克尔斯也有进球。", "比利时凭净胜球升至小组G第一。"],
                "#比利时队 #新西兰队 #特罗萨德 #德布劳内 #世界杯",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Belgium roar to first!",
                "TROSSARD DOUBLE\nBELGIUM TOP GROUP G",
                ["Trossard opened the scoring", "Belgium needed the margin", "Five goals changed the table"],
                ["Trossard struck before halftime\nThen doubled the lead after the break", "De Bruyne and Lukaku added power\nBelgium chased the goal difference", "Just scored for New Zealand\nBut Belgium finished top of Group G"],
                ["Belgium have exploded into first place! A five-one win over New Zealand lifts them above Egypt on goal difference.", "Leandro Trossard opened the scoring in the twenty eighth minute, then struck again five minutes after halftime.", "Kevin De Bruyne, Romelu Lukaku and Alexis Saelemaekers added the goals Belgium needed.", "Elijah Just scored a consolation for New Zealand, but Belgium's statement was complete. Top of Group G, and into the knockouts."],
                ["Belgium beat New Zealand 5-1 and finished top of Group G. Trossard scored twice, with De Bruyne, Lukaku and Saelemaekers also on target.", "A huge goal-difference swing for Belgium."],
                "#Belgium #NewZealand #LeandroTrossard #WorldCup #SoccerAnalysis",
            ),
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 24")
    payload = {
        "date_jst": "2026-06-27",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.sportsnet.ca/fifa-world-cup/article/world-cup-daily-cape-verde-keeps-dreaming/",
            "https://www.oceaniafootball.com/all-whites-eliminated-while-cape-verde-make-historic-progression/",
            "https://www.skysports.com/football/news/12098/13556680/world-cup-2026-senegal-5-0-iraq-ismaila-sarr-iliman-ndiaye-score-as-lions-of-teranga-move-closer-to-knockout-stages",
            "https://www.theguardian.com/football/2026/jun/27/egypt-iran-world-cup-group-g-match-report",
            "https://www.theguardian.com/football/live/2026/jun/27/fifa-world-cup-2026-live-new-zealand-v-belgium-updates-nzl-vs-bel-group-g-match-score-latest",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day24_fixture_verification.json"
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
