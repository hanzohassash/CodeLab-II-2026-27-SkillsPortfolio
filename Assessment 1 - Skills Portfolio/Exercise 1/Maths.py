from tkinter import *
from tkinter import messagebox
import random 

class MathsQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Maths Quiz")
        self.root.geometry("460x420")
        self.root.resizable(0, 0)
        self.root.config(bg="#234567")

        self.difficulty = 1
        self.score = 0 
        self.question_num = 0
        self.attempt = 1
        self.num1 = 0
        self.num2 = 0
        self.operation = "+"
        self.correct_answer = 0

        # Top Banner Shared Across All of The Frames
        header = Frame(self.root, bg="#22263d",  height=60)
        header.pack(fill=X)
        Label(
            header,
            text="Arithmetics Maths Quiz",
            font=("Roboto", 16, "bold"
                  ),
            bg="#22263d",
            fg="#FFFFFF",
        ).pack(pady=15)

        # Container Holding Stacked Frames
        self.container = Frame(self.root, bg="#234567")
        self.container.pack(fill=BOTH, expand=True)

        self.menu_frame = Frame(self.container, bg="#234567")
        self.quiz_frame = Frame(self.container, bg="#234567")
        self.results_frame = Frame(self.container, bg="#234567")

        for frame in (self.menu_frame, self.quiz_frame, self.results_frame):
            frame.place(x=0, y=0, width=460, height=360)

        self.setup_menu_frame()
        self.setup_quiz_frame()
        self.setup_results_frame()

        # Start on Difficulty Menu
        self.displayMenu()

    def setup_menu_frame(self):
        Label(
            self.menu_frame,
            text="DIFFICULTY LEVEL",
            font=("Roboto", 18, "bold"),
            bg="#234567",
            fg="#FFFFFF",
        ).pack(pady=(35, 10))

        Label(
            self.menu_frame,
            text="Select a level to start your 10-question quiz!",
            font=("Roboto", 11),
            bg="#234567",
            fg="#d9e2ec",
        ).pack(pady=(0, 25))

        levels = [
            ("1. Easy (Single Digit)", 1),
            ("2. Moderate (Double Digit)", 2),
            ("3. Advanced (4-Digit)", 3),
        ]

        for label_text, level_val in levels:
            Button(
                self.menu_frame,
                text=label_text,
                font=("Roboto", 12, "bold"),
                bg="#22263d",
                fg="#FFFFFF",
                activebackground="#334e68",
                activeforeground="#FFFFFF",
                width=26,
                height=2,
                command=lambda lvl=level_val: self.start_quiz(lvl),
            ).pack(pady=8)

    def setup_quiz_frame(self):
        status_bar = Frame(self.quiz_frame, bg="#22263d")
        status_bar.pack(fill=X, pady=(0, 20))

        self.progress_label = Label(
            status_bar,
            text="Question 1 / 10",
            font=("Roboto", 11, "bold"),
            bg="#22263d",
            fg="#FFFFFF",
        )
        self.progress_label.pack(side=LEFT, padx=20, pady=8)

        self.score_label = Label(
            status_bar,
            text="Score: 0",
            font=("Roboto", 11, "bold"),
            bg="#22263d",
            fg="#ffd166",
        )
        self.score_label.pack(side=RIGHT, padx=20, pady=8)

        self.attempt_label = Label(
            self.quiz_frame,
            text="Attempt 1 of 2 (10 pts)",
            font=("Roboto", 10),
            bg="#234567",
            fg="#d9e2ec",
        )
        self.attempt_label.pack(pady=(5, 10))


        # Arithmetic's Question Display
        self.problem_label = Label(
            self.quiz_frame,
            text="",
            font=("Roboto", 26, "bold"),
            bg="#234567",
            fg="#FFFFFF",
        )
        self.problem_label.pack(pady=15)


        # Answer Input Box
        self.answer_entry = Entry(
            self.quiz_frame,
            font=("Roboto", 16),
            justify="center",
            width=14,
        )
        self.answer_entry.pack(pady=10)
        self.answer_entry.bind("<Return>", lambda event: self.check_submission())

        self.submit_btn = Button(
            self.quiz_frame,
            text="Submit Answer",
            font=("Roboto", 12, "bold"),
            bg="#22263d",
            fg="#FFFFFF",
            width=18,
            height=2,
            command=self.check_submission,
        )
        self.submit_btn.pack(pady=15)

        self.feedback_label = Label(
            self.quiz_frame,
            text="",
            font=("Roboto", 11, "bold"),
            bg="#234567",
            fg="#ffd166",
        )
        self.feedback_label.pack(pady=5)

    def setup_results_frame(self):
        Label(
            self.results_frame,
            text="Quiz Complete!",
            font=("Roboto", 20, "bold"),
            bg="#234567",
            fg="#FFFFFF",
        ).pack(pady=(35, 15))

        self.final_score_label = Label(
            self.results_frame,
            text="",
            font=("Roboto", 16, "bold"),
            bg="#234567",
            fg="#ffd166",
        )
        self.final_score_label.pack(pady=10)

        self.rank_label = Label(
            self.results_frame,
            text="",
            font=("Roboto", 15, "bold"),
            bg="#234567",
            fg="#FFFFFF",
        )
        self.rank_label.pack(pady=(5, 30))

        Button(
            self.results_frame,
            text="Play Again",
            font=("Roboto", 12, "bold"),
            bg="#22263d",
            fg="#FFFFFF",
            width=20,
            height=2,
            command=self.displayMenu,
        ).pack(pady=8)

        Button(
            self.results_frame,
            text="Exit",
            font=("Roboto", 11),
            bg="#334e68",
            fg="#FFFFFF",
            width=20,
            command=self.root.destroy,
        ).pack(pady=6)


    def displayMenu(self):
        # Reset Quiz State
        self.score = 0
        self.question_num = 0
        self.attempt = 1
        self.menu_frame.tkraise()

    def randomInt(self, difficulty):
        # Generate Minimum and Maximum Bounds 
        if difficulty == 1:
            return random.randint(1, 9)
        elif difficulty == 2:
            return random.randint(10, 99)
        else:
            return random.randint(1000, 9999)

    def decideOperation(self):
        # Randomly Choose Addition or Subtraction
        return random.choice(["+", "-"])

    def start_quiz(self, level):
        self.difficulty = level
        self.score = 0
        self.question_num = 0
        self.quiz_frame.tkraise()
        self.next_question()

    def next_question(self):
        if self.question_num >= 10:
            self.displayResults()
            return

        self.question_num += 1
        self.attempt = 1
        self.num1 = self.randomInt(self.difficulty)
        self.num2 = self.randomInt(self.difficulty)
        self.operation = self.decideOperation()

        if self.operation == "+":
            self.correct_answer = self.num1 + self.num2
        else:
            self.correct_answer = self.num1 - self.num2

        self.feedback_label.config(text="")
        self.displayProblem()

    def displayProblem(self):
        # Update Labels and Clear Entry Box
        self.progress_label.config(text=f"Question {self.question_num} / 10")
        self.score_label.config(text=f"Score: {self.score}")
        points = 10 if self.attempt == 1 else 5
        self.attempt_label.config(text=f"Attempt {self.attempt} of 2 ({points} pts)")
        self.problem_label.config(text=f"{self.num1} {self.operation} {self.num2} =")

        self.answer_entry.delete(0, END)
        self.answer_entry.focus()

    def isCorrect(self, user_answer):
        # Verify Answers and Display Feedback Message
        if user_answer == self.correct_answer:
            messagebox.showinfo("Correct", "Well done! That is the right answer.")
            return True
        else:
            if self.attempt == 1:
                messagebox.showwarning("Incorrect", "Wrong answer. You have one more try!")
            else:
                messagebox.showerror(
                    "Incorrect",
                    f"Wrong again! The correct answer was {self.correct_answer}.",
                )
            return False

    def check_submission(self):
        raw_value = self.answer_entry.get().strip()

        # Validate Integer Input
        try:
            user_answer = int(raw_value)
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid whole number.")
            self.answer_entry.delete(0, END)
            self.answer_entry.focus()
            return

        if self.isCorrect(user_answer):
            if self.attempt == 1:
                self.score += 10
            else:
                self.score += 5
            self.next_question()
        else:
            if self.attempt == 1:
                self.attempt = 2
                self.displayProblem()
            else:
                self.next_question()

    def displayResults(self):
        # Calculate Letter Grade From Final Score Out of 100
        if self.score >= 90:
            grade = "A+"
        elif self.score >= 80:
            grade = "A"
        elif self.score >= 70:
            grade = "B"
        elif self.score >= 60:
            grade = "C"
        elif self.score >= 50:
            grade = "D"
        else:
            grade = "F"

        self.final_score_label.config(text=f"Final Score: {self.score} / 100")
        self.rank_label.config(text=f"Grade Rank: {grade}")
        self.results_frame.tkraise()

        # Prompt User to Play Again 
        play_again = messagebox.askyesno(
            "Quiz Finished",
            f"You scored {self.score}/100 (Grade: {grade}).\nWould you like to play again?",
        )
        if play_again:
            self.displayMenu()


if __name__ == "__main__":
    root = Tk()
    app = MathsQuiz(root)
    root.mainloop()