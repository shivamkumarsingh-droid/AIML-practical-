from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Training data
X_train = [[1], [2], [3], [4], [5], [6]]
y_train = [0, 0, 0, 1, 1, 1]

# Testing data
X_test = [[1.5], [2.5], [4.5], [5.5]]
y_test = [0, 0, 1, 1]

# Different model complexities
depths = [1, 2, 3, 5]

for depth in depths:

    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    model.fit(X_train, y_train)

    train_prediction = model.predict(X_train)
    test_prediction = model.predict(X_test)

    train_accuracy = accuracy_score(
        y_train, train_prediction
    )

    test_accuracy = accuracy_score(
        y_test, test_prediction
    )

    print("\nDepth:", depth)
    print("Training Accuracy:", train_accuracy)
    print("Testing Accuracy:", test_accuracy)
