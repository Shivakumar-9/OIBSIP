import datetime
import hashlib
import json
import os
import socket
import sqlite3
import threading
import tkinter as tk
from tkinter import simpledialog

# Network and database configuration
HOST = "127.0.0.1"
PORT = 5577
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "local_chat.db")

# Modern color theme (Deep Slate & Indigo)
THEME = {
    "bg_main": "#0f172a",       # Deep midnight slate
    "bg_card": "#1e293b",       # Elevated card surface
    "bg_input": "#334155",      # Input field background
    "bg_chat": "#0b1120",       # Chat feed area
    "accent": "#6366f1",        # Indigo primary button
    "accent_hover": "#4f46e5",
    "success": "#10b981",       # Emerald secondary button
    "text_primary": "#f8fafc",  # Crisp white text
    "text_muted": "#94a3b8",    # Subtle slate text
    "border": "#334155",
    "self_msg": "#818cf8",
    "sys_msg": "#38bdf8",
}

EMOJI_MAP = {
    ":smile:": "😊",
    ":thumbsup:": "👍",
    ":heart:": "❤️",
    ":rocket:": "🚀",
    ":party:": "🎉",
    ":laugh:": "😂",
}


def hash_password(raw_pw):
    return hashlib.sha256(raw_pw.encode("utf-8")).hexdigest()


def parse_emojis(text):
    for code, icon in EMOJI_MAP.items():
        text = text.replace(code, icon)
    return text


