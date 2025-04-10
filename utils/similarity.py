from scipy.spatial.distance import cosine
from rapidfuzz import fuzz

def is_match(embedding1, embedding2, passphrase1, passphrase2, threshold=1.5):
    audio_distance = cosine(embedding1, embedding2)
    text_ratio = fuzz.ratio(passphrase1, passphrase2)
    # print(f"[DEBUG] Passphrase 1: {passphrase1}")
    # print(f"[DEBUG] Passphrase 2: {passphrase2}")
    print(f"[DEBUG] Audio Distance: {audio_distance:.4f}")
    print(f"[DEBUG] Text Ratio: {text_ratio:.4f}")
    distance = audio_distance * (100 - text_ratio)
    print(f"[DEBUG] Total Distance: {distance:.4f}")
    return distance < threshold, 100 - distance

