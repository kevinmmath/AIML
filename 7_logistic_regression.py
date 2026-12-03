import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)


def sigmoid(x):
    return 1 / (1 + np.exp(-x))

y_train = (y_train != 0).astype(int)
y_test = (y_test != 0).astype(int)

w, b = np.zeros(X_train.shape[1]), 0
for _ in range(5000):
    p = sigmoid(X_train @ w + b)
    error = p - y_train
    w -= 0.1 * (X_train.T @ error) / len(y_train)
    b -= 0.1 * error.mean()

y_pred = (sigmoid(X_test @ w + b) > 0.5).astype(int)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n",
      classification_report(y_test, y_pred, target_names=['setosa', 'not-setosa']))
