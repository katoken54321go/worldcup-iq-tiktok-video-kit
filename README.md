# World Cup IQ TikTok Video Kit

サッカーワールドカップ向けの短尺TikTok動画を、 日本語・英語・中国語の3言語で制作するための素材、生成スクリプト、完成動画をまとめたリポジトリです。

## Concept

このアカウントでは、日本代表の活躍を世界へ発信することを目的に、同じテーマの動画を3言語で同時展開します。

- 日本語: 国内ファン向けに熱量高く、分かりやすく解説
- English: 海外のサッカーファンへ日本代表の見どころを発信
- 中文: 中国語圏の視聴者へ日本代表と大会の注目点を紹介

日本代表だけでなく、開幕戦から各国の試合結果、勝敗を分けたポイント、注目選手、戦術的な変化も扱える運用を想定しています。

## Contents

```text
outputs/
  worldcup_iq_first_post/    # 1本目: 日本代表の初戦で見る3ポイント
  worldcup_iq_second_post/   # 2本目: 堂安律の左足が止めにくい理由
  worldcup_iq_third_post/    # 3本目: 久保建英の受ける前のスキャン
  worldcup_iq_fourth_post/   # 4本目: ワールドカップ開幕直前のアカウント宣言回
  worldcup_iq_fifth_post/    # 5本目: メキシコ対南アフリカ開幕戦レビュー
  worldcup_iq_sixth_post/    # 6本目: 遠藤航離脱と町野修斗緊急招集
  worldcup_iq_seventh_post/  # 7本目: カナダ対ボスニア、W杯初勝ち点

soccer_tiktok_worldcup_iq/   # 初期企画・台本・構成メモ
work/                        # 動画生成スクリプトとローカル素材
```

各 `outputs/worldcup_iq_*_post/` には、次のファイルが入っています。

- `*_openai_tts.mp4`: OpenAI TTSナレーション入りの完成版動画
- `*_upload_text.txt`: TikTokアップロード欄へそのまま貼れる投稿文とハッシュタグ
- `*_thumbnail.jpg`: サムネイル画像。4本目などサムネを明示生成した回のみ
- `upload_texts_index.md`: 動画と投稿文の対応表

## Generated Videos

### 1. First Post

テーマ: 日本代表の初戦で見る3ポイント

- 前線の守備
- 中盤の立ち位置
- 右サイドの崩し

### 2. Second Post

テーマ: 堂安律の左足が、分かっていても止めにくい理由

- 縦と中の選択肢
- DFが一歩迷う構造
- 左足のシュートとラストパス

### 3. Third Post

テーマ: 久保建英は受ける前に勝っている

- 相手を見る
- 味方を見る
- スペースを見る
- ファーストタッチの向き

### 4. Fourth Post

テーマ: ワールドカップ開幕直前、アカウント宣言回

- 日本時間6/12(金)の開幕に向けた熱量ある告知
- 日本代表の活躍を3言語で世界へ発信する方針
- 日本代表だけでなく、各国の試合結果や戦術も扱う運用方針
- サムネイルで引きが出るように、公式系ビジュアルと選手画像を多めに使用

### 5. Fifth Post

テーマ: メキシコ対南アフリカ、ワールドカップ開幕戦レビュー

- メキシコが2-0で勝利
- 後方のミスから生まれた先制点と、右クロスからの追加点
- 3人の退場者によって試合の駆け引きが薄れた点も率直に解説
- 確認済みの試合数値のみを画面とナレーションに使用

### 6. Sixth Post

テーマ: 遠藤航のW杯離脱・代表引退表明と、町野修斗の緊急招集

- 遠藤航の功績と本人の言葉へ敬意を示す構成
- 町野修斗の代表実績、サイズ、前回大会での追加招集経験を紹介
- 遠藤と町野を同じ役割として扱わず、町野が前線へ加える得点力に注目
- 場面別音声の実測尺で映像を同期

### 7. Seventh Post

テーマ: カナダ対ボスニア・ヘルツェゴビナ、カナダW杯史上初の勝ち点

