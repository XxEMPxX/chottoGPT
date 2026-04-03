#!/bin/bash
# chottoGPT 起動スクリプト

cd "$(dirname "$0")"

# 仮想環境を有効化
source venv/bin/activate

# Streamlit でアプリ起動
streamlit run app.py