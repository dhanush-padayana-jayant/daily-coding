"""Day 6 - ML: logistic regression from scratch with NumPy (batch gradient descent).

Trains on two synthetic Gaussian blobs and reports held-out accuracy.
Run:  python logreg.py
"""
import numpy as np


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))


class LogisticRegression:
    def __init__(self, lr=0.1, epochs=500):
        self.lr, self.epochs = lr, epochs

    def fit(self, X, y):
        n, d = X.shape
        self.w, self.b = np.zeros(d), 0.0
        for _ in range(self.epochs):
            p = sigmoid(X @ self.w + self.b)
            self.w -= self.lr * (X.T @ (p - y)) / n
            self.b -= self.lr * np.mean(p - y)
        return self

    def predict(self, X):
        return (sigmoid(X @ self.w + self.b) >= 0.5).astype(int)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    X = np.vstack([rng.normal(-1, 1, (300, 2)), rng.normal(1, 1, (300, 2))])
    y = np.r_[np.zeros(300), np.ones(300)]
    idx = rng.permutation(len(y))
    X, y = X[idx], y[idx]
    Xtr, Xte, ytr, yte = X[:450], X[450:], y[:450], y[450:]
    acc = (LogisticRegression().fit(Xtr, ytr).predict(Xte) == yte).mean()
    print(f"held-out accuracy: {acc:.3f}")
    assert acc > 0.85
