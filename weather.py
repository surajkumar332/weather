import requests
from datetime import datetime

API_KEY = "792f0a2eff190619760a2c629754493b" 
city = input("Enter city name").strip()

url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

response = requests.get(url, params=params)
data = response.json()


print(data)


if response.status_code != 200:
    print("City not found! Please enter a valid city name.")
    exit()



temp_c = data["main"]["temp"]
feels_c = data["main"]["feels_like"]

sunrise = datetime.fromtimestamp(data["sys"]["sunrise"])
sunset = datetime.fromtimestamp(data["sys"]["sunset"])

print("\n🌤 Weather Report")
print("City:", data["name"])
print("Condition:", data["weather"][0]["description"])
print(f"Temperature: {temp_c} °C")
print(f"Feels Like: {feels_c} °C")
print("Humidity:", data["main"]["humidity"], "%")
print("Wind Speed:", data["wind"]["speed"], "m/s")
print("Sunrise:", sunrise.strftime("%H:%M:%S"))
print("Sunset:", sunset.strftime("%H:%M:%S"))
