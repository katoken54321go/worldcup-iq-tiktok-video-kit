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
from growth_thumbnail import make_growth_thumbnail, save_growth_thumbnails
from upload_workflow import write_upload_workflow_files
from video_rules import validate_video_duration


ROOT = Path(__file__).resolve().parents[1]
W, H, FPS = base.W, base.H, 24
DAY = "DAY 10"
SCHEDULE_TIME = "20:00"
REQUIRED_HASHTAGS = "#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok"

VOICE_INSTRUCTIONS = {
    "ja": (
        "明るく熱量の高い日本人男性スポーツMC風で話してください。"
        "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
        "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
        "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
        "特定の人物の声まねや口癖の再現はしないでください。"
        "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
        "選手名は丁寧に、自然な日本語の読みで発音してください。"
    ),
    "en": (
        "Speak as an energetic, clear male World Cup sports host. Build anticipation without shouting or rushing. "
        "Make the opening sentence especially strong and pronounce player names carefully."
    ),
    "zh": (
        "请用热情、有力量、清晰的中文男体育主持人口吻朗读。节奏要有世界杯赛后节目的期待感，"
        "但不要过度喊叫，也不要太快。第一句要特别有冲击力。人名请读得清楚自然。"
    ),
}

MATCHES = {
    "germany_curacao": {
        "number": "14",
        "output": "worldcup_iq_fourteenth_post_germany_curacao",
        "teams": ("GERMANY", "CURACAO"),
        "score": "GERMANY 7-1 CURACAO",
        "home_color": (235, 235, 220),
        "away_color": (42, 95, 200),
        "accent": (255, 218, 72),
        "mode": "waves",
        "day": DAY,
        "hero_name": "HAVERTZ / MUSIALA",
        "sources": [
            "Guardian match report: https://www.theguardian.com/football/2026/jun/14/germany-curacao-world-cup-match-report",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/14/germany-v-curacao-world-cup-2026-live",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "ドイツ、7発発進！",
                "thumb": "7-1でも主役は2つ",
                "titles": ["6分、ドイツが先制", "キュラソーが歴史を刻む", "休水後に一気に加速", "層の厚さが7点を生む"],
                "bodies": [
                    "エヌメチャが早々に先制\n中央への圧力で押し込む",
                    "コメネンシアが同点弾\n初出場国がW杯初ゴール",
                    "流れを整え直したドイツ\nハヴァーツとムシアラが畳みかける",
                    "ハヴァーツ2発、ウンダフも得点\n攻撃の選択肢が多すぎる",
                ],
                "tts_segments": [
                    "ドイツ、七発発進です！ キュラソーを七対一で下し、グループE初戦から圧倒的な火力を見せつけました。",
                    "六分、フェリックス・エヌメチャが先制。中央に人数をかけ、こぼれ球にも反応するドイツらしい押し込みでした。",
                    "しかし二十一分、リヴァノ・コメネンシアが同点弾。キュラソーにとってワールドカップ初ゴール。これは敗戦の中でも消えない歴史です。",
                    "その後はドイツが休水後に修正。ハヴァーツ、ムシアラ、ウンダフ、そして若いブラウンまで、次々にゴールへ絡みました。",
                    "七対一という数字以上に、ドイツの層の厚さが強烈。キュラソーの勇気も、ドイツの完成度も残った一戦です！",
                ],
                "upload_text": (
                    "ドイツがキュラソーに7-1で大勝。\n\n"
                    "6分にフェリックス・エヌメチャが先制し、21分にはキュラソーのリヴァノ・コメネンシアがW杯初ゴール。\n"
                    "その後はハヴァーツ、ムシアラ、ウンダフらが畳みかけ、ドイツが攻撃力を見せつけました。\n\n"
                    "大差の中でも、キュラソーの歴史的ゴールは忘れられない瞬間です。\n\n"
                    "#ドイツ代表 #キュラソー代表 #ワールドカップ #W杯 #ハヴァーツ #ムシアラ #試合結果 #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "德国7球强势开局！",
                "thumb": "7比1，也有两条主线",
                "titles": ["第6分钟，德国先拔头筹", "库拉索写下历史", "补水暂停后全面提速", "阵容厚度打出7球"],
                "bodies": [
                    "恩梅查早早破门\n德国持续压迫中路",
                    "科梅嫩西亚扳平\n库拉索打进队史世界杯首球",
                    "德国重新掌控节奏\n哈弗茨与穆西亚拉连续施压",
                    "哈弗茨梅开二度，翁达夫也进球\n德国进攻选择太多",
                ],
                "tts_segments": [
                    "德国七球强势开局！七比一击败库拉索，小组赛第一场就展示了恐怖火力。",
                    "第六分钟，费利克斯·恩梅查先进一球。德国在中路持续压迫，第二点反应非常快。",
                    "但第二十一分钟，利瓦诺·科梅嫩西亚扳平比分。这是库拉索队史世界杯第一球，即使输球，也会被记住。",
                    "之后德国在补水暂停后重新调整节奏。哈弗茨、穆西亚拉、翁达夫，还有年轻的布朗，都参与了进球浪潮。",
                    "七比一不只是比分，更是德国阵容厚度的展示。库拉索有勇气，德国有完成度，这场比赛两边都有故事。",
                ],
                "upload_text": (
                    "德国7-1大胜库拉索。\n\n"
                    "第6分钟，费利克斯·恩梅查先拔头筹。第21分钟，利瓦诺·科梅嫩西亚为库拉索打进队史世界杯首球。\n"
                    "随后哈弗茨、穆西亚拉、翁达夫等人连续进球，德国展现强大攻击火力。\n\n"
                    "大比分之外，库拉索的历史性进球同样值得记住。\n\n"
                    "#德国队 #库拉索队 #世界杯 #哈弗茨 #穆西亚拉 #赛果解析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Germany hit seven!",
                "thumb": "SEVEN GOALS, TWO STORIES",
                "titles": ["6': Germany strike first", "Curacao make history", "Germany reset and accelerate", "Depth creates seven goals"],
                "bodies": [
                    "Nmecha opens it early\nCentral pressure forces the game",
                    "Comenencia equalizes\nCuracao's first World Cup goal",
                    "After the break, Germany regroup\nHavertz and Musiala take over",
                    "Havertz scores twice, Undav joins in\nToo many attacking options",
                ],
                "tts_segments": [
                    "Germany have hit seven! A seven-one win over Curacao gave Group E an explosive opening statement.",
                    "Felix Nmecha opened the scoring in the sixth minute, with Germany loading the center and reacting first to loose balls.",
                    "But in the twenty-first minute, Livano Comenencia equalized. Curacao scored their first ever World Cup goal, a moment that survives even in defeat.",
                    "Germany then reset after the hydration break. Kai Havertz, Jamal Musiala, Deniz Undav and Nathaniel Brown all helped turn control into a rout.",
                    "The scoreline says dominance, but the story has two sides. Germany showed depth. Curacao showed courage and made history.",
                ],
                "upload_text": (
                    "Germany opened Group E with a 7-1 win over Curacao.\n\n"
                    "Felix Nmecha scored early, but Livano Comenencia equalized with Curacao's first ever World Cup goal.\n"
                    "Germany then took control through Kai Havertz, Jamal Musiala, Deniz Undav and more.\n\n"
                    "A dominant German statement, but also a historic Curacao moment.\n\n"
                    "#Germany #Curacao #WorldCup #KaiHavertz #JamalMusiala #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "civ_ecuador": {
        "number": "15",
        "output": "worldcup_iq_fifteenth_post_civ_ecuador",
        "teams": ("COTE D'IVOIRE", "ECUADOR"),
        "score": "COTE D'IVOIRE 1-0 ECUADOR",
        "home_color": (238, 116, 35),
        "away_color": (245, 211, 42),
        "accent": (255, 145, 52),
        "mode": "late",
        "day": DAY,
        "hero_name": "AMAD",
        "sources": [
            "FIFA match report: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/cote-d-ivoire-ecuador-highlights-match-report",
            "Guardian match report: https://www.theguardian.com/football/2026/jun/15/cote-d-ivoire-ecuador-world-cup-2026-match-report",
            "Guardian live report and stats: https://www.theguardian.com/football/live/2026/jun/14/cote-d-ivoire-v-ecuador-world-cup-2026-live",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "90分、アマドが決めた！",
                "thumb": "終盤の一撃で勝ち点3",
                "titles": ["エクアドルが惜しい前半", "耐えたコートジボワール", "90分、アマド投入の価値", "クリーンシートで発進"],
                "bodies": [
                    "ポスト直撃もありながら無得点\n仕留め切れない時間が続く",
                    "枠内シュートはコートジボワールが上回る\n守りながら勝機を残す",
                    "右からつないで最後はアマド\n低く冷静に流し込む",
                    "1-0で勝ち点3\nグループEで大きな初戦勝利",
                ],
                "tts_segments": [
                    "九十分、アマドが決めました！ コートジボワールがエクアドルを一対ゼロで下し、劇的な白星発進です。",
                    "前半はエクアドルにも大きなチャンス。クロスバーを叩く場面がありながら、最後の一押しを決め切れません。",
                    "コートジボワールは耐えながらも、枠内シュートで上回り、終盤まで勝つための形を残しました。",
                    "そして九十分。途中出場のアマド・ディアロが、ボックス際の流れから低く冷静に決め切ります。",
                    "この一対ゼロは大きい。クリーンシート、終盤の勝負強さ、そしてグループEでの貴重な勝ち点三です！",
                ],
                "upload_text": (
                    "コートジボワールがエクアドルに1-0で勝利。\n\n"
                    "エクアドルは前半にクロスバー直撃などチャンスを作りましたが、決め切れず。\n"
                    "最後に試合を動かしたのは、90分のアマド・ディアロでした。\n\n"
                    "クリーンシートで勝ち点3。グループEで大きな初戦勝利です。\n\n"
                    "#コートジボワール代表 #エクアドル代表 #アマドディアロ #ワールドカップ #W杯 #試合結果 #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "第90分钟，阿马德绝杀！",
                "thumb": "最后一击拿下3分",
                "titles": ["厄瓜多尔上半场很接近", "科特迪瓦顶住压力", "第90分钟，替补改变比赛", "零封开局，价值巨大"],
                "bodies": [
                    "多次机会打中门框\n但始终没有完成进球",
                    "科特迪瓦守住比赛\n同时保留反击和射正威胁",
                    "右路推进后找到阿马德\n低射完成绝杀",
                    "1比0拿到三分\nE组首战意义很大",
                ],
                "tts_segments": [
                    "第九十分钟，阿马德完成绝杀！科特迪瓦一比零击败厄瓜多尔，世界杯首战拿到三分。",
                    "上半场厄瓜多尔有机会，多次威胁球门，也有击中门框的场面，但最后一脚始终没有把握住。",
                    "科特迪瓦一边承受压力，一边保持反击威胁，射正次数也占优，比赛一直没有失控。",
                    "第九十分钟，替补登场的阿马德·迪亚洛接应进攻，冷静低射，完成决定比赛的一球。",
                    "一比零，零封，最后阶段绝杀。这是科特迪瓦在E组非常重要的开门红。",
                ],
                "upload_text": (
                    "科特迪瓦1-0击败厄瓜多尔。\n\n"
                    "厄瓜多尔上半场创造机会，也有击中门框的场面，但没有完成进球。\n"
                    "第90分钟，替补登场的阿马德·迪亚洛冷静破门，完成绝杀。\n\n"
                    "零封加三分，科特迪瓦在E组取得关键开门红。\n\n"
                    "#科特迪瓦队 #厄瓜多尔队 #阿马德迪亚洛 #世界杯 #赛果解析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Amad wins it at the death!",
                "thumb": "90TH-MINUTE WINNER",
                "titles": ["Ecuador came close", "Cote d'Ivoire survived", "90': Amad changes it", "A huge clean-sheet win"],
                "bodies": [
                    "Ecuador hit the woodwork\nBut could not finish the chances",
                    "Cote d'Ivoire stayed alive\nMore shots on target, more late threat",
                    "A move across the box\nAmad finishes low and calm",
                    "One goal, three points\nA massive Group E opener",
                ],
                "tts_segments": [
                    "Amad Diallo has won it at the death! Cote d'Ivoire beat Ecuador one nil with a dramatic ninetieth-minute winner.",
                    "Ecuador had the chances, including efforts off the woodwork, but they could not turn pressure into a goal.",
                    "Cote d'Ivoire survived those moments and kept a threat of their own, finishing with the better shots-on-target count.",
                    "Then came the ninetieth minute. Amad Diallo arrived from the bench and finished low and calm after a late move across the box.",
                    "One nil, clean sheet, three points. In Group E, this is exactly the kind of opener that can change the whole tournament.",
                ],
                "upload_text": (
                    "Cote d'Ivoire beat Ecuador 1-0 with a 90th-minute winner from Amad Diallo.\n\n"
                    "Ecuador created chances and hit the woodwork, but could not finish.\n"
                    "Cote d'Ivoire stayed alive, then Amad came off the bench to decide it late.\n\n"
                    "A clean sheet and three massive Group E points.\n\n"
                    "#CotedIvoire #Ecuador #AmadDiallo #WorldCup #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "sweden_tunisia": {
        "number": "16",
        "output": "worldcup_iq_sixteenth_post_sweden_tunisia",
        "teams": ("SWEDEN", "TUNISIA"),
        "score": "SWEDEN 5-1 TUNISIA",
        "home_color": (40, 95, 180),
        "away_color": (225, 45, 55),
        "accent": (255, 218, 72),
        "mode": "errors",
        "day": DAY,
        "hero_name": "YASIN AYARI",
        "sources": [
            "Guardian match report: https://www.theguardian.com/football/2026/jun/15/sweden-tunisia-world-cup-match-report",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/15/fifa-world-cup-2026-live-sweden-v-tunisia-updates-swe-vs-tun-group-f-match-score-latest",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "スウェーデン、5発快勝！",
                "thumb": "アイアリ2発で首位発進",
                "titles": ["序盤からミスを逃さない", "アイアリが主役になる", "ギェケレシュとイサクも絡む", "日本の組に大きな結果"],
                "bodies": [
                    "チュニジアの守備ミスを突く\n早い時間から試合を支配",
                    "アイアリが2得点\nルーツのある相手に強烈な一戦",
                    "前線の個の力と連動\n5点で得失点差を作る",
                    "同組の日本にも関係大\nグループFは一気に動いた",
                ],
                "tts_segments": [
                    "スウェーデン、五発快勝です！ チュニジアを五対一で下し、グループFの初戦で一気に得失点差を作りました。",
                    "試合の入りからスウェーデンは相手のミスを逃しません。チュニジアの守備とGKの不安定さを、早い段階でスコアに変えました。",
                    "主役はヤシン・アイアリ。チュニジアにルーツを持つ選手が、この大舞台で二得点を決めました。",
                    "さらにイサク、ギェケレシュ、スヴァンベリも絡み、前線の個の力と連動で五点。これは強烈です。",
                    "日本と同じグループFで、スウェーデンが大きな白星発進。日本にとっても、この五対一は見逃せない結果です！",
                ],
                "upload_text": (
                    "スウェーデンがチュニジアに5-1で快勝。\n\n"
                    "ヤシン・アイアリが2得点。イサク、ギェケレシュ、スヴァンベリも絡み、スウェーデンが一気に得失点差を作りました。\n"
                    "チュニジアは守備のミスが響き、終盤まで流れを取り戻せませんでした。\n\n"
                    "日本と同じグループF。これは日本代表にとっても重要な結果です。\n\n"
                    "#スウェーデン代表 #チュニジア代表 #ワールドカップ #W杯 #アイアリ #イサク #ギェケレシュ #グループF #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "瑞典5球大胜！",
                "thumb": "阿亚里双响开局",
                "titles": ["从开场就抓住失误", "阿亚里成为主角", "约克雷斯与伊萨克也参与", "日本同组，结果很关键"],
                "bodies": [
                    "瑞典抓住突尼斯后防失误\n很早就掌控比赛",
                    "阿亚里完成梅开二度\n面对有渊源的对手表现强势",
                    "前场个人能力加联动\n5球建立净胜球优势",
                    "F组局势立刻变化\n日本也必须关注这个结果",
                ],
                "tts_segments": [
                    "瑞典五球大胜！五比一击败突尼斯，在F组第一场就建立了巨大的净胜球优势。",
                    "比赛一开始，瑞典就抓住突尼斯后防和门将的不稳定，迅速把失误变成进球。",
                    "主角是雅辛·阿亚里。面对自己有血缘背景的对手，他在世界杯舞台上完成梅开二度。",
                    "伊萨克、约克雷斯和斯万贝里也参与进攻，瑞典前场个人能力和整体配合同时爆发。",
                    "这场五比一对日本也很重要。F组第一轮，瑞典已经把压力和净胜球优势摆在了桌面上。",
                ],
                "upload_text": (
                    "瑞典5-1大胜突尼斯。\n\n"
                    "雅辛·阿亚里梅开二度，伊萨克、约克雷斯、斯万贝里也参与进球。\n"
                    "突尼斯后防失误太多，瑞典迅速建立优势。\n\n"
                    "这是日本同组F组的重要结果，净胜球差距已经被拉开。\n\n"
                    "#瑞典队 #突尼斯队 #世界杯 #阿亚里 #伊萨克 #约克雷斯 #F组 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Sweden start with five!",
                "thumb": "AYARI DOUBLE, SWEDEN FLY",
                "titles": ["Errors punished early", "Ayari owns the night", "Gyokeres and Isak join in", "A major Group F signal"],
                "bodies": [
                    "Tunisia's mistakes opened the door\nSweden took control fast",
                    "Yasin Ayari scores twice\nA personal story on the big stage",
                    "Individual quality and movement\nFive goals, huge goal difference",
                    "Japan's group just moved\nSweden put pressure on everyone",
                ],
                "tts_segments": [
                    "Sweden have started with five! A five-one win over Tunisia sends a loud message in Group F.",
                    "From the opening stages, Sweden punished mistakes. Tunisia looked unstable at the back, and Sweden turned those errors into control.",
                    "The headline name was Yasin Ayari. With Tunisian roots, he scored twice on one of the biggest stages in football.",
                    "Alexander Isak, Viktor Gyokeres and Mattias Svanberg all joined the attacking wave. Sweden combined individual power with sharp movement.",
                    "For Japan's group, this result matters. Sweden have three points, a big goal difference, and pressure now moves to everyone else.",
                ],
                "upload_text": (
                    "Sweden opened Group F with a 5-1 win over Tunisia.\n\n"
                    "Yasin Ayari scored twice, while Alexander Isak, Viktor Gyokeres and Mattias Svanberg were all involved in the attacking surge.\n"
                    "Tunisia's defensive errors gave Sweden the platform, and Sweden never let go.\n\n"
                    "A major result in Japan's group.\n\n"
                    "#Sweden #Tunisia #WorldCup #YasinAyari #AlexanderIsak #ViktorGyokeres #GroupF #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
}


def bg():
    image = Image.new("RGB", (W, H), (4, 17, 20))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=(int(4 + 7 * t), int(18 + 30 * t), int(22 + 20 * t)))
    draw.rectangle((0, 785, W, H), fill=(8, 66, 45))
    for x in range(-100, W + 140, 76):
        draw.line((x, 785, x - 110, H), fill=(72, 130, 88), width=2)
    for y in range(845, H, 84):
        draw.line((0, y, W, y), fill=(72, 130, 88), width=2)
    draw.arc((55, 865, W - 55, 1325), 180, 360, fill=(225, 238, 226), width=4)
    return image


def header(draw, spec):
    draw.rectangle((0, 0, W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec["footer"], font=base.FONT_SMALL, fill="white")
    draw.text((W - 112, 20), DAY, font=base.FONT_SMALL, fill=(255, 218, 72))


def team_badge(draw, box, label, color):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=color, outline=(245, 245, 245), width=3)
    font = base.fitted_font(draw, label, x2 - x1 - 16, 24, min_size=14, stroke=2)
    tw, th = base.text_size(draw, label, font, stroke=2)
    draw.text((x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2 - 1), label, font=font, fill="white", stroke_width=2, stroke_fill="black")


def draw_score(draw, match, spec, y=172):
    team_badge(draw, (52, y + 4, 202, y + 68), match["teams"][0], match["home_color"])
    team_badge(draw, (W - 202, y + 4, W - 52, y + 68), match["teams"][1], match["away_color"])
    font = base.fitted_font(draw, match["score"], 430, 43, min_size=30, stroke=4)
    base.draw_center(draw, match["score"], y + 5, font, fill=match["accent"], stroke=4)


def pitch(draw, box):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=(17, 103, 61), outline=(235, 245, 235), width=4)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    draw.line((cx, y1, cx, y2), fill=(235, 245, 235), width=2)
    draw.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=(235, 245, 235), width=2)
    draw.rectangle((x1, cy - 82, x1 + 60, cy + 82), outline=(235, 245, 235), width=2)
    draw.rectangle((x2 - 60, cy - 82, x2, cy + 82), outline=(235, 245, 235), width=2)


def dot(draw, p, color, r=14):
    x, y = p
    draw.ellipse((x - r, y - r, x + r, y + r), fill=color, outline="white", width=2)


def draw_tactic(draw, match):
    box = (78, 292, W - 78, 826)
    pitch(draw, box)
    x1, y1, x2, y2 = box
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    blue, orange, yellow, red = (55, 135, 230), (235, 95, 45), match["accent"], (225, 45, 60)
    mode = match["mode"]
    if mode == "waves":
        lanes = [(x1 + 115, cy + 92), (cx - 20, cy + 16), (x2 - 92, cy - 62)]
        draw.line((*lanes[0], *lanes[1], *lanes[2]), fill=yellow, width=8)
        for p in lanes:
            dot(draw, p, blue)
        for p in [(cx - 110, cy - 88), (cx + 78, cy + 70), (x2 - 150, cy + 18)]:
            dot(draw, p, blue, r=12)
        for p in [(cx + 22, cy - 48), (x2 - 105, cy + 32)]:
            dot(draw, p, orange, r=12)
        label = match.get("tactic_label", "GERMANY ATTACKS IN WAVES")
    elif mode == "late":
        points = [(x1 + 118, cy + 70), (cx - 24, cy + 28), (cx + 102, cy - 24), (x2 - 36, cy - 10)]
        draw.line((*points[0], *points[1], *points[2], *points[3]), fill=yellow, width=8)
        for p in points[:-1]:
            dot(draw, p, orange)
        dot(draw, points[-1], red)
        for p in [(cx - 85, cy - 62), (cx + 38, cy + 70), (x2 - 125, cy + 35)]:
            dot(draw, p, blue, r=12)
        label = match.get("tactic_label", "90' AMAD FINISHES THE MOVE")
    else:
        errors = [(x1 + 88, cy - 75), (cx - 10, cy + 8), (x2 - 94, cy - 40)]
        draw.line((*errors[0], *errors[1], *errors[2]), fill=yellow, width=8)
        for p in errors:
            dot(draw, p, blue)
        for p in [(cx - 86, cy - 18), (cx + 58, cy + 66), (x2 - 142, cy + 58)]:
            dot(draw, p, orange, r=12)
        draw.text((x1 + 46, cy + 118), "ERROR", font=base.FONT_SMALL, fill=(255, 85, 85), stroke_width=2, stroke_fill="black")
        label = match.get("tactic_label", "SWEDEN PUNISHES MISTAKES")
    label_font = base.fitted_font(draw, label, x2 - x1 - 40, 25, min_size=16, stroke=2)
    draw.text((x1 + 25, y2 + 20), label, font=label_font, fill="white", stroke_width=2, stroke_fill="black")


def draw_stats(draw, match):
    if "stats" in match:
        stats = match["stats"]
    elif match["mode"] == "waves":
        stats = [("7", "GER GOALS"), ("1", "CUR FIRST WC GOAL"), ("2", "HAVERTZ GOALS"), ("6", "GOAL DIFFERENCE")]
    elif match["mode"] == "late":
        stats = [("90'", "AMAD WINNER"), ("4-1", "SHOTS ON TARGET"), ("0", "GOALS CONCEDED"), ("3", "POINTS")]
    else:
        stats = [("5", "SWEDEN GOALS"), ("2", "AYARI GOALS"), ("1", "TUNISIA GOAL"), ("+4", "GOAL DIFFERENCE")]
    positions = [(54, 312), (374, 312), (54, 585), (374, 585)]
    for (value, label), (x, y) in zip(stats, positions):
        base.draw_panel(draw, (x, y, x + 292, y + 215), fill=(0, 0, 0), outline=match["accent"], width=4, radius=16)
        value_font = base.fitted_font(draw, value, 240, 62, min_size=40, stroke=4)
        tw, _ = base.text_size(draw, value, value_font, stroke=4)
        draw.text((x + (292 - tw) / 2, y + 38), value, font=value_font, fill=match["accent"], stroke_width=4, stroke_fill="black")
        label_font = base.fitted_font(draw, label, 250, 22, min_size=15, stroke=1)
        tw, _ = base.text_size(draw, label, label_font, stroke=1)
        draw.text((x + (292 - tw) / 2, y + 148), label, font=label_font, fill="white", stroke_width=1, stroke_fill="black")


def draw_bottom(draw, text):
    base.draw_panel(draw, (50, 930, W - 50, 1172), fill=(0, 0, 0), outline="white", width=3, radius=18)
    body_font = base.fitted_font(draw, text, 560, 33, min_size=22, stroke=3, spacing=12)
    base.draw_center(draw, text, 970, body_font, fill="white", stroke=3, spacing=12)


def frame_for(match, spec, scene_idx, progress):
    image = bg()
    draw = ImageDraw.Draw(image)
    header(draw, spec)
    if scene_idx == 0:
        hook_font = base.fitted_font(draw, spec["hook"], W - 42, 58, min_size=36, stroke=5)
        base.draw_center(draw, spec["hook"], 106, hook_font, fill="white", stroke=5)
        draw_score(draw, match, spec, y=188)
        draw_tactic(draw, match)
        base.draw_panel(draw, (72, 945, W - 72, 1110), fill=(0, 0, 0), outline=match["accent"], width=5, radius=18)
        thumb_font = base.fitted_font(draw, spec["thumb"], 530, 40, min_size=29, stroke=4)
        base.draw_center(draw, spec["thumb"], 994, thumb_font, fill="white", stroke=4)
    else:
        title = spec["titles"][scene_idx - 1]
        title_font = base.fitted_font(draw, title, W - 42, 45, min_size=28, stroke=4)
        base.draw_center(draw, title, 106, title_font, fill=match["accent"], stroke=4)
        draw_score(draw, match, spec, y=176)
        if scene_idx == 4:
            draw_stats(draw, match)
        else:
            draw_tactic(draw, match)
        draw_bottom(draw, spec["bodies"][scene_idx - 1])
    credit = "Sources: FIFA / Guardian match reports"
    credit_font = base.font(11)
    tw, _ = base.text_size(draw, credit, credit_font, stroke=1)
    draw.text((W - tw - 10, H - 21), credit, font=credit_font, fill=(235, 235, 235), stroke_width=1, stroke_fill="black")
    pulse = int(7 + 4 * math.sin(progress * math.pi * 2))
    draw.ellipse((W - 52 - pulse, 101 - pulse, W - 52 + pulse, 101 + pulse), fill=match["accent"])
    return image


def make_video(match, lang, spec, durations, out_dir):
    base.set_language_fonts(lang)
    cover_frame = make_growth_thumbnail(match, spec, lang, ROOT, variant="primary")
    temp = out_dir / f"_{lang}_video_only.mp4"
    writer = imageio.get_writer(
        temp,
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
        output_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    try:
        for scene_idx, duration in enumerate(durations):
            total = math.ceil(duration * FPS)
            for frame_idx in range(total):
                progress = frame_idx / max(1, total - 1)
                if scene_idx == 0 and frame_idx < min(total, FPS):
                    frame = cover_frame.copy()
                else:
                    frame = frame_for(match, spec, scene_idx, progress)
                zoom = 1.0 + 0.008 * progress
                nw, nh = int(W * zoom), int(H * zoom)
                frame = frame.resize((nw, nh), Image.Resampling.LANCZOS)
                left, top = (nw - W) // 2, (nh - H) // 2
                array = np.asarray(frame.crop((left, top, left + W, top + H)))
                writer.append_data(array)
    finally:
        writer.close()
    save_growth_thumbnails(match, spec, lang, out_dir, ROOT)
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
        (out_dir / f"worldcup_iq_{match['number']}_{spec['suffix']}_upload_text.txt").write_text(spec["upload_text"], encoding="utf-8")
    (out_dir / "upload_texts_index.md").write_text(
        "\n".join(
            [
                "# Upload Text Index",
                "",
                f"- Japanese: `worldcup_iq_{match['number']}_japanese_openai_tts_synced.mp4` / `worldcup_iq_{match['number']}_japanese_upload_text.txt`",
                f"- Chinese: `worldcup_iq_{match['number']}_chinese_openai_tts_synced.mp4` / `worldcup_iq_{match['number']}_chinese_upload_text.txt`",
                f"- English: `worldcup_iq_{match['number']}_english_openai_tts_synced.mp4` / `worldcup_iq_{match['number']}_english_upload_text.txt`",
                "",
            ]
        ),
        encoding="utf-8",
    )
    (out_dir / "sync_timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "sources.md").write_text("# Sources\n\n" + "\n".join(f"- {line}" for line in match["sources"]) + "\n", encoding="utf-8")
    write_upload_workflow_files(out_dir, timing=timing, default_schedule_time=SCHEDULE_TIME)


def main():
    key = base.api_key()
    selected_matches = sys.argv[1:] or list(MATCHES)
    for match_key in selected_matches:
        match = MATCHES[match_key]
        out_dir = ROOT / "outputs" / match["output"]
        out_dir.mkdir(parents=True, exist_ok=True)
        base.OUT_DIR = out_dir
        timing = {}
        outputs = []
        for lang in ("ja", "zh", "en"):
            spec = dict(match["langs"][lang])
            spec["instructions"] = VOICE_INSTRUCTIONS[lang]
            audio_paths, speech_durations = base.create_tts_segments(key, lang, spec)
            durations = [duration + (0.18 if idx < len(speech_durations) - 1 else 0.0) for idx, duration in enumerate(speech_durations)]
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
