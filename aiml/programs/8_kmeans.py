import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

X = load_iris().data
c = X[np.random.choice(len(X), 3)]

for _ in range(100):
    labels = []
    for x in X:
        dists = [np.linalg.norm(x - m) for m in c]
        labels.append(np.argmin(dists))
    labels = np.array(labels)
    c = np.array([X[labels == i].mean(0) for i in range(3)])

for i, col in enumerate(['r', 'g', 'b']):
    plt.scatter(X[labels == i, 0], X[labels == i, 1], c=col, label=f'Cluster {i+1}')

plt.scatter(c[:, 0], c[:, 1], marker='x', c='black', label='Centroids')
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.title('K-Means Clustering on Iris Dataset')
plt.legend()
plt.show()