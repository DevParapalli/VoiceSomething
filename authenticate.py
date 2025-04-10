from utils.audio_utils import record_audio
from utils.feature_extraction import extract_embedding, transcribe_audio
from utils.db import init_db, get_voiceprint
from utils.similarity import is_match
import argparse

parser = argparse.ArgumentParser(description="Authenticate a user via voice.")
parser.add_argument('--user', type=str, required=True, help='Username')
parser.add_argument('--duration', type=int, default=5, help='Duration of the recording in seconds')
args = parser.parse_args()

filename = f"data/{args.user}_auth.wav"
input(f"Press Enter to start recording for {args.duration} seconds for user '{args.user}'...")
record_audio(filename, duration=args.duration)
new_embedding = extract_embedding(filename)
new_passphrase = transcribe_audio(filename)
conn = init_db()
stored_data, old_passphrase = get_voiceprint(conn, args.user)
if stored_data is None:
    print(f"[ERROR] No voiceprint found for user '{args.user}'.")
else:
    match, confidence = is_match(new_embedding, stored_data, old_passphrase, new_passphrase)
    if match:
        print(f"✅ Authentication successful. Confidence: {confidence:.2f}")
    else:
        print(f"❌ Authentication failed. Confidence: {confidence:.2f}")
