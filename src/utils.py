# src/utils.py
import os
import json

def load_env_file(path=".env"):
    if not os.path.exists(path):
        return
    from dotenv import load_dotenv
    load_dotenv(path)
