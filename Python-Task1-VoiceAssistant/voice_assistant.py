import datetime
import json
import os
import re
import smtplib
import threading
import time
import webbrowser
from email.message import EmailMessage
import pyttsx3
import requests
import speech_recognition as sr

# kept this in the same folder so I don't have to worry about working directory
SHORTCUT_PATH = os.path.join(os.path.dirname(__file__), "shortcuts.json")
WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "api_key_here")

NOTES_LOOKUP = {
    "python": "Python is a high-level language often used for automation, backend work, and data tasks.",
    "oasis infobyte": "Oasis Infobyte provides structured internship tasks where students build projects and share demos.",
    "api": "An API lets one program request data or actions from another service.",
}

engine = pyttsx3.init()
engine.setProperty("rate", 166)


def speak(msg):
    print("Bot:", msg)
    try:
        engine.say(msg)
        engine.runAndWait()
    except RuntimeError:
        # pyttsx3 sometimes complains if runAndWait overlaps
        pass


def load_saved_shortcuts():
    if not os.path.exists(SHORTCUT_PATH):
        return {}
    try:
        with open(SHORTCUT_PATH, "r", encoding="utf-8") as fp:
            loaded = json.load(fp)
            return loaded if isinstance(loaded, dict) else {}
    except Exception:
        return {}


def add_shortcut(trigger, url):
    data = load_saved_shortcuts()
    data[trigger.strip().lower()] = url.strip()
    with open(SHORTCUT_PATH, "w", encoding="utf-8") as fp:
        json.dump(data, fp, indent=2)


def listen_once(recognizer, mic):
    if mic is None:
        return ""
    with mic as src:
        print("Speak now...")
        recognizer.adjust_for_ambient_noise(src, duration=0.4)
        audio = recognizer.listen(src, timeout=6, phrase_time_limit=8)

    try:
        spoken = recognizer.recognize_google(audio).lower().strip()
        print("Heard:", spoken)
        return spoken
    except sr.WaitTimeoutError:
        return ""
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return "__NET_FAIL__"


def get_input(recognizer, mic, prompt=None):
    if prompt is None:
        prompt = (
            "Press Enter to speak, or type here"
            if mic is not None
            else "Microphone unavailable — type your command here"
        )
    typed = input(f"\n{prompt}: ").strip()
    if typed:
        return typed.lower()
    if mic is None:
        return ""
    return listen_once(recognizer, mic)


def get_weather_report(city):
    try:
        resp = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": WEATHER_API_KEY, "units": "metric"},
            timeout=10,
        )
        payload = resp.json()
        if resp.status_code != 200:
            return "Couldn't get weather: " + str(payload.get("message", "check city name"))
        temp = payload["main"]["temp"]
        hum = payload["main"]["humidity"]
        desc = payload["weather"][0]["description"]
        place = payload.get("name", city)
        return f"Weather in {place}: {temp:.1f} C, {desc}, humidity {hum}%."
    except requests.RequestException:
        return "Network problem while checking weather."


def reminder_worker(seconds, text):
    time.sleep(seconds)
    for _ in range(3):
        print(f"\a\n*** REMINDER: {text} ***")
        speak(f"Reminder: {text}")
        time.sleep(1)


def send_test_email(receiver, subj, body):
    host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", "587"))
    sender = os.getenv("TEST_EMAIL_USER", "")
    app_pw = os.getenv("TEST_EMAIL_PASS", "")

    if not sender or not app_pw:
        return "Set TEST_EMAIL_USER and TEST_EMAIL_PASS environment variables before sending email."

    mail = EmailMessage()
    mail["From"] = sender
    mail["To"] = receiver
    mail["Subject"] = subj
    mail.set_content(body)

    try:
        with smtplib.SMTP(host, port, timeout=10) as smtp:
            smtp.starttls()
            smtp.login(sender, app_pw)
            smtp.send_message(mail)
        return f"Sent email to {receiver}."
    except Exception as err:
        return f"Failed to send email: {err}"


