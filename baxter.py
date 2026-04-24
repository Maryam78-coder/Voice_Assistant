import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes

# Initialize the recognizer and TTS engine
listener = sr.Recognizer()
engine = pyttsx3.init()

# Set voice (0 for male, 1 for female)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Change to voices[0].id for male voice

def talk(text):
    """Speak the provided text."""
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    """Listen for a voice command and return it as text."""
    command = ""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source)
            audio = listener.listen(source, timeout=5, phrase_time_limit=7)
            command = listener.recognize_google(audio)
            command = command.lower()
            print("You said:", command)

            # OPTIONAL: Enable this if you want to use a wake word
            # if 'baxter' in command:
            #     command = command.replace('baxter', '').strip()
            # else:
            #     return ""  # If 'baxter' not found, ignore command

    except sr.WaitTimeoutError:
        print("Listening timed out. Please speak again.")
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    except Exception as e:
        print("Error:", e)

    return command

def run_baxter():
    """Run the voice assistant loop."""
    command = take_command()
    if not command:
        return

    if 'play' in command:
        song = command.replace('play', '').strip()
        talk('Playing ' + song)
        pywhatkit.playonyt(song)

    elif 'time' in command:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        talk('Current time is ' + current_time)

    elif 'who is' in command:
        person = command.replace('who is', '').strip()
        try:
            info = wikipedia.summary(person, sentences=1)
            talk(info)
        except Exception:
            talk("Sorry, I couldn't find information about " + person)

    elif 'what\'s your name' in command or 'who are you' in command:
        talk("I'm Baxter, your personal voice assistant.")

    elif 'date' in command:
        talk("Sorry, I have a headache.")

    elif 'are you single' in command:
        talk("I'm in a relationship with the internet, but don't tell anyone.")

    elif 'joke' in command:
        joke = pyjokes.get_joke()
        talk(joke)

    else:
        talk("Sorry, I didn't understand. Please say that again.")

# Main loop
while True:
    run_baxter()
