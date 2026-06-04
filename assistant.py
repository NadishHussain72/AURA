import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import os
import subprocess

engine = pyttsx3.init()

# Speak function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio, language='en')
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I did not understand.")
        return ""

# Open desktop apps
def open_app(app_name):
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "vlc": r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    }
    if app_name in apps:
        subprocess.Popen(apps[app_name])
        speak(f"Opening {app_name}")
    else:
        speak("App not found.")

# Close desktop apps
def close_app(app_name):
    cmd = f"taskkill /f /im {app_name}.exe"
    os.system(cmd)
    speak(f"Closed {app_name}")

# Main program loop
def start_assistant():
    speak("Hello, how can I help you?")
    
    while True:
        command = listen()

        if "open" in command:
            app = command.replace("open", "").strip()
            open_app(app)

        elif "close" in command:
            app = command.replace("close", "").strip()
            close_app(app)

        elif "play" in command:   # YouTube play
            song = command.replace("play", "").strip()
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The time is " + time)

        elif "stop" in command or "exit" in command or "bye" in command:
            speak("Okay, shutting down.")
            break

        else:
            speak("I can not do that yet.")

start_assistant()