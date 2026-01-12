from sklearn.model_selection import train_test_split
import numpy as np

# Sample input features (X) and target (y)
X = np.array([
    [2, 30],
    [4, 60],
    [5, 65],
    [1, 20],
    [3, 50]
])

y = np.array(["Fail", "Pass", "Pass", "Fail", "Pass"])

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Print the results
print("X_train:\n", X_train)
print("X_test:\n", X_test)
print("y_train:\n", y_train)
print("y_test:\n", y_test)


import pandas as pd

data = {
    "Name": ["A", "B", "C"],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)
print(df)
print(df["Marks"].mean())
