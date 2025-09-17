from sklearn.linear_model import LogisticRegression
import numpy as np
import pickle

# Dummy dataset (features: 5 questionnaire answers, target: 0=Low risk, 1=High risk)
X = np.array([
    [1, 1, 5, 1, 5], 
    [5, 5, 1, 5, 1],
    [2, 2, 4, 2, 4],
    [4, 4, 2, 4, 2]
])
y = np.array([0, 1, 0, 1])

model = LogisticRegression()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved to model.pkl")

