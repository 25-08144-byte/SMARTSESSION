import tkinter as tk
from tkinter import messagebox
import json
import tkinter.ttk as ttk

DATA_FILE = "study_records.json"


# ---------- JSON ----------
def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ---------- MODERN STYLE ----------
BG = "#06003e"
CARD = "#ffffff"
PRIMARY = "#0d007e"
ACCENT = "#006505"
TEXT = "#000000"
MUTED = "#525860"

FONT_TITLE = ("Segoe UI", 50, "bold")
FONT = ("Segoe UI", 11)
FONT_BIG = ("Segoe UI", 60, "bold")


class FlowApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Study Analyzer")
        self.root.geometry("900x600")
        self.root.configure(bg=BG)

        self.user = ""
        self.subject = ""
        self.time = 0
        self.original_time = 0
        self.running = False

        self.container = tk.Frame(root, bg=BG)
        self.container.pack(fill="both", expand=True)

        self.show_welcome()

    # ---------- CLEAR ----------
    def clear(self):
        for w in self.container.winfo_children():
            w.destroy()

    # ---------- HEADER ----------
    def header(self, title):

        frame = tk.Frame(
            self.container,
            bg=CARD,
            height=50
        )

        frame.pack(fill="x")

        frame.pack_propagate(False)

        tk.Label(
            frame,
            text=title,
            fg=TEXT,
            bg=CARD,
            font=("Segoe UI", 15, "bold")
        ).pack(side="left", padx=20)

        tk.Button(
            frame,
            text="Home",
            bg=PRIMARY,
            fg="white",
            relief="raised",
            font=("Segoe UI", 8, "bold"),
            command=self.show_menu
        ).pack(side="right", padx=20, pady=10, ipadx=10, ipady=10)

    # ---------- CARD ----------
    def card(self):
        frame = tk.Frame(self.container, bg=CARD)
        frame.pack(fill="both", expand=True, pady=45)
        return frame

    # ---------- EVALUATION ----------
    def evaluate(self, time, focus, difficulty):

        if time == 25:
            t_score = 1
        elif time == 45:
            t_score = 2
        elif time == 60:
            t_score = 3
        else:
            t_score = 1

        score = (t_score * 2) + int(focus) * 2 - int(difficulty)

        if score >= 10:
            return "Excellent", score
        elif score >= 7:
            return "Good", score
        elif score >= 4:
            return "Average", score
        else:
            return "Needs Improvement", score

    # ---------- WELCOME ----------
    def show_welcome(self):
        self.clear()

        card = self.card()

        tk.Label(
            card,
            text="SmartSession",
            bg=CARD,
            fg=TEXT,
            font=FONT_TITLE
        ).pack(pady=(120, 35))

        tk.Label(
            card,
            text="Enter your name",
            bg=CARD,
            fg=MUTED,
            font=FONT
        ).pack()

        entry_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        entry_frame.pack(pady=10)

        self.name_entry = tk.Entry(
            entry_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.name_entry.pack(ipadx=40, ipady=10)

        tk.Button(
            card,
            text="START",
            bg=PRIMARY,
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="raised",
            command=self.enter_app
        ).pack(pady=20, ipadx=15, ipady=8)

    def enter_app(self):
        self.user = self.name_entry.get()
        self.show_menu()

    # ---------- MENU ----------
    def show_menu(self):
        self.clear()
        self.header("Main Menu")

        card = self.card()

        tk.Label(
            card,
            text=f"Hello, {self.user}!",
            bg=CARD,
            fg="#0b006e",
            font=("Segoe UI", 30, "bold")
        ).pack(pady=30)

        self.menu_btn(card, "Start a Session", self.start_session)
        self.menu_btn(card, "Add Session", self.add_session)
        self.menu_btn(card, "Pomodoro Timer", lambda: self.run_timer(25))
        self.menu_btn(card, "View Records", self.view_records)

    def menu_btn(self, parent, text, cmd):
        tk.Button(
            parent,
            text=text,
            bg=PRIMARY,
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="raised",
            command=cmd
        ).pack(
            pady=15,
            ipadx=10,
            ipady=12,
            fill="x",
            padx=400
        )

    # ---------- MODERN TOGGLE BUTTON ----------
    def create_time_selector(self, parent):

        self.time_var = tk.IntVar(value=25)
        self.time_buttons = []

        time_frame = tk.Frame(parent, bg=CARD)
        time_frame.pack(pady=10)

        for t in [25, 45, 60]:

            btn = tk.Button(
                time_frame,
                text=f"{t} mins",
                bg="#e2e8f0",
                fg=TEXT,
                activebackground=PRIMARY,
                activeforeground="white",
                relief="raised",
                bd=0,
                width=10,
                font=("Segoe UI", 10, "bold"),
                cursor="hand2",
                command=lambda v=t: self.select_time(v)
            )

            btn.pack(side="left", padx=10, ipady=5)

            self.time_buttons.append((btn, t))

        self.select_time(25)

    def select_time(self, value):

        self.time_var.set(value)

        for btn, t in self.time_buttons:

            if t == value:
                btn.config(
                    bg=PRIMARY,
                    fg="white"
                )
            else:
                btn.config(
                    bg="#e2e8f0",
                    fg=TEXT
                )

    # ---------- ADD SESSION ----------
    def add_session(self):

        self.clear()
        self.header("Add Session")

        card = self.card()

        tk.Label(
            card,
            text="Subject",
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 11, "bold")
        ).pack(pady=(40, 5))

        entry_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        entry_frame.pack()

        self.subject_entry = tk.Entry(
            entry_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.subject_entry.pack(ipadx=50, ipady=10)

        tk.Label(
            card,
            text="Select Time",
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 11, "bold")
        ).pack(pady=(25, 5))

        self.create_time_selector(card)

        tk.Label(
            card,
            text="Focus (1-5)",
            bg=CARD,
            fg=TEXT
        ).pack(pady=(25, 5))

        focus_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        focus_frame.pack()

        self.focus = tk.Entry(
            focus_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.focus.pack(ipadx=30, ipady=10)

        tk.Label(
            card,
            text="Difficulty (1-5)",
            bg=CARD,
            fg=TEXT
        ).pack(pady=(20, 5))

        diff_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        diff_frame.pack()

        self.diff = tk.Entry(
            diff_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.diff.pack(ipadx=30, ipady=10)

        tk.Button(
            card,
            text="Analyze",
            bg=PRIMARY,
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="raised",
            command=self.save_manual_session
        ).pack(pady=30, ipadx=15, ipady=5)

    # ---------- SAVE SESSION ----------
    def save_manual_session(self):

        self.subject = self.subject_entry.get()
        self.original_time = self.time_var.get()

        focus = int(self.focus.get())
        diff = int(self.diff.get())

        evaluation, score = self.evaluate(
            self.original_time,
            focus,
            diff
        )

        data = load_data()

        data.append({
            "subject": self.subject,
            "time": self.original_time,
            "focus": focus,
            "difficulty": diff,
            "result": evaluation,
            "score": score
        })

        save_data(data)

        self.show_result(
            focus,
            diff,
            evaluation
        )

    # ---------- RESULT ----------
    def show_result(self, focus, diff, evaluation):

        self.clear()
        self.header("Result")

        card = self.card()

        tk.Label(
            card,
            text="Session Saved",
            bg=CARD,
            fg=ACCENT,
            font=FONT_TITLE
        ).pack(pady=(50, 5))

        details = [
            f"Subject: {self.subject}",
            f"Time: {self.original_time} mins",
            f"Focus: {focus}",
            f"Difficulty: {diff}"
        ]

        for item in details:
            tk.Label(
                card,
                text=item,
                bg=CARD,
                fg=TEXT,
                font=FONT
            ).pack(pady=5)

        tk.Label(
            card,
            text=f"Result: {evaluation}",
            bg=CARD,
            fg=ACCENT,
            font=("Segoe UI", 16, "bold")
        ).pack(pady=20)

        tk.Button(
            card,
            text="View Records",
            bg=PRIMARY,
            fg="white",
            relief="raised",
            command=self.view_records
        ).pack(ipadx=10, ipady=8)

    # ---------- TIMER ----------
    def start_session(self):

        self.clear()
        self.header("Start Session")

        card = self.card()

        tk.Label(
            card,
            text="Input Subject",
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 15, "bold")
        ).pack(pady=(80, 10))

        entry_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        entry_frame.pack()

        self.subject_entry = tk.Entry(
            entry_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.subject_entry.pack(ipadx=50, ipady=10)

        tk.Label(
            card,
            text="Choose Session Time",
            bg=CARD,
            fg=MUTED,
            font=FONT
        ).pack(pady=20)

        self.create_time_selector(card)

        tk.Button(
            card,
            text="Start Timer",
            bg=PRIMARY,
            fg="white",
            relief="raised",
            font=("Segoe UI", 11, "bold"),
            command=lambda: self.start_timer(self.time_var.get())
        ).pack(pady=30, ipadx=15, ipady=5)

    def start_timer(self, minutes):

        self.subject = self.subject_entry.get()

        self.time = minutes * 60
        self.original_time = minutes
        self.running = True

        self.show_timer()

    def run_timer(self, minutes):

        self.subject = "Pomodoro"

        self.time = minutes * 60
        self.original_time = minutes
        self.running = True

        self.show_timer()

    def show_timer(self):

        self.clear()
        self.header("Pomodoro Timer")

        card = self.card()

        self.timer_label = tk.Label(
            card,
            font=FONT_BIG,
            bg=CARD,
            fg=ACCENT
        )

        self.timer_label.pack(pady=100)

        self.pause_btn = tk.Button(
            card,
            text="Pause",
            bg="#ef4444",
            fg="white",
            relief="raised",
            font=("Segoe UI", 11, "bold"),
            command=self.toggle_timer
        )

        self.pause_btn.pack(ipadx=15, ipady=8)

        self.update_timer()

    def toggle_timer(self):

        self.running = not self.running

        self.pause_btn.config(
            text="Resume" if not self.running else "Pause"
        )

    def update_timer(self):

        mins = self.time // 60
        secs = self.time % 60

        self.timer_label.config(
            text=f"{mins:02}:{secs:02}"
        )

        if self.time > 0:

            if self.running:
                self.time -= 1

            self.root.after(1000, self.update_timer)

        else:
            messagebox.showinfo("Done", "Take a break!")
            self.performance()

    # ---------- PERFORMANCE ----------
    # ---------- PERFORMANCE ----------
    def performance(self):
        self.clear()
        self.header("Analyze Performance")

        card = self.card()

        tk.Label(card, text="Focus Level (1-5)",
                 bg=CARD, fg=TEXT).pack(pady=(50,5))
        focus_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        focus_frame.pack(pady=5)

        self.focus = tk.Entry(
            focus_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.focus.pack(ipadx=30, ipady=10)

        tk.Label(card, text="Difficulty (1-5)",
                 bg=CARD, fg=TEXT).pack()
        diff_frame = tk.Frame(card, bg="#cbd5e1", padx=2, pady=2)
        diff_frame.pack(pady=5)

        self.diff = tk.Entry(
            diff_frame,
            font=FONT,
            justify="center",
            bd=0,
            relief="raised"
        )

        self.diff.pack(ipadx=30, ipady=10)

        tk.Button(card, text="Save",
                  bg=PRIMARY, fg="white",
                  relief="flat",
                  command=self.results).pack(pady=10)

    #  RESULTS 
    def results(self):
        focus = int(self.focus.get())
        diff = int(self.diff.get())

        evaluation, score = self.evaluate(self.original_time, focus, diff)

        self.clear()
        self.header("Result")

        card = self.card()

        tk.Label(card, text="Session Saved",
                 bg=CARD, fg=ACCENT, font=FONT_TITLE).pack(pady=(50,5))

        tk.Label(card, text=f"Subject: {self.subject}", bg=CARD, fg=TEXT).pack()
        tk.Label(card, text=f"Time: {self.original_time} mins", bg=CARD, fg=TEXT).pack()
        tk.Label(card, text=f"Focus: {focus}", bg=CARD, fg=TEXT).pack()
        tk.Label(card, text=f"Difficulty: {diff}", bg=CARD, fg=TEXT).pack()

        tk.Label(card, text=f"Result: {evaluation}",
                 bg=CARD, fg=ACCENT, font=("Segoe UI", 14, "bold")).pack(pady=10)

        data = load_data()
        data.append({
            "subject": self.subject,
            "time": self.original_time,
            "focus": focus,
            "difficulty": diff,
            "result": evaluation,
            "score": score
        })
        save_data(data)

        tk.Button(card, text="View Records",
                  bg=PRIMARY, fg="white",
                  relief="flat",
                  command=self.view_records).pack(pady=10)

    # ---------- RECORDS ----------
    def view_records(self):

        self.clear()
        self.header("Recorded Sessions")

        card = self.card()

        data = load_data()

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Custom.Treeview",
            background="white",
            foreground="black",
            fieldbackground="white",
            rowheight=35,
            borderwidth=1,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Custom.Treeview.Heading",
            background=PRIMARY,
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

        columns = (
            "Subject",
            "Time",
            "Focus",
            "Difficulty",
            "Result"
        )

        table_frame = tk.Frame(card, bg="black", bd=2)
        table_frame.pack(fill="both", expand=True, pady=20, padx=20)

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Custom.Treeview"
        )

        table.pack(side="left", fill="both", expand=True)

        for col in columns:

            table.heading(col, text=col)

            table.column(
                col,
                anchor="center",
                width=120
            )

        for i, r in enumerate(data):

            table.insert(
                "",
                "end",
                iid=i,
                values=(
                    r.get("subject", ""),
                    f"{r.get('time', 0)} mins",
                    r.get("focus", ""),
                    r.get("difficulty", ""),
                    r.get("result", "")
                )
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview
        )

        table.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        tk.Button(
            card,
            text="Delete Selected",
            bg="#ef4444",
            fg="white",
            relief="raised",
            font=("Segoe UI", 10, "bold"),
            command=lambda: self.delete_record(table)
        ).pack(pady=10, ipadx=10, ipady=8)

    # ---------- DELETE ----------
    def delete_record(self, table):

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a record to delete"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete selected record?"
        )

        if not confirm:
            return

        data = load_data()

        for item in reversed(selected):

            index = int(item)

            if index < len(data):
                data.pop(index)

        save_data(data)

        messagebox.showinfo(
            "Deleted",
            "Record deleted successfully"
        )

        self.view_records()


# ---------- RUN ----------
root = tk.Tk()
app = FlowApp(root)
root.mainloop()