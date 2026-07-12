import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day16_four_teams"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

gen.DAY = "DAY 16"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "イスマエル・サイバリ、マテウス・クーニャ、ヴィニシウス・ジュニオール、"
        "アレックス・フリーマン、マティアス・ガラルサ、ミゲル・アルミロンを自然な日本語で読んでください。"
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
        "number": "34",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtyfourth_post_morocco_scotland",
        "score": "MOROCCO 1-0 SCOTLAND",
        "short_score": {"ja": "モロッコ 1-0 スコットランド", "zh": "摩洛哥1比0苏格兰", "en": "Morocco 1-0 Scotland"},
        "hero_name": "ISMAEL SAIBARI",
        "hero_asset": ASSET_DIR / "ismael_saibari.jpg",
        "hero_credit": "Photo: Bryan Berlin / Wikimedia Commons / CC BY-SA",
        "accent": (215, 22, 49),
        "secondary": (0, 132, 80),
        "events": [("1:11", "SAIBARI"), ("HT", "MOROCCO LEAD"), ("2H", "SCOTLAND PUSH"), ("FT", "CLEAN SHEET")],
        "pitch_events": [("FAST START", (0.42, 0.58), (0.70, 0.43), "white"), ("SAIBARI", (0.70, 0.43), (0.95, 0.45), "accent"), ("LOW BLOCK", (0.38, 0.63), (0.18, 0.58), "white")],
        "stats": [("71s", "FAST GOAL"), ("2", "GAMES SCORED"), ("1-0", "CLEAN SHEET"), ("R32", "IN SIGHT")],
        "sources": [
            "Al Jazeera/AFP report: https://www.aljazeera.com/amp/sports/2026/6/20/morocco-beat-scotland-1-0-as-saibari-scores-fastest-world-cup-2026",
            "Guardian match report: https://www.theguardian.com/football/2026/jun/20/scotland-morocco-world-cup-match-report",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/19/scotland-v-morocco-world-cup-2026-live",
            "Ismael Saibari image: https://commons.wikimedia.org/wiki/File:Ismael_Saibari_Morocco_v_Norway_7_June_2026-162_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "開始71秒、モロッコ電撃弾！",
                "cover_text": "サイバリが決めた\n超速ゴールで勝ち切る",
                "titles": ["開始71秒で試合が動く", "なぜ守り切れたのか", "突破へ大きな一勝"],
                "bodies": [
                    "立ち上がりの縦パスから一気に背後へ\nサイバリが冷静に仕留める",
                    "後半はスコットランドが押し返す\nモロッコは中央を閉じて耐え切った",
                    "ブラジル戦に続くサイバリ弾\nモロッコは決勝Tへ大きく前進",
                ],
                "tts_segments": [
                    "開始わずか七十一秒、モロッコが試合を撃ち抜きました！スコットランドを一対ゼロで下し、決勝トーナメントへ大きく前進です。",
                    "主役はイスマエル・サイバリ。立ち上がりから背後を取り、冷静なフィニッシュでモロッコに先制点をもたらしました。",
                    "後半はスコットランドが押し込みます。それでもモロッコは中央を閉じ、最後の局面で体を張ってリードを守ります。",
                    "ブラジル戦に続いてサイバリが得点。速さ、技術、そして勝負強さ。モロッコの勢いは本物です。",
                ],
                "upload_text": (
                    "モロッコ 1-0 スコットランド。\n\n"
                    "開始71秒、イスマエル・サイバリが電撃ゴール。後半はスコットランドの反撃を受けましたが、モロッコが守り切りました。\n"
                    "ブラジル戦に続くサイバリ弾。決勝トーナメント進出へ大きな一勝です。\n\n"
                    "#モロッコ代表 #スコットランド代表 #サイバリ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "开场71秒，摩洛哥闪击！",
                "cover_text": "萨伊巴里一击制胜\n摩洛哥守住三分",
                "titles": ["71秒改变比赛", "摩洛哥怎样守住优势", "出线希望大增"],
                "bodies": [
                    "开场纵向推进打到身后\n萨伊巴里冷静完成射门",
                    "下半场苏格兰持续施压\n摩洛哥收紧中路保护禁区",
                    "连续两场破门\n萨伊巴里成为摩洛哥关键先生",
                ],
                "tts_segments": [
                    "开场仅仅七十一秒，摩洛哥就把比赛点燃了！一比零击败苏格兰，出线形势大幅提升。",
                    "关键人物是伊斯梅尔·萨伊巴里。他利用开局的纵向冲击杀到身后，冷静完成致命一击。",
                    "下半场苏格兰不断压上，但摩洛哥把中路保护得很紧，禁区前沿没有给出太多干净机会。",
                    "继对巴西进球之后，萨伊巴里再次决定比赛。速度、技术和执行力，摩洛哥的状态正在升温。",
                ],
                "upload_text": (
                    "摩洛哥1比0苏格兰。\n\n"
                    "开场71秒，伊斯梅尔·萨伊巴里完成闪击。下半场苏格兰反扑，但摩洛哥守住了关键三分。\n"
                    "连续两场进球，萨伊巴里正在成为摩洛哥的核心故事。\n\n"
                    "#摩洛哥队 #苏格兰队 #萨伊巴里 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "71 seconds, Morocco strike!",
                "cover_text": "SAIBARI WINNER\nMOROCCO HOLD ON",
                "titles": ["The match changed instantly", "How Morocco protected it", "Knockouts now in sight"],
                "bodies": [
                    "A vertical start, one run behind\nSaibari finished the chance",
                    "Scotland pushed after halftime\nMorocco closed the middle",
                    "Saibari scores in back-to-back games\nMorocco are moving with force",
                ],
                "tts_segments": [
                    "Seventy one seconds, and Morocco had already changed the night! A one nil win over Scotland puts them close to the knockout rounds.",
                    "Ismael Saibari was the difference. Morocco went direct early, found the run behind, and Saibari finished with real calm.",
                    "Scotland pushed after halftime, but Morocco protected the middle and defended the box with discipline.",
                    "After scoring against Brazil, Saibari delivers again. Morocco have speed, control, and a serious World Cup pulse.",
                ],
                "upload_text": (
                    "Morocco beat Scotland 1-0.\n\n"
                    "Ismael Saibari scored after just 71 seconds, and Morocco protected the lead through a tense second half.\n"
                    "Back-to-back World Cup goals for Saibari, and Morocco are closing in on the knockouts.\n\n"
                    "#Morocco #Scotland #IsmaelSaibari #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "35",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtyfifth_post_brazil_haiti",
        "score": "BRAZIL 3-0 HAITI",
        "short_score": {"ja": "ブラジル 3-0 ハイチ", "zh": "巴西3比0海地", "en": "Brazil 3-0 Haiti"},
        "hero_name": "MATHEUS CUNHA",
        "hero_asset": ASSET_DIR / "matheus_cunha_cropped.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 220, 39),
        "secondary": (0, 151, 57),
        "events": [("23'", "CUNHA"), ("36'", "CUNHA"), ("45+'", "VINICIUS"), ("FT", "HAITI OUT")],
        "pitch_events": [("VINI SHOT", (0.28, 0.36), (0.72, 0.42), "white"), ("CUNHA", (0.72, 0.42), (0.95, 0.46), "accent"), ("LEFT RUN", (0.35, 0.66), (0.82, 0.48), "accent")],
        "stats": [("2", "CUNHA GOALS"), ("3", "FIRST-HALF GOALS"), ("50", "VINI CAPS"), ("TOP", "GROUP C")],
        "sources": [
            "ESPN/PA report: https://www.espn.com/soccer/report/_/gameId/760444",
            "Guardian match report: https://www.theguardian.com/football/2026/jun/20/brazil-haiti-world-cup-match-report",
            "AP report: https://apnews.com/article/world-cup-brazil-haiti-score-273a340acf4031717f1a0332b369f55b",
            "Matheus Cunha image: https://commons.wikimedia.org/wiki/File:Brasil_vs_Egito.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ブラジル、前半だけで3発！",
                "cover_text": "クーニャ2発\nヴィニシウスも決めた",
                "titles": ["23分、こぼれ球を逃さない", "36分、左から一気に刺す", "ブラジルが首位へ浮上"],
                "bodies": [
                    "ヴィニシウスの仕掛けからGKが弾く\nクーニャが詰めて先制",
                    "奪ってから素早く左へ展開\nクーニャが強烈に仕上げる",
                    "前半だけで3-0\nハイチは大会敗退が決定",
                ],
                "tts_segments": [
                    "ブラジルがついに火を噴きました！ハイチに三対ゼロ、前半だけで試合を決め切る快勝です。",
                    "二十三分、ヴィニシウス・ジュニオールのシュートからこぼれたボールを、マテウス・クーニャが逃さず押し込みます。",
                    "さらに三十六分、奪ってから左へ速く展開。クーニャが一撃で仕留め、ブラジルのリズムを完全に作りました。",
                    "そして前半アディショナルタイムにはヴィニシウスもゴール。ブラジルはグループC首位へ浮上し、ハイチは大会敗退です。",
                ],
                "upload_text": (
                    "ブラジル 3-0 ハイチ。\n\n"
                    "マテウス・クーニャが前半に2ゴール。ヴィニシウス・ジュニオールも決め、ブラジルがグループC首位へ浮上しました。\n"
                    "ハイチはこの敗戦で大会敗退が決定です。\n\n"
                    "#ブラジル代表 #ハイチ代表 #マテウスクーニャ #ヴィニシウス #ワールドカップ #W杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "巴西上半场三球爆发！",
                "cover_text": "库尼亚梅开二度\n维尼修斯也破门",
                "titles": ["第23分钟补射破门", "第36分钟左路打穿", "巴西升至小组第一"],
                "bodies": [
                    "维尼修斯制造门将脱手\n库尼亚跟进完成第一击",
                    "中场断球后快速转到左路\n库尼亚一脚射门扩大优势",
                    "上半场三球领先\n海地确定无缘出线",
                ],
                "tts_segments": [
                    "巴西终于打出爆发力！三比零击败海地，上半场就把比赛基本杀死。",
                    "第二十三分钟，维尼修斯的射门造成门将脱手，马特乌斯·库尼亚跟进补射破门。",
                    "第三十六分钟，巴西从中场抢断后快速转到左路，库尼亚一脚完成第二个进球。",
                    "补时阶段维尼修斯也完成破门。巴西升到C组榜首，海地则确定被淘汰。",
                ],
                "upload_text": (
                    "巴西3比0海地。\n\n"
                    "马特乌斯·库尼亚上半场梅开二度，维尼修斯也在补时阶段破门。巴西升至C组榜首。\n"
                    "海地则在这场失利后确定出局。\n\n"
                    "#巴西队 #海地队 #库尼亚 #维尼修斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Brazil finally explode!",
                "cover_text": "CUNHA BRACE\nVINICIUS STRIKES",
                "titles": ["Cunha cleaned up the rebound", "Brazil attacked fast after winning it", "Top of Group C"],
                "bodies": [
                    "Vinicius forced the save\nCunha reacted first",
                    "A quick regain, a left-side release\nCunha finished the move",
                    "Three first-half goals\nBrazil move top, Haiti are out",
                ],
                "tts_segments": [
                    "Brazil finally exploded! A three nil win over Haiti, and all the damage was done before halftime.",
                    "In the twenty third minute, Vinicius Junior forced the goalkeeper to parry, and Matheus Cunha reacted first for the opener.",
                    "Then Brazil won it in midfield, attacked the left side, and Cunha smashed in his second. That was the rhythm Brazil needed.",
                    "Vinicius added the third in first half stoppage time. Brazil move top of Group C, while Haiti are eliminated.",
                ],
                "upload_text": (
                    "Brazil beat Haiti 3-0.\n\n"
                    "Matheus Cunha scored twice in the first half, and Vinicius Junior added the third before halftime.\n"
                    "Brazil move top of Group C, while Haiti are eliminated.\n\n"
                    "#Brazil #Haiti #MatheusCunha #ViniciusJunior #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "36",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtysixth_post_usa_australia",
        "score": "USA 2-0 AUSTRALIA",
        "short_score": {"ja": "アメリカ 2-0 オーストラリア", "zh": "美国2比0澳大利亚", "en": "USA 2-0 Australia"},
        "hero_name": "ALEX FREEMAN",
        "hero_asset": ASSET_DIR / "alex_freeman.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (40, 99, 235),
        "secondary": (226, 32, 44),
        "events": [("11'", "BALOGUN FORCES OG"), ("43'", "FREEMAN"), ("FT", "USA THROUGH"), ("GROUP", "USA WIN D")],
        "pitch_events": [("BALOGUN CROSS", (0.20, 0.66), (0.86, 0.52), "white"), ("FREEMAN HEADER", (0.70, 0.36), (0.95, 0.47), "accent"), ("SET PLAY", (0.78, 0.24), (0.72, 0.36), "white")],
        "stats": [("11'", "OWN GOAL"), ("43'", "FREEMAN"), ("6", "POINTS"), ("R32", "QUALIFIED")],
        "sources": [
            "U.S. Soccer match recap: https://www.ussoccer.com/stories/2026/06/usmnt/match-recap-highlights-vs-australia-world-cup-knockout-advance",
            "Al Jazeera/Reuters report: https://www.aljazeera.com/sports/2026/6/19/usa-beat-australia-2-0-to-book-knockout-spot-at-world",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/19/usa-v-australia-world-cup-2026-live",
            "Alex Freeman image: https://commons.wikimedia.org/wiki/File:Alex_Freeman_USMNT_v_Belgium_Mar_28_2026-59_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "アメリカ、2連勝で突破決定！",
                "cover_text": "フリーマンが決めた\n開催国がグループ首位",
                "titles": ["11分、バログンが崩す", "43分、フリーマンが頭で決める", "開催国が早くも突破"],
                "bodies": [
                    "左からの突破と折り返し\n相手オウンゴールを誘発",
                    "セットプレーのこぼれを逃さない\nフリーマンがW杯初ゴール",
                    "2試合で勝ち点6\nアメリカがラウンド32進出",
                ],
                "tts_segments": [
                    "アメリカ、二連勝で決勝トーナメント進出です！オーストラリアを二対ゼロ、開催国がグループDをつかみにいきました。",
                    "十一分、フォラリン・バログンが左から一気に突破。折り返しが相手オウンゴールを誘い、アメリカが先制します。",
                    "四十三分にはセットプレーの流れからアレックス・フリーマン。頭で押し込み、ワールドカップ初ゴールです。",
                    "二試合で勝ち点六。プリシッチ不在でも勝ち切ったアメリカ。勢いと層の厚さを見せる大きな勝利です。",
                ],
                "upload_text": (
                    "アメリカ 2-0 オーストラリア。\n\n"
                    "11分にバログンがオウンゴールを誘発し、43分にはアレックス・フリーマンがヘディングで追加点。\n"
                    "アメリカは2連勝でラウンド32進出を決めました。\n\n"
                    "#アメリカ代表 #オーストラリア代表 #アレックスフリーマン #バログン #ワールドカップ #W杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "美国两连胜，提前出线！",
                "cover_text": "弗里曼头球破门\n东道主锁定晋级",
                "titles": ["第11分钟制造乌龙", "第43分钟头球扩大比分", "美国进入32强"],
                "bodies": [
                    "巴洛贡左路突破传中\n澳大利亚后卫自摆乌龙",
                    "定位球二点机会出现\n弗里曼近距离头球破门",
                    "两战六分\n美国提前进入淘汰赛",
                ],
                "tts_segments": [
                    "美国两连胜，提前拿到淘汰赛席位！二比零击败澳大利亚，东道主继续升温。",
                    "第十一分钟，巴洛贡从左路强行突破，横传造成澳大利亚后卫自摆乌龙。",
                    "第四十三分钟，定位球制造混乱，亚历克斯·弗里曼抓住二点机会，近距离头球破门。",
                    "两场比赛拿到六分，即使普利西奇缺席，美国依然赢得很有说服力。",
                ],
                "upload_text": (
                    "美国2比0澳大利亚。\n\n"
                    "巴洛贡第11分钟制造乌龙，亚历克斯·弗里曼第43分钟头球破门。\n"
                    "美国队两战全胜，提前晋级32强。\n\n"
                    "#美国队 #澳大利亚队 #亚历克斯弗里曼 #巴洛贡 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "USA are through!",
                "cover_text": "FREEMAN SCORES\nHOSTS WIN GROUP D",
                "titles": ["Balogun forced the opener", "Freeman finished the set piece", "Two wins, knockout ticket"],
                "bodies": [
                    "Balogun attacked the left channel\nHis cross forced the own goal",
                    "A loose ball dropped in the six\nFreeman headed it home",
                    "Six points from two games\nThe hosts are into the Round of 32",
                ],
                "tts_segments": [
                    "The United States are through! A two nil win over Australia gives the cohosts six points from two games.",
                    "In the eleventh minute, Folarin Balogun attacked the left channel and forced the own goal that opened the match.",
                    "Then in the forty third, Alex Freeman reacted inside the six-yard box and headed in his first World Cup goal.",
                    "No Pulisic, no problem on this night. The USA showed depth, control, and a knockout-round statement.",
                ],
                "upload_text": (
                    "USA beat Australia 2-0.\n\n"
                    "Folarin Balogun forced an own goal in the 11th minute, and Alex Freeman headed in the second before halftime.\n"
                    "The cohosts are into the Round of 32 with six points from two games.\n\n"
                    "#USMNT #Australia #AlexFreeman #FolarinBalogun #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "number": "37",
        "out_dir": ROOT / "outputs" / "worldcup_iq_thirtyseventh_post_turkiye_paraguay",
        "score": "TURKIYE 0-1 PARAGUAY",
        "short_score": {"ja": "トルコ 0-1 パラグアイ", "zh": "土耳其0比1巴拉圭", "en": "Turkiye 0-1 Paraguay"},
        "hero_name": "MATIAS GALARZA",
        "hero_asset": ASSET_DIR / "matias_galarza.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (220, 22, 44),
        "secondary": (20, 36, 104),
        "events": [("65s", "GALARZA"), ("1H", "ALMIRON RED"), ("32", "TURKIYE SHOTS"), ("FT", "TURKIYE OUT")],
        "pitch_events": [("25M ROCKET", (0.44, 0.49), (0.95, 0.48), "accent"), ("10-MAN BLOCK", (0.52, 0.64), (0.18, 0.54), "white"), ("TURKIYE PRESS", (0.30, 0.38), (0.74, 0.44), "white")],
        "stats": [("65s", "FASTEST GOAL"), ("10", "MEN HELD"), ("32", "TUR SHOTS"), ("OUT", "TURKIYE")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/20/fifa-world-cup-2026-live-turkey-v-paraguay-updates-tur-vs-par-group-d-match-score-latest",
            "Al Jazeera/AFP report: https://www.aljazeera.com/sports/2026/6/20/turkiye-knocked-out-of-world-cup-2026-after-1-0-defeat-to-10-man-paraguay",
            "AP via Fox 13 Seattle: https://www.fox13seattle.com/sports/paraguay-beat-turkey-1-0-us-wins-group-world-cup",
            "Matias Galarza image: https://commons.wikimedia.org/wiki/File:Mat%C3%ADas_Galarza_-_Brasileir%C3%A3o_S%C3%A9rie_A-_Bragantino_4_x_2_Coritiba_-_52150854647_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "65秒弾、トルコを沈めた！",
                "cover_text": "ガラルサの一撃\nトルコは無念の敗退",
                "titles": ["65秒、遠目から低く突き刺す", "10人パラグアイが耐える", "トルコは32本でも届かず"],
                "bodies": [
                    "開始直後にガラルサが強烈ミドル\nこの一撃が最後まで重くのしかかる",
                    "アルミロン退場で数的不利\nそれでも中央を固めて跳ね返した",
                    "トルコは支配し、撃ち続けた\nしかしゴールだけが遠かった",
                ],
                "tts_segments": [
                    "開始六十五秒の一撃が、トルコの夢を砕きました！パラグアイが一対ゼロで勝利し、トルコは大会敗退です。",
                    "マティアス・ガラルサが二十五メートル付近から低く鋭いミドル。これがこの試合唯一のゴールになります。",
                    "その後、ミゲル・アルミロンの退場でパラグアイは十人に。それでも中央を固め、トルコの猛攻を受け止め続けました。",
                    "トルコは三十二本のシュートを放ちながら無得点。内容だけでは勝てない。それを突きつける、あまりにも重い一戦でした。",
                ],
                "upload_text": (
                    "トルコ 0-1 パラグアイ。\n\n"
                    "開始65秒、マティアス・ガラルサの強烈ミドルが決勝点。パラグアイは退場者を出しながらも守り切りました。\n"
                    "トルコは32本のシュートを放ちながら無得点。無念のグループステージ敗退です。\n\n"
                    "#トルコ代表 #パラグアイ代表 #ガラルサ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "65秒破门，土耳其出局！",
                "cover_text": "加拉尔萨一脚定胜负\n巴拉圭十人守住",
                "titles": ["65秒远射破门", "十人巴拉圭死守", "土耳其32脚射门无果"],
                "bodies": [
                    "开场后加拉尔萨远距离低射\n这一球决定整场比赛",
                    "阿尔米隆被罚下后\n巴拉圭用低位防守撑到终场",
                    "土耳其控球和射门占优\n但始终无法完成最后一击",
                ],
                "tts_segments": [
                    "开场六十五秒的一脚远射，直接击碎了土耳其的世界杯希望！巴拉圭一比零取胜。",
                    "马蒂亚斯·加拉尔萨在二十五米外起脚，低平球直钻球门，这也是全场唯一进球。",
                    "之后米格尔·阿尔米隆被罚下，巴拉圭少打一人，但他们收缩中路，用防守硬撑到最后。",
                    "土耳其全场三十二脚射门，却没有进球。控球和压制不等于胜利，这场比赛太残酷了。",
                ],
                "upload_text": (
                    "土耳其0比1巴拉圭。\n\n"
                    "开场65秒，马蒂亚斯·加拉尔萨远射破门。巴拉圭在少打一人的情况下守住胜果。\n"
                    "土耳其全场32脚射门仍然无果，遗憾小组出局。\n\n"
                    "#土耳其队 #巴拉圭队 #加拉尔萨 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "65 seconds changed everything!",
                "cover_text": "GALARZA ROCKET\nTURKIYE ELIMINATED",
                "titles": ["The fastest strike of the tournament", "Ten-man Paraguay survived", "32 shots, no goal"],
                "bodies": [
                    "Galarza hit a low rocket early\nThe match never escaped that moment",
                    "Almiron was sent off\nParaguay still protected the box",
                    "Turkiye dominated the volume\nBut could not find the finish",
                ],
                "tts_segments": [
                    "Sixty five seconds changed everything! Paraguay beat Turkiye one nil, and Turkiye are out of the World Cup.",
                    "Matias Galarza struck from distance with a low rocket. One early moment, one massive goal.",
                    "Miguel Almiron was sent off before halftime, but ten-man Paraguay defended the box with absolute commitment.",
                    "Turkiye finished with thirty two shots and no goal. Pressure, possession, and pain, but not the finish they needed.",
                ],
                "upload_text": (
                    "Turkiye 0-1 Paraguay.\n\n"
                    "Matias Galarza scored after just 65 seconds, and ten-man Paraguay held on for a huge win.\n"
                    "Turkiye had 32 shots but could not score, and their World Cup campaign is over.\n\n"
                    "#Turkiye #Paraguay #MatiasGalarza #WorldCup #SoccerAnalysis"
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
