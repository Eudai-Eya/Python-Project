import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

FILE_NAME = "performance.csv"


def record_performance():
    window = tk.Toplevel()
    window.title("Academic Performance")
    window.geometry("450x550")

    tk.Label(
        window,
        text="ACADEMIC PERFORMANCE",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    tk.Label(window, text="Student ID").pack()
    student_id_entry = tk.Entry(window)
    student_id_entry.pack(pady=5)

    tk.Label(window, text="Assignment ( /10 )").pack()
    assignment_entry = tk.Entry(window)
    assignment_entry.pack(pady=5)

    tk.Label(window, text="Quiz ( /10 )").pack()
    quiz_entry = tk.Entry(window)
    quiz_entry.pack(pady=5)

    tk.Label(window, text="Midterm ( /30 )").pack()
    midterm_entry = tk.Entry(window)
    midterm_entry.pack(pady=5)

    tk.Label(window, text="Final Exam ( /50 )").pack()
    final_entry = tk.Entry(window)
    final_entry.pack(pady=5)

    def save_performance():
        student_id = student_id_entry.get().strip()

        try:
            assignment = float(assignment_entry.get())
            quiz = float(quiz_entry.get())
            midterm = float(midterm_entry.get())
            final_exam = float(final_entry.get())

            if not student_id:
                messagebox.showwarning(
                    "Warning", "Enter Student ID!"
                )
                return

            if not (0 <= assignment <= 10 and
                    0 <= quiz <= 10 and
                    0 <= midterm <= 30 and
                    0 <= final_exam <= 50):
                messagebox.showerror(
                    "Error", "Marks are outside the allowed ranges!"
                )
                return

            total = assignment + quiz + midterm + final_exam

            if total >= 90:
                grade = "A"
            elif total >= 80:
                grade = "B"
            elif total >= 70:
                grade = "C"
            elif total >= 60:
                grade = "D"
            else:
                grade = "F"

            file_exists = os.path.exists(FILE_NAME)

            with open(FILE_NAME, "a", newline="") as file:
                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow([
                        "Student ID", "Assignment",
                        "Quiz", "Midterm", "Final Exam",
                        "Total", "Grade"
                    ])

                writer.writerow([
                    student_id, assignment, quiz,
                    midterm, final_exam, total, grade
                ])

            messagebox.showinfo(
                "Success",
                f"Performance saved!\nTotal: {total}\nGrade: {grade}"
            )
            window.destroy()

        except ValueError:
            messagebox.showerror(
                "Error", "Please enter valid numeric marks!"
            )

    tk.Button(
        window,
        text="Save Performance",
        command=save_performance,
        bg="#1A5D3E",
        fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=25)