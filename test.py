import speech_recognition as sr
import pyttsx3
import webbrowser

# Initialize the speech recognition engine
recognizer = sr.Recognizer()

# Initialize the text to speech engine
engine = pyttsx3.init()

# Function to speak out the response
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to perform web search
def search(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)

# Main function to listen to user commands
def main():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        # Convert audio to text
        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)

        # Perform actions based on user commands
        if "open website" in command:
            speak("Sure, which website would you like me to open?")
            audio = recognizer.listen(source)
            website = recognizer.recognize_google(audio).lower()
            webbrowser.open(website)
        elif "search" in command:
            query = command.replace("search", "").strip()
            search(query)
        elif "exit" in command:
            speak("Goodbye!")
            return
        else:
            speak("Sorry, I didn't understand that.")

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand what you said.")
    except sr.RequestError:
        print("Sorry, I'm unable to process your request at the moment.")

if __name__ == "__main__":
    while True:
        main()
