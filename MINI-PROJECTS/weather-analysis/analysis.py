import pandas as pd
import matplotlib.pyplot as plt

# Load weather data
data = pd.read_csv("weather.csv")

# Show dataset
print("\nWeather Data:\n")
print(data)

# Basic statistics
avg_temp = data["temperature"].mean()
max_temp = data["temperature"].max()
min_temp = data["temperature"].min()

print("\nWeather Statistics")
print("Average Temperature:", avg_temp)
print("Maximum Temperature:", max_temp)
print("Minimum Temperature:", min_temp)

# Plot temperature graph
plt.figure()
plt.plot(data["date"], data["temperature"], marker='o')

plt.title("Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)

plt.show()