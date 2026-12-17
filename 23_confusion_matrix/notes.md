# Confusion Matrix and Classification Metrics

## 1. Confusion Matrix

A confusion matrix is a table used to evaluate the performance of a classification model by comparing actual and predicted values.

### Confusion Matrix Components

- **True Positive (TP):** Correctly predicted positive values.
- **True Negative (TN):** Correctly predicted negative values.
- **False Positive (FP):** Negative values incorrectly predicted as positive.
- **False Negative (FN):** Positive values incorrectly predicted as negative.

## 2. Classification Metrics

### Accuracy

Measures the proportion of correct predictions among all predictions.

Accuracy = (TP + TN) / (TP + TN + FP + FN)

### Precision

Measures how many predicted positive values are actually positive.

Precision = TP / (TP + FP)

### Recall

Measures how many actual positive values are correctly identified.

Recall = TP / (TP + FN)

### F1 Score

The harmonic mean of precision and recall.

F1 Score = 2 × (Precision × Recall) / (Precision + Recall)

## 3. Classification Report

The classification report provides a summary of classification performance.

- **Precision:** Correctness of positive predictions.
- **Recall:** Ability to identify actual positive values.
- **F1 Score:** Balance between precision and recall.
- **Support:** Number of actual samples in each class.
- **Macro Average:** Unweighted average across all classes.
- **Weighted Average:** Average weighted by the number of samples in each class.

## 4. Visualization

ConfusionMatrixDisplay and Matplotlib are used to visualize the confusion matrix.

## 5. Example Results

| Metric | Result |
|---|---|
| True Positive | 4 |
| True Negative | 4 |
| False Positive | 1 |
| False Negative | 1 |
| Accuracy | 80% |
| Precision | 80% |
| Recall | 80% |
| F1 Score | 80% |

## 6. Libraries Used

- Scikit-learn
- Matplotlib

## 7. Learning Outcomes

- Understanding confusion matrices.
- Comparing actual and predicted values.
- Evaluating classification performance.
- Calculating classification metrics.
- Visualizing confusion matrices.
- Generating classification reports.