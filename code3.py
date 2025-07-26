import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import openai
import requests
import datetime
import tkinter as tk
from tkinter import messagebox
from twilio.rest import Client
import smtplib
from email.mime.text import MIMEText
import pygame

# === Configuration ===
OPENAI_API_KEY = 'your-openai-api-key'
WEATHER_API_KEY = 'your-openweather-api-key'
TWILIO_SID = 'your-twilio-sid'
TWILIO_AUTH_TOKEN = 'your-twilio-auth-token'
TWILIO_PHONE = 'your-twilio-number'
MY_PHONE = 'receiver-number'

openai.api_key = OPENAI_API_KEY
recognizer = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# === Initialization ===
pygame.init()

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""

def ask_openai(question):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": question}]
    )
    return response['choices'][0]['message']['content'].strip()

def get_weather(city="New York"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url).json()
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        return f"{city} is currently {temp}°C with {desc}."
    except:
        return "Couldn't fetch weather data."

def send_whatsapp(message):
    try:
        client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
        msg = client.messages.create(body=message, from_=f'whatsapp:{TWILIO_PHONE}', to=f'whatsapp:{MY_PHONE}')
        speak("WhatsApp message sent.")
    except Exception as e:
        speak(f"Failed to send message. {e}")

def send_email(subject, body, to_email):
    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = "your-email@gmail.com"
        msg["To"] = to_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login("your-email@gmail.com", "your-app-password")
            server.send_message(msg)

        speak("Email sent successfully.")
    except Exception as e:
        speak(f"Failed to send email. {e}")

def play_music(file_path):
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        speak("Playing music.")
    except:
        speak("Error playing music.")

def perform_task(command):
    if "notepad" in command:
        os.system("notepad.exe")
        speak("Opening Notepad.")
    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube.")
    elif "google" in command:
        speak("What do you want to search?")
        query = listen()
        webbrowser.open(f"https://www.google.com/search?q={query}")
    elif "weather" in command:
        speak("Which city?")
        city = listen()
        speak(get_weather(city))
    elif "time" in command:
        speak(f"The time is {datetime.datetime.now().strftime('%I:%M %p')}")
    elif "date" in command:
        speak(f"Today's date is {datetime.datetime.now().strftime('%B %d, %Y')}")
    elif "email" in command:
        speak("Who should I email?")
        to = listen()
        speak("What should I say?")
        content = listen()
        send_email("Jarvis Email", content, to)
    elif "whatsapp" in command:
        speak("What message do you want to send?")
        msg = listen()
        send_whatsapp(msg)
    elif "music" in command:
        play_music("your-music-file.mp3")
    elif "ai" in command:
        speak("What would you like to ask the AI?")
        q = listen()
        speak(ask_openai(q))
    elif "shutdown" in command:
        speak("Shutting down the system.")
        os.system("shutdown /s /t 1")
    elif "restart" in command:
        speak("Restarting system.")
        os.system("shutdown /r /t 1")
    elif "exit" in command:
        speak("Goodbye!")
        exit()

def respond_with_personality(command):
    responses = {
        "hello": "Hello! I'm Jarvis, how can I assist?",
        "who are you": "I'm your personal AI assistant Jarvis.",
        "how are you": "Always running at full efficiency!",
    }
    speak(responses.get(command, "I don't know that yet."))

# === GUI ===
def run_gui():
    def start_jarvis():
        while True:
            command = listen()
            if "jarvis" in command:
                speak("Yes?")
                if any(k in command for k in ["notepad", "youtube", "google", "weather", "time", "date", "email", "whatsapp", "ai", "music", "shutdown", "restart"]):
                    perform_task(command)
                else:
                    respond_with_personality(command)
            elif "exit" in command or "stop" in command:
                speak("Goodbye!")
                break

    root = tk.Tk()
    root.title("Jarvis AI Assistant")
    root.geometry("300x200")
    tk.Label(root, text="Jarvis AI", font=("Arial", 18)).pack(pady=20)
    tk.Button(root, text="Start Listening", command=start_jarvis, font=("Arial", 12)).pack()
    root.mainloop()

# === Start the Program ===
if __name__ == "__main__":
    run_gui()
