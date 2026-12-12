import datetime
import hashlib
import socket
import sqlite3
import threading
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

ADDR = ("127.0.0.1", 5577)
DB_NAME = "local_chat.db"

EMOJI_MAP = {
    ":smile:": "😄",
    ":grin:": "😁",
    ":joy:": "😂",
    ":wink:": "😉",
    ":thumbsup:": "👍",
    ":heart:": "❤️",
    ":fire:": "🔥",
    ":rocket:": "🚀",
}


def swap_emojis(text):
    for key, val in EMOJI_MAP.items():
        text = text.replace(key, val)
    return text


def hash_secret(pw):
    return hashlib.sha256(pw.encode("utf-8")).hexdigest()


def open_db():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def init_db():
    with open_db() as con:
        con.execute("CREATE TABLE IF NOT EXISTS users (name TEXT PRIMARY KEY, pw TEXT NOT NULL)")
        con.execute(
            "CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY AUTOINCREMENT, room TEXT NOT NULL, msg TEXT NOT NULL)"
        )


def register_user(name, pw):
    try:
        with open_db() as con:
            con.execute("INSERT INTO users (name, pw) VALUES (?, ?)", (name, hash_secret(pw)))
        return True, "Registered! You can chat now."
    except sqlite3.IntegrityError:
        return False, "Name already exists."


def verify_user(name, pw):
    with open_db() as con:
        row = con.execute("SELECT pw FROM users WHERE name = ?", (name,)).fetchone()
    return bool(row and row[0] == hash_secret(pw))


def save_msg(room, msg):
    with open_db() as con:
        con.execute("INSERT INTO logs (room, msg) VALUES (?, ?)", (room, msg))


def get_logs(room, limit=50):
    with open_db() as con:
        rows = con.execute("SELECT msg FROM logs WHERE room = ? ORDER BY id DESC LIMIT ?", (room, limit)).fetchall()
    return [r[0] for r in reversed(rows)]


class MiniServer:
    def __init__(self):
        self.peers = []  # [socket, room_name]
        self.lock = threading.Lock()

    def start(self):
        threading.Thread(target=self._serve, daemon=True).start()

    def _send_room(self, room, raw):
        with self.lock:
            for sock, active_room in list(self.peers):
                if active_room == room:
                    try:
                        sock.sendall((raw + "\n").encode("utf-8"))
                    except OSError:
                        pass

    def _serve(self):
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            srv.bind(ADDR)
            srv.listen(10)
            while True:
                conn, _ = srv.accept()
                threading.Thread(target=self._client_handler, args=(conn,), daemon=True).start()
        except OSError:
            # port probably already in use by another instance
            pass
        finally:
            srv.close()

    def _client_handler(self, conn):
        item = [conn, "General"]
        with self.lock:
            self.peers.append(item)

        buf = ""
        try:
            while True:
                chunk = conn.recv(2048)
                if not chunk:
                    break
                buf += chunk.decode("utf-8")
                while "\n" in buf:
                    line, buf = buf.split("\n", 1)
                    parts = line.split("|", 3)
                    if len(parts) < 4:
                        continue
                    kind, room, user, content = parts
                    now = datetime.datetime.now().strftime("%H:%M")
                    if kind == "JOIN":
                        item[1] = room
                        self._send_room(room, f"MSG|{room}|[{now}] {user} joined #{room}")
                    elif kind == "SAY":
                        formatted = f"[{now}] {user}: {swap_emojis(content)}"
                        save_msg(room, formatted)
                        self._send_room(room, f"MSG|{room}|{formatted}")
        except OSError:
            pass
        finally:
            with self.lock:
                if item in self.peers:
                    self.peers.remove(item)
            conn.close()


