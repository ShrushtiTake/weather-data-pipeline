import requests

API_KEY = "4c1108da88d4d9d2dd2e5f4a25b2e1ff"
CITY = "Mumbai"

url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

print("CITY:", CITY)
print("TEMP:", data["main"]["temp"], "°C")
print("HUMIDITY:", data["main"]["humidity"], "%")
print("WEATHER:", data["weather"][0]["description"])