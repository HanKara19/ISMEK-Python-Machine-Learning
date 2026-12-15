# import required libraries 

import pandas as pd 
from pathlib import Path
from sklearn.linear_model import LinearRegression

# get the directory of the current python file 

base_path = Path(__file__).resolve().parent

# load the dataset

df =pd.read_csv(base_path / "insurance.csv")

# display the first rows

print(df.head())

# covert categorical variables into numerical features 

df = pd.get_dummies(
    df,
    columns=["sex", "smoker", "region"],
    drop_first=True,
    dtype=int
)

# display the encoded dataset

print(df.head())

# define the independent variables

X = df.drop("charges", axis=1)

# define the dependent variables

y = df["charges"]

# create a multiple linear regression model

model = LinearRegression()

# train the regression model

model.fit(X ,y)

# calculate the R-squared score

score = model.score(X,y)

# display the R-squared score 

print("r-squared score", score)

# create the new input data for prediction 

new_data = pd.DataFrame(
    [[19, 26, 0, 1, 1, 0, 0, 1]],
    columns = X.columns
)

# predict insurance charges 

prediction = model.predict(new_data)

# display the predicted insurance charges 

print("predicted insurance charges", prediction)