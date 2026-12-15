#!/usr/bin/env bash

set -e

cd "$(dirname "$0")/.."

mkdir -p data/raw

curl -fL \
    "https://raw.githubusercontent.com/sumitrodatta/bball-reference-datasets/master/Data/Draft%20Pick%20History.csv" \
    -o data/raw/draft_history.csv

curl -fL \
    "https://raw.githubusercontent.com/sumitrodatta/bball-reference-datasets/master/Data/Advanced.csv" \
    -o data/raw/player_advanced.csv

echo "Historical NBA datasets downloaded successfully."
