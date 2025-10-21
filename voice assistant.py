import speech_recognition as sr
import pyttsx3
import webbrowser
import time

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

with sr.Microphone() as source:
    print("Calibrating microphone... Please stay quiet for 2 seconds.")
    recognizer.adjust_for_ambient_noise(source, duration=2)
    print("Calibration complete. Listening for 'arise'...")

def listen(timeout=5, phrase_limit=5):
    with sr.Microphone() as source:
        time.sleep(0.2)  
        print(" Listening...")
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
            text = recognizer.recognize_google(audio).lower()
            print(f" Heard: {text}")
            return text
        except sr.UnknownValueError:
            print(" Could not understand audio.")
            return None
        except sr.RequestError as e:
            print(f" Could not request results; {e}")
            return None
        except sr.WaitTimeoutError:
            print(" Listening timed out.")
            return None
        except Exception as e:
            print(f" Error: {e}")
            return None

def listen_for_wake_word():
    while True:
        command = listen(timeout=5, phrase_limit=3)
        if command == "arise":
            speak("Yes, how can I help you?")
            return
        elif command is not None:
            print("Say 'arise' to activate the assistant.")

def listen_for_command():
    command = listen(timeout=6, phrase_limit=6)
    return command

if __name__ == "__main__":
    speak("Voice assistant is ready. Say 'arise' to wake me up.")
    
    while True:
        listen_for_wake_word()
        command = listen_for_command()
        if not command:
            speak("I didn't catch that. Say 'arise' to try again.")
            continue
        if "youtube" in command:
            speak("Opening YouTube...")
            webbrowser.open("https://www.youtube.com")

        elif "google" in command:
            speak("Opening Google...")
            webbrowser.open("https://www.google.com")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        else:
            speak(f"You said: {command}. I don't have a function for that yet.")

