from storage import database
from security import encryption
from utils.helpers import hash_password
from biometrics.processor import normalize_vector
import json


def register_user(username, password, feature_vec):
    try:
        if not username or not password:
            return False, 'Username and password are required.'
        if database.get_user(username):
            return False, 'User already exists.'

        norm = normalize_vector(feature_vec).tolist()
        enc = encryption.encrypt_bytes(json.dumps(norm).encode('utf-8'))
        payload = {
            'password_hash': hash_password(password),
            'features': enc.decode('utf-8')
        }
        database.set_user(username, payload)
        return True, 'Registered successfully.'
    except Exception as e:
        return False, f'Registration failed: {e}'
