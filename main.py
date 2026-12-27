
import tkinter as tk
import csv
import os
from tkinter import ttk, messagebox

from students import get_all_students, add_student as save_student_data
from performance import record_performance


ATTENDANCE_FILE = "data/attendance.csv"

os.makedirs("data", exist_ok=True)


# ---------------- ADD STUDENT ----------------

def add_student():
    student_window = tk.Toplevel(root)
    student_window.title("Add Student")
    student_window.geometry("400x500")

    tk.Label(
        student_window,
        text="ADD NEW STUDENT",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    fields = [
        "Student ID",
        "Full Name",
        "Age",
        "Sex",
        "Department",
        "Year"
    ]

    entries = {}

    for field in fields:
        tk.Label(student_window, text=field).pack()
        entry = tk.Entry(student_window)
        entry.pack(pady=5)
        entries[field] = entry

    def save_student():
        student = {
            field: entries[field].get().strip()
            for field in fields
        }

        if any(not value for value in student.values()):
            messagebox.showwarning(
                "Warning",
                "Please fill in all fields!"
            )
            return

        try:
            student["Age"] = int(student["Age"])

            # Age must be between 15 and 100
            if student["Age"] < 15 or student["Age"] > 100:
                messagebox.showwarning(
                    "Warning",
                    "Age must be between 15 and 100!"
                )
                return

            # Sex must be M, m, F, or f
            if student["Sex"] not in ["M", "m", "F", "f"]:
                messagebox.showwarning(
                    "Warning",
                    "Sex must be M, m, F, or f!"
                )
                return

            save_student_data(student)

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            student_window.destroy()

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    tk.Button(
        student_window,
        text="Save Student",
        command=save_student
    ).pack(pady=20)


# ---------------- VIEW STUDENTS ----------------

def view_students():
    students = get_all_students()

    window = tk.Toplevel(root)
    window.title("View Students")
    window.geometry("850x500")

    columns = (
        "Student ID",
        "Full Name",
        "Age",
        "Sex",
        "Department",
        "Year"
    )

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=130)

    for student in students:
        table.insert(
            "",
            "end",
            values=tuple(student.get(col, "") for col in columns)
        )

    table.pack(fill="both", expand=True, padx=10, pady=10)

    if not students:
        messagebox.showinfo(
            "Information",
            "No students registered yet."
        )


# ---------------- RECORD ATTENDANCE ----------------

def record_attendance():
    window = tk.Toplevel(root)
    window.title("Record Attendance")
    window.geometry("400x400")

    tk.Label(
        window,
        text="RECORD ATTENDANCE",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    tk.Label(window, text="Student ID").pack()
    student_id_entry = tk.Entry(window)
    student_id_entry.pack(pady=5)

    tk.Label(window, text="Date (DD/MM/YYYY)").pack()
    date_entry = tk.Entry(window)
    date_entry.pack(pady=5)

    tk.Label(window, text="Status").pack()

    status = tk.StringVar(value="Present")

    ttk.Combobox(
        window,
        textvariable=status,
        values=["Present", "Absent"],
        state="readonly"
    ).pack(pady=5)

    def save_attendance():
        student_id = student_id_entry.get().strip()
        date = date_entry.get().strip()

        if not student_id or not date:
            messagebox.showwarning(
                "Warning",
                "Please fill in all fields!"
            )
            return

        students = get_all_students()

        found = any(
            student.get("Student ID") == student_id
            for student in students
        )

        if not found:
            messagebox.showerror(
                "Error",
                "Student ID not found!"
            )
            return

        record = {
            "Student ID": student_id,
            "Date": date,
            "Status": status.get()
        }

        try:
            file_exists = os.path.exists(ATTENDANCE_FILE)

            with open(
                ATTENDANCE_FILE,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=["Student ID", "Date", "Status"]
                )

                if not file_exists or os.path.getsize(ATTENDANCE_FILE) == 0:
                    writer.writeheader()

                writer.writerow(record)

            messagebox.showinfo(
                "Success",
                "Attendance recorded successfully!"
            )

            window.destroy()

        except OSError as error:
            messagebox.showerror("File Error", str(error))

    tk.Button(
        window,
        text="Save Attendance",
        command=save_attendance
    ).pack(pady=20)


# ---------------- VIEW ATTENDANCE ----------------

def view_attendance():
    window = tk.Toplevel(root)
    window.title("View Attendance")
    window.geometry("700x450")

    columns = ("Student ID", "Date", "Status")

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=180)

    try:
        if os.path.exists(ATTENDANCE_FILE):
            with open(
                ATTENDANCE_FILE,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                for record in reader:
                    table.insert(
                        "",
                        "end",
                        values=(
                            record.get("Student ID", ""),
                            record.get("Date", ""),
                            record.get("Status", "")
                        )
                    )

    except OSError as error:
        messagebox.showerror("File Error", str(error))

    table.pack(fill="both", expand=True, padx=10, pady=10)


# ---------------- ACADEMIC PERFORMANCE ----------------

def academic_performance():
    record_performance(root)


# ---------------- GENERATE REPORTS ----------------

def generate_reports():
    students = get_all_students()

    present = 0
    absent = 0

    try:
        if os.path.exists(ATTENDANCE_FILE):
            with open(
                ATTENDANCE_FILE,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                for record in reader:
                    if record.get("Status") == "Present":
                        present += 1
                    elif record.get("Status") == "Absent":
                        absent += 1

        messagebox.showinfo(
            "System Report",
            f"Total Students: {len(students)}\n"
            f"Present Records: {present}\n"
            f"Absent Records: {absent}"
        )

    except OSError as error:
        messagebox.showerror("File Error", str(error))


# ---------------- MAIN DASHBOARD ----------------

root = tk.Tk()

root.title("Student Attendance and Academic Performance System")
root.geometry("1000x650")
root.configure(bg="#F0F4F8")

title = tk.Label(
    root,
    text="STUDENT ATTENDANCE AND ACADEMIC PERFORMANCE SYSTEM",
    font=("Arial", 18, "bold"),
    bg="#F0F4F8",
    fg="#1A365D"
)
title.pack(pady=30)

welcome = tk.Label(
    root,
    text="Welcome to Student Management System",
    font=("Arial", 14),
    bg="#F0F4F8"
)
welcome.pack(pady=10)

dashboard = tk.Frame(root, bg="#F0F4F8")
dashboard.pack(pady=20)

tk.Button(
    dashboard,
    text="Add Student",
    width=25,
    command=add_student
).pack(pady=5)

tk.Button(
    dashboard,
    text="View Students",
    width=25,
    command=view_students
).pack(pady=5)

tk.Button(
    dashboard,
    text="Record Attendance",
    width=25,
    command=record_attendance
).pack(pady=5)

tk.Button(
    dashboard,
    text="View Attendance",
    width=25,
    command=view_attendance
).pack(pady=5)

tk.Button(
    dashboard,
    text="Academic Performance",
    width=25,
    command=academic_performance
).pack(pady=5)

tk.Button(
    dashboard,
    text="Generate Reports",
    width=25,
    command=generate_reports
).pack(pady=5)

tk.Button(
    dashboard,
    text="Exit",
    width=25,
    command=root.destroy
).pack(pady=5)

root.mainloop()
