from storage import database
from security import encryption
from utils.helpers import hash_password
from auth.validator import match_vectors
import json

def login_user(username, password, feature_vec):
    rec = database.get_user(username)
    if not rec:
        return False, 'User not found.'
    if rec.get('password_hash') != hash_password(password):
        return False, 'Invalid password.'
    try:
        feat_str = rec.get('features')
        if not feat_str:
            return False, 'No biometric template stored for user.'
        enc = feat_str.encode('utf-8')
        dec = encryption.decrypt_bytes(enc)
        stored = json.loads(dec.decode('utf-8'))
    except FileNotFoundError:
        return False, 'Encryption key missing; cannot decrypt templates.'
    except Exception:
        return False, 'Failed to decrypt or parse stored features.'
    d, ok = match_vectors(stored, feature_vec)
    msg = f'Distance={d:.3f}. ' + ('Match' if ok else 'No match')
    return ok, msg
