import random
import tkinter as tk
from tkinter import messagebox

base_numbers = {
    0: "zero", 1: "uno", 2: "due", 3: "tre", 4: "quattro",
    5: "cinque", 6: "sei", 7: "sette", 8: "otto", 9: "nove",
    10: "dieci", 11: "undici", 12: "dodici", 13: "tredici",
    14: "quattordici", 15: "quindici", 16: "sedici",
    17: "diciassette", 18: "diciotto", 19: "diciannove"
}

tens_words = {
    20: "venti", 30: "trenta", 40: "quaranta", 50: "cinquanta",
    60: "sessanta", 70: "settanta", 80: "ottanta", 90: "novanta"
}

def number_to_italian(n):
    if n < 20:
        return base_numbers[n]
    if n < 100:
        tens = (n // 10) * 10
        ones = n % 10
        word = tens_words[tens]
        if ones in (1, 8):
            word = word[:-1]
        if ones != 0:
            return word + base_numbers[ones]
        return word
    hundreds = n // 100
    last_two = n % 100
    if hundreds == 1:
        hundred_word = "cento"
    else:
        hundred_word = base_numbers[hundreds] + "cento"
    if 80 <= last_two < 90:
        hundred_word = hundred_word[:-1]
    if last_two == 0:
        return hundred_word
    return hundred_word + number_to_italian(last_two)

class ItalianNumberQuiz:
    def __init__(self, master, total_questions=10):
        self.master = master
        self.total_questions = total_questions
        self.current_question = 0
        self.correct = 0
        self.quiznumber = 0

        master.title("Italian Number Quiz")

        self.label = tk.Label(master, text="", font=("Arial", 20))
        self.label.pack(pady=20)

        self.entry = tk.Entry(master, font=("Arial", 20))
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", self.submit_answer)

        self.submit_btn = tk.Button(master, text="Submit", command=self.submit_answer)
        self.submit_btn.pack(pady=10)

        self.next_btn = tk.Button(master, text="Next", command=self.next_question, state="disabled")
        self.next_btn.pack(pady=10)

        self.feedback = tk.Label(master, text="", font=("Arial", 14))
        self.feedback.pack(pady=10)

        self.counter = tk.Label(master, text="", font=("Arial", 12))
        self.counter.pack(pady=10)

        self.next_question()

    def next_question(self):
        if self.current_question >= self.total_questions:
            messagebox.showinfo("Quiz Finished",
                                f"Your final score: {self.correct}/{self.total_questions}")
            self.master.destroy()
            return

        self.quiznumber = random.randint(0, 999)
        self.label.config(text=f"Spell this number: {self.quiznumber}")
        self.entry.config(state="normal")
        self.entry.delete(0, tk.END)
        self.feedback.config(text="")
        self.counter.config(text=f"Question {self.current_question + 1} of {self.total_questions}")
        # Enable submit, disable next
        self.submit_btn.config(state="normal")
        self.next_btn.config(state="disabled")

    def submit_answer(self, event=None):
        answer = self.entry.get().strip().lower()
        correct_answer = number_to_italian(self.quiznumber)

        if answer == correct_answer:
            self.feedback.config(text="Correct!", fg="green")
            self.correct += 1
        else:
            self.feedback.config(text=f"Wrong! Correct: {correct_answer}", fg="red")

        self.current_question += 1
        # Disable submit until next question
        self.submit_btn.config(state="disabled")
        self.entry.config(state="disabled")
        # Enable Next button
        self.next_btn.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    quiz_app = ItalianNumberQuiz(root, total_questions=10)
    root.mainloop()