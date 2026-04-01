import requests
from city_list import cities  # your dictionary

url = "https://api.open-meteo.com/v1/forecast"

# Ask user for city
city_name = input("Enter a city name: ").title()

# Check if city exists
if city_name != cities:
    print("City not found, try again")

# Get latitude and longitude from dictionary
latitude, longitude = cities[city_name]

params = {
    'latitude': latitude,
    'longitude': longitude,
    'current_weather': True,
    "hourly": ["temperature_2m", "relative_humidity_2m", "dew_point_2m"],
    "temperature_unit": "fahrenheit",
}

# API request
response = requests.get(url, params=params)
data = response.json()

# Current weather
weather = data['current_weather']

# Find index of current time
current_time = weather['time']
time_list = data['hourly']['time']
index = time_list.index(current_time)

# Extract values
humidity = data['hourly']['relative_humidity_2m'][index]
temperature = data['hourly']['temperature_2m'][index]
dew_point = data['hourly']['dew_point_2m'][index]

# Output
print(f"\nWeather for {city_name}:")
print('Temperature:', weather['temperature'], "°F")
print('Wind Speed:', weather['windspeed'], 'km/h')
print('Relative Humidity:', humidity, "%")
print('Hourly Temperature:', temperature, "°F")
print('Dew Point:', dew_point, '°F')