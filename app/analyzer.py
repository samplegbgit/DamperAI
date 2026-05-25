def analyze_weather(data):
    rainfall = [float(row[1]) for row in data]
    humidity = [float(row[2]) for row in data]

    avg_rain = sum(rainfall) / len(rainfall)
    avg_humidity = sum(humidity) / len(humidity)

    print("\n--- Weather Report ---\n")
    print("Average Rainfall:", round(avg_rain, 2), "mm")
    print("Average Humidity:", round(avg_humidity, 2), "%")

    if avg_humidity > 75:
        print("Weather Condition: Damp")
    else:
        print("Weather Condition: Normal")