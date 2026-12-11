# Multiple Linear Regression

## 1. Introduction

Multiple Linear Regression is a supervised machine learning algorithm used to predict a numerical value based on multiple independent variables.

In this example, house prices are predicted using three features:

- Area
- Number of bedrooms
- Age of the house

Unlike Simple Linear Regression, Multiple Linear Regression uses more than one input feature.

## 2. Libraries

- **Pandas:** Data manipulation and analysis.
- **NumPy:** Numerical and array operations.
- **Matplotlib:** Data visualization.
- **Scikit-learn:** Machine learning model creation and training.
- **Math:** Mathematical operations such as rounding down numbers.

## 3. Dataset

| Area | Bedrooms | Age | Price |
|---:|---:|---:|---:|
| 2600 | 3 | 20 | 550000 |
| 3000 | 4 | 15 | 565000 |
| 3200 | NaN | 18 | 610000 |
| 3600 | 3 | 30 | 595000 |
| 4000 | 5 | 8 | 760000 |

The dataset is created using a Python dictionary and converted into a Pandas DataFrame.

The third house has a missing bedroom value.

## 4. Handling Missing Values

Missing values must be handled before training the Linear Regression model.

### Calculating the Median

```python
df["bedrooms"].median()
```

The median is calculated by sorting the available values and finding their middle value.

Available values: 3, 4, 3, 5

Sorted values: 3, 3, 4, 5

Median = (3 + 4) / 2 = 3.5

### Rounding Down the Median

```python
import math

median_bedrooms = math.floor(df["bedrooms"].median())
```

The floor() function rounds a number down to the nearest integer.

In this example, 3.5 becomes 3.

### Detecting Missing Values

```python
df["bedrooms"].isna()
```

- True: The value is missing.
- False: The value is available.

### Filling Missing Values

```python
df["bedrooms"] = df["bedrooms"].fillna(median_bedrooms)
```

The fillna() method replaces missing values with the calculated median after rounding down.

## 5. Independent and Dependent Variables

```python
x = df[["area", "bedrooms", "age"]].values
y = df["price"].values
```

- **x:** Independent variables (input features).
- **y:** Dependent variable (target value).

Array dimensions:

- x shape: (5, 3)
- y shape: (5,)

The input contains five samples and three features.

## 6. Creating and Training the Model

```python
model = linear_model.LinearRegression()
model.fit(x, y)
```

- LinearRegression(): Creates an untrained model.
- fit(): Trains the model using the input features and target values.

The model learns the relationship between house features and prices by minimizing the sum of squared prediction errors.

## 7. Multiple Linear Regression Formula

**y = m1 × x1 + m2 × x2 + m3 × x3 + b**

- y: Predicted price
- x1: Area
- x2: Number of bedrooms
- x3: Age
- m1, m2, m3: Coefficients
- b: Intercept

Each independent variable has its own coefficient.

## 8. Model Coefficients

```python
print("Coefficients:", model.coef_)
```

| Feature | Coefficient |
|---|---:|
| Area | 137.25 |
| Bedrooms | -26025 |
| Age | -6825 |

A coefficient represents the change in the predicted target when its corresponding feature increases by one unit, while the other features remain constant.

Positive coefficients increase the predicted value, while negative coefficients decrease it.

## 9. Intercept

```python
print("Intercept:", model.intercept_)
```

Intercept: approximately 383725

The learned regression equation is:

**Price = 137.25 × Area − 26025 × Bedrooms − 6825 × Age + 383725**

The intercept represents the predicted value when all input features are zero.

## 10. Making Predictions

```python
new_data = [
    [3000, 3, 40],
    [3000, 4, 40],
    [3000, 3, 60]
]

predictions = model.predict(new_data)
print(predictions)
```

The predict() method uses the trained model to estimate house prices.

The order of the input features must match the order used during model training.

| Area | Bedrooms | Age | Predicted Price |
|---:|---:|---:|---:|
| 3000 | 3 | 40 | 444400 |
| 3000 | 4 | 40 | 418375 |
| 3000 | 3 | 60 | 307900 |

## 11. Simple vs. Multiple Linear Regression

| Feature | Simple Linear Regression | Multiple Linear Regression |
|---|---|---|
| Independent variables | One | Multiple |
| Coefficients | One | Multiple |
| Target variable | Numerical | Numerical |
| Model class | LinearRegression | LinearRegression |
| Example | Area | Area, Bedrooms, Age |

Both methods use the same Scikit-learn model class. The main difference is the number of input features.

## 12. Model Limitations

- The training dataset contains only five samples.
- Missing values are estimated rather than recovered.
- Negative coefficients do not necessarily represent real-world causal relationships.
- Predictions outside the training data range may be unreliable.
- An independent test dataset is required to evaluate generalization performance.
- Real house prices may depend on many additional factors.

## 13. Key Takeaways

- median(): Calculates the middle value.
- math.floor(): Rounds a number down.
- isna(): Detects missing values.
- fillna(): Replaces missing values.
- LinearRegression(): Creates a regression model.
- fit(): Trains the model.
- coef_: Returns the learned coefficients.
- intercept_: Returns the learned constant.
- predict(): Generates predictions using the trained model.