class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat Room")
        self.root.geometry("580x440")
        init_db()

        self.srv = MiniServer()
        self.srv.start()

        self.user = None
        self.room = "General"
        self.sock = None

        if not self._auth():
            self.root.destroy()
            return

        self._ui()
        self._connect()
        self._load_room()

    def _auth(self):
        while True:
            mode = simpledialog.askstring("Auth", "Type 'login' or 'register':", parent=self.root)
            if mode is None:
                return False
            mode = mode.strip().lower()
            user = simpledialog.askstring("Username", "Username:", parent=self.root)
            pw = simpledialog.askstring("Password", "Password:", show="*", parent=self.root)
            if not user or not pw:
                messagebox.showwarning("Info", "Username and password required.")
                continue
            user = user.strip()
            if mode == "register":
                ok, text = register_user(user, pw)
                messagebox.showinfo("Register", text)
                if ok:
                    self.user = user
                    return True
            elif mode == "login":
                if verify_user(user, pw):
                    self.user = user
                    return True
                messagebox.showerror("Login", "Wrong username or password.")
            else:
                messagebox.showinfo("Auth", "Enter login or register.")

    def _ui(self):
        top = ttk.Frame(self.root, padding=8)
        top.pack(fill=tk.X)

        ttk.Label(top, text=f"{self.user}  |  Room:").pack(side=tk.LEFT)
        self.room_var = tk.StringVar(value=self.room)
        self.room_cb = ttk.Combobox(top, textvariable=self.room_var, values=["General", "Python", "Random"], width=14)
        self.room_cb.pack(side=tk.LEFT, padx=5)
        self.room_cb.bind("<<ComboboxSelected>>", lambda _e: self._switch_room())

        ttk.Button(top, text="New Room", command=self._make_room).pack(side=tk.LEFT, padx=4)

        self.msgs = tk.Text(self.root, state=tk.DISABLED, wrap=tk.WORD, height=17)
        self.msgs.pack(fill=tk.BOTH, expand=True, padx=8, pady=4)

        bot = ttk.Frame(self.root, padding=8)
        bot.pack(fill=tk.X)

        self.input_var = tk.StringVar()
        box = ttk.Entry(bot, textvariable=self.input_var, width=48)
        box.pack(side=tk.LEFT, padx=(0, 6))
        box.bind("<Return>", lambda _e: self._send())

        ttk.Button(bot, text="Send", command=self._send).pack(side=tk.LEFT)

    def _append(self, text, notify=False):
        self.msgs.config(state=tk.NORMAL)
        self.msgs.insert(tk.END, text + "\n")
        self.msgs.see(tk.END)
        self.msgs.config(state=tk.DISABLED)

        # pop an alert only if the window isn't focused
        if notify and self.root.focus_displayof() is None:
            self.root.bell()
            messagebox.showinfo("New Message", text)

    def _load_room(self):
        self.msgs.config(state=tk.NORMAL)
        self.msgs.delete("1.0", tk.END)
        self.msgs.config(state=tk.DISABLED)
        for line in get_logs(self.room):
            self._append(line)

    def _make_room(self):
        name = simpledialog.askstring("New Room", "Room name:", parent=self.root)
        if name and name.strip():
            clean = name.strip()
            vals = list(self.room_cb["values"])
            if clean not in vals:
                vals.append(clean)
                self.room_cb["values"] = vals
            self.room_var.set(clean)
            self._switch_room()

    def _switch_room(self):
        self.room = self.room_var.get().strip() or "General"
        self._load_room()
        self._write_sock(f"JOIN|{self.room}|{self.user}|joined")

    def _write_sock(self, raw):
        if self.sock:
            try:
                self.sock.sendall((raw + "\n").encode("utf-8"))
            except OSError:
                pass

    def _connect(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect(ADDR)
        self._write_sock(f"JOIN|{self.room}|{self.user}|joined")
        threading.Thread(target=self._listen, daemon=True).start()

    def _listen(self):
        buf = ""
        while True:
            try:
                data = self.sock.recv(2048)
                if not data:
                    break
                buf += data.decode("utf-8")
                while "\n" in buf:
                    line, buf = buf.split("\n", 1)
                    parts = line.split("|", 2)
                    if len(parts) == 3 and parts[0] == "MSG" and parts[1] == self.room:
                        msg_line = parts[2]
                        self.root.after(0, lambda m=msg_line: self._append(m, notify=True))
            except OSError:
                break

    def _send(self):
        txt = self.input_var.get().strip()
        if not txt:
            return
        self.input_var.set("")
        self._write_sock(f"SAY|{self.room}|{self.user}|{txt}")


if __name__ == "__main__":
    win = tk.Tk()
    ChatApp(win)
    win.mainloop()