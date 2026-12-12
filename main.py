# Leonard Lemes Ferreira
# CIS 117 - Final Project
# Wordology: A Vocabulary Learning Application

from tkinter import *
from tkinter import messagebox, simpledialog
from tkinter.scrolledtext import ScrolledText
import ttkbootstrap as ttk
from ttkbootstrap import Button, Label, Entry
from gemini_api import generate_vocabulary, generate_quiz
from database import create_database, save_lesson, save_score, get_results

import json

class Window:
    
    def __init__(self):
        """Creates the main window and its components."""
        
        create_database()
        
        self.vocabulary = []
        self.lesson_id = None
        self.language = ""
        self.topic = ""
        
        self.window = ttk.Window(themename="flatly")
        self.window.configure(background="#F5F0E6")
        style = ttk.Style()
        style.configure("TLabel", background="#F5F0E6")
        style.configure("TFrame", background="#F5F0E6")
        self.window.title("Vocabulary Quest")
        self.window.geometry("750x650")
        
        Label(
        self.window,
        text="Wordology",
        font=("Georgia", 36, "bold"),
        foreground="#40362B"
        ).pack(pady=(20, 0))

        Label(
        self.window,
        text="A world of words awaits.",
        font=("Georgia", 13, "italic"),
        foreground="#756653"
        ).pack(pady=(0, 25))
        
        Label(self.window, text="Gemini API Key:").pack()
        
        self.api_entry = Entry(self.window, width=40, show="*")
        self.api_entry.pack()
        
        Label(self.window, text="Enter Language:").pack()
        
        self.language_entry = Entry(self.window, width=30)
        self.language_entry.pack()
        
        Label(self.window, text= "Enter Topic:").pack()
        
        self.topic_entry = Entry(self.window, width=30)
        self.topic_entry.pack()
        
        button_frame = ttk.Frame(self.window)
        button_frame.pack(pady=15)

        Button(
            button_frame,
            text="Generate Vocabulary",
            command=self.handle_click,
            bootstyle="success",
            width=20
            ).pack(side=LEFT, padx=5)

        Button(
            button_frame,
            text="Take Quiz",
            command=self.take_quiz,
            bootstyle="primary",
            width=15
        ).pack(side=LEFT, padx=5)

        Button(
            button_frame,
            text="View History",
            command=self.view_history,
            bootstyle="secondary",
            width=15
        ).pack(side=LEFT, padx=5)
        
        self.output = ScrolledText(
        self.window,
        width=75,
        height=18,
        wrap=WORD,
        background="#FFF8E7",
        foreground="#40362B",
        insertbackground="#40362B",
        font=("Arial", 13),
        padx=15,
        pady=15
)
        
        self.output.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
    def handle_click(self):
        """Generate, display and save the vocabulary."""

        api_key = self.api_entry.get().strip()
        language = self.language_entry.get().strip()
        topic = self.topic_entry.get().strip()

        if not api_key or not language or not topic:
            messagebox.showwarning(
                "Warning",
                "Please complete all fields."
            )
            return

        self.output.delete("1.0", END)
        self.output.insert(END, "Generating vocabulary...\n")
        self.window.update_idletasks()

        try:
            vocabulary = generate_vocabulary(
                api_key, language, topic
            )

            lesson_id = save_lesson(
                language, topic, vocabulary
            )

            self.language = language
            self.topic = topic
            self.vocabulary = vocabulary
            self.lesson_id = lesson_id

            self.output.delete("1.0", END)

            self.display_vocabulary(self.vocabulary)

        except Exception:
            messagebox.showerror(
                "Error",
                "Could not generate vocabulary. Check your API key."
            )
        
    def display_vocabulary(self, vocabulary):
        """Display each word, translation and example sentence."""

        for number, word in enumerate(vocabulary, start=1):

            self.output.insert(
                END,
                f"{number}. {word['word']} - {word['translation']}\n"
            )

            self.output.insert(
                END,
                f"{word['sentence']}\n"
            )

            self.output.insert(
                END,
                f"{word['sentence_translation']}\n\n"
            )
            
    def take_quiz(self):
        """Generate a quiz, collect answers and calculate the score."""

        if not self.vocabulary:
            messagebox.showwarning(
                "Warning",
                "Generate vocabulary first."
            )
            return

        api_key = self.api_entry.get().strip()

        try:
            questions = generate_quiz(
                api_key,
                self.language,
                self.vocabulary
            )

        except Exception:
            messagebox.showerror(
                "Error",
                "Could not generate the quiz."
            )
            return

        score = 0
        results = []

        for number, question in enumerate(questions, start=1):

            text = question["question"] + "\n\n"

            for index, option in enumerate(question["options"], start=1):
                text += f"{index}. {option}\n"

            answer = simpledialog.askinteger(
                f"Question {number} of {len(questions)}",
                text + "\nEnter your answer (1-4):",
                minvalue=1,
                maxvalue=4,
                parent=self.window
            )

            if answer is None:
                return

            selected_answer = question["options"][answer - 1]
            correct_answer = question["answer"]

            if selected_answer == correct_answer:
                score += 1

            results.append(
                f"Question {number}: {question['question']}\n"
                f"Your answer: {selected_answer}\n"
                f"Correct answer: {correct_answer}\n\n"
            )

        save_score(self.lesson_id, score, len(questions))

        self.output.delete("1.0", END)

        self.output.insert(
            END,
            f"Final Score: {score}/{len(questions)}\n\n"
        )

        for result in results:
            self.output.insert(END, result)

        messagebox.showinfo(
            "Quiz Completed",
            f"Your score is {score}/{len(questions)}"
        )
        
    def view_history(self):
        """Retrieve and display previous lessons and quiz scores."""

        results = get_results()

        self.output.delete("1.0", END)

        if not results:
            self.output.insert(END, "No saved results.")
            return

        for row in results:

            lesson_id, language, topic, vocabulary, score, total = row

            self.output.insert(END, f"Lesson ID: {lesson_id}\n")
            self.output.insert(END, f"Language: {language}\n")
            self.output.insert(END, f"Topic: {topic}\n")

            if score is None:
                self.output.insert(END, "Quiz not completed.\n")
            else:
                self.output.insert(END, f"Score: {score}/{total}\n")

            self.output.insert(END, "\n")

            self.display_vocabulary(json.loads(vocabulary))

            self.output.insert(END, "-" * 50 + "\n\n")

if __name__ == "__main__":
    main_window = Window()
    main_window.window.mainloop()