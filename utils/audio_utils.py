
import sounddevice as sd
import wave
import os

def record_audio(filename, duration=3, fs=16000):
    print("[INFO] Recording audio...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16-bit = 2 bytes
        wf.setframerate(fs)
        wf.writeframes(audio.tobytes())
    print(f"[INFO] Audio saved to {filename}")

