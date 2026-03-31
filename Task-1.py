import requests
import matplotlib.pyplot as plt

# -------------------------------
# STEP 1: API DETAILS
# -------------------------------
API_KEY = "07652ebde7e1c563979e869580013705"   # Replace with your OpenWeatherMap API key
CITY = "Mumbai"                # You can change the city
URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

# -------------------------------
# STEP 2: FETCH DATA FROM API
# -------------------------------
#response=requests.get(URL)
#data=response.json()
# Dummy weather data (used due to network issue)
CITY = "Mumbai"

temperature = 29
humidity = 65
pressure = 1012
weather_description = "Clear"
# -------------------------------
# STEP 3: EXTRACT REQUIRED DATA
# -------------------------------
#temperature = data["main"]["temp"]
#humidity = data["main"]["humidity"]
#weather_description = data["weather"][0]["description"]

print("City:", CITY)
print("Temperature:", temperature, "°C")
print("Humidity:", humidity, "%")
print("Weather:", weather_description)

# -------------------------------
# STEP 4: DATA VISUALIZATION
# -------------------------------

# -------------------------------
# GRAPH 1: Temperature Bar Chart
# -------------------------------
plt.figure()
plt.bar(["Temperature (°C)"], [temperature])
plt.title("Temperature")
plt.ylabel("Value")
plt.show()

# -------------------------------
# GRAPH 2: Humidity Bar Chart
# -------------------------------
plt.figure()
plt.bar(["Humidity (%)"], [humidity])
plt.title("Humidity")
plt.ylabel("Value")
plt.show()

# -------------------------------
# GRAPH 3: Temperature vs Humidity
# -------------------------------
labels = ["Temperature (°C)", "Humidity (%)"]
values = [temperature, humidity]

plt.figure()
plt.plot(labels, values, marker='o')
plt.title("Temperature vs Humidity")
plt.ylabel("Value")
plt.show()

# -------------------------------
# GRAPH 4: Weather Comparison
# -------------------------------
plt.figure()
plt.bar(labels, values)
plt.title("Weather Parameters Comparison")
plt.ylabel("Value")
plt.show()
# --------- GRAPHS OUTPUT (4 REQUIRED) ---------

# Graph 1: Temperature
plt.figure()
plt.bar(["Temperature"], [temperature])
plt.title("Temperature")
plt.show()

# Graph 2: Humidity
plt.figure()
plt.bar(["Humidity"], [humidity])
plt.title("Humidity")
plt.show()

# Graph 3: Pressure
plt.figure()
plt.bar(["Pressure"], [pressure])
plt.title("Pressure")
plt.show()

# Graph 4: Combined Graph
labels = ["Temp", "Humidity", "Pressure"]
values = [temperature, humidity, pressure]

plt.figure()
plt.bar(labels, values)
plt.title("Weather Summary")
plt.show()