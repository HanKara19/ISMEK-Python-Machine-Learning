# 20 - Regression Error Metrics

## Overview

This section covers regression error metrics used to evaluate the performance of machine learning models.

A Multiple Linear Regression model is trained on an insurance dataset to predict medical insurance charges. Prediction errors are calculated both manually and using Scikit-learn functions.

## Topics Covered

- Data preprocessing
- One-Hot Encoding
- Multiple Linear Regression
- Prediction error
- Squared Error
- Absolute Error
- Mean Squared Error (MSE)
- Mean Absolute Error (MAE)
- Mean Absolute Percentage Error (MAPE)
- R-squared score

## Files

| File | Description |
|---|---|
| `01_insurance_regression.py` | Trains a regression model to predict insurance charges. |
| `02_manual_error_metrics.py` | Calculates regression error metrics manually using Pandas and NumPy. |
| `03_sklearn_error_metrics.py` | Calculates regression error metrics using Scikit-learn functions. |
| `insurance.csv` | Medical insurance dataset. |

## Libraries Used

- NumPy
- Pandas
- Scikit-learn
- Pathlib (Python standard library)

## Dataset

[Medical Cost Personal Dataset - Kaggle](https://www.kaggle.com/datasets/mirichoi0218/insurance)

## Key Learning Outcomes

- Preparing categorical data for regression models.
- Training Multiple Linear Regression models.
- Calculating prediction errors manually.
- Understanding the differences between MSE, MAE and MAPE.
- Using Scikit-learn evaluation metrics.
- Evaluating model fit using the R-squared score.

## Note

The metrics in these examples are calculated on the training dataset and do not measure generalization performance on unseen data.

## Course

İSMEK - Python and Machine Learning Education