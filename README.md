# 経済カレンダー自動配信システム — セットアップ手順

コードを書かなくても、ブラウザだけで完結します。

## STEP 1. GitHubの無料アカウントを作る
https://github.com/signup にアクセスして無料登録。

## STEP 2. 新しいリポジトリを作る
1. 右上の「+」→「New repository」
2. Repository name:例えば `economy-calendar`
3. 「Public」を選ぶ(購読URLを公開するため公開設定が必要)
4. 「Create repository」をクリック

## STEP 3. このフォルダの中身をアップロードする
1. 作ったリポジトリのページで「Add file」→「Upload files」
2. このフォルダ内の全ファイル・フォルダ(`events.json`、`generate_ics.py`、`.github`フォルダごと)をドラッグ&ドロップ
   - ※ `.github/workflows/build.yml` は必ず `.github/workflows/` というフォルダ構造を保ったままアップロードしてください
3. 「Commit changes」をクリック

## STEP 4. 自動化(Actions)が動くことを確認
1. リポジトリ上部の「Actions」タブを開く
2. 「Build Calendar」というジョブが自動で走り、緑のチェックが付けばOK
3. これで `calendar.ics` が自動生成されます

## STEP 5. 購読用URLを確認する
リポジトリ内の `calendar.ics` を開き、「Raw」ボタンを押すと表示されるURLが購読用URLです。形式はこうなります:

```
https://raw.githubusercontent.com/【あなたのユーザー名】/economy-calendar/main/calendar.ics
```

## STEP 6. 実際にスマホのカレンダーに登録する

**iPhone(標準カレンダー)の場合:**
1. 「設定」→「カレンダー」→「アカウント」→「アカウントを追加」→「その他」
2. 「購読カレンダーを追加」
3. サーバーの欄に、上のURLの `https://` の部分を `webcal://` に変えたものを入力
   ```
   webcal://raw.githubusercontent.com/【あなたのユーザー名】/economy-calendar/main/calendar.ics
   ```
4. 「次へ」→「保存」

**Googleカレンダーの場合:**
1. Googleカレンダーを開く → 左側「他のカレンダー」の「+」→「URLで追加」
2. 上の `https://` のURLをそのまま貼り付けて追加

## 更新のしかた(イベントを追加・修正したいとき)
1. GitHubのリポジトリ内で `events.json` を開く
2. 鉛筆マーク(Edit)をクリックして直接編集
3. 「Commit changes」で保存
4. 自動で `calendar.ics` が再生成され、購読している人全員のカレンダーに反映されます(反映タイミングはカレンダーアプリ側の更新間隔によります。だいたい半日〜1日以内)

## 今後の拡張アイデア
- 重要度(★の数)を events.json に追加し、色分け表示
- リマインダー(何分前に通知するか)を追加
- 複数の購読URL(初級者向け/上級トレーダー向けなど)を分ける
