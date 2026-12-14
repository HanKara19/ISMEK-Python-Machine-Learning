# 18 - Train/Test Split

## Overview

This section covers splitting datasets into training and testing sets to evaluate machine learning models on unseen data.

It also demonstrates how to apply feature scaling correctly without causing data leakage.

## Topics Covered

- Training and testing datasets
- Train/Test Split
- Test size and random state
- Multiple Linear Regression
- Model training and prediction
- R-squared score
- Feature Scaling with StandardScaler
- Data Leakage prevention
- Actual and predicted value comparison

## Files

| File | Description |
|---|---|
| `01_train_test_split.py` | Splits the dataset, trains a regression model, and evaluates its performance. |
| `02_scaled_train_test.py` | Combines feature scaling with Train/Test Split while preventing data leakage from scaling. |
| `data.csv` | Vehicle dataset used for regression. |
| `data2.csv` | Vehicle dataset used for feature scaling and regression. |

## Libraries Used

- Pandas
- Scikit-learn
- Pathlib

## Key Learning Outcomes

- Splitting datasets into training and testing sets.
- Understanding test_size and random_state.
- Training models using training data.
- Evaluating model performance on unseen data.
- Calculating the R-squared score.
- Comparing actual and predicted values.
- Applying fit_transform() only to training data.
- Applying transform() to testing data.
- Understanding and preventing data leakage.

## Course

İSMEK - Python and Machine Learning Education