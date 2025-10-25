# utils/storage.py

import json
import os
from config import USER_DB_PATH


def load_users():
    """Load users from JSON file."""
    if os.path.exists(USER_DB_PATH):
        with open(USER_DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_users(users):
    """Save user data to disk."""
    os.makedirs(os.path.dirname(USER_DB_PATH), exist_ok=True)
    with open(USER_DB_PATH, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)
