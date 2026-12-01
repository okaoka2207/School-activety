# 情報技術検定 過去問（1級・2級・3級）

## このサイトについて

情報技術検定の過去問（第54回〜第76回）を、**1級Ⅰ・1級Ⅱ・2級・3級**に分けて、回ごとに**問題用紙・解答用紙・答え**の3つで配るページです。
ボタンを押すとPDFが新しいタブで開き、そのまま印刷も保存もできます。

**2級だけ**、その回のファイルを**1つのPDFにまとめたもの**も置いてあります（ZIPではないので、スマホでもそのまま開けます）。

- **3点セット** … 問題用紙＋解答用紙＋答え（答えは最後のページ）
- **問題＋解答用紙** … 答えを配らずに演習させたいとき用

ファイル名の級は `1a`＝1級Ⅰ、`1b`＝1級Ⅱ、`2`＝2級、`3`＝3級です。3級は**C言語版**を収録しています（JIS Full BASIC版は別冊のため未収録）。

ビルドも外部サービスも不要で、HTMLとPDFだけで動きます。GitHub Pages に置けば、URLを配るだけで誰でも使えます。

## ファイル構成

```
.
├── index.html              ← ページ本体（回の一覧もこの中）
├── pdfs/                   ← 過去問PDF
│   ├── 76-1a-q.pdf         ← 1級Ⅰ 問題用紙
│   ├── 76-1b-q.pdf         ← 1級Ⅱ 問題用紙
│   ├── 76-2-q.pdf          ← 2級 問題用紙
│   ├── 76-3-q.pdf          ← 3級 問題用紙
│   ├── （同じ回の s＝解答用紙、a＝答え）
│   ├── 76-2-set3.pdf       ← 2級のみ：3つを1つに結合したPDF
│   ├── 76-2-set2.pdf       ← 2級のみ：問題用紙＋解答用紙のPDF
│   ├── joho-kentei-2kyu-all.zip  ← 全回まとめ（ページ上部のボタン）
│   └── …
├── tools/make-bundles.py   ← まとめPDFを作り直すスクリプト
└── README.md
```

収録：第54回〜第76回の23回分 × 4種目（1級Ⅰ／1級Ⅱ／2級／3級）
未収録：第77回（2027年1月実施予定のため、まだ問題がありません）

## 公開のしかた（GitHub Pages）

### 先に確認：リポジトリはPublicか

**無料プラン（Free）では、PrivateリポジトリのGitHub Pagesは使えません。**
Privateのままだと Settings → Pages に公開元の選択が出ず、アップグレードの表示になります。

- 無料で公開する → リポジトリをPublicにする
　Settings → General → 一番下の Danger Zone → Change repository visibility → Public
- Privateのまま公開する → GitHub Pro（有料）以上にする
　※ どちらの場合も、公開されたサイト自体は誰でも見られます（URLを知っていれば）。

### 手順（ブランチ公開・いちばん簡単）

1. **Settings** を開く（表示されないときは上部の `…` メニューから）
2. 左サイドバーの **Code and automation** セクション → **Pages**
3. **Build and deployment** の **Source** を開く
4. 既定は `GitHub Actions` になっているので、**`Deploy from a branch`** に切り替える
5. Branch = `main`、フォルダ = `/(root)` を選んで **Save**
6. 1〜2分後、同じ画面の上部に `Your site is live at https://…` とURLが出る

`index.html` はリポジトリ直下、PDFは `pdfs/` に置きます（このフォルダ構成のまま）。

### 手順（GitHub Actions で公開する場合）

Source で `GitHub Actions` を選ぶ方式です。`.github/workflows/pages.yml` を同梱してあるので、
そのままコミットすれば push のたびに自動でデプロイされます。

1. Source を `GitHub Actions` にする
2. `main` にpushする（または Actions タブ →「Deploy to GitHub Pages」→ Run workflow）
3. 数十秒でデプロイ完了。Settings → Pages にURLが出る

## PDFを追加する

### 1. ファイル名

```
pdfs/<回>-2-<種類>.pdf
```


| 種類  | 意味       |
| --- | -------- |
| `q` | 問題用紙     |
| `s` | 解答用紙     |
| `a` | 答え（標準解答） |


例：第73回の2級なら `pdfs/73-2-q.pdf`、`pdfs/73-2-s.pdf`、`pdfs/73-2-a.pdf`

### 2. index.html に1行足す

`index.html` の上のほうにある `const EXAMS = [` で、該当する回の `files:{}` を書き換えます。

```js
// 変更前
{ n:73, year:"令和6", term:"後期", files:{} },

// 変更後
{ n:73, year:"令和6", term:"後期", files:{
    "2":{ q:"pdfs/73-2-q.pdf", s:"pdfs/73-2-s.pdf", a:"pdfs/73-2-a.pdf" }
} },
```

3つ揃っていなくても大丈夫です。書かなかった種類は自動で「準備中」になります。

### 3. まとめPDFを作り直す

PDFを足したら、回ごとのまとめPDFと全回ZIPを作り直します。このフォルダで：

```bash
pip install pymupdf       # 初回だけ
python3 tools/make-bundles.py
```

`index.html` の内容を読んで、`pdfs/` に次を作ります。

- `76-2-set3.pdf`（問題用紙＋解答用紙＋答え）
- `76-2-set2.pdf`（問題用紙＋解答用紙）
- `joho-kentei-2kyu-all.zip`（全回）

手元にPythonがない場合は、[PDF結合ツール](https://www.ilovepdf.com/ja/merge_pdf)などで
`73-2-q.pdf` + `73-2-s.pdf`（+ `73-2-a.pdf`）を結合して `73-2-set3.pdf` / `73-2-set2.pdf` の名前で置けば同じ結果になります。

### 4. 確認

ページを再読み込みすると、その回のボタンが有効になります。

## 「準備中」について

PDFが入っていない回・種類は「準備中」と表示されます。第77回は実施前なので「2027年1月実施予定」と出ます。
サイト上からPDFを追加する操作はありません（ページは配布専用で、誰でも触れると中身が壊れるため）。

## 注意

- 情報技術検定は**公益社団法人 全国工業高等学校長協会**が実施しています。日程・合格基準の最新情報は[公式の案内](https://zenkoukyo.or.jp/index_kentei/kentei_list/)で確認してください。
- 合格基準は2級70点以上（100点満点、試験時間50分）です。
- このページはPDFを配信するだけの静的なページです。URLを誰でも開ける状態になるので、配布範囲に注意してください。限定したい場合は、PrivateリポジトリにしてGitHub Pagesを使わず、校内の共有フォルダ等で配る形になります。
- 1ファイル100MBまで（GitHubの制限）。今回のPDFは1回あたり約250KBです。

&nbsp;