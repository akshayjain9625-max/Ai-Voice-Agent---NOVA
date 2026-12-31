# NOVA :- Neural Optimized Virtual Assistance

import array
import win32com.client
import speech_recognition as sr
import sounddevice as sd
from datetime import datetime, timedelta
import string
import subprocess , os
import webbrowser
from Ai_test import ask_ai
from Wake_word import wait_for_wake_word

speaker = win32com.client.Dispatch("SAPI.spVoice")
voices = speaker.GetVoices()
speaker.Voice = voices.Item(1)

speaker.Rate = 1
speaker.volume = 80

apps = {
    "notepad" : "notepad.exe",
    "calculator" : "calc.exe",
    "ms paint" : "mspaint.exe",
    "explorer" : "explorer.exe",
    "terminal" : "wt.exe",
    "command prompt" : "cmd.exe",
    "task manager" : "taskmgr.exe",
    "control panel" : "control.exe",
    "snipping tool" : "SnippingTool.exe",
    "keyboard" : "osk.exe",
    "magnifier" : "magnify.exe",
    "character map" : "charmap.exe",
    "vs code" : r"C:\Users\Akshay Jain\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Visual Studio Code\Visual Studio Code.lnk",
    "browser" : r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Edge.lnk",
    "excel" : r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Excel.lnk",
    "powerpoint" : r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\PowerPoint.lnk",
    "spotify" : "Spotify.exe",
    "word" : r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Word.lnk",
    "ms word" : r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Word.lnk",
    "camera" : "microsoft.windows.camera:",
    "vlc" : r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\VideoLAN\VLC media player.lnk"
}

webs = {
    "google" : "https://www.google.com/",
    "whatsapp" : "https://web.whatsapp.com/",
    "pw" : "https://www.pw.live",
    "physics wallah" : "https://www.pw.live",
    "youtube" : "https://www.youtube.com/",
    "x" : "https://x.com/home",
    "telegram" : "https://web.telegram.org/k/",
    "un stop" : "https://unstop.com/",
    "unstop" : "https://unstop.com/",
    "hack india" : "https://hackindia.org/",
    "hackindia" : "https://hackindia.org/",
    "linkedin" : "https://www.linkedin.com/feed/foryou/",
    "github" : "https://github.com/",
    "freelancer" : "https://www.freelancer.com/",
    "chatgpt" : "https://chatgpt.com/"
}

def speak(text):
    
    speaker.speak(text)

def listen():
    recognizer = sr.Recognizer()
    sample_rate = 16000
    
    
    threshold = 40
    
    while True:
        frames = []
        chunk_duration = 0.1
        chunk_size = int(sample_rate*chunk_duration)
        silence_count = 0 
        
        speech_started = False
        try:
            print ("listening...")
            with sd.RawInputStream(samplerate=sample_rate,channels= 1,dtype= "int16") as mic:
                while True:
                    a = 0
                    audio , Overflow = mic.read(chunk_size)
                    audio_conversion = bytes(audio)
                    data = array.array('h', audio_conversion)
                    for sample in data:
                        a += sample**2
                    rms = ((a)/len(data))**0.5
                    if rms > threshold:
                        speech_started = True
                        silence_count = 0
                    elif speech_started == True:
                        silence_count += 1
                    if silence_count >= 10:
                        break
                    if speech_started:
                        frames.append(audio_conversion)
                voice = b''.join(frames)
            audio_data = sr.AudioData(voice, sample_rate,2)
            text = recognizer.recognize_google(audio_data,language = "en-IN")
            return text
        except sr.UnknownValueError:
            speak("Sorry sir, i couldn't hear your please repeat")
        except sr.RequestError:
            speak("Please Check you internet connection sir")
            exit()

# speak("What is your name sir")
name = "Akshay"

speak (f"Hello {name} sir, I am nova, your personal ai assistant , how may i assist you")

