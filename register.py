from utils.audio_utils import record_audio
from utils.feature_extraction import extract_embedding, transcribe_audio
from utils.db import init_db, save_voiceprint
import argparse

parser = argparse.ArgumentParser(description="Register a user's voice.")
parser.add_argument('--user', type=str, required=True, help='Username')
parser.add_argument('--duration', type=int, default=5, help='Duration of the recording in seconds')
args = parser.parse_args()

filename = f"data/{args.user}_register.wav"
input(f"Press Enter to start recording for {args.duration} seconds for user '{args.user}'...")
record_audio(filename, duration=args.duration)
embedding = extract_embedding(filename)
passphrase = transcribe_audio(filename)
conn = init_db()
save_voiceprint(conn, args.user, passphrase, embedding)
print("[INFO] Voice registration complete.")
