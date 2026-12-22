@echo off
setlocal enabledelayedexpansion

:: -----------------------------------------------
:: XeLaTeX Auto-Compiler for Windows
:: Usage: compile.bat [filename.tex]
:: -----------------------------------------------

:: --- تنظیمات ---
set "TEX_FILE=%~1"
if "%TEX_FILE%"=="" set "TEX_FILE=neveshtuft.tex"
set "BASE=%TEX_FILE:.tex=%"

echo ========================================
echo   XeLaTeX Compiler
echo ========================================

:: --- بررسی وجود فایل ---
if not exist "%TEX_FILE%" (
    echo [ERROR] File '%TEX_FILE%' not found.
    pause
    exit /b 1
)

:: --- بررسی نصب xelatex ---
where xelatex >nul 2>&1
if errorlevel 1 (
    echo [ERROR] xelatex is not installed or not in PATH.
    echo Install MiKTeX from: https://miktex.org/download
    echo or TeX Live from:    https://tug.org/texlive/
    pause
    exit /b 1
)

echo [INFO] Compiling: %TEX_FILE%

:: --- Pass 1 ---
echo.
echo --- Pass 1 ---
xelatex -interaction=nonstopmode "%TEX_FILE%"
bibtex "%BASE%"
makeglossaries "%BASE%"
xelatex -interaction=nonstopmode "%TEX_FILE%"
if errorlevel 1 (
    echo [ERROR] Compilation failed on Pass 1.
    echo Check %BASE%.log for details.
    pause
    exit /b 1
)
echo [OK] Pass 1 succeeded.

:: --- Pass 2 (برای TOC و references) ---
echo.
echo --- Pass 2 ---
xelatex -interaction=nonstopmode "%TEX_FILE%"
makeglossaries "%BASE%"
xelatex -interaction=nonstopmode "%TEX_FILE%"
if errorlevel 1 (
    echo [ERROR] Compilation failed on Pass 2.
    echo Check %BASE%.log for details.
    pause
    exit /b 1
)
echo [OK] Pass 2 succeeded.

:: --- پاک‌سازی فایل‌های موقت ---
echo.
echo --- Cleaning up auxiliary files ---
for %%e in (aux out toc lof lot bbl blg fls fdb_latexmk synctex.gz) do (
    if exist "%BASE%.%%e" (
        del /f /q "%BASE%.%%e"
        echo   Removed: %BASE%.%%e
    )
)

:: --- نتیجه ---
if exist "%BASE%.pdf" (
    echo.
    echo ========================================
    echo   Done! Output: %BASE%.pdf
    echo ========================================
    :: باز کردن PDF به صورت خودکار
    :: start "" "%BASE%.pdf"
) else (
    echo [ERROR] PDF not generated. Something went wrong.
    pause
    exit /b 1
)

endlocal