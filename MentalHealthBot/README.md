# Mental Health Companion Chatbot

A beginner-friendly Mental Health Companion Chatbot designed for student support. This chatbot combines **AIML** (Artificial Intelligence Markup Language) for conversation pattern matching with **TextBlob** for sentiment analysis, wrapped in an easy-to-use **Tkinter GUI**.

## Core Features
- **Sentiment & Mood Detection**: Detects if the user is feeling happy, sad, stressed, or anxious using TextBlob sentiment polarity and keyword mapping.
- **Empathetic Responses**: Provides tailored feedback, motivational advice, and validation based on mood.
- **Relaxation Tips & Mindfulness**: Offers various short exercises (breathing techniques, grounding, mini-meditations).
- **FAQ for Students**: Advice on study tips, time management, and exam anxiety.

## Advanced Features
- **Graphical Interface**: Clean, accessible GUI with buttons for quick access to tools.
- **Crisis Keyword Detection**: Automatically detects high-risk keywords and bypasses normal chatbot flows to provide immediate professional help references.
- **Anonymous Session Logging**: Interactions are saved entirely anonymously to `chat_logs.txt` so students can review conversations without personal data being collected.
- **Mood Trend Tracking**: Automatically tracks the user's detected moods each day in `mood_log.json`. View a 5-day history directly from the GUI.
- **Daily Motivational Quotes**: Starts each session with a positive message.

## Project Structure
- `main.py`: The core application that launches the GUI, handles sentiment detection, logging, and AIML interaction.
- `requirements.txt`: Python package dependencies.
- `chat_logs.txt` / `mood_log.json`: Locally generated files to track usage and mood trends anonymously.
- `aiml/`: Directory containing the bot's conversation engine rules:
  - `startup.xml`: Tells the engine which files to load.
  - `greetings.aiml`: Simple hellos and goodbyes.
  - `moods.aiml`: Responses tailored to emotional states (`HAPPY`, `SAD`, `STRESSED`, `ANXIOUS`).
  - `relaxation.aiml`: Relaxing tips, breathing exercises, and grounding methods.
  - `faq.aiml`: Advice for common student concerns.
  - `fallback.aiml`: Default compassionate responses for unrecognized statements.

## Setup Instructions

1. **Install Python Dependences** (Python 3.7+ recommended)
Ensure you have the required libraries installed. Open a terminal in the folder `MentalHealthBot` and run:

```bash
pip install -r requirements.txt
```

*(Note: `tkinter` is used for the GUI and is included with standard Python installations on most systems. If you get a Tkinter error on Linux, you may need to run `sudo apt-get install python3-tk`)*

2. **Run the Application**
Make sure your terminal is in the folder containing `main.py` (the root directory), then run:

```bash
python main.py
```
*(On some systems, use `python3 main.py`)*

## Example Usage
- **Chat**: Type naturally in the input box and hit Enter or click "Send".
- **Tracking**: Click the "Mood Trends" button at the bottom left to see how your mood has fluctuated over the past few days.
- **Help**: Click the "Resources / Help" button to instantly view emergency hotlines and support resources.

## Safety Notice
This application is designed to provide **empathetic companionship**, **basic relaxation techniques**, and **study support**. It is **not** a diagnostic tool nor a substitute for professional mental healthcare. While the bot monitors for crisis keywords to suggest help, it relies on basic logic and should not be considered a medical device. Always seek help from a qualified medical professional for health concerns.
