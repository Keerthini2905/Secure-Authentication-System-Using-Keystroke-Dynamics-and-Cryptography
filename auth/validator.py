import numpy as np
from biometrics.processor import normalize_vector
from config import DISTANCE_THRESHOLD


def match_vectors(v1, v2):
    a = normalize_vector(v1)
    b = normalize_vector(v2)
    # Euclidean distance
    d = float(np.linalg.norm(a - b))
    match = d <= DISTANCE_THRESHOLD
    # Debug print
    print(f"[Biometric Match] Distance: {d:.3f}, Threshold: {DISTANCE_THRESHOLD}, Match: {match}")
    return d, match
