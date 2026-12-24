temperature = float(input("Enter temperature: "))
humidity = float(input("Enter humidity: "))

if temperature > 30 and humidity > 70:
    weather = "Hot and Humid"

elif temperature < 20 and humidity > 70:
    weather = "Cold and Humid"

elif temperature > 30 and humidity < 40:
    weather = "Hot and Dry"

elif temperature < 20:
    weather = "Cold"

else:
    weather = "Normal Weather"

print("Predicted Weather:", weather)
