import math
import secrets
import string
import tkinter as tk

try:
    import pyperclip
except ImportError:
    pyperclip = None

skip_set = set("0O1lI|")


class PasswordApp:
    def __init__(self, win):
        self.win = win
        self.win.title("KeyForge — Password Generator")
        self.win.geometry("680x580")
        self.win.minsize(620, 540)
        self.win.configure(bg="#0f172a")

        self.recent = []
        self.pwd_len = tk.IntVar(value=16)
        self.current_pwd = tk.StringVar()
        self.mask_text = tk.BooleanVar(value=False)

        self.add_upper = tk.BooleanVar(value=True)
        self.add_lower = tk.BooleanVar(value=True)
        self.add_digits = tk.BooleanVar(value=True)
        self.add_symbols = tk.BooleanVar(value=True)
        self.no_similar = tk.BooleanVar(value=False)
        self.blocked_chars = tk.StringVar(value="")

        self.setup_window()
        self.create_password(copy_now=False)

    def setup_window(self):
        # Top bar
        top = tk.Frame(self.win, bg="#1e293b", height=56)
        top.pack(fill=tk.X)
        top.pack_propagate(False)

        tk.Label(
            top,
            text="🔐 KeyForge — Secure Password Generator",
            font=("Segoe UI", 15, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(side=tk.LEFT, padx=20)

        tk.Label(
            top,
            text="OIBSIP Python Internship • Task 3",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#1e293b",
        ).pack(side=tk.RIGHT, padx=20)

        main = tk.Frame(self.win, bg="#0f172a", padx=18, pady=14)
        main.pack(fill=tk.BOTH, expand=True)

        # Password display card
        top_card = tk.Frame(
            main,
            bg="#1e293b",
            padx=18,
            pady=14,
            highlightbackground="#334155",
            highlightthickness=1,
        )
        top_card.pack(fill=tk.X, pady=(0, 12))

        title_row = tk.Frame(top_card, bg="#1e293b")
        title_row.pack(fill=tk.X, pady=(0, 6))

        tk.Label(
            title_row,
            text="Generated Password",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#1e293b",
        ).pack(side=tk.LEFT)

        tk.Checkbutton(
            title_row,
            text="Mask Password",
            variable=self.mask_text,
            command=self.toggle_hide,
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#1e293b",
            activebackground="#1e293b",
            activeforeground="#f8fafc",
            selectcolor="#334155",
            cursor="hand2",
        ).pack(side=tk.RIGHT)

        entry_row = tk.Frame(top_card, bg="#1e293b")
        entry_row.pack(fill=tk.X, pady=(0, 10))

        self.pwd_box = tk.Entry(
            entry_row,
            textvariable=self.current_pwd,
            font=("Consolas", 14, "bold"),
            bg="#0b1120",
            fg="#38bdf8",
            insertbackground="#f8fafc",
            relief="flat",
            bd=10,
        )
        self.pwd_box.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        tk.Button(
            entry_row,
            text="📋 Copy",
            font=("Segoe UI", 9, "bold"),
            bg="#10b981",
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            relief="flat",
            padx=14,
            pady=10,
            cursor="hand2",
            command=self.copy_pwd,
        ).pack(side=tk.LEFT, padx=(0, 6))

        tk.Button(
            entry_row,
            text="🔄 Generate",
            font=("Segoe UI", 9, "bold"),
            bg="#6366f1",
            fg="white",
            activebackground="#4f46e5",
            activeforeground="white",
            relief="flat",
            padx=16,
            pady=10,
            cursor="hand2",
            command=lambda: self.create_password(copy_now=True),
        ).pack(side=tk.LEFT)

        # Strength label + entropy
        info_row = tk.Frame(top_card, bg="#1e293b")
        info_row.pack(fill=tk.X)

        self.strength_txt = tk.Label(
            info_row,
            text="Strength: Strong",
            font=("Segoe UI", 9, "bold"),
            fg="#10b981",
            bg="#1e293b",
        )
        self.strength_txt.pack(side=tk.LEFT)

        self.bits_txt = tk.Label(
            info_row,
            text="Entropy: -- bits",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#1e293b",
        )
        self.bits_txt.pack(side=tk.RIGHT)

        self.bar = tk.Canvas(top_card, height=8, bg="#0b1120", highlightthickness=0)
        self.bar.pack(fill=tk.X, pady=(6, 4))

        self.note_txt = tk.Label(
            top_card,
            text="Ready — click Generate or adjust settings below.",
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#1e293b",
            anchor="w",
        )
        self.note_txt.pack(fill=tk.X)

        # Bottom split: rules on left, history on right
        bottom = tk.Frame(main, bg="#0f172a")
        bottom.pack(fill=tk.BOTH, expand=True)

        left_card = tk.Frame(
            bottom,
            bg="#1e293b",
            padx=16,
            pady=14,
            highlightbackground="#334155",
            highlightthickness=1,
            width=335,
        )
        left_card.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 7))
        left_card.pack_propagate(False)

        tk.Label(
            left_card,
            text="Password Rules",
            font=("Segoe UI", 11, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(anchor="w", pady=(0, 10))

        len_row = tk.Frame(left_card, bg="#1e293b")
        len_row.pack(fill=tk.X)

        tk.Label(
            len_row,
            text="Password Length:",
            font=("Segoe UI", 9, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(side=tk.LEFT)

        self.len_txt = tk.Label(
            len_row,
            text="16 chars",
            font=("Segoe UI", 9, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
        )
        self.len_txt.pack(side=tk.RIGHT)

        tk.Scale(
            left_card,
            from_=8,
            to=64,
            orient=tk.HORIZONTAL,
            variable=self.pwd_len,
            showvalue=False,
            bg="#1e293b",
            fg="#f8fafc",
            troughcolor="#334155",
            activebackground="#6366f1",
            highlightthickness=0,
            command=self.slide_changed,
        ).pack(fill=tk.X, pady=(4, 10))

        options = [
            ("Uppercase Letters (A–Z)", self.add_upper),
            ("Lowercase Letters (a–z)", self.add_lower),
            ("Numbers (0–9)", self.add_digits),
            ("Special Symbols (!@#$...)", self.add_symbols),
            ("Avoid Confusing (0, O, 1, l, I, |)", self.no_similar),
        ]
        for text, flag in options:
            tk.Checkbutton(
                left_card,
                text=text,
                variable=flag,
                command=lambda: self.create_password(copy_now=False),
                font=("Segoe UI", 9),
                fg="#f8fafc",
                bg="#1e293b",
                activebackground="#1e293b",
                activeforeground="#f8fafc",
                selectcolor="#334155",
                cursor="hand2",
            ).pack(anchor="w", pady=2)

        tk.Label(
            left_card,
            text="Exclude Specific Characters (optional):",
            font=("Segoe UI", 8, "bold"),
            fg="#94a3b8",
            bg="#1e293b",
        ).pack(anchor="w", pady=(10, 3))

        skip_entry = tk.Entry(
            left_card,
            textvariable=self.blocked_chars,
            font=("Consolas", 10),
            bg="#334155",
            fg="#f8fafc",
            insertbackground="#f8fafc",
            relief="flat",
            bd=6,
        )
        skip_entry.pack(fill=tk.X)
        skip_entry.bind("<KeyRelease>", lambda _: self.create_password(copy_now=False))

        # History card on right
        right_card = tk.Frame(
            bottom,
            bg="#1e293b",
            padx=16,
            pady=14,
            highlightbackground="#334155",
            highlightthickness=1,
        )
        right_card.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(7, 0))

        hist_header = tk.Frame(right_card, bg="#1e293b")
        hist_header.pack(fill=tk.X, pady=(0, 8))

        tk.Label(
            hist_header,
            text="Recent Passwords (Last 8)",
            font=("Segoe UI", 11, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(side=tk.LEFT)

        tk.Button(
            hist_header,
            text="Clear",
            font=("Segoe UI", 8, "bold"),
            bg="#7f1d1d",
            fg="#fecaca",
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
            command=self.wipe_history,
        ).pack(side=tk.RIGHT)

        tk.Label(
            right_card,
            text="Double-click any item below to copy it again",
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#1e293b",
        ).pack(anchor="w", pady=(0, 6))

        self.listbox = tk.Listbox(
            right_card,
            bg="#0b1120",
            fg="#f8fafc",
            font=("Consolas", 10),
            selectbackground="#6366f1",
            selectforeground="white",
            relief="flat",
            highlightthickness=0,
        )
        self.listbox.pack(fill=tk.BOTH, expand=True)
        self.listbox.bind("<Double-Button-1>", self.pick_from_list)

    def toggle_hide(self):
        self.pwd_box.config(show="•" if self.mask_text.get() else "")

    def slide_changed(self, value):
        self.len_txt.config(text=f"{int(float(value))} chars")
        self.create_password(copy_now=False)

    def filter_pool(self, chars):
        ignore = set(self.blocked_chars.get())
        if self.no_similar.get():
            ignore.update(skip_set)
        return "".join(c for c in chars if c not in ignore)

    def copy_to_clip(self, value):
        if pyperclip:
            try:
                pyperclip.copy(value)
                return
            except Exception:
                pass
        self.win.clipboard_clear()
        self.win.clipboard_append(value)

    def update_bar(self, pct, color):
        self.bar.delete("all")
        self.bar.update_idletasks()
        width = max(self.bar.winfo_width(), 200)
        filled = int((pct / 100) * width)
        self.bar.create_rectangle(0, 0, filled, 8, fill=color, outline="")

    def check_strength(self, length, pool_count):
        bits = length * math.log2(max(pool_count, 2))
        self.bits_txt.config(text=f"Entropy: {bits:.0f} bits")

        if bits < 45:
            return "Weak", "#ef4444", 25
        if bits < 65:
            return "Fair", "#f59e0b", 55
        if bits < 90:
            return "Strong", "#38bdf8", 80
        return "Very Strong", "#10b981", 100

    def create_password(self, copy_now=True):
        length = self.pwd_len.get()
        active_pools = []

        choices = [
            (self.add_upper.get(), string.ascii_uppercase),
            (self.add_lower.get(), string.ascii_lowercase),
            (self.add_digits.get(), string.digits),
            (self.add_symbols.get(), "!@#$%^&*()-_=+[]{}<>?"),
        ]

        for checked, char_set in choices:
            if checked:
                usable = self.filter_pool(char_set)
                if usable:
                    active_pools.append(usable)

        if len(active_pools) < 2:
            self.note_txt.config(
                text="Select at least 2 character types with available characters.",
                fg="#ef4444",
            )
            return

        # Pick at least one from each enabled group first
        picked = [secrets.choice(p) for p in active_pools]
        full_pool = "".join(active_pools)

        while len(picked) < length:
            picked.append(secrets.choice(full_pool))

        secrets.SystemRandom().shuffle(picked)
        password = "".join(picked)

        self.current_pwd.set(password)
        rating, color, pct = self.check_strength(length, len(set(full_pool)))
        self.strength_txt.config(text=f"Strength: {rating}", fg=color)
        self.update_bar(pct, color)

        if copy_now:
            self.copy_to_clip(password)
            self.note_txt.config(text="New password generated and copied to clipboard!", fg="#10b981")
        else:
            self.note_txt.config(text="Password updated.", fg="#94a3b8")

        if not self.recent or self.recent[0] != password:
            self.recent.insert(0, password)
            self.recent = self.recent[:8]
            self.listbox.delete(0, tk.END)
            for item in self.recent:
                self.listbox.insert(tk.END, item)

    def copy_pwd(self):
        pwd = self.current_pwd.get()
        if not pwd:
            return
        self.copy_to_clip(pwd)
        self.note_txt.config(text="Copied current password to clipboard!", fg="#10b981")

    def pick_from_list(self, _event):
        idx = self.listbox.curselection()
        if not idx:
            return
        pwd = self.listbox.get(idx[0])
        self.current_pwd.set(pwd)
        self.copy_to_clip(pwd)
        self.note_txt.config(text="Copied selected password from history!", fg="#10b981")

    def wipe_history(self):
        self.recent.clear()
        self.listbox.delete(0, tk.END)
        self.note_txt.config(text="Session history cleared.", fg="#94a3b8")


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()