class DatabaseManager:
    """Handles SQLite user accounts and persistent room chat history."""

    def __init__(self, db_path):
        self.db_path = db_path
        self.lock = threading.Lock()
        self._init_tables()

    def _connect(self):
        return sqlite3.connect(self.db_path, check_same_thread=False)

    def _init_tables(self):
        with self.lock, self._connect() as conn:
            # Auto-reset older table schemas if an earlier local_chat.db exists
            user_cols = [r[1] for r in conn.execute("PRAGMA table_info(users)").fetchall()]
            if user_cols and ("username" not in user_cols or "password_hash" not in user_cols):
                conn.execute("DROP TABLE users")

            msg_cols = [r[1] for r in conn.execute("PRAGMA table_info(messages)").fetchall()]
            if msg_cols and not {"room", "sender", "content", "timestamp"}.issubset(set(msg_cols)):
                conn.execute("DROP TABLE messages")

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    username TEXT PRIMARY KEY,
                    password_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    room TEXT NOT NULL,
                    sender TEXT NOT NULL,
                    content TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def register_user(self, username, password):
        username = username.strip()
        if len(username) < 3 or len(password) < 4:
            return False, "Username needs 3+ chars and password needs 4+ chars."

        with self.lock, self._connect() as conn:
            cur = conn.execute(
                "SELECT 1 FROM users WHERE LOWER(username) = LOWER(?)", (username,)
            )
            if cur.fetchone():
                return False, "That username is already taken."

            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (username, hash_password(password), now),
            )
            conn.commit()
        return True, "Account created! You can log in now."

    def verify_user(self, username, password):
        with self.lock, self._connect() as conn:
            cur = conn.execute(
                "SELECT username, password_hash FROM users WHERE LOWER(username) = LOWER(?)",
                (username.strip(),),
            )
            row = cur.fetchone()
            if not row:
                return False, None
            if row[1] == hash_password(password):
                return True, row[0]
            return False, None

    def save_message(self, room, sender, content, timestamp):
        with self.lock, self._connect() as conn:
            conn.execute(
                "INSERT INTO messages (room, sender, content, timestamp) VALUES (?, ?, ?, ?)",
                (room, sender, content, timestamp),
            )
            conn.commit()

    def fetch_recent_messages(self, room, limit=50):
        with self.lock, self._connect() as conn:
            cur = conn.execute(
                """
                SELECT sender, content, timestamp
                FROM messages
                WHERE room = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (room, limit),
            )
            rows = cur.fetchall()
        rows.reverse()
        return rows

    def get_all_rooms(self):
        defaults = ["General", "Python-Help", "Project-Talk"]
        with self.lock, self._connect() as conn:
            cur = conn.execute("SELECT DISTINCT room FROM messages")
            saved = [r[0] for r in cur.fetchall()]
        combined = defaults[:]
        for r in saved:
            if r not in combined:
                combined.append(r)
        return combined


class LocalChatServer:
    """Lightweight multi-client TCP server running in the background."""

    def __init__(self, host, port, db):
        self.host = host
        self.port = port
        self.db = db
        self.clients = {}  # conn -> {"user": str, "room": str}
        self.lock = threading.Lock()
        self.server_sock = None

    def start(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind((self.host, self.port))
            sock.listen(20)
            self.server_sock = sock
            threading.Thread(target=self._accept_loop, daemon=True).start()
            return True
        except OSError:
            # Another window is already hosting the local TCP server
            sock.close()
            return False

    def _accept_loop(self):
        while True:
            try:
                conn, _ = self.server_sock.accept()
                threading.Thread(
                    target=self._handle_client, args=(conn,), daemon=True
                ).start()
            except OSError:
                break

    def _send_json(self, conn, payload):
        try:
            data = (json.dumps(payload) + "\n").encode("utf-8")
            conn.sendall(data)
        except OSError:
            self._remove_client(conn)

    def _broadcast_room(self, room, payload):
        with self.lock:
            targets = [c for c, info in self.clients.items() if info["room"] == room]
        for conn in targets:
            self._send_json(conn, payload)

    def _remove_client(self, conn):
        left_info = None
        with self.lock:
            if conn in self.clients:
                left_info = self.clients.pop(conn)
        try:
            conn.close()
        except OSError:
            pass

        if left_info:
            now = datetime.datetime.now().strftime("%H:%M")
            self._broadcast_room(
                left_info["room"],
                {
                    "type": "system",
                    "room": left_info["room"],
                    "text": f"{left_info['user']} left #{left_info['room']}",
                    "time": now,
                },
            )

    def _handle_client(self, conn):
        buffer = ""
        try:
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                buffer += chunk.decode("utf-8", errors="replace")
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    if not line.strip():
                        continue
                    self._process_packet(conn, json.loads(line))
        except (OSError, json.JSONDecodeError):
            pass
        finally:
            self._remove_client(conn)

    def _process_packet(self, conn, pkt):
        pkt_type = pkt.get("type")
        now = datetime.datetime.now().strftime("%H:%M")

        if pkt_type == "join":
            user = pkt.get("user", "Guest")
            new_room = pkt.get("room", "General")
            old_room = None

            with self.lock:
                if conn in self.clients:
                    old_room = self.clients[conn]["room"]
                self.clients[conn] = {"user": user, "room": new_room}

            if old_room and old_room != new_room:
                self._broadcast_room(
                    old_room,
                    {
                        "type": "system",
                        "room": old_room,
                        "text": f"{user} switched to #{new_room}",
                        "time": now,
                    },
                )

            history = self.db.fetch_recent_messages(new_room)
            self._send_json(
                conn, {"type": "history", "room": new_room, "messages": history}
            )
            self._broadcast_room(
                new_room,
                {
                    "type": "system",
                    "room": new_room,
                    "text": f"{user} joined #{new_room}",
                    "time": now,
                },
            )

        elif pkt_type == "chat":
            with self.lock:
                info = self.clients.get(conn)
            if not info:
                return
            room = info["room"]
            user = info["user"]
            clean_text = parse_emojis(pkt.get("text", "").strip())
            if not clean_text:
                return

            self.db.save_message(room, user, clean_text, now)
            self._broadcast_room(
                room,
                {
                    "type": "chat",
                    "room": room,
                    "user": user,
                    "text": clean_text,
                    "time": now,
                },
            )


class ChatAppUI:
    """Tkinter GUI featuring an integrated Auth Card and Multi-Room Chat Interface."""

    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.username = None
        self.current_room = "General"
        self.sock = None
        self.connected = False

        self.root.title("PulseChat — Multi-Room Messenger")
        self.root.geometry("820x560")
        self.root.minsize(720, 480)
        self.root.configure(bg=THEME["bg_main"])

        self.show_auth_screen()

    def _clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # 1. INTEGRATED LOGIN & REGISTRATION SCREEN
    def show_auth_screen(self):
        self._clear_window()

        wrapper = tk.Frame(self.root, bg=THEME["bg_main"])
        wrapper.pack(expand=True, fill="both")

        # Centered Authentication Card
        card = tk.Frame(
            wrapper,
            bg=THEME["bg_card"],
            padx=36,
            pady=32,
            highlightbackground=THEME["border"],
            highlightthickness=1,
        )
        card.place(relx=0.5, rely=0.5, anchor="center", width=400)

        # App Badge & Title
        tk.Label(
            card,
            text="💬 PulseChat",
            font=("Segoe UI", 22, "bold"),
            fg=THEME["text_primary"],
            bg=THEME["bg_card"],
        ).pack(pady=(0, 4))

        tk.Label(
            card,
            text="Sign in or create an account to join chat rooms",
            font=("Segoe UI", 10),
            fg=THEME["text_muted"],
            bg=THEME["bg_card"],
        ).pack(pady=(0, 22))

        # Username Field
        tk.Label(
            card,
            text="Username",
            font=("Segoe UI", 10, "bold"),
            fg=THEME["text_primary"],
            bg=THEME["bg_card"],
            anchor="w",
        ).pack(fill="x", pady=(0, 4))

        self.user_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            bg=THEME["bg_input"],
            fg=THEME["text_primary"],
            insertbackground=THEME["text_primary"],
            relief="flat",
            bd=8,
        )
        self.user_entry.pack(fill="x", pady=(0, 14))
        self.user_entry.focus_set()

        # Password Field
        pw_header = tk.Frame(card, bg=THEME["bg_card"])
        pw_header.pack(fill="x", pady=(0, 4))

        tk.Label(
            pw_header,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            fg=THEME["text_primary"],
            bg=THEME["bg_card"],
        ).pack(side="left")

        self.show_pw_var = tk.BooleanVar(value=False)
        tk.Checkbutton(
            pw_header,
            text="Show",
            variable=self.show_pw_var,
            command=self._toggle_password,
            font=("Segoe UI", 9),
            fg=THEME["text_muted"],
            bg=THEME["bg_card"],
            activebackground=THEME["bg_card"],
            activeforeground=THEME["text_primary"],
            selectcolor=THEME["bg_input"],
            cursor="hand2",
        ).pack(side="right")

        self.pass_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            show="•",
            bg=THEME["bg_input"],
            fg=THEME["text_primary"],
            insertbackground=THEME["text_primary"],
            relief="flat",
            bd=8,
        )
        self.pass_entry.pack(fill="x", pady=(0, 10))
        self.pass_entry.bind("<Return>", lambda _: self._handle_login())

        # Inline Status Feedback Label
        self.auth_status = tk.Label(
            card,
            text="",
            font=("Segoe UI", 9),
            fg="#f87171",
            bg=THEME["bg_card"],
            wraplength=320,
        )
        self.auth_status.pack(fill="x", pady=(0, 14))

        # Login & Register Buttons directly below Username and Password
        btn_row = tk.Frame(card, bg=THEME["bg_card"])
        btn_row.pack(fill="x")

        login_btn = tk.Button(
            btn_row,
            text="Login",
            font=("Segoe UI", 10, "bold"),
            bg=THEME["accent"],
            fg="white",
            activebackground=THEME["accent_hover"],
            activeforeground="white",
            relief="flat",
            pady=9,
            cursor="hand2",
            command=self._handle_login,
        )
        login_btn.pack(side="left", expand=True, fill="x", padx=(0, 6))

        register_btn = tk.Button(
            btn_row,
            text="Register",
            font=("Segoe UI", 10, "bold"),
            bg=THEME["success"],
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            relief="flat",
            pady=9,
            cursor="hand2",
            command=self._handle_register,
        )
        register_btn.pack(side="right", expand=True, fill="x", padx=(6, 0))

    def _toggle_password(self):
        self.pass_entry.config(show="" if self.show_pw_var.get() else "•")

    def _handle_register(self):
        uname = self.user_entry.get().strip()
        pw = self.pass_entry.get().strip()
        ok, msg = self.db.register_user(uname, pw)
        self.auth_status.config(
            text=msg,
            fg=THEME["success"] if ok else "#f87171",
        )

    def _handle_login(self):
        uname = self.user_entry.get().strip()
        pw = self.pass_entry.get().strip()
        if not uname or not pw:
            self.auth_status.config(
                text="Please enter both username and password.", fg="#f87171"
            )
            return

        ok, real_name = self.db.verify_user(uname, pw)
        if not ok:
            self.auth_status.config(
                text="Invalid username or password.", fg="#f87171"
            )
            return

        self.username = real_name
        if not self._connect_to_server():
            self.auth_status.config(
                text="Could not connect to local chat server.", fg="#f87171"
            )
            return

        self.show_chat_screen()

    # 2. SOCKET CONNECTION & LISTENER
    def _connect_to_server(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((HOST, PORT))
            self.connected = True
            threading.Thread(target=self._listen_server, daemon=True).start()
            return True
        except OSError:
            return False

    def _send_packet(self, payload):
        if not self.connected or not self.sock:
            return
        try:
            self.sock.sendall((json.dumps(payload) + "\n").encode("utf-8"))
        except OSError:
            self.connected = False

    def _listen_server(self):
        buffer = ""
        while self.connected:
            try:
                chunk = self.sock.recv(4096)
                if not chunk:
                    break
                buffer += chunk.decode("utf-8", errors="replace")
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    if line.strip():
                        pkt = json.loads(line)
                        self.root.after(0, self._handle_incoming_packet, pkt)
            except (OSError, json.JSONDecodeError):
                break
        self.connected = False

    # 3. MAIN CHAT INTERFACE
    def show_chat_screen(self):
        self._clear_window()

        # Left Sidebar (Rooms & Profile)
        sidebar = tk.Frame(self.root, bg=THEME["bg_card"], width=210)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="💬 PulseChat",
            font=("Segoe UI", 15, "bold"),
            fg=THEME["text_primary"],
            bg=THEME["bg_card"],
        ).pack(anchor="w", padx=16, pady=(16, 2))

        tk.Label(
            sidebar,
            text=f"● Online: {self.username}",
            font=("Segoe UI", 9, "bold"),
            fg=THEME["success"],
            bg=THEME["bg_card"],
        ).pack(anchor="w", padx=16, pady=(0, 16))

        tk.Label(
            sidebar,
            text="CHANNELS",
            font=("Segoe UI", 9, "bold"),
            fg=THEME["text_muted"],
            bg=THEME["bg_card"],
        ).pack(anchor="w", padx=16, pady=(0, 6))

        self.rooms_frame = tk.Frame(sidebar, bg=THEME["bg_card"])
        self.rooms_frame.pack(fill="x", padx=10)

        self.room_list = self.db.get_all_rooms()
        self._render_room_buttons()

        tk.Button(
            sidebar,
            text="+ Create Room",
            font=("Segoe UI", 9, "bold"),
            bg=THEME["bg_input"],
            fg=THEME["text_primary"],
            relief="flat",
            pady=6,
            cursor="hand2",
            command=self._create_new_room,
        ).pack(fill="x", padx=14, pady=12)

        tk.Button(
            sidebar,
            text="Logout",
            font=("Segoe UI", 9),
            bg="#7f1d1d",
            fg="#fecaca",
            relief="flat",
            pady=6,
            cursor="hand2",
            command=self._logout,
        ).pack(side="bottom", fill="x", padx=14, pady=14)

        # Right Main Chat Area
        main_area = tk.Frame(self.root, bg=THEME["bg_main"])
        main_area.pack(side="right", expand=True, fill="both")

        # Room Header Bar
        header = tk.Frame(main_area, bg=THEME["bg_card"], height=52)
        header.pack(fill="x")
        header.pack_propagate(False)

        self.room_title_lbl = tk.Label(
            header,
            text=f"# {self.current_room}",
            font=("Segoe UI", 13, "bold"),
            fg=THEME["text_primary"],
            bg=THEME["bg_card"],
        )
        self.room_title_lbl.pack(side="left", padx=18)

        tk.Label(
            header,
            text="Shortcuts: :smile: :thumbsup: :heart: :rocket: :party:",
            font=("Segoe UI", 8),
            fg=THEME["text_muted"],
            bg=THEME["bg_card"],
        ).pack(side="right", padx=16)

        # Chat History Feed
        feed_frame = tk.Frame(main_area, bg=THEME["bg_chat"], padx=12, pady=10)
        feed_frame.pack(expand=True, fill="both")

        scrollbar = tk.Scrollbar(feed_frame)
        scrollbar.pack(side="right", fill="y")

        self.chat_box = tk.Text(
            feed_frame,
            bg=THEME["bg_chat"],
            fg=THEME["text_primary"],
            font=("Segoe UI", 10),
            wrap="word",
            state="disabled",
            relief="flat",
            yscrollcommand=scrollbar.set,
            padx=8,
            pady=6,
        )
        self.chat_box.pack(expand=True, fill="both")
        scrollbar.config(command=self.chat_box.yview)

        # Color tags for different message roles
        self.chat_box.tag_config(
            "time", foreground=THEME["text_muted"], font=("Segoe UI", 8)
        )
        self.chat_box.tag_config(
            "self", foreground=THEME["self_msg"], font=("Segoe UI", 10, "bold")
        )
        self.chat_box.tag_config(
            "other", foreground=THEME["success"], font=("Segoe UI", 10, "bold")
        )
        self.chat_box.tag_config(
            "system", foreground=THEME["sys_msg"], font=("Segoe UI", 9, "italic")
        )

        # Emoji Quick-Insert Toolbar
        emoji_bar = tk.Frame(main_area, bg=THEME["bg_main"], padx=12)
        emoji_bar.pack(fill="x", pady=(4, 0))

        for emoji_char in ["😊", "👍", "❤️", "🚀", "🎉", "😂"]:
            tk.Button(
                emoji_bar,
                text=emoji_char,
                font=("Segoe UI", 10),
                bg=THEME["bg_card"],
                fg=THEME["text_primary"],
                relief="flat",
                width=3,
                cursor="hand2",
                command=lambda e=emoji_char: self._insert_emoji(e),
            ).pack(side="left", padx=2)

        # Message Input & Send Bar
        input_bar = tk.Frame(main_area, bg=THEME["bg_main"], padx=12, pady=10)
        input_bar.pack(fill="x")

        self.msg_entry = tk.Entry(
            input_bar,
            font=("Segoe UI", 11),
            bg=THEME["bg_input"],
            fg=THEME["text_primary"],
            insertbackground=THEME["text_primary"],
            relief="flat",
            bd=8,
        )
        self.msg_entry.pack(side="left", expand=True, fill="x", padx=(0, 8))
        self.msg_entry.bind("<Return>", lambda _: self._send_message())
        self.msg_entry.focus_set()

        tk.Button(
            input_bar,
            text="Send ➤",
            font=("Segoe UI", 10, "bold"),
            bg=THEME["accent"],
            fg="white",
            activebackground=THEME["accent_hover"],
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=8,
            cursor="hand2",
            command=self._send_message,
        ).pack(side="right")

        # Join default room
        self._send_packet(
            {"type": "join", "user": self.username, "room": self.current_room}
        )

    def _render_room_buttons(self):
        for w in self.rooms_frame.winfo_children():
            w.destroy()

        for r in self.room_list:
            active = r == self.current_room
            tk.Button(
                self.rooms_frame,
                text=f"# {r}",
                font=("Segoe UI", 10, "bold" if active else "normal"),
                bg=THEME["accent"] if active else THEME["bg_card"],
                fg="white" if active else THEME["text_muted"],
                anchor="w",
                relief="flat",
                padx=10,
                pady=6,
                cursor="hand2",
                command=lambda room_name=r: self._switch_room(room_name),
            ).pack(fill="x", pady=2)

    def _switch_room(self, room_name):
        if room_name == self.current_room:
            return
        self.current_room = room_name
        self.room_title_lbl.config(text=f"# {self.current_room}")
        self._render_room_buttons()
        self._send_packet(
            {"type": "join", "user": self.username, "room": self.current_room}
        )

    def _create_new_room(self):
        name = simpledialog.askstring(
            "New Room", "Enter new room name:", parent=self.root
        )
        if not name:
            return
        clean = name.strip().replace(" ", "-")
        if clean and clean not in self.room_list:
            self.room_list.append(clean)
        self._switch_room(clean)

    def _insert_emoji(self, emoji_char):
        self.msg_entry.insert(tk.END, emoji_char)
        self.msg_entry.focus_set()

    def _send_message(self):
        text = self.msg_entry.get().strip()
        if not text:
            return
        self.msg_entry.delete(0, tk.END)
        self._send_packet({"type": "chat", "text": text})

    def _append_line(self, timestamp, sender, text, tag):
        self.chat_box.config(state="normal")
        self.chat_box.insert(tk.END, f"[{timestamp}] ", "time")
        if tag == "system":
            self.chat_box.insert(tk.END, f"{text}\n", "system")
        else:
            self.chat_box.insert(tk.END, f"{sender}: ", tag)
            self.chat_box.insert(tk.END, f"{text}\n")
        self.chat_box.see(tk.END)
        self.chat_box.config(state="disabled")

    def _handle_incoming_packet(self, pkt):
        pkt_type = pkt.get("type")
        if pkt_type == "history":
            self.chat_box.config(state="normal")
            self.chat_box.delete("1.0", tk.END)
            self.chat_box.config(state="disabled")
            for sender, content, ts in pkt.get("messages", []):
                role = "self" if sender == self.username else "other"
                self._append_line(ts, sender, content, role)

        elif pkt_type == "system":
            self._append_line(pkt.get("time", ""), "", pkt.get("text", ""), "system")

        elif pkt_type == "chat":
            sender = pkt.get("user", "Unknown")
            role = "self" if sender == self.username else "other"
            self._append_line(pkt.get("time", ""), sender, pkt.get("text", ""), role)
            if sender != self.username and not self.root.focus_displayof():
                self.root.bell()

    def _logout(self):
        self.connected = False
        if self.sock:
            try:
                self.sock.close()
            except OSError:
                pass
        self.username = None
        self.show_auth_screen()


def main():
    db = DatabaseManager(DB_FILE)
    server = LocalChatServer(HOST, PORT, db)
    server.start()

    root = tk.Tk()
    ChatAppUI(root, db)
    root.mainloop()


if __name__ == "__main__":
    main()