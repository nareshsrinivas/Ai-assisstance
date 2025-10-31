import webbrowser
import pyttsx3
import speech_recognition as sr
import wikipedia
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id) 
    engine.say(text)
    engine.runAndWait()

def get_time_of_day():
    current_hour = datetime.now().hour
    if 6 <= current_hour < 12:
        return "Good morning"
    elif 12 <= current_hour < 18:
        return "Good afternoon"
    elif 18 <= current_hour < 22:
        return "Good evening"
    else:
        return "Good night"

def greet():
    time_of_day = get_time_of_day()
    if time_of_day == "morning":
        speak("Hello sir Good morning")
    elif time_of_day == "afternoon":
        speak("Hello sir Good afternoon")
    elif time_of_day == "evening":
        speak("Hello sir Good evening")
    else:
        speak("Hello sir Good night")

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("I am Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio)
            print("Your Requirement:", query)
            return query.lower()
        except sr.UnknownValueError:
            print("Sorry, I didn't understand.")
            return ""
        except sr.RequestError:
            print("Sorry, I couldn't reach the recognition service.")
            return ""

def open_website(url):
    speak("Opening " + url)
    webbrowser.open(url)

def search_on_website(website_url, query):
    speak("Searching for " + query + " on " + website_url)
    webbrowser.open(website_url + "/search?q=" + query.replace(" ", "+"))

def answer_question(question):
    try:
        return wikipedia.summary(question, sentences=2)
    except wikipedia.exceptions.DisambiguationError as e:
        return "I'm not sure. Can you be more specific?"

greet()
speak("Hello I am sowmya yours virtual laptop assistant How can I assist you today?")

while True:
    command = listen()

    if command == "hi" or command == "hello":
        speak("Hi there!")
    elif "open" in command:
        website = command.split("open")[1].strip()
        open_website("https://www." + website + ".com")
    elif "search" in command:
        query = command.split("search")[1].strip()
        search_on_website("https://www.google.com", query)
    elif "answer" in command:
        question = command.split("answer")[1].strip()
        answer = answer_question(question)
        speak(answer)
    elif "exit" in command:
        speak("Goodbye!")
        break
    else:
        response = answer_question(command)
        if response:
            speak(response)
        else:
            speak("Sorry, I didn't understand that command.")
