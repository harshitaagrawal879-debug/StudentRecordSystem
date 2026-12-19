"""
Student Record Management System
GNIOT | Innovation & Design Thinking Lab (AID 151)

A single-computer desktop prototype built with Python Tkinter and SQLite.
Run: python student_record_system.py
The SQLite database (students.db) is created automatically beside this file.
"""

import csv
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


class StudentRecordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Management System | GNIOT")
        self.root.geometry("1120x720")
        self.root.minsize(940, 620)
        self.root.configure(bg="#f3f6fb")
        self.selected_id = None

        self.setup_style()
        self.create_database()
        self.build_ui()
        self.load_records()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="white", foreground="#1e293b",
                        rowheight=29, fieldbackground="white", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background="#e8eef8", foreground="#173b70",
                        font=("Segoe UI", 10, "bold"), padding=8)
        style.map("Treeview", background=[("selected", "#dbeafe")],
                  foreground=[("selected", "#173b70")])
        style.configure("TButton", font=("Segoe UI", 10), padding=7)
        style.configure("TCombobox", padding=5)

    def create_database(self):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    roll_no TEXT NOT NULL UNIQUE,
                    full_name TEXT NOT NULL,
                    department TEXT NOT NULL,
                    year TEXT NOT NULL,
                    email TEXT,
                    phone TEXT,
                    address TEXT
                )
            """)

    def build_ui(self):
        header = tk.Frame(self.root, bg="#173b70", height=92)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="GNIOT  |  STUDENT RECORD MANAGEMENT",
                 bg="#173b70", fg="white", font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=24, pady=(17, 2))
        tk.Label(header, text="A simple desktop system for organised student information",
                 bg="#173b70", fg="#dbeafe", font=("Segoe UI", 10)).pack(anchor="w", padx=25)

        body = tk.Frame(self.root, bg="#f3f6fb")
        body.pack(fill="both", expand=True, padx=20, pady=18)

        form_card = tk.Frame(body, bg="white", highlightbackground="#d9e2ef", highlightthickness=1)
        form_card.pack(side="left", fill="y", padx=(0, 15))
        tk.Label(form_card, text="Student Details", bg="white", fg="#173b70",
                 font=("Segoe UI", 15, "bold")).pack(anchor="w", padx=18, pady=(16, 10))

        self.vars = {key: tk.StringVar() for key in
                     ["roll_no", "full_name", "department", "year", "email", "phone", "address"]}
        fields = [
            ("Roll Number *", "roll_no"),
            ("Full Name *", "full_name"),
            ("Department *", "department"),
            ("Academic Year *", "year"),
            ("Email", "email"),
            ("Phone", "phone"),
            ("Address", "address"),
        ]
        for label, key in fields:
            tk.Label(form_card, text=label, bg="white", fg="#334155",
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=18, pady=(7, 2))
            if key == "department":
                widget = ttk.Combobox(form_card, textvariable=self.vars[key],
                                      values=["CSE", "CSE (AI & ML)", "IT", "ECE", "ME", "Civil", "Other"],
                                      state="normal", width=27)
            elif key == "year":
                widget = ttk.Combobox(form_card, textvariable=self.vars[key],
                                      values=["1st Year", "2nd Year", "3rd Year", "4th Year"],
                                      state="readonly", width=27)
            else:
                widget = ttk.Entry(form_card, textvariable=self.vars[key], width=30)
            widget.pack(padx=18, pady=(0, 3), ipady=4)

        buttons = tk.Frame(form_card, bg="white")
        buttons.pack(fill="x", padx=14, pady=16)
        ttk.Button(buttons, text="Add Record", command=self.add_record).pack(fill="x", pady=3)
        ttk.Button(buttons, text="Update Selected", command=self.update_record).pack(fill="x", pady=3)
        ttk.Button(buttons, text="Delete Selected", command=self.delete_record).pack(fill="x", pady=3)
        ttk.Button(buttons, text="Clear Form", command=self.clear_form).pack(fill="x", pady=3)

        records = tk.Frame(body, bg="white", highlightbackground="#d9e2ef", highlightthickness=1)
        records.pack(side="left", fill="both", expand=True)
        top = tk.Frame(records, bg="white")
        top.pack(fill="x", padx=16, pady=(16, 10))
        tk.Label(top, text="Student Records", bg="white", fg="#173b70",
                 font=("Segoe UI", 15, "bold")).pack(side="left")

        search_bar = tk.Frame(records, bg="white")
        search_bar.pack(fill="x", padx=16, pady=(0, 10))
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_bar, textvariable=self.search_var)
        search_entry.pack(side="left", fill="x", expand=True, ipady=5)
        search_entry.insert(0, "")
        ttk.Button(search_bar, text="Search", command=self.search_records).pack(side="left", padx=6)
        ttk.Button(search_bar, text="Show All", command=self.load_records).pack(side="left")

        columns = ("roll_no", "full_name", "department", "year", "email", "phone")
        self.tree = ttk.Treeview(records, columns=columns, show="headings")
        headings = {"roll_no": "Roll No.", "full_name": "Student Name",
                    "department": "Department", "year": "Year",
                    "email": "Email", "phone": "Phone"}
        widths = {"roll_no": 95, "full_name": 155, "department": 125,
                  "year": 85, "email": 175, "phone": 105}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], minwidth=70, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        footer = tk.Frame(records, bg="white")
        footer.pack(fill="x", padx=16, pady=(0, 15))
        self.count_label = tk.Label(footer, text="Total records: 0", bg="white",
                                    fg="#64748b", font=("Segoe UI", 9))
        self.count_label.pack(side="left")
        ttk.Button(footer, text="Export CSV", command=self.export_csv).pack(side="right")

        tk.Label(self.root, text="Local prototype • Python Tkinter + SQLite • Keep a backup of students.db",
                 bg="#f3f6fb", fg="#64748b", font=("Segoe UI", 9)).pack(pady=(0, 8))

    def form_data(self):
        return {key: value.get().strip() for key, value in self.vars.items()}

    def validate(self, data):
        required = ["roll_no", "full_name", "department", "year"]
        if any(not data[key] for key in required):
            messagebox.showwarning("Missing information", "Please complete all fields marked with *.")
            return False
        if data["email"] and "@" not in data["email"]:
            messagebox.showwarning("Invalid email", "Enter a valid email address or leave it blank.")
            return False
        if data["phone"] and not data["phone"].replace("+", "").replace("-", "").replace(" ", "").isdigit():
            messagebox.showwarning("Invalid phone", "Phone should contain digits (spaces, + and - are allowed).")
            return False
        return True

    def add_record(self):
        data = self.form_data()
        if not self.validate(data):
            return
        try:
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute("""INSERT INTO students
                    (roll_no, full_name, department, year, email, phone, address)
                    VALUES (?, ?, ?, ?, ?, ?, ?)""", tuple(data.values()))
            messagebox.showinfo("Saved", "Student record added successfully.")
            self.clear_form()
            self.load_records()
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate roll number", "This roll number already exists.")

    def update_record(self):
        if self.selected_id is None:
            messagebox.showwarning("Select a record", "Choose a row from the table first.")
            return
        data = self.form_data()
        if not self.validate(data):
            return
        try:
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute("""UPDATE students SET roll_no=?, full_name=?, department=?,
                    year=?, email=?, phone=?, address=? WHERE id=?""",
                    (*data.values(), self.selected_id))
            messagebox.showinfo("Updated", "Student record updated successfully.")
            self.clear_form()
            self.load_records()
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate roll number", "Another record already uses this roll number.")

    def delete_record(self):
        if self.selected_id is None:
            messagebox.showwarning("Select a record", "Choose a row from the table first.")
            return
        if messagebox.askyesno("Confirm deletion", "Delete the selected student record?"):
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute("DELETE FROM students WHERE id=?", (self.selected_id,))
            self.clear_form()
            self.load_records()

    def load_records(self):
        self.show_rows()
        self.search_var.set("")

    def search_records(self):
        term = self.search_var.get().strip()
        self.show_rows(term)

    def show_rows(self, term=""):
        for item in self.tree.get_children():
            self.tree.delete(item)
        with sqlite3.connect(DB_PATH) as conn:
            if term:
                pattern = f"%{term}%"
                rows = conn.execute("""SELECT id, roll_no, full_name, department, year, email, phone
                    FROM students WHERE roll_no LIKE ? OR full_name LIKE ? OR department LIKE ?
                    ORDER BY full_name""", (pattern, pattern, pattern)).fetchall()
            else:
                rows = conn.execute("""SELECT id, roll_no, full_name, department, year, email, phone
                    FROM students ORDER BY full_name""").fetchall()
        for row in rows:
            self.tree.insert("", "end", iid=str(row[0]), values=row[1:])
        self.count_label.config(text=f"Displayed records: {len(rows)}")

    def on_select(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            return
        self.selected_id = int(selected[0])
        with sqlite3.connect(DB_PATH) as conn:
            row = conn.execute("""SELECT roll_no, full_name, department, year, email, phone, address
                FROM students WHERE id=?""", (self.selected_id,)).fetchone()
        if row:
            for key, value in zip(self.vars, row):
                self.vars[key].set(value or "")

    def clear_form(self):
        self.selected_id = None
        for var in self.vars.values():
            var.set("")
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")], initialfile="student_records.csv")
        if not path:
            return
        with sqlite3.connect(DB_PATH) as conn:
            rows = conn.execute("""SELECT roll_no, full_name, department, year, email, phone, address
                FROM students ORDER BY full_name""").fetchall()
        with open(path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll Number", "Full Name", "Department", "Academic Year",
                             "Email", "Phone", "Address"])
            writer.writerows(rows)
        messagebox.showinfo("Export complete", f"Records exported to:\n{path}")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentRecordApp(root)
    root.mainloop()
