import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day19_corrected"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "BELGIUM v IRAN",
    "SPAIN v SAUDI ARABIA",
    "URUGUAY v CAPE VERDE",
}

gen.DAY = "DAY 19"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名は自然な日本語で明瞭に読んでください。アリレザ・ベイランヴァンド、ナタン・ヌゴイ、"
        "ラミン・ヤマル、ミケル・オヤルサバル、ケビン・ピナ、エリオ・ヴァレラ、マキシ・アラウホ、アグスティン・カノッビオ。"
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
        "fixture": "BELGIUM v IRAN",
        "number": "46",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fortysixth_post_belgium_iran",
        "score": "BELGIUM 0-0 IRAN",
        "short_score": {"ja": "ベルギー 0-0 イラン", "zh": "比利时0比0伊朗", "en": "Belgium 0-0 Iran"},
        "hero_name": "ALIREZA BEIRANVAND",
        "hero_asset": ASSET_DIR / "alireza_beiranvand_iran.jpg",
        "hero_credit": "Photo: Fars Media Corporation / CC BY 4.0",
        "accent": (36, 172, 84),
        "secondary": (210, 22, 44),
        "events": [("FT", "0-0"), ("SAVE", "BEIRANVAND"), ("RED", "NGOY"), ("IRN", "STAY ALIVE")],
        "pitch_events": [("DE CUYPER", (0.26, 0.42), (0.92, 0.48), "white"), ("BIG SAVE", (0.92, 0.48), (0.76, 0.50), "accent"), ("IRAN BLOCK", (0.70, 0.36), (0.42, 0.50), "white")],
        "stats": [("0-0", "FINAL"), ("10", "BELGIUM"), ("SAVE", "BEIRANVAND"), ("1", "POINT EACH")],
        "sources": [
            "Guardian match report: https://www.theguardian.com/football/2026/jun/21/belgium-iran-world-cup-group-g-match-report",
            "ESPN World Cup daily: https://www.espn.com/soccer/story/_/id/49132966/world-cup-daily-nasa-astronauts-kick-ball-space-spain-belgium-action",
            "Times of India report: https://timesofindia.indiatimes.com/sports/football/fifa-world-cup/belgium-vs-iran-fifa-world-cup-match-result-iran-survive-belgian-pressure-to-secure-hard-fought-0-0-draw/articleshow/131898727.cms",
            "Alireza Beiranvand image: https://commons.wikimedia.org/wiki/File:Alireza_Beiranvand_Iran_national_football_team.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "イラン守護神、ベルギーを止める！",
                "cover_text": "ベイランヴァンドが壁\nベルギーまた無得点",
                "titles": ["ベルギーが押し込む", "守護神が試合を止める", "退場で流れはさらに重く"],
                "bodies": ["ベルギーはボールを握る\nだが最後の一手が決まらない", "デ・カイペルの決定機も阻止\nイランが粘りで勝ち点1", "ヌゴイ退場で10人に\nベルギーは最終戦が重くなる"],
                "tts_segments": [
                    "ベルギー、またしてもゴールを割れません！イランがゼロ対ゼロで耐え切り、守護神ベイランヴァンドが主役になりました。",
                    "ベルギーはボールを握り、何度もゴール前へ迫ります。しかし最後に立ったのは、アリレザ・ベイランヴァンドです。",
                    "特にデ・カイペルの決定機を止めた場面は大きい。イランは粘り強い守備で、価値ある勝ち点一をもぎ取りました。",
                    "ベルギーはナタン・ヌゴイの退場も響き、二試合続けて攻撃が重い。グループGは一気に読めなくなっています。",
                ],
                "upload_text": (
                    "ベルギー 0-0 イラン\n\n"
                    "ベルギーが押し込みながらもゴールを奪えず、イランGKアリレザ・ベイランヴァンドが好セーブ連発。\n"
                    "ヌゴイ退場もあり、ベルギーは最終戦へかなり重い状況です。\n\n"
                    "#ベルギー代表 #イラン代表 #ベイランヴァンド #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "伊朗门神挡住比利时",
                "cover_text": "贝兰万德筑起高墙\n比利时再次哑火",
                "titles": ["比利时持续施压", "门将完成关键扑救", "红牌让局面更艰难"],
                "bodies": ["比利时控制球权\n但最后一击始终不够", "德凯佩尔的机会被挡出\n伊朗靠韧性拿到1分", "恩戈伊被罚下\n比利时出线压力变大"],
                "tts_segments": [
                    "比利时又一次没能进球！伊朗零比零守住平局，门将贝兰万德成为全场焦点。",
                    "比利时掌控球权，也不断压到禁区附近，但最后一关始终过不去。",
                    "贝兰万德挡出了关键机会，尤其是对德凯佩尔的那次扑救，直接改变了比赛走向。",
                    "之后恩戈伊被罚下，比利时只剩十人。这个平局让G组形势变得更加复杂。",
                ],
                "upload_text": (
                    "比利时0比0伊朗\n\n"
                    "比利时持续进攻却无法破门，伊朗门将贝兰万德完成关键扑救，帮助球队拿到宝贵1分。\n"
                    "比利时还出现红牌，出线压力明显增加。\n\n"
                    "#比利时队 #伊朗队 #贝兰万德 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Beiranvand saves Iran!",
                "cover_text": "BELGIUM BLANKED\nIRAN HOLD ON",
                "titles": ["Belgium pushed", "Beiranvand answered", "The red card changed the mood"],
                "bodies": ["Belgium had territory\nBut the final touch never arrived", "De Cuyper was denied\nIran turned saves into a point", "Ngoy's red card hurt Belgium\nGroup G is suddenly wide open"],
                "tts_segments": [
                    "Belgium are blanked again! Iran hold them nil nil, and Alireza Beiranvand turns the match into a goalkeeper statement.",
                    "Belgium had the ball and the territory, but every big moment needed one more clean finish.",
                    "Beiranvand delivered the save of the match, denying Maxim De Cuyper and giving Iran the platform to survive.",
                    "Then Nathan Ngoy's red card made Belgium's night even heavier. Group G is now wide open, and Belgium have real pressure.",
                ],
                "upload_text": (
                    "Belgium 0-0 Iran.\n\n"
                    "Belgium pushed, but Alireza Beiranvand produced the saves Iran needed. Nathan Ngoy's red card made Belgium's night even worse.\n"
                    "A huge point for Iran, and real pressure now on Belgium.\n\n"
                    "#Belgium #Iran #Beiranvand #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "SPAIN v SAUDI ARABIA",
        "number": "47",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fortyseventh_post_spain_saudi_arabia",
        "score": "SPAIN 4-0 SAUDI ARABIA",
        "short_score": {"ja": "スペイン 4-0 サウジアラビア", "zh": "西班牙4比0沙特", "en": "Spain 4-0 Saudi Arabia"},
        "hero_name": "LAMINE YAMAL",
        "hero_asset": ASSET_DIR / "lamine_yamal_spain.jpg",
        "hero_credit": "Photo: La Moncloa / Wikimedia Commons",
        "accent": (255, 213, 65),
        "secondary": (210, 22, 44),
        "events": [("10'", "YAMAL"), ("1H", "OYARZABAL"), ("2H", "OWN GOAL"), ("FT", "4-0")],
        "pitch_events": [("YAMAL RUN", (0.24, 0.58), (0.82, 0.45), "accent"), ("OYARZABAL", (0.44, 0.45), (0.94, 0.47), "white"), ("CUCURELLA", (0.20, 0.32), (0.86, 0.50), "accent")],
        "stats": [("4-0", "FINAL"), ("10'", "YAMAL"), ("2", "OYARZABAL"), ("+4", "SPAIN GD")],
        "sources": [
            "Al Jazeera report: https://www.aljazeera.com/sports/2026/6/21/spain-thrash-saudi-arabia-as-lamine-yamal-off-mark-at-world-cup-2026",
            "Sky Sports report: https://www.skysports.com/football/news/12098/13553799/world-cup-2026-spain-4-0-saudi-arabia-lamine-yamal-and-mikel-oyarzabal-star-as-la-roja-earn-first-group-h-win",
            "ESPN match report: https://www.espn.com/soccer/report/_/gameId/760453",
            "Lamine Yamal image: https://commons.wikimedia.org/wiki/File:Lamine_Yamal,_S%C3%A1nchez_se_reuni%C3%B3_con_los_futbolistas_de_la_selecci%C3%B3n_espa%C3%B1ola_tras_ganar_la_Eurocopa_2024_(3)_(cropped)_(cropped).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "スペイン、4発で完全復活！",
                "cover_text": "ヤマル初先発で初ゴール\nスペインが圧勝",
                "titles": ["10分、ヤマルが火をつける", "オヤルサバルが畳みかける", "スペインが得失点差も回復"],
                "bodies": ["初先発でいきなり得点\nスペインの不安を吹き飛ばす", "中央と背後を使い分ける\n前半で試合の流れを決めた", "最後はオウンゴールも誘発\n4-0でグループH首位へ"],
                "tts_segments": [
                    "スペイン、四発で完全に立て直しました！サウジアラビアを四対ゼロ、ラミン・ヤマルが初先発で初ゴールです。",
                    "開始十分、ヤマルが先制点。初戦の重い空気を、一気に吹き飛ばす入りでした。",
                    "さらにミケル・オヤルサバルが攻撃を加速。スペインは中央、サイド、背後を使い分け、サウジアラビアの守備を揺さぶります。",
                    "最後はオウンゴールも誘発して四対ゼロ。得失点差も回復し、スペインがグループHの主導権を取り戻しました。",
                ],
                "upload_text": (
                    "スペイン 4-0 サウジアラビア\n\n"
                    "ラミン・ヤマルがW杯初先発で初ゴール。オヤルサバルも存在感を見せ、スペインが4発快勝です。\n"
                    "初戦の停滞感を一気に払拭し、グループHの主導権を取り戻しました。\n\n"
                    "#スペイン代表 #サウジアラビア代表 #ラミンヤマル #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "西班牙4球强势反弹",
                "cover_text": "亚马尔首发破门\n西班牙找回节奏",
                "titles": ["第10分钟打开局面", "奥亚萨瓦尔持续制造威胁", "西班牙追回净胜球"],
                "bodies": ["亚马尔第一次世界杯首发就进球\n西班牙一扫首战低迷", "中路和边路不断切换\n上半场就掌握比赛", "最后制造乌龙球\n4比0让小组形势翻转"],
                "tts_segments": [
                    "西班牙用四个进球强势反弹！四比零击败沙特，亚马尔世界杯第一次首发就取得进球。",
                    "第十分钟，亚马尔率先破门，直接打破了西班牙首战后的压力。",
                    "奥亚萨瓦尔也不断制造威胁，西班牙在中路、边路和身后空间之间切换，节奏非常清楚。",
                    "最后他们还制造乌龙球，把比分扩大到四比零。西班牙重新拿回H组主动权。",
                ],
                "upload_text": (
                    "西班牙4比0击败沙特。\n\n"
                    "亚马尔第一次世界杯首发就破门，奥亚萨瓦尔也表现出色。西班牙用一场大胜找回节奏和净胜球。\n\n"
                    "#西班牙队 #沙特队 #亚马尔 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Spain bounce back!",
                "cover_text": "YAMAL SCORES\nSPAIN HIT FOUR",
                "titles": ["10' Yamal ignites it", "Oyarzabal adds the edge", "Spain repair the group picture"],
                "bodies": ["First World Cup start, first goal\nSpain erased the opening doubts", "Central runs and wide overloads\nSaudi Arabia were stretched early", "The fourth came through pressure\nSpain move back into control"],
                "tts_segments": [
                    "Spain are back! A four nil win over Saudi Arabia, with Lamine Yamal scoring on his first World Cup start.",
                    "The opener came in the 10th minute, and it changed the entire mood around Spain after that frustrating first match.",
                    "Mikel Oyarzabal then helped Spain turn control into goals. The movement between central runs and wide overloads pulled Saudi Arabia apart.",
                    "Spain even forced the fourth through pressure. Four nil, goal difference repaired, and Group H suddenly looks very different.",
                ],
                "upload_text": (
                    "Spain 4-0 Saudi Arabia.\n\n"
                    "Lamine Yamal scored on his first World Cup start, Mikel Oyarzabal starred, and Spain bounced back in style.\n"
                    "Four goals, clean sheet, and control of Group H restored.\n\n"
                    "#Spain #SaudiArabia #LamineYamal #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "URUGUAY v CAPE VERDE",
        "number": "48",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fortyeighth_post_uruguay_cape_verde",
        "score": "URUGUAY 2-2 CAPE VERDE",
        "short_score": {"ja": "ウルグアイ 2-2 カーボベルデ", "zh": "乌拉圭2比2佛得角", "en": "Uruguay 2-2 Cape Verde"},
        "hero_name": "KEVIN PINA",
        "hero_asset": ASSET_DIR / "kevin_pina_cape_verde.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (38, 114, 214),
        "secondary": (255, 213, 65),
        "events": [("21'", "PINA FK"), ("44'", "ARAUJO"), ("45+6'", "CANOBBIO"), ("61'", "VARELA")],
        "pitch_events": [("PINA FK", (0.74, 0.24), (0.94, 0.46), "accent"), ("URU TURN", (0.25, 0.58), (0.92, 0.48), "white"), ("VARELA", (0.78, 0.60), (0.94, 0.50), "accent")],
        "stats": [("2-2", "FINAL"), ("1st", "CPV GOAL"), ("2", "DRAWS"), ("2", "GROUP PTS")],
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/uruguay-cabo-verde-match-report-highlights",
            "AP match report: https://apnews.com/article/world-cup-cape-verde-uruguay-vozinha-fd5ad696b6eb54626600a16d51c98741",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/21/uruguay-v-cape-verde-world-cup-2026-live",
            "Kevin Pina image: https://commons.wikimedia.org/wiki/File:Kevin_Pina_(footballer)_2022.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "カーボベルデ、また世界を驚かす！",
                "cover_text": "ピナFKで歴史的初ゴール\nウルグアイと2-2",
                "titles": ["21分、歴史の直接FK", "ウルグアイが一気に逆転", "ヴァレラが再び夢をつなぐ"],
                "bodies": ["ケビン・ピナが直接FK\nカーボベルデW杯初ゴール", "アラウホ、カノッビオで逆転\n王者経験国の底力", "61分にヴァレラが同点\n小国の物語が止まらない"],
                "tts_segments": [
                    "カーボベルデ、また世界を驚かせました！ウルグアイと二対二、デビュー国が二試合連続で勝ち点です。",
                    "二十一分、ケビン・ピナの直接フリーキック。これがカーボベルデのワールドカップ初ゴールです。",
                    "しかしウルグアイも黙りません。マキシ・アラウホ、そしてアグスティン・カノッビオが決め、前半のうちに逆転します。",
                    "それでも六十一分、エリオ・ヴァレラが同点弾。スペインに続き、ウルグアイからも勝ち点。これはもう偶然ではありません。",
                ],
                "upload_text": (
                    "ウルグアイ 2-2 カーボベルデ\n\n"
                    "ケビン・ピナの直接FKでカーボベルデがW杯初ゴール。ウルグアイに逆転されながらも、61分にエリオ・ヴァレラが同点弾。\n"
                    "スペイン戦に続く勝ち点で、カーボベルデの物語はまだ続きます。\n\n"
                    "#ウルグアイ代表 #カーボベルデ代表 #ケビンピナ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "佛得角再次震惊世界杯",
                "cover_text": "皮纳任意球写历史\n2比2逼平乌拉圭",
                "titles": ["第21分钟历史进球", "乌拉圭快速反超", "瓦雷拉追平比分"],
                "bodies": ["凯文 皮纳直接任意球破门\n佛得角世界杯首球诞生", "阿劳霍和卡诺比奥连续进球\n乌拉圭展现经验", "第61分钟瓦雷拉扳平\n黑马故事还在继续"],
                "tts_segments": [
                    "佛得角再次震惊世界杯！二比二逼平乌拉圭，首次参赛的球队连续拿到积分。",
                    "第二十一分钟，凯文 皮纳直接任意球破门。这是佛得角世界杯历史第一球。",
                    "乌拉圭随后反击，马克西 阿劳霍和阿古斯丁 卡诺比奥连续进球，在上半场完成反超。",
                    "但第六十一分钟，埃利奥 瓦雷拉扳平比分。逼平西班牙之后，又逼平乌拉圭，佛得角的故事还没有结束。",
                ],
                "upload_text": (
                    "乌拉圭2比2佛得角\n\n"
                    "凯文 皮纳任意球打进佛得角世界杯首球。乌拉圭一度反超，但瓦雷拉第61分钟扳平比分。\n"
                    "佛得角连续两场拿分，黑马故事继续。\n\n"
                    "#乌拉圭队 #佛得角队 #凯文皮纳 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Cape Verde shock again!",
                "cover_text": "PINA FREE-KICK\n2-2 WITH URUGUAY",
                "titles": ["21' history from a free-kick", "Uruguay turned it around", "Varela keeps the dream alive"],
                "bodies": ["Kevin Pina scored Cape Verde's first\nA direct free-kick on the World Cup stage", "Araujo and Canobbio answered\nUruguay led before halftime", "Helio Varela equalised on 61'\nThe underdog story keeps growing"],
                "tts_segments": [
                    "Cape Verde have shocked the World Cup again! A two two draw with Uruguay, and another point for the debutants.",
                    "In the 21st minute, Kevin Pina scored a direct free-kick. Cape Verde's first ever World Cup goal was a moment of history.",
                    "Uruguay responded through Maxi Araujo and Agustin Canobbio, turning the match around before halftime.",
                    "But in the 61st minute, Helio Varela equalised. After holding Spain, Cape Verde have now held Uruguay too. This is no accident anymore.",
                ],
                "upload_text": (
                    "Uruguay 2-2 Cape Verde.\n\n"
                    "Kevin Pina scored Cape Verde's first-ever World Cup goal with a free-kick. Uruguay came back through Maxi Araujo and Agustin Canobbio, but Helio Varela equalised in the 61st minute.\n"
                    "Cape Verde's underdog story keeps growing.\n\n"
                    "#Uruguay #CapeVerde #KevinPina #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 19 corrected")
    payload = {
        "date_jst": "2026-06-22",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.espn.com/soccer/story/_/id/48939282/2026-fifa-world-cup-fixtures-results-match-schedule-group-stage-knockout-rounds-bracket",
            "https://www.aljazeera.com/sports/2026/6/21/spain-thrash-saudi-arabia-as-lamine-yamal-off-mark-at-world-cup-2026",
            "https://www.theguardian.com/football/2026/jun/21/belgium-iran-world-cup-group-g-match-report",
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/uruguay-cabo-verde-match-report-highlights",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day19_corrected_fixture_verification.json"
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
