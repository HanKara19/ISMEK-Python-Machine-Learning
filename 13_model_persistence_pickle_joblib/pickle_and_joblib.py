# STEP 1: Import required libraries
# Import libraries for data processing and model training

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from sklearn import linear_model

# STEP 2: Create the Dataset
# Store house areas and prices in a dictionary

data = {
    "area": [2600, 3000, 3200, 3600, 4000],
    "price": [550000, 565000, 610000, 680000, 725000]
}

df = pd.DataFrame(data)
print(df)

# STEP 3: Create and train the model
# Learn the relationship between house areas and prices

x = df[["area"]].values
y = df["price"].values

model = linear_model.LinearRegression()
model.fit(x ,y)

# STEP 4: Test the trained model
# Predict the price of a ahouse before saving the model

print(model.predict([[2600]]))

# STEP 5: Import pickle
# Import pickle to save and load python objects

import pickle

# STEP 6: Save the model using pickle
# Save the trained model to a binary file using pickle

with open("model_pickle.pkl", "wb") as f:
    pickle.dump(model, f)

# STEP 7: Load the model using pickle
# Load the previously saved model from the binary file 

with open("model_pickle.pkl", "rb") as f:
    m2 = pickle.load(f)

print(m2)

# STEP 8: Make predictions using the loaded model
# Predict a house price without retraining the model 

print(m2.predict([[5000]]))

# STEP 9: Import Joblib
# Import joblib for efficient model storage

import joblib

# STEP 10: Save the model using joblib
# save the trained model using a binary file

with open("model_pickle.joblib", "wb") as f:
    joblib.dump(model, f)

# step 11: Save the model Directly
# Save the trained model directly using a filename

joblib.dump(model, "model_joblib.joblib")

# STEP 12: Load the model using joblib
# Load the previously saved model from disk 

m3 = joblib.load("model_joblib.joblib")

# STEP 13: Make predictions using joblib
# Predictions a house price using the loaded model

print(m3.predict([[5000]]))

# STEP 14: Display the intercept
# Verify the intercept of the loaded model

print("Intercept:", m3.intercept_)



