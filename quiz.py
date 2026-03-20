import tkinter as tk
from tkinter import messagebox
import json
import os

class QuizEngine:
    def __init__(self, filename="questions.json"):
        self.questions = self.load_data(filename)
        self.current_index = 0
        self.score = 0
        self.load_progress()

    def load_data(self, filename):
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
        return []

    def save_progress(self):
        data = {"index": self.current_index, "score": self.score}
        with open("progress.json", "w") as f:
            json.dump(data, f)

    def load_progress(self):
        if os.path.exists("progress.json"):
            with open("progress.json", "r") as f:
                data = json.load(f)
                self.current_index = data.get("index", 0)
                self.score = data.get("score", 0)

    def check_answer(self, user_answer):
        if user_answer == self.questions[self.current_index]['a']:
            self.score += 1
        self.current_index += 1
        self.save_progress()
        return self.current_index < len(self.questions)

class QuizApp:
    def __init__(self, root):
        self.engine = QuizEngine()
        self.root = root
        self.root.title("Quiz Engine")
        self.root.geometry("400x300")
        self.root.configure(bg="#1a1a1a")

        self.q_label = tk.Label(root, text="", wraplength=350, bg="#1a1a1a", fg="#b0b0b0", font=("Helvetica", 14))
        self.q_label.pack(pady=30)

        self.btn_frame = tk.Frame(root, bg="#1a1a1a")
        self.btn_frame.pack()

        self.display_question()

    def display_question(self):
        for widget in self.btn_frame.winfo_children():
            widget.destroy()

        if self.engine.current_index < len(self.engine.questions):
            q_data = self.engine.questions[self.engine.current_index]
            self.q_label.config(text=q_data['q'])

            for opt in q_data['options']:
                tk.Button(self.btn_frame, text=opt, width=20, bg="#2d2d2d", fg="#b0b0b0",
                          borderwidth=0, pady=5, command=lambda o=opt: self.submit(o)).pack(pady=5)
        else:
            self.show_results()

    def submit(self, opt):
        has_more = self.engine.check_answer(opt)
        if has_more:
            self.display_question()
        else:
            self.show_results()

    def show_results(self):
        self.q_label.config(text=f"Quiz Finished!\nScore: {self.engine.score}/{len(self.engine.questions)}")
        for widget in self.btn_frame.winfo_children():
            widget.destroy()
        if os.path.exists("progress.json"):
            os.remove("progress.json")

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()