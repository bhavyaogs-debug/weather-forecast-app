import tkinter as tk
from tkinter import messagebox
import requests
import geocoder
from PIL import Image, ImageTk
from io import BytesIO

# ==========================================
# OpenWeatherMap API Key
# ==========================================
API_KEY = "becf0269d5b609aab43e54c75b1d0f6f"


# ==========================================
# Get User Location Automatically
# ==========================================
def detect_location():
    try:
        g = geocoder.ip('me')
        return g.city
    except:
        return "Delhi"


# ==========================================
# Fetch Weather Data
# ==========================================
def fetch_weather(city):
    weather_url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(weather_url)

    if response.status_code == 200:
        data = response.json()

        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]

        wind_speed = data["wind"]["speed"]

        description = data["weather"][0]["description"]
        icon_code = data["weather"][0]["icon"]

        # Weather Icon
        icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)

        return {
            "city": city_name,
            "country": country,
            "temp": temperature,
            "feels_like": feels_like,
            "humidity": humidity,
            "wind": wind_speed,
            "description": description,
            "icon": icon_response.content
        }

    return None


# ==========================================
# Show Weather on GUI
# ==========================================
def show_weather():
    city = city_entry.get()

    if city.strip() == "":
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    weather = fetch_weather(city)

    if weather:

        result_text = (
            f"📍 Location: {weather['city']}, {weather['country']}\n\n"
            f"🌡 Temperature: {weather['temp']}°C\n"
            f"🤗 Feels Like: {weather['feels_like']}°C\n"
            f"💧 Humidity: {weather['humidity']}%\n"
            f"🌬 Wind Speed: {weather['wind']} m/s\n"
            f"☁ Condition: {weather['description'].title()}"
        )

        weather_info.config(text=result_text)

        # Display weather icon
        image_data = weather["icon"]

        image = Image.open(BytesIO(image_data))
        image = image.resize((120, 120))

        photo = ImageTk.PhotoImage(image)

        weather_icon.config(image=photo)
        weather_icon.image = photo

    else:
        messagebox.showerror("Error", "Could not fetch weather data")


# ==========================================
# GUI Window
# ==========================================
root = tk.Tk()
root.title("Real-Time Weather App")
root.geometry("450x650")
root.resizable(False, False)
root.configure(bg="#1e1e2f")


# ==========================================
# Title
# ==========================================
title = tk.Label(
    root,
    text="🌦 Weather Forecast",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
)

title.pack(pady=20)


# ==========================================
# Search Frame
# ==========================================
search_frame = tk.Frame(root, bg="#1e1e2f")
search_frame.pack(pady=10)

city_entry = tk.Entry(
    search_frame,
    font=("Arial", 16),
    width=20,
    bd=0
)

city_entry.grid(row=0, column=0, padx=10, ipady=8)

search_button = tk.Button(
    search_frame,
    text="Search",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=15,
    command=show_weather
)

search_button.grid(row=0, column=1)


# ==========================================
# Weather Icon
# ==========================================
weather_icon = tk.Label(
    root,
    bg="#1e1e2f"
)

weather_icon.pack(pady=20)


# ==========================================
# Weather Information
# ==========================================
weather_info = tk.Label(
    root,
    text="",
    font=("Arial", 16),
    bg="#1e1e2f",
    fg="white",
    justify="left"
)

weather_info.pack(pady=10)


# ==========================================
# Auto Detect User Location
# ==========================================
detected_city = detect_location()
city_entry.insert(0, detected_city)

show_weather()


# ==========================================
# Run App
# ==========================================
root.mainloop()