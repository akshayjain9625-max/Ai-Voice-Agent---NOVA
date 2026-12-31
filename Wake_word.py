import json
import sounddevice as sd
import vosk
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_dir,"voice_model")


model = vosk.Model(model_path)
def wait_for_wake_word():
    sample_rate = 16000

    recognizer = vosk.KaldiRecognizer(model,sample_rate)

    chunk_size = 1600
    with sd.RawInputStream(samplerate=sample_rate,channels = 1,dtype= "int16") as mic:
        while True:
            audio , overflow = mic.read(chunk_size)
            audio_conversion = bytes(audio)
            if recognizer.AcceptWaveform(audio_conversion):
                result = recognizer.Result()
                data = json.loads(result)
                text = data["text"].lower()
                word = text.split()
                if "nova" in word:
                    return True
                else:
                    continue

