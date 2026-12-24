from sklearn.naive_bayes import GaussianNB

# Dataset
# Features: Temperature, Humidity
X = [
    [30, 80],
    [25, 70],
    [20, 60],
    [35, 90],
    [15, 40],
    [28, 75]
]

# Labels
# 1 = Play
# 0 = Don't Play
y = [1, 1, 0, 1, 0, 1]

# Create model
model = GaussianNB()

# Train model
model.fit(X, y)

# Predict
prediction = model.predict([[32, 85]])

if prediction[0] == 1:
    print("Prediction: Play Cricket")
else:
    print("Prediction: Don't Play Cricket")
