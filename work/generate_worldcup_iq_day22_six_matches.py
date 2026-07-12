import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day22_six_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "BOSNIA AND HERZEGOVINA v QATAR",
    "SWITZERLAND v CANADA",
    "MOROCCO v HAITI",
    "SCOTLAND v BRAZIL",
    "CZECHIA v MEXICO",
    "SOUTH AFRICA v KOREA REPUBLIC",
}

gen.DAY = "DAY 22"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名は自然な日本語で明瞭に読んでください。ケリム・アライベゴビッチ、ルーベン・バルガス、"
        "ジョアン・マンザンビ、アクラフ・ハキミ、イスマエル・サイバリ、ヴィニシウス・ジュニオール、"
        "マテウス・クーニャ、マテオ・チャベス、フリアン・キニョネス、アルバロ・フィダルゴ、タペロ・マセコ。"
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
        "fixture": "BOSNIA AND HERZEGOVINA v QATAR",
        "number": "57",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftyseventh_post_bosnia_qatar",
        "score": "BOSNIA 3-1 QATAR",
        "short_score": {"ja": "ボスニア 3-1 カタール", "zh": "波黑3比1卡塔尔", "en": "Bosnia 3-1 Qatar"},
        "hero_name": "KERIM ALAJBEGOVIC",
        "hero_asset": None,
        "fallback_icon": ASSET_DIR / "bosnia_flag_icon.png",
        "accent": (255, 213, 65),
        "secondary": (26, 88, 210),
        "events": [("29'", "ALAJBEGOVIC"), ("34'", "OWN GOAL"), ("42'", "AL HAYDOS"), ("77'", "MAHMIC")],
        "pitch_events": [("29' LEFT FOOT", (0.30, 0.50), (0.94, 0.47), "accent"), ("QATAR REPLY", (0.76, 0.60), (0.94, 0.50), "white"), ("MAHMIC", (0.42, 0.64), (0.94, 0.48), "accent")],
        "stats": [("3-1", "FINAL"), ("29'", "FIRST GOAL"), ("77'", "MAHMIC"), ("HOPE", "BOSNIA")],
        "sources": [
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760462",
            "Olympics live scores: https://www.olympics.com/en/news/fifa-world-cup-2026-every-match-result-wednesday-24-june-live-scores",
            "FOX goal clip: https://www.foxsports.com/watch/fmc-xmb907kavu2piczn",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ボスニア、希望をつなぐ3発！",
                "cover_text": "アライベゴビッチ先制\nカタールを撃破",
                "titles": ["29分、左足で試合を動かす", "カタールもすぐ反撃", "最後はマフミッチで決着"],
                "bodies": ["アライベゴビッチが鮮烈先制\n5分後にはオウンゴールで2点差", "アル・ハイドスが1点返す\n前半だけで試合は大きく動く", "77分にマフミッチが3点目\nボスニアが突破へ望みを残す"],
                "tts_segments": [
                    "ボスニア、三発で希望をつなぎました！カタールを三対一で下し、ノックアウトステージへ望みを残します。",
                    "二十九分、ケリム・アライベゴビッチが左足で先制。さらにオウンゴールも誘い、前半から大きな流れを作りました。",
                    "カタールも四十二分にアル・ハイドスが一点を返し、試合を簡単には終わらせません。",
                    "それでも七十七分、エルミン・マフミッチが決めて三対一。ボスニアは最後まで戦い抜き、可能性を自分たちで残しました。",
                ],
                "upload_text": (
                    "ボスニア・ヘルツェゴビナ 3-1 カタール\n\n"
                    "アライベゴビッチの先制点、オウンゴール、マフミッチの追加点でボスニアが勝利。\n"
                    "カタールは敗退、ボスニアは突破への望みを残しました。\n\n"
                    "#ボスニア代表 #カタール代表 #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "波黑3球保住希望",
                "cover_text": "阿莱贝戈维奇破门\n波黑击败卡塔尔",
                "titles": ["第29分钟打开局面", "卡塔尔没有放弃", "马赫米奇锁定胜局"],
                "bodies": ["阿莱贝戈维奇左脚破门\n随后制造两球领先", "海多斯追回一球\n比赛仍然有悬念", "第77分钟马赫米奇进球\n波黑保住晋级希望"],
                "tts_segments": [
                    "波黑用三粒进球保住希望！三比一击败卡塔尔，继续冲击淘汰赛。",
                    "第29分钟，阿莱贝戈维奇左脚破门。随后波黑又利用对手乌龙，把优势扩大。",
                    "卡塔尔在第42分钟由海多斯扳回一球，让比赛重新紧张起来。",
                    "但第77分钟，马赫米奇打进第三球。波黑赢下关键战，把希望留到了最后。",
                ],
                "upload_text": (
                    "波黑3比1击败卡塔尔。\n\n"
                    "阿莱贝戈维奇先拔头筹，马赫米奇锁定胜局。卡塔尔出局，波黑保留晋级希望。\n\n"
                    "#波黑队 #卡塔尔队 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Bosnia keep hope alive!",
                "cover_text": "BOSNIA 3-1 QATAR\nKNOCKOUT HOPE",
                "titles": ["29' Alajbegovic opens it", "Qatar made it tense", "Mahmic sealed the win"],
                "bodies": ["A left-footed opener set the tone\nBosnia doubled it five minutes later", "Al Haydos pulled one back\nQatar refused to fold", "Mahmic made it 3-1\nBosnia stay alive in the race"],
                "tts_segments": [
                    "Bosnia keep their World Cup hopes alive! A three one win over Qatar gives them a real chance of moving on.",
                    "Kerim Alajbegovic opened the scoring in the 29th minute, and Bosnia doubled the lead five minutes later through an own goal.",
                    "Qatar hit back through Al Haydos before halftime, making the second half tense.",
                    "But Ermin Mahmic finished it in the 77th minute. Qatar are out, and Bosnia still have something to fight for.",
                ],
                "upload_text": (
                    "Bosnia and Herzegovina 3-1 Qatar.\n\n"
                    "Kerim Alajbegovic opened the scoring, Qatar hit back through Al Haydos, and Ermin Mahmic sealed the win. Bosnia keep their knockout hopes alive.\n\n"
                    "#Bosnia #Qatar #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "SWITZERLAND v CANADA",
        "number": "58",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftyeighth_post_switzerland_canada",
        "score": "SWITZERLAND 2-1 CANADA",
        "short_score": {"ja": "スイス 2-1 カナダ", "zh": "瑞士2比1加拿大", "en": "Switzerland 2-1 Canada"},
        "hero_name": "RUBEN VARGAS",
        "hero_asset": ASSET_DIR / "ruben_vargas_sfv_2019.jpg",
        "hero_credit": "Photo: Swiss Football Association / Wikimedia Commons",
        "accent": (238, 58, 68),
        "secondary": (255, 255, 255),
        "events": [("46'", "VARGAS"), ("57'", "MANZAMBI"), ("76'", "P. DAVID"), ("1st", "SWISS TOP")],
        "pitch_events": [("VARGAS", (0.28, 0.48), (0.94, 0.47), "accent"), ("MANZAMBI", (0.38, 0.62), (0.94, 0.50), "white"), ("CANADA VOLLEY", (0.76, 0.34), (0.94, 0.50), "accent")],
        "stats": [("2-1", "FINAL"), ("7", "SUI POINTS"), ("1st", "GROUP B"), ("R32", "BOTH IN")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/live/2026/jun/24/switzerland-v-canada-world-cup-2026-live",
            "TNT Sports timeline: https://www.tntsports.co.uk/football/world-cup/2026/live-switzerland-canada_mtc1579423/live.shtml",
            "ESPN final score: https://www.espn.com/soccer/match/_/gameId/760463/canada-switzerland",
            "Ruben Vargas image: https://commons.wikimedia.org/wiki/File:Ruben_Vargas_SFV_2019.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "スイス、開催国カナダを撃破！",
                "cover_text": "後半開始から一気に2発\nグループB首位突破",
                "titles": ["46分、バルガスが先制", "57分、マンザンビが追加点", "カナダも意地の一撃"],
                "bodies": ["後半開始39秒で試合が動く\nスイスが一気に主導権", "交代策も刺さって2点目\nグループ首位が見える展開", "プロミス・デイヴィッドが反撃\nそれでも届かず2-1"],
                "tts_segments": [
                    "スイス、開催国カナダを二対一で撃破です！グループB首位で決勝トーナメントへ進みます。",
                    "後半開始直後、ルーベン・バルガスが先制。わずか三十九秒で、試合の空気を一気にスイスへ引き寄せました。",
                    "五十七分にはジョアン・マンザンビが追加点。スイスの修正と交代策が、きれいに結果へつながります。",
                    "カナダもプロミス・デイヴィッドのボレーで反撃しましたが、同点までは届かず。それでも史上初のノックアウト進出は大きな一歩です。",
                ],
                "upload_text": (
                    "スイス 2-1 カナダ\n\n"
                    "後半開始直後にバルガスが先制、57分にマンザンビが追加点。カナダもプロミス・デイヴィッドのボレーで反撃しましたが届かず。\n"
                    "スイスはグループB首位、カナダも史上初の決勝トーナメントへ進みます。\n\n"
                    "#スイス代表 #カナダ代表 #バルガス #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "瑞士击败东道主加拿大",
                "cover_text": "下半场开局两球\n瑞士小组第一",
                "titles": ["第46分钟巴尔加斯破门", "曼赞比扩大比分", "加拿大最后反击"],
                "bodies": ["下半场刚开始就进球\n瑞士立刻掌握主动", "第57分钟再进一球\n小组第一逐渐清晰", "普罗米斯 戴维凌空破门\n但加拿大没能追平"],
                "tts_segments": [
                    "瑞士二比一击败东道主加拿大，以B组第一进入淘汰赛。",
                    "下半场刚开始，巴尔加斯就打进第一球，瑞士立刻掌控比赛。",
                    "第57分钟，曼赞比再进一球，把优势扩大到两球。",
                    "加拿大随后由普罗米斯 戴维凌空破门，但没能追平。不过加拿大队史首次进入淘汰赛，依然值得祝贺。",
                ],
                "upload_text": (
                    "瑞士2比1击败加拿大。\n\n"
                    "巴尔加斯和曼赞比连续破门，加拿大由普罗米斯 戴维追回一球。瑞士小组第一，加拿大也队史首次进入淘汰赛。\n\n"
                    "#瑞士队 #加拿大队 #巴尔加斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Switzerland top Group B!",
                "cover_text": "VARGAS STARTS IT\nSWISS BEAT CANADA",
                "titles": ["46' Vargas strikes", "Manzambi doubles it", "Canada fought back"],
                "bodies": ["A goal seconds after halftime\nSwitzerland changed the rhythm", "The second goal gave control\nGroup B top spot was in reach", "Promise David volleyed Canada back\nBut the equaliser never came"],
                "tts_segments": [
                    "Switzerland top Group B! A two one win over co-hosts Canada gives the Swiss the top spot.",
                    "Ruben Vargas scored just seconds after halftime, changing the rhythm immediately.",
                    "Johan Manzambi added the second in the 57th minute, and Switzerland had the group in their hands.",
                    "Promise David pulled one back with a superb volley, but Canada could not find the equaliser. Still, their first knockout appearance is historic.",
                ],
                "upload_text": (
                    "Switzerland 2-1 Canada.\n\n"
                    "Ruben Vargas and Johan Manzambi scored for Switzerland before Promise David pulled one back. Switzerland top Group B, while Canada still make history with their first knockout appearance.\n\n"
                    "#Switzerland #Canada #RubenVargas #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "MOROCCO v HAITI",
        "number": "59",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftyninth_post_morocco_haiti",
        "score": "MOROCCO 4-2 HAITI",
        "short_score": {"ja": "モロッコ 4-2 ハイチ", "zh": "摩洛哥4比2海地", "en": "Morocco 4-2 Haiti"},
        "hero_name": "ISMAEL SAIBARI",
        "hero_asset": ASSET_DIR / "ismael_saibari.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (210, 22, 44),
        "secondary": (36, 172, 84),
        "events": [("10'", "HAITI"), ("39'", "HAKIMI"), ("45+1'", "SAIBARI"), ("78'", "RAHIMI")],
        "pitch_events": [("HAITI SHOCK", (0.76, 0.34), (0.94, 0.50), "white"), ("HAKIMI", (0.30, 0.45), (0.94, 0.48), "accent"), ("SAIBARI", (0.42, 0.62), (0.94, 0.50), "accent")],
        "stats": [("4-2", "FINAL"), ("22", "MOR SHOTS"), ("3", "SAIBARI G"), ("R32", "MOROCCO")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/live/2026/jun/24/morocco-v-haiti-world-cup-2026-live",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760464",
            "The Analyst stats: https://theanalyst.com/articles/morocco-vs-haiti-stats-world-cup-2026",
            "Ismael Saibari image: https://commons.wikimedia.org/wiki/File:Ismael_Saibari.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "モロッコ、2度追いついて逆転！",
                "cover_text": "サイバリ3戦連発\n4-2で決勝Tへ",
                "titles": ["ハイチが2度リード", "ハキミとサイバリで追いつく", "後半の交代策で突き放す"],
                "bodies": ["ボノのオウンゴールとイシドール\nハイチが歴史的な2得点", "ハキミが反撃の起点\nサイバリは3試合連続ゴール", "ラヒミ、ヤシンが終盤弾\nモロッコが32強へ"],
                "tts_segments": [
                    "モロッコ、二度追いついて最後は突き放しました！ハイチを四対二で下し、決勝トーナメント進出です。",
                    "ハイチはボノのオウンゴール、そしてウィルソン・イシドールの強烈な一撃で、二度リードを奪ります。",
                    "それでもモロッコは崩れません。アクラフ・ハキミが反撃を作り、イスマエル・サイバリは三試合連続ゴールです。",
                    "終盤はラヒミとヤシンの交代組が決めて四対二。ハイチも誇りを見せましたが、モロッコがしっかり32強へ進みました。",
                ],
                "upload_text": (
                    "モロッコ 4-2 ハイチ\n\n"
                    "ハイチが2度リードする熱戦。モロッコはハキミ、サイバリ、ラヒミ、ヤシンのゴールで逆転勝利しました。\n"
                    "サイバリは3試合連続ゴール、モロッコは決勝トーナメント進出です。\n\n"
                    "#モロッコ代表 #ハイチ代表 #サイバリ #ハキミ #ワールドカップ #W杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "摩洛哥两次落后仍逆转",
                "cover_text": "赛巴里连续3场破门\n摩洛哥4比2晋级",
                "titles": ["海地两次领先", "哈基米和赛巴里追平", "替补球员终结比赛"],
                "bodies": ["乌龙球和伊西多尔进球\n海地踢出尊严", "哈基米带动反击\n赛巴里连续三场进球", "拉希米和亚辛最后破门\n摩洛哥进入32强"],
                "tts_segments": [
                    "摩洛哥两次落后，但最后完成逆转！四比二击败海地，进入淘汰赛。",
                    "海地先靠乌龙球领先，之后伊西多尔打进精彩远射，两次把摩洛哥逼到身后。",
                    "但摩洛哥没有慌。哈基米打进关键球，赛巴里也连续第三场世界杯破门。",
                    "比赛最后阶段，拉希米和亚辛替补登场后进球。摩洛哥晋级，海地也留下了值得尊重的比赛。",
                ],
                "upload_text": (
                    "摩洛哥4比2击败海地。\n\n"
                    "海地两次领先，摩洛哥依靠哈基米、赛巴里、拉希米和亚辛完成逆转。赛巴里连续三场进球，摩洛哥进入淘汰赛。\n\n"
                    "#摩洛哥队 #海地队 #赛巴里 #哈基米 #世界杯"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Morocco come back twice!",
                "cover_text": "SAIBARI SCORES AGAIN\nMOROCCO ADVANCE",
                "titles": ["Haiti led twice", "Hakimi and Saibari responded", "The bench finished it"],
                "bodies": ["Haiti made history with two goals\nAnd pushed Morocco hard", "Hakimi sparked the comeback\nSaibari scored in every group game", "Rahimi and Yassine sealed it late\nMorocco move into the knockouts"],
                "tts_segments": [
                    "Morocco came back twice and then pulled away! A four two win over Haiti sends them into the knockouts.",
                    "Haiti led through an own goal and then a brilliant Wilson Isidor strike, showing real pride in their final match.",
                    "But Morocco answered through Achraf Hakimi, and Ismael Saibari scored for the third group game in a row.",
                    "Late goals from Soufiane Rahimi and Gessime Yassine sealed it. Morocco advance, while Haiti leave with a story of fight.",
                ],
                "upload_text": (
                    "Morocco 4-2 Haiti.\n\n"
                    "Haiti led twice, but Morocco came back through Achraf Hakimi and Ismael Saibari before Soufiane Rahimi and Gessime Yassine sealed it late.\n"
                    "Morocco are into the knockouts.\n\n"
                    "#Morocco #Haiti #IsmaelSaibari #Hakimi #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "SCOTLAND v BRAZIL",
        "number": "60",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtieth_post_scotland_brazil",
        "score": "SCOTLAND 0-3 BRAZIL",
        "short_score": {"ja": "スコットランド 0-3 ブラジル", "zh": "苏格兰0比3巴西", "en": "Scotland 0-3 Brazil"},
        "hero_name": "VINICIUS JUNIOR",
        "hero_asset": ASSET_DIR / "vinicius_junior.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (255, 213, 65),
        "secondary": (36, 172, 84),
        "events": [("7'", "VINICIUS"), ("45+3'", "VINICIUS"), ("60'", "CUNHA"), ("1st", "BRAZIL")],
        "pitch_events": [("EARLY PRESS", (0.22, 0.48), (0.88, 0.45), "white"), ("VINI", (0.88, 0.45), (0.94, 0.48), "accent"), ("CUNHA", (0.40, 0.60), (0.94, 0.50), "accent")],
        "stats": [("3-0", "FINAL"), ("2", "VINI"), ("5", "G+A"), ("1st", "GROUP C")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/scotland-brazil-match-report-highlights",
            "Al Jazeera live report: https://www.aljazeera.com/sports/liveblog/2026/6/24/scotland-vs-brazil-live-world-cup-2026",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760465",
            "Vinicius Junior image: https://commons.wikimedia.org/wiki/File:Vinicius_Junior_2018.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ヴィニシウス2発！ブラジル首位突破！",
                "cover_text": "7分で先制、前半ATも一撃\n3-0で完勝",
                "titles": ["7分、ミスを逃さない", "前半終了間際に2点目", "クーニャで完全決着"],
                "bodies": ["スコットランドの隙を突く\nヴィニシウスが先制", "前半ATに再び決める\nゴール関与5で主役級", "60分にマテウス・クーニャ\nブラジルがグループC首位"],
                "tts_segments": [
                    "ヴィニシウス、二発です！ブラジルがスコットランドを三対ゼロで下し、グループC首位突破を決めました。",
                    "開始七分、相手のミスを逃さず先制。さらに前半アディショナルタイムにも決め、ブラジルが一気に試合を握ります。",
                    "六十分にはマテウス・クーニャが三点目。ネイマールも終盤に復帰し、ブラジルの空気は一段上がりました。",
                    "ヴィニシウスは今大会ゴール関与五。得点王争い、そしてブラジルの中心として、存在感が一気に増しています。",
                ],
                "upload_text": (
                    "スコットランド 0-3 ブラジル\n\n"
                    "ヴィニシウス・ジュニオールが2ゴール、マテウス・クーニャも決めてブラジルが完勝。\n"
                    "ブラジルはグループC首位突破、ヴィニシウスは得点王争いにも本格参戦です。\n\n"
                    "#ブラジル代表 #スコットランド代表 #ヴィニシウス #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "维尼修斯梅开二度",
                "cover_text": "巴西3比0完胜\n小组第一晋级",
                "titles": ["第7分钟抓住失误", "半场结束前再进一球", "库尼亚锁定胜局"],
                "bodies": ["苏格兰后防失误\n维尼修斯迅速惩罚", "补时阶段完成双响\n巴西牢牢掌控比赛", "第60分钟库尼亚破门\n巴西拿下C组第一"],
                "tts_segments": [
                    "维尼修斯完成梅开二度！巴西三比零击败苏格兰，以C组第一晋级。",
                    "第七分钟，维尼修斯抓住对手失误率先进球。半场补时阶段，他又打进第二球。",
                    "第60分钟，马特乌斯 库尼亚再进一球，比赛基本失去悬念。",
                    "维尼修斯本届比赛已经有五次进球参与。巴西的进攻核心，正在变得越来越清楚。",
                ],
                "upload_text": (
                    "苏格兰0比3巴西。\n\n"
                    "维尼修斯梅开二度，马特乌斯 库尼亚也取得进球。巴西小组第一晋级，维尼修斯进入金靴竞争。\n\n"
                    "#巴西队 #苏格兰队 #维尼修斯 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Vini Jr sends Brazil top!",
                "cover_text": "VINICIUS BRACE\nBRAZIL WIN GROUP C",
                "titles": ["7' mistake punished", "Another before halftime", "Cunha finished it"],
                "bodies": ["Scotland gave him the opening\nVinicius punished it fast", "A second in first-half stoppage time\nBrazil took full control", "Matheus Cunha made it three\nBrazil finish top of Group C"],
                "tts_segments": [
                    "Vinicius Junior scores twice and Brazil win Group C! A three nil victory over Scotland puts Brazil into the knockouts as group winners.",
                    "The first came in the seventh minute, when Vinicius punished a defensive mistake with ruthless speed.",
                    "He struck again in first-half stoppage time, then Matheus Cunha added the third on the hour.",
                    "Brazil look controlled, and Vinicius now has five goal involvements. The Golden Boot race has another serious name.",
                ],
                "upload_text": (
                    "Scotland 0-3 Brazil.\n\n"
                    "Vinicius Junior scored twice and Matheus Cunha added the third as Brazil won Group C. Vini is now firmly in the Golden Boot conversation.\n\n"
                    "#Brazil #Scotland #ViniciusJunior #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "CZECHIA v MEXICO",
        "number": "61",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtyfirst_post_czechia_mexico",
        "score": "CZECHIA 0-3 MEXICO",
        "short_score": {"ja": "チェコ 0-3 メキシコ", "zh": "捷克0比3墨西哥", "en": "Czechia 0-3 Mexico"},
        "hero_name": "LUIS ROMO",
        "hero_asset": ASSET_DIR / "luis_romo_mexico.png",
        "hero_credit": "Image: Selección Nacional de México / Wikimedia Commons",
        "accent": (0, 145, 88),
        "secondary": (210, 22, 44),
        "events": [("54'", "CHAVEZ"), ("61'", "QUINONES"), ("90+'", "FIDALGO"), ("9", "POINTS")],
        "pitch_events": [("CHAVEZ", (0.26, 0.50), (0.94, 0.48), "accent"), ("QUINONES", (0.40, 0.60), (0.94, 0.50), "white"), ("OCHOA LONG", (0.06, 0.50), (0.82, 0.45), "accent")],
        "stats": [("3-0", "FINAL"), ("9", "POINTS"), ("0", "GOALS AGAINST"), ("1st", "GROUP A")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/live/2026/jun/24/czechia-v-mexico-world-cup-2026-live",
            "ESPN final score: https://www.espn.com/soccer/match/_/gameId/760467/mexico-czechia",
            "FOX live blog: https://www.foxsports.com/live-blog/soccer/czechia-vs-mexico-live-updates-score-latest-world-cup-news-goals",
            "Luis Romo image: https://commons.wikimedia.org/wiki/File:Luis_Romo.png",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "メキシコ、3戦全勝！",
                "cover_text": "無失点で9ポイント\n開催国が完璧突破",
                "titles": ["54分、チャベスが均衡を破る", "61分、キニョネスで突き放す", "オチョアの物語も終盤へ"],
                "bodies": ["前半は慎重な展開\n後半に一気にスイッチが入る", "こぼれ球を押し込み2点目\nチェコの希望を断ち切る", "フィダルゴがATに3点目\nメキシコは3戦無失点"],
                "tts_segments": [
                    "メキシコ、三戦全勝です！チェコを三対ゼロで下し、九ポイント、無失点でグループA首位突破です。",
                    "試合が動いたのは五十四分。マテオ・チャベスが均衡を破り、そこから一気にメキシコの時間になります。",
                    "六十一分にはフリアン・キニョネスが追加点。後半アディショナルタイムにはアルバロ・フィダルゴも決めました。",
                    "四十歳のオチョアも終盤に登場。開催国メキシコ、守備の安定と決定力をそろえて、最高の形で次へ進みます。",
                ],
                "upload_text": (
                    "チェコ 0-3 メキシコ\n\n"
                    "メキシコが3戦全勝、無失点でグループA首位突破。\n"
                    "チャベス、キニョネス、フィダルゴのゴールでチェコを退けました。\n\n"
                    "#メキシコ代表 #チェコ代表 #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "墨西哥三战全胜",
                "cover_text": "9分0失球\n东道主完美出线",
                "titles": ["第54分钟打破僵局", "基尼奥内斯扩大比分", "奥乔亚故事继续"],
                "bodies": ["上半场比较谨慎\n下半场墨西哥突然提速", "第61分钟再进一球\n捷克希望基本破灭", "补时阶段菲达尔戈破门\n墨西哥零封小组赛"],
                "tts_segments": [
                    "墨西哥三战全胜！三比零击败捷克，九分零失球，小组第一出线。",
                    "第54分钟，马特奥 查韦斯打破僵局，比赛节奏立刻转向墨西哥。",
                    "第61分钟，基尼奥内斯扩大比分。补时阶段，菲达尔戈打进第三球。",
                    "老门将奥乔亚也在最后阶段登场。东道主墨西哥用稳定防守和高效率进攻，完成完美小组赛。",
                ],
                "upload_text": (
                    "捷克0比3墨西哥。\n\n"
                    "墨西哥三战全胜，零失球小组第一出线。查韦斯、基尼奥内斯和菲达尔戈取得进球。\n\n"
                    "#墨西哥队 #捷克队 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Mexico sweep the group!",
                "cover_text": "9 POINTS\nZERO GOALS CONCEDED",
                "titles": ["54' Chavez opens it", "Quinones ends the doubt", "Fidalgo makes it three"],
                "bodies": ["A cautious first half\nThen Mexico changed gears", "The second goal broke Czechia\nMexico took full control", "Ochoa's late cameo adds emotion\nThree wins, no goals conceded"],
                "tts_segments": [
                    "Mexico sweep Group A! A three nil win over Czechia gives the co-hosts nine points and zero goals conceded.",
                    "Mateo Chavez broke the match open in the 54th minute, and Mexico never looked back.",
                    "Julian Quinones added the second seven minutes later, before Alvaro Fidalgo made it three in stoppage time.",
                    "Guillermo Ochoa also got a late ovation. Mexico move on with confidence, balance, and a perfect group stage.",
                ],
                "upload_text": (
                    "Czechia 0-3 Mexico.\n\n"
                    "Mexico finish Group A with three wins, nine points, and zero goals conceded. Mateo Chavez, Julian Quinones and Alvaro Fidalgo all scored.\n\n"
                    "#Mexico #Czechia #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "SOUTH AFRICA v KOREA REPUBLIC",
        "number": "62",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtysecond_post_south_africa_korea",
        "score": "SOUTH AFRICA 1-0 KOREA REPUBLIC",
        "short_score": {"ja": "南アフリカ 1-0 韓国", "zh": "南非1比0韩国", "en": "South Africa 1-0 Korea Republic"},
        "hero_name": "THAPELO MASEKO",
        "hero_asset": None,
        "fallback_icon": ASSET_DIR / "south_africa_soccer_icon.png",
        "accent": (255, 213, 65),
        "secondary": (36, 172, 84),
        "events": [("63'", "MASEKO"), ("1st", "RSA KNOCKOUT"), ("2nd", "GROUP A"), ("KOR", "WAIT")],
        "pitch_events": [("MOREMI", (0.28, 0.54), (0.74, 0.46), "white"), ("MASEKO", (0.74, 0.46), (0.94, 0.48), "accent"), ("KOREA PUSH", (0.74, 0.62), (0.42, 0.50), "white")],
        "stats": [("1-0", "FINAL"), ("63'", "MASEKO"), ("2nd", "GROUP A"), ("R32", "RSA FIRST")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/live/2026/jun/24/south-africa-v-south-korea-world-cup-2026-live",
            "ESPN final score: https://www.espn.com/soccer/match/_/gameId/760466/south-korea-south-africa",
            "Yahoo recap: https://sports.yahoo.com/soccer/fifa-world-cup/south-korea-south-africa-13587193/",
            "South Africa icon: https://commons.wikimedia.org/wiki/File:Soccer_South_Africa.png",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "南アフリカ、史上初の決勝Tへ！",
                "cover_text": "マセコ決勝弾\n韓国を1-0で撃破",
                "titles": ["63分、マセコが試合を動かす", "韓国はボールを持つが崩せない", "南アフリカが歴史を作る"],
                "bodies": ["モレミのアシストから左足\n一撃でグループの景色が変わる", "終盤はソン・フンミンも投入\nそれでも同点弾は遠い", "グループAを2位突破\n初のノックアウト進出"],
                "tts_segments": [
                    "南アフリカ、史上初の決勝トーナメント進出です！韓国を一対ゼロで下し、グループA二位突破を決めました。",
                    "六十三分、タペロ・マセコが左足で決勝点。モレミのパスから、南アフリカが一気に歴史を引き寄せます。",
                    "韓国はボールを持ち、終盤にはソン・フンミンも投入しましたが、最後の崩しが届きません。",
                    "開催国の一角だった南アフリカが、初めてのノックアウトへ。これは国全体を揺らす、大きな勝利です。",
                ],
                "upload_text": (
                    "南アフリカ 1-0 韓国\n\n"
                    "63分、タペロ・マセコが決勝点。南アフリカが韓国を破り、史上初の決勝トーナメント進出を決めました。\n"
                    "韓国は3位で他グループの結果待ちです。\n\n"
                    "#南アフリカ代表 #韓国代表 #マセコ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "南非历史性晋级",
                "cover_text": "马塞科制胜球\n南非1比0韩国",
                "titles": ["第63分钟决定比赛", "韩国控球但无法破门", "南非写下历史"],
                "bodies": ["莫雷米送出助攻\n马塞科左脚完成终结", "韩国最后阶段继续施压\n但始终没有进球", "A组第二出线\n南非首次进入淘汰赛"],
                "tts_segments": [
                    "南非创造历史！一比零击败韩国，第一次进入世界杯淘汰赛。",
                    "第63分钟，塔佩洛 马塞科左脚破门。莫雷米的传球，直接改变了小组形势。",
                    "韩国虽然控制球权，最后阶段也换上孙兴慜，但始终没有打进扳平球。",
                    "南非以A组第二晋级。这不仅是一场胜利，也是球队历史上最重要的时刻之一。",
                ],
                "upload_text": (
                    "南非1比0击败韩国。\n\n"
                    "第63分钟，马塞科打进制胜球，帮助南非队史首次进入世界杯淘汰赛。韩国排名第三，还要等待其他小组结果。\n\n"
                    "#南非队 #韩国队 #马塞科 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "South Africa make history!",
                "cover_text": "MASEKO WINNER\nFIRST KNOCKOUT PLACE",
                "titles": ["63' Maseko decides it", "Korea had the ball", "South Africa make the Round of 32"],
                "bodies": ["Moremi created the chance\nMaseko finished with his left", "Korea pushed late\nBut the equaliser never came", "Second in Group A\nA first knockout appearance"],
                "tts_segments": [
                    "South Africa make history! A one nil win over Korea Republic sends them to the knockouts for the first time.",
                    "The breakthrough came in the 63rd minute, when Thapelo Maseko finished from Tshepang Moremi's pass.",
                    "Korea had possession and pushed late, including Son Heung-min off the bench, but the final action was missing.",
                    "South Africa finish second in Group A. This is a landmark World Cup moment for the team and the country.",
                ],
                "upload_text": (
                    "South Africa 1-0 Korea Republic.\n\n"
                    "Thapelo Maseko scored the winner in the 63rd minute as South Africa reached the World Cup knockouts for the first time.\n"
                    "A historic night.\n\n"
                    "#SouthAfrica #KoreaRepublic #ThapeloMaseko #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 22")
    payload = {
        "date_jst": "2026-06-25",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.olympics.com/en/news/fifa-world-cup-2026-every-match-result-wednesday-24-june-live-scores",
            "https://www.espn.com/soccer/report/_/gameId/760462",
            "https://www.theguardian.com/football/live/2026/jun/24/switzerland-v-canada-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/24/morocco-v-haiti-world-cup-2026-live",
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/scotland-brazil-match-report-highlights",
            "https://www.theguardian.com/football/live/2026/jun/24/czechia-v-mexico-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/24/south-africa-v-south-korea-world-cup-2026-live",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day22_fixture_verification.json"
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
