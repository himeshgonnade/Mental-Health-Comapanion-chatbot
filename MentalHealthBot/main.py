import aiml
import os
import sys
import datetime
import json
import random
import tkinter as tk
from tkinter import messagebox, scrolledtext, simpledialog
from textblob import TextBlob

# Set up AIML path and kernel
current_dir = os.path.dirname(os.path.abspath(__file__))
startup_filename = os.path.join(current_dir, "aiml", "startup.xml")

kernel = aiml.Kernel()

if not os.path.exists(startup_filename):
    print(f"Error: Could not find '{startup_filename}'")
    sys.exit(1)

# We redirect prints to devnull temporarily so the AIML kernel init doesn't clutter terminal if run from GUI
class DevNull:
    def write(self, msg): pass
    def flush(self): pass
old_stdout = sys.stdout
sys.stdout = DevNull()
kernel.learn(startup_filename)
kernel.respond("LOAD AIML B")
sys.stdout = old_stdout

# Data Files
CHAT_LOG_FILE = os.path.join(current_dir, "chat_logs.txt")
MOOD_LOG_FILE = os.path.join(current_dir, "mood_log.json")

# Motivational Quotes
QUOTES = [
    "Believe you can and you're halfway there.",
    "Act as if what you do makes a difference. It does.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "You do not find the happy life. You make it.",
    "The only journey is the one within.",
    "Your present circumstances don't determine where you can go; they merely determine where you start."
]

