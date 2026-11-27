from tkinter import *
from tkinter import ttk, messagebox
import os


class Student:
    def __init__(self, code, name, cw1, cw2, cw3, exam):
        self.code = str(code).strip()
        self.name = name.strip()
        self.cw1 = int(cw1)
        self.cw2 = int(cw2)
        self.cw3 = int(cw3)
        self.exam = int(exam)

    def total_coursework(self):
        return self.cw1 + self.cw2 + self.cw3

    def total_marks(self):
        return self.total_coursework() + self.exam

    def percentage(self):
        return round((self.total_marks() / 160) * 100, 2)

    def grade(self):
        pct = self.percentage()
        if pct >= 70:
            return "A"
        elif pct >= 60:
            return "B"
        elif pct >= 50:
            return "C"
        elif pct >= 40:
            return "D"
        else:
            return "F"

    def to_file_line(self):
        return f"{self.code},{self.name},{self.cw1},{self.cw2},{self.cw3},{self.exam}\n"


class StudentManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Manager")
        self.root.geometry("860x540")
        self.root.resizable(0, 0)
        self.root.config(bg="#2c3e50")
        

        folder = os.path.dirname(os.path.abspath(__file__))
        self.file_path = os.path.join(folder, "studentMarks.txt")
        self.students = []

        # Top header banner
        header = Frame(self.root, bg="#1a252f", height=55)
        header.pack(fill=X)
        Label(
            header,
            text="Student Management System",
            font=("Arial", 16, "bold"),
            bg="#1a252f",
            fg="#FFFFFF",
        ).pack(pady=12)

        self.container = Frame(self.root, bg="#2c3e50")
        self.container.pack(fill=BOTH, expand=True)

        self.welcome_frame = Frame(self.container, bg="#2c3e50")
        self.main_frame = Frame(self.container, bg="#2c3e50")

        self.load_students()
        self.setup_welcome_frame()
        self.setup_main_frame()

        self.welcome_frame.pack(fill = BOTH, expand=True)

    def load_students(self):
        self.students = []
        try:
            with open(self.file_path, "r", encoding="utf-8") as file_handler:
                lines = file_handler.readlines()

            for line in lines[1:]:
                clean_line = line.rstrip()
                if clean_line:
                    parts = clean_line.split(",")
                    if len(parts) == 6:
                        student = Student(
                            parts[0], parts[1], parts[2], parts[3], parts[4], parts[5]
                        )
                        self.students.append(student)
        except FileNotFoundError:
            messagebox.showerror(
                "File Error",
                "Could not find studentMarks.txt in the project directory.",
            )

    def save_students(self):
        with open(self.file_path, "w", encoding="utf-8") as file_handler:
            file_handler.write(f"{len(self.students)}\n")
            for student in self.students:
                file_handler.write(student.to_file_line())

    def setup_welcome_frame(self):
        Label(
            self.welcome_frame,
            text="Student Records & Grade Analysis",
            font=("Arial", 22, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(70, 15))

        Label(
            self.welcome_frame,
            text=f"{len(self.students)} student records loaded from studentMarks.txt",
            font=("Arial", 12),
            bg="#2c3e50",
            fg="#d9e2ec",
        ).pack(pady=(0, 35))

        Button(
            self.welcome_frame,
            text="Open Student Manager",
            font=("Arial", 13, "bold"),
            bg="#1a252f",
            fg="#FFFFFF",
            width=25,
            height=2,
            command=self.open_dashboard,
        ).pack(pady=10)

        Button(
            self.welcome_frame,
            text="Instructions",
            font=("Arial", 11),
            bg="#34495e",
            fg="#FFFFFF",
            width=18,
            command=self.show_instructions,
        ).pack(pady=10)

    def show_instructions(self):
        messagebox.showinfo(
            "Instructions",
            "Use the left menu to view all students, search individually, "
            "find the highest or lowest scorer, sort records, or add, "
            "update, and delete records saved in studentMarks.txt.",
        )

    def open_dashboard(self):
        self.welcome_frame.pack_forget()
        self.main_frame.pack(fill=BOTH, expand=True)
        self.view_all_records()

    def setup_main_frame(self):
        sidebar = Frame(self.main_frame, bg="#1a252f", width=220)
        sidebar.pack(side=LEFT, fill=Y)
        sidebar.pack_propagate(False)

        Label(
            sidebar,
            text="MENU OPTIONS",
            font=("Arial", 11, "bold"),
            bg="#1a252f",
            fg="#ffd166",
        ).pack(pady=(15, 10))

        Button(sidebar, text="1. View All Records", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.view_all_records).pack(pady=4, padx=10)
        Button(sidebar, text="2. Individual Record", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.view_individual_dialog).pack(pady=4, padx=10)
        Button(sidebar, text="3. Highest Total Score", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.show_highest_score).pack(pady=4, padx=10)
        Button(sidebar, text="4. Lowest Total Score", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.show_lowest_score).pack(pady=4, padx=10)
        Button(sidebar, text="5. Sort Records", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.sort_records_dialog).pack(pady=4, padx=10)
        Button(sidebar, text="6. Add Student", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.add_student_dialog).pack(pady=4, padx=10)
        Button(sidebar, text="7. Delete Student", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.delete_student_dialog).pack(pady=4, padx=10)
        Button(sidebar, text="8. Update Student", font=("Arial", 10, "bold"), bg="#34495e", fg="white", anchor=W, width=22, pady=6, command=self.update_student_dialog).pack(pady=4, padx=10)

        content = Frame(self.main_frame, bg="#2c3e50")
        content.pack(side=RIGHT, fill=BOTH, expand=True, padx=15, pady=15)

        self.view_title = Label(
            content,
            text="All Student Records",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        )
        self.view_title.pack(anchor=W, pady=(0, 8))

        table_frame = Frame(content, bg="#FFFFFF")
        table_frame.pack(fill=BOTH, expand=True)

        columns = ("code", "name", "coursework", "exam", "percentage", "grade")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=14)

        self.tree.heading("code", text="Student No.")
        self.tree.heading("name", text="Student Name")
        self.tree.heading("coursework", text="Coursework (/60)")
        self.tree.heading("exam", text="Exam (/100)")
        self.tree.heading("percentage", text="Overall %")
        self.tree.heading("grade", text="Grade")

        self.tree.column("code", width=85, anchor=CENTER)
        self.tree.column("name", width=165, anchor=W)
        self.tree.column("coursework", width=105, anchor=CENTER)
        self.tree.column("exam", width=85, anchor=CENTER)
        self.tree.column("percentage", width=85, anchor=CENTER)
        self.tree.column("grade", width=65, anchor=CENTER)

        scrollbar = Scrollbar(table_frame, orient=VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.summary_label = Label(
            content,
            text="",
            font=("Arial", 11, "bold"),
            bg="#1a252f",
            fg="#ffd166",
            pady=10,
            padx=12,
            anchor=W,
        )
        self.summary_label.pack(fill=X, pady=(10, 0))

    def populate_table(self, student_list, title_text, custom_summary=None):
        self.view_title.config(text=title_text)
        for row in self.tree.get_children():
            self.tree.delete(row)

        for s in student_list:
            self.tree.insert(
                "",
                END,
                values=(
                    s.code,
                    s.name,
                    s.total_coursework(),
                    s.exam,
                    f"{s.percentage():.2f}%",
                    s.grade(),
                ),
            )

        if custom_summary is not None:
            self.summary_label.config(text=custom_summary)
        elif student_list:
            avg_pct = sum(s.percentage() for s in student_list) / len(student_list)
            self.summary_label.config(
                text=f"Total Students: {len(student_list)}   |   Class Average Percentage: {avg_pct:.2f}%"
            )
        else:
            self.summary_label.config(text="Total Students: 0   |   Class Average Percentage: 0.00%")

    def view_all_records(self):
        self.populate_table(self.students, "All Student Records")

    def find_student(self, query):
        clean_query = query.strip().lower()
        for s in self.students:
            if s.code.lower() == clean_query or s.name.lower() == clean_query:
                return s
        for s in self.students:
            if clean_query in s.name.lower():
                return s
        return None

    def view_individual_dialog(self):
        win = Toplevel(self.root)
        win.title("Find Student")
        win.geometry("340x160")
        win.resizable(0, 0)
        win.config(bg="#2c3e50")

        Label(
            win,
            text="Enter Student Number or Name:",
            font=("Arial", 11, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(20, 8))

        search_entry = Entry(win, font=("Arial", 11), width=26)
        search_entry.pack(pady=5)
        search_entry.focus()

        def search():
            query = search_entry.get().strip()
            if not query:
                messagebox.showwarning("Input Required", "Please enter a name or student number.", parent=win)
                return
            student = self.find_student(query)
            if student:
                self.populate_table(
                    [student],
                    f"Individual Record: {student.name}",
                    f"Student: {student.name} ({student.code})   |   Total: {student.total_marks()}/160 ({student.percentage():.2f}%)   |   Grade: {student.grade()}",
                )
                win.destroy()
            else:
                messagebox.showerror("Not Found", "No matching student record found.", parent=win)

        search_entry.bind("<Return>", lambda event: search())
        Button(
            win,
            text="View Record",
            font=("Arial", 10, "bold"),
            bg="#1a252f",
            fg="#FFFFFF",
            width=16,
            command=search,
        ).pack(pady=12)

    def show_highest_score(self):
        if not self.students:
            messagebox.showinfo("No Data", "No student records available.")
            return
        top_student = max(self.students, key=lambda s: s.total_marks())
        self.populate_table(
            [top_student],
            "Highest Overall Score",
            f"Highest Scorer: {top_student.name} ({top_student.code})   |   Total: {top_student.total_marks()}/160 ({top_student.percentage():.2f}%)   |   Grade: {top_student.grade()}",
        )

    def show_lowest_score(self):
        if not self.students:
            messagebox.showinfo("No Data", "No student records available.")
            return
        low_student = min(self.students, key=lambda s: s.total_marks())
        self.populate_table(
            [low_student],
            "Lowest Overall Score",
            f"Lowest Scorer: {low_student.name} ({low_student.code})   |   Total: {low_student.total_marks()}/160 ({low_student.percentage():.2f}%)   |   Grade: {low_student.grade()}",
        )

    def sort_records_dialog(self):
        win = Toplevel(self.root)
        win.title("Sort Records")
        win.geometry("320x170")
        win.resizable(0, 0)
        win.config(bg="#2c3e50")

        Label(
            win,
            text="Sort Students by Overall Score:",
            font=("Arial", 11, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(20, 15))

        def apply_sort(descending):
            sorted_list = sorted(
                self.students, key=lambda s: s.total_marks(), reverse=descending
            )
            order_label = "Descending (Highest First)" if descending else "Ascending (Lowest First)"
            self.populate_table(sorted_list, f"Sorted Records - {order_label}")
            win.destroy()

        Button(
            win,
            text="Descending (Highest to Lowest)",
            font=("Arial", 10, "bold"),
            bg="#1a252f",
            fg="#FFFFFF",
            width=26,
            command=lambda: apply_sort(True),
        ).pack(pady=5)

        Button(
            win,
            text="Ascending (Lowest to Highest)",
            font=("Arial", 10, "bold"),
            bg="#34495e",
            fg="#FFFFFF",
            width=26,
            command=lambda: apply_sort(False),
        ).pack(pady=5)

    def validate_student_inputs(self, code, name, cw1, cw2, cw3, exam, parent_win, check_duplicate=True):
        if not code.isdigit() or not (1000 <= int(code) <= 9999):
            messagebox.showerror("Invalid Code", "Student number must be between 1000 and 9999.", parent=parent_win)
            return None
        if check_duplicate and any(s.code == code for s in self.students):
            messagebox.showerror("Duplicate Code", "A student with this number already exists.", parent=parent_win)
            return None
        if not name or "," in name:
            messagebox.showerror("Invalid Name", "Enter a valid student name without commas.", parent=parent_win)
            return None
        try:
            m1, m2, m3, ex = int(cw1), int(cw2), int(cw3), int(exam)
        except ValueError:
            messagebox.showerror("Invalid Marks", "All marks must be whole numbers.", parent=parent_win)
            return None

        if not (0 <= m1 <= 20 and 0 <= m2 <= 20 and 0 <= m3 <= 20):
            messagebox.showerror("Out of Range", "Each coursework mark must be between 0 and 20.", parent=parent_win)
            return None
        if not (0 <= ex <= 100):
            messagebox.showerror("Out of Range", "Exam Mark must be between 0 and 100.", parent=parent_win)
            return None

        return Student(code, name, m1, m2, m3, ex)

    def add_student_dialog(self):
        win = Toplevel(self.root)
        win.title("Add Student Record")
        win.geometry("360x310")
        win.resizable(0, 0)
        win.config(bg="#2c3e50")

        Label(win, text="Student Code (1000-9999):", font=("Arial", 10), bg="#2c3e50", fg="white").grid(row=0, column=0, padx=15, pady=7, sticky=W)
        code_entry = Entry(win, font=("Arial", 10), width=18)
        code_entry.grid(row=0, column=1, padx=10, pady=7)

        Label(win, text="Full Name:", font=("Arial", 10), bg="#2c3e50", fg="white").grid(row=1, column=0, padx=15, pady=7, sticky=W)
        name_entry = Entry(win, font=("Arial", 10), width=18)
        name_entry.grid(row=1, column=1, padx=10, pady=7)

        Label(win, text="Coursework 1 (0-20):", font=("Arial", 10), bg="#2c3e50", fg="white").grid(row=2, column=0, padx=15, pady=7, sticky=W)
        cw1_entry = Entry(win, font=("Arial", 10), width=18)
        cw1_entry.grid(row=2, column=1, padx=10, pady=7)

        Label(win, text="Coursework 2 (0-20):", font=("Arial", 10), bg="#2c3e50", fg="white").grid(row=3, column=0, padx=15, pady=7, sticky=W)
        cw2_entry = Entry(win, font=("Arial", 10), width=18)
        cw2_entry.grid(row=3, column=1, padx=10, pady=7)

        Label(win, text="Coursework 3 (0-20):", font=("Arial", 10), bg="#2c3e50", fg="white").grid(row=4, column=0, padx=15, pady=7, sticky=W)
        cw3_entry = Entry(win, font=("Arial", 10), width=18)
        cw3_entry.grid(row=4, column=1, padx=10, pady=7)

        Label(win, text="Exam Mark (0-100):", font=("Arial", 10), bg="#2c3e50", fg="white").grid(row=5, column=0, padx=15, pady=7, sticky=W)
        exam_entry = Entry(win, font=("Arial", 10), width=18)
        exam_entry.grid(row=5, column=1, padx=10, pady=7)

        def save_new():
            student = self.validate_student_inputs(
                code_entry.get().strip(),
                name_entry.get().strip(),
                cw1_entry.get().strip(),
                cw2_entry.get().strip(),
                cw3_entry.get().strip(),
                exam_entry.get().strip(),
                win,
                check_duplicate=True,
            )
            if student:
                self.students.append(student)
                self.save_students()
                self.view_all_records()
                messagebox.showinfo("Success", f"Added {student.name} to studentMarks.txt.")
                win.destroy()

        Button(
            win,
            text="Save Student",
            font=("Arial", 10, "bold"),
            bg="#1a252f",
            fg="#FFFFFF",
            width=18,
            command=save_new,
        ).grid(row=6, column=0, columnspan=2, pady=15)

    def delete_student_dialog(self):
        win = Toplevel(self.root)
        win.title("Delete Student Record")
        win.geometry("340x160")
        win.resizable(0, 0)
        win.config(bg="#2c3e50")

        Label(
            win,
            text="Enter Student Number or Name to Delete:",
            font=("Arial", 10, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(20, 8))

        del_entry = Entry(win, font=("Arial", 11), width=26)
        del_entry.pack(pady=5)
        del_entry.focus()

        def delete_record():
            query = del_entry.get().strip()
            student = self.find_student(query)
            if not student:
                messagebox.showerror("Not Found", "No matching student record found.", parent=win)
                return

            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete {student.name} ({student.code})?",
                parent=win,
            )
            if confirm:
                self.students.remove(student)
                self.save_students()
                self.view_all_records()
                messagebox.showinfo("Deleted", f"Removed {student.name} from studentMarks.txt.")
                win.destroy()

        Button(
            win,
            text="Delete Record",
            font=("Arial", 10, "bold"),
            bg="#8d2b2b",
            fg="#FFFFFF",
            width=16,
            command=delete_record,
        ).pack(pady=12)

    def update_student_dialog(self):
        win = Toplevel(self.root)
        win.title("Update Student Record")
        win.geometry("360x260")
        win.resizable(0, 0)
        win.config(bg="#2c3e50")

        Label(
            win,
            text="1. Enter Student Number or Name:",
            font=("Arial", 10, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(15, 4))

        student_entry = Entry(win, font=("Arial", 10), width=26)
        student_entry.pack(pady=3)
        student_entry.focus()

        Label(
            win,
            text="2. Select Field to Update:",
            font=("Arial", 10, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(10, 4))

        field_var = StringVar(value="Exam Mark")
        options = ["Student Name", "Coursework 1", "Coursework 2", "Coursework 3", "Exam Mark"]
        OptionMenu(win, field_var, *options).pack(pady=3)

        Label(
            win,
            text="3. Enter New Value:",
            font=("Arial", 10, "bold"),
            bg="#2c3e50",
            fg="#FFFFFF",
        ).pack(pady=(10, 4))

        new_val_entry = Entry(win, font=("Arial", 10), width=26)
        new_val_entry.pack(pady=3)

        def apply_update():
            student = self.find_student(student_entry.get().strip())
            if not student:
                messagebox.showerror("Not found", "No matching student record found.", parent=win)
                return

            field = field_var.get()
            new_val = new_val_entry.get().strip()

            name = new_val if field == "Student Name" else student.name
            cw1 = new_val if field == "Coursework 1" else student.cw1
            cw2 = new_val if field == "Coursework 2" else student.cw2
            cw3 = new_val if field == "Coursework 3" else student.cw3
            exam = new_val if field == "Exam Mark" else student.exam

            updated = self.validate_student_inputs(
                student.code, name, cw1, cw2, cw3, exam, win, check_duplicate=False
            )
            if updated:
                index = self.students.index(student)
                self.students[index] = updated
                self.save_students()
                self.view_all_records()
                messagebox.showinfo("Updated", f"Updated {updated.name}'s {field}.")
                win.destroy()

        Button(
            win,
            text="Update record",
            font=("Arial", 10, "bold"),
            bg="#1a252f",
            fg="#FFFFFF",
            width=18,
            command=apply_update,
        ).pack(pady=14)


if __name__ == "__main__":
    root = Tk()
    app = StudentManagerApp(root)
    root.mainloop()