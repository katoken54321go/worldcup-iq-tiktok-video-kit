import json
import sys
from pathlib import Path

import generate_worldcup_iq_day10_other_matches as gen


REQUIRED_HASHTAGS = gen.REQUIRED_HASHTAGS

MATCHES = {
    "spain_cape_verde": {
        "number": "17",
        "output": "worldcup_iq_seventeenth_post_spain_cape_verde",
        "teams": ("SPAIN", "CABO VERDE"),
        "score": "SPAIN 0-0 CABO VERDE",
        "home_color": (210, 38, 42),
        "away_color": (38, 92, 180),
        "accent": (255, 218, 72),
        "mode": "waves",
        "day": "DAY 11",
        "hero_name": "VOZINHA",
        "tactic_label": "SPAIN PRESSURE, CABO VERDE BLOCK",
        "stats": [("74%", "SPAIN POSSESSION"), ("27", "SPAIN SHOTS"), ("7", "VOZINHA SAVES"), ("1", "DEBUT POINT")],
        "sources": [
            "AP match report: https://apnews.com/article/world-cup-spain-cape-verde-score-6aaf0fe892fd2c02fc068e3f9d84c53f",
            "ESPN match report: https://www.espn.com/soccer/report?gameId=760428",
            "Sky Sports analysis: https://www.skysports.com/football/news/11095/13554452/spain-0-0-cape-verde-african-nation-defying-one-of-biggest-mismatches-in-football-history-shows-beauty-of-the-game",
            "FOX clip notes: Vozinha made seven saves in Cape Verde's World Cup debut.",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "カーボベルデ、歴史的勝ち点！",
                "thumb": "スペインを0封した初陣",
                "titles": ["スペインが圧倒的に保持", "最後に立ちはだかった守護神", "初出場国が耐え切る", "グループHが一気に混戦"],
                "bodies": [
                    "保持率74パーセント\nシュート27本でも崩せない",
                    "40歳ボジーニャが7セーブ\n最後の壁になり続ける",
                    "守備ブロックを下げても集中\nデビュー戦で勝ち点1",
                    "スペインは痛い0-0\nカーボベルデには歴史的ドロー",
                ],
                "tts_segments": [
                    "カーボベルデ、歴史的勝ち点です！ 初出場のワールドカップで、強豪スペインをゼロ対ゼロに抑えました。",
                    "スペインは保持率七十四パーセント、シュート二十七本。押し込む時間は圧倒的でしたが、最後の一枚を破れません。",
                    "立ちはだかったのは四十歳の守護神、ボジーニャ。七つのセーブで、何度もスペインの決定機を止めました。",
                    "カーボベルデは自陣深くに下がっても、中央を閉じ、クロスにも最後まで体を投げ出しました。",
                    "スペインにとっては痛いドロー。しかしカーボベルデにとっては、国の歴史に残るワールドカップ初勝ち点です！",
                ],
                "upload_text": (
                    "カーボベルデが、ワールドカップ初出場でスペインと0-0の歴史的ドロー。\n\n"
                    "スペインは保持率74%、シュート27本と押し込みましたが、40歳GKボジーニャが7セーブ。\n"
                    "カーボベルデは最後まで守備ブロックを崩さず、デビュー戦で貴重な勝ち点1を手にしました。\n\n"
                    "#スペイン代表 #カーボベルデ代表 #ワールドカップ #W杯 #ボジーニャ #試合結果 #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "佛得角拿到历史1分！",
                "thumb": "首秀零封西班牙",
                "titles": ["西班牙全面控球", "最后一道墙是门将", "世界杯首秀顶住压力", "H组立刻变得复杂"],
                "bodies": [
                    "西班牙控球率74%\n27次射门仍无法破门",
                    "40岁门将沃齐尼亚7次扑救\n一次次挡住机会",
                    "防线不断后退但保持集中\n首场比赛拿到1分",
                    "西班牙失望收场\n佛得角创造历史",
                ],
                "tts_segments": [
                    "佛得角拿到历史性一分！世界杯首秀，他们零比零逼平强大的西班牙。",
                    "西班牙控球率达到七十四%，完成二十七次射门，比赛大部分时间都在压着对手踢。",
                    "但四十岁的门将沃齐尼亚成为最后一道墙，完成七次扑救，让西班牙始终无法破门。",
                    "佛得角的防线不断后退，但中路保护非常集中，每一次传中都有人补位。",
                    "对西班牙来说，这是失望的零比零。对佛得角来说，这是国家足球史上的世界杯第一分。",
                ],
                "upload_text": (
                    "佛得角世界杯首秀0-0战平西班牙，拿到历史性1分。\n\n"
                    "西班牙控球率74%，完成27次射门，但40岁门将沃齐尼亚完成7次扑救。\n"
                    "佛得角用顽强防守守住了这场平局。\n\n"
                    "#西班牙队 #佛得角队 #世界杯 #沃齐尼亚 #赛果解析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Cape Verde shock Spain!",
                "thumb": "A DEBUT POINT FOR HISTORY",
                "titles": ["Spain controlled everything", "Vozinha became the wall", "Cape Verde survived", "Group H is wide open"],
                "bodies": [
                    "74 percent possession\n27 shots, but no breakthrough",
                    "40-year-old Vozinha makes seven saves\nThe final barrier all night",
                    "Deep block, total focus\nA World Cup debut point",
                    "Spain drop two points\nCape Verde make history",
                ],
                "tts_segments": [
                    "Cape Verde have shocked Spain! On their World Cup debut, they held the European giants to a nil-nil draw.",
                    "Spain had seventy-four percent possession and twenty-seven shots. The pressure was constant, but the final touch never arrived.",
                    "The hero was forty-year-old goalkeeper Vozinha, who made seven saves and became the final wall in Atlanta.",
                    "Cape Verde defended deep, protected the center, and threw bodies at every cross until the final whistle.",
                    "For Spain, it is two points dropped. For Cape Verde, it is a historic first World Cup point.",
                ],
                "upload_text": (
                    "Cape Verde held Spain to a stunning 0-0 draw on their World Cup debut.\n\n"
                    "Spain had 74% possession and 27 shots, but 40-year-old Vozinha made seven saves.\n"
                    "A deep block, total focus, and a historic first World Cup point.\n\n"
                    "#Spain #CapeVerde #WorldCup #Vozinha #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "belgium_egypt": {
        "number": "18",
        "output": "worldcup_iq_eighteenth_post_belgium_egypt",
        "teams": ("BELGIUM", "EGYPT"),
        "score": "BELGIUM 1-1 EGYPT",
        "home_color": (190, 20, 38),
        "away_color": (205, 40, 45),
        "accent": (255, 218, 72),
        "mode": "late",
        "day": "DAY 11",
        "hero_name": "LUKAKU",
        "tactic_label": "LUKAKU RUN FORCES THE OWN GOAL",
        "stats": [("19'", "ASHOUR GOAL"), ("66'", "HANY OWN GOAL"), ("1", "BELGIUM POINT"), ("1", "EGYPT POINT")],
        "sources": [
            "Guardian report: https://www.theguardian.com/football/2026/jun/15/belgium-egypt-world-cup-2026-group-g-match-report",
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/15/belgium-v-egypt-world-cup-2026-live",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760426",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "エジプト、勝利目前で惜しい！",
                "thumb": "ルカク投入で流れが変わる",
                "titles": ["19分、アシュールが先制", "ベルギーは前半苦しむ", "66分、ルカクが流れを変える", "グループGは全チーム1点"],
                "bodies": [
                    "サラーが絡んだ形から一撃\nエジプトがW杯で初めてリード",
                    "ドクとトロサールを封じる\nエジプト守備が主導権を奪う",
                    "投入直後のルカクがゴール前へ\nハニーのオウンゴールを誘発",
                    "勝ち切れないベルギー\n勝ち切りたかったエジプト",
                ],
                "tts_segments": [
                    "エジプト、勝利目前で惜しいドローです！ ベルギーと一対一、グループG初戦は熱い引き分けになりました。",
                    "十九分、エマム・アシュールが強烈な一撃。サラーも絡んだ形から、エジプトがワールドカップで初めてリードを奪います。",
                    "ベルギーは前半、ドクとトロサールが封じられ、攻撃の幅を作れませんでした。",
                    "流れを変えたのは六十六分のルカク投入。入った直後にゴール前へ走り込み、モハメド・ハニーのオウンゴールを誘発します。",
                    "ベルギーは救われた勝ち点一。エジプトは勝ち切りたかった勝ち点一。グループGは全チームが並びました！",
                ],
                "upload_text": (
                    "ベルギーとエジプトは1-1のドロー。\n\n"
                    "19分、エマム・アシュールが先制。エジプトは守備でもベルギーのサイドを封じました。\n"
                    "しかし66分、投入直後のルカクがゴール前へ走り込み、モハメド・ハニーのオウンゴールを誘発。\n\n"
                    "ベルギーは救われた勝ち点1、エジプトは勝ち切りたかった勝ち点1です。\n\n"
                    "#ベルギー代表 #エジプト代表 #ルカク #サラー #ワールドカップ #W杯 #試合結果 #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "埃及差点赢下比利时！",
                "thumb": "卢卡库替补改变比赛",
                "titles": ["第19分钟，阿舒尔破门", "比利时上半场很被动", "第66分钟，卢卡库制造改变", "G组四队同积1分"],
                "bodies": [
                    "萨拉赫参与进攻\n阿舒尔打进精彩进球",
                    "埃及限制边路\n多库和特罗萨德很难发挥",
                    "卢卡库替补登场冲击禁区\n造成哈尼乌龙",
                    "比利时逃回1分\n埃及错过历史胜利",
                ],
                "tts_segments": [
                    "埃及差一点赢下比利时！一比一的结果，让G组第一轮全部回到同一起点。",
                    "第十九分钟，埃马姆·阿舒尔打进精彩进球。萨拉赫参与进攻，埃及在世界杯上取得领先。",
                    "上半场比利时非常被动，多库和特罗萨德被限制，边路优势没有打出来。",
                    "第六十六分钟，卢卡库替补登场后立刻冲击禁区，造成穆罕默德·哈尼乌龙，比利时扳平比分。",
                    "比利时拿到救命一分，埃及错过历史性胜利。这个小组，悬念已经拉满。",
                ],
                "upload_text": (
                    "比利时1-1战平埃及。\n\n"
                    "第19分钟，埃马姆·阿舒尔破门，埃及一度领先。\n"
                    "第66分钟，卢卡库替补登场后冲击禁区，造成穆罕默德·哈尼乌龙，比利时扳平。\n\n"
                    "埃及差点拿到历史性胜利，比利时则惊险拿到1分。\n\n"
                    "#比利时队 #埃及队 #卢卡库 #萨拉赫 #世界杯 #赛果解析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Egypt nearly stun Belgium!",
                "thumb": "LUKAKU CHANGES THE GAME",
                "titles": ["19': Ashour strikes", "Belgium struggle wide", "66': Lukaku forces chaos", "Group G stays level"],
                "bodies": [
                    "Salah helps create the opener\nAshour gives Egypt a famous lead",
                    "Doku and Trossard are contained\nBelgium lose their rhythm",
                    "Lukaku attacks the box instantly\nHany turns it into his own net",
                    "Belgium rescued a point\nEgypt will feel they deserved more",
                ],
                "tts_segments": [
                    "Egypt nearly stunned Belgium! A one-one draw in Seattle leaves Group G completely level after the opening round.",
                    "In the nineteenth minute, Emam Ashour struck first after a move involving Mohamed Salah, giving Egypt a famous World Cup lead.",
                    "Belgium struggled in the first half. Jeremy Doku and Leandro Trossard were contained, and the attack lost its width.",
                    "Then Romelu Lukaku came on in the sixty-sixth minute and immediately attacked the box, forcing Mohamed Hany into the own goal.",
                    "Belgium rescued a point. Egypt will feel they deserved all three. Group G is already wide open.",
                ],
                "upload_text": (
                    "Belgium and Egypt drew 1-1 in Group G.\n\n"
                    "Emam Ashour put Egypt ahead in the 19th minute after a move involving Mohamed Salah.\n"
                    "Belgium struggled until Romelu Lukaku came on and forced the Mohamed Hany own goal in the 66th minute.\n\n"
                    "Belgium rescued a point. Egypt came so close to history.\n\n"
                    "#Belgium #Egypt #Lukaku #Salah #WorldCup #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "saudi_uruguay": {
        "number": "19",
        "output": "worldcup_iq_nineteenth_post_saudi_uruguay",
        "teams": ("SAUDI ARABIA", "URUGUAY"),
        "score": "SAUDI ARABIA 1-1 URUGUAY",
        "home_color": (0, 112, 70),
        "away_color": (90, 175, 230),
        "accent": (112, 232, 169),
        "mode": "late",
        "day": "DAY 11",
        "hero_name": "MAXI ARAUJO",
        "tactic_label": "ARAUJO REACTS TO THE SECOND BALL",
        "stats": [("40'", "AL-AMRI GOAL"), ("80'", "ARAUJO EQUALIZER"), ("1", "SAUDI POINT"), ("1", "URUGUAY POINT")],
        "sources": [
            "Guardian live report: https://www.theguardian.com/football/live/2026/jun/15/saudi-arabia-v-uruguay-world-cup-2026-live",
            "The Analyst stats: https://theanalyst.com/articles/saudi-arabia-vs-uruguay-stats-world-cup-2026",
            "FOX clip notes: Maxi Araujo equalized in the 79th/80th minute after a rebound.",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "サウジ、ウルグアイを追い詰めた！",
                "thumb": "終盤アラウホが救う",
                "titles": ["40分、アルアムリが先制", "後半はウルグアイが押し込む", "80分、アラウホが反応", "グループHは全試合ドロー"],
                "bodies": [
                    "コーナー後のこぼれを逃さない\nサウジが先に試合を動かす",
                    "バルベルデを中央へ\nウルグアイが圧力を強める",
                    "GKが弾いた次のボール\nマキシ・アラウホが押し込む",
                    "スペインもウルグアイも引き分け\nH組は完全に混戦",
                ],
                "tts_segments": [
                    "サウジアラビアがウルグアイを追い詰めました！ 一対一、グループHはまたしてもドローです。",
                    "四十分、アブドゥレラー・アルアムリが先制。コーナー後のこぼれ球を逃さず、サウジが先に試合を動かしました。",
                    "後半のウルグアイは、バルベルデを中央へ移して圧力を強めます。押し込みながらも、なかなか一点が遠い展開でした。",
                    "それでも八十分、GKが弾いた次のボールにマキシ・アラウホが反応。同点弾でウルグアイを救います。",
                    "サウジには大きな勝ち点一。ウルグアイには苦しい勝ち点一。スペインも含め、グループHは完全に混戦です！",
                ],
                "upload_text": (
                    "サウジアラビアとウルグアイは1-1のドロー。\n\n"
                    "40分、アブドゥレラー・アルアムリが先制。\n"
                    "後半はウルグアイが押し込み、80分にマキシ・アラウホがこぼれ球を押し込んで同点に追いつきました。\n\n"
                    "グループHはスペインも含めて波乱のスタートです。\n\n"
                    "#サウジアラビア代表 #ウルグアイ代表 #マキシアラウホ #ワールドカップ #W杯 #試合結果 #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "沙特逼平乌拉圭！",
                "thumb": "阿劳霍终盘救主",
                "titles": ["第40分钟，阿姆里破门", "乌拉圭下半场加强压迫", "第80分钟，阿劳霍补射", "H组全部打成平局"],
                "bodies": [
                    "角球后的第二落点\n沙特先取得领先",
                    "巴尔韦德移到中路\n乌拉圭持续压上",
                    "门将扑出第一下\n阿劳霍抓住第二点",
                    "西班牙和乌拉圭都没有赢\nH组彻底开放",
                ],
                "tts_segments": [
                    "沙特阿拉伯逼平乌拉圭！一比一，H组又出现一场平局。",
                    "第四十分钟，阿卜杜拉·阿姆里抓住角球后的第二落点，为沙特先拔头筹。",
                    "下半场乌拉圭把巴尔韦德移到中路，持续加强压迫，但一直缺少最后一击。",
                    "第八十分钟，门将扑出第一下后，马克西·阿劳霍迅速补射，把比分扳平。",
                    "沙特拿到重要一分，乌拉圭惊险保住一分。H组现在完全开放。",
                ],
                "upload_text": (
                    "沙特阿拉伯1-1战平乌拉圭。\n\n"
                    "第40分钟，阿卜杜拉·阿姆里利用角球后的第二落点破门。\n"
                    "第80分钟，马克西·阿劳霍补射扳平，帮助乌拉圭拿到1分。\n\n"
                    "H组两场首轮比赛全部打平，局势非常开放。\n\n"
                    "#沙特队 #乌拉圭队 #马克西阿劳霍 #世界杯 #赛果解析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Saudi Arabia hold Uruguay!",
                "thumb": "ARAUJO RESCUES URUGUAY",
                "titles": ["40': Al-Amri strikes", "Uruguay push after halftime", "80': Araujo reacts", "Group H is all draws"],
                "bodies": [
                    "A corner scramble, then the rebound\nSaudi Arabia move in front",
                    "Valverde shifts central\nUruguay increase the pressure",
                    "The keeper parries the first ball\nMaxi Araujo arrives for the second",
                    "Spain draw, Uruguay draw\nGroup H is already wide open",
                ],
                "tts_segments": [
                    "Saudi Arabia have held Uruguay! A one-one draw in Miami keeps Group H completely unpredictable.",
                    "In the fortieth minute, Abdulelah Al-Amri reacted after a corner scramble and put Saudi Arabia in front.",
                    "Uruguay pushed harder after halftime, with Federico Valverde moving central and helping them control territory.",
                    "In the eightieth minute, the first header was saved, but Maxi Araujo reacted fastest to score the equalizer.",
                    "A huge point for Saudi Arabia, a rescued point for Uruguay. With Spain also drawing, Group H is already wide open.",
                ],
                "upload_text": (
                    "Saudi Arabia held Uruguay to a 1-1 draw in Group H.\n\n"
                    "Abdulelah Al-Amri scored after a corner scramble in the 40th minute.\n"
                    "Uruguay pushed back after halftime, and Maxi Araujo equalized from the rebound in the 80th minute.\n\n"
                    "Spain drew. Uruguay drew. Group H is wide open.\n\n"
                    "#SaudiArabia #Uruguay #MaxiAraujo #WorldCup #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
    "iran_new_zealand": {
        "number": "20",
        "output": "worldcup_iq_twentieth_post_iran_new_zealand",
        "teams": ("IRAN", "NEW ZEALAND"),
        "score": "IRAN 2-2 NEW ZEALAND",
        "home_color": (45, 150, 90),
        "away_color": (35, 35, 35),
        "accent": (255, 218, 72),
        "mode": "waves",
        "day": "DAY 11",
        "hero_name": "ELI JUST",
        "tactic_label": "JUST SCORES, IRAN RESPONDS TWICE",
        "stats": [("2", "ELI JUST GOALS"), ("2", "IRAN EQUALIZERS"), ("8-4", "NZL SHOTS ON TARGET"), ("1", "POINT EACH")],
        "sources": [
            "Guardian live/report: https://www.theguardian.com/football/live/2026/jun/16/fifa-world-cup-2026-live-iran-v-new-zealand-updates-irn-vs-nzl-group-f-match-score-latest",
            "ESPN report: https://www.espn.com/soccer/report/_/gameId/760427",
            "Sky Sports report: https://www.skysports.com/football/iran-vs-new-zealand/report/549779",
            "New Zealand Football report: https://www.nzfootball.co.nz/newsarticle/166930",
        ],
        "langs": {
            "ja": {
                "suffix": "japanese",
                "footer": "W杯サッカーIQラボ",
                "hook": "撃ち合い、2-2決着！",
                "thumb": "ジャスト2発、イラン2度追いつく",
                "titles": ["ニュージーランドが2度リード", "クリス・ウッドが起点", "イランは2度追いつく", "G組は全チーム勝ち点1"],
                "bodies": [
                    "イーライ・ジャストが2得点\nW杯で歴史的なブレース",
                    "ウッドが2アシスト\n前線の基準点として効く",
                    "レザイアンとモヘビが同点弾\n折れないメンタルを示す",
                    "ベルギーもエジプトもドロー\nG組は横一線で次戦へ",
                ],
                "tts_segments": [
                    "イラン対ニュージーランドは、撃ち合いの二対二です！ グループGは最後まで熱い展開になりました。",
                    "ニュージーランドはイーライ・ジャストが二得点。クリス・ウッドのサポートも効き、二度リードを奪います。",
                    "それでもイランは折れません。ラミン・レザイアンが一度目の同点弾を決め、試合を戻しました。",
                    "さらに後半、モハマド・モヘビがヘディングで再び同点。イランが二度追いつく粘りを見せます。",
                    "ベルギー対エジプトも引き分け。グループGは全チーム勝ち点一で、次戦が一気に重要になりました！",
                ],
                "upload_text": (
                    "イランとニュージーランドは2-2のドロー。\n\n"
                    "ニュージーランドはイーライ・ジャストが2得点、クリス・ウッドが2アシスト。\n"
                    "イランはラミン・レザイアン、モハマド・モヘビの得点で二度追いつきました。\n\n"
                    "グループGは全チーム勝ち点1。次戦が一気に重要になります。\n\n"
                    "#イラン代表 #ニュージーランド代表 #イーライジャスト #クリスウッド #ワールドカップ #W杯 #試合結果 #戦術分析 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "zh": {
                "suffix": "chinese",
                "footer": "世界杯足球IQ实验室",
                "hook": "2比2，疯狂对攻！",
                "thumb": "贾斯特双响，伊朗两度追平",
                "titles": ["新西兰两次领先", "克里斯·伍德成为支点", "伊朗两次追回", "G组四队同积1分"],
                "bodies": [
                    "伊莱·贾斯特打进两球\n创造新西兰世界杯历史",
                    "伍德送出两次助攻\n前场支点作用明显",
                    "雷扎伊安与莫赫比破门\n伊朗展现韧性",
                    "比利时和埃及也打平\nG组全部回到同一起点",
                ],
                "tts_segments": [
                    "伊朗和新西兰踢出疯狂的二比二！G组第一轮，悬念彻底拉满。",
                    "新西兰两次领先，伊莱·贾斯特完成梅开二度，创造了球队世界杯历史。",
                    "克里斯·伍德也非常关键，两次送出助攻，在前场成为稳定支点。",
                    "但伊朗没有放弃。雷扎伊安先扳平一次，莫哈马德·莫赫比下半场头球再次追平。",
                    "比利时和埃及也是平局。G组四支球队全部一分，下一轮会非常关键。",
                ],
                "upload_text": (
                    "伊朗2-2战平新西兰。\n\n"
                    "新西兰的伊莱·贾斯特梅开二度，克里斯·伍德送出两次助攻。\n"
                    "伊朗则依靠雷扎伊安和莫赫比的进球两度追平。\n\n"
                    "G组四队首轮全部积1分，局势完全开放。\n\n"
                    "#伊朗队 #新西兰队 #伊莱贾斯特 #克里斯伍德 #世界杯 #赛果解析 #足球战术 "
                    + REQUIRED_HASHTAGS
                ),
            },
            "en": {
                "suffix": "english",
                "footer": "World Cup IQ Lab",
                "hook": "Four goals, no winner!",
                "thumb": "JUST DOUBLE, IRAN FIGHT BACK",
                "titles": ["New Zealand lead twice", "Chris Wood is the platform", "Iran equalize twice", "Group G is level"],
                "bodies": [
                    "Eli Just scores two\nA historic All Whites brace",
                    "Chris Wood assists both\nThe front-line reference point",
                    "Rezaeian and Mohebi answer\nIran refuse to break",
                    "Belgium draw, Egypt draw\nEveryone in Group G has one point",
                ],
                "tts_segments": [
                    "Four goals, no winner! Iran and New Zealand produced a thrilling two-two draw in Group G.",
                    "New Zealand led twice through Eli Just, who scored a historic World Cup brace for the All Whites.",
                    "Chris Wood was the platform, assisting both goals and giving New Zealand a clear attacking outlet.",
                    "Iran answered twice. Ramin Rezaeian equalized first, then Mohammad Mohebi headed in the second response.",
                    "Belgium and Egypt also drew, so every team in Group G sits on one point. The next round is massive.",
                ],
                "upload_text": (
                    "Iran and New Zealand drew 2-2 in a wild Group G opener.\n\n"
                    "Eli Just scored twice for New Zealand, with Chris Wood assisting both goals.\n"
                    "Iran answered through Ramin Rezaeian and Mohammad Mohebi to equalize twice.\n\n"
                    "Every team in Group G now has one point.\n\n"
                    "#Iran #NewZealand #EliJust #ChrisWood #WorldCup #MatchAnalysis #FootballTactics "
                    + REQUIRED_HASHTAGS
                ),
            },
        },
    },
}


def main():
    gen.DAY = "DAY 11"
    gen.MATCHES.clear()
    gen.MATCHES.update(MATCHES)
    selected = sys.argv[1:] or list(MATCHES)
    key = gen.base.api_key()
    for match_key in selected:
        match = MATCHES[match_key]
        out_dir = gen.ROOT / "outputs" / match["output"]
        out_dir.mkdir(parents=True, exist_ok=True)
        gen.base.OUT_DIR = out_dir
        timing = {}
        outputs = []
        for lang in ("ja", "zh", "en"):
            spec = dict(match["langs"][lang])
            spec["instructions"] = gen.VOICE_INSTRUCTIONS[lang]
            audio_paths, speech_durations = gen.base.create_tts_segments(key, lang, spec)
            durations = [duration + (0.18 if idx < len(speech_durations) - 1 else 0.0) for idx, duration in enumerate(speech_durations)]
            gen.validate_video_duration(sum(durations), f"{match_key} {lang} narration")
            video = gen.make_video(match, lang, spec, durations, out_dir)
            audio = gen.base.concatenate_tts(lang, audio_paths)
            outputs.append(gen.mux(match, spec, video, audio, out_dir))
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
        gen.write_support_files(match, out_dir, timing)
        for output in outputs:
            print(output)


if __name__ == "__main__":
    main()