def log_interaction(user_text, bot_text):
    """Anonymously logs interactions with timestamps."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(CHAT_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] User: {user_text}\n")
        f.write(f"[{timestamp}] Bot: {bot_text}\n\n")

def track_mood(mood):
    """Tracks the detected mood in a JSON file."""
    if mood == "neutral":
        return
        
    date_str = datetime.date.today().isoformat()
    try:
        with open(MOOD_LOG_FILE, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    if date_str not in data:
        data[date_str] = {"happy": 0, "sad": 0, "stressed": 0, "anxious": 0}
        
    if mood in data[date_str]:
        data[date_str][mood] += 1
        
    with open(MOOD_LOG_FILE, "w") as f:
        json.dump(data, f, indent=4)

def check_crisis(text):
    """Checks for crisis keywords requiring professional intervention."""
    crisis_keywords = ["suicide", "kill myself", "die", "end it", "hurt myself", "hopeless"]
    text_lower = text.lower()
    for word in crisis_keywords:
        if word in text_lower:
            return True
    return False

def detect_mood(text):
    text_lower = text.lower()
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    anxious_words = ["anxious", "anxiety", "panic", "worried", "nervous"]
    stress_words = ["stress", "stressed", "overwhelmed", "deadline", "exams", "pressure", "burnout"]
    sad_words = ["sad", "depressed", "down", "lonely", "hopeless", "crying", "miserable"]
    happy_words = ["happy", "great", "awesome", "good", "excited", "passed", "yay", "joy"]
    
    if any(word in text_lower for word in anxious_words): return "anxious"
    elif any(word in text_lower for word in stress_words): return "stressed"
    elif any(word in text_lower for word in sad_words): return "sad"
    elif any(word in text_lower for word in happy_words): return "happy"
        
    if polarity <= -0.3: return "sad"
    elif polarity >= 0.3: return "happy"
    return "neutral"

class MentalHealthChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Mental Health Companion Chatbot")
        self.root.geometry("600x700")
        self.root.configure(bg="#f4f6f9")
        
        # Header
        self.header_label = tk.Label(root, text="Mental Health Companion", bg="#4a90e2", fg="white", font=("Arial", 16, "bold"), pady=10)
        self.header_label.pack(fill=tk.X)
        
        # Chat History
        self.chat_history = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD, font=("Arial", 11), bg="white", fg="#333333")
        self.chat_history.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Input Area Frame
        self.input_frame = tk.Frame(root, bg="#f4f6f9")
        self.input_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.user_input = tk.Entry(self.input_frame, font=("Arial", 12))
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind("<Return>", self.send_message)
        
        self.send_button = tk.Button(self.input_frame, text="Send", command=self.send_message, bg="#4a90e2", fg="white", font=("Arial", 10, "bold"))
        self.send_button.pack(side=tk.RIGHT)
        
        # Bottom Buttons Area
        self.btn_frame = tk.Frame(root, bg="#f4f6f9")
        self.btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.trends_btn = tk.Button(self.btn_frame, text="Mood Trends", command=self.show_trends, bg="#e2e8f0", font=("Arial", 9))
        self.trends_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.resources_btn = tk.Button(self.btn_frame, text="Resources / Help", command=self.show_resources, bg="#e2e8f0", font=("Arial", 9))
        self.resources_btn.pack(side=tk.LEFT)
        
        # Initial Welcome & Quote
        self.display_message("System", "Quote of the Day:\n" + random.choice(QUOTES))
        self.display_message("Bot", "Hi there! I'm your Mental Health Companion. How are you feeling today?")
        
    def display_message(self, sender, message):
        self.chat_history.configure(state='normal')
        
        if sender == "You":
            self.chat_history.insert(tk.END, f"\n{sender}: {message}\n", "user")
            self.chat_history.tag_config("user", foreground="#2b6cb0") # Blue-ish for user
        elif sender == "System":
            self.chat_history.insert(tk.END, f"\n*** {message} ***\n", "system")
            self.chat_history.tag_config("system", foreground="#718096", font=("Arial", 10, "italic"))
        else:
            self.chat_history.insert(tk.END, f"\n{sender}: {message}\n", "bot")
            self.chat_history.tag_config("bot", foreground="#2f855a") # Green-ish for bot
            
        self.chat_history.yview(tk.END)
        self.chat_history.configure(state='disabled')

    def send_message(self, event=None):
        user_text = self.user_input.get().strip()
        if not user_text:
            return
            
        self.user_input.delete(0, tk.END)
        self.display_message("You", user_text)
        
        bot_response = ""
        
        # 1. Check Crisis Keywords
        if check_crisis(user_text):
            bot_response = "I am so sorry you are feeling this way. Your life is valuable. Please, if you are in immediate danger or feeling like you might hurt yourself, reach out to a professional immediately. \n\nNational Suicide Prevention Lifeline (US): 988 or 1-800-273-TALK\nCrisis Text Line: Text HOME to 741741\nInternational: Please contact your local emergency services."
        else:
            # 2. Check for explicit relaxation requests
            if "relax" in user_text.lower() or "tip" in user_text.lower() or "break" in user_text.lower():
                bot_response = kernel.respond("RELAX TIP")
            else:
                # 3. Detect mood
                mood = detect_mood(user_text)
                track_mood(mood)
                
                if mood != "neutral":
                    bot_response = kernel.respond(f"MOOD {mood.upper()}")
                else:
                    bot_response = kernel.respond(user_text)
                    if not bot_response:
                        bot_response = kernel.respond("DEFAULT FALLBACK")
                        
        self.display_message("Bot", bot_response)
        log_interaction(user_text, bot_response)

    def show_trends(self):
        try:
            with open(MOOD_LOG_FILE, "r") as f:
                data = json.load(f)
            
            if not data:
                messagebox.showinfo("Mood Trends", "No mood data recorded yet.")
                return
                
            summary = "Your recent mood counts:\n\n"
            # Show last 5 days
            dates = sorted(list(data.keys()), reverse=True)[:5]
            for date in dates:
                counts = data[date]
                summary += f"{date}:\n"
                summary += f"  Happy: {counts.get('happy', 0)}\n"
                summary += f"  Sad: {counts.get('sad', 0)}\n"
                summary += f"  Stressed: {counts.get('stressed', 0)}\n"
                summary += f"  Anxious: {counts.get('anxious', 0)}\n\n"
                
            messagebox.showinfo("Mood Trends (Last 5 Days)", summary)
            
        except (FileNotFoundError, json.JSONDecodeError):
            messagebox.showinfo("Mood Trends", "No mood data recorded yet.")
            
    def show_resources(self):
        resources = (
            "Mental Health Resources:\n\n"
            "Emergency (US): 911\n"
            "Suicide & Crisis Lifeline: 988\n"
            "Crisis Text Line: Text HOME to 741741\n"
            "The Trevor Project (LGBTQ youth): 1-866-488-7386\n\n"
            "*Remember, it's okay to ask for professional help if you are struggling.*"
        )
        messagebox.showinfo("Resources & Help", resources)

if __name__ == "__main__":
    root = tk.Tk()
    app = MentalHealthChatbotGUI(root)
    root.mainloop()
