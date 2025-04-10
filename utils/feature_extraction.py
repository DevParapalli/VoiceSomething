
from resemblyzer import VoiceEncoder, preprocess_wav
from pathlib import Path
import speech_recognition as sr

encoder = VoiceEncoder()

def extract_embedding(audio_path):
    wav = preprocess_wav(Path(audio_path))
    return encoder.embed_utterance(wav)

def transcribe_audio(audio_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(str(Path(audio_path).absolute())) as source:
        audio = recognizer.record(source)
    try:
        return recognizer.recognize_sphinx(audio).lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print(f"[ERROR] Sphinx error: {e}")
        return ""