- 1-1の試合結果とサイル・ラリンの同点弾
- 選手写真と戦術ボードを同一画面に表示
- ボスニアのコーナーとカナダの同点場面を戦術図で再現
- 開催国カナダの歴史的な1ポイントを祝福

## Voiceover Direction

ナレーション生成では、常に次の方向性を使います。

```text
明るく熱量の高い日本人男性スポーツMC風で話してください。
ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。
声は力強く、聞き取りやすく、語尾に勢いを出してください。
ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。
特定の人物の声まねや口癖の再現はしないでください。
冒頭の一文は特に強く、視聴者を引き込むように読んでください。
```

## Regeneration

OpenAI APIキーを環境変数で渡すか、ローカルに `.openai_key` を配置してから実行します。

```powershell
py -3 work\generate_worldcup_iq_second_videos.py
py -3 work\generate_worldcup_iq_third_videos.py
py -3 work\generate_worldcup_iq_fourth_videos.py
py -3 work\generate_worldcup_iq_fifth_videos.py
py -3 work\generate_worldcup_iq_sixth_videos.py
py -3 work\generate_worldcup_iq_seventh_videos.py
```

言語を指定して一部だけ再生成することもできます。

```powershell
py -3 work\generate_worldcup_iq_fourth_videos.py ja
py -3 work\generate_worldcup_iq_fourth_videos.py en
py -3 work\generate_worldcup_iq_fourth_videos.py zh
```

## Notes

- `.openai_key` はリポジトリに含めません。
- `work/.video_deps/` のようなローカル依存キャッシュはリポジトリに含めません。
- 日本語版は `Meiryo` または `Yu Gothic` 系の日本語フォントを必ず使用します。
- 中国語版は文字化け防止のため、`Microsoft YaHei` または `SimSun` 系の中国語フォントを必ず使用します。
- 日本語版への中国語フォント適用、中国語版への日本語フォント適用は生成時検証でエラーにします。
- 英語版は `Arial` 系フォントを優先します。
- 公式画像・選手ポートレートは、JFA公式ページ由来の素材を制作内で使用しています。再配布や商用利用時は各権利者の利用条件を確認してください。
- 再生回数改善のため、今後のサムネイルは戦術図ではなく、主役選手の大写し、得点直後の歓喜、決定機、ビッグセーブなど感情が伝わる画を優先します。詳細は `soccer_tiktok_worldcup_iq/02_content_plan_30days/thumbnail_growth_rules.md` を参照してください。
- ゴール図解は、前半・後半で攻撃方向が入れ替わる前提で、場面ごとの左右方向を確認してから作成します。確認できない場合は左右断定の図解を避け、概念図として扱います。

## Video Duration Rule

- 今後制作する完成動画は、音楽の長さに合わせて必ず1分以内にします。
- エンコード時の端数やプラットフォーム側の丸めを考慮し、制作上限は59.5秒とします。
- OpenAI TTS生成後に各言語の音声尺を実測し、59.5秒を超える場合は映像生成前に台本を短縮します。
- 完成後にも映像と音声の実尺を検査し、60秒以上のファイルは納品しません。

## TikTok Studio Publishing Rule

- 完成した日本語版、中国語版、英語版をTikTok Studioへアップロードします。
- 各言語の `*_upload_text.txt` を説明欄へそのまま入力します。
- 楽曲は「お気に入り」から `DAI DAI FIFA WORLD CUP 2026` を選択します。
- 楽曲のオーディオ音量は `-15 dB` に設定します。
- 原則として制作当日の日本時間19:30に3言語版を予約投稿します。
- 予約後は、動画、投稿文、楽曲、音量、予約日時が正しいことを予約一覧で確認します。
- ユーザーが公開前に確認できるよう、即時投稿ではなく予約投稿を標準にします。

## Output Policy

すべての `*_upload_text.txt` には、次のハッシュタグを必ず含めます。

`#TikTokSoccerキャンペーン #tiktoksoccercampaign #soccertiktok`

このリポジトリは制作物の管理用です。アップロード前には、各動画の最終フレーム確認、音声尺確認、投稿文の言語チェックを行ってください。
