from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score

# 1 = Approved, 0 = Rejected

# Actual loan decisions
actual = [1, 0, 1, 1, 0, 0, 1, 0]

# Predicted loan decisions
predicted = [1, 0, 1, 0, 0, 1, 1, 0]

# Calculate metrics
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)
