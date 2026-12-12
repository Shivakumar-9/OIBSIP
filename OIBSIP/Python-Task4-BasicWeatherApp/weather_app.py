import io
import os
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import requests

# Set OPENWEATHER_API_KEY in your environment if you want to use your own key
WEATHER_KEY = os.getenv("OPENWEATHER_API_KEY", "api_key")


class MyWeatherApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Simple Weather App")
        self.window.geometry("640x510")
        self.unit_mode = "metric"
        self.icon_ref = None
        self.make_widgets()

    def make_widgets(self):
        top_bar = ttk.Frame(self.window, padding=10)
        top_bar.pack(fill=tk.X)

        ttk.Label(top_bar, text="City / ZIP:").pack(side=tk.LEFT)
        self.place_input = tk.StringVar()
        city_field = ttk.Entry(top_bar, textvariable=self.place_input, width=24)
        city_field.pack(side=tk.LEFT, padx=6)
        city_field.bind("<Return>", lambda _ev: self.fetch_weather())

        ttk.Button(top_bar, text="Get Weather", command=self.fetch_weather).pack(side=tk.LEFT, padx=3)
        self.toggle_btn = ttk.Button(top_bar, text="Switch to °F", command=self.toggle_units)
        self.toggle_btn.pack(side=tk.LEFT, padx=3)
        ttk.Button(top_bar, text="Detect City", command=self.detect_city).pack(side=tk.LEFT, padx=3)

        self.status_msg = tk.StringVar(value="Type a city name or ZIP code and press Get Weather.")
        self.status_lbl = tk.Label(self.window, textvariable=self.status_msg, fg="green")
        self.status_lbl.pack(pady=(0, 6))

        # Current weather box
        now_box = ttk.LabelFrame(self.window, text="Current Weather", padding=10)
        now_box.pack(fill=tk.X, padx=12, pady=4)

        self.img_lbl = ttk.Label(now_box)
        self.img_lbl.pack(side=tk.LEFT, padx=(0, 12))

        self.now_summary = tk.StringVar(value="No city selected yet.")
        ttk.Label(now_box, textvariable=self.now_summary, font=("Segoe UI", 10)).pack(side=tk.LEFT)

        # Short-term forecast table
        next_box = ttk.LabelFrame(self.window, text="Upcoming Forecast", padding=8)
        next_box.pack(fill=tk.X, padx=12, pady=5)
        self.next_tree = ttk.Treeview(next_box, columns=("Time", "Temp", "Details"), show="headings", height=3)
        for col in ("Time", "Temp", "Details"):
            self.next_tree.heading(col, text=col)
            self.next_tree.column(col, width=180, anchor=tk.CENTER)
        self.next_tree.pack(fill=tk.X)

        # 5-day outlook table
        days_box = ttk.LabelFrame(self.window, text="5-Day Outlook", padding=8)
        days_box.pack(fill=tk.BOTH, expand=True, padx=12, pady=5)
        self.days_tree = ttk.Treeview(days_box, columns=("Date", "Temp", "Details"), show="headings", height=5)
        for col in ("Date", "Temp", "Details"):
            self.days_tree.heading(col, text=col)
            self.days_tree.column(col, width=180, anchor=tk.CENTER)
        self.days_tree.pack(fill=tk.BOTH, expand=True)

    def set_error(self, msg):
        self.status_lbl.config(fg="red")
        self.status_msg.set(msg)

    def set_ok(self, msg):
        self.status_lbl.config(fg="green")
        self.status_msg.set(msg)

    def toggle_units(self):
        if self.unit_mode == "metric":
            self.unit_mode = "imperial"
            self.toggle_btn.config(text="Switch to °C")
        else:
            self.unit_mode = "metric"
            self.toggle_btn.config(text="Switch to °F")

        if self.place_input.get().strip():
            self.fetch_weather()

    def detect_city(self):
        try:
            r = requests.get("https://ipinfo.io/json", timeout=8)
            found_city = r.json().get("city", "").strip()
            if found_city:
                self.place_input.set(found_city)
                self.fetch_weather()
            else:
                self.set_error("Couldn't find your city automatically.")
        except requests.RequestException:
            self.set_error("Couldn't check location right now.")

    def load_icon(self, icon_code):
        if not icon_code:
            return
        try:
            r = requests.get(f"https://openweathermap.org/img/wn/{icon_code}@2x.png", timeout=8)
            if r.status_code == 200:
                pil_img = Image.open(io.BytesIO(r.content)).resize((56, 56))
                self.icon_ref = ImageTk.PhotoImage(pil_img)
                self.img_lbl.config(image=self.icon_ref)
        except Exception:
            pass

    def fetch_weather(self):
        query = self.place_input.get().strip()
        if not query:
            self.set_error("Enter a city name or ZIP code first.")
            return

        temp_unit = "°C" if self.unit_mode == "metric" else "°F"
        speed_unit = "m/s" if self.unit_mode == "metric" else "mph"

        try:
            current_resp = requests.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={"q": query, "appid": WEATHER_KEY, "units": self.unit_mode},
                timeout=10,
            )
            current_json = current_resp.json()
            if current_resp.status_code != 200:
                err_text = current_json.get("message", "Could not find location")
                self.set_error(err_text.capitalize())
                return

            forecast_resp = requests.get(
                "https://api.openweathermap.org/data/2.5/forecast",
                params={"q": query, "appid": WEATHER_KEY, "units": self.unit_mode},
                timeout=10,
            )
            forecast_json = forecast_resp.json()
        except requests.exceptions.Timeout:
            self.set_error("The request timed out. Try again.")
            return
        except requests.exceptions.RequestException:
            self.set_error("Network error while fetching weather.")
            return

        city_label = current_json.get("name", query)
        temp_val = current_json["main"]["temp"]
        hum_val = current_json["main"]["humidity"]
        wind_val = current_json["wind"]["speed"]
        sky_desc = current_json["weather"][0]["description"].capitalize()

        self.load_icon(current_json["weather"][0].get("icon"))
        self.now_summary.set(
            f"Location: {city_label}\n"
            f"Temperature: {temp_val:.1f}{temp_unit}  |  Humidity: {hum_val}%  |  Wind: {wind_val} {speed_unit}\n"
            f"Sky: {sky_desc}"
        )
        self.set_ok(f"Updated weather for {city_label}")

        for tree in (self.next_tree, self.days_tree):
            for row in tree.get_children():
                tree.delete(row)

        slots = forecast_json.get("list", []) if forecast_resp.status_code == 200 else []
        for item in slots[:2]:
            self.next_tree.insert(
                "",
                tk.END,
                values=(
                    item.get("dt_txt", ""),
                    f"{item['main']['temp']:.1f}{temp_unit}",
                    item["weather"][0]["description"].capitalize(),
                ),
            )

        seen_dates = set()
        for item in slots:
            day_str = item.get("dt_txt", "").split(" ")[0]
            if day_str and day_str not in seen_dates:
                seen_dates.add(day_str)
                self.days_tree.insert(
                    "",
                    tk.END,
                    values=(
                        day_str,
                        f"{item['main']['temp']:.1f}{temp_unit}",
                        item["weather"][0]["description"].capitalize(),
                    ),
                )
            if len(seen_dates) == 5:
                break


if __name__ == "__main__":
    root = tk.Tk()
    app = MyWeatherApp(root)
    root.mainloop()