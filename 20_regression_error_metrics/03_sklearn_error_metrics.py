# STEP 1
# Import required libraries

import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    mean_absolute_percentage_error
)

# STEP 2
# get the directory of the current python files

base_path = Path(__file__).resolve().parent

#STEP 3
# load the dataset 

df = pd.read_csv(base_path / "insurance.csv")

# covert categorical variables into numerical features 

df = pd.get_dummies(
    df,
    columns = ["sex", "smoker", "region"],
    drop_first=True,
    dtype=int
)

#STEP 4
# DEFİNE İNDEPENDENT VARİABLES 

X = df.drop("charges", axis=1)

# define the dependent variables

y = df["charges"]

# STEP 5
# Create a linear regression mode

model = LinearRegression()

# train the regression model

model.fit(X, y)

# predict insurance charges 

y_pred = model.predict(X)

# calculate mean squared error

mse = mean_squared_error(y, y_pred)

# calculate mean absolute error

mae = mean_absolute_error(y, y_pred)

# Calculate Mean Absolute Percentage Error
mape = mean_absolute_percentage_error(y, y_pred)

# Display the error metrics
print("Error Metrics:")
print("MSE:", mse)
print("MAE:", mae)
print("MAPE:", mape)
print("MAPE (%):", mape * 100)
