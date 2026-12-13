#!/bin/sh
# Download the Treasury Fiscal Data series into archive/ (wrapper for fetch.py).
set -e
cd "$(dirname "$0")/.."
python3 scripts/fetch.py
