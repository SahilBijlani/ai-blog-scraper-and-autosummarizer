#!/usr/bin/env bash
set -e
export $(cat .env | xargs) 2>/dev/null || true
python3 scripts/init_db.py
python3 -m src.tasks.run_pipeline
