import numpy as np
import pickle
from sklearn.ensemble import RandomForestRegressor

# Sample electricity data
units = np.array([
    100, 120, 115, 130, 140, 150,
    145, 160, 155, 170, 180, 175,
    160, 150, 165, 180, 190, 200,
    185, 195, 210, 205, 220, 230
])

# Prepare data
X = units[:-1].reshape(-1, 1)
y = units[1:]

# Train AI model
model = RandomForestRegressor(
    n_estimators=50,
    random_state=42
)

model.fit(X, y)

# Save model
with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("AI Model Trained Successfully!")