import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day20_four_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "NORWAY v SENEGAL",
    "JORDAN v ALGERIA",
    "ARGENTINA v AUSTRIA",
    "FRANCE v IRAQ",
}

gen.DAY = "DAY 20"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
        "人名は自然な日本語で明瞭に読んでください。アーリング・ハーランド、イスマイラ・サール、"
        "アミン・グイリ、ナディル・ベンブアリ、ニザール・アルラシュダン、リオネル・メッシ、"
        "キリアン・エムバペ、ウスマン・デンベレ。"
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
        "fixture": "NORWAY v SENEGAL",
        "number": "49",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fortyninth_post_norway_senegal",
        "score": "NORWAY 3-2 SENEGAL",
        "short_score": {"ja": "ノルウェー 3-2 セネガル", "zh": "挪威3比2塞内加尔", "en": "Norway 3-2 Senegal"},
        "hero_name": "ERLING HAALAND",
        "hero_asset": ROOT / "work" / "match_assets" / "worldcup_iq_23_iraq_norway" / "erling_haaland_norway_cc.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY",
        "accent": (238, 58, 68),
        "secondary": (255, 255, 255),
        "events": [("2", "HAALAND"), ("1", "PEDERSEN"), ("2", "I. SARR"), ("R32", "NORWAY")],
        "pitch_events": [("ODEGAARD", (0.22, 0.52), (0.64, 0.42), "white"), ("HAALAND", (0.64, 0.42), (0.94, 0.48), "accent"), ("SARR LATE", (0.82, 0.62), (0.94, 0.50), "white")],
        "stats": [("3-2", "FINAL"), ("4", "HAALAND G"), ("6", "NOR POINTS"), ("R32", "QUALIFIED")],
        "sources": [
            "Al Jazeera report: https://www.aljazeera.com/sports/2026/6/23/haaland-scores-two-as-norway-beat-senegal-3-2-enter-world-cup-knockouts",
            "ESPN report: https://www.espn.com/soccer/story/_/id/49146699/norway-senegal-live-world-cup-2026-latest-updates-commentary-score-result",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/22/norway-v-senegal-world-cup-2026-live",
            "Erling Haaland image: https://commons.wikimedia.org/wiki/File:Erling_Haaland_Norway.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "ハーランド2発！ノルウェー突破！",
                "cover_text": "怪物が止まらない\n3-2で決勝Tへ",
                "titles": ["ウーデゴールから一気に刺す", "セネガルも最後まで反撃", "ノルウェーが32強へ"],
                "bodies": ["縦のパス一本でゴール前へ\nハーランドがまた決め切る", "イスマイラ・サールが2発\n終盤まで試合を壊さない", "2連勝で勝ち点6\n1998年以来の突破へ前進"],
                "tts_segments": [
                    "ハーランド、また二発です！ノルウェーがセネガルを三対二で振り切り、決勝トーナメント進出を決めました。",
                    "ノルウェーはウーデゴールからハーランドへの縦の線が強烈。少ないタッチでゴール前へ入り、怪物がまた決め切ります。",
                    "セネガルも終わりません。イスマイラ・サールが二点を返し、最後までノルウェーにプレッシャーをかけました。",
                    "それでも勝ち切ったのはノルウェー。二連勝で勝ち点六、ハーランドは今大会四得点。完全に主役候補です。",
                ],
                "upload_text": (
                    "ノルウェー 3-2 セネガル\n\n"
                    "ハーランドがまた2ゴール。セネガルもイスマイラ・サールの2発で粘りましたが、ノルウェーが勝ち切って決勝トーナメント進出です。\n"
                    "ハーランドは今大会4得点。得点王争いも一気に熱くなっています。\n\n"
                    "#ノルウェー代表 #セネガル代表 #ハーランド #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "哈兰德双响 挪威晋级",
                "cover_text": "怪物前锋继续爆发\n3比2击败塞内加尔",
                "titles": ["厄德高到哈兰德", "塞内加尔最后反扑", "挪威进入32强"],
                "bodies": ["纵向传球直接打穿\n哈兰德再次完成终结", "伊斯梅拉 萨尔打进两球\n比赛悬念保留到最后", "两连胜拿到6分\n挪威提前晋级淘汰赛"],
                "tts_segments": [
                    "哈兰德又进两个！挪威三比二击败塞内加尔，提前进入淘汰赛。",
                    "挪威最强的武器，还是厄德高到哈兰德的纵向线路。只需要一两脚传球，就能打到禁区。",
                    "塞内加尔没有放弃。伊斯梅拉 萨尔打进两球，把悬念一直保留到最后阶段。",
                    "但挪威最终守住胜利。两连胜，六个积分，哈兰德已经打进四球，金靴竞争彻底升温。",
                ],
                "upload_text": (
                    "挪威3比2击败塞内加尔。\n\n"
                    "哈兰德再次梅开二度，帮助挪威提前进入淘汰赛。塞内加尔依靠伊斯梅拉 萨尔两球顽强追赶，但没能完成追平。\n\n"
                    "#挪威队 #塞内加尔队 #哈兰德 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Haaland fires Norway through!",
                "cover_text": "HAALAND BRACE\nNORWAY ADVANCE",
                "titles": ["Odegaard to Haaland", "Senegal fought late", "Norway reach the knockouts"],
                "bodies": ["The vertical pass kept landing\nHaaland finished again", "Ismaila Sarr scored twice\nSenegal refused to disappear", "Two wins, six points\nNorway are into the Round of 32"],
                "tts_segments": [
                    "Haaland scores twice again! Norway beat Senegal three two, and they are into the Round of 32.",
                    "The key route was clear. Odegaard into Haaland, quick vertical football, and one of the most ruthless finishers in the world.",
                    "Senegal pushed all the way back through two goals from Ismaila Sarr, keeping the match alive until the final moments.",
                    "But Norway held on. Two wins, six points, and Haaland already has four goals in the tournament.",
                ],
                "upload_text": (
                    "Norway 3-2 Senegal.\n\n"
                    "Erling Haaland scored twice again as Norway sealed their place in the Round of 32. Ismaila Sarr hit two for Senegal, but Norway held on.\n"
                    "Haaland now has four goals at this World Cup.\n\n"
                    "#Norway #Senegal #Haaland #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "JORDAN v ALGERIA",
        "number": "50",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftieth_post_jordan_algeria",
        "score": "JORDAN 1-2 ALGERIA",
        "short_score": {"ja": "ヨルダン 1-2 アルジェリア", "zh": "约旦1比2阿尔及利亚", "en": "Jordan 1-2 Algeria"},
        "hero_name": "AMINE GOUIRI",
        "hero_asset": ASSET_DIR / "amine_gouiri_2017.jpg",
        "hero_credit": "Photo: Laura Jonin / CC BY-SA",
        "accent": (26, 152, 82),
        "secondary": (255, 255, 255),
        "events": [("36'", "AL-RASHDAN"), ("69'", "BENBOUALI"), ("82'", "GOUIRI"), ("ALG", "ALIVE")],
        "pitch_events": [("JORDAN BREAK", (0.82, 0.58), (0.94, 0.50), "white"), ("BENBOUALI CK", (0.86, 0.20), (0.94, 0.48), "accent"), ("GOUIRI", (0.74, 0.55), (0.94, 0.50), "accent")],
        "stats": [("1-2", "FINAL"), ("2", "SET PIECES"), ("3", "ALG POINTS"), ("JOR", "OUT")],
        "sources": [
            "Al Jazeera report: https://www.aljazeera.com/sports/2026/6/23/algeria-jordan-score-fifa-world-cup-2026",
            "Guardian report: https://www.theguardian.com/football/2026/jun/23/algeria-jordan-world-cup-group-j-match-report",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760455",
            "Amine Gouiri image: https://commons.wikimedia.org/wiki/File:Amine_Gouiri_(2017).jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "アルジェリア、劇的逆転！",
                "cover_text": "グイリ決勝弾\nヨルダンを沈める",
                "titles": ["36分、ヨルダンが先制", "後半の交代策が刺さる", "82分、グイリが決める"],
                "bodies": ["ニザール・アルラシュダンが先制\nデビュー国が夢を見る", "ベンブアリがCKから同点\nアルジェリアが一気に押し返す", "グイリがこぼれ球を仕留める\nアルジェリアが突破へ望みを残す"],
                "tts_segments": [
                    "アルジェリア、後半からひっくり返しました！ヨルダンを二対一で下し、突破への望みをつなぎます。",
                    "先に動いたのはヨルダン。三十六分、ニザール・アルラシュダンが決めて、デビュー国がワールドカップ初リードを奪います。",
                    "しかし後半、アルジェリアの交代策が刺さりました。ナディル・ベンブアリがコーナーから同点、流れを一気に変えます。",
                    "そして八十二分、アミン・グイリが決勝弾。ヨルダンは敗退、アルジェリアはオーストリア戦へすべてを残しました。",
                ],
                "upload_text": (
                    "ヨルダン 1-2 アルジェリア\n\n"
                    "ヨルダンがアルラシュダンのゴールで先制しましたが、アルジェリアが後半に逆転。\n"
                    "ベンブアリの同点弾、グイリの決勝弾で、アルジェリアが突破への望みをつなぎました。\n\n"
                    "#ヨルダン代表 #アルジェリア代表 #グイリ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "阿尔及利亚逆转续命",
                "cover_text": "古伊里打进制胜球\n约旦提前出局",
                "titles": ["第36分钟约旦领先", "替补改变比赛", "第82分钟完成逆转"],
                "bodies": ["拉什丹先拔头筹\n约旦第一次在世界杯领先", "本布阿利角球扳平\n阿尔及利亚重新掌控节奏", "古伊里抓住机会破门\n阿尔及利亚保住出线希望"],
                "tts_segments": [
                    "阿尔及利亚完成逆转续命！二比一击败约旦，保住晋级希望。",
                    "第36分钟，约旦由拉什丹先进一球，世界杯新军第一次在比赛中取得领先。",
                    "但下半场，阿尔及利亚的换人改变了比赛。本布阿利利用角球扳平比分，势头完全转向。",
                    "第82分钟，古伊里抓住机会打进制胜球。约旦提前出局，阿尔及利亚把悬念带到最后一轮。",
                ],
                "upload_text": (
                    "约旦1比2阿尔及利亚。\n\n"
                    "约旦先由拉什丹破门，但阿尔及利亚下半场依靠本布阿利和古伊里的进球完成逆转。\n"
                    "约旦提前出局，阿尔及利亚保住晋级希望。\n\n"
                    "#约旦队 #阿尔及利亚队 #古伊里 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Algeria come back alive!",
                "cover_text": "GOUIRI WINNER\nJORDAN ELIMINATED",
                "titles": ["Jordan led in the 36th", "The bench changed Algeria", "Gouiri won it late"],
                "bodies": ["Al-Rashdan gave Jordan hope\nTheir first World Cup lead", "Benbouali levelled from a corner\nAlgeria turned the match", "Gouiri finished the comeback\nAlgeria stay alive for the final game"],
                "tts_segments": [
                    "Algeria come back to stay alive! A two one win over Jordan keeps their knockout hopes moving.",
                    "Jordan struck first through Nizar Al-Rashdan in the 36th minute, their first ever World Cup lead.",
                    "But Algeria's second-half changes flipped the game. Nadhir Benbouali headed in from a corner to make it one one.",
                    "Then Amine Gouiri scored the winner in the 82nd minute. Jordan are out, while Algeria now get a huge final match against Austria.",
                ],
                "upload_text": (
                    "Jordan 1-2 Algeria.\n\n"
                    "Jordan led through Nizar Al-Rashdan, but Algeria came back through Nadhir Benbouali and Amine Gouiri.\n"
                    "Jordan are eliminated, while Algeria keep their knockout hopes alive.\n\n"
                    "#Jordan #Algeria #AmineGouiri #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "ARGENTINA v AUSTRIA",
        "number": "51",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftyfirst_post_argentina_austria",
        "score": "ARGENTINA 2-0 AUSTRIA",
        "short_score": {"ja": "アルゼンチン 2-0 オーストリア", "zh": "阿根廷2比0奥地利", "en": "Argentina 2-0 Austria"},
        "hero_name": "LIONEL MESSI",
        "hero_asset": ROOT / "work" / "match_assets" / "worldcup_iq_24_argentina_algeria" / "lionel_messi_cc.jpg",
        "hero_credit": "Photo: Wikimedia Commons",
        "accent": (255, 213, 65),
        "secondary": (116, 172, 223),
        "events": [("PK", "MISSED"), ("45'", "MESSI"), ("90+'", "MESSI"), ("R32", "ARGENTINA")],
        "pitch_events": [("LEFT CROSS", (0.22, 0.45), (0.74, 0.48), "white"), ("MESSI", (0.74, 0.48), (0.94, 0.48), "accent"), ("LATE WAVE", (0.30, 0.62), (0.92, 0.50), "accent")],
        "stats": [("2-0", "FINAL"), ("2", "MESSI"), ("18", "WC GOALS"), ("R32", "QUALIFIED")],
        "sources": [
            "Al Jazeera report: https://www.aljazeera.com/sports/2026/6/22/lionel-messi-scores-brace-as-argentina-beat-austria-2-0-at-world-cup-2026",
            "Guardian report: https://www.theguardian.com/football/2026/jun/22/argentina-austria-world-cup-group-j-match-report",
            "ESPN recap: https://www.espn.com/soccer/story/_/id/49096236/fifa-world-cup-live-updates-argentina-vs-austria-lionel-messi-chases-history",
            "Lionel Messi image: https://commons.wikimedia.org/wiki/File:Lionel_Messi_20180626.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "メッシ、W杯最多得点更新！",
                "cover_text": "PK失敗から2発\n18ゴールの新記録",
                "titles": ["PK失敗でも折れない", "前半終盤に歴史を更新", "アルゼンチンが32強へ"],
                "bodies": ["序盤のPKは止められる\nだがメッシは試合から消えない", "左からの展開を受けて決める\nW杯通算最多得点へ", "終了間際にも追加点\n王者が2連勝で突破"],
                "tts_segments": [
                    "メッシ、ワールドカップ最多得点記録を塗り替えました！アルゼンチンがオーストリアを二対ゼロで下し、決勝トーナメント進出です。",
                    "序盤にはPK失敗。それでもメッシは折れません。前半終盤、左からの展開を受けて冷静に流し込みます。",
                    "このゴールで通算記録を更新。さらにアディショナルタイムにも決めて、この試合二得点です。",
                    "オーストリアのプレスも苦しめましたが、最後はメッシの質。アルゼンチンは二連勝、王者の足取りは重くありません。",
                ],
                "upload_text": (
                    "アルゼンチン 2-0 オーストリア\n\n"
                    "メッシが2ゴール。PK失敗から立て直し、W杯通算得点記録を更新する歴史的な夜になりました。\n"
                    "アルゼンチンは2連勝で決勝トーナメント進出です。\n\n"
                    "#アルゼンチン代表 #オーストリア代表 #メッシ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "梅西刷新世界杯进球纪录",
                "cover_text": "点球失手后梅开二度\n阿根廷晋级",
                "titles": ["点球没进但没有崩", "上半场结束前创造历史", "阿根廷进入32强"],
                "bodies": ["开局点球被扑出\n但梅西没有从比赛中消失", "左路进攻后冷静破门\n世界杯总进球来到新高度", "补时阶段再进一球\n卫冕冠军两连胜"],
                "tts_segments": [
                    "梅西刷新世界杯历史进球纪录！阿根廷二比零击败奥地利，提前进入淘汰赛。",
                    "比赛开局，梅西罚丢点球，但他没有被这个瞬间击倒。",
                    "上半场结束前，梅西接左路传球冷静破门，完成历史时刻。补时阶段，他又打进第二球。",
                    "奥地利的逼抢制造了麻烦，但最后决定比赛的，还是梅西的质量。阿根廷两连胜晋级。",
                ],
                "upload_text": (
                    "阿根廷2比0奥地利。\n\n"
                    "梅西罚丢点球后完成梅开二度，刷新世界杯历史进球纪录。阿根廷两连胜，提前晋级淘汰赛。\n\n"
                    "#阿根廷队 #奥地利队 #梅西 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Messi breaks the record!",
                "cover_text": "MESSI BRACE\nARGENTINA ADVANCE",
                "titles": ["A missed penalty first", "Then history before halftime", "Argentina reach the knockouts"],
                "bodies": ["The early penalty was saved\nBut Messi stayed in the match", "A left-side move found him\nAnd the record was his", "One more in stoppage time\nArgentina move on with six points"],
                "tts_segments": [
                    "Messi breaks the World Cup scoring record! Argentina beat Austria two nil, and the champions are into the knockouts.",
                    "The night started with a missed penalty, but Messi did not disappear from the game.",
                    "Late in the first half, he finished a left-side move to make history. Then he scored again in stoppage time.",
                    "Austria pressed and made it uncomfortable, but Messi's quality decided the match. Argentina have two wins and a place in the Round of 32.",
                ],
                "upload_text": (
                    "Argentina 2-0 Austria.\n\n"
                    "Lionel Messi missed an early penalty, then scored twice to break the men's World Cup scoring record and send Argentina into the knockouts.\n"
                    "Another historic Messi night.\n\n"
                    "#Argentina #Austria #Messi #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    {
        "fixture": "FRANCE v IRAQ",
        "number": "52",
        "out_dir": ROOT / "outputs" / "worldcup_iq_fiftysecond_post_france_iraq",
        "score": "FRANCE 3-0 IRAQ",
        "short_score": {"ja": "フランス 3-0 イラク", "zh": "法国3比0伊拉克", "en": "France 3-0 Iraq"},
        "hero_name": "KYLIAN MBAPPE",
        "hero_asset": ROOT / "work" / "match_assets" / "worldcup_iq_22_france_senegal" / "kylian_mbappe_france_cc_by_sa.jpg",
        "hero_credit": "Photo: Wikimedia Commons / CC BY-SA",
        "accent": (45, 116, 255),
        "secondary": (238, 32, 48),
        "events": [("14'", "MBAPPE"), ("54'", "MBAPPE"), ("66'", "DEMBELE"), ("R32", "FRANCE")],
        "pitch_events": [("LEFT RUN", (0.20, 0.60), (0.78, 0.42), "accent"), ("MBAPPE", (0.78, 0.42), (0.94, 0.48), "accent"), ("DEMBELE", (0.36, 0.44), (0.92, 0.50), "white")],
        "stats": [("3-0", "FINAL"), ("2", "MBAPPE"), ("100", "CAPS"), ("R32", "QUALIFIED")],
        "sources": [
            "FIFA report: https://www.fifa.com/en/articles/france-iraq-match-report-highlights",
            "AP report: https://www.news4jax.com/sports/2026/06/23/kylian-mbappe-scores-2-goals-to-lead-france-to-3-0-win-over-iraq-and-into-world-cup-knockout-stage/",
            "AS live summary: https://en.as.com/soccer/france-vs-iraq-live-online-updates-goals-score-and-highlights-2026-world-cup-group-i-f202606-d/",
            "Kylian Mbappe image: https://commons.wikimedia.org/wiki/File:Kylian_Mbapp%C3%A9_2019.jpg",
        ],
        "lang": {
            "ja": {
                "suffix": "japanese",
                "font_lang": "ja",
                "footer": "W杯サッカーIQラボ",
                "hook": "エムバペ100試合目で2発！",
                "cover_text": "フランス3-0完勝\n決勝T進出",
                "titles": ["14分、節目の先制弾", "54分、エムバペが再び刺す", "デンベレで完全決着"],
                "bodies": ["代表100試合目のエムバペ\n大舞台でいきなり決める", "左サイドから何度も加速\nイラク守備を押し下げる", "66分にデンベレも決める\nフランスが2連勝で突破"],
                "tts_segments": [
                    "エムバペ、代表百試合目で二発です！フランスがイラクを三対ゼロで下し、決勝トーナメント進出を決めました。",
                    "十四分、いきなりエムバペが先制。節目の試合で、いきなり主役になるあたりがスターです。",
                    "五十四分にもエムバペ。左サイドの加速とゴール前の冷静さで、イラク守備を押し下げ続けました。",
                    "六十六分にはウスマン・デンベレも追加点。雨の中でも崩れなかったフランス、二連勝で堂々の突破です。",
                ],
                "upload_text": (
                    "フランス 3-0 イラク\n\n"
                    "エムバペが代表100試合目で2ゴール。14分、54分に決め、デンベレも追加点。\n"
                    "フランスが2連勝で決勝トーナメント進出を決めました。\n\n"
                    "#フランス代表 #イラク代表 #エムバペ #ワールドカップ #W杯 #試合解説"
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "font_lang": "zh",
                "footer": "世界杯足球IQ实验室",
                "hook": "姆巴佩百场双响",
                "cover_text": "法国3比0完胜\n提前进入淘汰赛",
                "titles": ["第14分钟先开纪录", "第54分钟再次破门", "登贝莱锁定胜局"],
                "bodies": ["国家队第100场\n姆巴佩一开场就进球", "左路速度不断制造威胁\n伊拉克防线被迫后退", "第66分钟登贝莱进球\n法国两连胜晋级"],
                "tts_segments": [
                    "姆巴佩国家队第一百场完成双响！法国三比零击败伊拉克，提前进入淘汰赛。",
                    "第十四分钟，姆巴佩先拔头筹。在这样的里程碑比赛里，他又一次成为主角。",
                    "第54分钟，姆巴佩再次破门。左路速度和门前冷静，让伊拉克防线一直承受压力。",
                    "第66分钟，登贝莱也取得进球。法国两连胜晋级，强队气质非常稳定。",
                ],
                "upload_text": (
                    "法国3比0击败伊拉克。\n\n"
                    "姆巴佩国家队第100场完成梅开二度，登贝莱也取得进球。法国两连胜，提前进入淘汰赛。\n\n"
                    "#法国队 #伊拉克队 #姆巴佩 #世界杯 #足球解说"
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "font_lang": "en",
                "footer": "World Cup IQ Lab",
                "hook": "Mbappe marks 100 with two!",
                "cover_text": "FRANCE 3-0 IRAQ\nKNOCKOUTS SECURED",
                "titles": ["14' Mbappe opens it", "54' Mbappe strikes again", "Dembele closes it out"],
                "bodies": ["His 100th France appearance\nAnd he scored almost immediately", "The left channel kept opening\nIraq could not stop the speed", "Dembele added the third\nFrance move through with two wins"],
                "tts_segments": [
                    "Mbappe marks his 100th France appearance with two goals! France beat Iraq three nil and move into the knockouts.",
                    "The first arrived in the 14th minute, a perfect way to start a milestone match.",
                    "Then in the 54th, Mbappe struck again. The left channel, the acceleration, the calm finish, it was all there.",
                    "Ousmane Dembele added the third in the 66th minute. France have two wins, a clean sheet, and a place in the Round of 32.",
                ],
                "upload_text": (
                    "France 3-0 Iraq.\n\n"
                    "Kylian Mbappe scored twice on his 100th France appearance, and Ousmane Dembele added the third as France booked their place in the knockouts.\n\n"
                    "#France #Iraq #Mbappe #WorldCup #SoccerAnalysis"
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 20")
    payload = {
        "date_jst": "2026-06-23",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/match-schedule-fixtures-results-teams-stadiums",
            "https://www.aljazeera.com/sports/2026/6/23/haaland-scores-two-as-norway-beat-senegal-3-2-enter-world-cup-knockouts",
            "https://www.theguardian.com/football/2026/jun/23/algeria-jordan-world-cup-group-j-match-report",
            "https://www.theguardian.com/football/2026/jun/22/argentina-austria-world-cup-group-j-match-report",
            "https://www.fifa.com/en/articles/france-iraq-match-report-highlights",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day20_fixture_verification.json"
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
