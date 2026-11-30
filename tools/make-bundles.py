#!/usr/bin/env python3
"""PDFを追加・差し替えたあとに実行すると、まとめPDFを作り直します。

  python3 tools/make-bundles.py

作られるもの（pdfs/ の中）
  <回>-2-set3.pdf   問題用紙＋解答用紙＋答え を1つに結合
  <回>-2-set2.pdf   問題用紙＋解答用紙 を1つに結合
  joho-kentei-2kyu-all.zip  すべての回（ページ上部のボタン用）

必要なもの: pip install pymupdf
"""

import os
import re
import sys
import zipfile

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_DIR = os.path.join(ROOT, "pdfs")
LABEL = {"q": "問題用紙", "s": "解答用紙", "a": "答え"}


def read_exams():
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    rows = re.findall(
        r'\{ n:(\d+), year:"[^"]*", term:"[^"]*"[^}]*?files:\{ "2":\{([^}]*)\} \} \}', html
    )
    out = []
    for num, body in rows:
        files = {}
        for key in ("q", "s", "a"):
            m = re.search(rf'{key}:"([^"]+)"', body)
            if m:
                files[key] = m.group(1)
        out.append((num, files))
    return out


def merge(paths, out):
    doc = pymupdf.open()
    for p in paths:
        src = pymupdf.open(os.path.join(ROOT, p))
        doc.insert_pdf(src)
        src.close()
    doc.save(out, garbage=4, deflate=True)
    doc.close()


def main():
    exams = read_exams()
    if not exams:
        sys.exit("index.html の EXAMS を読み取れませんでした。")

    made = 0
    all_files = []
    for num, files in exams:
        for key in ("q", "s", "a"):
            if key in files:
                all_files.append(files[key])

        if all(k in files for k in ("q", "s", "a")):
            merge([files[k] for k in ("q", "s", "a")],
                  os.path.join(PDF_DIR, f"{num}-2-set3.pdf"))
            made += 1
        if all(k in files for k in ("q", "s")):
            merge([files[k] for k in ("q", "s")],
                  os.path.join(PDF_DIR, f"{num}-2-set2.pdf"))
            made += 1

    with zipfile.ZipFile(os.path.join(PDF_DIR, "joho-kentei-2kyu-all.zip"),
                         "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in all_files:
            num = re.search(r"pdfs/(\d+)-2-(\w)\.pdf", path)
            if not num:
                continue
            z.write(os.path.join(ROOT, path),
                    f"第{num.group(1)}回_2級_{LABEL[num.group(2)]}.pdf")

    print(f"まとめPDF {made} 個 と 全回ZIP（{len(all_files)}ファイル）を作成しました。")


if __name__ == "__main__":
    main()
