#!/bin/bash
# chottoGPT の初期セットアップ

cd "$(dirname "$0")"

# 仮想環境を作成（初回のみ）
python3 -m venv venv

# 仮想環境を有効化
source venv/bin/activate

# pip を最新版に
pip install --upgrade pip

# 必要なライブラリをインストール
pip install -r requirements.txt