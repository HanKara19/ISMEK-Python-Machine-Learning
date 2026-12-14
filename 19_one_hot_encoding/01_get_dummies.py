# Import required libraries
import pandas as pd
from sklearn import linear_model

# Create the dataset
data = {
    "town": [
        "Güneşli", "Güneşli", "Güneşli", "Güneşli", "Güneşli",
        "Halkalı", "Halkalı", "Halkalı", "Halkalı",
        "Kanarya", "Kanarya", "Kanarya", "Kanarya"
    ],
    "area": [
        2600, 3000, 3200, 3600, 4000, 2600, 2800,
        3300, 3600, 2600, 2900, 3100, 3600
    ],
    "price": [
        550000, 565000, 610000, 680000, 725000, 585000,
        615000, 650000, 710000, 575000, 600000, 620000, 695000
    ]
}

# Convert the dictionary into a DataFrame
df = pd.DataFrame(data)

# Display the original dataset
print("Original Dataset:")
print(df)

# Convert categorical values into numerical columns
dummies = pd.get_dummies(df["town"], dtype=int)

# Display the encoded data
print("\nEncoded Data:")
print(dummies)

# Merge the original and encoded datasets
merged = pd.concat([df, dummies], axis="columns")

# Display the merged dataset
print("\nMerged Dataset:")
print(merged)

# Remove unnecessary columns to avoid the dummy variable trap
final = merged.drop(["town", "Halkalı"], axis="columns")

# Display the final dataset
print("\nFinal Dataset:")
print(final)

# Define independent variables
X = final.drop(["price"], axis="columns")

# Define the dependent variable
y = final["price"]

# Create a multiple linear regression model
model = linear_model.LinearRegression()

# Train the regression model
model.fit(X.values, y)

# Predict the price of a house in Kanarya
prediction1 = model.predict([[2800, 0, 1]])

# Display the predicted price
print("\nPredicted Price in Kanarya:", prediction1)

# Predict the price of a house in Halkali
prediction2 = model.predict([[3400, 0, 0]])

# Display the predicted price
print("Predicted Price in Halkali:", prediction2)

# Calculate the R-squared score
score = model.score(X.values, y)

# Display the model score
print("R-squared Score:", score)