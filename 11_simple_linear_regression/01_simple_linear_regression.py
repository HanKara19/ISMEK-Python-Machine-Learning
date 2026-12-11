# ==================================================
# STEP 1: Import Required Libraries
# Import libraries for data processing, visualization
# and machine learning.
# ==================================================

import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model


# ==================================================
# STEP 2: Create the Dataset
# Store house areas and prices in a dictionary.
# ==================================================

data = {
    "area": [2600, 3000, 3200, 3600, 4000],
    "price": [550000, 565000, 610000, 680000, 725000]
}


# ==================================================
# STEP 3: Create a DataFrame
# Convert the dictionary into a table and display it.
# ==================================================

df = pd.DataFrame(data)
print(df)


# ==================================================
# STEP 4: Define Input and Target Variables
# Select house areas as input and prices as target.
# ==================================================

x = df[["area"]].values
y = df["price"].values


# ==================================================
# STEP 5: Create and Train the Model
# Teach the model the relationship between area
# and price.
# ==================================================

model = linear_model.LinearRegression()
model.fit(x, y)


# ==================================================
# STEP 6: Make Predictions
# Predict house prices using the trained model.
# ==================================================

predictions = model.predict([[2600], [3300]])
print(predictions)


# ==================================================
# STEP 7: Display Slope and Intercept
# Display the learned parameters of y = mx + b.
# ==================================================

print("Slope:", model.coef_)
print("Intercept:", model.intercept_)


# ==================================================
# STEP 8: Visualize the Dataset
# Display actual house prices using a scatter plot.
# ==================================================

plt.scatter(df["area"], df["price"], color="red", marker="o")


# ==================================================
# STEP 9: Draw the Regression Line
# Display the prices predicted by the model.
# ==================================================

plt.plot(df["area"], model.predict(x), color="blue")


# ==================================================
# STEP 10: Configure and Display the Chart
# Add axis labels and a title to the chart.
# ==================================================

plt.xlabel("Area")
plt.ylabel("Price")
plt.title("Simple Linear Regression")
plt.show()


# ==================================================
# STEP 11: Create a New Dataset
# Prepare new house areas for batch prediction.
# ==================================================

new_data = {
    "area": [1000, 1500, 2300, 350, 4120, 4560, 5490,
             3460, 4750, 2300, 9000, 8600, 7100]
}

new_df = pd.DataFrame(new_data)
print(new_df)


# ==================================================
# STEP 12: Batch Prediction
# Predict multiple house prices at once.
# ==================================================

new_predictions = model.predict(new_df[["area"]].values)


# ==================================================
# STEP 13: Add Predictions to the DataFrame
# Store predicted prices in a new column.
# ==================================================

new_df["price"] = new_predictions
print(new_df)


# ==================================================
# STEP 14: Export Predictions to a CSV File
# Save the prediction results without row indices.
# ==================================================

new_df.to_csv("prediction.csv", index=False)
print("Predictions saved successfully.")