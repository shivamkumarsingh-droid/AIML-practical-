from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score

# Actual values
actual = [1, 0, 1, 1, 0, 0, 1, 0]

# Predicted values
predicted = [1, 0, 1, 0, 0, 1, 1, 0]

# Confusion Matrix
cm = confusion_matrix(actual, predicted)

print("Confusion Matrix:")
print(cm)

# Accuracy
accuracy = accuracy_score(actual, predicted)

print("Accuracy:", accuracy * 100, "%")
