# Import required libraries 

import numpy as np 
from sklearn.preprocessing import MinMaxScaler

# Create the dataset 

notes = np.array([[50],[60],[70],[80],[90]])

# Create a MinMaxScaler object

scaler = MinMaxScaler()

# Fit the scaler and transform the data 

result = scaler.fit_transform(notes)

# Display the normalized data 

print("Normalized Data:")
print(result)