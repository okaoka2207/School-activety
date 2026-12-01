#!/usr/bin/env python3
"""PDFを追加・差し替えたあとに実行すると、まとめPDFを作り直します。

  python3 tools/make-bundles.py

作られるもの（pdfs/ の中）
  <回>-2-set3.pdf   問題用紙＋解答用紙＋答え を1つに結合
  <回>-2-set2.pdf   問題用紙＋解答用紙 を1つに結合
  joho-kentei-2kyu-all.zip  すべての回（ページ上部のボタン用）

必要なもの: pip install pymupdf
"""

import glob
import os
import re
import sys
import zipfile

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0])))
PDF_DIR = os.path.join(ROOT, "pdfs")
LABEL = {"q": "問題用紙", "s": "解答用紙", "a": "答え"}


def merge(paths, out):
    doc = pymupdf.open()
    for p in paths:
        src = pymupdf.open(p)
        doc.insert_pdf(src)
        src.close()
    doc.save(out, garbage=4, deflate=True)
    doc.close()


def main():
    nums = []
    for path in glob.glob(os.path.join(PDF_DIR, "*-2-q.pdf")):
        m = re.search(r"(\d+)-2-q\.pdf$", path)
        if m:
            nums.append(int(m.group(1)))
    nums.sort(reverse=True)
    if not nums:
        sys.exit("pdfs/ に <回>-2-q.pdf が見つかりません。")

    made = 0
    all_files = []
    for n in nums:
        f = {k: os.path.join(PDF_DIR, f"{n}-2-{k}.pdf") for k in ("q", "s", "a")}
        have = [k for k in ("q", "s", "a") if os.path.exists(f[k])]
        all_files += [f[k] for k in have]

        if all(os.path.exists(f[k]) for k in ("q", "s", "a")):
            merge([f[k] for k in ("q", "s", "a")], os.path.join(PDF_DIR, f"{n}-2-set3.pdf"))
            made += 1
        if all(os.path.exists(f[k]) for k in ("q", "s")):
            merge([f[k] for k in ("q", "s")], os.path.join(PDF_DIR, f"{n}-2-set2.pdf"))
            made += 1

    with zipfile.ZipFile(os.path.join(PDF_DIR, "joho-kentei-2kyu-all.zip"),
                         "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in all_files:
            m = re.search(r"(\d+)-2-(\w)\.pdf$", path)
            z.write(path, f"第{m.group(1)}回_2級_{LABEL[m.group(2)]}.pdf")

    print(f"まとめPDF {made} 個 と 全回ZIP（{len(all_files)}ファイル）を作成しました。")


main()
