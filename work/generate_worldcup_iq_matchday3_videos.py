import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

import generate_worldcup_iq_fifth_videos as base
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
W, H, FPS = base.W, base.H, 24
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのようにテンポよく期待感を作ってください。"
        "声は力強く聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。冒頭の一文は特に強く読んでください。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong and pronounce every player name carefully."
    ),
    "zh": (
        "请用热情、有力量、清晰的男性世界杯体育主持人口吻朗读。节奏明快但不要喊叫或过快。"
        "第一句话要特别有冲击力，并准确读出所有球员姓名。"
    ),
}


MATCHES = {
    "scotland": {
        "number": "10",
        "day": "DAY 9",
        "output": "worldcup_iq_tenth_post_scotland_haiti",
        "asset_dir": "worldcup_iq_10_scotland",
        "photo": "john_mcginn.jpg",
        "photo_label": "JOHN McGINN",
        "focus_y": 0.12,
        "score": "HAITI 0-1 SCOTLAND",
        "mode": "box_run",
        "credit": "Photo: Bryan Berlin, CC BY-SA 4.0",
        "source_lines": [
            "FIFA Matchday 3 round-up: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/matchday-3-round-up-review-highlights",
            "Match result and scorer: Scotland 1-0 Haiti; John McGinn 28'.",
            "Photo: https://commons.wikimedia.org/wiki/File:John_McGinn_Scotland_v_Bolivia_6_June_2026-141.jpg",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "36年ぶりの勝利！",
                "thumb": "マッギンが歴史を動かした",
                "titles": ["28分、均衡を破る", "ハイチの反撃", "守り切ったスコットランド"],
                "bodies": [
                    "低いクロスへマッギンが進入\n最後は体に当てて押し込む",
                    "ピエロを軸に空中戦で圧力\nスコットランドは中央を締める",
                    "1990年以来のW杯勝利\nグループCで貴重な勝ち点3",
                ],
                "tts_segments": [
                    "三十六年ぶりの歓喜！ スコットランドが、ハイチを一対ゼロで下しました！",
                    "決勝点は二十八分。左からの低いクロスへジョン・マッギンが走り込み、最後は体に当ててゴールへ押し込みます。",
                    "ハイチはフランツディ・ピエロを狙ったクロスと空中戦で反撃。しかしスコットランドは中央を締め、最後の一線を越えさせません。",
                    "スコットランドにとってワールドカップでの勝利は一九九〇年以来。内容には課題を残しても、グループCで歴史的な勝ち点三です！",
                ],
                "upload_text": (
                    "スコットランドがハイチを1-0で下し、1990年以来となるワールドカップ勝利を挙げました。\n\n"
                    "28分、左からの低いクロスへジョン・マッギンが走り込み、体に当てながら決勝点。\n"
                    "ハイチもピエロを軸に空中戦で反撃しましたが、スコットランドが中央を締めて守り切りました。\n\n"
                    "#スコットランド代表 #ハイチ代表 #ジョンマッギン #ワールドカップ #W杯 #試合結果 #戦術解説 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "36 YEARS OF WAITING!",
                "thumb": "McGINN MAKES HISTORY",
                "titles": ["28': McGinn breaks through", "Haiti push back", "Scotland close the door"],
                "bodies": [
                    "A low cross attacks the six-yard box\nMcGinn arrives to force it home",
                    "Pierrot becomes the aerial target\nScotland protect the central lane",
                    "First World Cup win since 1990\nThree priceless points in Group C",
                ],
                "tts_segments": [
                    "Thirty-six years of waiting are over! Scotland defeated Haiti one nil in their World Cup return.",
                    "The winner arrived in the twenty-eighth minute. John McGinn attacked a low cross and forced the ball over the line.",
                    "Haiti responded through Frantzdy Pierrot and repeated aerial pressure, but Scotland protected the center and survived the dangerous second balls.",
                    "It is Scotland's first World Cup victory since nineteen ninety. The performance was not perfect, but these are three historic points in Group C.",
                ],
                "upload_text": (
                    "Scotland defeated Haiti 1-0 to claim their first World Cup victory since 1990.\n\n"
                    "John McGinn attacked a low cross in the 28th minute and forced home the decisive goal.\n"
                    "Haiti responded with aerial pressure through Frantzdy Pierrot, but Scotland protected the center and held on.\n\n"
                    "#Scotland #Haiti #JohnMcGinn #WorldCup #GroupC #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "等待36年的胜利！",
                "thumb": "麦金改写历史",
                "titles": ["第28分钟打破僵局", "海地全力反击", "苏格兰守住胜果"],
                "bodies": [
                    "低平传中直击小禁区\n麦金前插把球送入球门",
                    "皮埃罗成为高空支点\n苏格兰封锁中路",
                    "自1990年以来首次获胜\nC组拿下宝贵三分",
                ],
                "tts_segments": [
                    "三十六年的等待结束了！苏格兰一比零击败海地，赢得世界杯开门红。",
                    "第 二十八 分钟，约翰·麦金冲向左路低平传中，把球送入球门，打进全场唯一进球。",
                    "海地随后围绕弗朗茨迪·皮埃罗加强高空进攻，但苏格兰封锁中路，并控制了危险的第二落点。",
                    "这是苏格兰自一九九零年以来的首场世界杯胜利。表现并不完美，但这三分足以载入历史。",
                ],
                "upload_text": (
                    "苏格兰1-0击败海地，取得自1990年以来的首场世界杯胜利。\n\n"
                    "第28分钟，约翰·麦金前插接应低平传中，打进全场唯一进球。\n"
                    "海地围绕皮埃罗加强高空进攻，但苏格兰封锁中路，守住了宝贵三分。\n\n"
                    "#苏格兰队 #海地队 #约翰麦金 #世界杯 #C组 #比赛分析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "australia": {
        "number": "11",
        "day": "DAY 9",
        "output": "worldcup_iq_eleventh_post_australia_turkiye",
        "asset_dir": "worldcup_iq_11_australia",
        "photo": "nestory_irankunda.jpg",
        "photo_label": "NESTORY IRANKUNDA",
        "focus_y": 0.08,
        "score": "AUSTRALIA 2-0 TURKIYE",
        "mode": "counter",
        "credit": "Photo: Football Australia / Socceroos",
        "source_lines": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/australia-turkiye-highlights-match-report",
            "Goals: Nestory Irankunda 27'; Connor Metcalfe 75'. Patrick Beach made eight saves.",
            "Player profile photo: https://socceroos.com.au/player/nestory-irankunda",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "衝撃の番狂わせ！",
                "thumb": "豪州がトルコを撃破",
                "titles": ["27分、個で切り裂く", "耐えて、走る", "75分、勝負を決める"],
                "bodies": [
                    "イランクンダが左から中央へ\n加速と右足で先制",
                    "保持率28パーセントでも崩れない\nビーチは8セーブ",
                    "メトカーフの独走弾\n20年ぶりの初戦勝利",
                ],
                "tts_segments": [
                    "大会序盤の大番狂わせ！ オーストラリアが、トルコを二対ゼロで撃破しました！",
                    "二十七分、ネストリー・イランクンダが左から中央へ一気に加速。相手を外して右足を振り抜き、ワールドカップ初出場で先制します。",
                    "ボール保持率はわずか二十八パーセント。それでも最終ラインは中央を締め、初出場のゴールキーパー、パトリック・ビーチが八本のセーブ。",
                    "七十五分にはコナー・メトカーフが独走から追加点。耐えて、走って、仕留める。オーストラリアが二十年ぶりに初戦を制しました！",
                ],
                "upload_text": (
                    "オーストラリアがトルコを2-0で撃破。大会序盤の大きな番狂わせです。\n\n"
                    "27分、ネストリー・イランクンダが左から中央へ切り込み先制。\n"
                    "保持率28%でも守備は崩れず、GKパトリック・ビーチは8セーブ。\n"
                    "75分にはコナー・メトカーフが独走から勝負を決めました。\n\n"
                    "#オーストラリア代表 #トルコ代表 #イランクンダ #メトカーフ #ワールドカップ #W杯 #試合結果 #戦術解説 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "A WORLD CUP SHOCK!",
                "thumb": "AUSTRALIA STUN TURKIYE",
                "titles": ["27': Irankunda explodes", "Absorb, then run", "75': Metcalfe seals it"],
                "bodies": [
                    "A burst from the left into the center\nA ruthless right-foot finish",
                    "Only 28 percent possession\nPatrick Beach makes eight saves",
                    "Metcalfe drives through transition\nFirst opening win in 20 years",
                ],
                "tts_segments": [
                    "The first major shock of the tournament! Australia defeated Turkiye two nil in Vancouver.",
                    "In the twenty-seventh minute, Nestory Irankunda exploded from the left into the center and finished with his right foot on his World Cup debut.",
                    "Australia had only twenty-eight percent possession, but protected the center brilliantly. Debut goalkeeper Patrick Beach produced eight saves.",
                    "Connor Metcalfe sealed it in the seventy-fifth minute with another powerful transition. Australia absorbed the pressure, attacked the space, and won their opener for the first time in twenty years.",
                ],
                "upload_text": (
                    "Australia stunned Turkiye 2-0 in one of the first major upsets of the tournament.\n\n"
                    "Nestory Irankunda opened the scoring after a devastating run from the left.\n"
                    "Australia had only 28% possession, but goalkeeper Patrick Beach made eight saves.\n"
                    "Connor Metcalfe sealed the win with another explosive transition.\n\n"
                    "#Socceroos #Australia #Turkiye #Irankunda #Metcalfe #WorldCup #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "世界杯大冷门！",
                "thumb": "澳大利亚击败土耳其",
                "titles": ["第27分钟个人突破", "承受压力快速反击", "第75分钟锁定胜局"],
                "bodies": [
                    "伊兰昆达从左路冲向中路\n右脚完成致命一击",
                    "控球率只有28%\n比奇完成8次扑救",
                    "梅特卡夫反击中长驱直入\n20年来首次赢下首战",
                ],
                "tts_segments": [
                    "本届世界杯第一个大冷门！澳大利亚二比零击败土耳其。",
                    "第 二十七 分钟，内斯托里·伊兰昆达从左路高速冲向中路，摆脱防守后右脚破门，完成世界杯首秀进球。",
                    "澳大利亚控球率只有百分之二十八，但他们牢牢保护中路。首次登场的门将帕特里克·比奇完成八次扑救。",
                    "第 七十五 分钟，康纳·梅特卡夫利用反击再下一城。承受压力、攻击空间、完成致命一击，澳大利亚二十年来首次赢下世界杯首战。",
                ],
                "upload_text": (
                    "澳大利亚2-0击败土耳其，制造本届世界杯开赛以来的一场大冷门。\n\n"
                    "伊兰昆达从左路高速突破后打进首球。\n"
                    "澳大利亚控球率只有28%，但门将帕特里克·比奇完成8次扑救。\n"
                    "梅特卡夫在反击中打进第二球，锁定胜局。\n\n"
                    "#澳大利亚队 #土耳其队 #伊兰昆达 #梅特卡夫 #世界杯 #比赛分析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "qatar": {
        "number": "12",
        "day": "DAY 9",
        "output": "worldcup_iq_twelfth_post_qatar_switzerland",
        "asset_dir": "worldcup_iq_12_qatar",
        "photo": "breel_embolo.jpg",
        "photo_label": "BREEL EMBOLO",
        "focus_y": 0.05,
        "score": "QATAR 1-1 SWITZERLAND",
        "mode": "late_cross",
        "credit": "Photo: Mr.Drax, CC BY-SA 3.0",
        "source_lines": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/qatar-switzerland-highlights-match-report",
            "Goals: Breel Embolo penalty 17'; Miro Muheim own goal 90+4'. Qatar earned their first World Cup point.",
            "Official full-time report: https://fdp.fifa.org/assetspublic/ce281/r12456/pdf/FullTimeMatchReport-English.pdf",
            "Photo: https://commons.wikimedia.org/wiki/File:Breel_Embolo.jpg",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "土壇場で歴史が動く！",
                "thumb": "カタール初の勝ち点",
                "titles": ["17分、スイスが先制", "耐え続けたカタール", "90分プラス4、劇的同点"],
                "bodies": [
                    "エンボロがPKを成功\nスイスが主導権を握る",
                    "スイスは26本のシュート\nカタールは中央で粘る",
                    "左クロスがミュハイムに当たる\nカタールW杯史上初の勝ち点",
                ],
                "tts_segments": [
                    "後半アディショナルタイム、歴史が動いた！ カタールがスイスと一対一で引き分けました！",
                    "十七分、スイスのブレール・エンボロがペナルティーキックを成功。ボールを支配し、カタールのゴールへ圧力をかけ続けます。",
                    "スイスのシュートは二十六本。それでもカタールは中央を固め、ゴールキーパーを中心に一失点で耐え続けました。",
                    "そして九十分プラス四分。左からのクロスがミロ・ミュハイムに当たり、オウンゴール！ カタールがワールドカップ史上初の勝ち点をつかみました！",
                ],
                "upload_text": (
                    "カタールがスイスと1-1で引き分け、ワールドカップ史上初の勝ち点を獲得しました。\n\n"
                    "17分、ブレール・エンボロのPKでスイスが先制。\n"
                    "スイスは26本のシュートを放ちましたが、カタールが粘り強く耐えました。\n"
                    "90分+4、左からのクロスがミロ・ミュハイムに当たり劇的なオウンゴール。\n\n"
                    "#カタール代表 #スイス代表 #エンボロ #ワールドカップ #W杯 #歴史的勝ち点 #試合結果 #戦術解説 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "HISTORY AT THE DEATH!",
                "thumb": "QATAR'S FIRST WORLD CUP POINT",
                "titles": ["17': Switzerland lead", "Qatar refuse to break", "90+4': history arrives"],
                "bodies": [
                    "Embolo converts the penalty\nSwitzerland take control",
                    "Twenty-six Swiss shots\nQatar survive through the center",
                    "A late cross hits Miro Muheim\nQatar earn their first World Cup point",
                ],
                "tts_segments": [
                    "History arrived in stoppage time! Qatar drew one one with Switzerland and earned their first World Cup point.",
                    "Breel Embolo converted a penalty in the seventeenth minute, and Switzerland controlled the match with sustained pressure.",
                    "Switzerland attempted twenty-six shots, but Qatar protected the center and stayed alive through disciplined defending and goalkeeping.",
                    "Then, in the fourth minute of stoppage time, a cross struck Miro Muheim and went in. An own goal, a dramatic equalizer, and a historic point for Qatar.",
                ],
                "upload_text": (
                    "Qatar drew 1-1 with Switzerland to earn the first World Cup point in their history.\n\n"
                    "Breel Embolo converted a 17th-minute penalty for Switzerland.\n"
                    "Switzerland attempted 26 shots, but Qatar stayed alive with disciplined defending.\n"
                    "In the 94th minute, a cross struck Miro Muheim and went in for a dramatic own goal.\n\n"
                    "#Qatar #Switzerland #BreelEmbolo #WorldCup #GroupB #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "补时阶段改写历史！",
                "thumb": "卡塔尔世界杯首个积分",
                "titles": ["第17分钟瑞士领先", "卡塔尔坚持到底", "第94分钟历史性扳平"],
                "bodies": [
                    "恩博洛罚进点球\n瑞士控制比赛",
                    "瑞士完成26次射门\n卡塔尔坚守中路",
                    "传中击中米罗·穆海姆\n卡塔尔拿到世界杯首分",
                ],
                "tts_segments": [
                    "补时阶段，历史被改写！卡塔尔一比一战平瑞士，拿到队史第一个世界杯积分。",
                    "第 十七 分钟，布雷尔·恩博洛罚进点球，瑞士依靠持续压迫掌控比赛。",
                    "瑞士全场完成二十六次射门，但卡塔尔始终保护中路，依靠顽强防守和门将表现保留希望。",
                    "第 九十四 分钟，左路传中击中米罗·穆海姆后飞入球门。一个戏剧性的乌龙球，为卡塔尔带来历史性一分。",
                ],
                "upload_text": (
                    "卡塔尔1-1战平瑞士，拿到队史第一个世界杯积分。\n\n"
                    "第17分钟，布雷尔·恩博洛罚进点球，瑞士取得领先。\n"
                    "瑞士全场完成26次射门，但卡塔尔坚持到了最后。\n"
                    "第94分钟，传中击中米罗·穆海姆形成乌龙球，卡塔尔完成历史性扳平。\n\n"
                    "#卡塔尔队 #瑞士队 #恩博洛 #世界杯 #B组 #历史性积分 #比赛分析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
}


def draw_header(draw, match, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    draw.text((W - 112, 20), match["day"], font=base.FONT_SMALL, fill=(255, 218, 72))


def tactical_panel(draw, box, mode):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=14, fill=(16, 100, 59), outline="white", width=4)
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    draw.line((cx, y1, cx, y2), fill=(226, 242, 228), width=2)
    draw.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), outline=(226, 242, 228), width=2)
    draw.rectangle((x1, cy - 80, x1 + 55, cy + 80), outline=(226, 242, 228), width=2)
    draw.rectangle((x2 - 55, cy - 80, x2, cy + 80), outline=(226, 242, 228), width=2)
    red, yellow, blue = (218, 42, 58), (255, 220, 70), (62, 125, 220)
    if mode == "box_run":
        start, finish = (x2 - 55, cy + 95), (x1 + 35, cy - 15)
        draw.line((*start, *finish), fill=yellow, width=7)
        draw.ellipse((start[0] - 14, start[1] - 14, start[0] + 14, start[1] + 14), fill=blue, outline="white", width=2)
        draw.ellipse((finish[0] - 15, finish[1] - 15, finish[0] + 15, finish[1] + 15), fill=red, outline="white", width=2)
    elif mode == "counter":
        points = [(x1 + 45, cy + 105), (cx - 10, cy + 10), (x2 - 38, cy - 90)]
        draw.line((*points[0], *points[1], *points[2]), fill=yellow, width=8)
        for point in points:
            draw.ellipse((point[0] - 14, point[1] - 14, point[0] + 14, point[1] + 14), fill=red, outline="white", width=2)
        for px, py in [(cx - 55, cy - 55), (cx + 45, cy + 70)]:
            draw.ellipse((px - 13, py - 13, px + 13, py + 13), fill=blue, outline="white", width=2)
    else:
        cross_start, deflect = (x1 + 35, cy + 105), (x2 - 65, cy - 15)
        draw.line((*cross_start, *deflect), fill="white", width=7)
        draw.line((deflect[0], deflect[1], x2 - 8, cy - 60), fill=yellow, width=7)
        draw.ellipse((cross_start[0] - 14, cross_start[1] - 14, cross_start[0] + 14, cross_start[1] + 14), fill=red, outline="white", width=2)
        draw.ellipse((deflect[0] - 15, deflect[1] - 15, deflect[0] + 15, deflect[1] + 15), fill=blue, outline="white", width=2)


def split_scene(draw, image, match):
    base.draw_player_photo(
        draw,
        image,
        match["photo"],
        (34, 250, 340, 825),
        match["photo_label"],
        accent=(255, 220, 70),
        focus_y=match["focus_y"],
    )
    tactical_panel(draw, (380, 295, 685, 780), match["mode"])
    tag = {"box_run": "BOX ARRIVAL", "counter": "FAST TRANSITION", "late_cross": "LATE CROSS"}[match["mode"]]
    box = (392, 805, 673, 875)
    base.draw_panel(draw, box, fill=(0, 0, 0), outline=(235, 55, 65), width=4, radius=12)
    tag_font = base.fitted_font(draw, tag, box[2] - box[0] - 24, 23, min_size=17, stroke=2)
    tw, th = base.text_size(draw, tag, tag_font, stroke=2)
    draw.text(
        (box[0] + (box[2] - box[0] - tw) / 2, box[1] + (box[3] - box[1] - th) / 2 - 2),
        tag,
        font=tag_font,
        fill="white",
        stroke_width=2,
        stroke_fill="black",
    )


def frame_for(match, spec, scene_idx, progress):
    image = base.background()
    draw = ImageDraw.Draw(image)
    draw_header(draw, match, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 45, 58, min_size=34, stroke=5)
        base.draw_center(draw, spec["hook"], 105, hook_font, fill="white", stroke=5)
        base.draw_center(draw, match["score"], 192, base.font(41), fill=(255, 220, 70), stroke=4)
        split_scene(draw, image, match)
        base.draw_panel(draw, (60, 925, 660, 1115), fill=(0, 0, 0), outline=(235, 55, 65), width=5, radius=18)
        thumb_font = base.fitted_font(draw, spec["thumb"], 540, 38, min_size=27, stroke=3)
        base.draw_center(draw, spec["thumb"], 980, thumb_font, fill="white", stroke=3, spacing=13)
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 45, 44, min_size=27, stroke=4)
        base.draw_center(draw, title, 108, title_font, fill=(255, 220, 70), stroke=4)
        split_scene(draw, image, match)
        body = spec["bodies"][scene_idx - 1]
        base.draw_panel(draw, (50, 930, 670, 1175), fill=(0, 0, 0), outline="white", width=3, radius=18)
        body_font = base.fitted_font(draw, body, 560, 33, min_size=22, stroke=3)
        base.draw_center(draw, body, 970, body_font, fill="white", stroke=3, spacing=13)
    credit_font = base.font(11)
    tw, _ = base.text_size(draw, match["credit"], credit_font, stroke=1)
    draw.text(
        (W - tw - 10, H - 21),
        match["credit"],
        font=credit_font,
        fill=(235, 235, 235),
        stroke_width=1,
        stroke_fill="black",
    )
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 101 - pulse, W - 52 + pulse, 101 + pulse), fill=(255, 220, 70))
    return image


def make_video(match, lang, spec, durations, out_dir):
    base.set_language_fonts(lang)
    base.MATCH_ASSET_DIR = Path(__file__).resolve().parent / "match_assets" / match["asset_dir"]
    temp = out_dir / f"_{lang}_video_only.mp4"
    writer = imageio.get_writer(
        temp,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    first = None
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                frame = frame_for(match, spec, scene_idx, progress)
                zoom = 1.0 + 0.008 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                array = np.asarray(frame.crop((left, top, left + W, top + H)))
                if first is None:
                    first = Image.fromarray(array)
                writer.append_data(array)
    finally:
        writer.close()
    first.save(out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_thumbnail.jpg", quality=95)
    return temp


def mux(match, spec, video, audio, out_dir):
    output = out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_openai_tts_synced.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(video),
            "-i",
            str(audio),
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c",
            "copy",
            "-shortest",
            "-movflags",
            "+faststart",
            str(output),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    video.unlink(missing_ok=True)
    audio.unlink(missing_ok=True)
    return output


def write_support_files(match, out_dir, timing):
    for spec in match["langs"].values():
        (out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_upload_text.txt").write_text(
            spec["upload_text"], encoding="utf-8"
        )
    (out_dir / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                f"- Japanese: `worldcup_iq_{match['number']}_japanese_openai_tts_synced.mp4`",
                f"- Chinese: `worldcup_iq_{match['number']}_chinese_openai_tts_synced.mp4`",
                f"- English: `worldcup_iq_{match['number']}_english_openai_tts_synced.mp4`",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    (out_dir / "sync_timing.json").write_text(
        json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "sources.md").write_text(
        "# Sources\n\n" + "\n".join(f"- {line}" for line in match["source_lines"]) + "\n",
        encoding="utf-8",
    )
    write_upload_workflow_files(out_dir, timing=timing)


def main():
    key = base.api_key()
    selected_matches = sys.argv[1:] or list(MATCHES)
    for match_key in selected_matches:
        if match_key not in MATCHES:
            raise SystemExit(f"Unknown match: {match_key}")
        match = MATCHES[match_key]
        out_dir = ROOT / "outputs" / match["output"]
        out_dir.mkdir(parents=True, exist_ok=True)
        base.OUT_DIR = out_dir
        timing = {}
        outputs = []
        for lang in ("ja", "zh", "en"):
            spec = match["langs"][lang]
            spec_for_tts = dict(spec)
            spec_for_tts["instructions"] = VOICE_INSTRUCTIONS[lang]
            audio_paths, speech_durations = base.create_tts_segments(key, lang, spec_for_tts)
            durations = [
                duration + (0.18 if idx < len(speech_durations) - 1 else 0.0)
                for idx, duration in enumerate(speech_durations)
            ]
            validate_video_duration(sum(durations), f"{match_key} {lang} narration")
            video = make_video(match, lang, spec, durations, out_dir)
            audio = base.concatenate_tts(lang, audio_paths)
            outputs.append(mux(match, spec, video, audio, out_dir))
            start = 0.0
            timing[lang] = []
            for idx, duration in enumerate(durations):
                timing[lang].append(
                    {
                        "scene": idx,
                        "start_seconds": round(start, 2),
                        "end_seconds": round(start + duration, 2),
                        "duration_seconds": round(duration, 2),
                        "narration": spec["tts_segments"][idx],
                    }
                )
                start += duration
        write_support_files(match, out_dir, timing)
        for output in outputs:
            print(output)


if __name__ == "__main__":
    main()
