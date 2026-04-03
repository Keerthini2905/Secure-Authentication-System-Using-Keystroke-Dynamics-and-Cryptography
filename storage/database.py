import json
from pathlib import Path
from config import DATA_FILE

def _ensure():
    p = Path(DATA_FILE)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        p.write_text('{}')

def load_all():
    _ensure()
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except Exception:
            # If file is empty or malformed, reset to empty dict
            return {}

def save_all(data):
    _ensure()
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

def get_user(username):
    data = load_all()
    return data.get(username)

def set_user(username, payload):
    data = load_all()
    data[username] = payload
    save_all(data)
