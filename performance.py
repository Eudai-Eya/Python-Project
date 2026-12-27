
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

from students import get_all_students

FILE_NAME = "performance.csv"


def record_performance(parent=None):

    window = tk.Toplevel(parent) if parent else tk.Toplevel()
    window.title("Academic Performance")
    window.geometry("500x600")
    window.resizable(False, False)
    window.configure(bg="#F0F4F8")

    tk.Label(
        window,
        text="ACADEMIC PERFORMANCE",
        font=("Arial", 18, "bold"),
        bg="#F0F4F8",
        fg="#1A365D"
    ).pack(pady=15)

    # Get registered students
    students = get_all_students()

    student_ids = [
        str(student.get("Student ID", "")).strip()
        for student in students
        if student.get("Student ID")
    ]

    if not student_ids:
        messagebox.showwarning(
            "No Students",
            "Please register a student first!"
        )
        window.destroy()
        return

    # Student ID selection
    tk.Label(
        window,
        text="Select Student ID",
        bg="#F0F4F8"
    ).pack()

    student_id_var = tk.StringVar()

    student_dropdown = ttk.Combobox(
        window,
        textvariable=student_id_var,
        values=student_ids,
        state="readonly",
        width=30
    )
    student_dropdown.pack(pady=5)
    student_dropdown.current(0)

    # Mark entry fields
    fields = [
        ("Assignment ( /10 )", 10),
        ("Quiz ( /10 )", 10),
        ("Midterm ( /30 )", 30),
        ("Final Exam ( /50 )", 50)
    ]

    entries = {}

    for field_name, maximum in fields:
        tk.Label(
            window,
            text=field_name,
            bg="#F0F4F8"
        ).pack(pady=(8, 0))

        entry = tk.Entry(window, width=32)
        entry.pack(pady=4)

        entries[field_name] = entry

    def save_performance():

        student_id = student_id_var.get().strip()

        if not student_id:
            messagebox.showwarning(
                "Warning",
                "Please select a student!"
            )
            return

        try:
            assignment = float(entries["Assignment ( /10 )"].get())
            quiz = float(entries["Quiz ( /10 )"].get())
            midterm = float(entries["Midterm ( /30 )"].get())
            final_exam = float(entries["Final Exam ( /50 )"].get())

            if not (
                0 <= assignment <= 10
                and 0 <= quiz <= 10
                and 0 <= midterm <= 30
                and 0 <= final_exam <= 50
            ):
                messagebox.showerror(
                    "Invalid Marks",
                    "Enter marks within the allowed ranges!"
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

            file_exists = (
                os.path.exists(FILE_NAME)
                and os.path.getsize(FILE_NAME) > 0
            )

            with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow([
                        "Student ID",
                        "Assignment",
                        "Quiz",
                        "Midterm",
                        "Final Exam",
                        "Total",
                        "Grade"
                    ])

                writer.writerow([
                    student_id,
                    assignment,
                    quiz,
                    midterm,
                    final_exam,
                    total,
                    grade
                ])

            messagebox.showinfo(
                "Success",
                f"Performance saved successfully!\n\n"
                f"Student ID: {student_id}\n"
                f"Total: {total}/100\n"
                f"Grade: {grade}"
            )

            window.destroy()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numbers for all marks!"
            )

    tk.Button(
        window,
        text="Save Performance",
        command=save_performance,
        bg="#1A365D",
        fg="white",
        font=("Arial", 12, "bold"),
        width=22
    ).pack(pady=25)

    