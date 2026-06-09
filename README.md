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
- 中国語版は文字化け防止のため、生成スクリプトで `Microsoft YaHei` 系フォントを優先しています。
- 公式画像・選手ポートレートは、JFA公式ページ由来の素材を制作内で使用しています。再配布や商用利用時は各権利者の利用条件を確認してください。

## Output Policy

このリポジトリは制作物の管理用です。アップロード前には、各動画の最終フレーム確認、音声尺確認、投稿文の言語チェックを行ってください。
