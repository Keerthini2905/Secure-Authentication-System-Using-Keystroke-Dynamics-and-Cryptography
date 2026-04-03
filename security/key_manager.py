from cryptography.fernet import Fernet
from pathlib import Path

def generate_key(path):
    key = Fernet.generate_key()
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(key)
    return key

def load_key(path):
    p = Path(path)
    if not p.exists():
        return None
    return p.read_bytes()
