

# Alexa Voice Assistant – Python Project 🎤🤖

A simple Python-based voice assistant that can listen, respond, and perform basic tasks like playing YouTube videos, telling jokes, giving the current time, and fetching information from Wikipedia.

---

## Features

* **Voice Commands:** Listens to your commands using `speech_recognition`.
* **Text-to-Speech:** Responds naturally using `pyttsx3`.
* **YouTube Integration:** Plays requested songs or videos via `pywhatkit`.
* **Information Retrieval:** Fetches quick info from Wikipedia.
* **Fun Features:** Tells jokes using `pyjokes`.
* **Single Command Execution:** Can run once per execution or in a loop (continuous listening).

---

## Technologies Used

* Python 3.x
* [speech\_recognition](https://pypi.org/project/SpeechRecognition/)
* [pyttsx3](https://pypi.org/project/pyttsx3/)
* [pywhatkit](https://pypi.org/project/pywhatkit/)
* [wikipedia](https://pypi.org/project/wikipedia/)
* [pyjokes](https://pypi.org/project/pyjokes/)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/alexa-voice-assistant.git
cd alexa-voice-assistant
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

> **Note:** On Windows, you may need to install `PyAudio` separately. You can download the `.whl` file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install using:

```bash
pip install PyAudio‑<version>.whl
```

---

## Usage

### Single Command Mode

Run once, Alexa listens, responds, and exits:

```bash
python alexa.py
```

### Continuous Listening Mode

Wrap the command loop inside a while loop to keep Alexa listening for multiple commands.

---

## Example Commands

* “Alexa, play Shape of You”
* “Alexa, what time is it?”
* “Alexa, who is Elon Musk?”
* “Alexa, tell me a joke”

---

## Screenshots / Demo

<img width="1914" height="1018" alt="Screenshot 2025-09-21 121629" src="https://github.com/user-attachments/assets/ea4dbd4e-9312-4c1b-b893-50e974573845" />
<img width="1919" height="1016" alt="Screenshot 2025-09-21 122550" src="https://github.com/user-attachments/assets/98c148c9-aaef-4bf2-aaa3-c46b1a51d4cb" />



---






