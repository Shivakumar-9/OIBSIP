import secrets
import string
import tkinter as tk
from tkinter import messagebox, ttk

try:
    import pyperclip
except ImportError:
    pyperclip = None

CONFUSING_SET = set("0O1lI|")


class MyPasswordApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Simple Password Generator")
        self.window.geometry("440x455")
        self.history_items = []
        self.make_widgets()

    def make_widgets(self):
        top_frame = ttk.Frame(self.window, padding=12)
        top_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(top_frame, text="Length (8-64):").grid(row=0, column=0, sticky="w", pady=5)
        self.len_box = ttk.Spinbox(top_frame, from_=8, to=64, width=8)
        self.len_box.set(12)
        self.len_box.grid(row=0, column=1, sticky="w", pady=5)

        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digit_var = tk.BooleanVar(value=True)
        self.sym_var = tk.BooleanVar(value=True)
        self.skip_confusing = tk.BooleanVar(value=False)

        ttk.Checkbutton(top_frame, text="Uppercase (A-Z)", variable=self.upper_var).grid(
            row=1, column=0, columnspan=2, sticky="w"
        )
        ttk.Checkbutton(top_frame, text="Lowercase (a-z)", variable=self.lower_var).grid(
            row=2, column=0, columnspan=2, sticky="w"
        )
        ttk.Checkbutton(top_frame, text="Digits (0-9)", variable=self.digit_var).grid(
            row=3, column=0, columnspan=2, sticky="w"
        )
        ttk.Checkbutton(top_frame, text="Symbols (!@#$...)", variable=self.sym_var).grid(
            row=4, column=0, columnspan=2, sticky="w"
        )
        ttk.Checkbutton(
            top_frame, text="Skip confusing chars (0, O, 1, l, I, |)", variable=self.skip_confusing
        ).grid(row=5, column=0, columnspan=2, sticky="w", pady=(2, 10))

        btn_bar = ttk.Frame(top_frame)
        btn_bar.grid(row=6, column=0, columnspan=2, pady=5)
        ttk.Button(btn_bar, text="Generate", command=self.make_pwd).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_bar, text="Copy", command=self.copy_pwd).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_bar, text="Clear", command=self.clear_history).pack(side=tk.LEFT, padx=4)

        self.pwd_var = tk.StringVar()
        ttk.Entry(top_frame, textvariable=self.pwd_var, font=("Consolas", 12), width=34).grid(
            row=7, column=0, columnspan=2, pady=8
        )

        ttk.Label(top_frame, text="Strength:").grid(row=8, column=0, sticky="w")
        self.strength_var = tk.StringVar(value="-")
        ttk.Label(top_frame, textvariable=self.strength_var, font=("Segoe UI", 10, "bold")).grid(
            row=8, column=1, sticky="w"
        )

        self.meter = ttk.Progressbar(top_frame, length=220, maximum=100)
        self.meter.grid(row=9, column=0, columnspan=2, pady=5)

        ttk.Label(top_frame, text="Session history (last 5):").grid(
            row=10, column=0, columnspan=2, sticky="w", pady=(8, 2)
        )
        self.hist_list = tk.Listbox(top_frame, height=5, width=45, font=("Consolas", 9))
        self.hist_list.grid(row=11, column=0, columnspan=2, pady=4)

    def filter_chars(self, text):
        if not self.skip_confusing.get():
            return text
        return "".join(ch for ch in text if ch not in CONFUSING_SET)

    def get_strength(self, length, groups_count):
        if length < 10 or groups_count < 2:
            return "Weak", 30
        if length < 14 or groups_count == 2:
            return "Medium", 65
        return "Strong", 100

    def copy_text(self, val):
        if pyperclip is not None:
            try:
                pyperclip.copy(val)
                return
            except Exception:
                pass
        self.window.clipboard_clear()
        self.window.clipboard_append(val)

    def make_pwd(self):
        try:
            length = int(self.len_box.get())
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid number for length.")
            return
        if length < 8:
            messagebox.showerror("Input Error", "Length must be at least 8.")
            return

        groups = []
        items = [
            (self.upper_var.get(), string.ascii_uppercase),
            (self.lower_var.get(), string.ascii_lowercase),
            (self.digit_var.get(), string.digits),
            (self.sym_var.get(), string.punctuation),
        ]
        for enabled, pool in items:
            if enabled:
                cleaned = self.filter_chars(pool)
                if not cleaned:
                    messagebox.showerror("No Characters", "No characters left after filtering confusing ones.")
                    return
                groups.append(cleaned)

        if len(groups) < 2:
            messagebox.showerror("Select More", "Choose at least 2 character types.")
            return

        chars = [secrets.choice(g) for g in groups]
        all_chars = "".join(groups)
        while len(chars) < length:
            chars.append(secrets.choice(all_chars))

        secrets.SystemRandom().shuffle(chars)
        pwd = "".join(chars)

        self.pwd_var.set(pwd)
        self.copy_text(pwd)

        label, score = self.get_strength(length, len(groups))
        self.strength_var.set(label)
        self.meter["value"] = score

        self.history_items.insert(0, pwd)
        self.history_items = self.history_items[:5]
        self.hist_list.delete(0, tk.END)
        for item in self.history_items:
            self.hist_list.insert(tk.END, item)

    def copy_pwd(self):
        pwd = self.pwd_var.get()
        if not pwd:
            messagebox.showinfo("Empty", "Generate a password first.")
            return
        self.copy_text(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard.")

    def clear_history(self):
        self.history_items.clear()
        self.hist_list.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = MyPasswordApp(root)
    root.mainloop()