import requests
import sqlite3

API_KEY = "your_api_key"
CITY = "Mumbai"

url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

temp = data["main"]["temp"]
humidity = data["main"]["humidity"]
weather = data["weather"][0]["description"]

print(CITY, temp, humidity, weather)

# SAVE TO DATABASE
conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO weather (city, temperature, humidity, weather)
VALUES (?, ?, ?, ?)
""", (CITY, temp, humidity, weather))

conn.commit()
conn.close()

print("Data saved to database!")