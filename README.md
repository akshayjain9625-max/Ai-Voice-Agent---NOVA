# NOVA — Neural Optimized Virtual Assistance

NOVA is a Python voice assistant for Windows. Say **“Nova”**, wait for the spoken prompt, then ask a question or give a command. After answering, NOVA waits for its name again.

## Try it

| Say after the wake word | What NOVA does |
| --- | --- |
| Open Calculator | Starts Windows Calculator |
| Search Google for Python tutorials | Opens results in the default browser |
| Explain gravity in two sentences | Asks the local language model and reads the answer aloud |
| Give me an example | Uses the previous AI conversation for context |
| Exit | Stops the assistant |

Say “Nova” again before each follow-up.

## How it works

- **Wake_word.py** listens locally for “Nova” using Vosk.
- **NOVA.py** records the next command, detects pauses, sends speech to Google for transcription and handles commands such as opening apps. Windows SAPI reads replies aloud.
- **Ai_test.py** sends general questions to Llama 3.2 1B through Ollama. It keeps AI conversation history in memory until the program closes.

**Privacy:** The microphone stays active while NOVA waits for its wake word. Wake-word detection and AI generation run on your computer. Command transcription requires internet access and sends the recorded command to Google. Web searches go to the selected website.

## Set up on Windows

1. Download this repository using **Code → Download ZIP** and extract it. Open a terminal in the folder containing the three Python files.
2. Install [Python](https://www.python.org/downloads/windows/) and [Ollama](https://ollama.com/download/windows). The commands below assume Python 3.14 and the Windows Python launcher.
3. Install the Python dependencies and download the language model.

   ```powershell
   py -3.14 -m pip install pywin32 SpeechRecognition sounddevice vosk ollama
   ollama pull llama3.2:1b
   ```

4. Download the [small Indian English Vosk model](https://alphacephei.com/vosk/models/vosk-model-small-en-in-0.4.zip). Extract it and rename the folder containing `am`, `conf` and `graph` to `voice_model`. Place that folder beside `Wake_word.py`. Check that the path is `voice_model/am` with no extra folder in between.
5. Check the app paths in `NOVA.py`. Some shortcuts depend on the Windows username and installed apps. Customize the greeting and the user name in the system prompt in `Ai_test.py`.
6. Allow microphone access for desktop apps, start Ollama and run NOVA.

   ```powershell
   py -3.14 NOVA.py
   ```

## Troubleshooting

- **Model loading fails:** Check the extracted folder structure and start from the project directory.
- **Voice selection fails:** If Windows has only one SAPI voice, select the first voice at index 0.
- **An app cannot be located:** Check that the executable or shortcut exists on your computer.
- **AI answers fail:** Run `ollama list` and check for `llama3.2:1b`.

## Optional startup

After testing, create a Windows shortcut that runs your Python installation’s `pythonw.exe` with the full path to `NOVA.py` as its argument. Quote each path separately and set **Start in** to the project directory. Test the shortcut with the original instance stopped. Press **Win + R**, enter `shell:startup` and copy the shortcut into the folder. Remove it to disable launch at sign-in.

## Author

Akshay Jain built NOVA as a learning project and used AI to explore programming concepts, plan features and debug code.
