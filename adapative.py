import tkinter as tk
from tkinter import messagebox

# ----------------- Questions for 5 subjects -----------------
# Each subject has 10 questions: first 5 easy, next 5 difficult
questions = {
    "Mathematics": [
        {"q": "2 + 2 = ?", "a": "4"},
        {"q": "5 - 3 = ?", "a": "2"},
        {"q": "3 * 3 = ?", "a": "9"},
        {"q": "10 / 2 = ?", "a": "5"},
        {"q": "7 + 5 = ?", "a": "12"},
        {"q": "12 * 12 = ?", "a": "144"},
        {"q": "144 / 12 = ?", "a": "12"},
        {"q": "25 * 4 = ?", "a": "100"},
        {"q": "81 / 9 = ?", "a": "9"},
        {"q": "15 + 27 = ?", "a": "42"}
    ],
    "Programming": [
        {"q": "Keyword to define a function in Python?", "a": "def"},
        {"q": "Keyword to start a loop over list?", "a": "for"},
        {"q": "Keyword for conditional statement?", "a": "if"},
        {"q": "How to comment a line?", "a": "#"},
        {"q": "Keyword to define class?", "a": "class"},
        {"q": "Function to get length of list?", "a": "len"},
        {"q": "Keyword for else-if?", "a": "elif"},
        {"q": "Function to print output?", "a": "print"},
        {"q": "Module to work with math functions?", "a": "math"},
        {"q": "Keyword to handle exceptions?", "a": "try"}
    ],
    "Logic": [
        {"q": "Next in sequence: 2,4,6,?", "a": "8"},
        {"q": "True AND False = ?", "a": "false"},
        {"q": "NOT True = ?", "a": "false"},
        {"q": "OR of True and False = ?", "a": "true"},
        {"q": "Next: 1,2,4,8,?", "a": "16"},
        {"q": "Next: A, B, D, G, ?", "a": "K"},
        {"q": "If all cats are animals, cats are?", "a": "animals"},
        {"q": "If p=>q and p is true, q is?", "a": "true"},
        {"q": "Opposite of True?", "a": "false"},
        {"q": "Which is heavier logically? None/All?", "a": "all"}
    ],
    "Science": [
        {"q": "Water formula?", "a": "H2O"},
        {"q": "Planet nearest to Sun?", "a": "Mercury"},
        {"q": "Earth rotates around?", "a": "Sun"},
        {"q": "State of water at 0C?", "a": "solid"},
        {"q": "Boiling point of water?", "a": "100"},
        {"q": "Symbol for Sodium?", "a": "Na"},
        {"q": "Gas we breathe in?", "a": "oxygen"},
        {"q": "Light travels faster than sound?", "a": "true"},
        {"q": "Force = mass x ?", "a": "acceleration"},
        {"q": "Photosynthesis produces?", "a": "oxygen"}
    ],
    "English": [
        {"q": "Synonym of 'happy'?", "a": "joyful"},
        {"q": "Antonym of 'big'?", "a": "small"},
        {"q": "Plural of 'mouse'?", "a": "mice"},
        {"q": "Past tense of 'go'?", "a": "went"},
        {"q": "Synonym of 'fast'?", "a": "quick"},
        {"q": "Opposite of 'light'?", "a": "dark"},
        {"q": "Plural of 'child'?", "a": "children"},
        {"q": "Synonym of 'smart'?", "a": "intelligent"},
        {"q": "Past tense of 'run'?", "a": "ran"},
        {"q": "Antonym of 'happy'?", "a": "sad"}
    ]
}

# ----------------- Custom Login Credentials -----------------
users = {
    "tejaswini": "teja1234",
    "user1": "pass123",
    "admin": "admin2026"
}

class SubjectTestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Assessment Test")
        self.root.geometry("600x400")
        self.username = ""
        self.current_subject_index = 0
        self.current_question_index = 0
        self.subjects = list(questions.keys())
        self.score = 0
        self.strength = []
        self.weakness = []
        self.login_screen()

    # ----------------- Login Screen -----------------
    def login_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Login", font=("Arial", 20)).pack(pady=20)
        tk.Label(self.root, text="Username:").pack()
        self.username_entry = tk.Entry(self.root, width=30)
        self.username_entry.pack(pady=5)
        tk.Label(self.root, text="Password:").pack()
        self.password_entry = tk.Entry(self.root, show="*", width=30)
        self.password_entry.pack(pady=5)
        tk.Button(self.root, text="Login & Start Test", command=self.validate_login).pack(pady=15)

    # ----------------- Validate Login -----------------
    def validate_login(self):
        uname = self.username_entry.get().strip()
        pwd = self.password_entry.get().strip()
        if uname in users and users[uname] == pwd:
            self.username = uname
            self.start_subject()
        else:
            messagebox.showerror("Error", "Invalid username or password!")

    # ----------------- Start Subject -----------------
    def start_subject(self):
        self.current_question_index = 0
        self.show_question()

    # ----------------- Show Question -----------------
    def show_question(self):
        self.clear_window()
        subject = self.subjects[self.current_subject_index]
        if self.current_question_index < len(questions[subject]):
            q = questions[subject][self.current_question_index]["q"]
            tk.Label(self.root, text=f"Subject: {subject}", font=("Arial", 16)).pack(pady=15)
            tk.Label(self.root, text=f"Question {self.current_question_index+1}: {q}", font=("Arial", 12)).pack(pady=10)
            self.answer_entry = tk.Entry(self.root, width=50)
            self.answer_entry.pack(pady=10)
            tk.Button(self.root, text="Submit Answer", command=self.check_answer).pack(pady=10)
        else:
            # Subject complete
            self.current_subject_index += 1
            if self.current_subject_index < len(self.subjects):
                self.start_subject()
            else:
                self.show_result()

    # ----------------- Check Answer -----------------
    def check_answer(self):
        user_ans = self.answer_entry.get().strip().lower()
        subject = self.subjects[self.current_subject_index]
        correct_ans = questions[subject][self.current_question_index]["a"].lower()
        if user_ans == correct_ans:
            self.score += 1
            if subject not in self.strength:
                self.strength.append(subject)
        else:
            if subject not in self.weakness:
                self.weakness.append(subject)
        self.current_question_index += 1
        self.show_question()

    # ----------------- Show Result -----------------
    def show_result(self):
        self.clear_window()
        tk.Label(self.root, text=f"Test Completed, {self.username}!", font=("Arial", 18)).pack(pady=20)
        tk.Label(self.root, text=f"Total Score: {self.score}/{len(self.subjects)*10}", font=("Arial", 14)).pack(pady=10)
        tk.Label(self.root, text=f"Strength: {', '.join(self.strength) if self.strength else 'None'}", font=("Arial", 12)).pack(pady=5)
        tk.Label(self.root, text=f"Weakness: {', '.join(self.weakness) if self.weakness else 'None'}", font=("Arial", 12)).pack(pady=5)
        tk.Button(self.root, text="Exit", command=self.root.destroy).pack(pady=20)

    # ----------------- Clear Window -----------------
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# ----------------- Main -----------------
root = tk.Tk()
app = SubjectTestApp(root)
root.mainloop()
