# İmport reqired libraries

import pandas as pd 
from sklearn.preprocessing import StandardScaler

# Create the dataset

data = {
    "Height": [160, 170, 180, 190,],
    "Weight": [60, 70, 80, 90]
}

# Covert the dictionary into a DataFrame 

df = pd.DataFrame(data)

# Create a Standard scaler object

scaler = StandardScaler()

# fit the scaler and transform the data

result = scaler.fit_transform(df)

# Display the standardized data 

print(pd.DataFrame(result, columns=["Height", "Weight"]))

