rules = {
    "High Temperature": 0.90,
    "Low Pressure": 0.80,
    "High Humidity": 0.70
}

print("Confidence Values:")

for condition, confidence in rules.items():
    print(condition, ":", confidence * 100, "%")

# Combined independent probabilities
p1 = 0.90
p2 = 0.80

combined = 1 - ((1 - p1) * (1 - p2))

print("Combined Confidence:", combined * 100, "%")
