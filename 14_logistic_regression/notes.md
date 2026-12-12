# Logistic Regression

## 1. Introduction

Logistic Regression is a supervised machine learning algorithm used for classification problems.

Unlike Linear Regression, which predicts continuous numerical values, Logistic Regression predicts the probability of a class and uses it to make classification decisions.

In this example, the model predicts whether a customer's credit application will be approved or rejected.

- True: Approved
- False: Rejected

## 2. Libraries

- **Pandas:** Data manipulation and analysis.
- **NumPy:** Numerical operations and random data generation.
- **Scikit-learn:** Data preprocessing, model training, prediction, and evaluation.

## 3. Random Data Generation

```python
numberOfSamples = 1000
np.random.seed(42)
```

The dataset contains 1000 randomly generated customers.

The random seed ensures that the same random data is generated each time the program runs under the same conditions.

```python
ages = np.random.randint(25, 65, size=numberOfSamples)
incomes = np.random.randint(20000, 100000, size=numberOfSamples)
creditHistories = np.random.randint(0, 2, size=numberOfSamples)
```

| Feature | Range |
|---|---|
| Age | 25–64 |
| Income | 20000–99999 |
| Credit History | 0 or 1 |

The upper limit of randint() is excluded.

## 4. Credit Approval Conditions

```python
approvals = (incomes > 50000) & (creditHistories == 1)
```

A customer's credit application is approved when both conditions are satisfied:

- Income is greater than 50000.
- Credit history is positive.

The & operator performs an element-wise logical AND operation on NumPy boolean arrays.

These conditions are synthetic rules created for educational purposes.

## 5. Creating the DataFrame

```python
df = pd.DataFrame({
    "Age": ages,
    "Income": incomes,
    "CreditHistory": creditHistories,
    "Approved": approvals
})

print(df.head(10))
```

The DataFrame combines customer features and credit approval results into a structured table.

The head(10) method displays the first ten rows.

## 6. Independent and Dependent Variables

```python
X = df[["Age", "Income", "CreditHistory"]]
y = df["Approved"]
```

- **X:** Independent variables (input features).
- **y:** Dependent variable (target).

Array dimensions:

- X shape: (1000, 3)
- y shape: (1000,)

## 7. Train-Test Split

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

The dataset is divided into training and testing sets.

| Variable | Purpose | Samples |
|---|---|---:|
| X_train | Training features | 800 |
| X_test | Testing features | 200 |
| y_train | Training labels | 800 |
| y_test | Testing labels | 200 |

- test_size=0.2: Allocates 20% of the dataset for testing.
- random_state=42: Ensures reproducible data splitting.

The training set is used to train the model, while the testing set is used to evaluate its performance on unseen data.

## 8. Feature Scaling — StandardScaler

Different features may have significantly different numerical ranges.

StandardScaler standardizes features using their mean and standard deviation.

**Formula:**

z = (x − mean) / standard deviation

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

- fit(): Learns the mean and standard deviation.
- transform(): Applies the learned scaling parameters.
- fit_transform(): Learns and applies the scaling parameters.

The scaler must be fitted only on the training data to prevent data leakage from the test set.

## 9. Creating and Training the Model

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
```

The model learns the relationship between customer features and credit approval results.

Logistic Regression uses the sigmoid function to convert a linear score into a probability between 0 and 1 in binary classification.

**Sigmoid function:**

P = 1 / (1 + e^(-z))

The default classification decision threshold is 0.5 for binary logistic regression.

## 10. Making Predictions

```python
y_pred = model.predict(X_test_scaled)
print(y_pred)
```

The trained model predicts credit approval results for 200 previously unseen customers.

- y_test: Actual classification results.
- y_pred: Predicted classification results.

## 11. Accuracy

```python
accuracy = model.score(X_test_scaled, y_test)
print("Accuracy:", accuracy)
```

Accuracy measures the proportion of correct predictions.

**Accuracy = Correct Predictions / Total Predictions**

For example, if 190 out of 200 predictions are correct:

Accuracy = 190 / 200 = 0.95

This corresponds to 95% accuracy.

Accuracy alone may not provide a complete evaluation, particularly when classes are imbalanced.

## 12. Confusion Matrix

```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)
print(cm)
```

The confusion matrix compares actual and predicted classification results.

| Actual / Predicted | Negative | Positive |
|---|---|---|
| Negative | True Negative (TN) | False Positive (FP) |
| Positive | False Negative (FN) | True Positive (TP) |

- **True Positive:** Correctly predicted approval.
- **True Negative:** Correctly predicted rejection.
- **False Positive:** Incorrectly predicted approval.
- **False Negative:** Incorrectly predicted rejection.

The confusion matrix helps identify different types of classification errors.

## 13. Classification Report

```python
from sklearn.metrics import classification_report

cr = classification_report(y_test, y_pred)
print(cr)
```

The classification report provides detailed model evaluation metrics.

### Precision

Measures how