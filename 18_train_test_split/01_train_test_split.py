# Import required libraries
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Get the directory of the current Python file
base_path = Path(__file__).resolve().parent

# Load the dataset
df = pd.read_csv(base_path / "data.csv")

# Define independent variables
X = df[["Weight", "Volume"]]

# Define the dependent variable
y = df["CO2"]

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create a multiple linear regression model
model = LinearRegression()

# Train the model using the training data
model.fit(X_train, y_train)

# Make predictions on the testing data
y_pred = model.predict(X_test)

# Calculate the R-squared score
score = r2_score(y_test, y_pred)

# Display the R-squared score
print("R-squared Score:", score)

# Create a comparison table
comparison = pd.DataFrame({
    "Actual CO2": y_test.values,
    "Predicted CO2": y_pred
})

# Display actual and predicted values
print(comparison)