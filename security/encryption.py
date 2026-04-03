from cryptography.fernet import Fernet
from .key_manager import load_key, generate_key
from config import KEY_FILE
from pathlib import Path


def _get_key_bytes(create_if_missing: bool = False):
    key = load_key(KEY_FILE)
    if key is None and create_if_missing:
        key = generate_key(KEY_FILE)
    return key


def encrypt_bytes(data: bytes) -> bytes:
    # Ensure a key exists when encrypting
    key = _get_key_bytes(create_if_missing=True)
    f = Fernet(key)
    return f.encrypt(data)


def decrypt_bytes(token: bytes) -> bytes:
    # Do NOT generate a new key when attempting to decrypt; require existing key
    key = _get_key_bytes(create_if_missing=False)
    if key is None:
        raise FileNotFoundError('Encryption key not found')
    f = Fernet(key)
    return f.decrypt(token)
