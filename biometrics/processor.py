import numpy as np
from config import FEATURE_VECTOR_LENGTH

def normalize_vector(vec):
    if not vec:
        return np.zeros(FEATURE_VECTOR_LENGTH)
    arr = np.array(vec, dtype=float)
    # scale to mean 0, std 1 if possible
    if arr.std() > 1e-9:
        arr = (arr - arr.mean()) / arr.std()
    # pad or truncate
    if arr.size < FEATURE_VECTOR_LENGTH:
        pad = np.zeros(FEATURE_VECTOR_LENGTH - arr.size)
        out = np.concatenate([arr, pad])
    else:
        out = arr[:FEATURE_VECTOR_LENGTH]
    return out
