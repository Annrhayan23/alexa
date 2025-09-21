import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import time

def talk(text):
    print("🗣️ Alexa:", text)
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if len(voices) > 1:
            engine.setProperty('voice', voices[1].id)  # Female
        else:
            engine.setProperty('voice', voices[0].id)  # Default
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"❌ TTS Error: {e}")

listener = sr.Recognizer()

def take_command():
    try:
        with sr.Microphone() as source:
            listener.adjust_for_ambient_noise(source, duration=0.5)
            print("👂 Listening...")
            voice = listener.listen(source, timeout=5, phrase_time_limit=5)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa' in command:
                command = command.replace('alexa', '').strip()
            return command
    except sr.WaitTimeoutError:
        print("⏳ Listening timed out")
        return ""
    except sr.UnknownValueError:
        print("❓ Could not understand audio")
        return ""
    except sr.RequestError:
        print("🌐 Google service error")
        return ""
    except Exception as e:
        print("⚠️ Error:", e)
        return ""

def run_alexa_once():
    talk("Hello, I am Alexa. How can I help you?")
    command = take_command()
    if not command:
        talk("I did not hear anything. Goodbye!")
        return

    print("✅ You said:", command)

    if 'play' in command:
        song = command.replace('play', '').strip()
        talk('Playing ' + song)
        time.sleep(1)
        pywhatkit.playonyt(song)

    elif 'time' in command:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        talk('Current time is ' + current_time)

    elif 'who is' in command:
        person = command.replace('who is', '').strip()
        try:
            info = wikipedia.summary(person, sentences=1)
            talk(info)
        except Exception as e:
            print("❌ Wikipedia error:", e)
            talk("Sorry, I could not find information on that.")

    elif 'joke' in command:
        joke = pyjokes.get_joke()
        talk(joke)

    elif 'stop' in command or 'exit' in command:
        talk("Goodbye!")

    else:
        talk("I did not understand, please say that again.")

# Run once
if __name__ == "__main__":
    run_alexa_once()
