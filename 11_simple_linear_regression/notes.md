# Simple Linear Regression

## 1. Introduction

Simple Linear Regression is a supervised machine learning algorithm used to predict a numerical value based on a single independent variable.

In this example, we predict house prices based on house areas.

## 2. Libraries

- **Pandas:** Used for data manipulation and analysis.
- **Matplotlib:** Used for data visualization.
- **Scikit-learn:** Used to create, train, and evaluate machine learning models.
- **linear_model:** A Scikit-learn module containing linear models.

## 3. Dataset

| Area | Price |
|---:|---:|
| 2600 | 550000 |
| 3000 | 565000 |
| 3200 | 610000 |
| 3600 | 680000 |
| 4000 | 725000 |

The dataset is created using a Python dictionary and converted into a Pandas DataFrame.

## 4. Independent and Dependent Variables

```python
X = df[["area"]].values
y = df["price"].values
```

- **X:** Independent variable (input feature).
- **y:** Dependent variable (target value).

Double square brackets select a DataFrame, while single square brackets select a Series.

Scikit-learn expects input features in a two-dimensional structure.

- X shape: (5, 1)
- y shape: (5,)

## 5. Creating the Model

```python
model = linear_model.LinearRegression()
```

This creates an untrained Linear Regression model.

## 6. Training the Model

```python
model.fit(X, y)
```

The fit() method learns the relationship between house areas and prices.

The model minimizes the sum of squared differences between actual and predicted values.

## 7. Making Predictions

```python
predictions = model.predict([[2600], [3300]])
```

The predict() method uses the trained model to estimate new values.

The model can predict prices for house areas that were not included in the training dataset.

## 8. Linear Regression Formula

**y = mx + b**

- y: Predicted value
- x: Independent variable
- m: Slope (coefficient)
- b: Intercept

```python
print("Slope:", model.coef_)
print("Intercept:", model.intercept_)
```

The slope represents how much the predicted price changes when the area increases by one unit.

The intercept represents the predicted value when the independent variable is zero.

## 9. Data Visualization

```python
plt.scatter(df["area"], df["price"], color="red", marker="+")
plt.plot(df["area"], model.predict(X), color="blue")

plt.xlabel("Area")
plt.ylabel("Price")
plt.title("Simple Linear Regression")
plt.show()
```

- scatter(): Displays actual data points.
- plot(): Displays the regression line.
- xlabel(): Sets the X-axis label.
- ylabel(): Sets the Y-axis label.
- title(): Sets the chart title.
- show(): Displays the chart.

The red markers represent actual prices, and the blue line represents predicted prices.

## 10. Batch Prediction

Batch prediction allows the model to predict multiple values at once.

```python
new_predictions = model.predict(new_df[["area"]].values)
new_df["price"] = new_predictions
```

The predicted prices are added to the DataFrame as a new column.

The model does not need to be trained again.

## 11. Exporting Predictions

```python
new_df.to_csv("prediction.csv", index=False)
```

- to_csv(): Exports the DataFrame to a CSV file.
- index=False: Prevents row indices from being saved.

## 12. Model Limitations

- The model assumes a linear relationship between the input and target.
- House prices may depend on multiple features.
- Predictions outside the training data range may be unreliable.
- Training data predictions alone do not measure generalization performance.

## 13. Key Takeaways

- LinearRegression() creates a model.
- fit() trains the model.
- predict() generates predictions.
- coef_ returns the learned coefficient.
- intercept_ returns the learned intercept.
- Matplotlib visualizes the results.
- to_csv() saves predictions to a file.