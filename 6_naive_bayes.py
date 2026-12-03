import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

classes = np.unique(y_train)
mean, var, prior = {}, {}, {}
for c in classes:
    data = X_train[y_train == c]
    mean[c] = data.mean(axis=0)
    var[c] = data.var(axis=0)
    prior[c] = len(data) / len(y_train)


def predict(x):
    scores = []
    for c in classes:
        likelihood = np.exp(-(x - mean[c]) ** 2 / (2 * var[c]))
        likelihood /= np.sqrt(2 * np.pi * var[c])
        scores.append(prior[c] * np.prod(likelihood))
    return classes[np.argmax(scores)]

y_pred = np.array([predict(x) for x in X_test])
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Predictions:", iris.target_names[y_pred])
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n",
      classification_report(y_test, y_pred, target_names=iris.target_names))
