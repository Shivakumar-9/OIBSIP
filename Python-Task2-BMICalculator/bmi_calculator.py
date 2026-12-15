import csv
import datetime
import os
import sqlite3
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# Keep the SQLite file in the same folder as this script
folder = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(folder, "bmi_records.db")

# Dark theme colors
BG_DARK = "#0f172a"
CARD_BG = "#1e293b"
FIELD_BG = "#334155"
TABLE_BG = "#0b1120"
ACCENT = "#6366f1"
ACCENT_HOVER = "#4f46e5"
GREEN = "#10b981"
AMBER = "#f59e0b"
RED = "#ef4444"
SKY = "#38bdf8"
WHITE = "#f8fafc"
GRAY = "#94a3b8"


def init_db():
    conn = sqlite3.connect(db_file)
    # Reset old table if an earlier version had different columns
    cols = [c[1] for c in conn.execute("PRAGMA table_info(bmi_logs)").fetchall()]
    required = {"id", "user_name", "weight_kg", "height_cm", "bmi", "category", "recorded_at"}
    if cols and not required.issubset(set(cols)):
        conn.execute("DROP TABLE bmi_logs")

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS bmi_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT NOT NULL,
            weight_kg REAL NOT NULL,
            height_cm REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            recorded_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def insert_bmi_record(user_name, weight_kg, height_cm, bmi_val, category):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    conn = sqlite3.connect(db_file)
    conn.execute(
        """
        INSERT INTO bmi_logs (user_name, weight_kg, height_cm, bmi, category, recorded_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (user_name, round(weight_kg, 2), round(height_cm, 2), round(bmi_val, 2), category, now),
    )
    conn.commit()
    conn.close()


def load_bmi_records(user_name="All Users"):
    conn = sqlite3.connect(db_file)
    if user_name and user_name != "All Users":
        rows = conn.execute(
            """
            SELECT id, user_name, weight_kg, height_cm, bmi, category, recorded_at
            FROM bmi_logs
            WHERE LOWER(user_name) = LOWER(?)
            ORDER BY id DESC
            """,
            (user_name,),
        ).fetchall()
    else:
        rows = conn.execute(
            """
            SELECT id, user_name, weight_kg, height_cm, bmi, category, recorded_at
            FROM bmi_logs
            ORDER BY id DESC
            """
        ).fetchall()
    conn.close()
    return rows


def load_saved_users():
    conn = sqlite3.connect(db_file)
    rows = conn.execute("SELECT DISTINCT user_name FROM bmi_logs ORDER BY user_name ASC").fetchall()
    conn.close()
    return ["All Users"] + [r[0] for r in rows]


def delete_bmi_record(rec_id):
    conn = sqlite3.connect(db_file)
    conn.execute("DELETE FROM bmi_logs WHERE id = ?", (rec_id,))
    conn.commit()
    conn.close()


def check_bmi_category(bmi):
    if bmi < 18.5:
        return (
            "Underweight",
            SKY,
            "Below the standard healthy range. Focus on nutrient-rich meals and strength exercises.",
        )
    elif bmi < 25.0:
        return (
            "Normal Weight",
            GREEN,
            "Right inside the healthy BMI range (18.5 – 24.9). Keep up your current routine!",
        )
    elif bmi < 30.0:
        return (
            "Overweight",
            AMBER,
            "Slightly above the standard range. Regular daily walks and balanced portions can help.",
        )
    else:
        return (
            "Obese",
            RED,
            "Higher health risk range. Consider talking with a doctor or nutritionist for a tailored plan.",
        )


class BmiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("VitalTrack — BMI Calculator & Health Logger")
        self.root.geometry("960x620")
        self.root.minsize(860, 560)
        self.root.configure(bg=BG_DARK)

        self.unit_mode = tk.StringVar(value="metric")
        self.selected_user = tk.StringVar(value="All Users")

        self.setup_table_theme()
        self.create_widgets()
        self.refresh_table()

    def setup_table_theme(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=TABLE_BG,
            foreground=WHITE,
            fieldbackground=TABLE_BG,
            borderwidth=0,
            rowheight=26,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Treeview.Heading",
            background=FIELD_BG,
            foreground=WHITE,
            relief="flat",
            font=("Segoe UI", 9, "bold"),
        )
        style.map("Treeview", background=[("selected", ACCENT)])

    def create_widgets(self):
        # Header bar
        header = tk.Frame(self.root, bg=CARD_BG, height=58)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="⚖️ VitalTrack — BMI Calculator & Health Analytics",
            font=("Segoe UI", 15, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(side="left", padx=20)

        tk.Label(
            header,
            text="OIBSIP Python Internship • Task 2",
            font=("Segoe UI", 9),
            fg=GRAY,
            bg=CARD_BG,
        ).pack(side="right", padx=20)

        # Main container
        body = tk.Frame(self.root, bg=BG_DARK, padx=18, pady=16)
        body.pack(expand=True, fill="both")

        # Left side: Measurement form
        left_box = tk.Frame(
            body,
            bg=CARD_BG,
            padx=22,
            pady=20,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
            width=330,
        )
        left_box.pack(side="left", fill="y", padx=(0, 14))
        left_box.pack_propagate(False)

        tk.Label(
            left_box,
            text="Body Measurements",
            font=("Segoe UI", 13, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            left_box,
            text="Fill in your details below to calculate & save BMI",
            font=("Segoe UI", 9),
            fg=GRAY,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 16))

        # Name field
        tk.Label(
            left_box,
            text="User / Profile Name",
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 4))

        self.name_input = tk.Entry(
            left_box,
            font=("Segoe UI", 10),
            bg=FIELD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=7,
        )
        self.name_input.insert(0, "Shiva")
        self.name_input.pack(fill="x", pady=(0, 14))

        # Unit selection
        tk.Label(
            left_box,
            text="Measurement Units",
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 4))

        units_row = tk.Frame(left_box, bg=CARD_BG)
        units_row.pack(fill="x", pady=(0, 14))

        tk.Radiobutton(
            units_row,
            text="Metric (kg, cm)",
            variable=self.unit_mode,
            value="metric",
            command=self.change_unit_inputs,
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
            selectcolor=FIELD_BG,
            activebackground=CARD_BG,
            activeforeground=WHITE,
            cursor="hand2",
        ).pack(side="left", padx=(0, 12))

        tk.Radiobutton(
            units_row,
            text="Imperial (lbs, ft/in)",
            variable=self.unit_mode,
            value="imperial",
            command=self.change_unit_inputs,
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
            selectcolor=FIELD_BG,
            activebackground=CARD_BG,
            activeforeground=WHITE,
            cursor="hand2",
        ).pack(side="left")

        # Weight input
        self.weight_lbl = tk.Label(
            left_box,
            text="Weight (kg)",
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        )
        self.weight_lbl.pack(anchor="w", pady=(0, 4))

        self.weight_input = tk.Entry(
            left_box,
            font=("Segoe UI", 11),
            bg=FIELD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=7,
        )
        self.weight_input.pack(fill="x", pady=(0, 14))
        self.weight_input.focus_set()

        # Height input container
        self.height_frame = tk.Frame(left_box, bg=CARD_BG)
        self.height_frame.pack(fill="x", pady=(0, 16))
        self.build_metric_input()

        # Buttons
        tk.Button(
            left_box,
            text="Calculate & Save BMI",
            font=("Segoe UI", 10, "bold"),
            bg=ACCENT,
            fg="white",
            activebackground=ACCENT_HOVER,
            activeforeground="white",
            relief="flat",
            pady=10,
            cursor="hand2",
            command=self.calculate_bmi,
        ).pack(fill="x", pady=(4, 8))

        tk.Button(
            left_box,
            text="Clear Fields",
            font=("Segoe UI", 9),
            bg=FIELD_BG,
            fg=WHITE,
            relief="flat",
            pady=7,
            cursor="hand2",
            command=self.clear_form,
        ).pack(fill="x")

        self.msg_lbl = tk.Label(
            left_box,
            text="",
            font=("Segoe UI", 9),
            fg="#f87171",
            bg=CARD_BG,
            wraplength=280,
        )
        self.msg_lbl.pack(anchor="w", pady=(12, 0))

        # Right side: Results & Saved records
        right_box = tk.Frame(body, bg=BG_DARK)
        right_box.pack(side="right", expand=True, fill="both")

        # Score card
        result_box = tk.Frame(
            right_box,
            bg=CARD_BG,
            padx=20,
            pady=16,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
        )
        result_box.pack(fill="x", pady=(0, 14))

        top_row = tk.Frame(result_box, bg=CARD_BG)
        top_row.pack(fill="x")

        self.bmi_lbl = tk.Label(
            top_row,
            text="BMI: --.-",
            font=("Segoe UI", 24, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        )
        self.bmi_lbl.pack(side="left")

        self.badge_lbl = tk.Label(
            top_row,
            text="Awaiting Input",
            font=("Segoe UI", 10, "bold"),
            fg=GRAY,
            bg=FIELD_BG,
            padx=12,
            pady=4,
        )
        self.badge_lbl.pack(side="left", padx=14)

        self.range_lbl = tk.Label(
            top_row,
            text="Healthy Weight Range: --",
            font=("Segoe UI", 9, "bold"),
            fg=GRAY,
            bg=CARD_BG,
        )
        self.range_lbl.pack(side="right")

        # Visual BMI bar
        self.bar_canvas = tk.Canvas(
            result_box,
            height=44,
            bg=CARD_BG,
            highlightthickness=0,
        )
        self.bar_canvas.pack(fill="x", pady=(10, 6))
        self.bar_canvas.bind("<Configure>", lambda _: self.draw_bmi_bar(None))

        self.advice_lbl = tk.Label(
            result_box,
            text="Enter your weight and height on the left to see your BMI score, healthy range, and category.",
            font=("Segoe UI", 9),
            fg=GRAY,
            bg=CARD_BG,
            wraplength=540,
            justify="left",
        )
        self.advice_lbl.pack(anchor="w")

        # History box
        history_box = tk.Frame(
            right_box,
            bg=CARD_BG,
            padx=20,
            pady=14,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
        )
        history_box.pack(expand=True, fill="both")

        btn_bar = tk.Frame(history_box, bg=CARD_BG)
        btn_bar.pack(fill="x", pady=(0, 10))

        tk.Label(
            btn_bar,
            text="Saved BMI History",
            font=("Segoe UI", 11, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(side="left")

        tk.Button(
            btn_bar,
            text="📈 View Trend Chart",
            font=("Segoe UI", 8, "bold"),
            bg=ACCENT,
            fg="white",
            relief="flat",
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.show_chart_popup,
        ).pack(side="right", padx=(6, 0))

        tk.Button(
            btn_bar,
            text="Export CSV",
            font=("Segoe UI", 8, "bold"),
            bg=GREEN,
            fg="white",
            relief="flat",
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.save_csv_file,
        ).pack(side="right", padx=(6, 0))

        tk.Button(
            btn_bar,
            text="Delete Selected",
            font=("Segoe UI", 8),
            bg="#7f1d1d",
            fg="#fecaca",
            relief="flat",
            padx=8,
            pady=4,
            cursor="hand2",
            command=self.remove_selected_row,
        ).pack(side="right", padx=(6, 0))

        self.user_dropdown = ttk.Combobox(
            btn_bar,
            textvariable=self.selected_user,
            state="readonly",
            width=14,
            values=load_saved_users(),
        )
        self.user_dropdown.pack(side="right", padx=6)
        self.user_dropdown.bind("<<ComboboxSelected>>", lambda _: self.refresh_table())

        cols = ("id", "user", "weight", "height", "bmi", "category", "date")
        self.table = ttk.Treeview(history_box, columns=cols, show="headings", selectmode="browse")

        col_info = [
            ("id", "ID", 38, "center"),
            ("user", "User", 90, "w"),
            ("weight", "Weight (kg)", 80, "center"),
            ("height", "Height (cm)", 80, "center"),
            ("bmi", "BMI", 65, "center"),
            ("category", "Category", 105, "center"),
            ("date", "Recorded At", 115, "center"),
        ]
        for cid, heading, w, align in col_info:
            self.table.heading(cid, text=heading)
            self.table.column(cid, width=w, anchor=align)

        self.table.pack(expand=True, fill="both")

    def build_metric_input(self):
        for w in self.height_frame.winfo_children():
            w.destroy()

        tk.Label(
            self.height_frame,
            text="Height (cm)",
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 4))

        self.cm_input = tk.Entry(
            self.height_frame,
            font=("Segoe UI", 11),
            bg=FIELD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=7,
        )
        self.cm_input.pack(fill="x")
        self.cm_input.bind("<Return>", lambda _: self.calculate_bmi())

    def build_imperial_input(self):
        for w in self.height_frame.winfo_children():
            w.destroy()

        tk.Label(
            self.height_frame,
            text="Height (Feet & Inches)",
            font=("Segoe UI", 9, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 4))

        row = tk.Frame(self.height_frame, bg=CARD_BG)
        row.pack(fill="x")

        self.ft_input = tk.Entry(
            row,
            font=("Segoe UI", 11),
            bg=FIELD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=7,
            width=10,
        )
        self.ft_input.pack(side="left", expand=True, fill="x", padx=(0, 6))

        self.in_input = tk.Entry(
            row,
            font=("Segoe UI", 11),
            bg=FIELD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=7,
            width=10,
        )
        self.in_input.pack(side="right", expand=True, fill="x", padx=(6, 0))
        self.in_input.bind("<Return>", lambda _: self.calculate_bmi())

    def change_unit_inputs(self):
        if self.unit_mode.get() == "metric":
            self.weight_lbl.config(text="Weight (kg)")
            self.build_metric_input()
        else:
            self.weight_lbl.config(text="Weight (lbs)")
            self.build_imperial_input()

    def clear_form(self):
        self.weight_input.delete(0, tk.END)
        if self.unit_mode.get() == "metric":
            self.cm_input.delete(0, tk.END)
        else:
            self.ft_input.delete(0, tk.END)
            self.in_input.delete(0, tk.END)
        self.msg_lbl.config(text="")

    def calculate_bmi(self):
        user_name = self.name_input.get().strip() or "Guest"

        try:
            raw_weight = float(self.weight_input.get().strip())
            if self.unit_mode.get() == "metric":
                height_cm = float(self.cm_input.get().strip())
                weight_kg = raw_weight
            else:
                feet = float(self.ft_input.get().strip() or 0)
                inches = float(self.in_input.get().strip() or 0)
                height_cm = ((feet * 12.0) + inches) * 2.54
                weight_kg = raw_weight * 0.45359237
        except ValueError:
            self.msg_lbl.config(
                text="Please enter valid numbers for both weight and height.",
                fg="#f87171",
            )
            return

        if not (15 <= weight_kg <= 400) or not (50 <= height_cm <= 260):
            self.msg_lbl.config(
                text="Please enter realistic values (15–400 kg, 50–260 cm).",
                fg="#f87171",
            )
            return

        height_m = height_cm / 100.0
        bmi_val = weight_kg / (height_m ** 2)
        category, color, tip = check_bmi_category(bmi_val)

        min_kg = 18.5 * (height_m ** 2)
        max_kg = 24.9 * (height_m ** 2)

        self.bmi_lbl.config(text=f"BMI: {bmi_val:.1f}", fg=color)
        self.badge_lbl.config(text=category, bg=color, fg=BG_DARK)
        self.range_lbl.config(text=f"Healthy Range: {min_kg:.1f} – {max_kg:.1f} kg")
        self.advice_lbl.config(text=tip, fg=WHITE)
        self.msg_lbl.config(text=f"Saved record for {user_name}.", fg=GREEN)

        self.draw_bmi_bar(bmi_val)
        insert_bmi_record(user_name, weight_kg, height_cm, bmi_val, category)
        self.refresh_table()

    def draw_bmi_bar(self, bmi_val):
        c = self.bar_canvas
        c.delete("all")
        w = max(c.winfo_width(), 300)
        pad = 12
        bar_w = w - (pad * 2)
        y1, y2 = 14, 28

        low_limit, high_limit = 12.0, 40.0
        ranges = [
            (12.0, 18.5, SKY, "Under (<18.5)"),
            (18.5, 25.0, GREEN, "Normal (18.5-24.9)"),
            (25.0, 30.0, AMBER, "Overweight (25-29.9)"),
            (30.0, 40.0, RED, "Obese (30+)"),
        ]

        for start, end, seg_color, text in ranges:
            x1 = pad + ((start - low_limit) / (high_limit - low_limit)) * bar_w
            x2 = pad + ((end - low_limit) / (high_limit - low_limit)) * bar_w
            c.create_rectangle(x1, y1, x2, y2, fill=seg_color, outline="")
            c.create_text((x1 + x2) / 2, 36, text=text, fill=GRAY, font=("Segoe UI", 7))

        if bmi_val is not None:
            safe_bmi = max(low_limit, min(high_limit, bmi_val))
            x_pos = pad + ((safe_bmi - low_limit) / (high_limit - low_limit)) * bar_w
            c.create_polygon(x_pos - 6, 4, x_pos + 6, 4, x_pos, 13, fill="white", outline="")
            c.create_line(x_pos, y1 - 2, x_pos, y2 + 2, fill="white", width=2)

    def refresh_table(self):
        self.user_dropdown.config(values=load_saved_users())
        for item in self.table.get_children():
            self.table.delete(item)
        for row in load_bmi_records(self.selected_user.get()):
            self.table.insert("", tk.END, values=row)

    def remove_selected_row(self):
        picked = self.table.selection()
        if not picked:
            return
        vals = self.table.item(picked[0], "values")
        delete_bmi_record(vals[0])
        self.refresh_table()

    def save_csv_file(self):
        rows = load_bmi_records(self.selected_user.get())
        if not rows:
            messagebox.showinfo("Export CSV", "No BMI records available to export.")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="bmi_history.csv",
        )
        if not path:
            return

        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "User", "Weight (kg)", "Height (cm)", "BMI", "Category", "Recorded At"])
            writer.writerows(rows)

        messagebox.showinfo("Export CSV", f"Exported {len(rows)} records successfully!")

    def show_chart_popup(self):
        rows = load_bmi_records(self.selected_user.get())
        if len(rows) < 2:
            messagebox.showinfo(
                "Trend Chart",
                "Save at least 2 BMI entries (for the selected user filter) to view a trend chart.",
            )
            return

        # Oldest to newest order for plotting
        ordered = list(reversed(rows))
        labels = [r[6][-5:] for r in ordered]
        scores = [float(r[4]) for r in ordered]

        popup = tk.Toplevel(self.root)
        popup.title(f"BMI Trend — {self.selected_user.get()}")
        popup.geometry("620x380")
        popup.configure(bg=BG_DARK)

        chart = tk.Canvas(popup, bg=TABLE_BG, highlightthickness=0)
        chart.pack(expand=True, fill="both", padx=18, pady=18)

        def draw(_=None):
            chart.delete("all")
            w = max(chart.winfo_width(), 400)
            h = max(chart.winfo_height(), 260)
            left, right, top, bottom = 50, w - 30, 30, h - 45

            y_min = min(min(scores) - 2, 16)
            y_max = max(max(scores) + 2, 32)

            # Axes
            chart.create_line(left, top, left, bottom, fill=GRAY)
            chart.create_line(left, bottom, right, bottom, fill=GRAY)

            # Healthy BMI reference lines
            for limit, line_col in [(18.5, SKY), (24.9, GREEN)]:
                if y_min <= limit <= y_max:
                    y_line = bottom - ((limit - y_min) / (y_max - y_min)) * (bottom - top)
                    chart.create_line(left, y_line, right, y_line, fill=line_col, dash=(4, 4))
                    chart.create_text(left - 24, y_line, text=f"{limit}", fill=line_col, font=("Segoe UI", 8))

            pts = []
            gap = (right - left) / max(len(scores) - 1, 1)
            for idx, val in enumerate(scores):
                x = left + idx * gap
                y = bottom - ((val - y_min) / (y_max - y_min)) * (bottom - top)
                pts.append((x, y, val, labels[idx]))

            for i in range(len(pts) - 1):
                chart.create_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], fill=ACCENT, width=3)

            for x, y, val, lbl in pts:
                chart.create_oval(x - 4, y - 4, x + 4, y + 4, fill="#818cf8", outline="white")
                chart.create_text(x, y - 12, text=f"{val:.1f}", fill="white", font=("Segoe UI", 8, "bold"))
                chart.create_text(x, bottom + 14, text=lbl, fill=GRAY, font=("Segoe UI", 7))

        chart.bind("<Configure>", draw)


if __name__ == "__main__":
    init_db()
    window = tk.Tk()
    app = BmiApp(window)
    window.mainloop()