def answer_question(q):
    cleaned = re.sub(r"^(who is|what is|define|tell me about)\s+", "", q).strip(" ?")
    for word, reply in NOTES_LOOKUP.items():
        if word in cleaned:
            return reply
    try:
        r = requests.get(
            "https://en.wikipedia.org/api/rest_v1/page/summary/" + cleaned.replace(" ", "_"),
            timeout=8,
        )
        if r.status_code == 200:
            summary = r.json().get("extract")
            if summary:
                return summary[:290]
    except requests.RequestException:
        pass
    return "No quick answer found for that."


def run_assistant():
    rec = sr.Recognizer()
    try:
        mic = sr.Microphone()
    except (AttributeError, OSError):
        mic = None

    if mic is None:
        speak("Ready in text mode. Type time, date, weather, search, or a reminder.")
    else:
        speak("Ready. Ask for time, date, weather, search, or a reminder.")

    while True:
        cmd = get_input(rec, mic)
        if cmd == "__NET_FAIL__":
            speak("Speech recognition network error.")
            continue
        if not cmd:
            speak("Didn't catch that. Try again or type a command.")
            continue

        shortcuts = load_saved_shortcuts()
        if cmd in shortcuts:
            speak(f"Opening {cmd}")
            webbrowser.open(shortcuts[cmd])
            continue

        if cmd in ("exit", "quit", "bye", "stop"):
            speak("Bye!")
            break

        if any(g in cmd.split() for g in ("hi", "hello", "hey")):
            speak("Hey! What do you want to do?")
        elif "time" in cmd:
            speak("Time is " + datetime.datetime.now().strftime("%I:%M %p"))
        elif "date" in cmd:
            speak("Date is " + datetime.datetime.now().strftime("%d %B %Y"))
        elif "google" in cmd or "search" in cmd:
            term = re.sub(r"^.*?\b(google|search)\b\s*(for\s+)?", "", cmd).strip()
            if not term:
                term = get_input(rec, mic, "What should I search")
            if term and term != "__NET_FAIL__":
                speak(f"Searching for {term}")
                webbrowser.open("https://www.google.com/search?q=" + term)
            else:
                speak("Nothing to search.")
        elif "weather" in cmd:
            m = re.search(r"\b(?:in|for)\s+([a-zA-Z\s]+)$", cmd)
            city = m.group(1).strip() if m else input("City: ").strip()
            if city:
                speak(get_weather_report(city))
            else:
                speak("Need a city name.")
        elif "remind" in cmd or "reminder" in cmd:
            m = re.search(r"(\d+)\s*(sec|secs|second|seconds|min|mins|minute|minutes)", cmd)
            if m:
                val = int(m.group(1))
                unit = m.group(2)
                wait = val * 60 if unit.startswith("min") else val
                tm = re.search(r"\bto\s+(.+)$", cmd)
                task = tm.group(1).strip() if tm else "Timer finished"
                threading.Thread(target=reminder_worker, args=(wait, task), daemon=True).start()
                speak(f"Timer set for {val} {unit}.")
            else:
                speak("Say something like: remind me in 10 seconds to stretch.")
        elif "email" in cmd:
            to_addr = input("To: ").strip()
            subj = input("Subject: ").strip()
            msg = input("Message: ").strip()
            if to_addr and subj and msg:
                speak(send_test_email(to_addr, subj, msg))
            else:
                speak("Missing email fields.")
        elif "custom command" in cmd or "add command" in cmd:
            phrase = input("Command phrase: ").strip()
            link = input("URL: ").strip()
            if phrase and link:
                add_shortcut(phrase, link)
                speak("Saved.")
            else:
                speak("Need both phrase and URL.")
        elif cmd.startswith(("who is", "what is", "define", "tell me about")):
            speak(answer_question(cmd))
        else:
            speak("Not sure about that command.")


if __name__ == "__main__":
    run_assistant()