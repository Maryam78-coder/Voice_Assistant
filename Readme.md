# Baxter Voice Assistant

Baxter is a Python-based voice assistant that listens to your commands and responds with speech. It can play YouTube videos, tell you the time, fetch Wikipedia summaries, tell jokes, and more.

## Features

- 🎤 **Voice Command Recognition** – Listens for your voice input
- 🔊 **Text-to-Speech Responses** – Speaks back using a female voice (configurable)
- ▶️ **Play YouTube Videos** – Say "play [song name]" to launch YouTube
- ⏰ **Current Time** – Ask "what's the time?" to get the current time
- 📚 **Wikipedia Lookup** – Ask "who is [person]?" for a short summary
- 😂 **Jokes** – Say "tell me a joke" for a random programming joke
- 🤖 **Conversational Responses** – Friendly replies to "what's your name?" and more

## Requirements

- Python 3.6 or higher
- Internet connection (for speech recognition, YouTube, and Wikipedia)
- A working microphone

## Installation

### 1. Clone or download the script
Save the `baxter.py` file to your local machine.

### 2. Install required packages
Run the following command to install all dependencies:

```bash
pip install speechrecognition pyttsx3 pywhatkit wikipedia-api pyjokes pyaudio
```

**Note for Windows users:** `pyaudio` may require an additional installer. You can get it from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) or use:
```bash
pip install pipwin
pipwin install pyaudio
```

**Note for Linux users:** You may need to install PortAudio first:
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
```

## Usage

Run the assistant with:

```bash
python baxter.py
```

The assistant will start listening for your commands. Speak clearly into your microphone.

### Available Commands

| You say | Baxter does |
|---------|--------------|
| "play [song name]" | Opens YouTube and plays the song |
| "what's the time" | Tells the current time |
| "who is [person name]" | Reads a short Wikipedia summary |
| "what's your name" / "who are you" | Introduces itself |
| "tell me a joke" / "joke" | Tells a random joke |
| "are you single" | Returns a funny response |
| "date" | Returns a joke response |

## Customization

### Change Voice
In the code, you can switch between male and female voice:

```python
engine.setProperty('voice', voices[0].id)  # Male voice
engine.setProperty('voice', voices[1].id)  # Female voice (default)
```

### Enable Wake Word
To make Baxter only respond when you say "Baxter" first, uncomment these lines in the `take_command()` function:

```python
if 'baxter' in command:
    command = command.replace('baxter', '').strip()
else:
    return ""  # If 'baxter' not found, ignore command
```

### Adjust Listening Sensitivity
Modify the timeout and phrase time limit in the `take_command()` function:

```python
audio = listener.listen(source, timeout=5, phrase_time_limit=7)
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Microphone not working | Check your system's microphone permissions |
| "Could not request results" | Check your internet connection |
| PyAudio installation fails | Install PyAudio separately using the platform-specific instructions above |
| Assistant stops listening | The script runs continuously; press `Ctrl+C` to stop |

## Dependencies

- `speech_recognition` – Converts speech to text using Google's API
- `pyttsx3` – Text-to-speech engine (offline)
- `pywhatkit` – Plays YouTube videos
- `wikipedia-api` – Fetches Wikipedia summaries
- `pyjokes` – Provides programming jokes

## License

This project is open source and free to use for personal or educational purposes.

---

Enjoy using Baxter! 🎙️