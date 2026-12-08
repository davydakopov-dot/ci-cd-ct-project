import numpy as np
from sklearn.linear_model import LinearRegression

def train_model():
    X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
    y = np.array([3, 5, 7, 9, 11, 13, 15, 17, 19, 21])

    model = LinearRegression()
    model.fit(X, y)
    return model

model = train_model()

def predict(value: float) -> float:
    return float(model.predict(np.array([[value]]))[0])
