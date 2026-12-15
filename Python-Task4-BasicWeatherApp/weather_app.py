import datetime
import io
import os
import threading
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import requests

# Read API key from environment variable so we don't expose secrets on GitHub
API_KEY = os.getenv("OPENWEATHER_API_KEY", "api_key_here")

# Color palette for the dark UI
BG_DARK = "#0f172a"
CARD_BG = "#1e293b"
FIELD_BG = "#334155"
PANEL_BG = "#0b1120"
ACCENT = "#6366f1"
ACCENT_HOVER = "#4f46e5"
GREEN = "#10b981"
SKY = "#38bdf8"
AMBER = "#f59e0b"
RED = "#f87171"
WHITE = "#f8fafc"
GRAY = "#94a3b8"


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SkyPulse — Live Weather & 5-Day Forecast")
        self.root.geometry("940x650")
        self.root.minsize(820, 580)
        self.root.configure(bg=BG_DARK)

        self.units = "metric"
        self.weather_icon = None
        self.city_text = tk.StringVar(value="Hyderabad")

        self.setup_table_style()
        self.build_ui()

        if API_KEY and API_KEY != "api_key":
            self.get_weather()

    def setup_table_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=PANEL_BG,
            foreground=WHITE,
            fieldbackground=PANEL_BG,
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

    def build_ui(self):
        # Top title bar
        header = tk.Frame(self.root, bg=CARD_BG, height=56)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(
            header,
            text="🌤️ SkyPulse — Live Weather & 5-Day Forecast",
            font=("Segoe UI", 15, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(side=tk.LEFT, padx=20)

        tk.Label(
            header,
            text="OIBSIP Python Internship • Task 4",
            font=("Segoe UI", 9),
            fg=GRAY,
            bg=CARD_BG,
        ).pack(side=tk.RIGHT, padx=20)

        # Main workspace
        body = tk.Frame(self.root, bg=BG_DARK, padx=18, pady=14)
        body.pack(fill=tk.BOTH, expand=True)

        # Search and quick buttons card
        search_box = tk.Frame(
            body,
            bg=CARD_BG,
            padx=16,
            pady=12,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
        )
        search_box.pack(fill=tk.X, pady=(0, 12))

        search_row = tk.Frame(search_box, bg=CARD_BG)
        search_row.pack(fill=tk.X)

        tk.Label(
            search_row,
            text="City / ZIP:",
            font=("Segoe UI", 10, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(side=tk.LEFT)

        city_entry = tk.Entry(
            search_row,
            textvariable=self.city_text,
            font=("Segoe UI", 11),
            bg=FIELD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=7,
            width=25,
        )
        city_entry.pack(side=tk.LEFT, padx=8)
        city_entry.bind("<Return>", lambda _: self.get_weather())
        city_entry.focus_set()

        tk.Button(
            search_row,
            text="🔍 Get Weather",
            font=("Segoe UI", 9, "bold"),
            bg=ACCENT,
            fg="white",
            activebackground=ACCENT_HOVER,
            activeforeground="white",
            relief="flat",
            padx=14,
            pady=7,
            cursor="hand2",
            command=self.get_weather,
        ).pack(side=tk.LEFT, padx=4)

        tk.Button(
            search_row,
            text="📍 Detect City",
            font=("Segoe UI", 9, "bold"),
            bg=GREEN,
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2",
            command=self.find_my_city,
        ).pack(side=tk.LEFT, padx=4)

        self.unit_btn = tk.Button(
            search_row,
            text="Switch to °F",
            font=("Segoe UI", 9, "bold"),
            bg=FIELD_BG,
            fg=WHITE,
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2",
            command=self.switch_units,
        )
        self.unit_btn.pack(side=tk.RIGHT)

        # Quick city shortcuts + status label
        chips_row = tk.Frame(search_box, bg=CARD_BG)
        chips_row.pack(fill=tk.X, pady=(10, 0))

        tk.Label(
            chips_row,
            text="Quick Cities:",
            font=("Segoe UI", 8, "bold"),
            fg=GRAY,
            bg=CARD_BG,
        ).pack(side=tk.LEFT, padx=(0, 6))

        for name in ["Hyderabad", "Delhi", "Mumbai", "Bengaluru", "London", "New York"]:
            tk.Button(
                chips_row,
                text=name,
                font=("Segoe UI", 8),
                bg=FIELD_BG,
                fg=WHITE,
                relief="flat",
                padx=8,
                pady=2,
                cursor="hand2",
                command=lambda c=name: self.search_preset(c),
            ).pack(side=tk.LEFT, padx=3)

        self.status_text = tk.StringVar(value="Type a city name or ZIP code and press Get Weather.")
        self.status_lbl = tk.Label(
            chips_row,
            textvariable=self.status_text,
            font=("Segoe UI", 9),
            fg=SKY,
            bg=CARD_BG,
        )
        self.status_lbl.pack(side=tk.RIGHT)

        # Current weather summary card
        current_box = tk.Frame(
            body,
            bg=CARD_BG,
            padx=20,
            pady=16,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
        )
        current_box.pack(fill=tk.X, pady=(0, 12))

        left_info = tk.Frame(current_box, bg=CARD_BG)
        left_info.pack(side=tk.LEFT)

        self.icon_lbl = tk.Label(left_info, bg=CARD_BG)
        self.icon_lbl.pack(side=tk.LEFT, padx=(0, 14))

        temp_info = tk.Frame(left_info, bg=CARD_BG)
        temp_info.pack(side=tk.LEFT)

        self.city_lbl = tk.Label(
            temp_info,
            text="No city selected yet",
            font=("Segoe UI", 14, "bold"),
            fg=WHITE,
            bg=CARD_BG,
            anchor="w",
        )
        self.city_lbl.pack(anchor="w")

        self.temp_lbl = tk.Label(
            temp_info,
            text="--.-°C",
            font=("Segoe UI", 28, "bold"),
            fg=SKY,
            bg=CARD_BG,
            anchor="w",
        )
        self.temp_lbl.pack(anchor="w")

        self.summary_text = tk.StringVar(value="Condition: --  |  Feels Like: --")
        tk.Label(
            temp_info,
            textvariable=self.summary_text,
            font=("Segoe UI", 10),
            fg=GRAY,
            bg=CARD_BG,
            anchor="w",
        ).pack(anchor="w")

        # Detail tiles on the right
        grid_box = tk.Frame(current_box, bg=CARD_BG)
        grid_box.pack(side=tk.RIGHT)

        self.stats = {
            "humidity": tk.StringVar(value="-- %"),
            "wind": tk.StringVar(value="-- m/s"),
            "pressure": tk.StringVar(value="-- hPa"),
            "visibility": tk.StringVar(value="-- km"),
            "sunrise": tk.StringVar(value="--:--"),
            "sunset": tk.StringVar(value="--:--"),
        }

        cards = [
            ("💧 Humidity", self.stats["humidity"], 0, 0),
            ("💨 Wind Speed", self.stats["wind"], 0, 1),
            ("🌡️ Pressure", self.stats["pressure"], 0, 2),
            ("👁️ Visibility", self.stats["visibility"], 1, 0),
            ("🌅 Sunrise", self.stats["sunrise"], 1, 1),
            ("🌇 Sunset", self.stats["sunset"], 1, 2),
        ]

        for heading, var, r, c in cards:
            tile = tk.Frame(
                grid_box,
                bg=PANEL_BG,
                padx=12,
                pady=8,
                highlightbackground=FIELD_BG,
                highlightthickness=1,
                width=128,
            )
            tile.grid(row=r, column=c, padx=4, pady=4, sticky="nsew")
            tile.pack_propagate(False)

            tk.Label(
                tile,
                text=heading,
                font=("Segoe UI", 8, "bold"),
                fg=GRAY,
                bg=PANEL_BG,
                anchor="w",
            ).pack(anchor="w")

            tk.Label(
                tile,
                textvariable=var,
                font=("Segoe UI", 10, "bold"),
                fg=WHITE,
                bg=PANEL_BG,
                anchor="w",
            ).pack(anchor="w", pady=(2, 0))

        # Bottom forecast tables
        bottom_row = tk.Frame(body, bg=BG_DARK)
        bottom_row.pack(fill=tk.BOTH, expand=True)

        # Short-term forecast table
        hourly_box = tk.Frame(
            bottom_row,
            bg=CARD_BG,
            padx=14,
            pady=12,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
        )
        hourly_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 7))

        tk.Label(
            hourly_box,
            text="⏱️ Upcoming 3-Hour Forecast",
            font=("Segoe UI", 10, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 8))

        self.hourly_table = ttk.Treeview(
            hourly_box, columns=("Time", "Temp", "Humidity", "Details"), show="headings", height=6
        )
        for col, width in [("Time", 130), ("Temp", 75), ("Humidity", 75), ("Details", 140)]:
            self.hourly_table.heading(col, text=col)
            self.hourly_table.column(col, width=width, anchor=tk.CENTER)
        self.hourly_table.pack(fill=tk.BOTH, expand=True)

        # 5-day forecast table
        daily_box = tk.Frame(
            bottom_row,
            bg=CARD_BG,
            padx=14,
            pady=12,
            highlightbackground=FIELD_BG,
            highlightthickness=1,
        )
        daily_box.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(7, 0))

        tk.Label(
            daily_box,
            text="📅 5-Day Weather Outlook",
            font=("Segoe UI", 10, "bold"),
            fg=WHITE,
            bg=CARD_BG,
        ).pack(anchor="w", pady=(0, 8))

        self.daily_table = ttk.Treeview(
            daily_box, columns=("Date", "Temp", "Wind", "Details"), show="headings", height=6
        )
        for col, width in [("Date", 110), ("Temp", 75), ("Wind", 80), ("Details", 145)]:
            self.daily_table.heading(col, text=col)
            self.daily_table.column(col, width=width, anchor=tk.CENTER)
        self.daily_table.pack(fill=tk.BOTH, expand=True)

    def show_error(self, msg):
        self.status_lbl.config(fg=RED)
        self.status_text.set(msg)

    def show_ok(self, msg):
        self.status_lbl.config(fg=GREEN)
        self.status_text.set(msg)

    def show_loading(self, msg):
        self.status_lbl.config(fg=AMBER)
        self.status_text.set(msg)

    def search_preset(self, city):
        self.city_text.set(city)
        self.get_weather()

    def switch_units(self):
        if self.units == "metric":
            self.units = "imperial"
            self.unit_btn.config(text="Switch to °C")
        else:
            self.units = "metric"
            self.unit_btn.config(text="Switch to °F")

        if self.city_text.get().strip():
            self.get_weather()

    def find_my_city(self):
        self.show_loading("Detecting your city...")

        def run():
            try:
                res = requests.get("https://ipinfo.io/json", timeout=8)
                city = res.json().get("city", "").strip()
                if city:
                    self.root.after(0, lambda: self.search_preset(city))
                else:
                    self.root.after(0, lambda: self.show_error("Couldn't find your city automatically."))
            except requests.RequestException:
                self.root.after(0, lambda: self.show_error("Couldn't check location right now."))

        threading.Thread(target=run, daemon=True).start()

    def get_weather(self):
        query = self.city_text.get().strip()
        if not query:
            self.show_error("Enter a city name or ZIP code first.")
            return

        if not API_KEY or API_KEY == "api_key":
            self.show_error("Set OPENWEATHER_API_KEY in PowerShell first to fetch live weather.")
            return

        self.show_loading(f"Loading weather for {query}...")
        selected_units = self.units

        def run():
            try:
                now_res = requests.get(
                    "https://api.openweathermap.org/data/2.5/weather",
                    params={"q": query, "appid": API_KEY, "units": selected_units},
                    timeout=10,
                )
                now_data = now_res.json()
                if now_res.status_code != 200:
                    msg = now_data.get("message", "Could not find location").capitalize()
                    self.root.after(0, lambda: self.show_error(msg))
                    return

                fc_res = requests.get(
                    "https://api.openweathermap.org/data/2.5/forecast",
                    params={"q": query, "appid": API_KEY, "units": selected_units},
                    timeout=10,
                )
                fc_data = fc_res.json() if fc_res.status_code == 200 else {}

                icon_id = now_data["weather"][0].get("icon")
                raw_icon = None
                if icon_id:
                    img_res = requests.get(
                        f"https://openweathermap.org/img/wn/{icon_id}@2x.png", timeout=8
                    )
                    if img_res.status_code == 200:
                        raw_icon = img_res.content

                self.root.after(
                    0,
                    lambda: self.display_weather(query, selected_units, now_data, fc_data, raw_icon),
                )
            except requests.exceptions.Timeout:
                self.root.after(0, lambda: self.show_error("The request timed out. Try again."))
            except requests.RequestException:
                self.root.after(0, lambda: self.show_error("Network error while fetching weather."))

        threading.Thread(target=run, daemon=True).start()

    def display_weather(self, query, units, now_data, fc_data, raw_icon):
        deg = "°C" if units == "metric" else "°F"
        wind_unit = "m/s" if units == "metric" else "mph"

        city = now_data.get("name", query)
        country = now_data.get("sys", {}).get("country", "")
        title = f"{city}, {country}" if country else city

        main = now_data["main"]
        temp = main["temp"]
        feels = main["feels_like"]
        humidity = main["humidity"]
        pressure = main["pressure"]
        wind = now_data["wind"]["speed"]
        vis_km = now_data.get("visibility", 0) / 1000.0
        desc = now_data["weather"][0]["description"].title()

        # Format sunrise and sunset in the searched city's local time
        offset = now_data.get("timezone", 0)
        sunrise_ts = now_data.get("sys", {}).get("sunrise")
        sunset_ts = now_data.get("sys", {}).get("sunset")
        if sunrise_ts and sunset_ts:
            sr = datetime.datetime.fromtimestamp(
                sunrise_ts + offset, tz=datetime.timezone.utc
            ).strftime("%H:%M")
            ss = datetime.datetime.fromtimestamp(
                sunset_ts + offset, tz=datetime.timezone.utc
            ).strftime("%H:%M")
        else:
            sr, ss = "--:--", "--:--"

        if raw_icon:
            try:
                pil_img = Image.open(io.BytesIO(raw_icon)).resize((74, 74))
                self.weather_icon = ImageTk.PhotoImage(pil_img)
                self.icon_lbl.config(image=self.weather_icon)
            except Exception:
                pass

        self.city_lbl.config(text=title)
        self.temp_lbl.config(text=f"{temp:.1f}{deg}")
        self.summary_text.set(f"{desc}  •  Feels Like: {feels:.1f}{deg}")

        self.stats["humidity"].set(f"{humidity}%")
        self.stats["wind"].set(f"{wind} {wind_unit}")
        self.stats["pressure"].set(f"{pressure} hPa")
        self.stats["visibility"].set(f"{vis_km:.1f} km")
        self.stats["sunrise"].set(sr)
        self.stats["sunset"].set(ss)

        self.show_ok(f"Updated weather for {title}")

        for table in (self.hourly_table, self.daily_table):
            for row in table.get_children():
                table.delete(row)

        items = fc_data.get("list", [])
        for slot in items[:5]:
            self.hourly_table.insert(
                "",
                tk.END,
                values=(
                    slot.get("dt_txt", "")[5:16],
                    f"{slot['main']['temp']:.1f}{deg}",
                    f"{slot['main']['humidity']}%",
                    slot["weather"][0]["description"].capitalize(),
                ),
            )

        added_days = set()
        for slot in items:
            day = slot.get("dt_txt", "").split(" ")[0]
            if day and day not in added_days:
                added_days.add(day)
                self.daily_table.insert(
                    "",
                    tk.END,
                    values=(
                        day,
                        f"{slot['main']['temp']:.1f}{deg}",
                        f"{slot['wind']['speed']} {wind_unit}",
                        slot["weather"][0]["description"].capitalize(),
                    ),
                )
            if len(added_days) == 5:
                break


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
