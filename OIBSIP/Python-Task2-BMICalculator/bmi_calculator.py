import datetime
import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt

DB_PATH = "bmi_records.db"


def classify_bmi(val):
    if val < 18.5:
        return "Underweight", "orange"
    if val <= 24.9:
        return "Normal", "green"
    if val <= 29.9:
        return "Overweight", "darkorange"
    return "Obese", "red"


class SimpleBMIApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Simple BMI Calculator")
        self.window.geometry("560x465")
        self.last_calc = None
        self.init_db()
        self.make_widgets()
        self.refresh_users()

    def init_db(self):
        try:
            with sqlite3.connect(DB_PATH) as db:
                db.execute(
                    """
                    CREATE TABLE IF NOT EXISTS bmi_logs (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        person TEXT NOT NULL,
                        weight REAL NOT NULL,
                        height REAL NOT NULL,
                        bmi REAL NOT NULL,
                        category TEXT NOT NULL,
                        logged_on TEXT NOT NULL
                    )
                    """
                )
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Couldn't set up database: {e}")

    def make_widgets(self):
        frame = ttk.Frame(self.window, padding=14)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Person Name:").grid(row=0, column=0, sticky="w", pady=5)
        self.person_var = tk.StringVar()
        self.person_combo = ttk.Combobox(frame, textvariable=self.person_var, width=25)
        self.person_combo.grid(row=0, column=1, pady=5, padx=6)
        self.person_combo.bind("<<ComboboxSelected>>", lambda _ev: self.load_history())

        ttk.Label(frame, text="Weight (kg):").grid(row=1, column=0, sticky="w", pady=5)
        self.w_box = ttk.Entry(frame, width=27)
        self.w_box.grid(row=1, column=1, pady=5, padx=6)

        ttk.Label(frame, text="Height (m):").grid(row=2, column=0, sticky="w", pady=5)
        self.h_box = ttk.Entry(frame, width=27)
        self.h_box.grid(row=2, column=1, pady=5, padx=6)

        btns = ttk.Frame(frame)
        btns.grid(row=3, column=0, columnspan=2, pady=10)
        ttk.Button(btns, text="Calculate", command=self.run_calc).pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Save", command=self.save_record).pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Show Trend", command=self.show_graph).pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Reset", command=self.reset_fields).pack(side=tk.LEFT, padx=4)

        self.result_lbl = tk.Label(frame, text="Fill in weight and height above", font=("Segoe UI", 10, "bold"))
        self.result_lbl.grid(row=4, column=0, columnspan=2, pady=6)

        headers = ("Date", "Weight", "Height", "BMI", "Status")
        self.log_tree = ttk.Treeview(frame, columns=headers, show="headings", height=10)
        for h in headers:
            self.log_tree.heading(h, text=h)
            self.log_tree.column(h, width=95, anchor=tk.CENTER)
        self.log_tree.grid(row=5, column=0, columnspan=2, sticky="nsew", pady=6)

    def refresh_users(self):
        try:
            with sqlite3.connect(DB_PATH) as db:
                rows = db.execute("SELECT DISTINCT person FROM bmi_logs ORDER BY person").fetchall()
            names = [r[0] for r in rows]
            self.person_combo["values"] = names
            if names and not self.person_var.get():
                self.person_var.set(names[0])
            self.load_history()
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Couldn't load names: {e}")

    def load_history(self):
        for item in self.log_tree.get_children():
            self.log_tree.delete(item)
        who = self.person_var.get().strip()
        if not who:
            return
        try:
            with sqlite3.connect(DB_PATH) as db:
                rows = db.execute(
                    "SELECT logged_on, weight, height, bmi, category FROM bmi_logs WHERE person = ? ORDER BY id ASC",
                    (who,),
                ).fetchall()
            for dt, wt, ht, bmi_v, cat in rows:
                self.log_tree.insert("", tk.END, values=(dt, f"{wt:.1f}", f"{ht:.2f}", f"{bmi_v:.2f}", cat))
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Couldn't read logs: {e}")

    def _read_inputs(self):
        who = self.person_var.get().strip()
        if not who:
            messagebox.showwarning("Missing Name", "Enter a name first.")
            return None

        try:
            wt = float(self.w_box.get().strip())
            ht = float(self.h_box.get().strip())
        except ValueError:
            messagebox.showerror("Bad Input", "Weight and height must be numbers.")
            return None

        if wt <= 0 or ht <= 0:
            messagebox.showerror("Bad Input", "Weight and height must be positive.")
            return None

        bmi_v = wt / (ht * ht)
        cat, clr = classify_bmi(bmi_v)
        return who, wt, ht, bmi_v, cat, clr

    def run_calc(self):
        parsed = self._read_inputs()
        if not parsed:
            return
        who, wt, ht, bmi_v, cat, clr = parsed
        self.last_calc = (who, wt, ht, bmi_v, cat)
        self.result_lbl.config(text=f"{who}: BMI is {bmi_v:.2f} ({cat}) — not saved yet", fg=clr)

    def save_record(self):
        parsed = self._read_inputs()
        if not parsed:
            return
        who, wt, ht, bmi_v, cat, clr = parsed

        # Use already-calculated result if inputs still match, otherwise compute fresh
        if self.last_calc and self.last_calc[:3] == (who, wt, ht):
            _, _, _, bmi_v, cat = self.last_calc

        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        try:
            with sqlite3.connect(DB_PATH) as db:
                db.execute(
                    "INSERT INTO bmi_logs (person, weight, height, bmi, category, logged_on) VALUES (?, ?, ?, ?, ?, ?)",
                    (who, wt, ht, bmi_v, cat, stamp),
                )
            self.last_calc = None
            self.result_lbl.config(text=f"{who}: BMI {bmi_v:.2f} ({cat}) — saved!", fg=clr)
            self.refresh_users()
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Couldn't save entry: {e}")

    def show_graph(self):
        who = self.person_var.get().strip()
        if not who:
            messagebox.showinfo("Pick a Person", "Select or enter a name first.")
            return
        try:
            with sqlite3.connect(DB_PATH) as db:
                rows = db.execute(
                    "SELECT logged_on, bmi FROM bmi_logs WHERE person = ? ORDER BY id ASC", (who,)
                ).fetchall()
        except sqlite3.Error as e:
            messagebox.showerror("DB Error", f"Couldn't load chart data: {e}")
            return

        if not rows:
            messagebox.showinfo("Empty", f"No entries saved for {who} yet.")
            return

        x_labels = [r[0].split(" ")[0] for r in rows]
        y_vals = [r[1] for r in rows]

        plt.figure(figsize=(6.8, 4))
        plt.plot(range(1, len(y_vals) + 1), y_vals, marker="o")
        plt.xticks(range(1, len(y_vals) + 1), x_labels, rotation=20)
        plt.title(f"BMI History for {who}")
        plt.xlabel("Entry")
        plt.ylabel("BMI")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.show()

    def reset_fields(self):
        self.last_calc = None
        self.w_box.delete(0, tk.END)
        self.h_box.delete(0, tk.END)
        self.result_lbl.config(text="Fill in weight and height above", fg="black")


if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleBMIApp(root)
    root.mainloop()