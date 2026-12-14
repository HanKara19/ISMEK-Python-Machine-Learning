# Import required libraries
import pandas as pd
from sklearn import linear_model
from sklearn.preprocessing import OneHotEncoder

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

# Create a OneHotEncoder object
encoder = OneHotEncoder()

# Fit the encoder and transform the categorical column
one_hot_array = encoder.fit_transform(df[["town"]]).toarray()

# Display the encoded array
print("\nEncoded Array:")
print(one_hot_array)

# Display the generated feature names
print("\nFeature Names:")
print(encoder.get_feature_names_out())

# Convert the encoded array into a DataFrame
one_hot_df = pd.DataFrame(
    one_hot_array,
    columns=encoder.get_feature_names_out(),
    index=df.index
)

# Display the encoded DataFrame
print("\nEncoded DataFrame:")
print(one_hot_df)

# Merge the original and encoded datasets
merged = pd.concat([df, one_hot_df], axis=1)

# Remove the original categorical column
merged = merged.drop(["town"], axis="columns")

# Remove a redundant column to avoid the dummy variable trap
final = merged.drop(["town_Halkalı"], axis="columns")

# Display the final dataset
print("\nFinal Dataset:")
print(final)

# Define independent variables
X = final.drop(["price"], axis="columns").values

# Define the dependent variable
y = final["price"].values

# Create a multiple linear regression model
model = linear_model.LinearRegression()

# Train the regression model
model.fit(X, y)

# Predict the price of a house in Kanarya
prediction = model.predict([[2800, 0, 1]])

# Display the predicted price
print("\nPredicted Price in Kanarya:", prediction)

# Calculate the R-squared score
score = model.score(X, y)

# Display the model score
print("R-squared Score:", score)