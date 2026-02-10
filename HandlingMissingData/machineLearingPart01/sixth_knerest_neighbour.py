import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

# Dataset
data = {
    "weight": [180, 200, 250, 300, 350, 400],
    "size": [7.5, 8, 8.9, 9.4, 9.7, 10],
    "fruit_label": [0, 0, 0, 1, 1, 1]
}

df = pd.DataFrame(data)


# Model
model = KNeighborsClassifier(n_neighbors=3)

# Features & label
x = df[["weight", "size"]]
y = df["fruit_label"]

# Train
model.fit(x, y)

# User input
weight = float(input("Enter the weight of fruit: "))
size = float(input("Enter the size of fruit: "))

# Prediction
predict_fruit = model.predict([[weight, size]])

# Output
if predict_fruit[0] == 1:
    print(f"Based on weight {weight} and size {size}, this fruit is ORANGE 🍊")
else:
    print(f"Based on weight {weight} and size {size}, this fruit is APPLE 🍎")
