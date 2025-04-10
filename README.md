# VoiceSomething

**VoiceSomething** is an offline voice authentication system built in Python. It allows users to register a voice passphrase and later authenticate using the same spoken phrase. The system relies solely on local models, ensuring full offline capability.

---

## How It Works

1. **Voice Registration**
   - The user provides a username.
   - The system records the user speaking the passphrase.
   - The recording is converted into a speaker embedding (voiceprint) and an audio transcript of the passphrase.
   - The embedding is saved in a local SQLite database with the passphrase.

2. **Voice Authentication**
   - The user provides the same username.
   - A new recording is taken of the user speaking the passphrase.
   - The spoken text is validated against the saved passphrase (using CMU Sphinx).
   - If valid, a new embedding is extracted and compared to the stored one using cosine similarity.
   - The result (match/failure) is returned with a confidence score.

3. **Security**
   - Spoken content must match the typed passphrase to prevent misuse.
   - Supports multiple users and passphrases.
   - Works completely offline.

---

## Preprocessing

- **Recording**
  - Audio is recorded using the `sounddevice` library.
  - Saved as 16-bit PCM WAV files (mono, 16kHz) using the `wave` module.

- **Speech-to-Text (Validation)**
  - CMU Sphinx (via `speech_recognition`) is used for offline transcription.
  - Transcription is checked to ensure the saved phrase matches the spoken one.

- **Speaker Embedding**
  - `resemblyzer` is used to convert voice into embeddings.
  - The model preprocesses and embeds the utterance into a fixed-length vector.

- **Storage**
  - Embeddings are pickled and saved in an SQLite database indexed by username and passphrase.

---

## Performance Observations

- **Accuracy**
  - The system performs well in quiet environments.
  - Cosine similarity threshold of ~2 gives a good trade-off between false positives and negatives.

- **Speed**
  - Recording, embedding, and matching take less than 3 seconds total.
  - Sphinx transcription is fast but less accurate on very short or noisy speech.

- **Limitations**
  - Accuracy of speech recognition can be limited (due to CMU Sphinx).
  - Embedding accuracy depends on audio clarity and microphone quality.

---

## Installation

```bash
pip install -r requirements.txt