def process_command(cmd):
    current = datetime.now()
    tomorrow = current + timedelta(days=1)
    yesterday = current - timedelta(days=1)
    days7after = current + timedelta(days=7)
    days7before = current - timedelta(days=7)
    words = cmd.split()
    has_day_unit = ("day" in words or "days" in words)
    has_7 = ("7" in words or "seven" in words)
    has_week = "week" in words
    open_search = ("open" not in words and "search" not in words)

    if "hello" in cmd and open_search:
        speak("Hello Sir, I am Nova")
    elif "how" in cmd and "are" in cmd and "you" in cmd and open_search:
        speak ("I'm functioning perfectly.")
    elif "tell" in cmd and "me" in cmd and "about" in cmd and ("you" in cmd or "yourself" in cmd) and open_search:
        speak ("I am NOVA, stands for neural optimized virtual assistant an ai agent based on l.l.m.a and i am Devleped by Akshay Jain, i am here to assist you ")
    elif "what" in cmd and "is" in cmd and "my" in cmd and "name" in cmd and open_search:
        speak (name)
    elif "tomorrow" in words and "date" in words and open_search:
        speak (tomorrow.strftime("%d-%m-%y"))
    elif "yesterday" in words and "date" in words and open_search:
        speak (yesterday.strftime("%d-%m-%y"))
    elif ("weekday" in words or "day" in words) and "tomorrow" in cmd and open_search:
        speak (tomorrow.strftime("%A"))
    elif "yesterday" in words and ("day" in cmd or "weekday" in words) and open_search:
        speak (yesterday.strftime("%A"))

    elif ((has_week and "next" in words) or (has_7 and has_day_unit and "after" in words)) and "date" in words and open_search:
        speak (days7after.strftime("%d-%m-%y"))
    elif (("weekday" in words and "next" in words) or has_day_unit) and (has_7 and has_day_unit and "after" in words) and "day" in words and open_search:
        speak (days7after.strftime("%A"))

    elif ((has_week and "last" in words) or (has_7 and has_day_unit and "ago" in words)) and "date" in words and open_search:
        speak (days7before.strftime("%d-%m-%y"))
    elif (("weekday" in words and "last" in words) or has_day_unit) and (has_7 and has_day_unit and "ago" in words) and "day" in words and open_search:
        speak (days7before.strftime("%A"))
        
    elif "time" in words and open_search:
        speak (current.strftime("%I:%M %p"))
    elif "date" in words and open_search:
        speak (current.strftime("%d-%m-%y"))
    elif ("day" in words or "weekday" in words) and open_search:
        speak (current.strftime("%A"))
    # opening applications

    elif len(words) != 0 and (words[0] == "open" or words[0] == "search"):
        try:
            name_of_app = ' '.join(words[1:])
            
            if name_of_app in apps:
                if apps[name_of_app].endswith('.lnk') or apps[name_of_app].endswith(':') :
                    os.startfile(apps[name_of_app])
                    speak(f"Opening {name_of_app}")
                elif apps[name_of_app].endswith('.exe') or apps[name_of_app].endswith('.EXE'):
                    subprocess.Popen(apps[name_of_app])
                    speak(f"Opening {name_of_app}")
            elif "for" in words:
                name_of_web = ' '.join(words[1:words.index("for")])
                if name_of_web in webs: 
                    work1 = words[words.index("for") + 1:]
                    query = '+'.join(work1)
                    webbrowser.open(f"{webs[name_of_web]}search?q={query}")
                    speak(f"opening {name_of_web}")
            elif name_of_app in webs:
                webbrowser.open(webs[name_of_app])
                speak(f"opening {name_of_app}")
            else:
                speak("Sorry sir, app or web is not available")
        except KeyError:
            print ("app or web is not available")
            speak ("app or web is not available")
        except FileNotFoundError:
            print("App or web couldn't be located")
            speak("App or web couldn't be located")
        except PermissionError:
            print("I have not permission of this application or web")
            speak("I have not permission of this application or web")
    
    else:
        calling = ask_ai(cmd)
        print(calling)
        speak (calling)
        

def normalize_command(cmd):
    lower = cmd.lower()
    lower = lower.replace("’","'")
    list = ["today", "tomorrow", "yesterday","week"]
    for day in list:
            lower = lower.replace(day + "'s", day)
    for char in string.punctuation:
        lower = lower.replace(char, "")    
    print(lower)
    return lower

exit_cmd = ("exit", "stop", "goodbye")

while True:
    try:
        wake = wait_for_wake_word()
        if wake is True:
            speak ("yes sir,")
            cmd = listen()
            result = normalize_command(cmd)
            if result in exit_cmd:
                speak("Have A Nice Day Sir")
                break
            else:
                process_command(result)
        else:
            continue
    except AttributeError:
        continue


    
