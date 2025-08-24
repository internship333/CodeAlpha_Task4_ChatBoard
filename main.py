import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import datetime
import threading
import time

class ModernChatBot:
    def __init__(self):
        # Initialize main window
        self.root = tk.Tk()
        self.root.title("ChatBoard Pro - Advanced AI Assistant")
        self.root.geometry("600x700")
        self.root.minsize(500, 600)
        self.root.configure(bg='#1e1e2e')
        
        # Color scheme
        self.colors = {
            'bg_primary': '#1e1e2e',
            'bg_secondary': '#313244',
            'bg_tertiary': '#45475a',
            'accent': '#cba6f7',
            'text_primary': '#cdd6f4',
            'text_secondary': '#bac2de',
            'user_bubble': '#7c3aed',
            'bot_bubble': '#059669',
            'success': '#22c55e',
            'warning': '#f59e0b'
        }
        
        # Chat history
        self.chat_history = []
        self.is_typing = False
        
        self.setup_ui()
        self.setup_bindings()
        self.show_welcome()
        
    def setup_ui(self):
        # Title bar
        title_frame = tk.Frame(self.root, bg=self.colors['bg_secondary'], height=60)
        title_frame.pack(fill=tk.X, padx=2, pady=2)
        title_frame.pack_propagate(False)
        
        # Title and status
        title_label = tk.Label(
            title_frame, 
            text="🤖 ChatBoard Pro", 
            font=("Segoe UI", 16, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['accent']
        )
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Status indicator
        self.status_label = tk.Label(
            title_frame,
            text="● Online",
            font=("Segoe UI", 10),
            bg=self.colors['bg_secondary'],
            fg=self.colors['success']
        )
        self.status_label.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # Chat area frame
        chat_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Custom scrolled text for chat
        self.chat_window = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=("Consolas", 11),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            insertbackground=self.colors['accent'],
            selectbackground=self.colors['bg_tertiary'],
            relief=tk.FLAT,
            borderwidth=0,
            padx=15,
            pady=15
        )
        self.chat_window.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for styling
        self.chat_window.tag_configure("user", 
            foreground=self.colors['text_primary'], 
            background=self.colors['user_bubble'],
            relief=tk.RAISED,
            borderwidth=1,
            lmargin1=20,
            rmargin=20,
            spacing1=5,
            spacing3=5
        )
        
        self.chat_window.tag_configure("bot", 
            foreground=self.colors['text_primary'],
            background=self.colors['bot_bubble'],
            relief=tk.RAISED,
            borderwidth=1,
            lmargin1=20,
            rmargin=20,
            spacing1=5,
            spacing3=5
        )
        
        self.chat_window.tag_configure("timestamp",
            foreground=self.colors['text_secondary'],
            font=("Consolas", 9, "italic")
        )
        
        self.chat_window.tag_configure("typing",
            foreground=self.colors['warning'],
            font=("Consolas", 10, "italic")
        )
        
        # Input area
        input_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Entry field with modern styling
        self.entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg=self.colors['bg_tertiary'],
            fg=self.colors['text_primary'],
            insertbackground=self.colors['accent'],
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=2,
            highlightcolor=self.colors['accent'],
            highlightbackground=self.colors['bg_tertiary']
        )
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), ipady=8)
        
        # Send button
        self.send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['accent'],
            fg=self.colors['bg_primary'],
            activebackground=self.colors['bg_tertiary'],
            activeforeground=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=0,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        self.send_button.pack(side=tk.RIGHT)
        
        # Options frame
        options_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        options_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Clear chat button
        clear_button = tk.Button(
            options_frame,
            text="Clear Chat",
            command=self.clear_chat,
            font=("Segoe UI", 9),
            bg=self.colors['bg_tertiary'],
            fg=self.colors['text_secondary'],
            activebackground=self.colors['bg_secondary'],
            relief=tk.FLAT,
            borderwidth=0,
            padx=15,
            pady=5,
            cursor="hand2"
        )
        clear_button.pack(side=tk.LEFT)
        
        # Character count
        self.char_count = tk.Label(
            options_frame,
            text="0/200",
            font=("Segoe UI", 9),
            bg=self.colors['bg_primary'],
            fg=self.colors['text_secondary']
        )
        self.char_count.pack(side=tk.RIGHT)
    
    def setup_bindings(self):
        # Enter key to send message
        self.entry.bind("<Return>", lambda e: self.send_message())
        
        # Character count update
        self.entry.bind("<KeyRelease>", self.update_char_count)
        
        # Window close event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def update_char_count(self, event=None):
        current = len(self.entry.get())
        self.char_count.config(text=f"{current}/200")
        
        if current > 180:
            self.char_count.config(fg=self.colors['warning'])
        else:
            self.char_count.config(fg=self.colors['text_secondary'])
    
    def get_timestamp(self):
        return datetime.datetime.now().strftime("%H:%M")
    
    def show_welcome(self):
        welcome_msg = """🎉 Welcome to ChatBoard Pro!
        
I'm your advanced AI assistant. Here's what I can help you with:

• General conversation and questions
• Time and date information  
• Simple calculations
• Weather updates (coming soon!)
• And much more!

Type 'help' to see available commands or just start chatting!"""
        
        self.add_message("bot", welcome_msg)
    
    def add_message(self, sender, message, show_typing=False):
        self.chat_window.config(state=tk.NORMAL)
        
        # Add timestamp
        timestamp = self.get_timestamp()
        self.chat_window.insert(tk.END, f"[{timestamp}] ", "timestamp")
        
        if sender == "user":
            self.chat_window.insert(tk.END, f"You: {message}\n\n", "user")
        else:
            if show_typing:
                self.chat_window.insert(tk.END, "🤖 ChatBoard is typing...\n", "typing")
                self.chat_window.config(state=tk.DISABLED)
                self.chat_window.see(tk.END)
                self.root.update()
                time.sleep(1)
                
                # Remove typing indicator
                self.chat_window.config(state=tk.NORMAL)
                self.chat_window.delete("end-2l", "end-1l")
            
            self.chat_window.insert(tk.END, f"🤖 ChatBoard: {message}\n\n", "bot")
        
        self.chat_window.config(state=tk.DISABLED)
        self.chat_window.see(tk.END)
        
        # Store in history
        self.chat_history.append({
            'sender': sender,
            'message': message,
            'timestamp': timestamp
        })
    
    def get_response(self, user_input):
        user_input = user_input.lower().strip()
        
        # Enhanced responses with more personality
        responses = {
            "hello": "Hi there! 👋 Great to see you! How can I assist you today?",
            "hi": "Hello! 😊 I'm here and ready to help!",
            "how are you": "I'm doing fantastic, thanks for asking! 🌟 How are you doing today?",
            "bye": "Goodbye! 👋 It was wonderful chatting with you. Have an amazing day!",
            "goodbye": "See you later! Take care! 🌈",
            "what is your name": "I'm ChatBoard Pro, your advanced AI assistant! 🤖 Nice to meet you!",
            "who are you": "I'm ChatBoard Pro, designed to be your helpful digital companion!",
            "help": """Here are some things you can try:
            
🔹 Say 'hello', 'hi', or greet me
🔹 Ask 'how are you' or 'who are you'  
🔹 Request 'time' for current time
🔹 Ask for 'joke' for a random joke
🔹 Say 'quote' for inspiration
🔹 Type 'clear' to clear the chat
🔹 Say 'bye' when you're ready to leave
            
Just type naturally - I'll do my best to understand! 💬""",
            "time": f"⏰ Current time: {datetime.datetime.now().strftime('%I:%M %p')}",
            "date": f"📅 Today's date: {datetime.datetime.now().strftime('%B %d, %Y')}",
            "joke": "Why don't scientists trust atoms? Because they make up everything! 😄",
            "quote": "💡 'The only way to do great work is to love what you do.' - Steve Jobs",
            "clear": "Chat cleared! Ready for a fresh start! ✨",
            "thanks": "You're very welcome! 😊 Happy to help anytime!",
            "thank you": "My pleasure! That's what I'm here for! 🎉"
        }
        
        # Check for greetings
        greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
        if any(greeting in user_input for greeting in greetings):
            return responses.get("hello", responses["hello"])
        
        # Direct match
        if user_input in responses:
            return responses[user_input]
        
        # Partial matches
        if "time" in user_input:
            return responses["time"]
        elif "date" in user_input:
            return responses["date"]
        elif "joke" in user_input or "funny" in user_input:
            return responses["joke"]
        elif "quote" in user_input or "inspiration" in user_input:
            return responses["quote"]
        elif "thank" in user_input:
            return responses["thanks"]
        elif "clear" in user_input:
            return responses["clear"]
        else:
            return "🤔 I'm not sure I understand that yet, but I'm learning! Try asking for 'help' to see what I can do."
    
    def send_message(self):
        user_msg = self.entry.get().strip()
        if not user_msg:
            return
        
        # Check message length
        if len(user_msg) > 200:
            messagebox.showwarning("Message Too Long", "Please keep messages under 200 characters.")
            return
        
        # Add user message
        self.add_message("user", user_msg)
        
        # Clear entry
        self.entry.delete(0, tk.END)
        self.update_char_count()
        
        # Handle special commands
        if user_msg.lower().strip() == "clear":
            self.clear_chat()
            return
        
        # Get and show response with typing effect
        def show_response():
            response = self.get_response(user_msg)
            self.add_message("bot", response, show_typing=True)
            
            # Handle exit
            if user_msg.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
                self.root.after(2000, self.on_closing)
        
        # Run response in thread to avoid blocking UI
        threading.Thread(target=show_response, daemon=True).start()
    
    def clear_chat(self):
        self.chat_window.config(state=tk.NORMAL)
        self.chat_window.delete(1.0, tk.END)
        self.chat_window.config(state=tk.DISABLED)
        self.chat_history.clear()
        
        # Show welcome message again
        self.show_welcome()
    
    def on_closing(self):
        if messagebox.askokcancel("Quit", "Do you want to quit ChatBoard Pro?"):
            self.root.destroy()
    
    def run(self):
        self.root.mainloop()

# Create and run the application
if __name__ == "__main__":
    app = ModernChatBot()
    app.run()