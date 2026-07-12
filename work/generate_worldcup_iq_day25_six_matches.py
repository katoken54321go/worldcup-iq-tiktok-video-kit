import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day25_six_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "COLOMBIA v PORTUGAL",
    "DR CONGO v UZBEKISTAN",
    "ALGERIA v AUSTRIA",
    "JORDAN v ARGENTINA",
    "CROATIA v GHANA",
    "PANAMA v ENGLAND",
}

gen.DAY = "DAY 25"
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
        "fixture": "COLOMBIA v PORTUGAL",
        "number": "75",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventyfifth_post_colombia_portugal",
        "score": "COLOMBIA 0-0 PORTUGAL",
        "short_score": {"ja": "コロンビア 0-0 ポルトガル", "zh": "哥伦比亚 0-0 葡萄牙", "en": "Colombia 0-0 Portugal"},
        "hero_name": "DANIEL MUNOZ",
        "hero_asset": ASSET_DIR / "daniel_munoz_colombia.jpg",
        "hero_credit": "Photo: Danilo Borges / CC BY-SA 4.0",
        "fallback_icon": ASSET_DIR / "colombia_badge.png",
        "accent": (255, 213, 65),
        "secondary": (20, 74, 160),
        "events": [("FT", "0-0"), ("90+?", "SANCHEZ OFF"), ("1st", "COLOMBIA"), ("2nd", "PORTUGAL")],
        "pitch_events": [("MUNOZ SIDE", (0.70, 0.36), (0.94, 0.48), "accent"), ("RONALDO QUIET", (0.36, 0.52), (0.06, 0.48), "white"), ("LATE OFFSIDE", (0.82, 0.32), (0.94, 0.48), "accent")],
        "stats": [("0-0", "FINAL"), ("7", "COL POINTS"), ("5", "POR POINTS"), ("1st", "GROUP K")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jun/28/colombia-portugal-world-cup-group-k-match-report",
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/27/colombia-v-portugal-world-cup-2026-live",
            "Daniel Munoz image: https://commons.wikimedia.org/wiki/File:Daniel_Munoz_Colombia.jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "コロンビア、首位突破！",
                "0-0でも主導権\nポルトガルを抑え切る",
                ["両者決勝Tへ進出", "コロンビアが強度で上回る", "終盤の幻ゴールもオフサイド"],
                ["右サイドのムニョスが圧力を維持\nポルトガルの前進を止める", "ロナウドは沈黙\nコロンビアがチャンス数で上回る", "サンチェスのヘッドは取り消し\nそれでも首位はコロンビア"],
                ["コロンビア、スコアレスでも強さを示しました！ ポルトガルとゼロ対ゼロ、グループK首位突破です。",
                 "主役の一人は右サイドのダニエル・ムニョス。強度と走力でポルトガルの前進を何度も止めました。",
                 "ポルトガルはロナウドまで良い形でボールが届かず、攻撃の迫力を出し切れません。",
                 "終盤にはコロンビアの幻ゴールもありましたが、結果はドロー。内容ではコロンビアが首位にふさわしい試合でした。"],
                ["コロンビア対ポルトガルは0-0。得点こそありませんでしたが、コロンビアが主導権を握りグループK首位突破。", "ポルトガルも2位で決勝トーナメントへ進みます。"],
                "#コロンビア代表 #ポルトガル代表 #ダニエルムニョス #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "哥伦比亚锁定第一！",
                "0比0也有统治力\n压住葡萄牙",
                ["双方都进入淘汰赛", "哥伦比亚强度更高", "补时进球因越位取消"],
                ["穆尼奥斯右路持续施压\n限制葡萄牙推进", "葡萄牙很难找到C罗\n哥伦比亚机会更多", "桑切斯头球被判越位\n哥伦比亚仍拿到小组第一"],
                ["哥伦比亚用零比零证明强度！战平葡萄牙后，他们拿到小组K第一。", "右路的丹尼尔穆尼奥斯非常关键，用跑动和对抗不断限制葡萄牙推进。", "葡萄牙很难把球舒服地送到C罗脚下，进攻始终缺少连续威胁。", "补时阶段哥伦比亚一度破门但被判越位。即使如此，哥伦比亚的表现也配得上小组第一。"],
                ["哥伦比亚0比0战平葡萄牙，以小组K第一晋级。", "葡萄牙排名第二出线，但进攻状态仍需要提升。"],
                "#哥伦比亚队 #葡萄牙队 #丹尼尔穆尼奥斯 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Colombia take top spot!",
                "0-0 DRAW\nCOLOMBIA WIN GROUP K",
                ["Both sides advance", "Colombia had the stronger rhythm", "A late header was ruled out"],
                ["Munoz kept Colombia aggressive\nPortugal struggled to progress wide", "Ronaldo was kept quiet\nColombia had the cleaner threat", "Sanchez thought he had won it late\nBut the flag kept it nil-nil"],
                ["Colombia showed control even without a goal! A nil-nil draw with Portugal sends them through as Group K winners.", "Daniel Munoz helped set the tone on the right side, matching intensity with constant forward pressure.", "Portugal could not get Cristiano Ronaldo into the game often enough, and their attack lacked rhythm.", "Davinson Sanchez had a late header ruled out, but Colombia still take first place. Portugal move on in second."],
                ["Colombia drew 0-0 with Portugal and finished top of Group K. Portugal also advance, but Colombia looked the sharper side.", "A tense, tactical scoreless draw."],
                "#Colombia #Portugal #DanielMunoz #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "DR CONGO v UZBEKISTAN",
        "number": "76",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventysixth_post_dr_congo_uzbekistan",
        "score": "DR CONGO 3-1 UZBEKISTAN",
        "short_score": {"ja": "DRコンゴ 3-1 ウズベキスタン", "zh": "刚果民主共和国 3-1 乌兹别克斯坦", "en": "DR Congo 3-1 Uzbekistan"},
        "hero_name": "YOANE WISSA",
        "hero_asset": ASSET_DIR / "yoane_wissa_dr_congo.jpg",
        "hero_credit": "Photo: Антон Зайцев / CC BY-SA 3.0",
        "fallback_icon": ASSET_DIR / "congo_badge.png",
        "accent": (255, 213, 65),
        "secondary": (20, 86, 190),
        "events": [("1H", "SHOMURODOV"), ("68'", "WISSA PEN"), ("78'", "MAYELE"), ("90+?", "WISSA")],
        "pitch_events": [("WISSA PEN", (0.74, 0.52), (0.94, 0.50), "accent"), ("MAYELE RUN", (0.56, 0.62), (0.94, 0.48), "accent"), ("LATE SEAL", (0.80, 0.36), (0.94, 0.48), "white")],
        "stats": [("3-1", "FINAL"), ("2", "WISSA"), ("R32", "ENGLAND"), ("1st", "WC WIN")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/27/dr-congo-v-uzbekistan-world-cup-2026-live",
            "Yoane Wissa image: https://commons.wikimedia.org/wiki/File:CAN_2023RD_Congo_2-1_Guin%C3%A9e_9939_(cropped).jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "DRコンゴ、歴史的逆転！",
                "ウィサ2発\n初勝利で32強へ",
                ["前半はウズベキスタン先制", "68分、ウィサがPKで同点", "マイェレ、ウィサで突き放す"],
                ["ショムロドフに先制を許す\nしかし後半に一気に流れを変える", "ウィサのPKで同点\nマイェレが背後を突いて逆転", "最後もウィサが仕上げる\nDRコンゴがW杯初勝利"],
                ["DRコンゴ、歴史を動かしました！ ウズベキスタンに三対一で逆転勝利、決勝トーナメント進出です。",
                 "前半はショムロドフに先制を許しましたが、後半の圧力は別物でした。",
                 "六十八分、ヨアン・ウィサがPKを沈めて同点。さらにマイェレが勝ち越し、流れを完全につかみます。",
                 "最後もウィサが決めて二発。ワールドカップ初勝利で、次はイングランドとの大一番です。"],
                ["DRコンゴがウズベキスタンに3-1で逆転勝利。ウィサ2発、マイェレのゴールでW杯初勝利。", "次はイングランドとの決勝トーナメントです。"],
                "#DRコンゴ代表 #ウズベキスタン代表 #ヨアンウィサ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "刚果民主共和国历史逆转！",
                "维萨双响\n首次世界杯胜利",
                ["上半场先丢球", "第68分钟点球扳平", "下半场连进三球晋级"],
                ["舒穆罗多夫先开纪录\n但下半场局势彻底改变", "维萨点球扳平\n马耶莱反超比分", "最后维萨再进一球\n刚果民主共和国历史性晋级"],
                ["刚果民主共和国创造历史！三比一逆转乌兹别克斯坦，拿到世界杯首胜并进入淘汰赛。", "上半场他们被舒穆罗多夫先进一球，但下半场完全换了节奏。", "第六十八分钟，约阿内维萨点球扳平。随后马耶莱完成反超。", "补时阶段维萨再进一球完成双响。下一轮，他们将挑战英格兰。"],
                ["刚果民主共和国3比1逆转乌兹别克斯坦。维萨梅开二度，马耶莱打进反超球。", "这是他们的世界杯首胜，也是通向32强的一夜。"],
                "#刚果民主共和国队 #乌兹别克斯坦队 #维萨 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "DR Congo make history!",
                "WISSA DOUBLE\nFIRST WORLD CUP WIN",
                ["Uzbekistan led at halftime", "Wissa levelled from the spot", "Mayele and Wissa finished it"],
                ["Shomurodov gave Uzbekistan hope\nBut the second half belonged to Congo", "Wissa converted the penalty\nMayele attacked the space for the lead", "Wissa sealed it late\nDR Congo head for England"],
                ["DR Congo have made history! A three-one comeback over Uzbekistan gives them a first World Cup win and a place in the knockouts.", "Uzbekistan led through Eldor Shomurodov, but Congo changed the rhythm after halftime.", "Yoane Wissa levelled from the penalty spot in the sixty eighth minute, then Fiston Mayele put Congo in front.", "Wissa struck again late. The Leopards move on, and England are next."],
                ["DR Congo beat Uzbekistan 3-1 with Yoane Wissa scoring twice and Fiston Mayele adding the winner.", "A first World Cup win, and a knockout tie with England."],
                "#DRCongo #Uzbekistan #YoaneWissa #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "ALGERIA v AUSTRIA",
        "number": "77",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventyseventh_post_algeria_austria",
        "score": "ALGERIA 3-3 AUSTRIA",
        "short_score": {"ja": "アルジェリア 3-3 オーストリア", "zh": "阿尔及利亚 3-3 奥地利", "en": "Algeria 3-3 Austria"},
        "hero_name": "RIYAD MAHREZ",
        "hero_asset": ASSET_DIR / "riyad_mahrez_algeria.jpg",
        "hero_credit": "Photo: Clément Bucco-Lechat / CC BY-SA 3.0",
        "fallback_icon": ASSET_DIR / "algeria_badge.png",
        "accent": (0, 158, 92),
        "secondary": (220, 35, 45),
        "events": [("28'", "ARNAUTOVIC"), ("1H", "BELGHALI"), ("2H", "SABITZER"), ("90+4'", "MAHREZ"), ("90+5'", "KALAJDZIC")],
        "pitch_events": [("MAHREZ SET", (0.66, 0.44), (0.94, 0.48), "accent"), ("AUSTRIA REPLY", (0.36, 0.58), (0.06, 0.50), "white"), ("STOPPAGE CHAOS", (0.78, 0.30), (0.94, 0.48), "accent")],
        "stats": [("3-3", "FINAL"), ("90+4", "MAHREZ"), ("90+5", "KALAJDZIC"), ("BOTH", "THROUGH")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/28/fifa-world-cup-2026-live-algeria-v-austria-updates-alg-vs-aut-group-j-match-score-latest",
            "Riyad Mahrez image: https://commons.wikimedia.org/wiki/File:Alg%C3%A9rie_-_Arm%C3%A9nie_-_20140531_-_Riyad_Mahrez_(cropped).jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "後半AT、地獄の2分！",
                "マフレズ勝ち越し\n直後に同点、両者突破",
                ["オーストリアが先制", "マフレズが終盤に主役へ", "カライジッチが執念の同点"],
                ["アルナウトビッチ、ザビッツァーで先行\nアルジェリアも粘って追う", "後半ATにマフレズが勝ち越し\nイラン突破の可能性まで生まれる", "しかし直後にカライジッチ\n3-3で両者が決勝Tへ"],
                ["アルジェリア対オーストリア、ラスト二分があまりに劇的でした！ 三対三、両者が決勝トーナメントへ進みます。",
                 "オーストリアはアルナウトビッチとザビッツァーでリード。アルジェリアも粘り、試合は最後まで読めません。",
                 "後半アディショナルタイム、リヤド・マフレズが勝ち越し弾。この瞬間、オーストリアは敗退の危機に落ちました。",
                 "しかし直後、カライジッチが同点弾。わずか一分で運命が反転する、今大会屈指のドラマでした。"],
                ["アルジェリア対オーストリアは3-3。マフレズが後半ATに勝ち越すも、直後にカライジッチが同点。", "両チームが決勝トーナメントへ進む、衝撃の終盤劇でした。"],
                "#アルジェリア代表 #オーストリア代表 #リヤドマフレズ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "补时两分钟，命运反转！",
                "马赫雷斯反超\n奥地利立刻追平",
                ["奥地利先取得领先", "马赫雷斯补时改写局势", "卡拉季奇完成救命球"],
                ["阿瑙托维奇和萨比策进球\n奥地利一度掌握主动", "补时阶段马赫雷斯破门\n奥地利瞬间掉到悬崖边", "一分钟后卡拉季奇扳平\n三比三，两队一起晋级"],
                ["阿尔及利亚和奥地利踢出疯狂结局！三比三，两队都进入淘汰赛。", "奥地利先靠阿瑙托维奇和萨比策建立优势，但阿尔及利亚一直没有放弃。", "补时阶段，里亚德马赫雷斯打进反超球，那一刻奥地利几乎要出局。", "但一分钟后，卡拉季奇完成扳平。命运在最后时刻连续反转。"],
                ["阿尔及利亚3比3战平奥地利。马赫雷斯补时反超，卡拉季奇马上扳平。", "这场平局让两队都进入淘汰赛。"],
                "#阿尔及利亚队 #奥地利队 #马赫雷斯 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Two minutes of madness!",
                "MAHREZ STRIKES\nKALAJDZIC ANSWERS",
                ["Austria led twice", "Mahrez changed the table late", "Kalajdzic saved Austria"],
                ["Austria had control for long spells\nAlgeria refused to disappear", "Mahrez scored in stoppage time\nAustria were suddenly on the brink", "Kalajdzic answered immediately\nThree-three sends both sides through"],
                ["Algeria and Austria produced pure stoppage-time chaos! A three-three draw sends both teams into the knockouts.", "Austria led through Marko Arnautovic and Marcel Sabitzer, but Algeria kept finding a way back.", "In the ninety fourth minute, Riyad Mahrez scored a goal that briefly put Austria on the edge of elimination.", "One minute later, Sasa Kalajdzic answered. The table flipped again, and both teams survived."],
                ["Algeria drew 3-3 with Austria after a wild stoppage-time finish. Mahrez put Algeria ahead, then Kalajdzic equalized moments later.", "Both teams advance from Group J."],
                "#Algeria #Austria #RiyadMahrez #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "JORDAN v ARGENTINA",
        "number": "78",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventyeighth_post_argentina_jordan",
        "score": "ARGENTINA 3-1 JORDAN",
        "short_score": {"ja": "アルゼンチン 3-1 ヨルダン", "zh": "阿根廷 3-1 约旦", "en": "Argentina 3-1 Jordan"},
        "hero_name": "LIONEL MESSI",
        "hero_asset": ASSET_DIR / "lionel_messi_cc.jpg",
        "hero_credit": "Photo: Кирилл Венедиктов / CC BY-SA 3.0",
        "fallback_icon": ASSET_DIR / "argentina_badge.png",
        "accent": (110, 190, 235),
        "secondary": (255, 255, 255),
        "events": [("1H", "LO CELSO"), ("31'", "LAUTARO PEN"), ("2H", "AL-TAAMARI"), ("2H", "MESSI FK")],
        "pitch_events": [("LO CELSO FK", (0.64, 0.34), (0.94, 0.48), "accent"), ("MESSI LOW FK", (0.58, 0.58), (0.94, 0.50), "accent"), ("JORDAN REPLY", (0.32, 0.54), (0.06, 0.48), "white")],
        "stats": [("3-1", "FINAL"), ("6", "MESSI GOALS"), ("9", "ARG POINTS"), ("CPV", "NEXT")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/28/fifa-world-cup-2026-live-jordan-v-argentina-updates-jor-vs-arg-group-j-match-score-latest",
            "Lionel Messi image: https://commons.wikimedia.org/wiki/File:Lionel_Messi_20180626.jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "メッシ、また決めた！",
                "途中出場からFK弾\nアルゼンチン3連勝",
                ["ロセルソがFKで先制", "ラウタロがPKで追加点", "メッシが低いFKで仕上げる"],
                ["主力温存でもアルゼンチンが支配\nロセルソのFKで流れを作る", "ヨルダンはターマリが一矢\n初出場で最後まで戦った", "最後はメッシの低弾道FK\n6得点で得点王争い独走"],
                ["アルゼンチン、三連勝で堂々の首位突破です！ ヨルダンを三対一、最後はメッシがまた決めました。",
                 "ロセルソのフリーキック、ラウタロのPKでリードを広げ、主力を休ませても試合をコントロールします。",
                 "ヨルダンもターマリが一点を返し、初出場の大会で最後まで意地を見せました。",
                 "しかし締めはメッシ。途中出場から低いフリーキックを沈め、今大会六点目。次はカーボベルデとの決勝トーナメントです。"],
                ["アルゼンチンがヨルダンに3-1で勝利。ロセルソ、ラウタロ、そしてメッシのFK弾。", "3連勝でグループJ首位、次はカーボベルデと対戦です。"],
                "#アルゼンチン代表 #ヨルダン代表 #メッシ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "梅西替补也能决定比赛！",
                "任意球破门\n阿根廷三连胜",
                ["洛塞尔索任意球领先", "劳塔罗点球扩大比分", "梅西低射任意球锁定"],
                ["阿根廷轮换仍然掌控比赛\n洛塞尔索打开局面", "约旦由塔马里追回一球\n世界杯首秀留下尊严", "梅西替补登场完成进球\n阿根廷九分头名出线"],
                ["阿根廷三连胜收官！三比一击败约旦，梅西替补登场依然进球。", "洛塞尔索用任意球打开局面，劳塔罗点球扩大比分，阿根廷轮换阵容仍然稳定。", "约旦由塔马里追回一球，他们的世界杯首秀虽然结束，但留下了斗志。", "最后梅西用低射任意球锁定胜局。本届第六球，阿根廷小组第一进入淘汰赛。"],
                ["阿根廷3比1击败约旦。洛塞尔索、劳塔罗和梅西先后破门。", "阿根廷三战全胜，下一轮对阵佛得角。"],
                "#阿根廷队 #约旦队 #梅西 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Messi scores again!",
                "LOW FREE-KICK\nARGENTINA GO PERFECT",
                ["Lo Celso opened from a free-kick", "Lautaro converted the penalty", "Messi sealed it off the bench"],
                ["Argentina rotated heavily\nBut still controlled the match", "Jordan fought back through Al-Taamari\nA proud end to their debut", "Messi came on and scored again\nSix goals in the tournament"],
                ["Argentina finish perfect! A three-one win over Jordan gives them three wins from three.", "Giovani Lo Celso opened the scoring from a free-kick, and Lautaro Martinez converted from the spot.", "Jordan showed pride through Musa Al-Taamari, scoring again in their debut World Cup campaign.", "Then Lionel Messi came off the bench and buried a low free-kick. Six goals in the tournament, and Cape Verde are next."],
                ["Argentina beat Jordan 3-1 as Lo Celso, Lautaro Martinez and Lionel Messi scored.", "Three wins from three, and Cape Verde await in the knockouts."],
                "#Argentina #Jordan #LionelMessi #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "CROATIA v GHANA",
        "number": "79",
        "out_dir": ROOT / "outputs" / "worldcup_iq_seventyninth_post_croatia_ghana",
        "score": "CROATIA 2-1 GHANA",
        "short_score": {"ja": "クロアチア 2-1 ガーナ", "zh": "克罗地亚 2-1 加纳", "en": "Croatia 2-1 Ghana"},
        "hero_name": "NIKOLA VLASIC",
        "hero_asset": ASSET_DIR / "nikola_vlasic_croatia.jpg",
        "hero_credit": "Photo: Кирилл Венедиктов / CC BY-SA 3.0",
        "fallback_icon": ASSET_DIR / "croatia_badge.png",
        "accent": (220, 35, 45),
        "secondary": (20, 74, 160),
        "events": [("31'", "SUCIC"), ("73'", "LUCKASSEN"), ("83'", "VLASIC"), ("FT", "BOTH THROUGH")],
        "pitch_events": [("SUCIC RANGE", (0.50, 0.52), (0.94, 0.48), "accent"), ("GHANA REPLY", (0.34, 0.58), (0.06, 0.50), "white"), ("VLASIC WINNER", (0.72, 0.38), (0.94, 0.48), "accent")],
        "stats": [("2-1", "FINAL"), ("83'", "VLASIC"), ("2nd", "CROATIA"), ("R32", "BOTH")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jun/28/croatia-ghana-world-cup-group-l-match-report",
            "Nikola Vlasic image: https://commons.wikimedia.org/wiki/File:Nikola_Vla%C5%A1i%C4%87.jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "クロアチア、土壇場2位！",
                "ブラシッチ決勝弾\nガーナも3位突破",
                ["31分、スチッチのミドル", "73分、ガーナが同点", "83分、ブラシッチが決める"],
                ["スチッチの一撃でクロアチア先制\n雨の中で試合を動かす", "ガーナはルッカセンが同点\n3位突破へ意地を見せる", "最後はモドリッチのパスからブラシッチ\nクロアチアが2位を奪う"],
                ["クロアチア、最後に二位をもぎ取りました！ ガーナを二対一、決勝点はニコラ・ブラシッチです。",
                 "三十一分、スチッチのミドルで先制。クロアチアは雨の中でもボールを握り、試合を進めました。",
                 "ガーナも七十三分にルッカセンが同点。三位突破へ向けて、最後まで強い反撃を見せます。",
                 "しかし八十三分、モドリッチのパスからブラシッチが決勝弾。両チーム突破ですが、順位を決める大きな一撃でした。"],
                ["クロアチアがガーナに2-1で勝利。スチッチ先制、ルッカセン同点、83分にブラシッチが決勝弾。", "クロアチアは2位、ガーナも3位で決勝トーナメントへ進みます。"],
                "#クロアチア代表 #ガーナ代表 #ニコラブラシッチ #モドリッチ #ワールドカップ",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "克罗地亚抢下第二！",
                "弗拉希奇绝杀\n加纳也晋级",
                ["第31分钟苏契奇远射", "第73分钟加纳追平", "第83分钟弗拉希奇制胜"],
                ["苏契奇远射打破僵局\n克罗地亚控制节奏", "加纳由卢卡森扳平\n保住三名出线希望", "莫德里奇送出关键传球\n弗拉希奇完成制胜"],
                ["克罗地亚最后时刻抢到小组第二！二比一击败加纳，弗拉希奇打进制胜球。", "第三十一分钟，苏契奇远射破门，克罗地亚在雨战中先取得优势。", "加纳第七十三分钟由卢卡森扳平，球队也在为三名出线拼到底。", "第八十三分钟，莫德里奇送出关键传球，尼科拉弗拉希奇完成最后一击。两队都晋级，但克罗地亚拿到第二。"],
                ["克罗地亚2比1击败加纳。苏契奇先开纪录，卢卡森扳平，弗拉希奇第83分钟制胜。", "克罗地亚第二，加纳第三，两队都进入淘汰赛。"],
                "#克罗地亚队 #加纳队 #弗拉希奇 #莫德里奇 #世界杯",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Croatia snatch second!",
                "VLASIC WINNER\nBOTH SIDES ADVANCE",
                ["Sucic struck from range", "Ghana levelled late", "Vlasic won it in the 83rd"],
                ["Croatia took control through Sucic\nThe long-range shot broke the match open", "Luckassen equalized for Ghana\nTheir knockout hopes stayed alive", "Modric found the pass\nVlasic delivered second place"],
                ["Croatia grabbed second place at the end! A two-one win over Ghana, with Nikola Vlasic scoring the decisive goal.", "Petar Sucic opened the scoring from range in the thirty first minute, giving Croatia control in the rain.", "Ghana answered through Derrick Luckassen in the seventy third, and they still had enough to advance from third.", "But Luka Modric found the final pass, and Vlasic finished in the eighty third. Both go through, but Croatia take second."],
                ["Croatia beat Ghana 2-1. Sucic scored first, Luckassen equalized, and Nikola Vlasic won it in the 83rd minute.", "Croatia finish second, Ghana advance from third."],
                "#Croatia #Ghana #NikolaVlasic #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "PANAMA v ENGLAND",
        "number": "80",
        "out_dir": ROOT / "outputs" / "worldcup_iq_eightieth_post_panama_england",
        "score": "ENGLAND 2-0 PANAMA",
        "short_score": {"ja": "イングランド 2-0 パナマ", "zh": "英格兰 2-0 巴拿马", "en": "England 2-0 Panama"},
        "hero_name": "JUDE BELLINGHAM",
        "hero_asset": ASSET_DIR / "jude_bellingham_england_action.jpg",
        "hero_credit": "Photo: Кирилл Венедиктов / CC BY-SA 3.0",
        "fallback_icon": ASSET_DIR / "england_badge.png",
        "accent": (255, 255, 255),
        "secondary": (220, 35, 45),
        "events": [("62'", "BELLINGHAM"), ("67'", "KANE"), ("1st", "GROUP L"), ("R32", "DR CONGO")],
        "pitch_events": [("SAKA CORNER", (0.82, 0.20), (0.94, 0.48), "accent"), ("BELLINGHAM VOLLEY", (0.72, 0.50), (0.94, 0.50), "accent"), ("KANE HEADER", (0.78, 0.34), (0.94, 0.48), "white")],
        "stats": [("2-0", "FINAL"), ("62'", "JUDE"), ("67'", "KANE"), ("1st", "GROUP L")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jun/27/england-panama-world-cup-group-l-match-report",
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/27/panama-v-england-world-cup-2026-live-updates",
            "Jude Bellingham image: https://commons.wikimedia.org/wiki/File:Jude_Bellingham_England_2022.jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "ベリンガム、均衡を破る！",
                "62分先制\nケイン記録弾で首位通過",
                ["前半はパナマが粘る", "62分、ベリンガムが低いボレー", "67分、ケインが頭で追加点"],
                ["サカのCKからこぼれを狙う\nベリンガムが試合を開く", "左サイドの突破から正確クロス\nケインが代表W杯最多弾へ", "2-0でグループL首位\n次はDRコンゴ戦"],
                ["イングランド、苦しみながらも首位突破です！ パナマを二対ゼロ、主役はジュード・ベリンガムでした。",
                 "前半は重い展開。それでも六十二分、サカのコーナーからベリンガムが低いボレーを突き刺します。",
                 "さらに六十七分、ケインがヘディングで追加点。イングランド男子のワールドカップ最多得点記録も更新しました。",
                 "内容には課題もありますが、結果は首位通過。次はDRコンゴ、ここからが本当の勝負です。"],
                ["イングランドがパナマに2-0で勝利。62分ベリンガム、67分ケイン。", "グループL首位で突破し、次はDRコンゴと対戦します。"],
                "#イングランド代表 #パナマ代表 #ベリンガム #ハリーケイン #ワールドカップ",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "贝林厄姆打破僵局！",
                "英格兰2比0\n小组第一晋级",
                ["上半场进攻受阻", "第62分钟贝林厄姆破门", "第67分钟凯恩头球扩大"],
                ["萨卡角球制造机会\n贝林厄姆低射打破僵局", "边路推进后传中精准\n凯恩头球完成纪录进球", "英格兰小组第一\n下一轮面对刚果民主共和国"],
                ["英格兰拿到小组第一！二比零击败巴拿马，贝林厄姆再次站出来。", "上半场局面并不顺，但第六十二分钟，萨卡角球制造机会，贝林厄姆低射破门。", "五分钟后，凯恩头球扩大比分，也刷新英格兰男子世界杯进球纪录。", "表现仍有需要提高的地方，但结果足够关键。英格兰下一轮面对刚果民主共和国。"],
                ["英格兰2比0击败巴拿马。贝林厄姆第62分钟破门，凯恩第67分钟头球得分。", "英格兰小组第一晋级，下一轮对阵刚果民主共和国。"],
                "#英格兰队 #巴拿马队 #贝林厄姆 #凯恩 #世界杯",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Bellingham breaks it open!",
                "ENGLAND TOP GROUP L\nKANE SETS RECORD",
                ["Panama held out early", "Bellingham struck in the 62nd", "Kane headed in five minutes later"],
                ["Saka's corner created the chance\nBellingham steered home the volley", "The second came from a precise cross\nKane made England history", "Two-nil and top of Group L\nDR Congo wait next"],
                ["England are through as Group L winners! A two-nil win over Panama was unlocked by Jude Bellingham.", "The first half was slow, but in the sixty second minute, Bellingham guided in a low volley from Bukayo Saka's corner.", "Five minutes later, Harry Kane headed in the second and became England's leading men's World Cup scorer.", "The performance was not perfect, but the result is clear. England top the group and face DR Congo next."],
                ["England beat Panama 2-0. Jude Bellingham scored in the 62nd minute, and Harry Kane added the second five minutes later.", "England top Group L and move on to face DR Congo."],
                "#England #Panama #JudeBellingham #HarryKane #WorldCup",
            ),
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 25")
    payload = {
        "date_jst": "2026-06-28",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.theguardian.com/football/2026/jun/28/colombia-portugal-world-cup-group-k-match-report",
            "https://www.theguardian.com/football/live/2026/jun/27/dr-congo-v-uzbekistan-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/28/fifa-world-cup-2026-live-algeria-v-austria-updates-alg-vs-aut-group-j-match-score-latest",
            "https://www.theguardian.com/football/live/2026/jun/28/fifa-world-cup-2026-live-jordan-v-argentina-updates-jor-vs-arg-group-j-match-score-latest",
            "https://www.theguardian.com/football/2026/jun/28/croatia-ghana-world-cup-group-l-match-report",
            "https://www.theguardian.com/football/2026/jun/27/england-panama-world-cup-group-l-match-report",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day25_fixture_verification.json"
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
