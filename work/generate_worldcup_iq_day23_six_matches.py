import json
import sys
from pathlib import Path

import generate_worldcup_iq_day15_other_matches as gen
from video_rules import validate_expected_fixture_scope


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "work" / "match_assets" / "worldcup_iq_day23_six_matches"
REQUIRED_HASHTAGS = "\n\n#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3 #tiktoksoccercampaign #soccertiktok"

EXPECTED_TODAY_FIXTURES = {
    "ECUADOR v GERMANY",
    "CURACAO v COTE D'IVOIRE",
    "JAPAN v SWEDEN",
    "TUNISIA v NETHERLANDS",
    "TURKEY v USA",
    "PARAGUAY v AUSTRALIA",
}

gen.DAY = "DAY 23"
gen.REQUIRED_HASHTAGS = REQUIRED_HASHTAGS
gen.VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "選手名は自然な日本語読みで明瞭に読んでください。"
    ),
    "zh": (
        "请使用明亮、有热量、清晰的中文体育主持人口吻。"
        "节奏要像世界杯赛后重点节目，制造期待感，但不要嘶喊或过快。"
        "开头第一句要特别有冲击力，球员名请自然清楚地发音。"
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
        "fixture": "ECUADOR v GERMANY",
        "number": "63",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtythird_post_ecuador_germany",
        "score": "ECUADOR 2-1 GERMANY",
        "short_score": {"ja": "エクアドル 2-1 ドイツ", "zh": "厄瓜多尔 2-1 德国", "en": "Ecuador 2-1 Germany"},
        "hero_name": "GONZALO PLATA",
        "hero_asset": ASSET_DIR / "ecuador_plata_hook.png",
        "fallback_icon": ASSET_DIR / "ecuador_badge.png",
        "accent": (255, 218, 45),
        "secondary": (20, 74, 190),
        "events": [("2'", "SANE"), ("9'", "ANGULO"), ("77'", "PLATA"), ("FT", "ECUADOR THROUGH")],
        "pitch_events": [("SANE EARLY", (0.28, 0.44), (0.94, 0.48), "white"), ("ANGULO ANSWER", (0.62, 0.55), (0.94, 0.50), "accent"), ("PLATA CK", (0.86, 0.16), (0.94, 0.48), "accent")],
        "stats": [("2-1", "FINAL"), ("9'", "ANGULO"), ("77'", "PLATA"), ("R32", "ECUADOR")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/25/germany-v-ecuador-world-cup-2026-live",
            "ESPN report: https://www.espn.com/soccer/story/_/id/49178092/ecuador-vs-germany-live-world-cup-2026-updates-score-result-commentary",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "エクアドル、崖っぷち突破！",
                "プラタ決勝弾\nドイツ撃破で32強へ",
                ["2分に失点、9分に即反撃", "77分、CKからプラタが決める", "3位通過争いを一気に突破"],
                ["開始2分、サネに先制を許す\nでも9分、アンギュロが同点弾", "後半77分、セットプレーから勝負\nプラタが押し込み歴史的逆転", "王者級ドイツを倒して2-1\nエクアドルが決勝Tへ望みをつなぐ"],
                [
                    "エクアドルが、土壇場でワールドカップを動かしました！ ドイツを二対一で倒し、決勝トーナメントへ大きく前進です。",
                    "開始二分、サネにいきなり先制を許します。ですが九分、アンギュロが素早く同点。ここで試合の空気を取り戻しました。",
                    "勝負を決めたのは七十七分。コーナーキックの流れからゴンサロ・プラタが押し込み、エクアドルが逆転に成功します。",
                    "ドイツは首位通過を決めていましたが、この敗戦は大きな警告。エクアドルは勝ち切る力を世界へ示しました。",
                ],
                ["エクアドルがドイツを2-1で撃破。2分に失点してから、9分アンギュロ、77分プラタで逆転。", "3位通過争いを一気に押し上げる、熱すぎる勝利でした。"],
                "#エクアドル代表 #ドイツ代表 #ゴンサロプラタ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "厄瓜多尔完成逆袭！",
                "普拉塔制胜\n2比1击败德国",
                ["第2分钟先丢球", "第77分钟角球改写命运", "厄瓜多尔冲进淘汰赛希望区"],
                ["萨内早早破门\n但安古洛迅速扳平", "下半场角球制造混乱\n普拉塔完成致命一击", "从绝境到胜利\n厄瓜多尔把主动权抢回来"],
                ["厄瓜多尔打出本轮最大冲击！他们二比一逆转德国，把晋级希望牢牢抓住。", "开场第二分钟，萨内率先进球。但第九分钟，安古洛立刻回应，厄瓜多尔没有被打垮。", "第七十七分钟，角球进攻制造机会，贡萨洛普拉塔把球送进球门，完成反超。", "德国已经锁定小组第一，但这场失利敲响警钟。厄瓜多尔则证明，他们还有继续向前的力量。"],
                ["厄瓜多尔2比1逆转德国。安古洛扳平，普拉塔第77分钟完成制胜。", "从绝境到希望，这是一场足够热血的晋级战。"],
                "#厄瓜多尔队 #德国队 #普拉塔 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Ecuador shock Germany!",
                "PLATA WINNER\nECUADOR STAY ALIVE",
                ["Sane struck after two minutes", "Plata finished the corner", "Ecuador force their way through"],
                ["Germany landed the first punch\nAngulo answered almost immediately", "The set piece changed everything\nPlata turned pressure into the winner", "A 2-1 comeback over Germany\nEcuador keep the dream alive"],
                ["Ecuador have shaken the group! A two-one comeback over Germany keeps their World Cup alive.", "Germany struck after just two minutes through Leroy Sane, but Ecuador answered quickly. Angulo made it one-one in the ninth minute.", "The decisive moment came in the seventy seventh minute. A corner created chaos, and Gonzalo Plata finished the move.", "Germany still top the group, but Ecuador leave with belief, momentum, and a knockout-stage lifeline."],
                ["Ecuador came from behind to beat Germany 2-1. Angulo answered Sane early, then Gonzalo Plata won it from a second-half corner.", "A huge result in the third-place race."],
                "#Ecuador #Germany #GonzaloPlata #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "CURACAO v COTE D'IVOIRE",
        "number": "64",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtyfourth_post_curacao_ivory_coast",
        "score": "COTE D'IVOIRE 2-0 CURACAO",
        "short_score": {"ja": "コートジボワール 2-0 キュラソー", "zh": "科特迪瓦 2-0 库拉索", "en": "Cote d'Ivoire 2-0 Curacao"},
        "hero_name": "NICOLAS PEPE",
        "hero_asset": ASSET_DIR / "ivory_pepe_hook.png",
        "fallback_icon": ASSET_DIR / "ivory_badge.png",
        "accent": (255, 124, 38),
        "secondary": (0, 138, 80),
        "events": [("1H", "PEPE"), ("2H", "PEPE"), ("FT", "FIRST KO"), ("R32", "IVORY COAST")],
        "pitch_events": [("PEPE RUN", (0.60, 0.56), (0.94, 0.48), "accent"), ("RIGHT SIDE", (0.72, 0.32), (0.94, 0.50), "accent"), ("ROOM TESTED", (0.38, 0.62), (0.94, 0.48), "white")],
        "stats": [("2", "PEPE GOALS"), ("2-0", "FINAL"), ("2nd", "GROUP E"), ("R32", "FIRST TIME")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/25/curacao-v-cote-divoire-world-cup-2026-live",
            "Guardian report: https://www.theguardian.com/football/2026/jun/25/pepe-at-the-double-as-cote-divoire-beat-curacao-and-claim-place-in-last-32",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "ペペ2発、歴史を開く！",
                "ニコラ・ペペ連発\nコートジボワール初の32強",
                ["ペペが試合を動かす", "キュラソーの粘りを断ち切る", "ついに初の決勝T進出"],
                ["決定機で迷わない\nペペがゴール前で仕事を完遂", "キュラソーも前へ出るが\n最後の精度でコートジボワール", "2-0で歴史的勝利\nアフリカ勢の勢いを示した"],
                ["コートジボワールが、ついに歴史の扉を開きました！ キュラソーを二対ゼロで下し、初の決勝トーナメント進出です。",
                 "主役はニコラ・ペペ。チャンスを逃さず二発。派手さだけでなく、必要な場面で決める冷静さが光りました。",
                 "キュラソーも最後まで粘りましたが、ゴール前の精度と試合管理ではコートジボワールが上回りました。",
                 "グループE二位通過。ここから先は一発勝負、勢いに乗るオレンジの突破力に注目です。"],
                ["コートジボワールがキュラソーを2-0で撃破。ニコラ・ペペの2ゴールで、初の決勝トーナメント進出を決めました。", "アフリカ勢の勢いを感じる、歴史的な一勝です。"],
                "#コートジボワール代表 #キュラソー代表 #ニコラペペ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "佩佩双响，历史诞生！",
                "科特迪瓦2比0\n首次晋级淘汰赛",
                ["佩佩打开局面", "库拉索拼到最后", "科特迪瓦创造历史"],
                ["关键机会毫不犹豫\n佩佩完成终结", "库拉索有反击也有韧性\n但最后一脚差了一点", "二比零，历史性晋级\n科特迪瓦进入32强"],
                ["科特迪瓦创造历史！二比零击败库拉索，队史首次进入世界杯淘汰赛。", "尼古拉佩佩就是主角。两次机会，两次终结，他把比赛带向科特迪瓦。", "库拉索踢得很顽强，也制造过威胁，但禁区里的效率决定了胜负。", "小组第二晋级，科特迪瓦带着信心进入淘汰赛。接下来，他们会更危险。"],
                ["科特迪瓦2比0击败库拉索。尼古拉佩佩梅开二度，帮助球队首次进入世界杯淘汰赛。", "这是历史性的一夜。"],
                "#科特迪瓦队 #库拉索队 #尼古拉佩佩 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Pepe makes history!",
                "PEPE DOUBLE\nIVORY COAST THROUGH",
                ["Pepe supplied the finish", "Curacao fought bravely", "A first knockout berth"],
                ["Two ruthless finishes\nPepe turned pressure into history", "Curacao had moments\nBut the final action belonged to Ivory Coast", "Second in Group E\nCote d'Ivoire reach the knockouts"],
                ["Cote d'Ivoire have made history! A two-nil win over Curacao sends them to the World Cup knockouts for the first time.", "Nicolas Pepe was the headline. Two finishes, two huge moments, and the composure his team needed.", "Curacao kept fighting and gave this tournament a memorable debut, but Ivory Coast had the sharper edge in the box.", "Second in Group E, and now into the Round of thirty two. This team has momentum."],
                ["Cote d'Ivoire beat Curacao 2-0 as Nicolas Pepe scored twice to send them to the World Cup knockouts for the first time.", "Clinical, historic, and full of momentum."],
                "#IvoryCoast #Curacao #NicolasPepe #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "JAPAN v SWEDEN",
        "number": "65",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtyfifth_post_japan_sweden",
        "score": "JAPAN 1-1 SWEDEN",
        "short_score": {"ja": "日本 1-1 スウェーデン", "zh": "日本 1-1 瑞典", "en": "Japan 1-1 Sweden"},
        "hero_name": "DAIZEN MAEDA",
        "hero_asset": ASSET_DIR / "daizen_maeda_celtic_2024_cropped.jpg",
        "hero_credit": "Photo: JamesBoyes / CC BY 2.0",
        "fallback_icon": ASSET_DIR / "japan_badge.png",
        "accent": (230, 0, 56),
        "secondary": (28, 82, 180),
        "events": [("56'", "MAEDA"), ("61'", "ELANGA"), ("LATE", "SUZUKI SAVE"), ("R32", "BOTH THROUGH")],
        "pitch_events": [("MAEDA FINISH", (0.32, 0.54), (0.94, 0.49), "accent"), ("ELANGA SHOT", (0.65, 0.42), (0.94, 0.50), "white"), ("SUZUKI SAVE", (0.22, 0.34), (0.06, 0.48), "accent")],
        "stats": [("1-1", "FINAL"), ("56'", "MAEDA"), ("61'", "ELANGA"), ("R32", "BOTH")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/25/japan-v-sweden-world-cup-2026-live",
            "FOX highlights: https://www.foxsports.com/watch/fmc-h6c9m9cc34tjeh8o",
            "Daizen Maeda image: https://commons.wikimedia.org/wiki/File:Celtic-20240722-018_(cropped).jpg",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "日本、勝ち点1で突破！",
                "前田大然が先制\n鈴木彩艶が守り切る",
                ["56分、前田大然が走り込む", "61分、エランガの一撃", "最後は鈴木彩艶のビッグセーブ"],
                ["連動した崩しから前田大然\n日本が先制して流れをつかむ", "直後にエランガが強烈ミドル\nスウェーデンも一瞬で追いつく", "終盤の決定機を鈴木彩艶が阻止\n日本は2位で32強へ"],
                [
                    "日本代表、価値ある勝ち点一で決勝トーナメント進出です！ スウェーデンと一対一、苦しい時間を耐え切りました。",
                    "ごじゅうろっぷん、前田大然が連動した崩しに走り込み、先制ゴール。日本らしいテンポと背後への動きが出ました。",
                    "しかし六十一分、スウェーデンのエランガが強烈な一撃。わずか五分で同点に追いつかれ、試合は一気に緊迫します。",
                    "終盤はすずき ざいおんのビッグセーブが光りました。日本はグループ二位で突破、次はさらに大きな挑戦です。",
                ],
                ["日本はスウェーデンと1-1。前田大然の先制弾、エランガの同点弾、そして終盤の鈴木彩艶のセーブ。", "貴重な勝ち点1で、日本は決勝トーナメント進出です。"],
                "#日本代表 #スウェーデン代表 #前田大然 #鈴木彩艶 #ワールドカップ",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "日本拿到关键1分！",
                "前田大然破门\n日本晋级32强",
                ["第56分钟日本领先", "第61分钟瑞典回应", "最后靠门将守住平局"],
                ["连续配合打穿防线\n前田大然完成终结", "埃兰加远射扳平\n比赛突然进入高压", "铃木彩艳最后阶段关键扑救\n日本小组第二晋级"],
                ["日本队拿到关键一分！一比一战平瑞典，成功进入世界杯淘汰赛。", "第五十六分钟，前田大然插上完成破门，日本用速度和连动打出优势。", "但第六十一分钟，埃兰加用一脚精彩远射扳平比分，瑞典也锁住晋级资格。", "最后阶段，铃木彩艳做出关键扑救。日本小组第二出线，下一轮是真正的大考。"],
                ["日本1比1战平瑞典。前田大然先拔头筹，埃兰加远射扳平，铃木彩艳最后守住平局。", "日本拿到宝贵1分，晋级32强。"],
                "#日本队 #瑞典队 #前田大然 #铃木彩艳 #世界杯",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Japan are through!",
                "MAEDA STRIKES\nJAPAN HOLD ON",
                ["Maeda finished the team move", "Elanga hit back quickly", "Suzuki protected the point"],
                ["A sharp Japan move opened the game\nMaeda arrived to finish it", "Elanga answered with power\nSweden were level five minutes later", "A late Suzuki save mattered\nJapan advance in second place"],
                ["Japan are through! A one-one draw with Sweden gives them the point they needed.", "In the fifty sixth minute, Daizen Maeda finished a flowing move, turning Japan's speed and timing into the opening goal.", "Five minutes later, Anthony Elanga struck back for Sweden with a brilliant shot, and the pressure returned immediately.", "Late on, Zion Suzuki made the save Japan needed. One point, second place, and a knockout match ahead."],
                ["Japan drew 1-1 with Sweden and reached the knockout stage. Daizen Maeda scored first, Anthony Elanga answered, and Zion Suzuki protected the point late.", "A valuable result under pressure."],
                "#Japan #Sweden #DaizenMaeda #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "TUNISIA v NETHERLANDS",
        "number": "66",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtysixth_post_tunisia_netherlands",
        "score": "NETHERLANDS 3-1 TUNISIA",
        "short_score": {"ja": "オランダ 3-1 チュニジア", "zh": "荷兰 3-1 突尼斯", "en": "Netherlands 3-1 Tunisia"},
        "hero_name": "BRIAN BROBBEY",
        "hero_asset": ASSET_DIR / "netherlands_brobbey_hook.png",
        "fallback_icon": ASSET_DIR / "netherlands_badge.png",
        "accent": (255, 116, 0),
        "secondary": (16, 68, 150),
        "events": [("3'", "OWN GOAL"), ("7'", "BROBBEY"), ("2H", "MASTOURI"), ("2H", "VAN HECKE")],
        "pitch_events": [("DUMFRIES CROSS", (0.70, 0.30), (0.94, 0.48), "accent"), ("BROBBEY TAP-IN", (0.82, 0.56), (0.94, 0.50), "accent"), ("VAN HECKE", (0.64, 0.38), (0.94, 0.49), "white")],
        "stats": [("3-1", "FINAL"), ("7", "POINTS"), ("1st", "GROUP F"), ("R32", "MOROCCO")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/25/tunisia-v-netherlands-world-cup-2026-live",
            "ESPN final: https://www.espn.com/soccer/match/_/gameId/760472/netherlands-tunisia",
            "beIN Sports report: https://www.beinsports.com/en-us/soccer/fifa-world-cup-2026/articles/tunisia-1-3-netherlands-brobbey-on-target-as-koemans-side-seal-top-spot-in-group-f-2026-06-26",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "オランダ、首位突破！",
                "ブロビー弾\n3-1でグループF制圧",
                ["開始7分で2点リード", "チュニジア反撃も飲み込む", "7ポイントで首位通過"],
                ["右サイドから崩してオウンゴール\n直後にブロビーが押し込む", "後半にチュニジアが1点返す\nそれでもオランダは慌てない", "ファンヘッケが突き放す\n次はモロッコとの32強"],
                ["オランダがグループFを制圧です！ チュニジアを三対一で下し、七ポイントで首位通過を決めました。",
                 "開始三分に相手オウンゴールで先制。さらに七分、ブライアン・ブロビーが押し込み、序盤で試合を大きく傾けます。",
                 "チュニジアも後半にマストゥーリが一矢報いますが、オランダは揺らぎません。ファンヘッケが再び突き放しました。",
                 "大量得点を重ねたグループステージ。次はモロッコとの一発勝負、攻撃力の真価が問われます。"],
                ["オランダがチュニジアを3-1で下し、グループF首位通過。ブロビー、ファンヘッケが結果を出しました。", "次はモロッコとの32強、攻撃力がどこまで通用するか注目です。"],
                "#オランダ代表 #チュニジア代表 #ブライアンブロビー #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "荷兰锁定小组第一！",
                "布罗贝破门\n荷兰3比1突尼斯",
                ["开局7分钟两球领先", "突尼斯追回一球", "荷兰小组第一晋级"],
                ["右路传中制造乌龙\n布罗贝随后补刀", "突尼斯下半场扳回一球\n但荷兰很快稳住节奏", "范赫克扩大优势\n荷兰将对阵摩洛哥"],
                ["荷兰队锁定小组第一！三比一击败突尼斯，以七分结束小组赛。", "开场第三分钟，荷兰利用右路传中制造乌龙。第七分钟，布莱恩布罗贝门前补射，迅速扩大领先。", "突尼斯下半场追回一球，但荷兰没有慌乱。范赫克再次把分差拉开。", "小组赛进攻火力十足，接下来对阵摩洛哥，荷兰真正的考验开始了。"],
                ["荷兰3比1击败突尼斯，小组第一晋级。布罗贝继续进球，范赫克锁定胜局。", "下一轮面对摩洛哥，荷兰火力值得关注。"],
                "#荷兰队 #突尼斯队 #布罗贝 #世界杯 #足球解说",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Netherlands top Group F!",
                "BROBBEY SCORES\nDUTCH WIN THE GROUP",
                ["Two goals in seven minutes", "Tunisia answered after halftime", "Van Hecke restored control"],
                ["The right side created the opener\nBrobbey finished the second", "Tunisia found a response\nBut the Dutch never lost control", "Three-one, seven points\nMorocco wait in the Round of 32"],
                ["The Netherlands win Group F! A three-one victory over Tunisia sends them through on seven points.", "The start was ruthless. An own goal in the third minute, then Brian Brobbey at the back post in the seventh.", "Tunisia pulled one back after halftime, but the Dutch response was calm. Jan Paul van Hecke restored the two-goal cushion.", "Top of the group, Morocco next. The Netherlands have goals, depth, and a real attacking rhythm."],
                ["The Netherlands beat Tunisia 3-1 to win Group F. Brobbey scored again, Van Hecke restored control, and Morocco await in the Round of 32.", "A strong group-stage finish from the Dutch."],
                "#Netherlands #Tunisia #BrianBrobbey #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "TURKEY v USA",
        "number": "67",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtyseventh_post_turkey_usa",
        "score": "TURKEY 3-2 USA",
        "short_score": {"ja": "トルコ 3-2 アメリカ", "zh": "土耳其 3-2 美国", "en": "Turkey 3-2 USA"},
        "hero_name": "KAAN AYHAN",
        "hero_asset": ASSET_DIR / "turkey_ayhan_hook.png",
        "fallback_icon": ASSET_DIR / "turkey_badge.png",
        "accent": (226, 10, 23),
        "secondary": (16, 70, 140),
        "events": [("2'", "TRUSTY"), ("1H", "GULER"), ("1H", "KOKCU"), ("90+?", "AYHAN")],
        "pitch_events": [("TRUSTY START", (0.80, 0.40), (0.94, 0.48), "white"), ("GULER ANSWER", (0.60, 0.52), (0.94, 0.49), "accent"), ("AYHAN FINAL PLAY", (0.74, 0.32), (0.94, 0.48), "accent")],
        "stats": [("3-2", "FINAL"), ("2'", "TRUSTY"), ("LAST", "AYHAN"), ("USA", "TOP D")],
        "sources": [
            "Guardian live: https://www.theguardian.com/football/live/2026/jun/26/turkey-v-usa-world-cup-2026-live",
            "Guardian report: https://www.theguardian.com/football/2026/jun/26/turkey-usa-world-cup-2026-match-report",
            "New York Post: https://nypost.com/2026/06/25/sports/usmnt-scores-second-fastest-goal-in-their-world-cup-history/",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "ラストプレーで大逆転劇！",
                "アヤン決勝弾\nトルコが3-2で意地",
                ["開始2分、アメリカが先制", "ギュレルとキョクチュで逆転", "最後にアヤンが決め切る"],
                ["トラスティが開始直後に先制\nアメリカは最高の入り", "トルコはギュレル、キョクチュで反撃\n試合をひっくり返す", "ベルハルター同点後の最終盤\nアヤンが勝負を決めた"],
                ["トルコが最後の最後に意地を見せました！ アメリカを三対二で破る、劇的なラストプレー決勝弾です。",
                 "開始二分、アメリカはトラスティが先制。すでに首位通過を決めていても、入りは完璧でした。",
                 "しかしトルコは崩れません。アルダ・ギュレル、オルクン・キョクチュが流れを変え、一度は逆転に成功します。",
                 "アメリカはベルハルターが同点。それでも最後はカーン・アヤン。敗退が決まっていたトルコが、誇りを残しました。"],
                ["トルコがアメリカに3-2で勝利。トラスティ先制、ギュレルとキョクチュで逆転、最後はカーン・アヤンが決勝弾。", "アメリカは首位通過ですが、守備の修正点も見えた一戦です。"],
                "#トルコ代表 #アメリカ代表 #カーンアヤン #アルダギュレル #ワールドカップ",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "最后一击，土耳其绝杀！",
                "阿伊汉制胜\n土耳其3比2美国",
                ["美国开场2分钟领先", "土耳其连进两球反超", "最后时刻完成绝杀"],
                ["特拉斯蒂闪电破门\n美国开局非常顺", "居莱尔和柯克曲站出来\n土耳其把比分反超", "美国扳平后仍有漏洞\n阿伊汉完成最后一击"],
                ["土耳其在最后时刻打出尊严之战！三比二击败美国，用绝杀结束小组赛。", "开场第二分钟，特拉斯蒂帮助美国领先。美国已经确定出线，但开局依旧很强。", "随后土耳其反击。阿尔达居莱尔和奥尔昆柯克曲连续改变局面，一度反超比分。", "美国由贝哈尔特扳平，但最后一攻，卡恩阿伊汉完成制胜。美国仍是小组第一，但防线敲响警钟。"],
                ["土耳其3比2击败美国。美国开场领先，土耳其反超，美国扳平后，卡恩阿伊汉最后时刻完成绝杀。", "美国仍以小组第一出线，但防守问题值得警惕。"],
                "#土耳其队 #美国队 #阿伊汉 #居莱尔 #世界杯",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "Turkey stun the USA late!",
                "AYHAN WINNER\nTURKEY TAKE IT 3-2",
                ["Trusty scored after two minutes", "Guler and Kokcu flipped it", "Ayhan won it at the death"],
                ["The USA started fast\nTrusty struck almost immediately", "Turkey answered with quality\nGuler and Kokcu changed the game", "Berhalter made it level\nBut Ayhan had the final word"],
                ["Turkey have stunned the United States at the death! A three-two win, sealed by Kaan Ayhan on the final play.", "The USA started perfectly. Auston Trusty scored after two minutes, and the group winners looked comfortable.", "Turkey fought back through Arda Guler and Orkun Kokcu, turning the match on its head before halftime.", "Sebastian Berhalter equalized, but Ayhan finished the drama. The USA still top the group, but the warning signs are real."],
                ["Turkey beat the USA 3-2 with Kaan Ayhan scoring on the final play. Trusty opened early, Guler and Kokcu turned it, and Berhalter briefly levelled.", "The USA still top Group D, but this was a defensive warning."],
                "#Turkey #USA #KaanAyhan #WorldCup #SoccerAnalysis",
            ),
        },
    },
    {
        "fixture": "PARAGUAY v AUSTRALIA",
        "number": "68",
        "out_dir": ROOT / "outputs" / "worldcup_iq_sixtyeighth_post_paraguay_australia",
        "score": "PARAGUAY 0-0 AUSTRALIA",
        "short_score": {"ja": "パラグアイ 0-0 オーストラリア", "zh": "巴拉圭 0-0 澳大利亚", "en": "Paraguay 0-0 Australia"},
        "hero_name": "SOCCEROOS ADVANCE",
        "hero_asset": ASSET_DIR / "australia_socceroos_hook.png",
        "fallback_icon": ASSET_DIR / "australia_badge.png",
        "accent": (255, 205, 0),
        "secondary": (0, 104, 71),
        "events": [("HT", "0-0"), ("57'", "VOLPATO OFF"), ("FT", "AUS THROUGH"), ("FT", "PAR THROUGH")],
        "pitch_events": [("AUS 5-2-3", (0.25, 0.58), (0.58, 0.54), "accent"), ("PAR PRESS", (0.70, 0.42), (0.42, 0.46), "white"), ("BOS RUN", (0.34, 0.30), (0.82, 0.40), "accent")],
        "stats": [("0-0", "FINAL"), ("AUS", "2nd GROUP D"), ("PAR", "4 POINTS"), ("R32", "BOTH ALIVE")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jun/26/australia-socceroos-paraguay-world-cup-2026-match-report",
            "Guardian player ratings: https://www.theguardian.com/football/2026/jun/26/paraguay-australia-player-ratings-world-cup-group-d",
            "ESPN final: https://www.espn.com/soccer/match/_/gameId/760469/australia-paraguay",
        ],
        "lang": {
            "ja": lang_block(
                "japanese", "ja", "W杯サッカーIQラボ", "0-0でも価値は最大級！",
                "豪州が守り切り\n32強進出を確保",
                ["堅い5-2-3で試合を管理", "パラグアイの圧力を受け止める", "両者に意味ある勝ち点1"],
                ["オーストラリアは守備配置を明確化\n中央を閉じてリスクを管理", "パラグアイも後半に押し込む\nでも最後の一手が足りない", "0-0で勝ち点を分け合う\n豪州は2位で32強へ"],
                ["ゴールレスでも、価値は最大級です！ オーストラリアがパラグアイとゼロ対ゼロで引き分け、決勝トーナメント進出を決めました。",
                 "オーストラリアは五バック気味の守備で中央を封鎖。サウター、チルカティを中心に、危険なエリアを消しました。",
                 "パラグアイも後半に圧力を強め、エンシソが仕掛けますが、最後の崩し切る一手が足りません。",
                 "派手な試合ではなくても、これが大会のリアルです。勝ち点一で道を切り開く、オーストラリアらしい突破でした。"],
                ["パラグアイ対オーストラリアは0-0。オーストラリアは堅い守備で勝ち点1を確保し、決勝トーナメント進出を決めました。", "ゴールレスでも、意味のある90分です。"],
                "#オーストラリア代表 #パラグアイ代表 #サッカルーズ #ワールドカップ #試合解説",
            ),
            "zh": lang_block(
                "chinese", "zh", "世界杯足球IQ实验室", "零比零，也能决定命运！",
                "澳大利亚守住平局\n晋级32强",
                ["五后卫保护中路", "巴拉圭后程施压", "一分足够改变排名"],
                ["澳大利亚防线非常紧凑\n不让巴拉圭打进核心区域", "巴拉圭下半场加强进攻\n但最后一传不够准确", "零比零拿到关键一分\n澳大利亚小组第二晋级"],
                ["零比零，也是一场决定命运的比赛！澳大利亚战平巴拉圭，成功进入世界杯32强。", "澳大利亚用接近五后卫的结构保护中路，萨塔和奇尔卡蒂撑起防线。", "巴拉圭下半场提高压力，恩西索不断寻找机会，但最后一击始终没有到位。", "这不是最华丽的比赛，却是最现实的世界杯。一分，足够把澳大利亚送进淘汰赛。"],
                ["巴拉圭0比0澳大利亚。澳大利亚靠稳定防守拿到关键1分，小组第二晋级32强。", "没有进球，但这场平局价值很高。"],
                "#澳大利亚队 #巴拉圭队 #世界杯 #足球解说 #战术分析",
            ),
            "en": lang_block(
                "english", "en", "World Cup IQ Lab", "A point sends Australia through!",
                "SOCCEROOS HOLD ON\nROUND OF 32 SECURED",
                ["Australia controlled the risk", "Paraguay pushed late", "The draw was enough"],
                ["The Socceroos protected the middle\nThe back line stayed compact", "Paraguay searched for one moment\nBut the final pass never arrived", "Nil-nil, but massive\nAustralia advance from Group D"],
                ["No goals, but a huge result! Australia draw nil-nil with Paraguay and secure a place in the Round of thirty two.", "The Socceroos managed the risk with a compact defensive shape, protecting the central lanes and forcing Paraguay wide.", "Paraguay pushed in the second half, with Enciso looking for the spark, but Australia absorbed the pressure.", "It was not spectacular, but it was tournament football at its most practical. One point, and Australia move on."],
                ["Australia drew 0-0 with Paraguay and secured their place in the Round of 32. The Socceroos managed the risk, defended the box, and took the point they needed.", "A tactical, tense qualification result."],
                "#Australia #Paraguay #Socceroos #WorldCup #SoccerAnalysis",
            ),
        },
    },
]


def _write_fixture_verification():
    actual = [match["fixture"] for match in MATCHES]
    validate_expected_fixture_scope(actual, EXPECTED_TODAY_FIXTURES, "DAY 23")
    payload = {
        "date_jst": "2026-06-26",
        "expected_fixtures": sorted(EXPECTED_TODAY_FIXTURES),
        "actual_fixtures": actual,
        "rule": "generation aborts if actual_fixtures do not exactly match expected_fixtures",
        "primary_sources": [
            "https://www.theguardian.com/football/live/2026/jun/25/germany-v-ecuador-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/25/curacao-v-cote-divoire-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/25/japan-v-sweden-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/25/tunisia-v-netherlands-world-cup-2026-live",
            "https://www.theguardian.com/football/live/2026/jun/26/turkey-v-usa-world-cup-2026-live",
            "https://www.theguardian.com/football/2026/jun/26/australia-socceroos-paraguay-world-cup-2026-match-report",
        ],
    }
    out = ROOT / "outputs" / "worldcup_iq_day23_fixture_verification.json"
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
