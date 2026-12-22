#!/usr/bin/env bash
# -----------------------------------------------
# XeLaTeX Auto-Compiler for macOS / Linux
# Usage: ./compile.sh [filename.tex]
# -----------------------------------------------

set -uo pipefail

# --- تنظیمات ---
TEX_FILE="${1:-neveshtuft.tex}"
BASE="${TEX_FILE%.tex}"

echo "========================================"
echo "  XeLaTeX Compiler"
echo "========================================"

# --- بررسی وجود فایل ---
if [[ ! -f "$TEX_FILE" ]]; then
    echo "[ERROR] File '$TEX_FILE' not found."
    exit 1
fi

# --- بررسی نصب xelatex ---
if ! command -v xelatex >/dev/null 2>&1; then
    echo "[ERROR] xelatex is not installed or not in PATH."
    echo "Install MacTeX from: https://tug.org/mactex/"
    echo "or via Homebrew:     brew install --cask mactex"
    exit 1
fi

echo "[INFO] Compiling: $TEX_FILE"

# --- Pass 1 ---
echo
echo "--- Pass 1 ---"
xelatex -interaction=nonstopmode "$TEX_FILE"
bibtex "$BASE"          || echo "[WARN] bibtex reported issues (continuing)."
makeglossaries "$BASE"  || echo "[WARN] makeglossaries reported issues (continuing)."
if ! xelatex -interaction=nonstopmode "$TEX_FILE"; then
    echo "[ERROR] Compilation failed on Pass 1."
    echo "Check $BASE.log for details."
    exit 1
fi
echo "[OK] Pass 1 succeeded."

# --- Pass 2 (برای TOC و references) ---
echo
echo "--- Pass 2 ---"
xelatex -interaction=nonstopmode "$TEX_FILE"
makeglossaries "$BASE"  || echo "[WARN] makeglossaries reported issues (continuing)."
if ! xelatex -interaction=nonstopmode "$TEX_FILE"; then
    echo "[ERROR] Compilation failed on Pass 2."
    echo "Check $BASE.log for details."
    exit 1
fi
echo "[OK] Pass 2 succeeded."

# --- پاک‌سازی فایل‌های موقت ---
echo
echo "--- Cleaning up auxiliary files ---"
for e in aux out toc lof lot bbl blg fls fdb_latexmk synctex.gz; do
    if [[ -f "$BASE.$e" ]]; then
        rm -f "$BASE.$e"
        echo "  Removed: $BASE.$e"
    fi
done

# --- نتیجه ---
if [[ -f "$BASE.pdf" ]]; then
    echo
    echo "========================================"
    echo "  Done! Output: $BASE.pdf"
    echo "========================================"
    # باز کردن PDF به صورت خودکار (macOS)
    # open "$BASE.pdf"
else
    echo "[ERROR] PDF not generated. Something went wrong."
    exit 1
fi
