from tkinter import *
from tkinter import messagebox
import random
import os


class AlexaJokeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexa - Joke Assistant")
        self.root.geometry("520x420")
        self.root.resizable(0, 0)
        self.root.config(bg="#3c6382")

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.file_path = os.path.join(base_dir, "randomJokes.txt")

        self.jokes = []
        self.remaining_jokes = []
        self.current_joke = None

        # Top header bar
        header = Frame(self.root, bg="#0c2461", height=60)
        header.pack(fill=X)
        Label(
            header,
            text="Alexa Joke Assistant",
            font=("Verdana", 16, "bold"),
            bg="#0c2461",
            fg="#FFFFFF",
        ).pack(pady=15)

        self.container = Frame(self.root, bg="#3c6382")
        self.container.pack(fill=BOTH, expand=True)

        self.welcome_frame = Frame(self.container, bg="#3c6382")
        self.joke_frame = Frame(self.container, bg="#3c6382")

        self.load_jokes()
        self.setup_welcome_frame()
        self.setup_joke_frame()

        self.welcome_frame.pack(fill=BOTH, expand=True)

    def load_jokes(self):
        # randomJokes.txt 
        try:
            with open(self.file_path, "r", encoding="utf-8") as file_handler:
                lines = file_handler.readlines()

            for line in lines:
                clean_line = line.rstrip()
                if "?" in clean_line:
                    parts = clean_line.split("?", 1)
                    setup = parts[0].strip() + "?"
                    punchline = parts[1].strip()
                    self.jokes.append((setup, punchline))

            if not self.jokes:
                messagebox.showerror("Data error", "No valid jokes were found in randomJokes.txt.")
        except FileNotFoundError:
            messagebox.showerror(
                "File not found",
                "Could not find randomJokes.txt in project folder.",
            )

    def setup_welcome_frame(self):
        Label(
            self.welcome_frame,
            text="Ready for a Laugh?",
            font=("Verdana", 20, "bold"),
            bg="#3c6382",
            fg="#FFFFFF",
        ).pack(pady=(45, 15))

        Label(
            self.welcome_frame,
            text=f"Loaded {len(self.jokes)} jokes from the dataset.\nClick below to wake up Alexa and hear a joke!",
            font=("Verdana", 11),
            bg="#3c6382",
            fg="#d9e2ec",
            justify="center",
        ).pack(pady=(0, 35))

        Button(
            self.welcome_frame,
            text="Alexa tell me a joke",
            font=("Verdana", 13, "bold"),
            bg="#0c2461",
            fg="#FFFFFF",
            activebackground="#4a69bd",
            activeforeground="#FFFFFF",
            width=24,
            height=2,
            command=self.start_jokes,
        ).pack(pady=10)

        Button(
            self.welcome_frame,
            text="Instructions",
            font=("Verdana", 10),
            bg="#4a69bd",
            fg="#FFFFFF",
            width=16,
            command=self.show_instructions,
        ).pack(pady=10)

    def setup_joke_frame(self):
        card = Frame(self.joke_frame, bg="#FFFFFF", bd=2, relief=GROOVE)
        card.pack(fill=BOTH, expand=True, padx=30, pady=(25,15))

        self.counter_label = Label(
            card,
            text="Joke 0 / 0",
            font=("Verdana", 9, "bold"),
            bg="#FFFFFF",
            fg="#627d98",
        )
        self.counter_label.pack(anchor=E, padx=12, pady=(8, 0))

        self.setup_label = Label(
            card,
            text="",
            font=("Verdana", 14, "bold"),
            bg="#FFFFFF",
            fg="#0c2461",
            wraplength=420,
            justify="center",
        )
        self.setup_label.pack(pady=(15, 12), padx=15)

        self.punchline_label = Label(
            card,
            text="",
            font=("Verdana", 13, "italic"),
            bg="#FFFFFF",
            fg="#102a43",
            wraplength=420,
            justify="center",
        )
        self.punchline_label.pack(pady=(5, 15), padx=15)

        # Control buttons
        btn_frame = Frame(self.joke_frame, bg="#3c6382")
        btn_frame.pack(pady=(0, 25))

        self.punchline_btn = Button(
            btn_frame,
            text="Show Punchline",
            font=("Verdana", 11, "bold"),
            bg="#0c2461",
            fg="#FFFFFF",
            width=16,
            height=2,
            command=self.show_punchline,
        )
        self.punchline_btn.grid(row=0, column=0, padx=6, pady=5)

        self.next_btn = Button(
            btn_frame,
            text="Next joke",
            font=("Verdana", 11, "bold"),
            bg="#4a69bd",
            fg="#FFFFFF",
            width=14,
            height=2,
            command=self.tell_joke,
        )
        self.next_btn.grid(row=0, column=1, padx=6, pady=5)

        self.quit_btn = Button(
            btn_frame,
            text="Quit",
            font=("Verdana", 11, "bold"),
            bg="#8d2b2b",
            fg="#FFFFFF",
            width=10,
            height=2,
            command=self.quit_app,
        )
        self.quit_btn.grid(row=0, column=2, padx=6, pady=5)

    def show_instructions(self):
        messagebox.showinfo(
            "Instructions",
            "1. Click 'Alexa tell me a joke' to hear a random setup.\n"
            "2. Click 'Show punchline' to reveal the answer.\n"
            "3. Click 'Next joke' for another joke, or 'Quit' to exit.",
        )

    def start_jokes(self):
        if not self.jokes:
            return
        self.welcome_frame.pack_forget()
        self.joke_frame.pack(fill=BOTH, expand=True)
        self.tell_joke()

    def tell_joke(self):
        if not self.jokes:
            return

        # Refill and shuffle the decks
        if not self.remaining_jokes:
            self.remaining_jokes = list(self.jokes)
            random.shuffle(self.remaining_jokes)

        self.current_joke = self.remaining_jokes.pop()
        shown_count = len(self.jokes) - len(self.remaining_jokes)

        self.counter_label.config(text=f"Joke {shown_count} of {len(self.jokes)}")
        self.setup_label.config(text=self.current_joke[0])
        self.punchline_label.config(text="")
        self.punchline_btn.config(state=NORMAL)

    def show_punchline(self):
        if self.current_joke:
            self.punchline_label.config(text=self.current_joke[1])
            self.punchline_btn.config(state=DISABLED)

    def quit_app(self):
        if messagebox.askyesno("Quit", "Are you sure you want to exit Alexa Joke Assistant?"):
            self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = AlexaJokeApp(root)
    root.mainloop()