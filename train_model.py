import numpy as np
from sklearn.linear_model import LinearRegression
import pickle

# Example dataset
# [area, bedrooms]
X = np.array([
    [1000, 2, 3],
    [1500, 3, 8],
    [2500, 4, 8],
    [3000, 5, 10],
    [3500, 6, 11],
])

y = np.array([50, 75, 100, 120, 150])  # price in lakhs

model = LinearRegression()
model.fit(X, y)

pickle.dump(model, open('model.pkl', 'wb'))

print("Model trained!")